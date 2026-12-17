# Next experiments

Agent priorities after the [first pilot](ledger/2026-12-17-pilot.md).
The [iteration procedure](../README.md#one-autonomous-iteration) applies
to each task. The first holdout has been inspected. Apply the
[proof requirement](../README.md#proof-production) to every experiment.

1. **LRA · Find a proof-producing approach.** Following the
   [design preference](../README.md#design-preference), first test whether
   quantifier prefix structure can guide the order of ordinary CEGQI
   instantiations. Also explore whether both directions of the subsolver's
   elimination equivalence can be reconstructed with existing rules.
   Verify that the changed path runs during proof production and check
   its output against the original input. Keep the pilot fallback intact.
2. **LIA · Reduce the time per solved case.** Start with `psyco/091.smt2`,
   `094.smt2` and `174.smt2`. Inspect the remaining quantified integer
   and Boolean variables after preprocessing. Compare instantiation rounds
   and time spent on decisions and arithmetic. Test one change, repeat
   the family comparison, then check all LIA cases for regressions.
3. **LRA · Explain the regressions.** On the
   [reproduced losses](ledger/2026-12-17-pilot.md#answer-checks-and-regressions)
   `mjollnir2/formula_045.smt2` and `mjollnir1/formula_160.smt2`, compare
   subsolver calls and intermediate formula sizes with quick wins. Test a
   bounded attempt that safely returns to ordinary CEGQI on exhaustion.
   Track both preserved wins and recovered losses against default and chain.
4. **LRA · Validate the scope.** Rebuild default and the surviving branch
   cleanly at a fresh common revision. Run the solver regression suite.
   Check for additional independently generated, quantified LRA inputs
   before generalizing beyond Monniaux. Deduplicate against the manifest.
5. **LRA · Study wider blocks.** Follow the separate
   [midpoint observation](directions.md#real-bound-selection). Measure
   overlap with the selected branch before combining mechanisms.
