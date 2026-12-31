# What can be paid on a full rectangle of true losses?

**CUT · [recourse](../../../../../../OBLIGATIONS.md) · author proof.** At a cost of at most a constant factor in width, there is a criterion for how few positions can ever carry a nonzero raw payment on a complete price by output rectangle. It allows every choice of optimal multipliers and every preimage, with the body exact at all prices. It tests a submatrix of the ordinary facet by vertex slack matrix. The two sets of indices are specified by small polytopes inside the body and its polar. The example below isolates why even an exponential count on the rectangle can include positions useless on every legal sibling comparison of interest.

## 1. Statement

Work in the affine hull of a polytope $P$ of dimension $p\ge1$, translated so that zero is interior. Use maxima for this section, changing the sign of a minimization price. Normalize nonconstant prices to support value one. Write $`P^\circ=\{u:u\cdot x\le1\text{ for all }x\in P\}`$. Fix nonempty sets $`W\subseteq\partial P^\circ`$ of prices and $`E\subseteq\partial P`$ of end outputs, possibly infinite. Assume every $`w\in W`$ attains one at some $`e\in E`$. For example, take all nonconstant starting prices of a fixed register tree with successive minima, and all terminal optimizer faces descending from these starts. Every node extends to a leaf. A constant price has no nonzero payments. If all starting prices are constant the count is zero, including on a point.

For a real lift, call a physical position visible if there exist $`(w,e)\in W\times E`$, an optimal multiplier vector for $w$ and a preimage of $e$ such that their product at that position is positive. The same preimage is used at all prices for that occurrence of $e$. On a finite menu the union can be realized at once by averaging optimal vectors at each price and averaging preimages at each output. This assertion concerns positivity only.

Let $`P=\{x:u_i\cdot x\le1,\ i\in\mathcal F\}`$ be the facet presentation. For two nonempty polytopes $`K\subseteq P`$ and $`L\subseteq P^\circ`$ impose

```math
 \max_{x\in K}w\cdot x=1\quad(w\in W),\qquad
 \max_{u\in L}u\cdot e=1\quad(e\in E).
```

Take **all** touching facets and vertices

```math
 I_K=\{i\in\mathcal F:\max_{x\in K}u_i\cdot x=1\},\qquad
 J_L=\{v\in\mathrm{vert}(P):\max_{u\in L}u\cdot v=1\}.
```

The test matrix is $`S=(1-u_i\cdot v)_{i\in I_K,v\in J_L}`$. Count real nonnegative rank, allowing the empty sum for a zero matrix.

* From a lift of width $b$ with at most $r$ visible positions, one obtains such $K,L$ of widths at most $b,b+1$ respectively with $`\mathrm{rank}_+(S)\le r`$.
* Conversely, given these contacts and a factorization of size $r$, one can present **the same** $P$ with at most $r$ visible positions and total width at most

```math
 2\,\mathrm{xc}(P)+\mathrm{xc}(K)+\mathrm{xc}(L)+2p+6+r.              \qquad (23)
```

The reverse implication works with at most $`r+1`$ visible positions if some price has no optimizer in $E$. With the displayed width budgets, $`r\le b`$ and $`p+1\le b`$, (23) is at most $`7b+5\le10b`$. In particular, on a negative body of width $a$ the cost of this replacement is at most $`10a`$. It changes neither the positive lift nor any price value. The sets $W,E$ must be specified for the same body, before choosing this replacement. The statement is about an upper bound on available positions, independent of demands and of any division of payments.

## 2. Necessity

