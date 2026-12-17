# 2026-12-17 · Default cvc5 with and without proofs

**Question.** Where is there room to improve after 30 seconds, and
how much of the proof-enabled result can we verify against the inputs?

## Protocol

Use the [pilot snapshot and binary](2026-12-17-pilot.md#artifacts-and-reproduction)
on dev1. I checked all 2,834 file digests against the manifest before
running. The `all/` tree combines development and the already inspected
holdout. It is a regression set. Use independent inputs for future
claims about generalization.

Both jobs used the same unmodified cvc5 `7499df5118` binary. The launcher
ran them serially with 56 workers and a 30-second wall limit per input.
The ordinary job used `-q`. The second added only `--produce-proofs`.
Printing proofs and checking them are separate operations. Compare future
candidates within each mode. A single pair gives only a first estimate of
the timing difference.

## Paired results

Both runs solved **exactly the same cases**. Neither reported unknown,
contradicted a known answer or produced a launcher error. I checked both
complete result sets against the manifest and verified both archived
executables against the pilot SHA-256. Times below sum GNU time's user
seconds on common solves. PAR2 adds 60 seconds per timeout.

| Logic | Solved | Sat | Unsat | Ordinary CPU s | With proofs CPU s | Change | Ordinary PAR2 | With proofs PAR2 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| LIA | 415/415 | 149 | 266 | 78.87 | 109.52 | +38.9% | 78.87 | 109.52 |
| LRA | 1,853/2,419 | 588 | 1,265 | 685.00 | 756.66 | +10.5% | 34,645.00 | 34,716.66 |

| Family | Solved | Timeouts | Ordinary CPU s | With proofs CPU s |
| --- | ---: | ---: | ---: | ---: |
| LIA · psyco | 188/188 | 0 | 76.98 | 104.71 |
| LIA · other three families | 227/227 | 0 | 1.89 | 4.81 |
| LRA · Monniaux 1 | 190/300 | 110 | 89.64 | 95.57 |
| LRA · Monniaux 2 | 167/300 | 133 | 3.52 | 5.81 |
| LRA · Monniaux 3 | 203/300 | 97 | 122.18 | 135.65 |
| LRA · Monniaux 4 | 294/300 | 6 | 34.09 | 36.76 |
| LRA · Monniaux 5 | 216/300 | 84 | 139.63 | 145.46 |
| LRA · Monniaux 6 | 182/300 | 118 | 143.29 | 150.98 |
| LRA · scholl-smt08 | 356/374 | 18 | 151.64 | 182.51 |
| LRA · keymaera | 222/222 | 0 | 0.98 | 3.64 |
| LRA · tptp | 23/23 | 0 | 0.03 | 0.28 |

## CPC coverage

I replayed every proof-enabled unsat answer using the
[pilot reference procedure and pinned Ethos and Cpc hashes](2026-12-17-proofs.md#reproduction).
Each replay enabled `--check-proofs --check-proofs-complete` and dumped
reference-aware CPC. Ethos had to exit successfully with a complete
verdict and a proof of false. There were 12 workers and a separate
30-second limit each for generation and checking. No Cpc changes were
needed. This measures the default proof mode, without forcing
`--proof-mode=full-strict`.

| Logic | Verified against input | Failed or timed out | Total CPC body bytes | Largest body |
| --- | ---: | ---: | ---: | ---: |
| LIA | 266/266 | 0 | 12,966,851 | 1,171,163 |
| LRA | 1,265/1,265 | 0 | 172,061,010 | 8,515,226 |

The replay rows match the set of unsat answers exactly, including
`LRA/scholl-smt08/RND/RND_6_35.smt2`, the only solved input with
unknown reference status. This is evidence for the unmodified solver.
SAT answers and timeouts have no refutation to check.

## Where default runs out of time

All 566 ordinary timeouts are LRA. Of those, 276 are marked unsat,
109 sat and 181 unknown. The longer budget recovers 39 development
timeouts compared with three seconds and loses no solves. The original
30-second holdout and the corresponding subset of this run solve the
same cases.

Two cross-checks help rank hypotheses. Among the development wins at three
seconds, default still times out at 30 seconds on 74 of 85 chain wins
(50 in `mjollnir1`, 24 in `mjollnir2`), but on only three of 18 wins
from disabling midpoints (`mjollnir5` 017 and 225, `mjollnir6` 206).
These intersections identify diagnostic inputs. They compare unequal
budgets and say nothing about the performance of chain in proof mode.

## Reproduction

The [launcher log](../../../../../job_launcher/log.txt) gives job commands.
The input root is `~/analysis/qarith-121726` on dev1. The manifest SHA-256
is `00ab1f5958d37df77cc94f5cd4702e3a34207caba0e013da9b3ffb79d48dc29c`.
Use the [pilot paths](2026-12-17-pilot.md#artifacts-and-reproduction)
for binaries and raw results. The driver, wrapper and timer are unchanged.
To rebuild the combined tree in a fresh location, use
[cohort.py](../../reports/cohort.py) with `--include-all` and verify
the manifest. Set `QARITH_DIR` to its `all/` directory,
`QARITH_SUFFIX=-all30`, `QARITH_TIMEOUT=30` and `QARITH_BIN` to the
private binary. Use `job_launcher/submit qa-default.conf qa-produce.conf`
with that site file. Give reruns unique names.

| Artifact | SHA-256 |
| --- | --- |
| Results for `qa-121726-default-all30` | `b6475a96b62398834f6157d617ec4eac4cc79ef54be8a8cf90535c46ae499856` |
| Results for `qa-121726-produce-all30` | `c3795d562039cd2a12452cf36556b26e9a7282c4e2547633179814f0b6fcece6` |
| `cpc-all30/checks.tsv` under the input root | `6febc31adb724cb64bd81a06ccb57616ff7c7ccbb1ca60b332d921b6c3197b43` |

To recompute the tables from the original jobs, run in Bash from the
repository root with the launcher configured for dev1.

```bash
mkdir -p scratch/arith
scp dev1:analysis/qarith-121726/manifest.tsv scratch/arith/
job_launcher/fetch -d scratch/arith qa-121726-{default,produce}-all30
p=scratch/arith/results-cvc5_solve.sh-qa-121726
python3 tools/heuresis/quant-arith/reports/compare.py --split all --timeout 30 --families --paired --changes \
  scratch/arith/manifest.tsv "$p"-{default,produce}-all30.txt
```

To repeat the proof check, use [check_cpc.py](../../reports/check_cpc.py)
and [compare.py](../../reports/compare.py) together on dev1. The output
directory must be new. Each row in `checks.tsv` gives the input, outcome
and CPC body bytes (zero if unavailable). The script verifies input hashes
and retains diagnostics for failures in `INPUT.log`. It discards temporary
proofs and exits unsuccessfully if any replay fails.

```bash
cd ~/analysis/qarith-121726
ulimit -c 0
ulimit -f 524288
job=qa-121726-produce-all30
python3 baseline-tools/check_cpc.py --split all --workers 12 --timeout 30 \
  manifest.tsv all ~/analysis/ai-data/results-cvc5_solve.sh-$job.txt cpc-repeat \
  ~/analysis/binaries/qa-7499df5118-$job ~/bin/ethos solver/proofs/eo/cpc/Cpc.eo
```
