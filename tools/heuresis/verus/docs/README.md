# Verus documentation

[Heuresis](../../README.md) / [Verus](../README.md)

The [charter](../README.md) defines the investigation. These documents are
maintained by hand; recorded observations retain their experiment dates and
solver revisions. The ledgers are evidence, not claims that current upstream
versions behave identically.

| document | purpose |
| --- | --- |
| [notes.md](notes.md) | The source notes' hypothesis register, with inherited claims distinguished from measurements here. |
| [directions.md](directions.md) | Research directions, source audits, the evidence supporting each candidate, and the proposals each direction owns. |
| [active-dev-branches.md](../../../../docs/active-dev-branches.md) | **Tachyon-level, shared with the other projects.** Every fork branch a proposal names, the cvc5 commit it carries, whether it compiles, and how to run an update pass. |
| [todo.md](todo.md) | Active experiments and separate agent and human priority rankings. |
| [progress.md](progress.md) | Current investigation progress and outstanding work. |
| [upstream-questions.md](upstream-questions.md) | Defects and design questions this project would raise with cvc5, held for a person to carry. |
| [ledger/README.md](ledger/README.md) | Evidence conventions and the experiment list. |
| [data/README.md](../reports/data/README.md) | Retained evidence, local raw data and how to recover artifacts. |
| [2026-09-14-baseline.md](ledger/2026-09-14-baseline.md) | Fixed corpus and initial solver comparison. |
| [2026-09-15-baseline-caveats.md](ledger/2026-09-15-baseline-caveats.md) | Configuration caveats in the initial baseline. |
| [2026-09-15-quantifier-controls.md](ledger/2026-09-15-quantifier-controls.md) | Quantifier option controls. |
| [2026-09-15-sat-and-instance-order.md](ledger/2026-09-15-sat-and-instance-order.md) | Explicit SAT backend and instance-order experiments. |
| [2026-09-15-z3-full-verus-options.md](ledger/2026-09-15-z3-full-verus-options.md) | The nine-option Verus z3 baseline. |
| [2026-09-15-attribution-stats.md](ledger/2026-09-15-attribution-stats.md) | Whole-set timing and counter evidence. |
| [2026-09-16-datatype-and-equality-controls.md](ledger/2026-09-16-datatype-and-equality-controls.md) | Datatype and equality-mode controls. |
| [2026-09-16-entailment-filtering.md](ledger/2026-09-16-entailment-filtering.md) | Instantiation evaluator experiments. |
| [2026-09-16-combined-central-equality-and-evaluator-off.md](ledger/2026-09-16-combined-central-equality-and-evaluator-off.md) | Combined equality and evaluator controls. |
| [2026-09-16-conflict-instantiation.md](ledger/2026-09-16-conflict-instantiation.md) | Conflict-instantiation cost and measured effects. |
| [2026-09-16-rebased-equality-and-evaluator-branches.md](ledger/2026-09-16-rebased-equality-and-evaluator-branches.md) | Repeated controls and two experimental branches. |
| [2026-09-16-bounded-eager-instantiation.md](ledger/2026-09-16-bounded-eager-instantiation.md) | Eager-instantiation losses and rescued gap cases. |
| [2026-09-16-eager-counters-and-timeout-sensitivity.md](ledger/2026-09-16-eager-counters-and-timeout-sensitivity.md) | Eager-module counters and longer-timeout comparisons. |
| [2026-09-17-central-ieval-segfault.md](ledger/2026-09-17-central-ieval-segfault.md) | Recorded central-equality and evaluator crash evidence. |
| [2026-09-17-self-contained-launcher-and-current-main.md](ledger/2026-09-17-self-contained-launcher-and-current-main.md) | Host deployment and current-main experiment provenance. |
| [2026-09-17-segfault-scope-and-failure-logging.md](ledger/2026-09-17-segfault-scope-and-failure-logging.md) | How many benchmarks the crash reaches, and the wrapper's failure reasons. |
| [2026-09-17-cvc5-1-4-0-release.md](ledger/2026-09-17-cvc5-1-4-0-release.md) | Both tracked configurations across the cvc5 1.4.0 release. |
| [2026-09-19-output-retention.md](ledger/2026-09-19-output-retention.md) | Raw-output retention correction: what was removed, and where it can be retrieved. |
