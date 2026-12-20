# Component counts throughout the transition for bounded groups

MIX · i20-mix-vanishing · [Unrestricted bounds and notation](i20-mix-vanishing.md) · [Fixed-bias group formula](i20-mix-variance.md). Handwritten derivation. The global cost is at most two. Fix a bound $k$ on group size in triples. Each component has its own partition into groups of at most $k$ triples and may use any positive visible pairwise law within each group. There is no degree restriction inside a group.

**Result.** Let $`M_k`$ be the minimum number of components and $`\Delta=n\log(1+\rho^2)-\log2`$. For $`\rho\downarrow0`$ uniformly in $n$ with $`\Delta>0`$,

```math
 \log M_k=\Theta_k\left(1+\Delta/\rho+\log(1+\Delta/\rho^2)\right).
```

At $`\Delta\le0`$ one component suffices. In particular a bounded count can only gain $`O_k(\rho^2)`$ over the one-law log cost, with constant also depending on the count. For $`k=1`$ the bound below is linear in that count. Arbitrary dense components remain outside this proof.

The upper bound and lower terms $`1+\Delta/\rho`$ are already [proved](i20-mix-vanishing.md) with a block-product construction and unrestricted converse. Write $`b=2\rho/(1+\rho^2)`$ and let $R$ be the target tilted to parity mean $b$, so $R$ is proportional to $`P^2/U`$ with $U$ uniform. We prove for a mixture $Q$ of $M$ components

```math
 \log\frac{(1+\rho^2)^n}{C(P,Q)}
 \le C_k M^5 b^2 \qquad\text{if } M^2 b\le c_k. \qquad (1)
```

Here and below $`C_k`$ can increase and $`c_k>0`$ can decrease from line to line. At $`k=1`$ the power five can be replaced by one and the condition by $`b\le c_1'`$ for a constant $`c_1'>0`$ unrelated to the entropy slope. To see why (1) suffices, if $`\Delta/\rho\ge\log(1/\rho)`$ the unrestricted lower bound already covers all terms. Otherwise $`\log(1+\Delta/\rho^2)=O(\log(1/\rho))`$, so failure of the smallness condition already suffices. When (1) applies use $`\Delta\le C_k M^5 b^2`$ and $`M\ge2`$.

## Group features

On a group of at most $k$ triples use the vector of all unary signs and all products of two distinct signs. These features are orthonormal under uniform. For a pairwise law $q$ on that group let $v$ be the vector of means. Then

```math
 D(q\Vert U_{\rm group})\le C_k\|v\|^2.
```

Indeed if $`\|v\|_1\le1`$ the density ratio one plus the linear combination of features with coefficients $v$ is nonnegative, matches the means, and has chi-square divergence $`\|v\|^2`$. The Gibbs law maximizes entropy with these means by nonnegativity of divergence to $q$. Otherwise use the bounded alphabet and $`\|v\|^2\ge1/\dim v`$. In particular total variation from uniform is at most $`C_k\|v\|`$. For any nonempty product of **whole** parity signs the expected value under $q$ is bounded in absolute value by $`C_k\|v\|^2`$. To verify this for small $`\|v\|_1\le1/2`$, put $`l=\log(q/U_{\rm group})`$. When $`\|v\|`$ is sufficiently small depending only on $k$, total variation gives $`\|l\|_\infty\le C_k\|v\|`$. Then $`e^l=1+l+O_k(\|v\|^2)`$ and the first two terms are orthogonal to the parity product. Outside this neighborhood enlarge the constant.

## A simultaneous test for the entire list

Form the list of all groups over all partitions, retaining duplicates as separate entries. Color these entries so within each color no group of **any** partition meets two different entries. There are $`L=O_k(M^2)`$ colors. Indeed each entry meets at most $kM$ groups, each of which meets at most $kM$ entries. Greedy coloring suffices. At $`k=1`$ one may instead list each singleton once and take one color.

Write $Y$ for the concatenated feature vectors. In each color project orthogonally onto the span of the $M$ mean vectors for that color under the original components. Let $`\Pi`$ be the direct sum of those projections and define

```math
 B=\Pi-\mathop{\mathrm{diag}}\nolimits_g(\Pi_{gg})
```

by removing its diagonal group blocks. Let a group entry be heavy when $`\mathrm{tr}(\Pi_{gg})>1/2`$. There are at most $2ML$ such entries. Set $H$ to be the union of their triples, so $`|H|\le2kML`$. We have $`\|B\|_{\rm op}\le1`$ by the difference of two positive contractions, and $`\|B\|_F^2\le ML`$.

Fix one component with mean vector $`v=\mathbb E Y`$ over the whole list. Then $`\Pi v=v`$. For $`s=v^\mathsf{T}Bv`$ we have

```math
 s=\sum_g v_g^\mathsf{T}(I-\Pi_{gg})v_g
 \ge \tfrac12\sum_{g\ \mathrm{not\ heavy}}\|v_g\|^2,\qquad
 \|Bv\|^2\le s.
```

