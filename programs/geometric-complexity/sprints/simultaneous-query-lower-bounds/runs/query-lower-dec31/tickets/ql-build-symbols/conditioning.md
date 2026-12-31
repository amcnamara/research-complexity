# A bound for arbitrary address partitions

**BUILD · restricted obstruction.** Suppose $`j=u`$, $`n=O(u)`$ and the $n$ slots have at most $u$ symbols each. Put the output in the fixed coordinates where the tags are diagonal. Normalize the nonzero slot directions to unit length. Suppose

* directions of distinct slots have absolute inner product at most $`K/\sqrt u`$ for fixed $K$, and
* within each slot and symbol, the nonzero absolute multipliers have ratio of largest to smallest at most $`u^K`$.

Then full exact sign recovery requires $`m=O(\sqrt u\log u)`$. Symbols may depend on the entire word in any way. The sign of the multiplier is unrestricted, zeros are free, and the bound allows arbitrary conditioning of the real decoding identities. In particular, it applies to any partitions with sign multipliers and a union of a bounded number of mutually unbiased real orthonormal bases. The direction and magnitude hypotheses are genuine restrictions. Below is a quantitative version for general systems.

## Set-up and charge

Use the uniform signs $`x\in\{-1,1\}^m`$ and natural logarithms. Restrict to any nonempty set $`X_0`$ of words and put $`H_0=\log(2^m/|X_0|)`$. After moving to tagged coordinates we may also project the outputs orthogonally by $P$ of rank $`J\gt0`$ and omit zero directions. Normalize directions **after** projection. On $`X_0`$ suppose the $`mj`$ target functions

```math
 t_{is}(x)=P e_s\,\tau_s(x)x_i,\qquad |\tau_s(x)|=1,
```

belong to the span of the following vector functions, together with at most $e$ arbitrary extra vector functions. Each slot $h$ has a symbol $`\sigma_h(x)`$ and contributes one function per active letter $a$,

```math
 v_h f_{ha}(x),\qquad \|v_h\|=1,\qquad
 f_{ha}(x)=c_{ha}\mu_h(x)\mathbf 1_{\{\sigma_h(x)=a\}} .
```

Use a dummy letter for zero multipliers, so that a letter used as active has no zeros on its cell. Write $q$ for an upper bound on alphabet sizes including the dummy, $n$ for the remaining slot count and $L'$ for the number of active cells. Omit empty cells. Choose the fixed rescaling $`c_{ha}`$ to make $`\max |f_{ha}|=1`$, and write $`1/R_{ha}`$ for the minimum nonzero magnitude. These rescalings preserve the span. Full recovery implies the asserted containment by testing each matrix unit separately, even if the same scalar form occurs in many slots. No independence of stored forms is required.

Choose $`w_h\ge0`$ with $`|\langle v_h,v_g\rangle|^2\le w_h+w_g`$ for $`h\ne g`$, and put $`C=\sum_h w_h`$. For any $`\lambda\gt0`$ set

```math
 B_{ha}=8(L'+\lambda+1)R_{ha}^2,\qquad
 D=H_0+\lambda^{-1}\sum_{h,a}\log(1+B_{ha}).
```

I obtain

```math
 mJ\ \le\ 8n(D+\log q+1)+4jD+4e+128C(n+\lambda\log q).
 \qquad (1)
```

Take $`P=I`$, $`q=u+1`$, $`\lambda=u^{3/2}`$ and $`w_h=K^2/(2u)`$ for the opening statement. Then $`L'\le nu`$, $`C=O(1)`$ and $`D=O(\sqrt u\log u)`$ on the whole cube. The same conclusion holds with $`J=\Omega(u)`$, $`H_0=O(\sqrt u\log u)`$, $`e=O(u^{3/2}\log u)`$, $`C=O(1)`$ and $`\sum_{h,a}\log R_{ha}=O(u^2\log u)`$. Thus one can project away troublesome directions, charge some cells separately by dimension, or drop exceptional words. The test uses the remaining parameters. Even a single shared exceptional set of density less than one half costs at most $`\log 2`$ in $`H_0`$.

## 1. Condition on cells while keeping many signs

For each nonempty $`Y\subseteq X_0`$ write $`M_{ha}(Y)=\mathbb E_Y f_{ha}^2`$ for uniform expectation and $`H(Y)=\log(2^m/|Y|)`$. Minimize over these finite choices

```math
 \lambda H(Y)+\sum_{h,a}\log(1+B_{ha}M_{ha}(Y)).
```

