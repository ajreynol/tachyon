import contextlib
from decimal import Decimal
import hashlib
import io
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "reports"))
import cohort
import compare
sys.path.pop(0)


class PilotTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def write(self, path, text):
        file = self.root / path
        file.parent.mkdir(exist_ok=True, parents=True)
        file.write_text(text)
        return file

    def test_inventory_and_split(self):
        lia = """(set-logic LIA)
        (set-info :status unsat)
        (assert (forall ((x Int)) false))
        (check-sat)
        """
        lra = lia.replace("LIA", "LRA").replace("Int", "Real")
        self.write("LIA/f/a.smt2", lia)
        self.write("LIA/g/b.smt2", lia)
        self.write("LRA/f/c.smt2", lra)
        self.write("LIA/f/d.smt2", lia.replace("LIA", "AUFLIA"))
        self.write("LIA/f/e.smt2", lia.replace("(assert (forall ((x Int)) false))",
                   '; (exists\n(set-info :source |(forall|)\n(set-info :notes "(exists")'))
        out = self.root / "staged"
        with contextlib.redirect_stdout(io.StringIO()):
            cohort.stage(self.root, out, include_all=True)
        rows = (out / "manifest.tsv").read_text().splitlines()
        self.assertEqual(len(rows), 3)
        self.assertEqual(rows[0].split()[0], rows[1].split()[0])
        for row in rows:
            split, name, status, digest = row.split()
            self.assertEqual(status, "unsat")
            self.assertEqual(digest, hashlib.sha256((self.root / name).read_bytes()).hexdigest())
            self.assertEqual(split, "holdout" if int(digest, 16) % 5 == 0 else "dev")
            self.assertTrue((out / split / name).samefile(self.root / name))
            self.assertTrue((out / "all" / name).samefile(self.root / name))
            self.assertEqual(compare.cohort(out / "manifest.tsv", split)[name], status)
        self.assertEqual(len(compare.cohort(out / "manifest.tsv", "all")), 3)

    def test_all_validates_both_splits(self):
        entry = "LRA/f/a.smt2\tunsat\t" + "a" * 64 + "\n"
        for group in ("holdout", "misspelled"):
            manifest = self.write("manifest.tsv", "dev\t" + entry + group + "\t" + entry)
            with self.assertRaises(ValueError):
                compare.cohort(manifest, "all")

    def test_multiple_queries_or_options_require_review(self):
        for extra in ("(check-sat)", "(set-option :foo true)"):
            self.write("LIA/f/a.smt2", "(set-logic LIA)(set-info :status sat)"
                       "(assert (exists ((x Int)) true))(check-sat)" + extra)
            with self.assertRaisesRegex(ValueError, "inspect"):
                list(cohort.inventory(self.root))

    def test_paired_wins_losses_and_par2(self):
        names = {"LIA/f/a.smt2": "sat", "LIA/f/b.smt2": "unsat"}
        base = self.write("base", "./LIA/f/a.smt2\nsat\n0.50 20\n./LIA/f/b.smt2\n0.00 1\n")
        other = self.write("other", "./LIA/f/b.smt2\nunsat\n1.25 10\n./LIA/f/a.smt2\nunknown\n0.10 2\n")
        rows = compare.compare(names, [compare.read(p, names) for p in (base, other)], 3)
        self.assertEqual(rows[0][-1], Decimal("6.50"))
        self.assertEqual(rows[1], ("LIA", 1, 2, 1, 0, 1, 1, 0, 1, 1, Decimal("1.25"), Decimal("7.25")))

    def test_paired_time_uses_the_common_solves_for_each_comparison(self):
        names = {"LRA/f/a.smt2": "sat", "LRA/f/b.smt2": "unsat"}
        a, b = names
        base = {a: ("sat", 2), b: ("unsat", 1)}
        left = {a: ("unknown", 1), b: ("unsat", 2)}
        right = {a: ("sat", 1), b: ("timeout", 0)}
        rows = compare.compare(names, [base, left, right], 3, paired=True)
        self.assertEqual([row[-3:] for row in rows], [(2, 3, 3), (1, 1, 2), (1, 2, 1)])

    def test_no_silent_drops_or_wrong_answers(self):
        names = {"LRA/f/a.smt2": "sat"}
        name = "./LRA/f/a.smt2\n"
        good = name + "sat\n0.12 8\n"
        for content in ("", name, name + "sat\n", good * 2, good.replace("sat", "unsat"),
                        good.replace("sat", "none"), good.replace("sat", "error"),
                        good.replace("LRA", "NRA"), good.replace("sat", "sat\nunknown")):
            with self.subTest(content=content), self.assertRaises(ValueError):
                compare.read(self.write("run", content), names)
        unknown = {"LRA/f/a.smt2": "unknown"}
        runs = [compare.read(self.write("run", good.replace("sat", answer)), unknown)
                for answer in ("sat", "unsat")]
        with self.assertRaisesRegex(ValueError, "disagreement"):
            compare.compare(unknown, runs, 3)
