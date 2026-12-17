# Next experiments

Agent priorities after the [search experiment](ledger/2026-12-17-search.md).
The [iteration procedure](../README.md#one-autonomous-iteration) applies
to each task. The first holdout has been inspected. Apply the
[proof requirement](../README.md#proof-production) to every experiment.

1. **LRA · Recover the two persistent SAT regressions.** Trace
   `mjollnir1/formula_162.smt2` and `mjollnir5/formula_115.smt2`.
   Compare last-call registration without probes, a failed probe, and
   continued synthesis on Skolem-dependent formulas. Check the cost to
   the 229 new refutations over parts before narrowing eligibility.
2. **LRA · Validate search independently.** Rebuild the parent, parts
   and `ai-qa-search` cleanly on a current common base. Run the full
   solver regression suite. Test another family with alternation and
   formulas requiring different disjuncts on opposite sides of a guard.
   Repeat in reverse order. Check sensitivity to the 80 ms budgets
   and repeat the full CPC replay.
3. **LRA · Measure active arithmetic state.** Instrument time spent
   scanning facts versus solving arithmetic in group 1 input 018 and
   group 2 input 045. Include conflicts and compare equal workloads
   before proposing any architectural change.
4. **LIA · Test selective ITE lifting.** Count the
   [two rewrite triggers](directions.md#cost-of-integer-instantiations)
   in `psyco/091.smt2`, `094.smt2` and `174.smt2`. Compare one local
   change with both default and no lifting on the complete 415 inputs.
   Repeat in reverse order, measure CPU on common solves in each mode
   and check LRA for regressions. Fall back to studying integer variable
   order if the development savings do not hold.
5. **LRA · Trace selective parent eligibility.** Compare `mjollnir1`
   050 and 094 and `mjollnir2` 015 against the repeated losses in
   groups 1 and 2. Measure [activity and dependency lemmas](directions.md#scheduling-ordinary-instantiations)
   before the first useful parent visit. Test one local scheduling change
   only if this identifies a condition that distinguishes wins from
   losses. Preserve the normal instantiation proof and verify new solves.
6. **LRA · Explain the nested QE regressions.** On the
   [reproduced losses](ledger/2026-12-17-pilot.md#answer-checks-and-regressions)
   `mjollnir2/formula_045.smt2` and `mjollnir1/formula_160.smt2`, compare
   subsolver calls and intermediate formula sizes with quick wins. Test a
   bounded attempt that safely returns to ordinary CEGQI on exhaustion.
   Track both preserved wins and recovered losses against default and chain.
   Keep the existing proof fallback unless both directions of the
   elimination equivalence can be reconstructed with existing rules.
7. **LRA · Study wider blocks.** Follow the separate
   [midpoint observation](directions.md#real-bound-selection). Measure
   overlap with the selected branch before combining mechanisms.
