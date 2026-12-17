# 2026-09-29 — R10's branches on top of central equality

**Goal 3, the first combination runs (S16 in [`todo.md`](../todo.md)).** The
two positive R10 branches, each run with `--ee-mode=central`, the register's
one 🟢 option. Beside each run are central mode alone and the plain reference,
on the same binary. **Complete**: 6 runs, one each.

## 1. What was asked

The [overlap reading](2026-09-29-overlap-of-winning-arms.md) found R10 and R15
close to independent: `--inst-defer` shares only 23 of its 47 rescues with
central mode. That made these the first combinations with a measured reason to
beat both parts. The success criterion was set before the run: a combination
must beat central mode alone, on its own binary, by more than the ±5 noise band.

## 2. What was run

Both branch tips were unchanged since the
[branch sweep](2026-09-24-branch-sweep.md) measured them:
[`ai-instDefer@fed62ecb77`](https://github.com/ajreynol/cvc5/commit/fed62ecb7733092bb0a51bfb05bce07efbd53011)
and
[`ai-jhRlvInst@936b1636ad`](https://github.com/ajreynol/cvc5/commit/936b1636ad7d441f4353368c4dfe4a596150c040).
Each was built in the branch-sweep build directory, its `--show-config` hash
verified, and each arm's options smoke-tested, then three arms ran on that
binary. A driver script on the host ran them, as in the earlier waves. Each ran
`solve_dir_rec_par_cvc5 -t 30 w5-cvc5 cvc5_solve.sh quant-092926-w5-<arm>
<options>`.

```
-q --no-cbqi --user-pat=strict --sat-solver=cadical                                   # <branch>-reference
-q --no-cbqi --user-pat=strict --sat-solver=cadical --ee-mode=central                  # <branch>-central
-q --no-cbqi --user-pat=strict --sat-solver=cadical <branch option> --ee-mode=central  # <branch>-central-combo
```

## 3. The set

`quant-07-25`, 6124 benchmarks, 30 s, one arm at a time on the idle host.

## 4. What came back

Read with [`arms`](../../reports/arms). No run crashed or disagreed with any
other on sat versus unsat.

**Against the register's anchor**, the 5576 reference at `d7d5b948c1`, as
R10's other rows are:

| run | gained | lost | net | unknown | PAR2 |
| --- | ---: | ---: | ---: | ---: | ---: |
| `ai-instDefer`, no option | +4 | −5 | −1 | 5 | 39361.0 |
| `ai-instDefer --ee-mode=central` | +73 | −21 | +52 | 28 | 35729.7 |
| `ai-instDefer --inst-defer --ee-mode=central` | +89 | −31 | **+58** | 24 | 35400.7 |
| `ai-jhRlvInst`, no option | +5 | −6 | −1 | 5 | 39342.8 |
| `ai-jhRlvInst --ee-mode=central` | +73 | −22 | +51 | 28 | 35758.9 |
| `ai-jhRlvInst --jh-rlv-inst --ee-mode=central` | +84 | −20 | **+64** | 22 | **35131.2** |

The branches with no option reproduce the anchor within noise. Central mode
alone reproduces its register row, +73 / −19 and net +54 at
`d7d5b948c1` ([entry](2026-09-25-option-sweep-one-reference.md)), on both
binaries.

**Against central mode alone, on the same binary**, which is the success
criterion:

| combination | gained | lost | net | Δ PAR2 |
| --- | ---: | ---: | ---: | ---: |
| `--inst-defer --ee-mode=central` | +38 | −32 | **+6** | −0.9% |
| `--jh-rlv-inst --ee-mode=central` | +19 | −6 | **+13** | −1.8% |

## 5. What it settled

**`--jh-rlv-inst` composes with central mode, and its combination is the best
net result in the register.** It adds 13 solves to central mode, two and a
half noise bands, and cuts PAR2 by 1.8%. Alone it nets +10. So nearly all of its
own effect survives on top of central mode. **`--inst-defer` barely composes.**
It clears the noise band by one solve. It rescues 38 benchmarks central mode
cannot, as the overlap reading predicted, but it also loses 32 that central mode
solves. The overlap reading looked only at rescues, which is why it picked the
wrong winner. **R10's case for a proposal now rests on `ai-jhRlvInst`, not
`ai-instDefer`.**

## 6. What it did not settle

Whether `--ieval=off` adds on top: that makes the `best` configuration, which
segfaults on 2 benchmarks. Whether `--jh-rlv-inst` and `--inst-defer` stack:
they are separate branches, so that needs a merge. Whether the +13 survives a
repeat: every run here is one run.
