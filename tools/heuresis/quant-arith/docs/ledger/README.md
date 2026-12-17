# Experiment ledger

| Date | Question | Evidence |
| --- | --- | --- |
| [2026-12-17](2026-12-17-pilot.md) | When does nested elimination help? | Fixed split, repeated default, four option probes, two private branches and a longer holdout comparison |
| [2026-12-17](2026-12-17-proofs.md) | What happens when proofs are requested? | Source audit and 15 CPC checks of the original proof path |
| [2026-12-17](2026-12-17-baselines.md) | What does unmodified cvc5 solve at 30 seconds? | Both modes on 2,834 inputs, matched times and 1,531 verified CPC proofs |
| [2026-12-17](2026-12-17-screen.md) | Can we improve proof-enabled search locally? | Counters and repeated option probes for CEGQI and ITE lifting |
| [2026-12-17](2026-12-17-witness.md) | Can we satisfy a sentence before registering counterexamples? | Two private witness branches, independent SAT checks, CPC replay and arithmetic-state experiments |
| [2026-12-17](2026-12-17-search.md) | Can strategies guide CEGQI during search? | Active witnesses, successive instantiations, 30-second comparison and 1,760 verified refutations |

Append a dated record per investigation. Include the input manifest and split,
host, binary hashes, revisions, flags, job names, timeout, concurrency, scoring
command, family breakdown, losses and answer checks. Record
[proof support](../../README.md#proof-production), whether the new algorithm
ran in proof mode, Cpc changes if any, checker and signature revisions,
coverage and results. For a [broader redesign](../../README.md#design-preference),
record which interfaces change and what the extra complexity buys over a
local alternative. Mark untested configurations explicitly. State what the
measurements cannot distinguish. Preserve earlier records and link corrections. Follow the
[retention policy](../../../../../docs/maintenance.md#result-retention).
