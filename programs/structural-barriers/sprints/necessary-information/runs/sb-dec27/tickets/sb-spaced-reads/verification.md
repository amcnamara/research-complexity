# Exact test and formal coverage

## Four blocks at an allowed rate

Take $`\eta=1/20`$, so $`B=20`$. With $`m=80`$ the allowed report length is ten bits. The [integer calculation](control.py) checks the floor using $`H_2(1/3)=\log_2 3-2/3`$. All rows use the same compression and vote until the absolute reply margin reaches the stated threshold. Checked blocks use the incoming singleton, twenty adjacent parities up to the next singleton, and a new vote on that next singleton. Retry an entire checked block after an odd check. Open blocks use their first singleton and nineteen internal edges. The final block is open in every row.

| First three blocks | Last threshold | Uncapped mean reads | First worst site | Least cap giving error at most $1/3$ |
|---|---|---|---|---|
| Checked, threshold $4$ | $6$ | $891.03892190$ | $80$ | $1374$ |
| Open, threshold $4$ | $6$ | $707.63514868$ | $20$ | Infeasible |
| Open, threshold $6$ | $6$ | $957.36986301$ | $20$ | $1072$ |

Decimals here and below are rounded down to eight places by integer division. All pass and fail tests compare rationals. These caps minimize over truncation times of the specified protocols, with no optimization over thresholds or other observers.

**What the boundary buys.** At threshold four the first block's maximum raw error decreases from $0.19486452$ at position twenty to $0.01789372$ at position eleven when we use the next anchor and check. Without checks the weaker votes give worst error $0.39035178$ even without truncation after compression. With checks the last position of the whole line is worst. At four blocks the checked protocol beats the stronger open votes in mean duration, yet needs a larger hard cap. This is a finite cost of retries. Every open protocol is also legal with boundary access.

### Exact risk accounting

As a finite alternative to the [covering argument](construction.md#one-report-and-a-hard-cap), use $`2^{10}`$ independent uniform public words of length eighty as a random list, independent of acquisition. After completion send the index of the nearest word to the estimate, breaking ties by list order. Public randomization of the list is part of the protocol. Relative to any fixed estimate the differences are uniform and invariant under permutations. Thus each site has the same probability of a compression error, equal to the expected minimum distance divided by length,

```math
D=\frac1m\sum_{j=0}^{m-1}\left(1-2^{-m}\sum_{u=0}^j\binom{m}{u}\right)^{1024}.
```

This gives $`D=0.32032862`$ to the displayed precision. Timeout uses the first list index, giving error $1/2$ at each site. The reader needs no additional bit to tell whether timeout occurred.

At threshold $h$ the vote error is $`p=1/(1+3^h)`$ even conditional on its duration. Negating all correctness signs pairs the positive and negative terminal paths at that duration with probability ratio $`3^h`$. For a fixed word different votes use independent fresh streams. The odd-error probability in $i$ votes is $`o_i=(1-(1-2p)^i)/2`$. For position $i$ within an open block the estimate error is $`r_i=o_i`$. For a checked block of $`k=22`$ votes, the pass probability is $`A=1-o_k`$. Conditional on passing, the prefix is wrong precisely when both it and the remaining suffix have odd error, giving

```math
r_i=o_i o_{k-i}/A .
```

The first accepted trial has this law even conditional on completion by the global cap. Indeed, pre-generate independent sequences of votes for every possible trial. Conditioning on their durations and on which trials pass or fail determines whether the cap suffices. Within each accepted trial the signs retain exactly their law given acceptance. The site's error on timely completion is $`D+(1-2D)r_i`$. Mean duration for a block is $`2kh(1-2p)/A`$ by the signed drift and restart equation, using $`A=1`$ and $`k=20`$ for an open block.

The program counts paths by block, vote number, true signed margin and parity of previous incorrect votes in that trial. At each step it sends weight three to the correct child and one to the incorrect child. Completed mass is multiplied by four. Thus the total after $t$ steps is $`4^t`$. If $`P_t`$ is the completed fraction, the maximum pointwise error is

```math
(1-P_t)/2+P_t\bigl(D+(1-2D)\max_i r_i\bigr).
```

| First three blocks | Error at previous cap | Error at first passing cap | Timeout probability there |
|---|---|---|---|
| Checked, threshold $4$ | $0.33333803$ | $0.33329850$ | $0.01985519$ |
| Open, threshold $6$ | $0.33342985$ | $0.33315889$ | $0.01903435$ |

## A finite verification of the two costs

[Lean](SpacedReads.lean) checks an alternative to the divergence split in [the converse](converse.md). Fix the tapes through their induced deterministic strategies, keeping the distribution over strategies. With a bounded tree and finite alphabets, there are finitely many strategies including the reader tables. Restrict to their positive masses. Take outcomes $z$ to include the truth, strategy, transcript and sampled block. Every consistent transcript has positive probability for every truth because both noise outcomes are possible. Write $`w(z)`$ for the probability of the outcome. For alternative $i$, $`\sigma_i`$ flips the specified interval of truth and leaves the other fields fixed. This permutes the outcomes.

Choose $`f(z)`$ as in (8) applied to the errors at $z$. For each $z$, take $`c_i(z)=1/(r(r+1))`$, where $r$ is the one-based rank of interval $i$ at those errors. Then $`\sum_i c_i(z)\le1`$. For any $`C\ge\sum_z w(z) f(z)`$, substitute $`a=C/M`$ in `twoCosts` and divide by $M$. With uniform interval $i$ and independent base outcome $z$ the result reads

```math
\mathbb E\ln\frac{w(z)}{w(\sigma_i z)}
\ \ge\ \ln M-\ln C+\mathbb E\ln c_i(\sigma_i z)+\mathbb E\ln f(\sigma_i z).
```

The left side is the mean log likelihood ratio of (4). The rank term is bounded below by a constant by (6) and (2). The last term is at least $`\ln B-O(1)`$ by the shifted count estimate. This verifies that both charges can be taken simultaneously without assuming independence of the tests.

* `twoCosts` proves the displayed finite implication by the log tangent inequality and change of variables for permutations.
* `weightPos` and `rankBudget` check the positive rank weights and their total for any ordering. Lean uses zero-based indices.
* `overlap` verifies the endpoint arithmetic for overlapping intervals in (6). `deviation` proves the deterministic square inequality in (8).

The finite model interpretation, moment estimates, posterior argument, stopping bounds, coding and limiting argument are by hand. The exact Python control tests a separate finite instance. Independent review is pending.

## Replay

```sh
ticket=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-spaced-reads
python3 -B "$ticket/control.py"
python3 -B "$ticket/formal.py"
node graph/github_math.cjs "$ticket"/*.md
node --test graph/test_markdown_math.cjs
```

[The replay driver](formal.py) follows the [line pin check](https://github.com/amcnamara/research-complexity/blob/1f4d1f67605d8cc817076641e9b4fb6753084122/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-neighbor-reads/formal.py). Use the repository root with the sibling `math` checkout, Lean 4.19.0 and built Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` with its manifest dependencies. With warnings as errors, `#print axioms` lists `propext` and `Quot.sound` for `overlap`, and those two plus `Classical.choice` for the other four theorems.