Fix a minimizer. Comparison with $`X_0`$ gives $`H=H(Y)\le D`$. Drop cells missing $Y$. For every other cell $`i=(h,a)`$ one has $`B_i M_i\ge1`$. Indeed let $p$ be its probability in $Y$. If $`B_i M_i\lt1`$, then $`8(L'+\lambda+1)p\le B_i M_i\lt1`$. Removing the cell decreases its summand by at least $`B_i M_i/2`$ while the increase elsewhere is at most $`(L'+\lambda)(-\log(1-p))\le 2(L'+\lambda)p`$. This contradicts minimality.

Fix a slot $g$ and write $`p_b=\Pr_Y[\sigma_g=b]`$. For each remaining $i$ use the probability vectors

```math
 r_i(b)=\mathbb E_Y[f_i^2\mathbf 1_{\{\sigma_g=b\}}]/M_i,\qquad
 s_i(b)=\frac{p_b+B_i M_i r_i(b)}{1+B_i M_i}.
```

The dependence on $g$ is implicit. Restricting $Y$ to the letter $b$ of positive probability multiplies $`1+B_i M_i`$ by $`s_i(b)/p_b`$. Average minimality over these restrictions. The entropy cost is at most $`\lambda\log q`$, hence

```math
 \sum_i\sum_b (\sqrt{s_i(b)}-\sqrt{p_b})^2
 \ \le\ \sum_i\sum_{b:p_b\gt0}p_b\log\frac{p_b}{s_i(b)}
 \ \le\ \lambda\log q .                                            \qquad (2)
```

The first inequality follows from $`-\log t\ge 2(1-\sqrt t)`$. The lower bound on $`B_iM_i`$ gives

```math
 r_i(b)\le2s_i(b)\le4p_b+4(\sqrt{s_i(b)}-\sqrt{p_b})^2.             \qquad (3)
```

This controls correlations under squared amplitudes. Counting frequencies would lose this control for arbitrary address partitions.

## 2. Bound the number of small singular values

Work in the real Hilbert space of vector functions with uniform measure on $Y$. Write $`\phi_i=f_i/\sqrt{M_i}`$, and let $A$ have columns $`v_h\phi_{ha}`$. For fixed $g$ and $`h\ne g`$, the overlap of the cells gives, by Cauchy–Schwarz,

```math
 |\langle\phi_{ha},\phi_{gb}\rangle|^2
 \le r_{ha}(b)\ \mathbb E_Y[\phi_{gb}^2\mathbf 1_{\{\sigma_h=a\}}].
```

The second factor is at most one and sums to at most one over $a$. Apply (3) and sum over $`a,b`$, then $`h\ne g`$. The $`4p_b`$ terms cost at most $`4(n-1)`$ and the rest at most $`4\lambda\log q`$ by (2). Within each slot the scalar columns are orthonormal. Weight pairs by $`w_h+w_g`$ and use symmetry to get

```math
 F=\|A^*A-I\|_{\mathrm F}^2\le 8 C(n+\lambda\log q).                \qquad (4)
```

At most $`4F`$ eigenvalues of $`A^*A`$ are below $`1/2`$, counting multiplicity. The left singular space for the other eigenvalues has projector at most $`2AA^*`$. To contain the targets we can add to this space at most $`4F+e`$ dimensions, orthogonalizing the additions. This step charges almost singular cancellations by dimension regardless of coefficient size.

## 3. Count target energy

If $Q$ is an orthogonal projection of rank $r$ on the sign coordinates and $Z$ is any nonempty set of words, then

```math
 \mathbb E_Z\|Qx\|^2\le4H(Z)+2r\log 2.                              \qquad (5)
```

Indeed the uniform exponential moment of $`\|Qx\|^2/4`$ is at most $`2^{r/2}`$. Average $`\exp(\langle G,x\rangle/\sqrt2)`$ over a standard Gaussian $G$ on the range of $Q$ to get the exponential. In the opposite order the sign average is at most $`\exp(\|G\|^2/4)`$ by $`\cosh t\le e^{t^2/2}`$. Its Gaussian integral gives the bound. Restrict to $Z$ and use Jensen's inequality.

Let $T$ have columns $`t_{is}`$ on $Y$. Its squared Frobenius norm is $`mJ`$. For a unit column $`v_h\phi_{ha}`$ of $A$ supported on a cell of relative mass $p$ in $Y$, for each $s$ the squared norm of $`\mathbb E_Y[\phi_{ha}\tau_s x]`$ is at most $`p(4H+4\log(1/p)+2)`$. Test against a unit vector and use Cauchy–Schwarz followed by (5) on the cell. The weights $`|\langle v_h,P e_s\rangle|^2`$ sum to at most one. Summing over cells with entropy at most $`\log q`$ per slot gives

