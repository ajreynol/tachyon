# 2026-09-29 — `--jh-rlv-inst` on central mode, repeated, and on `best`

**Goal 3, the follow-up to [central-combinations](2026-09-29-central-combinations.md)
(S21 (a) and (b) in [`todo.md`](../todo.md)).** The +13 that `ai-jhRlvInst`
added to central mode was a single run. This runs it and its control a second
time, then adds `--ieval=off` to both to make the `best` configuration.
**Complete**: 4 runs, one each.

## 1. What was asked

Does `--jh-rlv-inst`'s gain over central mode repeat? And does the branch still
add anything on top of `best`, the strongest configuration measured, which is
central mode with `--ieval=off`?

## 2. What was run

[`ai-jhRlvInst@936b1636ad`](https://github.com/ajreynol/cvc5/commit/936b1636ad7d441f4353368c4dfe4a596150c040),
the same build as the previous entry, still installed in the branch-sweep build
directory. Its `--show-config` hash was re-verified and each arm's options were
smoke-tested. A driver script on the host ran the four arms back to back. Each
ran `solve_dir_rec_par_cvc5 -t 30 w6-cvc5 cvc5_solve.sh quant-092926-w6-<arm>
<options>`. This was the first run with the
wrapper that logs empty-output crashes; it logged none.

| run | options added to the reference |
| --- | --- |
| `jh-central-r2` | `--ee-mode=central` |
| `jh-central-combo-r2` | `--jh-rlv-inst --ee-mode=central` |
| `jh-best` | `--ee-mode=central --ieval=off` |
| `jh-best-combo` | `--jh-rlv-inst --ee-mode=central --ieval=off` |

## 3. The set

`quant-07-25`, 6124 benchmarks, 30 s, one arm at a time on the idle host.

## 4. What came back

Read with [`arms`](../../reports/arms). No run crashed or disagreed with the
reference on sat versus unsat.

**The repeat.** Against central mode alone on the same binary:

| run | gained | lost | net | Δ PAR2 |
| --- | ---: | ---: | ---: | ---: |
| first, 2026-09-29 | +19 | −6 | **+13** | −1.8% |
| second | +16 | −7 | **+9** | −1.2% |

The control reproduced itself at +1 / −2. The combination drifted by +0 / −5
between its two runs, which is inside the band but all in one direction.

**On `best`.** Against `best` on the same binary, `--jh-rlv-inst` is **+32 /
−9, net +23**, with PAR2 **33570.2** against 34581.1 (−2.9%). Against the
register's 5576 anchor:

| run | gained | lost | net | unknown | PAR2 |
| --- | ---: | ---: | ---: | ---: | ---: |
| `--ee-mode=central --ieval=off` | +83 | −25 | +58 | 28 | 34581.1 |
| `--jh-rlv-inst --ee-mode=central --ieval=off` | **+105** | −24 | **+81** | 24 | **33570.2** |

**`best`'s two known segfaults appear here as timeouts.** They are the
benchmarks in the [2026-09-17 diagnosis](2026-09-17-central-ieval-segfault.md).
On the idle host one of them crashes after 25.6 s, and at 56 benchmarks in
parallel both passed the 30 s limit first, as the 2026-09-17 entry recorded at
this timeout.

## 5. What it settled

**The gain repeats: `--jh-rlv-inst` adds 9 to 13 solves on top of central mode,
above the noise band in both runs.** **On `best` it adds twice as much**, +23,
and it gives the lowest PAR2 this project has recorded on this build directory,
33570.2. So the branch's effect grows rather than shrinks as the configuration
gets stronger. **`ai-jhRlvInst` is now the register's first branch with a
repeated, measured case for a proposal on top of the best configuration.**

## 6. What it did not settle

The `best`-plus-branch arm is one run; its +23 has not been repeated. How the
branch's mechanism depends on central mode is a source question, S21 (c). The
register cannot recommend any configuration containing `best` until its
segfault is fixed (S10), which is a property of `best` and not of the branch.
The branch has not been run against current `main`: its tip carries a pin from
2026-09-22.
