# Exact count and triple matching under a dense fourth-order tilt

CHECK · family 442 · `j20-check-matched` · 20 December 2026 · start `44fae72f3`

**Confirmed** [DEPEND](j20-depend-matched.md) at `44671df52`, including (1) for every choice of three positions separately. For $`n=8r`$ the two products agree jointly on the block counts and up to three fixed bits per block. At even $r$ their common tilt gives positive dense quartic laws with bounded true mean maximum absolute singleton log odds. For each fixed $`0\lt\epsilon\lt1`$, one needs boundedly many visible pairwise components, the other exponentially many even allowing cubic components. Cost counts labels only, with unrestricted graphs, weights, strengths, limits and sampling coins. No hidden sites inside a component. The error is TV on the entire visible word.

I knew the earlier [count comparison](j20-collective.md) at `bb925f909`, [my check](j20-check-collective.md) at `8271ff2d9`, product and odd-order arguments and this ticket's question. I froze the risks of an approximate root, incorrect slice weighting, degenerate counts, normalization loss and conditioning the rival before opening the proof. The earlier dense example has pair discrepancies of order $`1/n`$. Here even exact equality of the specified observations fails to distinguish the costs. Jointly seeing all triples from one draw is outside this claim.

## Independent algebraic certificate

Use the parent's ordering, representatives, matrix $K$, integers $w$ and rational center $c$. For each of the seven middle orbits, form the four scores

```math
B_{jd}=\sum_{i=0}^7 \mathbf 1\{x_i=x_{(i+d)\bmod 8}\},\qquad d=1,2,3,4.
```

These are directly quadratic on every word. The [exact check](j20-check-matched.py) enumerates the orbits, checks constancy and inverts $`[B\ K]`$ by rational elimination. Scaling its last three inverse rows to primitive integers gives

```math
E=\begin{pmatrix}1&2&4&-7&-2&3&-1\\[0pt]
-3&-1&-7&16&-4&-4&3\\[0pt]
-3&-1&3&-4&-4&16&-7\end{pmatrix}.
```

Thus $`\ker E`$ is exactly the image of $B$. Use $`u_j=v^{K_j}`$, $`q_j=w_j/(u_j-1)`$, and solve the **rational** system $`Y_i(v)=\prod_j q_j^{E_{ij}}=1`$. All three equations fail at the printed center in exact arithmetic. On the closed cube of radius $`a=10^{-9}`$ there, all coordinates exceed one, $`1/4\lt u_j\lt 2`$ and $`q_j\gt0`$ by monotonicity between corners.

Take $`M=Y'(c)^{-1}`$ exactly and $`T(v)=v-M(Y(v)-\mathbf 1)`$. For each derivative use

```math
\partial_k Y_i=\frac{Y_i}{v_k}\sum_j E_{ij} K_{jk}\frac{u_j}{1-u_j}.
```

The code bounds each factor separately, taking both endpoints for powers, for the monotone rational term away from one, and for each final product with signed sums. If $`R_{ik}`$ is the larger absolute deviation of the resulting endpoints from the center derivative, exact rational tests give

```math
\frac{\lVert T(c)-c\rVert_\infty}{a}\lt 3\cdot 10^{-5},\qquad \sup_v\lVert T'(v)\rVert_\infty\le\max_b\sum_i |M_{bi}|\sum_k R_{ik}\lt81\cdot10^{-6}.
```

Indeed $`T'=M(Y'(c)-Y')`$. Integration along segments gives the Lipschitz bound. The cube is complete and the map sends it into itself. The [Lean lemma](j20-check-matched.lean) with both bounds relaxed to $`1/10`$ gives a solution because $M$ is invertible. Taking logs now gives $`E\log q=0`$, so some linear combination of the four scores extends $`\log q`$ exactly. This proof uses neither the parent's preconditioner nor rounded log residuals.

## What is matched

For each column of $K$, let $`k_S`$ be its orbit value on a four-set. The independent enumeration verifies

```math
\sum_{S\supseteq D}k_S=0\quad (|D|\le3),\qquad \sum_{S\subseteq U}k_S=\begin{cases} k_U& |U|=4,\\[0pt]0&\text{otherwise}\end{cases}
```

