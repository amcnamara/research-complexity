# Weak parity bias reduces to a single finite Gibbs law

MIX · i20-mix · Handwritten derivation. [Posterior converse](i20-mix.md) · [Fixed group theorem](i20-mix-variance.md) · [Cross-edge equality classes](i20-mix-cross.md). No class obligation changes.

Write $`T_j`$ for the sum of the $j$ parity signs, even positive. The target has iid triples with mean sign $`\rho`$, uniform given the sign. Write $`U_j`$ for the uniform law on all $3j$ bits and $`g(m)=D(\mathrm{Ber}((1+m)/2)\Vert\mathrm{Ber}(1/2))`$. Use nats. Define

```math
 c_j=\inf_q\frac{D(q\Vert U_j)}{\mathbb E_q T_j},
 \qquad c_\infty=\inf_{j\ge1} c_j ,
```

over visible pairwise Gibbs laws of positive expected sum, with arbitrary edges and finite parameters. Taking the closure gives the same infimum by continuity at positive denominator. Let $`L(\rho)`$ and $`B(\rho)`$ be the lower and upper limits in length of the optimal unrestricted log count per triple at global reverse second moment at most two.

**Consequences.**

- For every $`0\lt\rho\lt1`$, $`L(\rho)\ge c_\infty\rho-g(\rho)`$.
- Both $`L(\rho)/\rho`$ and $`B(\rho)/\rho`$ converge to $`c_\infty`$ as $`\rho\downarrow0`$.
- For block products the exact rate is $`R_1(\rho)=c_1\rho-g(\rho)`$ on an explicit initial interval below. Thus a strict dense improvement anywhere in that interval requires a **single finite** law with ratio below $`c_1`$. Conversely, any such law yields strict improvement for every sufficiently small positive bias, even using only groups of its fixed size and singletons.

The equivalence concerns the existence of a gain at weak bias. It does not assert that the finite inequality holds or that the limit in length exists at each bias.

## Turning small divergence per triple into exact Gibbs comparisons

Here is the main converse step. Sample a label $J$ with any law. Conditional on it, let $u$ be an arbitrary posterior on $n$ triples and $q$ a positive visible pairwise proposal. Suppose $`\mathbb E_J D(u\Vert q)\le n b`$ where $`b=o(1)`$. We show

```math
 \mathbb E_J H(u)+c_\infty\mathbb E_J\mathbb E_u T_n\le n\log8+o(n).
```

Set $`\delta=\sqrt{b+1/n}`$, $`t=1-\delta`$ for large $n$, and use the normalized power $`q_t\propto q^t`$. The log normalizer is at most $`\delta n\log8`$ by concavity, so the average divergence to $`q_t`$ is at most $`n(b+\delta\log8)`$. Expose a uniform random order of triples under $u$. Choose a prefix length uniformly from zero through $`r-1`$, with $`r=\lceil n\sqrt{\delta}\rceil`$. Denote by $z$ the prefix record including its ordered indices and the label. Use $`u_z,q_z`$ for the conditional laws on the remaining triples. Taking a normalized power commutes with conditioning, and the proposal remains pairwise.

By the divergence chain rule the expected divergence of the **next triple** under $`u_z`$ to that under $`(q_z)_t`$ is at most $`n(b+\delta\log8)/r=o(1)`$. The next index is uniform among remaining triples. Pinsker and averaging therefore allow replacing the expected remaining parity sum under $`u_z`$ by that under $`(q_z)_t`$ at cost $`o(n)`$. The prefix itself contributes at most $r$ in absolute value.

Small next-triple error alone gives no joint entropy comparison. For each fixed record define $`f(s)=D(u_z\Vert(q_z)_s)`$. Convexity of the log sum of exponentials and direct differentiation give

```math
 H((q_z)_t)=H(u_z)+f(t)-tf'(t)
 \ge H(u_z)-\frac{t}{1-t} f(1).
```

Indeed $`f'(t)\le(f(1)-f(t))/(1-t)`$. Crucially the expected $`f(1)`$ is at most $nb$ by the chain rule for the **original** proposal and the independent choice of prefix length and indices. Thus the average entropy loss is $`o(n)`$, including at most $`r\log8`$ from exposing the prefix. Apply the defining inequality for $`c_\infty`$ on each tilted remainder, which also holds at nonpositive mean by the uniform entropy bound. This proves the claim.

