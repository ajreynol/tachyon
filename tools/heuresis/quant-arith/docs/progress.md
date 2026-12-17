# Quantified arithmetic progress

**Try `ai-qa-search` first.** The [search experiment](ledger/2026-12-17-search.md)
kept all 123 previous SAT gains against default. It also used the opposite
strategy to choose instantiation terms during search. CEGQI can now follow
a sequence of moves across several quantifier blocks using existing proofs.

| 30 s with proofs | LRA solved | SAT | UNSAT | LRA PAR2 s | LIA solved |
| --- | ---: | ---: | ---: | ---: | ---: |
| Default | 1,853/2,419 | 588 | 1,265 | 34,716.66 | 415/415 |
| [Parts](https://github.com/ajreynol/cvc5/tree/ai-qa-parts) | 1,974/2,419 | 709 | 1,265 | 27,317.11 | 415/415 |
| Search `8a3cb2c59c` | 2,201/2,419 | 707 | 1,494 | 13,655.60 | 415/415 |

Against parts, search gained 230 cases and lost three. **229 of the gains
were UNSAT.** Ethos checked all 1,760 refutations across both logics with
the existing Cpc signature. Two [SAT regressions](ledger/2026-12-17-search.md#regressions)
persisted at 42 seconds. All net gains against default came from Monniaux
on the known regression set. See the [follow-ups](todo.md).

## Original witness experiment

The [preemptive witness check](ledger/2026-12-17-witness.md)
on cvc5 branch `ai-qa-parts` improved proof-enabled LRA by
121 solves at 30 seconds. It tries explicit existential choices in two
quantifier-free arithmetic subsolvers before starting ordinary CEGQI.
No Cpc changes were needed.

| Proof-enabled comparison | Default LRA | Parts LRA | Won | Lost | LIA both |
| --- | ---: | ---: | ---: | ---: | ---: |
| Development, 3 s | 1,446/1,960 | 1,559/1,960 | 113 | 0 | 325/325 |
| Full set, 30 s | 1,853/2,419 | 1,974/2,419 | 124 | 3 | 415/415 |

LRA PAR2 fell 21.3% on the full run. Ethos verified all 1,531
refutations. Z3 independently checked witnesses for all 123 new SAT
answers. All gains came from Monniaux. Both binaries solved the three
losses and one extra unsat case on lower-load reruns. These are results
on a known regression set. See the [follow-ups](todo.md).

## Full 30-second baselines

On the [combined regression set](ledger/2026-12-17-baselines.md),
unmodified cvc5 `7499df5118` solved exactly the same cases in both modes.
The times are user CPU seconds summed over those solves. Separate Ethos
replays verified every unsat answer with the existing Cpc signature.

| Logic | Solved in both modes | Default CPU s | With proofs CPU s | Verified CPC |
| --- | ---: | ---: | ---: | ---: |
| LIA | 415/415 | 78.87 | 109.52 | 266/266 |
| LRA | 1,853/2,419 | 685.00 | 756.66 | 1,265/1,265 |

Optimize LIA time on `psyco`, which accounts for 104.71 of 109.52
proof-enabled seconds. Prioritize LRA solve count on Monniaux, which
accounts for 548 of 566 timeouts. Check the other families for losses.

## Proof-enabled development at three seconds

The [two passes](ledger/2026-12-17-screen.md) used opposite job orders.
Default solved all 325 LIA inputs in 86.31 and 87.19 CPU seconds and
1,445 and 1,446 of 1,960 LRA inputs. Every unsat input from each
configuration has a verified CPC replay with that setting.

- **LIA** · Disabling ITE lifting saved 2.4% and 3.5% with all cases
  still solved. Test a [selective rewrite](directions.md#cost-of-integer-instantiations)
  and check the full LIA set. No LRA gains repeated.
- **LRA** · Allowing all active parents had 11 repeatable gains and
  12 repeatable losses. Nine gains time out even at 30 seconds on
  default. Investigate [selective scheduling](directions.md#scheduling-ordinary-instantiations)
  before considering a change to the filter.

## Ordinary pilot controls

Each row measures the same default command (`-q`) on a fixed snapshot,
split and wall limit. Keep different protocols separate. PAR2 is the sum
of CPU seconds on solved inputs plus twice the wall limit per unsolved
input. Lower is better.

| Date | Revision | Split | Limit | LIA solved | LIA PAR2 | LRA solved | LRA PAR2 |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| [2026-12-17](ledger/2026-12-17-pilot.md) | `7499df5118` | dev | 3 s | 325/325 | 65.36 | 1,446/1,960 | 3,172.78 |
| [2026-12-17](ledger/2026-12-17-pilot.md) | `7499df5118` | holdout | 30 s | 90/90 | 11.58 | 368/459 | 5,590.92 |

## Earlier nested-QE experiments

The two original nested-QE branches below use the matching ordinary
control above. Both [fall back](ledger/2026-12-17-proofs.md) when proofs
are requested. The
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
