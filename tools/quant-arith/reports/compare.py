"""Compare complete launcher runs against the first (unmodified cvc5)."""

import argparse
from collections import Counter
from decimal import Decimal
from pathlib import Path
import re

SOLVED = {"sat", "unsat"}


def cohort(manifest, split):
    expected = {}
    seen = set()
    for line in manifest.read_text().splitlines():
        group, name, status, digest = line.split("\t")
        if (group not in {"dev", "holdout"} or name in seen
                or not re.fullmatch(r"L[IR]A/[^/]+/.+\.smt2", name)
                or status not in SOLVED | {"unknown"} or not re.fullmatch("[0-9a-f]{64}", digest)):
            raise ValueError(f"invalid or duplicate manifest entry {name}")
        seen.add(name)
        if split == "all" or group == split:
            expected[name] = status
    if not expected:
        raise ValueError(f"empty split {split}")
    return expected


def read(path, expected):
    # GNU timeout kills the wrapper before it can emit a token. Its %U can
    # then be zero. Only the absence of an answer followed by timing means timeout.
    rows = {}
    name = None
    answer = None
    for line in path.read_text().splitlines():
        if name is None:
            name = line[2:] if line.startswith("./") else line
            if name not in expected or name in rows:
                raise ValueError(f"{path}: unexpected or duplicate input {name}")
        elif answer is None and line in SOLVED | {"unknown"}:
            answer = line
        elif re.fullmatch(r"[0-9]+(?:\.[0-9]+)? [0-9]+", line):
            if answer in SOLVED and expected[name] not in (answer, "unknown"):
                raise ValueError(f"{path}: {name} contradicts :status {expected[name]}")
            rows[name] = (answer or "timeout", Decimal(line.split()[0]))
            name = answer = None
        else:
            raise ValueError(f"{path}: {name} failed or malformed ({repr(line)})")
    if name is not None or rows.keys() != expected.keys():
        raise ValueError(f"{path}: incomplete run ({len(rows)} of {len(expected)})")
    return rows


def compare(expected, runs, timeout, families=False, paired=False):
    groups = {}
    for name in sorted(expected):
        logic, family, tail = name.split("/", 2)
        answers = {run[name][0] for run in runs} & SOLVED
        if len(answers) > 1:
            raise ValueError(f"sat/unsat disagreement on {name}")
        groups.setdefault(logic, []).append(name)
        if families:
            groups.setdefault(f"{logic}/{family}", []).append(name)
            if family == "2010-Monniaux-QE":
                groups.setdefault(f"{logic}/{family}/{tail.split('/')[0]}", []).append(name)

    results = []
    for group, names in groups.items():
        baseline = {name for name in names if runs[0][name][0] in SOLVED}
        for index, run in enumerate(runs):
            counts = Counter(run[name][0] for name in names)
            solved = {name for name in names if run[name][0] in SOLVED}
            cpu = sum((run[name][1] for name in solved), Decimal(0))
            par2 = cpu + 2 * timeout * (len(names) - len(solved))
            row = (group, index, len(names), len(solved), counts["sat"], counts["unsat"],
                   counts["unknown"], counts["timeout"], len(solved - baseline),
                   len(baseline - solved), cpu, par2)
            if paired:
                both = baseline & solved
                row += (len(both), sum((runs[0][n][1] for n in both), Decimal(0)),
                        sum((run[n][1] for n in both), Decimal(0)))
            results.append(row)
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("runs", type=Path, nargs="+", help="default first, then candidates")
    parser.add_argument("--split", choices=("dev", "holdout", "all"), required=True)
    parser.add_argument("--timeout", type=int, required=True, help="wall limit in seconds")
    parser.add_argument("--families", action="store_true")
    parser.add_argument("--paired", action="store_true",
                        help="also compare CPU seconds on inputs solved by both runs")
    parser.add_argument("--changes", action="store_true", help="list individual status changes")
    args = parser.parse_args()
    if args.timeout <= 0:
        parser.error("timeout must be positive")
    try:
        expected = cohort(args.manifest, args.split)
        runs = [read(path, expected) for path in args.runs]
        rows = compare(expected, runs, args.timeout, args.families, args.paired)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    for index, path in enumerate(args.runs):
        print(f"# {index} {path}")
    header = "group run n solved sat unsat unknown timeout wins losses solved_cpu PAR2"
    if args.paired:
        header += " both base_cpu_both run_cpu_both"
    print(header)
    for row in rows:
        print(*row)
    if args.changes:
        print("run input expected baseline candidate")
        for index, run in enumerate(runs[1:], 1):
            for name, status in expected.items():
                if runs[0][name][0] != run[name][0]:
                    print(index, name, status, runs[0][name][0], run[name][0])


if __name__ == "__main__":
    main()