Apply it to the [slice posterior](i20-mix.md#posterior-converse) at the nearest count to $`n(1+\rho)/2`$. The averaged divergence is $`O(\log n)`$, the average parity sum is $`n\rho+O(1)`$ and the slice entropy is $`n(\log8-g(\rho))+o(n)`$. The label information gives the claimed lower bound. For block products the same reasoning works with $`c_1`$, since conditioning and powers preserve products and the defining inequality then adds. More generally the argument works with any fixed linear combination of entropy and mean parity having an additive bound for all finite pairwise laws.

## A repeatable construction from any finite law

Fix a law $q$ on $j$ triples with mean parity per triple $`M>0`$ and ratio $`c=D(q\Vert U_j)/(jM)`$. Subadditivity and Jensen imply $`c\ge g(M)/M\ge M/2`$. Write $`\alpha=1-1/\sqrt2`$. We claim a rate at most $`c\rho-g(\rho)`$ whenever

```math
 0\lt\rho\le M\min\{\alpha,1/j\}.
```

Use the fixed-group theorem with bound $j$. At the center take fraction $`w=\rho/M`$ of triples in copies of $q$, the rest uniform singletons. Entropy per triple is $`\log8-c\rho`$. The average within-group count variance per triple is at most $`(1-w+wj)/4`$, so its ratio to $`(1-\rho^2)/4`$ is below three. This meets the central constraint.

For an arbitrary count slice of mean sign $m$, the entropy of the target with that mean is $`\log8-g(m)`$ and the divergence budget in (1) is twice

```math
 d(m\mid\rho)=g(m)-g(\rho)-(m-\rho)g'(\rho).
```

We exhibit terms in (1) for every such slice.

1. If $`m\le0`$ or $`m\ge M`$, take the auxiliary law uniform within each parity with mean $m$, against the uniform singleton proposal. Its divergence $`g(m)`$ fits the budget and there is no rate cost. For $`m\le0`$ use $`d(m\mid\rho)\ge g(m)`$. For $`m\ge M`$, substitute $`x=\rho+(1-\rho/m)y`$ in $`\int_\rho^m (m-x)g''(x)\,dx`$. Since $`g''(x)=1/(1-x^2)`$ increases for positive $x$, the result is at least $`(1-\rho/m)^2g(m)\ge g(m)/2`$. Endpoints follow by continuity.
2. If $`0\le m\le\rho`$, use fraction $`m/M`$ of $q$ with the remainder uniform, auxiliary and proposal equal. The cost $`cm-g(m)`$ is increasing here because $`g'(\rho)\le\rho/(1-\rho^2)\lt M/2`$.
3. If $`\rho\le m\le M`$, keep the central fraction $w$ of $q$. Against the remaining uniform singletons take auxiliary mean $`y=(m-\rho)/(1-w)`$, uniform within parity. Since $`y\le m`$, integration of $`g'`$ gives $`(1-w)g(y)\le g(m)-g(\rho)`$ by the substitution $`x=\rho+(1-w)s`$ with $`x\ge s`$ for $`0\le s\le y`$. The same substitution in the second derivative formula gives $`d(m\mid\rho)\ge(1-w)^2g(y)`$. Thus the divergence $`(1-w)g(y)`$ fits the budget because $`w\le1/2`$, and the cost $`c\rho-g(m)+(1-w)g(y)`$ is at most the central value.

This proves the construction, including the rare counts. First holding any finite law fixed as $`\rho\downarrow0`$ and then taking the infimum proves the two slope limits.

## Computing the block-product threshold

Let $`q_z`$ give weights $`(1,1,1,z^4)`$ on even atoms and $`(z,z,z,z)`$ on odd atoms, normalized by $`3+4z+z^4`$. Then

```math
 c_1=\min_{0\le z\lt1}
 \frac{D(q_z\Vert U_1)}{M(z)},\qquad
 M(z)=1-\frac{8z}{3+4z+z^4}.
```

In particular any minimizer $`z_*`$ gives the claimed exact formula on $`0\lt\rho\le\alpha M(z_*)`$.

To prove the reduction maximize $`H(q)+a\mathbb E_q T_1`$ for any $`a>0`$ on the compact pairwise closure. Its positive points have equal even and odd products by vanishing of the cubic log coefficient, a sufficient condition as well. A boundary law must miss atoms on both sides. If there are $l$ even and $h$ odd zeros, fill each even zero by $`\epsilon^h`$ and each odd zero by a common positive constant times $`\epsilon^l`$ chosen to equalize products. Normalize. The entropy gain of the new mass dominates any linear loss as $`\epsilon\downarrow0`$, so a maximizer is positive.

At a stationary point, Lagrange multipliers for normalization and the alternating log sum give for each atom of sign $s$ and probability $x$

```math
 x\log(b_s/x)=\lambda s,\qquad b_+/b_-=e^{2a}.
```

The two constraint gradients are independent. We have $`\lambda>0`$, since otherwise every even atom is at least $`b_+`$ and every odd atom at most $`b_-`$, contradicting equal products. All odd atoms therefore coincide, and even atoms have at most two sizes. If distinct, the smaller root lies below $`b_+/e`$ and cannot occur twice. In fact the direction increasing one such atom and decreasing another is tangent to both constraints, and the diagonal second derivative of the Lagrangian there is $`(\log(b_+/x)-1)/x>0`$, impossible at a maximum. If the even sizes coincide the law is uniform. Otherwise equal products give exactly $`q_z`$ for $`0\lt z\lt1`$.

Consequently whenever some law has ratio below $a$, a member of this curve does too, proving equality of infima. For attainment, write $`z=e^s`$ near one. At $`s=0`$ the exponent statistic with values $`(0,0,0,4;1,1,1,1)`$ has variance $`3/2`$ and its centered square has parity-weighted mean $`3/2`$. Its covariance with parity vanishes. Hence both the divergence and mean parity are $`3s^2/4+O(s^3)`$. The limiting ratio one exceeds the value at $`z=1/3`$ (substitution gives less than $`0.68`$), so a minimizing point exists away from one.

## Decision

The remaining weak-bias question is whether $`H(q)+c_1\mathbb E_q T_j\le j\log8`$ for every finite pairwise law. Either a proof or a single strict violation decides the existence of weak-bias improvement. The [elimination and spectral results](i20-mix-cross.md) exclude several classes of candidate sequences. No claim about strong biases follows from this one plane.
