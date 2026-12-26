# Two branches in the signed correction

This is a local extension of [the direct placement and correction (8)–(10)](../sim-limit-averages/bands.md#one-physical-experiment-two-reference-weights) and [its fixed source interpretation (11)](../sim-limit-averages/paths.md#fixed-source-distributions) at `f317360fbcbf746bfb0ccd82abd9e96da436311c`. Use the [weight-only model](../sim-limit-yes/result.md#same-weights-populations-and-costs-throughout) at `5da4a8f3fe0f8ea428aeb1866db8a74762420d17`. All earlier cost and conditioning assumptions are retained.

## The loss to test

For two predetermined weight functions $`0\le e_j\le1`$ write

```math
A_j(Z)=\frac1W\sum_w e_j(w)P_Z(w),\quad
c_j=\max_{Z\ {\rm no}}A_j(Z),\quad a_j(Z)=A_j(Z)-c_j . \qquad (1)
```

For an eventual small input $`x`$ at index $`i`$ in the requested band, let $`Z_x`$ be the graph on $`b`$ vertices produced by the pool insertion in (8) of the parent. Condition its law on good placement $`G`$. This includes the fresh internal bijection. Suppose $`\max_j a_j(Z)\ge g`$ for every yes source. If branch one has the larger mean for a particular yes input then

```math
\mathbb E[\max_j a_j(Z_x)\mid G]-\max_j\mathbb E[a_j(Z_x)\mid G]
=\mathbb E[(a_2(Z_x)-a_1(Z_x))_+\mid G]. \qquad (2)
```

Interchange the indices when branch two has the larger mean. The leftmost expectation is at least $`g`$. The loss can exceed $`g`$. A table with yes vectors $`(1,0),(0,1)`$, no vector $`(3/4,3/4)`$ and equal mixing on the two yes rows gives individual margin $`1/4`$ but margin $`-1/4`$ in both mean coordinates. These are normalized entries, for example multiply both coordinates by $`1/2`$ for two equal sets of columns. This example is only a table. Its no ceiling can even be attained by a placed no row in that table.

## A sufficient test using placed means

Use $`N=\binom V2`$, $`R=(\log_2 N)^{3/2}`$, $`b=\lfloor\delta V\rfloor`$, $`s=\lfloor b^\beta/128\rfloor`$, $`v=128s`$, $`m=\binom v2`$ and $`n=\binom s2`$ with the small fixed $`\delta,\beta`$ of the parent. For each requested band of width $`d`$ fix the entire placement law before the input arrives. Write $`K=|X|`$ for the number of edges of the auxiliary product completion on the $`P=\binom{\lfloor b/4\rfloor}2`$ pool positions. Optionally fix two functions $`0\le f_j(K)\le1`$ in advance. Taking both identically one gives the unchanged placement. Define unnormalized means, setting terms off $`G`$ to zero,

```math
L_j(x)=\mathbb E[\mathbf1_G f_j(K)A_j(Z_x)],\quad
t_j=\max_{y\ {\rm no\ in\ band}}L_j(y),\quad
\Gamma=\min_{x\ {\rm yes\ in\ band}}\max_j (L_j(x)-t_j). \qquad (3)
```

One-label bands need only constants. For mixed bands, it suffices that $`\Gamma\ge C/b^2`$ and $`(d-1)R\le c b^2\Gamma`$ for a sufficiently large constant $`C`$ and small constant $`c`$. Uniformly over starts, a diverging normalized lower bound allows growing widths up to that bound and $`n+1`$, provided (3) holds on those bands. Alternatively replace $`t_j`$ by the upper bound $`c_j\mathbb E[\mathbf1_G f_j(K)]`$. In particular with no filters it suffices for the loss in (2) to be at most $`g/2`$ on every yes input. Choices of the scores and bounds are nonuniform constants. No branch queries a label, index or winning selector.

## Why the correction survives

Use the parent's forced edge counts $`B_1,B_2`$, optional count range $`0\le h\le J`$, $`U=\lceil m/4\rceil`$ and $`H=|X_{E(S)}|`$ on the live vertices $`S`$. At index $`i`$ the inserted graph has $`H+U+i`$ edges on $`S`$ and $`B_2+K+U+i`$ edges in the source. Draw $`h`$ uniformly, then its uniform subset. In branch $`j`$ retain the positive corrected draw with probability

```math
M_j=\mathbf1_G f_j(K)e_j(w),\qquad
w=B_1+B_2+K+U+h ,
```

extending the selector by zero off the middle weights. Otherwise output zero. Use the same original law for both branches. Let $`p_j(x)`$ be the resulting positive mean. Put $`\kappa=W/(J+1)=\Theta(1)`$. For an input-independent offset $`D_j`$ we have

```math
\left|p_j(x)-(\kappa L_j(x)-D_j)\right|
\le E_d,\qquad E_d=O((d-1)R/b^2)+o(b^{-2}). \qquad (4)
```

Here is the separate accounting for each branch.

1. At fixed placement, each middle weight occurs once as $`h`$ varies. Using a uniform subset at $`h-i`$ in the comparison restores that weight exactly. The safe order conditioning costs $`2^{-\Omega(V)}`$ in the original mean. Thus the selected reference mean is $`\kappa L_j(x)`$ up to this error. Returning to $`h`$ costs $`O(iR/N)`$ by the parent's telescoping variation bound since $`f_j(K)`$ is fixed in this sum. Truncation and discards cost $`o(b^{-2})`$ in the unconditioned mean.
2. Use [literal removal (9)–(11)](../sim-limit-raw/bands.md#remove-both-signs-of-a-literal) at `4dfaefff9be4c5ce7f0de09c82f708c0a41e8d7d`. At a falling literal replace by one and set $`u_*=-1`$. At a rising literal replace by zero with normalized read probability $`r_e`$ and set $`u_*=r_e`$. Otherwise set $`u_*=0`$. Before the fresh bijection the rule is fixed. Its subtraction on average over that bijection is $`\mathbb E[M_j u_*(H+U+i)/m]`$. Take $`D_j=\mathbb E[M_j u_*(H+U)/m]`$. This term may be large. It is shared across inputs **within the branch**.
3. For the residual slope remove $`\mathbf1_G`$ at negligible cost. At each fixed exterior setting the [signed approximation (13)](../sim-limit-scattered/transfer.md#signed-correction-on-the-other-pool) at `0b4b217f4cb6b024f1494e7db5e4603cc168798b` replaces $`u_*`$ by $`\sum_{e\in E(S)}r_e\Delta_e y`$ with mean absolute error $`o(b^{-2})`$ at pool scale. Here $`y`$ denotes the truncated output on the auxiliary completion. Now $`f_j(K)e_j(w)`$ depends only on $`K`$ for that setting. Average $`S`$ with inclusion probability $`m/P`$, then apply the [arbitrary weight multiplier estimate (4)](../sim-limit-scattered/variation.md#moving-the-multiplier-past-a-read) at `96353e2ec5bafdefe6999d9382f765616d216d72`. This gives $`|\mathbb E[M_j u_*]|/m=O(R/b^2)`$ and proves (4). A winner depending on $`Z_x`$ could depend on $`S`$, the fresh bijection and the input. Inserting its indicator before this step would lack these justifications. The signed bound alone gives no corresponding bound on $`\mathbb E|M_j u_*|`$ at that scale.

For each branch separately, take the maximum corrected no mean $`q_j`$. From (4),

```math
\left|
\min_{x\ {\rm yes}}\max_j(p_j(x)-q_j)-\kappa\Gamma
\right|\le 2E_d . \qquad (5)
```

Indeed $`q_j`$ differs from $`\kappa t_j-D_j`$ by at most $`E_d`$. Maxima and minima preserve uniform errors. The winning branch can vary with the yes input in this analysis. Every no must be sound in both branches. Formula (5) also diagnoses a negative margin larger than the error for a method separating the corrected means. It makes no claim about all possible fixed circuits.

Under the stated size conditions the left inner margin is at least $`\tau=b^{-2}`$. Take $`O((n+1)b^4)`$ independent positive draws in each branch. Hoeffding and a union bound over two branches and at most $`2^n`$ inputs fix both lists within $`\tau/4`$ simultaneously. In each branch use the integer ceiling of its list length times $`q_j+\tau/2`$ as a count threshold, returning zero for an unattainable threshold. Every no fails both. Every yes passes at least one. OR the two bits. The count tables have quadratic cost in the list lengths and the retained draws have the parent's fixed polynomial bound. This gives one polynomial exponent in $`n`$ across starts and widths. The proof is structural and uses no uniform procedure for computing the thresholds.

[Selectors.lean](Selectors.lean) checks (2), scalar margin and maximum inequalities, the threshold and OR implications and the two-row obstruction with different positive scales. The placement, signed estimates, sampling and circuit realization remain hand arguments.
