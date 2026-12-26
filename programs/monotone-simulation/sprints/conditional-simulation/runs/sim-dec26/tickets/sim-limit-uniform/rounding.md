# Exactly equal masses in the hidden comparison

**LIMIT · candidate for [obstruction](../../../../../../OBLIGATIONS.md).** Use the [direct linear placement](../sim-limit-hidden/compression.md) at `98bb468c292444954106cef750795ad10545f94f`. At order $`V`$ put $`N=\binom V2`$ and $`R=(\log_2 N)^{3/2}`$. Native HC asks for a clique on at least half the vertices rounded up.

Fix one finite input-independent law per order. Charge binary AND and OR and at most $`\lfloor\log_2 N\rfloor`$ unary NOTs per draw including input negations. Wires, fan-out, constants and sharing are free. Each successive NOT input in a fixed topological order has a positive unbounded-fan-in depth-at-most-two description after freezing any earlier output prefix, reachable or otherwise. Require polynomial mean actual size and polynomial mean total size of all prefix descriptions. The frozen positive continuation may have arbitrary depth.

Take $`b=\lfloor\delta V\rfloor`$ for sufficiently small fixed $`\delta\gt0`$ as in the parent. Join a clique of size $`\lceil V/2\rceil-\lceil b/2\rceil`$ to the $`b`$-vertex source graph $`Z`$. Fill to each middle weight $`w`$ between $`\lceil N/3\rceil`$ and $`\lfloor2N/3\rfloor`$ by prefixes of one uniform ordering of the edges meeting outside vertices. Condition on no threshold clique involving outsiders at the largest prefix even if the joined core is completed. Use independent uniform data relabelling. This preserves the source label. Only $`w`$ is disclosed. Its response $`P_Z(w)`$ averages over the draw, labels and filling.

For a pair of populations $`\mu,\nu`$ on yes and no sources, respectively, fixed across all $`W`$ middle weights, use

```math
F(\mu,\nu)=\frac1W\sum_w
\left(\mathbb E_\mu P_Z(w)-\mathbb E_\nu P_Z(w)\right)_+ .
```

Write $`H`$ for the unrestricted minimum, $`H_m`$ for support at most $`m`$ on each side with arbitrary masses, and $`U_m`$ for a **uniform multiset of exactly $`m`$ graphs on each side**, repetitions allowed. The unrestricted value is the optimal signed gap against every pair with a single weight selector by finite minimax. We have $`H\le H_m\le U_m`$. No monotonicity of $`U_m`$ in $`m`$ is assumed.

## Finite rounding bound

Suppose any family of rows in $`[0,1]^W`$ has variation at most $`B\ge1`$ per row in column order. Use the probability norm $`\|v\|^2=W^{-1}\sum_w v(w)^2`$. For integer $`m\ge1`$ put

```math
M=\min(m,W+1),\qquad A=\min(B,M),\qquad
J(B,M)=\sqrt{A(1+\log(M/A))}. \qquad (1)
```

Every convex combination of a finite set of such rows has a uniform multiset of size exactly $`m`$ from the same set with error $`O(J(B,M)/m)`$ in this norm. We use natural logarithms except when the base is shown.