The last inequality follows by squaring each positive contraction. This construction avoids measuring unknown correlations inside any of the components' own groups.

## Removing the tilt on heavy groups

Use $`W=\prod_{i\notin H}(1+b s_i)`$ with $`s_i`$ the parity sign on triple $i$. For the fixed component $q$, let $`\tilde q\propto q W`$, still a product on its own partition. We claim

```math
 \log\mathbb E_q W\le C_k b s,\qquad
 \|\mathbb E_{\tilde q}Y-v\|^2\le C_k M b^2 s . \qquad (2)
```

For the first inequality factor over actual groups of this component. On each actual group $a$ touched by the tilt, expand the local product and use the whole-parity estimate to bound its expectation by $`1+C_k b\|v_a\|^2`$. Every such group is nonheavy. For the second inequality the local density ratio of a tilt to uniform is a product of parity factors, bounded within $`C_k b`$ of one, and its unary and pair means vanish. More precisely, on each actual group $a$, tilt both $`q_a`$ and the local uniform law by the same product. The change in expectation of any unary or pair observable under $`q_a`$ is at most $`C_k b\|v_a\|`$ since its covariance with the tilting product is zero under uniform and the product minus one has supremum norm $`O_k(b)`$. The same bound holds for singletons whose means enter a pair spanning two actual groups. Thus the squared mean shift for an entry is at most $`C_k b^2`$ times the sum of $`\|v_a\|^2`$ over the touched actual groups it intersects. Each actual group meets at most $kM$ entries, proving (2).

For $`\mu=\mathbb E_{\tilde q}Y`$, (2) and the preceding projection inequalities imply

```math
 \mu^\mathsf{T} B\mu\ge s/2,\qquad \|B\mu\|^2\le4s
```

when $`M^2 b\le c_k`$, by expanding about $v$. At $`k=1`$ the duplicate-free list removes the factor $M$ in (2).

## Controlling the exponential test

Under $`\tilde q`$ each color consists of independent bounded blocks by construction. Write $`Z=Y-\mu`$. For any single color, suppressing the color subscript, we have

```math
 \log\mathbb E\exp(t Z^\mathsf{T}BZ)
 \le C_k t^2\|B\|_F^2 \quad (|t|\le c_k).
```

Here is a direct argument. Independent centering and bounded norm per group imply $`\mathbb E e^{u^\mathsf{T}Z}\le e^{C_k\|u\|^2}`$ by Hoeffding. Retain each group independently in a set $A$ with probability one half. The quadratic form is the average over cuts of $`4 Z_A^\mathsf{T} B_{A,A^c} Z_{A^c}`$ because the diagonal blocks vanish. Apply Jensen and then the linear estimate conditionally to $`Z_A`$. For $`D=B_{A,A^c}`$ it remains to bound $`\mathbb E e^{C_k t^2\|D Z_{A^c}\|^2}`$. Represent this exponential by averaging $`e^{\sqrt{2C_k}t G^\mathsf{T}D Z_{A^c}}`$ over an independent standard Gaussian $G$. Apply the linear estimate once more. The resulting $`\mathbb E e^{C_k' t^2\|D^\mathsf{T}G\|^2}`$ is a product of $`(1-2C_k't^2\sigma_i^2)^{-1/2}`$ over singular values of $D$, proving the bound since $`\|D\|_{\rm op}\le1`$.

Hölder across colors at exponent $L$ gives an extra factor $L$ in the log bound and restricts $`|t|\le c_k/L`$. Apply the same argument to the linear estimate and combine by Cauchy–Schwarz. Thus, for fixed $`A_k`$ sufficiently large and $`M^2 b\le c_k`$ sufficiently small,

```math
 \begin{aligned}
 \log\mathbb E_q[W\exp(-A_k bY^\mathsf{T} B Y)]
 &\le C_k b s-A_k b s/2\space
 +C_k L A_k^2 b^2(\|B\|_F^2+4s)\\[0pt]
 &\le C_k M L^2 b^2 .
 \end{aligned}
```

All choices are simultaneous across labels. Average the exponential estimate over $Q$.

Finally use the positive test $`f^2=\exp(-A_k bY^\mathsf{T} B Y)/\prod_{i\in H}(1+b s_i)`$. Cauchy–Schwarz gives

```math
 \frac{C(P,Q)}{(1+\rho^2)^n}=\mathbb E_R(U/Q)
 \ge \frac{(\mathbb E_R f)^2}{\mathbb E_Q[W\exp(-A_k bY^\mathsf{T} B Y)]}.
```

By Jensen the log numerator is at least $`-O(b^2|H|)`$. Indeed the quadratic form has mean zero under $R$ because within each color the groups are disjoint and the feature means vanish. Each removed factor contributes exactly the binary divergence to fair in the expected log. This proves (1).

The proof needs independence inside each color before and after a coordinatewise tilt. Dense cross edges can invalidate both the concentration estimate and the identification of the quadratic mean with the form on the mean vector. A rate comparison with growing groups requires an additional argument.
