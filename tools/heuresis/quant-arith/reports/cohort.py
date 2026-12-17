"""Stage symlinks and a manifest for the non-incremental SMT-LIB arithmetic pilot."""

import argparse
import hashlib
import re
from collections import Counter
from pathlib import Path


def inventory(root):
    # Only inspect command names in this snapshot. Ignore metadata, comments,
    # strings and quoted symbols that can contain SMT-LIB examples.
    for logic in ("LIA", "LRA"):
        paths = sorted((root / logic).rglob("*.smt2"))
        if not paths:
            raise ValueError(f"missing {logic} inputs")
        for path in paths:
            name = path.relative_to(root).as_posix()
            if not re.fullmatch(r"[a-zA-Z0-9_./+=-]+", name):
                raise ValueError(f"unsafe launcher path {repr(name)}")
            data = path.read_bytes()
            text = re.sub(rb';[^\n]*|\|[^|]*\||"(?:""|[^"])*"', b" ", data)
            declared = re.findall(rb"\(\s*set-logic\s+(\w+)\s*\)", text)
            if declared != [logic.encode()] or not re.search(rb"\(\s*(?:forall|exists)\b", text):
                print(f"excluded {name}")
                continue
            status = re.findall(rb"\(\s*set-info\s+:status\s+(\w+)\s*\)", text)
            if (len(re.findall(rb"\(\s*check-sat\b", text)) != 1
                    or re.search(rb"\(\s*(?:set-option|check-sat-assuming)\b", text)
                    or len(status) != 1 or status[0] not in (b"sat", b"unsat", b"unknown")):
                raise ValueError(f"inspect commands or status in {name}")
            digest = hashlib.sha256(data).hexdigest()
            split = "holdout" if int(digest, 16) % 5 == 0 else "dev"
            yield split, name, status[0].decode(), digest


def stage(root, out, include_all=False):
    root = root.resolve()
    rows = list(inventory(root))
    out.mkdir(parents=True)
    counts = Counter()
    with (out / "manifest.tsv").open("x") as manifest:
        for split, name, status, digest in rows:
            for directory in (split, "all") if include_all else (split,):
                link = out / directory / name
                link.parent.mkdir(parents=True, exist_ok=True)
                link.symlink_to(root / name)
            print(split, name, status, digest, sep="\t", file=manifest)
            counts[split, name.split("/")[0], status] += 1
    print(sorted(counts.items()))
    print("manifest sha256", hashlib.sha256((out / "manifest.tsv").read_bytes()).hexdigest())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("--include-all", action="store_true",
                        help="also stage both splits together under all/ for full runs")
    args = parser.parse_args()
    stage(args.root, args.out, args.include_all)
