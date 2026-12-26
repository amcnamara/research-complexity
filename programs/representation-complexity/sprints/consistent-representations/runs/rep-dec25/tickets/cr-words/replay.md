# Counting the explicit squares for all shear words

**COINS · cr-words · simulation · 26 December 2026 UTC.** Repeated selectable forks and merges in the proposed family do **not** force superpolynomial size. For each length $n$, on one chronological tree, the following are upper bounds for one fixed list on all binary inputs. All edges of the compiled squares and the output sum are included.

| Update choices from the initial pair of ones, with output the final sum | Amplitudes | Total edges |
|---|---:|---:|
| Unit left and right shears | $`\le 1+9n`$ | $`O(n^6\log^4(n+1))`$ |
| Independent nonnegative real left and right strengths at each site | $`\le 1+9n`$ | $`O(n^{14})`$ |

The proof combines [the local variance calculation](words.md#a-local-exact-decomposition) at `eda58162255407edd832231d67d923a100fa4992`, [the normalized labels](ratios.md#removing-the-scales) at `8b6d0ca50bb5abd4022065a69bf398527d230ee3` and the sparse count below. The bounds improve on directly applying the dense estimate (1). They are sufficient for the polynomial question. I have no claim of optimality.

## Which pairs of labels connect?

Let $K$ be the maximum number of possible normalized labels in either direction at any cut, and $r$ the maximum state count. At time $t$, choose a bit, an incoming forward label $`p_{t-1}`$ and an outgoing backward label $`q_t`$. These three choices determine both $`p_t`$ and $`q_{t-1}`$. Thus at most $`2K^2`$ labeled transitions need to be stored for a layer, even though a label pair has up to $`K^2`$ possibilities at each end.

Give each entry of each transition in the linear register its own link. A link has a signed singleton table on the chosen bit value and is zero on the other value. The first layer folds the initial vector and the last layer folds the final linear functional, so we may use a single input index and a single accepting index. Retain parallel links where needed. The maximum number of links per layer per amplitude is at most

```math
L=2(r+1)^2 K^2 .
```

A first-layer sum has one edge per incoming table. In later layers a link has two product edges joining its singleton to its previous state and one sum edge at its destination. All states at the same depth have identical prefix scope. Drop states without inputs, using a zero full-scope train if a whole output vanishes. This costs at most $`3nL`$ edges for an amplitude.

The explicit compatible square pairs states in the same layer. Every pair of incoming links gives one product of singleton tables, represented by its two real entries, and after the first layer uses the preceding pair of states. This is exactly the ordered, memoized self-product on these alternating sums and products. It includes the diagonal, both orders of each cross term and even link pairs that vanish on both symbols. At most $`3nL^2`$ edges suffice per square. Counting a fresh copy per output and the final links gives

```math
\big(1+n(r+1)^2\big)\big(1+3nL^2\big)
=O\big(n^2(r+1)^6 K^4\big). \qquad (10)
```

This count uses sharing of prefix subcircuits within an amplitude and within each paired calculation. It needs no sharing across outputs. Even retaining separate copies of all the amplitude circuits preserves the displayed order. Smoothness, decomposability, compatibility and tractable singleton products are immediate from the fixed prefix splits and real Boolean tables as in [Definitions 1–4](https://arxiv.org/pdf/2408.11778v3#page=2).

## Better count for the unit steps

For unit shears every exact forward ratio of the two positive coordinates after $t$ updates lies between $`1/(t+1)`$ and $`t+1`$. Indeed a left shear adds one to the ratio, and a right shear adds one to its reciprocal. The same argument applies to backward messages because transposition interchanges the updates. Folding the endpoints starts with the correct first update. At scalar ends there is only one direction.

Each rounded coordinate is between the corresponding exact coordinate and twice that coordinate before dividing by the common scale, by the componentwise bound in [the two-message proof](words.md#the-two-rounded-messages). A nonzero direction therefore consists of one entry equal to one and one grid entry in $`[1/(2(n+1)),1]`$. There are at most $`O(\log(n+1))`$ dyadic bins, each with at most $`2n`$ possible values. Thus $`K=O(n\log(n+1))`$. Inserting this in (10) with $`r=2`$ gives the first row. For arbitrary strengths use $`K=O(n^3)`$ from [the maximum-path argument](ratios.md#counting-directions-without-a-magnitude-bound) for the second row.

## Replay with actual signed tables

Run `python3 -B pairs.py` from this directory. [The test](pairs.py) uses `tables` from [directions.py](directions.py) to create the label graph before seeing any test word. It builds each signed amplitude with its linear register, then all ordered pairs of links. It evaluates both on every word. At a fixed prefix and destination the label history is forced, so all register terms at that destination have the same radical factor. The test checks this during summation, keeps signed rational coefficients, and checks that each final paired radical has an exact rational square root. The ordinary train evaluation of the source is a third calculation. The [earlier direct tests](checks.md) cover longer words without materializing their squares.

| Source | Bits | Inputs | Terms | Amplitude edges | Compiled edges including sum | Negative amplitude values |
|---|---:|---:|---:|---:|---:|---:|
| Unit | 3 | 8 | 22 | 1,100 | 21,866 | 0 |
| Weighted | 3 | 8 | 22 | 1,052 | 15,128 | 12 |
| Unit | 4 | 16 | 31 | 6,624 | 297,967 | 28 |
| Weighted | 4 | 16 | 31 | 3,402 | 72,461 | 40 |
| Unit | 5 | 32 | 40 | 25,084 | 2,426,008 | 72 |
| Weighted | 5 | 32 | 40 | 8,476 | 257,954 | 104 |
| Sparse | 3 | 8 | 22 | 479 | 4,311 | 0 |

All 120 inputs passed. Edge counts charge allocated links before trimming unused outputs of intermediate layers. The last column counts negative values over all pairs of a word and a term. These finite tests check the signed realization and its compilation. They are separate from the general hand proof and the [Lean checks of the local identities](ratios.md#scope-and-replay).

**Decision.** Retire the shear family, including arbitrary strengths, as a lower-bound test. The result also excludes fixed-width trains of polynomial logarithmic range or a fixed finite menu as counterexamples. General position-dependent real trains remain open. The [positive two-product example](ratios.md#a-failure-even-with-every-transition-positive) makes the label count exponential in one representation of an easy function. Any future lower bound would need to control all redesigns. [The general simulation question](https://arxiv.org/pdf/2408.11778v3#page=6) remains open here. No independent verdict or novelty claim.
