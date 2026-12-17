# Research directions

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

| Private cvc5 branch | Revision | Change from the common base | Outcome |
| --- | --- | --- | --- |
| `ai-qa-unit-qe` | `4fe2dde0ef` | Require two consecutive one-variable blocks, +21/−1 lines | Net +83 development LRA. Two Scholl losses |
| `ai-qa-chain-qe` | `fab3c12a92` | Require three such blocks, +32/−1 lines | Net +84 development and +14 held-out LRA. One loss in each split |

A narrower condition avoided some losses from global nested elimination.
It still permits expensive eliminations. Identify which intermediate
formula or subsolver call consumes the budget. Any fallback must preserve
ordinary CEGQI registration and use only sound, completed eliminations.
These are local prototypes. See the [build record](ledger/2026-12-17-pilot.md#artifacts-and-reproduction).

## Cost of integer instantiations

**LIA.** The pilot has no default timeouts. Almost all of its development
CPU time goes to `psyco`. Measure changes in instantiation rounds, cost per
round and absolute seconds. The first integer bound experiment increased
CPU time. The role of Boolean choices and nested `ite` terms remains open.

## Real bound selection

**LRA.** Disabling midpoints gained 18 development solves and lost two.
Most gains came from the wider Monniaux blocks. Test whether the cost of
constructing and rewriting larger terms predicts the effect before trying
to combine this with nested elimination.
