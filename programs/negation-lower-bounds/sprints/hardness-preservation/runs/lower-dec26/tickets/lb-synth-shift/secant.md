# A fixed-count test for every secant

[SHARE's curve criterion (27)](https://github.com/amcnamara/research-complexity/blob/8c9611bf9ab377c9fb77de0409c5c437e503da6b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-parts/curve.md) considers the whole graph rejection curve. It is stronger than testing the exponent against one quarter at each bias. Here is a translation to the two costs of a **single contributing count**, and a bound on what must fluctuate if a secant fails. The proofs use the actual graph except for the final scalar control. No count table is constructed here.

Use the [same definitions and shifts](shift.md#the-correct-center), writing $`h_s=-\ln p_s/L`$, $`v_s=(s_0-s)/x`$, $`\mu=s_0-u x`$. Work along any sequence with $`D_w=\sqrt{2g/L}`$ converging uniformly on $`[0,1]`$ to $D$. [Section 1 of the curve calculation](https://github.com/amcnamara/research-complexity/blob/8c9611bf9ab377c9fb77de0409c5c437e503da6b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-parts/curve.md#1-limits-of-rejection-curves) supplies such a further subsequence, with $D$ continuous and nondecreasing, $`0\lt D(u)\le u`$ for $`u\gt0`$, and locally Lipschitz on the interior. Indeed $`D^2-u^2`$ is concave.

## The two costs

Call $`(v,h)`$ contributing at a fixed interior $u$ if on a further subsequence there are counts $s$ with

```math
v_s\to v,\quad h_s\to h,\qquad
-\ln\Pr_q[S=s\mid E]=o(L).
```

Here $E$ is graph rejection. At least one such pair exists by taking a largest summand. Every contributing count is eventually within $`3x`$ of $`s_0`$ by [the binomial expansion (1)](shift.md#fixed-count-criterion) and $`D(u)\le u`$. Along a sequence of largest summands the costs and displacements are bounded, so both have convergent subsequences.

**Criterion.** All secants of $D$ have slope at least $`1/\sqrt2`$ if and only if every contributing pair at every interior $u$ satisfies

```math
h\le (u-v)^2/2.
\qquad (1)
```

The left side is the conditional cost of rejection within the count. The right side is the cost of reaching that count. Thus a strict reverse comparison for one contributing count gives a secant failure, even if it does not violate the original quarter bound.

**Proof.** The same count is available at every other bias $t$, with the same fixed-count probability. The binomial expansion gives, for $`p=u-v`$,

```math
D(u)^2=p^2+2h,\qquad D(t)^2\le(p+t-u)^2+2h .
\qquad (2)
```

Monotonicity on the right of $u$ forces $`p\ge0`$. The right secants tending down to $u$ have upper limit at most $`p/D(u)`$ by (2). This is less than $`1/\sqrt2`$ precisely if (1) fails. Conversely, if a secant fails then one in the interior also fails by continuity. By absolute continuity on compact interior intervals there is a differentiability point there with $`D'(u)\lt1/\sqrt2`$. At that point (2) forces $`p=D(u)D'(u)`$ for every contributing pair, by tangency from both sides. This proves the reverse implication too. A pair only tied at the right endpoint is deliberately excluded from the criterion.

At any such differentiability point the conditional displacement $`(S-\mu)/x`$ misses any fixed neighborhood of $`D(u)D'(u)`$ with probability at most $`e^{-\Omega(L)}`$. Otherwise a subsequence with cost $`o(L)`$ outside the neighborhood would have a single contributing count there by compactness and $`\ln(Q+1)=o(L)`$.

## What must fluctuate

Use the revealed score $Y$ of [the detached forest calculation (3)](forest.md#2-a-conditional-forest-law-and-its-variance-scale). Write $`d_0=2s_0/w`$, $`a_0=e^{-d_0}`$. For any fixed $`0\lt u\le1`$, the following joint event has very little mass.

```math
\Pr_q\left[E,\ S-\mu\le\frac{71}{100}u x,\ Y\ge m_S-\frac{1}{50}a_0 u x\right]
\le\exp[-(13/25-o(1))u^2 L].
\qquad (3)
```

Since $`13/25\gt1/2`$, this has two consequences.

* At any interior differentiability point with $`D'(u)\le1/\sqrt2`$, conditional on rejection we have $`Y\lt m_S-a_0 u x/50`$ except with probability $`e^{-\Omega(L)}`$. Indeed $`D(u)D'(u)\le u/\sqrt2\lt 71u/100`$, so use the preceding concentration and divide (3) by the rejection probability. Every secant failure supplies such a point.
* Even at a corner, for counts contributing a strict reversal of (1), the same downward shift in $Y$ holds with conditional probability $`1-e^{-\Omega(L)}`$ given both rejection and those counts along their subsequence. In fact (2) gives $`p\lt u/\sqrt2`$, and the conditioning costs at most $`(u^2/2+o(1))L`$.

This rules out using **only** fluctuations in the detached forest with the revealed part near its prediction, even to establish a bad slope between two positive biases. The statement allows variation in the totals left to the forest, which enter $Y$.

## Proof of the joint estimate

Two refinements of the earlier bounds suffice. Throughout $`|s-s_0|\le3x`$ and $`d=2s/w`$.

**Mean shift.** For $`0\le v_s\le3`$,

```math
m_s-k\ge (4/3)a_0 v_s x-o(x).
\qquad (4)
```

Use the [averaged forced-vertex argument (5)–(6)](giant.md#2-gaining-vertices-and-losing-edges-near-the-half-threshold) at edge probability $`s/Q`$. The same argument is uniform on this larger constant window. The derivative estimate for the order average holds throughout, and integrating gives $`F_*^2 v_s x-o(x)`$ above $k$. Replacing the product mean by $`m_s`$ costs $`O(\sqrt w)=o(x)`$ by the count coupling. Here $`F_*`$ uses $`d_0`$. As $`d_0\ge5/2`$, monotonicity of $`F_* e^{d_0/2}`$ and $`e^{-5/4}\lt3/10`$ give

```math
F_*^2/a_0\ge\left(\frac{7}{9/2+5e^{-5/4}}\right)^2
\gt (7/6)^2\gt4/3.
```

**Forest variance.** For the same optimal residual variance $`V(d)`$ as before,

```math
wV(d)\le s_0 a_0^2/4 .
\qquad (5)
```

To see this use the trial prediction $`(i+2)/3`$ on a tree of order $i$. The residual vanishes at one and has magnitude $`1/3`$ at two. At $`i\ge3`$ exactly $i$ of the $`i^{i-2}`$ labelled trees are stars. Their independence number is $`i-1`$. Every nonstar has $`i\ge4`$ and independence number between $`i/2`$ and $`i-2`$ since a vertex cover of size one would force a star. Thus three times the residual is $`2i-5`$ for a star and in $`[0,2i-8]`$ otherwise. Write $`z=de^{-d}\lt21/100`$ eventually by $`d\ge5/2-o(1)`$. Use the tree intensities in [the variance calculation](forest.md#a-uniform-numerical-inequality). In units of $`\tau_2=(d/2)e^{-2d}`$ this gives

```math
\frac{V(d)}{\tau_2}\le
\frac19+\sum_{i=3}^8
\frac{2z^{i-2}}{9 i!}
\left[(i^{i-2}-i)(2i-8)^2+i(2i-5)^2\right]
+\frac52\frac{8\cdot9^9 z^7}{9\cdot9!}
\lt\frac{47}{200}.
```

For the tail, replace the squared factor by $`4i^2`$ for all trees, giving successive ratio at most $`ez\lt3/5`$. Substituting $`21/100`$ in the bound gives the strict rational inequality. Now $`w\tau_2=(1+o(1))s_0a_0^2`$, proving (5).

On the joint event in (3), $`v_s\ge29u/100`$. Add the count cost to the [conditional forest log cost (7)](forest.md#3-a-local-probability-estimate-with-both-totals-fixed) using (4) and (5). In units of $L$ the result is at least

```math
\frac{(u-v_s)^2}{2}+2\left(\frac43 v_s-\frac{u}{50}\right)^2-o(1)
\ \ge\ \frac{13}{25}u^2-o(1).
```

The quadratic increases from the left endpoint of this range. The [exceptional probability](forest.md#4-why-the-window-is-enough) can be bounded by $`e^{-2L}`$ per count. The number of counts and omitted binomial tails are harmless as before. This proves (3).

## Why the extension matters

In the [two scalar controls](shift.md#weight-alone-and-two-controls-with-the-same-center-and-variance) mix the wider noise into the narrower one with probability $`e^{-L/10}`$, once for the entire count coupling. The crossing, monotonicity, central limit and limiting variance are unchanged. This is still just a scalar example. Adding the two weighted probabilities gives

```math
\frac{g(u)}{L}\longrightarrow
\min\left(\frac{u^2}{3},\frac1{10}+\frac{u^2}{6}\right).
```

The convergence is uniform by monotonicity in $u$ and continuity of the limit, including zero by squeezing. Both terms exceed $`u^2/4`$ at every positive $`u\le1`$. Yet above $`u=\sqrt{3/5}`$, the limiting $D$ is $`\sqrt{1/5+u^2/3}`$ and its derivative is less than $`1/\sqrt3`$. Here the contributing count has $`v=2u/3`$ and $`h=1/10+u^2/9`$, so (1) fails. Therefore the origin comparisons alone miss a genuine cost distinction even in the class of monotone scalar controls with the same small central errors.

[Secant.lean](Secant.lean) checks the supporting-count algebra, the short-step violation, the nonstar estimate, the finite variance majorant and the quadratic reserve. The five lemmas passed at trust zero with only `propext`, `Classical.choice` and `Quot.sound`. The probability, compactness, differentiation and counting arguments are by hand. Reproduce here with [the pinned setup](shift.md#checks).

```sh
ticket="$PWD"
root=$(git rev-parse --show-toplevel)
(cd "$root/../math" && lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/Secant.lean")
```
