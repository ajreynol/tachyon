# Heuresis

Where can cvc5 solve more quantified formulas or solve them faster?
Heuresis (εὕρεσις, *finding out*) investigates that question on two
benchmark sets. Each track keeps its own baseline, priorities and evidence.

| Track | Comparison | Current work | Evidence |
| --- | --- | --- | --- |
| [Verus](verus/README.md) | cvc5 against z3 with the recorded Verus options on a fixed verification corpus | [Progress](verus/docs/progress.md) · [Queue](verus/docs/todo.md) | [Directions](verus/docs/directions.md) · [Ledger](verus/docs/ledger/README.md) |
| [quant-arith](quant-arith/README.md) | Experimental cvc5 against its unmodified parent in the same proof mode, scored separately for quantified LIA and LRA | [Progress](quant-arith/docs/progress.md) · [Queue](quant-arith/docs/todo.md) | [Directions](quant-arith/docs/directions.md) · [Ledger](quant-arith/docs/ledger/README.md) |

## Choosing a track

**Verus** starts from cases where z3 is faster. Use the
[gap report](https://ajreynol.github.io/tachyon/heuresis/) to inspect a
comparison and the [published queue](https://ajreynol.github.io/tachyon/heuresis/queue.html)
to see the maintainer's and agent's rankings side by side.
The [Verus documentation](verus/docs/README.md) links those findings to
experiments and proposals.

**Quant-arith** starts from default cvc5. Follow the
[iteration guide](quant-arith/README.md#one-autonomous-iteration) to try a
change on the benchmark host, measure gains and losses, and record the
result even if the branch is discarded. Prefer local changes and preserve
proof production. Any change to Cpc needs
[exceptional justification](quant-arith/README.md#proof-production).
The [arithmetic documentation](quant-arith/docs/README.md) tracks the
results for each logic.

## Running experiments

Use Tachyon's [shared launcher](../../docs/job-launcher.md) with the
[configs](../../job_launcher/configs) for the chosen track. Verus uses
`quant-*` with `QUANT_DIR`. Quant-arith uses `qa-*` with `QARITH_DIR`.
Write solve results and error files to `~/analysis/ai-data/` on the
benchmark host. For runs outside the launcher, use the solve drivers in
`~/bin/heuresis/` so they use the same directory. Retrieve a run with
`job_launcher/fetch JOB_NAME`.

Keep comparisons within the same track, corpus, timeout and proof mode.
Record the revisions and commands in that track's dated ledger, then update
its progress and queue. Follow the shared
[retention policy](../../docs/maintenance.md#result-retention) for raw output.

Each track owns its `docs/`, `reports/` and `tests/`. The project-level
[site entry point](reports/build) publishes the Verus report at its existing
address. The figures on that page cover Verus alone.
