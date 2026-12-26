# Testing all local words against one global proposal

RANK · `cr-one-scalar` · candidate hand proof · 26 December 2026 UTC

## A fixed stationary instrument

Let $`d\ge4`$ be fixed, $`D=d+1`$, $`e`$ the first unit vector in $`\mathbb R^D`$, and $`\Pi=I-ee^\top`$. The memory of dimension $`2D`$ consists of input $x$ and buffer $y$, each of length $D$. Use the following **fixed** ten-letter instrument, a simplification of [the six-bit gates](../cr-noise/lower.md#a-stationary-instrument-with-a-separator-that-survives-noise) at `925ef7dcfbc1ec4b4d7c686079157a6dccae9ed1`. Put $`\Delta(X)=\mathrm{tr}(X)I/(2D)`$. One separator letter has map $`\Delta/2`$. Each of eight active letters has map $`\gamma^2`$ times its raw map. A vector update $K$ means $`X\mapsto KXK^\top`$.

| Letter | Raw update |
| --- | --- |
| Start | Prepare $`(e,0)`$ times input trace at the density matrix level |
| Clear | Set buffer to zero |
| Half | Halve buffer |
| Plus or Minus | Add or subtract $`x_1/4`$ in the first buffer coordinate |
| Input or Buffer | Cycle that register one place left |
| Read | Replace the input by the buffer and clear the buffer |

Take any fixed positive $`\gamma`$ small enough that the sum of active maps is dominated by $`\Delta/2`$ in completely positive order. For example let $S$ be the sum of squared Frobenius norms of their raw Kraus matrices, using the matrix units with one output row for Start. Take $`\gamma^2=1/(8DS)`$. The sum of the scaled Choi matrices has norm at most $`1/(8D)`$, below $`1/(4D)`$. The remaining letter completes the instrument to $`\Delta`$. Start from $`I/(2D)`$ and end by trace. Thus one unobserved symbol separates its past from its future. The instrument and its stationary law are independent of the horizon. Independent visible erasure with survival $`r_N`$ multiplies visible maps by $`r_N`$ and uses $`(1-r_N)\Delta`$ at the mark.

Throughout we use the actual labelled observations. In particular the proposal sees no control or mask other than those observations. At length $N$ it is an arbitrary real vector $f$ of $M$ scalar chronological trains of width at most $W$ apiece, $`Q=\|f\|^2`$ pointwise and $`\sum Q=1`$. Normalize all terms together. We write $P$ for the observed target law. We permit $Q$ even on target zeros.

## Programs for the tangent test

Fix $`T,b`$ as in [the moment comparison](response.md#scales-and-test). One slot loads a real matrix with entries in $`[-1,1]`$, truncating toward zero to $b$ binary places and saturating at magnitude $`1-2^{-b}`$. Clear, process the signed digit matrices from low to high significance, then Read. For one digit, use Half, then scan every buffer row. In each row scan all input coordinates, taking two additions followed by an input cycle per coordinate. The signs are both positive, both negative or one of each according to the signed digit. End each row with one buffer cycle. The update is $`y\mapsto(y+Ax)/2`$ for digit matrix $A$, with orientation restored. A slot costs $`2+b(1+D(3D+1))`$ letters.

Use a separator, Start, slots for $`g_0,\ldots,g_T,\Pi G^\top`$ in this order and a separator, with the $g$ and $G$ rotations in $`SO(D)`$. Require visibility of **every** letter in this trial. Denote by $w$ this word of length $L$, where

```math
 L=3+(T+2)(2+b(1+D(3D+1))),\qquad
 \rho=r_N^L\gamma^{2(L-2)}/4.
```

Write $`y=g_T\cdots g_0 e`$. The map of $w$ is $`p_w\Delta`$ where

```math
 p_w=\rho\, a(w)^2,\qquad
 \left|a(w)-\|\Pi G^\top y\|\right|\le (1+D2^{-b})^{T+2}-1 .
 \qquad (1)
```

Here $`a(w)`$ is the norm after the rounded matrices act on $e$. Telescope on the rotations and projection, each of norm at most one and changed by at most $`D2^{-b}`$. Programs are tests of individual words. The encodings are finite and measurable. They need not be injective.

## Simultaneous empirical control

Use disjoint trials of length $L$ leaving one site between consecutive trials. Let $J$ be their number, at least $`N/(L+1)-1`$. The trial words are independent in the target after marginalizing the gaps. For exterior observations $z$ outside trial $j$ let $`P_{-j}(z)`$ be their target marginal. The map of the unobserved trial is $`\Delta`$. The two separators therefore give, for every program $w$,

```math
 P(z,w)=P_{-j}(z)p_w .
 \qquad (2)
```

All exterior observations, including the intervening sites, will be **pinned**, never marginalized in the representation of $f$.

Assume $`L=o(\log N/(1+\log(1/r_N)))`$ and $`L=N^{o(1)}`$. Then $`\rho=N^{-o(1)}`$ and the number of distinct program words is at most $`10^L=N^{o(1)}`$. Put $`t=N^{-1/5}`$. For each $j$ keep precisely the exteriors for which the count of each program among the other trials, divided by $J$, differs from $`p_w`$ by at most $`2t`$. Write $`\mu(j,z)=P_{-j}(z)/J`$ there and zero elsewhere, with zero-mass exteriors excluded. With target probability tending to one all these tests pass, by the variance of a binomial count, the union bound and $`1/J=o(t)`$. Hence $`\mu`$ has mass $`1-o(1)`$. In fact the failure probability is at most $`N^{-3/5+o(1)}`$. The same exteriors are used for every insertion.

For any nonnegative function $F$ of the full word, summing insertions with accepted exteriors gives

```math
 \frac1J\sum_{j,z\ {\rm kept}} F(z,w)
 \ \le\ (p_w+3t)\sum_{\xi}F(\xi).
 \qquad (3)
```

Indeed a full word contributing even once has at most $`J(p_w+2t)+1`$ occurrences of $w$. If $F$ is bounded by $P$, the sum on the left is also at least $`(p_w-t)(\sum F-N^{-3/5+o(1)})`$ for $`p_w\ge t`$, since words passing the global tolerance $t$ contribute at every occurrence of $w$. No assumption on the proposal's typical counts is involved.

Substitute the real vector

```math
 F_{j,z}(G,g_0,\ldots,g_T)=\frac{f(z,w)}{\sqrt{\rho P_{-j}(z)}}.
```

At every programmed tuple simultaneously,

```math
 \int \|F_{j,z}\|^2\,d\mu \le a(w)^2+3t/\rho
 \qquad (4)
```

by (3) on $Q$, **including target zeros**. In particular an exact center costs only the additive term, and near centers cost their squared rounding error as well. The distinction between a validated exterior and a selected full word matters at those inputs.

For an insertion with $`p_w=N^{-o(1)}`$, write $`R=Q/P`$ on positive target mass. Then

```math
 \begin{aligned}
 \int R(z,w)^k\,d\mu &\le (1+3t/p_w)\mathbb E_P R^k,\qquad k\ge1,\\[0pt]
 \int\min(1,R(z,w))\,d\mu &\ge 1-\mathrm{TV}(P,Q)-N^{-1/5+o(1)}.
 \end{aligned}
 \qquad (5)
```

Use (2) and (3) with $`P R^k`$ and $`\min(P,Q)`$ respectively. More generally for **any** bounded function $`0\le H\le1`$ the integral of $`H(R(z,w))`$ differs from $`\mathbb E_P H(R)`$ by at most $`N^{-1/5+o(1)}`$. This comparison samples one coordinate of an actual full law. It does not assume independence of exterior amplitudes across different choices of trial.

## Rank before observations

For one $j$, as $`g_i,\ldots,g_0`$ vary, the functions of **all** other rotations, the exterior and the term index span dimension at most $`R_0=MW^2`$. Indeed the slots form one consecutive interval with two boundary bonds per term. Multiplication by the factor depending on the exterior in (4) preserves the span. This applies to one fixed set of scalar functions across all cuts, regardless of the size of the tables inside the slots.

Representatives chosen separately at each trial need care. Equation (4) bounds the average over $j$ at any one fixed program. It gives no such estimate on a program **chosen as a function of** $j$. We use the [good segment method](../../../../../../../../metrics/information-dec20b/j20-rank-fixed-puri.md#simultaneous-interpolation-on-good-inputs) at `a4489ee5042ca5b3663dfa14db6a0461db615451`.

Write $`\mu_j`$ for $J$ times the measure on the $j$ fiber. For $`p\ge2`$ set $`K=(2R_0)^{10p}`$. Under independent Haar rotations the integral of $`\|F_{j,z}\|^2`$ over $`\mu_j`$ and all the rotations is at most $K$ except for a fraction at most $`2/K`$ of the trials by (4). Set the column and output to zero on these exceptional trials. For a remaining trial call a segment through $`g_i`$ good if the integral over $`\mu_j`$, independent Haar $G$ and remaining rotations is at most $`K^{i+2}`$. Beginning with the empty segment, a good segment extends to a bad one with probability at most $`1/K`$ over the next Haar rotation.

At each segment choose a basis of actual good argument tuples with maximum absolute determinant in fixed coordinates on their span. A single column replacement bounds each expansion coefficient by one in absolute value. Pad with zeros to $`R_0`$. Expand the first column function of $`g_0`$, using zero for a bad initial rotation. For each further rotation restrict all the old representatives at that rotation and expand in the next basis. If even one of those extensions is bad use the **zero matrix for that entire step**. This depends on the new rotation alone. All choices are measurable since the encoding is finite. At each successful step the expansion is an identity of functions on every remaining argument, including the whole exterior. Thus one obtains a column $B$ from the first vector and $T$ matrices with entries bounded by one, and a matrix $`P_{j,z,G}`$ with columns the values at the final representatives. We have

```math
 \widehat F_{j,z}=P_{j,z,G} B,\qquad \|B\|\le R_0^{T+1},\qquad
 \int\|P_{j,z,G}\|_{\rm HS}^2\,d\mu_j\,dG\le R_0 K^{T+2}.
 \qquad (6)
```

Here $`\widehat F=F`$ on success and zero on failure. Include discarded trials as failures. Averaged over $j$ the failure probability is at most $`(3+TR_0)/K`$ under independent Haar rotations of the $g$ slots. It uses neither $G$ nor $z$, so the same bound holds whenever the $g$ slots have that joint marginal. The moment upper bounds survive setting failures to zero. A bounded overlap can lose at most the failure probability.
