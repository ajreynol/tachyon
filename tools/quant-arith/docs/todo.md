# Next experiments

Agent priorities after the [full baselines](ledger/2026-12-17-baselines.md)
and [proof-enabled screens](ledger/2026-12-17-screen.md).
The [iteration procedure](../README.md#one-autonomous-iteration) applies
to each task. The first holdout has been inspected. Apply the
[proof requirement](../README.md#proof-production) to every experiment.

1. **LRA · Trace selective parent eligibility.** Compare `mjollnir1`
   050 and 094 and `mjollnir2` 015 against the repeated losses in
   groups 1 and 2. Measure [activity and dependency lemmas](directions.md#scheduling-ordinary-instantiations)
   before the first useful parent visit. Test one local scheduling change
   only if this identifies a condition that distinguishes wins from
   losses. Preserve the normal instantiation proof and verify new solves.
2. **LIA · Test selective ITE lifting.** Count the
   [two rewrite triggers](directions.md#cost-of-integer-instantiations)
   in `psyco/091.smt2`, `094.smt2` and `174.smt2`. Compare one local
   change with both default and no lifting on the complete 415 inputs.
   Repeat in reverse order, measure CPU on common solves in each mode
   and check LRA for regressions. Fall back to studying integer variable
   order if the development savings do not hold.
3. **LRA · Explain the regressions.** On the
   [reproduced losses](ledger/2026-12-17-pilot.md#answer-checks-and-regressions)
   `mjollnir2/formula_045.smt2` and `mjollnir1/formula_160.smt2`, compare
   subsolver calls and intermediate formula sizes with quick wins. Test a
   bounded attempt that safely returns to ordinary CEGQI on exhaustion.
   Track both preserved wins and recovered losses against default and chain.
   Keep the existing proof fallback unless both directions of the
   elimination equivalence can be reconstructed with existing rules.
4. **LRA · Validate the scope.** Rebuild default and the surviving branch
   cleanly at a fresh common revision. Run the solver regression suite.
   Check for additional independently generated, quantified LRA inputs
   before generalizing beyond Monniaux. Deduplicate against the manifest.
5. **LRA · Study wider blocks.** Follow the separate
   [midpoint observation](directions.md#real-bound-selection). Measure
   overlap with the selected branch before combining mechanisms.
