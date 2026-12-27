# A finite count for weighted tests and exceptional gates

I checked the averaging step in the [pinned comparison proof](https://github.com/amcnamara/research-complexity/blob/903493fe28eaaf5d42519021a790070c2471d130/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-parallel/thresholds.md) and the [mixed proof](https://github.com/amcnamara/research-complexity/blob/903493fe28eaaf5d42519021a790070c2471d130/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-parallel/mixed.md). The same finite sampling law admits a second-moment calculation and direct counting at a random rank. Together they give **19** in place of 24. The point of the check is robustness to adaptive deficits. No part of the verdict needs a better constant.

## What the averaging argument is allowed to see

Take $`J\ge1`$ alternatives. In each there are two disjoint sets of ports. All these sets are disjoint across alternatives. Independently flip a fair coin in each alternative to decide which set $`A_i`$ is available for variables and which set $`D_i`$ is available for padding. The mandatory word may depend arbitrarily on **all** the flips, and has zeros on these paired positions. For the padding take a uniform permutation, a fair insertion coin at each index, and a uniform number of visits from zero through $`J-1`$, all independently. Insert the whole $`D_i`$ at a visited index with a positive insertion coin. Call the set of inserted indices $S$ and the resulting base word $B$.

Fix one nonnegative weighted threshold. Given the flips, let $`a_i,d_i`$ be the sums on the variable and padding sets. Absorb the mandatory word into the threshold to obtain $u$. The argument even allows $u$ to depend arbitrarily on the flips. Write $`z=\sum_{i\in S}d_i`$. A hit at $i$ occurs exactly when

```math
z\lt u\le z+a_i.
```

The left inequality is strict. A constant test or one already on at the base cannot contribute. A pivotal unselected padding set has $`i\notin S`$ and $`z\lt u\le z+d_i`$. Write $N$ for their number.

## Pivots by rank

Given the flips, the insertion set conditional on size $l$ is uniform. A particular size occurs with probability

```math
p_l=\frac1J\sum_{h=l}^{J-1}2^{-h}\binom{h}{l}\le\frac2J.
```

To see the inequality, half of each summand before dividing by $J$ is the chance that success number $`l+1`$ occurs on trial $`h+1`$ of independent fair coins. Those events are disjoint.

Now expose a separate uniform permutation, inserting **every** index. Write $`b_l`$ for the probability that the test first turns on in going from $l$ to $`l+1`$ insertions. The next index is uniform among the $`J-l`$ remaining. Thus the mean of $N$ over all sets of size $l$ equals $`(J-l)b_l`$. Monotonicity gives $`\sum_l b_l\le1`$. Consequently

```math
\mathbb E[N\mid\text{flips}]=\sum_{l=0}^{J-1}p_l(J-l)b_l\le2.
```

This calculation does not condition on the marks used next.

## A maximum over all prefixes

Order the alternatives by decreasing $`\max(a_i,d_i)`$ with a fixed tie rule. This order is independent of the flips. Mark each index where the flip puts a maximizing set into padding, designating one orientation on ties, **and** its insertion coin says never to insert. In this order marks are independent with probability $`1/4`$. A mark is unselected at every stopping time.

For $`z\lt u`$, let $h$ be the count of maxima at least $`u-z`$. For $`z\ge u`$ use $`h=0`$. Every hit is in this prefix, and every marked index in the prefix is pivotal. If $`Z_j`$ counts marks among the first $j$, then pointwise

```math
\#\text{hits}\le h\le6N+M_J,\qquad M_n=\max_{0\le j\le n}(j-6Z_j).
```

This remains true for the prefix chosen **after** seeing all choices. We bound the unconditional mean of the maximum. Couple lengths $n$ and $`n+1`$ by appending one symbol, so that $`\mathbb E M_{n+1}^2\ge\mathbb E M_n^2`$. Separately, by prepending an independent symbol, $`M_{n+1}`$ has the law of $`\max(0,M_n+X)`$ with $`X=1`$ three times out of four and $`X=-5`$ otherwise. Since $`\mathbb E X=-1/2`$ and $`\mathbb E X^2=7`$,

```math
0\le\mathbb E M_{n+1}^2-\mathbb E M_n^2\le7-\mathbb E M_n.
```

Thus $`\mathbb E M_J\le7`$, and the expected hit count is at most $`6\cdot2+7=19`$. Different tests can sort the indices differently. Linearity of expectation uses the same actual random choices for all tests.

## Why a mixed layer still pays for changes

Assume that inside each interval $`[B,B\vee A_i]`$ one has a projection of a conjunction of $L$ hard leaf promises. Each source bit is wired to its own variable port. The positive image requires all leaves positive. Any single negative leaf forces rejection with arbitrary other leaf words. The top word is positive in each leaf. Suppose each leaf requires more binary monotone gates than the entire budget.

Start with all leaves at top in that interval. At each step hold all but one fresh leaf fixed. Maintain previously fixed positive leaves. Let $z(x)$ be the set of physical NOT outputs that are one. If $w$ is the current upper word, every current image $x$ satisfies $`x\le w`$, so $`z(w)\subseteq z(x)`$ because the NOTs are parallel. Replace every use of all NOT outputs by their values at $w$. If the sets agree for every positive row of this leaf, the cut circuit accepts them all. Each negative is rejected because the cut values can only decrease the output relative to its actual evaluation. The binary circuitry after cutting is monotone, costs at most the original size and still shares all producers. This contradicts the leaf bound. Hence some positive row strictly enlarges the set. Save it and continue.

There are $L$ strict increases. A weighted NOT can join the set only if its producer hits this alternative at the endpoints, and at most $r$ other bits can join. Summing over alternatives and choosing the common padding and flips above gives $`LJ\le19k+rJ`$. In the pure case $`L=1`$ there is a direct check. If $`19k\lt J`$, one interval has no hits, all producers are constant there and the entire projected cube gives a monotone leaf circuit after cutting. There is no dependence on correct circuit behavior in the gap.

## Checks and replay

[Weights.lean](Weights.lean) proves `allPrefixes` and `seven`. The latter sums the reflected-square calculation over all four-symbol words and bounds the total excess by $`7\cdot4^n`$. `changedRow` and `withinInterval` check the semantic NOT argument and the finite count of distinct changes from explicit hypotheses. The first three declarations use `propext`, `Classical.choice` and `Quot.sound`. The last uses `propext` and `Quot.sound`. Independence of the marks, the rank law, graph construction, interpretation of the physical cut and leaf hardness are hand steps.

[stress.py](stress.py) sums over the exact law of each padding subset. For **each** flip pattern independently it maximizes the expected hits over every real offset, sweeping the exact half-open intervals. It tests a zero gate, one dictator, tied and one-sided weights, near ties at $`10^{60}`$, powers separated by $`2^{70}`$ and mixed zeros and ties. The largest mean among these examples is $`4821/2048`$. The lower and upper interval endpoints are treated differently, even when many coincide. The script verifies the rank bound up to selected sizes including 129 and checks chains of overlapping exceptions.

Two controls distinguish the assumptions. With unit weights and a threshold chosen **after** padding, $`u=|S|+1`$ hits all 64 alternatives in the control. The actual offset is fixed given flips. Also the OR over pairs of enabled ports in a common center at tuple distance three detects the added variable in every interval, as in the pinned proof. At each star the mandatory and optional tuples have distance one, while the mandatory and variable tuples have distance three in either orientation. Such an arbitrary increasing test is charged once inside each descending chain. No uniform constant on its number of hit intervals is used.

Run from the repository root with Python 3.12 or later and the sibling mathlib build. I used Python 3.14.0 and Lean 4.19.0.

```sh
(
set -eu
d=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-weights
python3 -B "$d/stress.py"
node graph/github_math.cjs "$d"/*.md
test "$(git -C "$HOME/Workspace/math/.lake/packages/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
cd lean
"$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Weights.lean"
)
```