Write $Y$ for the original lift, $`\pi`$ for its affine output and $`s_j`$ for its nonnegative affine slacks. Let $A$ be the union of multiplier supports on $W$ and $B$ the union of slack supports above $E$. Completeness of the rectangle is precisely what makes the visible positions $`A\cap B`$. Tighten every inequality outside $A$ by one sufficiently small common positive amount as in [the one-sided proof](reserve.md#necessity) at `ad741bb0515dc70bffd16200c2a55e0a8d76ffed`. Its projection $K$ has the required contacts and width. At any facet touching $K$, every optimal multiplier in the original lift is supported in $A$.

For the other side take the polar lift with $`\mu\ge0,\eta\ge0`$ given by

```math
 1-u\cdot\pi(y)=\eta+\sum_j\mu_j s_j(y) \quad(y\in\mathrm{aff}(Y)).   \qquad (24)
```

Matching affine functions is a finite set of linear equations in the unknowns, by evaluation on an affine basis. LP duality gives a solution at each $`u\in P^\circ`$, including with unbounded fibers. Conversely the identity implies membership. At a contact, the constant term $`\eta`$ is zero. The cost is $`b+1`$.

For each $`e\in E`$ take its minimal face $G$ in $P$. All positions outside $B$ vanish throughout the preimage of $G$. Indeed $e$ is in its relative interior, so any point of $G$ can enter a convex representation of $e$ with positive weight. Lift that representation, using any chosen preimage of that point. Nonnegativity forces the asserted zeros. Choose a normalized price exposing exactly $G$. The activation argument in [the one-sided proof](reserve.md#necessity) gives an optimal vector using each such position, and averaging gives one using them all. These optimal vectors satisfy (24) on the affine hull. There are only finitely many choices of $G$. Raise every lower bound on $`\mu_j`$ outside $B$ to one common sufficiently small positive number. The projection $L$ has the required contacts and width.

At every $`v\in J_L`$ use one touching $`u\in L`$ in (24). Every preimage of $v$ has zero slack outside $B$. Evaluating a single optimal vector per touching facet on a single lift per touching vertex now factors $S$ through $`A\cap B`$.

## 3. Sufficiency

Write $`S=TU`$ with both factors nonnegative and inner dimension $r$. Use a common $`0\lt\epsilon`$ small enough to form

```math
 P^+=\mathrm{conv}\big(P\cup(K+\epsilon[-1,1]^p)\big)
```

while satisfying all omitted facets $`i\notin I_K`$. This is possible by compactness and the finite list of facets. As in [the one-sided construction](reserve.md#sufficiency), the convex hull formulation costs at most $`\mathrm{xc}(P)+\mathrm{xc}(K)+2p+2`$. Convert universally tight inequalities to equations. In this block every interior point of $`P^+`$ admits a lift strict on every remaining inequality. To see this, average witnesses strict on each inequality, then mix that lifted point with a lift of a point extended slightly beyond the desired interior point on the same line.

Choose $`0\lt\delta\lt1`$ so small that

```math
 P^-=\{x\in P:\ell\cdot x\le1-\delta\text{ for all }\ell\in L\}
```

keeps every vertex outside $`J_L`$, using the finitely many strict margins there. This body contains zero. It costs at most $`\mathrm{xc}(P)+\mathrm{xc}(L)+1`$ by the certificate (24) on the lift of $L$ with right side $`1-\delta`$. This use needs no interior assumption on $L$. Make this lift **bounded** at the cost of at most one more inequality. First take a complement of the lineality in affine coordinates, since lineality has zero projection. Cap the sum of all slacks high enough to keep one lift per vertex of $`P^-`$. Any remaining recession direction would have zero derivative on every slack and hence lie in the removed lineality.

Use variables $`0\le\tau\le1`$. At mass $`\tau`$ take the homogenized bounded lift of $`P^-`$ with output $`x_0`$. Homogenization scales all affine constants by the mass, including those of the output and free equations. At zero mass only the zero vector remains in this block. Add variables $`x_1,z`$ with

```math
 z\in\mathbb R^r_{\ge0},\qquad 1-\tau-u_i\cdot x_1=(Tz)_i
                  \quad(i\in I_K).
```

Use output $`x=x_0+x_1`$. For a fixed $`0\lt c\lt1`$ close to one, impose the homogenized $`P^+`$ lift on the following **different** output and mass

```math
 y=x_1+c x_0,\qquad \theta=1-\tau+c\tau\ge c.                     \qquad (25)
```

This completes the count (23), including the two weight inequalities.

**Exactness.** We have $`y\in\theta P`$. The omitted facets follow from $`P^+`$. For every $`i\in I_K`$ the factor equations give $`u_i\cdot x_1\le1-\tau`$ and the other block gives $`u_i\cdot x_0\le\tau`$. Therefore $`x=y+(1-c)x_0\in P`$ by convexity. Lift each $`v\in J_L`$ with $`\tau=0,x_1=v,z=U_{\cdot v}`$. At every other vertex take $`\tau=1,x_0=v,x_1=0,z=0`$. Both choices meet (25) with $`y/\theta=v`$. This proves equality on every objective.

**Zero end slacks.** At $`e\in E`$ take $`\ell_e\in L`$ touching $e$. Every preimage satisfies

```math
 1=\ell_e\cdot e\le\theta+(1-c)(1-\delta)\tau=1-(1-c)\delta\tau .
```

Thus $`\tau=0`$. Every slack in the bounded homogenized block is zero, as is the lower weight slack. The upper weight slack is one. Each $w$ has an optimizer in $E$, so its optimal vectors all vanish on the upper weight position. Without this hypothesis charge that one position.

**Zero starting multipliers.** At $`w\in W`$ choose $`q\in K`$ attaining the maximum. Use a vertex decomposition of $q$ with the choices above. If $`P\subseteq[-R,R]^p`$, then

```math
 \left\|y/\theta-q\right\|_\infty
 =\frac{1-c}{\theta}\left\|\tau q-x_0\right\|_\infty
 \le 2R(1-c)/c\lt\epsilon
```

for a single choice of $c$ sufficiently close to one. Thus $`y/\theta`$ is interior to $`P^+`$. Use a strict preimage there and scale by $`\theta`$. This gives a feasible optimizer at $w$ which is strict throughout that block, so every optimal vector at $w$ vanishes there. Only the $r$ factor positions can be visible.


## 4. Why a large rectangle still misses legal payments

Use the true padded negative body $`P=(1+\lambda)Z+\lambda C_n`$, $`\lambda=n^9`$, of [the earlier exposure example](reserve.md#2-genuine-exposures-whose-payments-disappear). In this section revert to minima and the register dimensions $`d,m,t,r`$. Take $`h_0=\lfloor t/\log_2 n\rfloor`$. Use the most significant bit of each of the first $`h_0`$ registers, one as a sentinel $z$ and the others as labels $`x_1,\dots,x_q`$, $`q=h_0-1`$. These coordinates and all their internal pairs are unchanged by $Z$. A prefix through $`h_0`$ is good if each mask has size below $`2^{r-1}\ge d/2`$. Under the sprint law this holds with probability $`1-2^{-\Omega(n)}`$. Indeed for size $N$ the expectation of $`2^N`$ is $`(4/3)^d`$, so the union bound costs at most $`h_0((4/3)/\sqrt{2})^d`$.

Take as $W$ the payload prices at all later stages with such a prefix. At the optimum, the earlier target registers must record the corresponding counts. All bank bits are therefore zero. This also holds at every possible sibling terminal with such a prefix. Take as $E$ all terminal optimizer outputs across the entire tree. For every label set $A$ use the linearized square

```math
                 u_A=\left(z-\sum_{i\in A}x_i\right)^2.
```

Fix one optimal dual per $`u_A`$ in any lift. Its support consists of positions tight above every optimizer for every $`w\in W`$. These positions are activatable at each $w$ by [the activation lemma](reserve.md#necessity). Every such position has **zero** slack on every eligible sibling terminal of these prices, for every preimage. In particular this holds for starts on the actual path. These positions cannot contribute even after a change of split.

Nevertheless superpolynomially many of them are visible on $`W\times E`$. Use other terminal leaves. Set the target data to all ones, payload zero, and use earlier masks of cardinality zero or $`2^{r-1}\le d`$ so the bank has sentinel one and an arbitrary label set $J$. Close every register with the matched count, using empty remaining masks. These words attain zero in every successive target reading. Add the matching box optimizer with the stated scale. On the resulting genuine terminal points the losses at $`u_A`$ are $`\lambda(1-|A\cap J|)^2`$. Fix one preimage per such point. By [Kaibel and Weltge, v6, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) any one nonnegative rank-one term avoids intersections of size one and covers at most $`2^q`$ disjoint entries. All $`3^q`$ disjoint entries are positive. At least $`(3/2)^q`$ distinct positions therefore have both a positive multiplier at some $`u_A`$ and positive slack at some point of $E$. They are all visible and all useless on the specified siblings. For just the empty prefix one can use bits of weights $`4,\dots,2^{r-2}`$ (powers of two) of all preceding registers, taking masks of the corresponding combined cardinalities below $`2^{r-1}`$. That gives a linear number of labels at the final stage.

This is a separation of counts on a true pair **outside the polynomial budget**. It does not bound the remaining positions. Nor does a small cut on some disjoint lists imply containment of all raw products on a complete rectangle. In the other direction, if (23) leaves $r$ visible positions on the rectangle containing all choices, the cut $`X=[I]`$ with those positions as $H$ has value at most $`Br`$ for every split. This is a sufficient obstruction even with reselection. We have no such uniform rank bound for the cheap true pairs in the sprint.

## 5. Prior work and checks

The convex hull and slack factor formulations use [Conforti, Di Summa and Faenza, v1, Theorem 1](https://arxiv.org/pdf/1711.00891v1#page=1) and [Braun et al., v3, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7) in the scope explained in [the one-sided proof](reserve.md). For polarity compare [Hertrich and Loho, v4, Proposition 3.5](https://arxiv.org/pdf/2411.03006v4#page=10), which concerns the support epigraph and homogeneous polarity. Here (24) is proved by LP duality and uses an explicit extra constant. The simultaneous contacts and the coupling (25) are additional arguments. The condition of tightness on full lifted faces also appears in [the earlier forced face count](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/integral-pieces/faces.md). I used the program and semantic paper indexes and searched polar extension complexity in the [same academic snapshots](cut.md#5-checks-and-attribution), inspecting preprint references and citations for [2411.03006](https://arxiv.org/abs/2411.03006) with the 30 December supplements. No separate journal edition was verified. Coverage is incomplete and priority open.

[Rectangle.lean](Rectangle.lean) checks the scalar facet combination, zero end mass and strict cube estimate. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. [Exact replay](rectangle.py) enumerates a square example with 16 lifted vertices, six optimal at the start and two over the end edge, with one position visible. It checks 17,472 evaluations on small terminal banks. The polyhedral reductions, rank argument and asymptotics remain hand proofs without independent review.

```sh
d=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-cut
python3 -B "$d/rectangle.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Rectangle.lean")
node graph/github_math.cjs "$d/rectangle.md"
```
