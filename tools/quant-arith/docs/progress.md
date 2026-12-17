# Quantified arithmetic progress

**First finding.** On the [2026-12-17 pilot](ledger/2026-12-17-pilot.md),
selecting nested quantifier elimination for chains of single-variable
blocks gained 15 LRA solves and lost one on 459 held-out inputs at 30 s.
Fourteen gains came from one generator. LIA was already solved completely.

**Proof status.** All timings and solve counts below use ordinary solving.
Both branches use the original algorithm when proofs are requested. In the
[five-input check](ledger/2026-12-17-proofs.md), both produced identical
CPC proofs to default and Ethos verified all 15 derivations against the
inputs. No proof-enabled speedup has been demonstrated.

## Unmodified cvc5

Each row measures the same default command (`-q`) on a fixed snapshot,
split and wall limit. Keep different protocols separate. PAR2 is the sum
of CPU seconds on solved inputs plus twice the wall limit per unsolved
input. Lower is better.

| Date | Revision | Split | Limit | LIA solved | LIA PAR2 | LRA solved | LRA PAR2 |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| [2026-12-17](ledger/2026-12-17-pilot.md) | `7499df5118` | dev | 3 s | 325/325 | 65.36 | 1,446/1,960 | 3,172.78 |
| [2026-12-17](ledger/2026-12-17-pilot.md) | `7499df5118` | holdout | 30 s | 90/90 | 11.58 | 368/459 | 5,590.92 |

## Private branch experiments

Each comparison uses the matching default row above. The
[ledger](ledger/2026-12-17-pilot.md) includes the repeat, option controls,
regressions and artifacts. No change has been submitted upstream.

| Branch | Split | Limit | LRA solved | Gained | Lost | LRA PAR2 | LIA solved |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [unit](directions.md#nested-elimination) | dev | 3 s | 1,529 | 86 | 3 | 2,702.12 | 325 |
| [chain](directions.md#nested-elimination) | dev | 3 s | 1,530 | 85 | 1 | 2,695.88 | 325 |
| [chain](directions.md#nested-elimination) | holdout | 30 s | 382 | 15 | 1 | 4,740.08 | 90 |

The holdout now serves as a regression set. It shares benchmark families
with development. Testing another generator or a new independent snapshot
would establish how far the result travels.
