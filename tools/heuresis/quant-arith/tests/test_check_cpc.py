import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "reports"))
import check_cpc
sys.path.pop(0)


class ProofTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def test_normalization_is_scoped_to_the_real_input(self):
        body = b"(step p false :rule and_elim :args (1))\n"
        raw, proof = self.root / "dump", self.root / "proof"
        raw.write_bytes(b"unsat\n(\n" + body + b")\n")
        for real in (False, True):
            self.assertEqual(check_cpc.wrap(raw, proof, "test.smt2", "Cpc.eo", real), len(body))
            header = ['(include "Cpc.eo")', '(reference "test.smt2")']
            if real:
                header.insert(1, "(set-option :normalize-num true)")
                header.append("(set-option :normalize-num false)")
            self.assertEqual(proof.read_bytes(), ("\n".join(header) + "\n").encode() + body)

    def test_requires_a_framed_unsat_proof(self):
        raw = self.root / "dump"
        for blob in (b"unsat\n", b"sat\n(\nx\n)\n", b"unsat\n(\n)\n", b"unsat\n(\n(step"):
            raw.write_bytes(blob)
            with self.assertRaises(ValueError):
                check_cpc.wrap(raw, self.root / "proof", "input", "signature", False)

    def test_replay_ignores_sat_and_rejects_checker_failure(self):
        manifest, results, sig = (self.root / n for n in ("manifest", "results", "Cpc.eo"))
        sig.touch()
        folder = self.root / "all/LIA/f"
        folder.mkdir(parents=True)
        with manifest.open("w") as m, results.open("w") as r:
            for status in ("sat", "unsat"):
                name = "LIA/f/" + status + ".smt2"
                (self.root / "all" / name).touch()
                print("dev", name, status, hashlib.sha256(b"").hexdigest(), sep="\t", file=m)
                print(name, status, "0.01 10", sep="\n", file=r)
        solver, checker = self.root / "solver", self.root / "checker"
        solver.write_text("#!/bin/sh\n"
                          'test "$2" = --no-cegqi-innermost || exit 1\n'
                          "printf 'unsat\\n(\\nbody\\n)\\n'\n")
        solver.chmod(0o755)
        for i, (verdict, code, expected) in enumerate(
                (("correct", 0, "verified"), ("incomplete", 0, "checker-error"),
                 ("correct", 1, "checker-error"))):
            out = self.root / str(i)
            checker.write_text(f"#!/bin/sh\necho {verdict}\nexit {code}\n")
            checker.chmod(0o755)
            run = subprocess.run([sys.executable, check_cpc.__file__, manifest, self.root / "all",
                                  results, out, solver, checker, sig, "--split", "all",
                                  "--solver-option=--no-cegqi-innermost"],
                                 capture_output=True)
            self.assertEqual(run.returncode, int(expected != "verified"), run.stderr)
            self.assertEqual((out / "checks.tsv").read_text(),
                             f"LIA/f/unsat.smt2\t{expected}\t5\n")
