# A single contributor and the effect of approximating its slack

**RED · [Faces](../../../../../../OBLIGATIONS.md) · Author result.** At every saturated single change, **one** contributing inequality suffices simultaneously across all prices, at an additional cost of $4pm+3p+4$ on the **same** projected body. This is the smallest possible nonzero count. It applies to any original lift, including an optimal one. The distinction between contributing inequalities and all available inequalities matters. The [path replacement](isolation.md) at `b6f72de65714d470a8463deea3defb123b607ad8` simultaneously gives three as an upper bound on the latter that become positive, and one for actual contributions with the certificates below.

The [squared-degree boundary](degree.md) at `70266579b492eedfa034c6fae2aac6bcd0670bb5` also holds for uniform approximate degree. Consequently even allowing a fixed approximation error on the **normalized slack functions**, a bounded count requires degree of order at least $`\sqrt m`$ somewhere. The geometric inequalities and certificates themselves remain exact throughout.

## 1. One common representation of the saturation events

Use the tests, full radius and real-lift conventions in [Isolation, §1](isolation.md#1-prices-words-and-the-obstruction). Choose for each test and sign matrix one identity expressing $`mL+\langle H,A\rangle`$ as a nonnegative combination of actual lift slacks on the whole feasible set. Fix a test, label and changed line. Count the union over **all** sign matrices of inequalities contributing strictly positively at that changed atom against the all-ones opposite word. We will have the same singleton for every choice of preimages. Each price has either a contribution from that singleton or value zero at this atom.

Retain the clipped, scaled original piece of [Isolation, §2.1](isolation.md#21-two-faces-and-a-truncation). Its four new inequalities and the cap on total slack make all its slacks vanish at scale zero. At each label put in three further pieces with their own weights.

* The all-ones pair has its own nonnegative weight.
* With right word all ones, use weight $w$ and scaled left coordinates $`u_i`$ with $`0\le u_i\le w`$ and $`\sum_i u_i\le (m-1)w`$.
* With left word all ones, use the transposed piece.

Use weights adding to one including the old scale, and add the scaled outputs as before. The two cubes automatically have nonnegative weights. Each truncated cube is the convex hull of its binary points at weight one. Two fractional coordinates would permit opposite changes, while one fractional coordinate cannot meet the integer sum bound tightly. The count is $2(2m+1)+1$ per label. All special atoms are retained. Binary coordinates force a unique branch at every special atom, including the all-ones pair. Every nonspecial atom gives the three special pieces weight zero.

On the clipped original piece, LP duality gives each price as a nonnegative combination of slacks plus its nonnegative minimum, multiplied after scaling by the old scale. The identity holds also at scale zero. On the other pieces the following literal costs implement all prices.

Consider the piece with right word all ones. A prescription of the left bank gives at bit $i$ cost zero for the prescribed bit and cost

```math
                    m+(1-2q_i)\sum_b H_{ib}
```

for the other bit. A prescription of the right bank has a fixed mismatch set $J$ of prescribed zeros, with cost $`\sum_{b\in J}(1+H_{ib}x_i)`$ at left position $i$. In both cases let $`c_{i0},c_{i1}\ge0`$ be the two possible costs. Pay

```math
                    c_{i0}(w-u_i)+c_{i1}u_i .
```

These are actual inequalities in the truncated cube. Transpose on the other cube. On the all-ones pair simply multiply its weight by the value there. These identities are valid on every fractional point, with both orientations and any signs on the other lines.

At a saturated change that does not reach the all-ones pair the only possible positive contribution is from the mismatch literal on its one line. At the all-ones pair it is the single weight. In both cases reversing one cancelling sign gives positive value, proving the union size is exactly one. Varying the opposite word away from all ones turns that contributor off. It follows that **the same slot** has normalized restriction $`[y=\mathbf1]`$ on the changed line, for all preimages.

## 2. Combining the one-contributor result with the three-inequality bound

On the larger path lift of [Isolation, §2.2](isolation.md#22-unique-paths-for-all-special-atoms) use the same costs. The direct arc takes the price at the all-ones pair. On the other paths charge every zero bit to the arc entering its listed position. Charge the one bits before the first listed position and after the last to the source and sink arcs respectively. For a jump from $i$ to $j$ via a split, charge the intervening ones on the left of the split to its incoming arc and the intervening ones on the right to its outgoing arc. The former interval depends only on $i$ and the split, the latter only on $j$ and the split. Thus these are fixed nonnegative costs on arcs, independent of the path using them. Each bit appears once. Flow decomposition supplies the identities throughout the scaled hull.

At any changed atom in question the only nonzero bit cost can be at the mismatch, or on the direct arc when both banks are all ones. Hence one contributing inequality suffices in this lift too. The bound of three applies even to tight inequalities never used by these identities.

## 3. Uniform approximate degree

For [the normalized functions](degree.md#2-a-weighted-drop-estimate) $`f_i`$ of one line let $`d_i`$ be the least degree of a real polynomial approximating $`f_i`$ within $1/16$ at **every** opposite word. Continue to use $`z=\mathbf1-y`$ for the deletion bits. For the union $I$ of positive contributors at the singleton prices with arbitrary unaffected signs,

```math
                       \sum_{i\in I} d_i^2\ge m/3456.                    \qquad (1)
```

Recall $`a_i`$ is the maximum share of the contribution at zero over the singleton prices and $`s_i`$ counts the deletions $b$ with $`f_i(e_b)\le3/4`$. Then $`\sum_i s_i a_i\ge m/3`$ and $`0\le a_i f_i(z)\le1+|z|/2`$. Fix $`s=s_i\gt0`$, $`a=a_i`$, $`d=d_i`$. Take an approximating polynomial $p$ in multilinear form, so $`p(0)-p(e_b)\ge1/8`$ on the $s$ deletions. In particular $`d\ge1`$.

As in the exact argument take independent Bernoulli deletions of probability $t$ at those $s$ positions only. Now put $`P(t)=a\,\mathbb E p(z)`$ and $Q(t)=(P(t)-P(0))/(st)$ with the polynomial extension at zero. We have $`Q(0)\le-a/8`$. At a nonzero deletion word,

```math
                      -2|z|\le a(p(z)-p(0))\le 2|z|
```

by the envelope and the two errors of size at most $a/16$. This also holds at zero, so $`|Q|\le2`$ everywhere on $[0,1]$. For $`s\ge18`$, $`P(18/s)\ge-a/16`$ and $`P(0)\le17a/16`$ give $`Q(18/s)\ge-a/16`$. The [Markov derivative inequality, Theorem 3.4](https://web.vu.lt/mif/s.jukna/boolean/Nisan-Szegedy.pdf#page=8) on $[0,1]$ gives

```math
                     a/16\le4(d-1)^2(18/s),\qquad sa\le1152d^2 .
```

This last inequality is immediate for smaller $s$. Summing proves (1).

Thus for a uniform cap $`k\ge1`$ the minimum contributor count is again of order $`1+m/k^2`$, by the exact upper construction in [Degree, §3](degree.md#3-matching-factors-and-a-common-lift). The single indicator in §§1–2 has exact degree $m$ by its product formula and uniqueness of multilinear representation. Its $1/16$-approximate degree is $`\Theta(\sqrt m)`$. For $`m\ge2`$ use

```math
          \frac{T_k((m+1-2|z|)/(m-1))}{T_k((m+1)/(m-1))},
                     \qquad k=\lceil\sqrt{8(m-1)}\rceil .
```

It is one at zero, and elsewhere its absolute value is at most $1/17$ by the recurrence estimate in Degree. The matching lower order follows from (1) or the classical Boolean approximation argument. The case $m=1$ is linear.

## 4. Scope and replay

This result closes the incidence question at equality, including every opposite word in the identity. It leaves the cost of the **remaining** contributors, which vanish at the saturated atom, open. In particular degree alone on the positive terms does not imply a new lower bound on total width. The incidence statements do not require affine multipliers. The one-contributor upper bounds specify identities to show what is possible when multipliers may be chosen separately.

[Exact checks](approximation.py) use [the path graph](isolation.py) and [Chebyshev recurrence](degree.py) to check 65,518 complete assignments of bit literals to arcs through $m=14$ and 4,949 nonzero deletion layers through $m=99$. [Lean](Approximation.lean) checks five implications for the decrease, envelope, derivative step, approximation and two literal costs. Lean 4.19.0 at trust zero with warnings fatal reports only `propext`, `Classical.choice` and `Quot.sound`. The main proofs are by hand. The [prior-art comparison and coverage limits](degree.md#4-verification-and-provenance) apply. No independent review or priority claim.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-endpoint
python3 -B "$d/approximation.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Approximation.lean")
```