for every eligible subset of the eight sites. The first is a test against every low degree monomial. Inclusion-exclusion for the prescribed zeros gives each full triple cell, including cells with no compatible words. The second gives the exact multilinear extension supported on count four. [Filmus v2, Theorem 4.1](https://arxiv.org/pdf/1406.0142v2#page=10) supplies an orthogonal basis on a uniform slice. The compatibility with quadratic log weights here needs the extra nonlinear certificate.

Extend $`\log u=K\log v`$ by that quartic and add it to the quadratic log weight. The unnormalized mass change on count four is $`q_j(u_j-1)=w_j`$, a column combination of $K$. Elsewhere the change vanishes. The empty monomial gives the same normalizer and count masses. Multiplying the matched cell weights across blocks proves joint equality with all block counts. Any common weight depending on those counts preserves equality after dividing by the shared normalizer. This includes the extreme global counts where there is only one possible word.

## Unconditioned cost test

In each hard block vary positions $`0,3,5,6`$ and fix the other four to zero. The sixteen cell masses have a fixed positive minimum $b$ and the alternating log sum is $`\log v_1\gt0`$. Use four colors in every block, one per varying site, assigning the fixed sites to the first color with their bits held zero on the face. Each cubic factor touches at most three colors even across blocks. The [product lemma](../information-dec20/i20-mix-order.md) at `94e8cc516`, [checked earlier](../information-dec20/i20-check-order.md), bounds the affinity of the hard product $P$ against any eligible $L$-label rival $R$ by $`\sqrt L e^{-\gamma r}`$, with

```math
\gamma=\frac b{32}\left(1-\frac1{\cosh((\log v_1)/2)}\right)\gt0 .
```

For a separate normalization test let $Z$ be one block count minus four, common and symmetric by complementation. Its characteristic function $`f(t)=\mathbb E\cos(tZ)`$ satisfies $`f(t)\ge1-8t^2`$. For even $r$ the offset $`s=N-4r`$ has masses

```math
p_j=\frac1{2\pi}\int_{-\pi}^{\pi} f(t)^r\cos(jt)\,dt\le p_0,\qquad p_0\ge\frac1{8\pi\sqrt r}.
```

The integral extracts the integer coefficient by orthogonality. On $`|t|\le1/(4\sqrt r)`$ the power is at least $`(1-1/(2r))^r\ge1/2`$ and elsewhere it is nonnegative. Hence the common multiplier $`2^{-s^4}`$ has expectation at least $`p_0`$. The tilted target is bounded pointwise by $`8\pi\sqrt r\,P`$. Taking square roots and summing over the whole word **without conditioning or changing $R$** gives

```math
1-\epsilon\le\sqrt{8\pi\sqrt r}\sqrt L e^{-\gamma r},\qquad L\ge\frac{(1-\epsilon)^2 e^{2\gamma r}}{8\pi\sqrt r}.
```

The tilted offset mass is at most $`2^{-j^4}`$. A single flip changes the tilt log by at most $`4\log(2)(1+|j|)^3`$, summable against this bound. Block corrections have bounded odds because the block is fixed and positive. Every fourth coefficient receives $`-24\log2`$ and the correction has magnitude at most $`\log4`$.

For the easy side truncate to $`|j|\le H`$ at tail below $`\epsilon/2`$ with fixed $H$. At each retained level a quadratic penalty $`-A(s-j)^2`$ on the easy product gives outside-to-inside odds at most $`e^{-A}/p_j`$, which tends to zero at each fixed length. The conditional law inside is exact. Mix these approximants using the renormalized tilted level masses. This uses at most $`2H+1`$ labels for TV below $`\epsilon`$. No uniform bound on the coefficient $A$ was required.

## Verification boundary

The parent Python and Lean checks replayed. Here Python checks the rational intervals and finite incidence identities. Lean 4.19.0 at trust zero checks the complete-ball root step with standard axioms. Differentiation, the interface to the interval calculation, the product input and asymptotic comparisons remain hand arguments. Reopen on an escaping derivative interval, a failed moment identity or a rival outside the product theorem's colors within the stated model. No priority or general cost characterization is claimed.

```sh
python3.13 -B metrics/information-dec20b/j20-check-matched.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-matched.lean)
```
