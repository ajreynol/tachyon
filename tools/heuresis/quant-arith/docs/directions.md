# Research directions

Use [the 30-second baselines](ledger/2026-12-17-baselines.md) to choose
targets. The following tests keep the existing proof rules. Run each
change separately and measure proof-enabled performance against the
proof-enabled parent.

## Strategies during CEGQI search

[Search](ledger/2026-12-17-search.md) defers the counterexample lemma
until the formula is active. A validated strategy can discharge an
individual obligation. An opposite-polarity strategy can only propose
a standard instantiation for its leading block. Later rounds can
use earlier Skolem terms. This preserves ordinary proof production.
A traversal of the formula DAG replaces the syntax limits in parts.

The strongest evidence is for these successive instantiations on
alternating LRA. The open problem is how often to try them. Some
SAT inputs that defeat both strategy templates expose many more
obligations during ordinary CEGQI. Count failed calls and time spent
constructing constraints separately from changes in search order.

## Early SAT checks with separate arithmetic solvers

**LRA.** The [witness experiments](ledger/2026-12-17-witness.md) are
the first branches here to improve solve count with proofs on.
Before registering a counterexample lemma, try to construct terms for
the existential variables using only preceding universal inputs. A
second solver must rule out every counterexample to the concrete
strategy. Failure returns to ordinary CEGQI. No new inference enters
the main solver.

| Branch | Revision | Validation | Development LRA, proofs on |
| --- | --- | --- | --- |
| [`ai-qa-early`](https://github.com/ajreynol/cvc5/tree/ai-qa-early) | `aca5cfaf97` | Split on each universal's sign using ITEs | +90, −2 |
| [`ai-qa-parts`](https://github.com/ajreynol/cvc5/tree/ai-qa-parts) | `f2948a7d1d` | Represent each universal as the difference of two nonnegative values | +113, −0 |

The current template commits to a single disjunct wherever it uses a
disjunction. Measure how often splitting on one guard would cover the
remaining satisfiable cases. Keep the independent counterexample check.
For LIA, fractional witnesses are insufficient. Try an integer-only
template on genuinely alternating formulas before generalizing.

**Opposite polarity.** The [search experiment](#strategies-during-cegqi-search)
now uses these terms. Keep UNSAT dependent on a complete derivation
from the original assertions.

**Solver state.** Distinguish reset cost, retained learning and the
cost of simultaneously active facts. The [snapshot replay](ledger/2026-12-17-witness.md#what-the-state-experiment-shows)
favored reuse after pop. Measure the effect of retaining unrelated
active arithmetic facts separately, including conflict-heavy examples.
Check whether `CegInstantiator::processAssertions` spends significant
time scanning facts and equality classes belonging to other obligations.

## Scheduling ordinary instantiations

**LRA.** At 30 seconds default still misses 243 of 600 inputs in
`mjollnir1` and `mjollnir2`. On the development split, 74 cases solved
by chain within three seconds still time out on default at 30 seconds.
This gives us a set of deep, alternating formulas to diagnose. The
different budgets make this unsuitable as a branch score.

In cvc5 `7499df5118`, `InstStrategyCegqi::reset_round` removes active
parents with active children by default. `check` iterates over the
remaining quantifiers. A sort cannot help if only one survives.

1. Count active and eligible quantifiers per round, successful
   instantiations, and parent/child dependency lemmas. Compare the
   three-second wins with the two [reproduced losses](ledger/2026-12-17-pilot.md#answer-checks-and-regressions).
2. Use the [parent probe](ledger/2026-12-17-screen.md) to trace the
   first useful parent instantiation in a repeatable win. Look for a
   difference from the loss on `mjollnir2/formula_045.smt2`, where
   removing the filter more than tripled dependency lemmas.
3. If useful, try one local change in `inst_strategy_cegqi.cpp`. Allow
   the nearest active parent an extra turn after repeated unproductive
   rounds on a singleton chain. Keep the normal child visits, standard
   instantiation proof and completeness checks. Drop this idea if the
   stalls never occur or earlier visits only add work.

## Nested elimination

**LRA.** Quantifiers with many alternations and small blocks may be easier
to eliminate inside out. The [pilot](ledger/2026-12-17-pilot.md) motivates
trying this selectively. Both prototypes examine the quantifiers after
rewriting. They leave the arithmetic solver and preprocessing defaults alone.

**Proof limitation.** Both branches bypass the new selection when proofs
are requested. The pinned nested QE implementation uses a trusted lemma.
Keep these as ordinary-solving experiments. To extend the improvement to
proof production, first show how to derive the elimination equivalence
with existing Cpc rules or use the heuristic to guide an already supported
inference. See the [proof check](ledger/2026-12-17-proofs.md) and
[project rule](../README.md#proof-production).

| cvc5 branch | Revision | Change from the common base | Outcome |
| --- | --- | --- | --- |
| `ai-qa-unit-qe` | `4fe2dde0ef` | Require two consecutive one-variable blocks, +21/−1 lines | Net +83 development LRA. Two Scholl losses |
| [`ai-qa-chain-qe`](https://github.com/ajreynol/cvc5/tree/ai-qa-chain-qe) | `fab3c12a92` | Require three such blocks, +32/−1 lines | Net +84 development and +14 held-out LRA. One loss in each split |

A narrower condition avoided some losses from global nested elimination.
It still permits expensive eliminations. Identify which intermediate
formula or subsolver call consumes the budget. Any fallback must preserve
ordinary CEGQI registration and use only sound, completed eliminations.
These are local prototypes. See the [build record](ledger/2026-12-17-pilot.md#artifacts-and-reproduction).

## Cost of integer instantiations

**LIA.** All 415 cases solve. The 188 `psyco` inputs account for 76.98 of
78.87 ordinary CPU seconds. In the source, `091`, `094` and `174` contain
139, 120 and 77 `ite` occurrences respectively, compared with seven in
the quick `002`. Check how much structure survives rewriting. Separate
time spent on Boolean decisions and arithmetic from the number of
instantiation rounds. The [first counters](ledger/2026-12-17-screen.md)
show fewer instantiations without lifting on 091 and 094. Disabling
conditional splitting made no difference to the counts.

In `QuantifiersRewriter::computeProcessTerms2`, the default simple mode
lifts an equality over an ITE if a branch already matches the opposite
side or if both sides of a branch equality are constants. Count those
two triggers separately. Try skipping one trigger on quantified integer
equalities where the same ITE occurs more than once. Compare against
both default and no lifting. Keep the existing rewrite and proof
generator for all retained lifts.

If integer substitution dominates, test prioritizing variables with a
simple defining equality inside the integer group in
`ceg_instantiator.cpp`. `registerCounterexampleLemma` registers auxiliary
variables including ITE skolems. Keep reals ahead of integers and use
the existing `d_var_order_index` mapping back to binder order in
`doAddInstantiation`. Check that the ordering actually changes and
repeat the full family before crediting a small time difference.

## Real bound selection

**LRA.** Disabling midpoints gained 18 development solves and lost two.
Only three of the 18 gains remain timeouts for default at 30 seconds.
Use those cases to measure term growth, coefficient sizes and time
spent rewriting versus the number of instantiations. Try breaking ties
among equally good bounds in `ceg_arith_instantiator.cpp` by the size of
the resulting term. Reject it if the relevant ties are too rare.

Keep midpoints for strict real bounds. In the pinned
`src/smt/set_defaults.cpp`, full-strict proofs force midpoints on and
integer and real infinity off. The pilot's virtual-term options are
diagnostics for ordinary solving. A useful alternative must run with
proofs and use the existing arithmetic and instantiation derivations.