**Initial support.** Use affine elimination to at most $`W+1`$ rows at zero error. If necessary reduce further to $`m`$ rows by [fractional compression (2)–(3)](../sim-limit-hidden/compression.md#a-finite-compression-lemma) at `03e91443c73a2baba991ce7f35e8b82b84c5a845`. The cost is $`O(\min(1/\sqrt m,\sqrt B/m))=O(\sqrt A/m)`$ in the case when further reduction is needed. Let $`p_i`$ be the resulting masses, $`v_i`$ the rows. Freeze $`\lfloor mp_i\rfloor`$ copies of each and round the remaining counts in $`[0,1]`$, preserving their integer sum.

Track the change $`e`$ in the **sum** of rows from the initial fractional counts, initially zero. Only at the end do we divide by $`m`$. Fix coordinates permanently when they reach zero or one.

**Partial rounding.** At a stage with $`n\gt16B`$ open coordinates set $`k=\lfloor n/8\rfloor\ge n/16`$. Take $`k`$ consecutive bins of columns differing in size by at most one, and subtract the corresponding bin means from each active row. The residual map $`E`$ takes ordinary Euclidean coefficients to combinations of these residuals in the probability norm. Each bin has measure at most $`2/k`$ and a squared residual within it is at most its variation there. Thus the squared singular values of $`E`$ sum to at most $`2Bn/k`$.

While moving the counts inside their unit box, impose all of the following linear constraints on the net movement $`d`$.

1. Preserve the sum of counts and the $`k`$ bin means of the combined response.
2. Impose orthogonality to the leading $`k`$ right singular vectors of $`E`$.
3. Impose $`\langle e,\sum_i d_i v_i\rangle=0`$ for the error at the **start** of this stage.

Whenever more than $`2k+2`$ coordinates are still open there is a nonzero direction satisfying these constraints on those coordinates. Move until a coordinate hits the boundary. The same constraints apply throughout this stage, leaving at most $`2k+2\le n/2`$ open coordinates. Now $`\sum_i d_i v_i=Ed`$, and $`\|d\|_2^2\le n`$ in coefficient space. By the bound on the next squared singular value,

```math
\|e+Ed\|^2-\|e\|^2=\|Ed\|^2
\le \frac{2Bn}{k^2}\|d\|_2^2\le512B . \qquad (2)
```

This is the spectral partial coloring method, compare [Larsen, PartialColor steps 3–4 and correctness](https://arxiv.org/pdf/1711.02860#page=9). Here the extra constraints preserve the denominator and the bin means, and the one scalar constraint removes the cross term. Each halving costs a constant times $`B`$ in **squared** error.

**Last counts.** For the remaining fractions $`x_i`$ use the potential

```math
\Phi=\|e\|^2+\sum_i x_i(1-x_i).
```

While two coordinates $`x,y`$ are fractional, move them to $`x+t,y-t`$ with row difference $`v`$. The potential changes by

```math
2t(\langle e,v\rangle+y-x)+t^2(\|v\|^2-2). \qquad (3)
```

Since $`\|v\|^2\le1`$, choose the sign making the linear term nonpositive and move to the first endpoint. Both directions are available. A lone fractional coordinate would contradict the integer sum. The squared error added in this last part is at most $`\min(M,16B)/4\le4A`$.

If there are any halving stages then $`A=B`$, and the number is at most $`1+\log_2(M/B)`$. In all cases the final count error norm is $`O(J(B,M))`$. Divide by $`m`$ and add the initial approximation error, proving the finite bound.

## Application at the original order

By [the hidden variation bound (1)](../sim-limit-hidden/compression.md#why-variation-is-available) we can take $`B=O(R)`$ for $`P_Z`$. Its proof averages the uniform-subset variation on the free positions and pays an exponentially small safety error at each weight. This uses the earlier [slice lemma (1)](../sim-limit-scattered/variation.md) at `96353e2ec5bafdefe6999d9382f765616d216d72`. In particular the estimate is on the means for one law.

Compress the unrestricted minimizing pair separately. The positive part is 1-Lipschitz and mean absolute deviation is bounded by the probability norm. Since $`W=\Theta(N)`$ and $`J`$ is increasing in each argument, up to constants the bound is

```math
0\le U_m-H\le C\frac{J(R,\min(m,N))}{m}. \qquad (4)
```

Indeed multiplying either argument of $`J`$ by a constant at least one costs at most the square root of that factor by monotonicity and simultaneous scaling. This controls $`U_m-H_m`$ as well. In particular,

```math
m=\Omega\left(b^2\sqrt{\frac{\log N}R}\right)
\quad\Longrightarrow\quad
\left(\frac{b^2U_m}R\to\infty\ \Longleftrightarrow\ \frac{b^2H}R\to\infty\right). \qquad (5)
```

The loss in these units is bounded. The weight information, source order and law have stayed fixed. The issue for smaller support is whether the squared charges at successive scales can really accumulate in the **mean absolute** objective.

[Rounding.lean](Rounding.lean) checks orthogonal accumulation, the open-coordinate count, the scalar stage bound, the swap potential inequality and existence of an endpoint of the required sign. [rounding.py](rounding.py) checks the integral step on 384 mixtures with 240 partial stages, 7,924 final swaps and 64 multistage cases, including heavy atoms and $`m\gt W`$. These are numerical diagnostics with floating tolerances. The singular-value argument, geometric count, parent lemmas and application to arbitrary mixtures are hand proofs.
