# One section for all open executions

**Author result, signed support.** For a full-dimensional body in dimension $d$, the best common correction rank for a fixed graph is the affine dimension of the observed backward vectors minus $d$. Here is a way to make that excess small **even if every compatible execution counts**. On a complete McCormick block with $b$ labels it gives rank at most $b$. All executions with the same gradient have identical backward vectors in the resulting graph. The price of the construction is made explicit in terms of a certificate below.

## 1. Which choices count

Use the [two-slot normalization](../ordered-residuals/residuals.md#signed-pairing-and-triangular-coupling) at `5c656217e2a859aea5b65923c7c8701a2c3900ef`. Collect affine operations, leaving one positive part for each physical binary maximum. With raw input $y$, strictly lower triangular $N$ and biases allowed, write

```math
s=Ly+c+Nh,\qquad h=[s]_+,\qquad f=a^\top y+a_0+\beta^\top h,\qquad \delta_i=m_i(\beta_i+(N^\top\delta)_i).
```

The backward vector $\delta$ records the coefficient **passed into the gap**. On an open region of constant ternary record, $`m_i`$ equals one at positive gaps, zero at negative gaps. Allow either bit at every gap tied throughout that region, independently. Even all fractional choices in the unit interval give the same affine hull by multilinearity in the physical masks. The open region must approach zero. We take **every** such record and choice. A generic point in each open region suffices to evaluate its record. The output gradient is $`v=a+L^\top\delta`$, since resolving a persistent tie either way leaves the same affine function there. No limit of directions through generic regions is discarded.

An arbitrary word compatible only at the point zero has a different meaning. For example, use two copies of the same hinge on a line and average them. The open executions have passed vectors $`(0,0),(1/2,1/2)`$. The two other binary words at zero give spurious gradients. Conversely for $`[[y]_+]_+`$ on the negative ray the second gate is persistently tied. Its two choices give different backward vectors with the same zero gradient. Both are included.

Let $U$ be the span of all differences of observed vectors, with $`A=L^\top`$. For the exact support of a full-dimensional polytope every vertex has an open normal cone incident to zero. A finite affine subdivision gives a region approaching zero within each such cone. Hence $AU$ is the full gradient space. For a linear section $S$ of $A$ measure the dimension of $`(I-SA)U`$, including differences between executions of the same gradient. Then

```math
\min_S\dim (I-SA)U=\dim(U\cap\ker A)=\dim U-d .                    \qquad (1)
```

Indeed subtraction fixes the kernel in $U$. Conversely choose a right inverse of the restriction to $U$. Its range lies in $U$, so all corrections lie in the indicated kernel. This permits every section in the comparison, including ones mixing distant gates.

## 2. Certificate and cost

Take the [sign coordinates and vertex criterion](../incident-pairs/gates.md#1-sign-coordinates-and-vertex-certificates) at `f31a422817bb69cd07500c71efc079ea02c1b908`. The gradient $`v=(t,C)`$ has $`d=b+\binom b2`$ coordinates. Use the slacks $`F_l(v)=1+n_l\cdot v`$ given by

```math
1+a t_i,\qquad 1+a t_i+c t_j+ac C_{ij}\qquad (a,c\in\{-1,1\},\ i\lt j).
```

There are $`m=2b+4\binom b2`$ rows. For a vertex put $`\theta_i=|t_i|`$, $`A_i=\theta_i`$ and $`A_{ij}=\theta_i+\theta_j-1`$. For every coordinate $k$, $`|v_k|=|A_k|`$. In particular $`A_{ij}=-1`$ at two half-integral singles.

Suppose a signed affine and binary maximum graph with $H$ physical maxima supplies the following continuous piecewise linear signals on all prices. It suffices to meet the stated conditions on a dense open set of prices with unique winner $v$.

* Nonnegative multipliers $`\lambda_l`$ satisfy $`y+\sum_l n_l\lambda_l=0`$ and $`\lambda_l F_l(v)=0`$.
* Nonnegative tags $`p_l`$ are positive exactly when $`F_l(v)\gt0`$.
* Signals $`g_k`$ have strict sign $`v_k/A_k`$ when $`A_k\ne0`$, unrestricted otherwise. Signals $`q_i`$ have strict sign $`2\theta_i-1`$.

Values need no lower margin. The helper graph may be shared, have any depth and have persistent ties. The total size will be $`H+m+2d+2b`$ binary maxima with $`O(b^2)`$ additional wires, constant additional comparison depth and small integer constants. Free affine sums can use balanced trees. We work at exact all-real prices without randomness. Every control signal is computed once and shared between its uses.

## 3. Give the switches zero input on purpose

Mask the multipliers and form residual prices

```math
M_l=[\lambda_l-p_l]_+,\qquad u=y+\sum_l n_l M_l .
```

On the dense set $`M_l=\lambda_l`$ and $u=0$. Also $`\sum_l M_l=y\cdot v`$ by complementarity. These identities for the values extend by continuity, with support in place of the last inner product. Use the [earlier switches](../incident-pairs/gates.md#3-reading-the-value-with-an-affine-dependence-on-node-flags), now **at this residual**,

```math
J(x,g)=[x+g]_+-[g]_+,\qquad z_k=2J(u_k,g_k)-u_k .
```

Return

```math
\sum_l M_l+\sum_i J\left(z_i+\sum_{j\ne i}z_{ij},q_i\right)-\sum_{i\lt j}z_{ij}.                 \qquad (2)
```

All $`z_k`$ and second switches vanish in value, so (2) is the exact support everywhere. The vanishing part changes **how** the derivatives reach the raw price.

Choose any open execution and any resolutions on persistent ties. Within it choose a point of the dense set. At the second switches both comparisons are strict since their signal input is zero and $`q_i`$ has the prescribed strict sign. Their passed coefficients are $`\theta_i,-\theta_i`$. The net incoming coefficient into $`q_i`$ is zero. The incoming coefficient into $`z_k`$ is exactly $`A_k`$.

If $`A_k\ne0`$ both first comparisons are strict. The passed coefficients in that pair are $`A_k+v_k,-(A_k+v_k)`$ and the coefficient into $`u_k`$ is $`v_k`$. If $`A_k=0`$, both passed coefficients vanish even with **different** choices on the two tied gates, and $`v_k=0`$. Hence these formulas hold in both cases. The net incoming coefficient into $`g_k`$ is always zero.

The incoming coefficient into $`M_l`$ is now $`1+n_l\cdot v=F_l(v)`$. If this is positive the mask gap is strictly negative. If it vanishes any mask passes zero. Thus **every** masked multiplier has passed coefficient zero. All ports into the helper graph have total coefficient zero. Reverse induction gives zero at every physical gate of that graph, even with arbitrary persistent ties, reconvergence or shared internals. The only surviving backward rows are the displayed switch pairs, determined by the gradient alone.

## 4. Exact optimized rank of this graph

The passed vector has the form $`\delta_v=c+Rv+T\theta(v)`$ with constant matrices. All binary differences have constant flags, and they span the $d$ coordinates by evaluation at the empty, singleton and doubleton words in the original chart. Thus $`L^\top R=I`$. This same $R$ leaves zero correction for binary differences and at most $b$ dimensions for **every** difference together. Changing back to the original coordinates is invertible on differences.

For $`b\ge4`$ the optimized rank is exactly $b$ in this graph. Project $U$ to the second switch coefficients, which read all flags. Its image contains the indicators of all triples by using vertices half-integral on just those triples, with a negative triangle. These span by subtraction and summation. Its kernel already contains a copy of the $d$-dimensional binary difference space. Hence $`\dim U=d+b`$ and (1) applies. At $b=3$ the flag span is one-dimensional. At smaller sizes all vertices are binary.

This gives no general lower bound of $b$ after redesign. The [last varying coefficient obstruction](../incident-pairs/gates.md#5-why-zero-on-every-fractional-vertex-is-impossible) still rules out rank zero for $`b\ge4`$. The present control is deliberately redundant. Removing even the whole vanishing part preserves the scalar function while changing its backward vectors.

## Checks

[Rank.lean](Rank.lean) verifies both subspace inclusions behind (1), the attaining section and dimension identity, the mask argument and the paired coefficients with independent resolutions at zero amplitude. Axioms are `propext`, `Classical.choice` and `Quot.sound`. [readout.py](readout.py) records exact integer forward and reverse executions at the certificate interface. It checks all 12, 104 and 1,760 vertices on three, four and five labels with four tie policies per vertex. The observed affine ranks are 7, 14 and 20. The finite test supplies complementary multipliers and valid signs directly. The graph assembly, all-resolution quantifier and flag span are hand proofs. Realization of the certificate is a separate cost.