```math
 2\|A^*T\|_{\mathrm F}^2\le8n(H+\log q+1).
```

Before applying $P$, the target Gram matrix is $`I_j\otimes\mathbb E_Y xx^\top`$ up to ordering, since each tag squares to one. Projection can only decrease this matrix in positive semidefinite order. For the scalar covariance, the sum of the excesses of eigenvalues above $4$ is at most $`4H`$ by applying (5) to their eigenspace. Hence the target energy on **any** space of dimension $k$ is at most $`4k+4jH`$ by the singular value decomposition. Charge the additional $`4F+e`$ dimensions this way and the other space by $`2\|A^*T\|_{\mathrm F}^2`$. Inserting (4) proves (1).

## Boundary of the result

The [published parity argument](../../reports/2026-12-31-slots.md) at `f6c87955db7afdfb2ba625efc59032723e1990e1` uses small binary frequency span and unrestricted fixed directions. Equation (1) trades that frequency premise for quantitative terms in direction overlap and magnitude range. It does not bound the number of distinct readings from the number of slots. A lower bound in this restricted model gives no unrestricted grid lower bound.

The obstruction is invariant under nonzero fixed rescaling of forms and slots with the corresponding decoder adjustment. For fixed invertible changes of output coordinates first return to the basis where the common tags act. An arbitrary change of measurement basis can alter the partition presentation, overlap or amplitude ranges. Recompute them for the actual presentation. Even duplicating each slot creates large overlaps, and a multiplier in $`[-1,1]`$ can be written as the difference of $`2+\mu`$ and $2$ in two parallel slots. One cannot bound the oscillation for free while retaining the direction premise.

## Adverse controls and coverage

* Start with ten signs and $u=512$ outputs. Use one standard basis for the first two bits and one unnormalized Walsh basis for the last eight, with the inverse normalization in the forms. Change the address at the all-positive word in the first standard slot to a fresh copy. The old zero cell now has unnormalized Walsh coefficients $`256\mathbf 1_{a\lt4}-1`$ for every mask $a$, all nonzero. The copy alone can be identified with the original form. To change the actual responses as well, add the coordinate functional for row ten and output one to this fresh entry. Subtract $`1/u`$ times that functional from a fresh copy at the same word in every Walsh slot, taking the first output to be the all-ones Walsh column. Orthogonality cancels the changes exactly. Even with these new entries there are at most $257$ symbols in a slot. The altered standard response itself now has full frequency support since the new row is independent of the first two. The allocated labels can be kept distinct and there are still $`2u`$ calls. Both versions fit (1).
* A non-affine example on six bits with $u=16$ uses the same two bases. Each side has its own three bits and a fourth bit equal to the product of the first input bit on each side in zero-one coordinates. Each slot uses just $12$ of $16$ addresses. Opposite copies of a fixed linear map times this product and $`2^{180}+1`$ cancel between bases. No rare-exception argument is needed. The coefficient range in (1) concerns the **multipliers**, regardless of the constants in the stored forms.
* Ordinary sign blocks with one coordinate direction per block and output recover $w$ bits at $`2^w`$ symbols. A single block has $C=0$ and costs $j$ slots, consistent with (1). Repeating the direction across blocks can increase $C$. The [checked BUILD sign system](../ql-build/signs.md) has unit absolute multipliers and $`m=O(\log^2 j)`$ at $`n=\Theta(j)`$. Even the opening bound permits this. No incoherence of its inverted minor is presumed. The [checked grid](../ql-check-build/review.md) and [earlier signed addresses](../../../../../simultaneous-linear-queries/runs/queries-dec31/tickets/slq-check-address/review.md) use separate stages. They are not single sign systems of the stipulated dimensions.

[SymbolCharge.lean](SymbolCharge.lean) checks the log inequality and summation in (2), (3), the two-slot summation from the cell estimates, and the final symmetric weighting in (4). The finite minimization argument, Cauchy–Schwarz inputs, spectral argument, probability and asymptotics are hand proofs. [check.py](check.py) compares the exact exponentiated potential on all $255$ nonempty subsets of a three-bit cube for ten prices, checks $746$ cell comparisons, and tests the nonlinear example on all $98{,}304$ input, matrix-unit and output triples. It also checks the exceptional cell's Fourier support. These controls confer no independent verdict.
