# Quantified linear arithmetic

[Heuresis](../README.md) / quant-arith · [Documentation](docs/README.md)

**Can experimental cvc5 branches beat the same revision at default settings
on quantified LIA and LRA?** This pilot gives an agent room to propose, build,
measure and discard small solver changes. No starting branch is required.

Start with [progress](docs/progress.md), then the [next experiments](docs/todo.md).
The [directions](docs/directions.md) explain the hypotheses. The
[ledger](docs/ledger/README.md) records each experiment, including failures.

## Scope

Use single-query SMT-LIB inputs with actual quantifiers and the exact
declarations `LIA` and `LRA`. Keep these logics separate. Verification workloads
in [Verus](../verus/README.md) have their own set, controls and goals.
Compare every branch to its unmodified cvc5 parent in the same mode.
Use `-q` for ordinary solving and `-q --produce-proofs` for proof-enabled
solving. No Verus flags or external solver enter the score.

The [first snapshot](docs/ledger/2026-12-17-pilot.md) has 415 LIA and 2,419
LRA inputs. Compare solved counts, new solves, lost solves, and PAR2 by logic
and family. For families that already solve completely, measure CPU time on
the same cases and repeat before drawing conclusions. Track experimental
branches separately from the history of unmodified cvc5.

## Design preference

Prefer local changes that fit existing solver interfaces and reuse proof
construction. When two approaches perform similarly, favor the one that
is easier to review, test and maintain.

Explore larger ideas on private branches when they could explain a
bottleneck or unlock a substantial gain. If a prototype works, try to
isolate the smallest change that retains the benefit. For any broader
redesign, explain what the local approach misses and weigh the additional
gain against the cost to other components and proof production.

## Proof production

**Preserve proof production.** Prefer changes that reuse existing cvc5
proof construction and the current Cpc rules. Identify how each new
inference will be justified before investing in an algorithm. Keep proof
requests effective. Disabling proofs, adding trust or accepting incomplete
derivations cannot count as an improvement.

For each promising branch, compare the parent and candidate with proofs
enabled on the same inputs. Include affected unsatisfiable cases, new
solves and regression cases. Check the emitted CPC proofs against the
original inputs with the pinned signature. Record failures, timeouts and
whether the changed algorithm actually ran. A fallback to the existing
proof-producing path can preserve support. Report any speedup confined to
ordinary solving separately. The [pilot check](docs/ledger/2026-12-17-proofs.md)
illustrates this distinction. The [full baselines](docs/ledger/2026-12-17-baselines.md)
measure solving first and replay the proof-enabled run's unsatisfiable
answers separately. Use [check_cpc.py](reports/check_cpc.py) to repeat the
replay. Count only complete proofs checked against the original inputs.

**A change to Cpc needs exceptional justification.** Before proposing it,
document the exact missing proof obligation, why existing rules or
elaboration in cvc5 cannot reasonably cover it, and the measured benefit
over the best approach that works with today's Cpc. Include regressions,
proof size and checking costs, the smallest signature change, and the
corresponding Logos verification work. Bring that case to the maintainer
for review. Keep autonomous experiments within the existing signature.

## One autonomous iteration

1. Read the last ledger entry and pick one question from the queue. Inspect
   individual cases and cvc5 counters first. Prefer one diagnostic option or
   a small private branch that could distinguish two explanations. Identify
   the [proof path](#proof-production) and any required changes.
2. Check the [launcher](../../../docs/job-launcher.md) status. Use the configured
   benchmark host when idle. Keep builds in an isolated checkout, leave the
   shared installation alone and give the launcher private binary copies.
   Record the source and binary hashes. Pin both builds to the same base,
   toolchain and dependencies.
3. Screen on the development split at three seconds. Run jobs serially.
   Use a fresh default when the base or conditions change and repeat a
   control near close decisions. Use `compare.py --paired` to compare CPU
   time on common solves. Check full path coverage, known answers,
   disagreements and error sidecars before ranking. Investigate failures
   immediately. A timeout rescue with unknown reference status needs checking.
4. Check proof production and inspect regressions before advancing a branch.
   Freeze a candidate before a longer comparison on reserved inputs. Once
   inspected, those inputs serve as regression tests. Further validation
   needs fresh evidence. Record the results even when the change loses.
5. Update the ledger, progress, directions and queue. Keep raw data on the
   host or in ignored scratch space. Leave review, external publication and
   upstream submissions to a person.

The [pilot record](docs/ledger/2026-12-17-pilot.md) gives the exact
commands and private branch locations. This workflow runs when an agent
takes up the queue. It does not install a scheduler.
