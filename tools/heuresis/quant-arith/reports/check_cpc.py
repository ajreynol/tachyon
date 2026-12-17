"""Replay a run's UNSAT answers and check CPC proofs against the inputs.

Use on the benchmark host, separately from timed jobs. The output directory
must be new. Keep diagnostics there, never in the public research directory.
"""

import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from functools import partial
import hashlib
from pathlib import Path
import shutil
import subprocess
import tempfile

from compare import cohort, read


def wrap(dump, proof, source, signature, real):
    """Remove the solver response framing. Normalize LRA reference numerals only."""
    with dump.open("rb") as src, proof.open("wb") as dst:
        if src.readline() != b"unsat\n" or src.readline() != b"(\n":
            raise ValueError("expected UNSAT followed by a CPC proof")
        dst.write(f'(include "{signature}")\n'.encode())
        if real:
            dst.write(b"(set-option :normalize-num true)\n")
        dst.write(f'(reference "{source}")\n'.encode())
        if real:
            dst.write(b"(set-option :normalize-num false)\n")
        size = dump.stat().st_size - src.tell() - 2
        if size <= 0:
            raise ValueError("empty CPC proof")
        shutil.copyfileobj(src, dst)
        src.seek(-2, 2)
        if src.read() != b")\n":
            raise ValueError("incomplete CPC output")
        dst.truncate(dst.tell() - 2)
        return size


def replay(name, args):
    source = args.inputs / name
    # The job manifest and checker input must refer to the same file.
    if hashlib.sha256(source.read_bytes()).hexdigest() != args.hashes[name]:
        raise ValueError(f"input changed: {name}")
    diagnostic = args.out / (name + ".log")
    diagnostic.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=args.out) as temp, diagnostic.open("wb") as log:
        dump, proof = Path(temp) / "dump", Path(temp) / "proof.cpc"
        cmd = [args.solver, "-q", *args.solver_option, "--produce-proofs", "--check-proofs",
               "--check-proofs-complete", "--dump-proofs", "--proof-format-mode=cpc",
               "--proof-print-reference", source]
        try:
            with dump.open("wb") as output:
                solve = subprocess.run(cmd, stdout=output, stderr=log, timeout=args.timeout)
        except subprocess.TimeoutExpired:
            return "solver-timeout", 0
        if solve.returncode:
            return "solver-error", 0
        try:
            size = wrap(dump, proof, source, args.signature, name.startswith("LRA/"))
        except ValueError as error:
            log.write(str(error).encode() + b"\n")
            with dump.open("rb") as src:
                log.write(src.read(1024))
            return "bad-output", 0
        try:
            result = subprocess.run([args.ethos, "--require-proof-of-false", proof],
                                    stdout=subprocess.PIPE, stderr=log, timeout=args.timeout)
        except subprocess.TimeoutExpired:
            return "checker-timeout", size
        log.write(result.stdout)
        if result.returncode or result.stdout.strip() != b"correct":
            return "checker-error", size
    diagnostic.unlink()
    return "verified", size


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("manifest", "inputs", "results", "out", "solver", "ethos", "signature"):
        parser.add_argument(arg, type=Path)
    parser.add_argument("--split", choices=("dev", "holdout", "all"), required=True)
    parser.add_argument("--timeout", type=int, default=30, help="seconds per phase")
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--solver-option", action="append", default=[], metavar="FLAG",
                        help="repeat for each search option in the job, e.g. --solver-option=--no-cegqi-innermost")
    args = parser.parse_args()
    if min(args.timeout, args.workers) < 1:
        parser.error("workers and timeout must be positive")
    for attr in ("inputs", "solver", "ethos", "signature"):
        setattr(args, attr, getattr(args, attr).resolve(strict=True))
    rows = read(args.results, cohort(args.manifest, args.split))
    names = sorted(n for n, (status, _) in rows.items() if status == "unsat")
    if not names:
        parser.error("no UNSAT answers to check")
    args.hashes = {n: h for _, n, _, h in
                   (line.split("\t") for line in args.manifest.read_text().splitlines())}
    args.out.mkdir()
    counts = Counter()
    with (args.out / "checks.tsv").open("x") as report, ThreadPoolExecutor(args.workers) as pool:
        for name, (status, size) in zip(names, pool.map(partial(replay, args=args), names)):
            print(name, status, size, sep="\t", file=report, flush=True)
            counts[name.split("/")[0], status] += 1
    print(sorted(counts.items()))
    return int(any(status != "verified" for _, status in counts))


if __name__ == "__main__":
    raise SystemExit(main())
