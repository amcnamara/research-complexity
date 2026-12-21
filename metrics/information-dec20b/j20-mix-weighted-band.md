# A weighted spectral criterion and a boundary obstruction with fields

MIX · `j20-mix-weighted-band` · 21 December 2026 UTC · start `d2311638e`. Hand argument with finite controls and partial Lean. Independent verification and priority open.

## Decision

Use the [central band model `3132625c2`](j20-mix-spectral-background.md) with arbitrary real fields. The known law on $`z=(x,y)`$, two sign registers of length $n$, is

```math
 \Pi(z)\propto e^{z^\top Jz/2+h^\top z},\qquad 0\preceq J\preceq\kappa I,\qquad \kappa\lt1
```

after diagonal adjustment for fixed $`\kappa`$. Write $`T=x^\top A y`$ with $`\|A\|_{\rm F}=1`$, $`\|A\|_{\rm op}\to0`$. The target is $`\Pi`$ conditioned on $`|T-\mathbb E_\Pi T|\le1`$, with event probability bounded away from zero and one. One label drawn in advance selects a quadratic visible Gibbs law, allowing arbitrary fields, interactions, strengths and limits independently per label. All visible signs count. Private randomness, computation, precision and normalization are free. Call the sequence cheap if the log label count is $`o(n)`$ at vanishing whole-word TV.

Let $`m=(m_x,m_y)=\mathbb E_\Pi z`$ and $`D_x,D_y`$ be diagonal matrices of **marginal standard deviations** under the unconditioned law. Put $`B=D_x A D_y`$. The weighted test is

```math
 B\ \text{admits rank }o(n)\text{ approximations with Frobenius error }o(1). \qquad (1)
```

* (1) is necessary. Failure gives a fixed positive TV gap for subexponential lists on a subsequence and exponential label cost below that gap.
* (1) suffices whenever the boundary is regular, meaning

```math
 \lim_{\epsilon\downarrow0}\limsup_n\Pr_\Pi\!\left(\left||T-\mathbb E_\Pi T|-1\right|\le\epsilon\right)=0. \qquad (2)
```

* Regularity is automatic when $`\liminf\|B\|_{\rm F}\gt0`$. Thus the weighted test is an equivalence throughout this regime, with no bound on the fields.
* In general, even the entire measurement matrix, all marginal variances, the background mean and variance of $T$, and the variance of the affine part of $T$ together are insufficient. Two product backgrounds below give one versus exponentially many labels at fixed TV $`1/8`$, both with event probability tending to $`1/2`$.

All criteria concern exact model knowledge. The displayed tests admit evaluation by enumeration without optimizing over rival mixtures. No learning or polynomial runtime conclusion follows.

## Reducing (1) to fixed variance floors

Let $`A_\eta`$ retain entries of $A$ for which both marginal standard deviations are at least $`\eta`$, zeroing the others. Condition (1) is equivalent to the same condition on $`A_\eta`$ for every fixed $`\eta\gt0`$. In one direction restrict and divide by standard deviations at a cost of at most $`\eta^{-2}`$ in error. Conversely the weighted entries omitted have Frobenius norm at most $`\eta`$. Take the floor to zero sufficiently slowly. For every fixed floor the criterion can also be tested by [`3132625c2`, (1)](j20-mix-spectral-background.md#result), since its singular projection argument only needs bounded Frobenius norm.

## A positive part of the interaction survives on a free cube

Use the field decomposition in [`3132625c2`, (3)–(4)](j20-mix-spectral-background.md#a-mixture-of-uniform-subcubes), from [Koehler, Lee and Risteski, Lemma 2.2](https://proceedings.mlr.press/v178/koehler22a/koehler22a.pdf#page=5). The conditional means are $`\tanh g_i`$ with $`g=h+J^{1/2}w`$. As before, $`\mathrm{Var}(g_i)\le\kappa K`$ for $`K=1/(1-\kappa)`$ by [Brascamp–Lieb, (1.3)](https://arxiv.org/pdf/1106.0709v2#page=2). The centered signs $`z-m`$ are $K$-subgaussian in every unit direction by integrating the covariance bound uniform over fields.

On the retained sites $`|\mathbb E g_i|`$ is bounded in terms of $`\eta,\kappa`$. Indeed if it diverges, the variance bound forces $`g_i`$ to diverge in probability with the same sign along a further subsequence. This contradicts $`|\mathbb E\tanh g_i|\le\sqrt{1-\eta^2}`$. Choose $`L=L(\eta,\kappa)`$ so both fields of any retained pair lie in $`[-L,L]`$ with probability at least $`1/2`$. Independently given the field mark retained sites free with probability $`(1-\tanh^2 g_i)/2`$. Freeze all others, retaining the exact conditional sign distribution by the same splitting rule. The resulting record $R$ of free set $H$ and frozen values $f$ leaves independent fair spins. The product of any two retained free probabilities has expectation at least $`c=e^{-4L}/8`$.

For every supported matrix $D$ of bounded Frobenius norm and vanishing operator norm, the free-by-free restriction therefore has squared Frobenius norm at least $`c\|D\|_{\rm F}^2-o_{\Pr}(1)`$. The proof of (4) there applies unchanged because the conditional variance and gradient bounds use the incident squared-weight sums, without a bound on the field means elsewhere.

### Necessity

If (1) fails, some fixed $`\eta`$ has residual squared mass at least $`a\gt0`$ on singular values of $`A_\eta`$ at most $`b/\sqrt n`$ on a subsequence, for some fixed $b$. Use the [shared-record converse of `3132625c2`](j20-mix-spectral-background.md#converse-with-a-shared-record). Append $R$ by its posterior under $`\Pi`$. Each proposal conditional on the record is still quadratic on the free signs since its density against the free uniform law is proportional to $`q_j/\Pi`$. Given label and record, draw two retained words and let $`X,Y`$ be respectively their free unchanged and changed parts, zero padded. After replacement by the conditional product of the two parts, the chance that $`|(X+f)^\top W_A Y|\le1`$ is at least the squared overlap. Here $`W_A`$ has cross blocks $`A,A^\top`$ and zero diagonal blocks. Mean free-side and mask deficits cost $`O(1+\log M)`$ as in (5)–(6) there.

Two changes handle the fields. First use $`X+f-m`$ and $Y$ for the directional second moments. They are the half sum and half difference of the centered words before replacement, so the retained domination and (3) of the parent in centered form give a uniform moment bound. Second, split $`A_\eta=C+D`$ using that proof's dyadic head and tail. The statistic equals

```math
 (X+f-m)^\top W_C Y+X^\top W_DY+ (f^\top W_A-(f-m)^\top W_C)Y . \qquad (3)
```

This uses $`X^\top W_{A_\eta}Y=X^\top W_A Y`$ on free coordinates. The last term can have arbitrary size and is fixed given the record and $Y$. The Gaussian observation of the first term's left projections uses the centered moment bound. By the preceding free restriction, the tail across the disagreement mask has squared norm at least $`ca/4`$ with high probability as in the parent's (7). Every observation, covariance reduction and matrix coupling bound there now applies to the free sides. Conditioning on the shift, the fair residual has normal interval bound of variance at least $`ca/4`$. Thus (2) of the parent holds with $c$ in place of $`c_\kappa`$. This proves necessity, including the fixed gap.

### Automatic boundary regularity

If $`\liminf\|B\|_{\rm F}\gt0`$, fix $`\eta`$ small enough that $`\|A_\eta\|_{\rm F}`$ stays bounded below. Conditional on $R$, the coefficients of the free first signs in $T$ are $`h_0+Dv`$ with fixed offset $`h_0`$, free second signs $v$ and free cross matrix $D$. With high probability $`\|D\|_{\rm F}^2\ge c_0\gt0`$. Put $`\lambda=\|A\|_{\rm op}`$.

For any interval radius $`\epsilon_n\downarrow0`$ take $`s_n\downarrow0`$ slowly enough that $`s_n\gt2\epsilon_n`$ and $`\Pr(\|Dv\|_\infty\gt s_n)=o(1)`$, possible by the fourth moment sum bound $`3\lambda^2`$. If at least $`1/\lambda`$ coordinates have $`|h_{0i}|\gt2s_n`$, then with high probability their coefficients exceed $`s_n`$ in absolute value. Conditional on $`R,v`$, reverse their signs to make coefficients positive and pin all other first signs. The accepting subsets form an antichain, since adding any element moves the sum by more than the interval length. A uniform random maximal chain hits at most one member, so the proportion is at most the central binomial probability, tending to zero.

Otherwise remove the large offsets and later condition on their signs. The remaining $`D'`$ loses at most $`\lambda`$ in squared norm. With $`h'`$ the remaining offset, $`\|h'+D'v\|^2`$ has conditional mean $`M_0=\|h'\|^2+\|D'\|_{\rm F}^2\ge c_0/2`$ and variance at most $`4\lambda^2(M_0+1)`$. Hence it exceeds $`M_0/2`$ with high probability even for divergent means. The maximum remaining coefficient is at most $`3s_n`$ with high probability. The conditional fair-sign CLT used in the parent gives vanishing interval probability uniformly in the center. This proves (2), including for growing drift.

## Paying only for the centered interaction

Write $`\xi=z-m`$, $`D=\mathrm{diag}(D_x,D_y)`$ and $`w_i=\mathrm{Var}(z_i\mid z_{-i})`$. Then $`0\le w_i\le1`$ and $`\mathbb E w_i\le D_{ii}^2`$. [Eldan, Koehler and Zeitouni, Theorem 1](https://arxiv.org/pdf/2007.08200#page=4) gives

```math
 \mathrm{Var}(v^\top \xi)\le K\|Dv\|^2,\qquad \mathrm{Var}(U_H)\le K\sum_i\mathbb E[w_i((W_H\xi)_i)^2], \quad U_H=\xi_x^\top H\xi_y .
```

Indeed these are the conditional variances for updating a single site. Dropping the $`w_i`$ gives $`\mathrm{Var}(U_H)\le 2K^2\|H\|_{\rm F}^2`$. If $H$ is supported on rows with standard deviation below $`\eta`$, the terms in the first register are at most $`C_\kappa\eta`$ times the corresponding squared row norms by Cauchy, $`\mathbb E w_i^2\le\eta^2`$ and the centered subgaussian fourth moment. Terms on the second register use the weighted linear estimate, giving at most $`K\eta^2`$ times the corresponding squared column norms before the outer factor $K$. Use the transposed version for low columns on remaining rows. Consequently

```math
 \mathrm{Var}(U_{A-A_\eta})\le C_\kappa\eta .
```

Under (1), take $`\eta\downarrow0`$ slowly so a singular truncation $`C=L\Sigma V^\top`$ of $`A_\eta`$ has rank $`r=o(n)`$ and Frobenius error $`o(1)`$ relative to $`A_\eta`$. Retain the exact affine part

```math
 \ell(z)=m_x^\top A\xi_y+\xi_x^\top A m_y,\qquad T-\mathbb ET=\ell(z)+U_A-\mathbb EU_A .
```

Use independent standard normal vectors $`G,G'`$ to form $`W=(L^\top\xi_x+\sigma G,V^\top\xi_y+\sigma G')`$. Put $`F(W)=W_1^\top\Sigma W_2-\mathbb E U_C`$. The noisy statistic $`\ell(z)+F(W)`$ differs from $`T-\mathbb ET`$ by $`o(1)`$ in mean square when $`\sigma\to0`$. The noise adds at most $`(2K\sigma^2+\sigma^4)\|C\|_{\rm F}^2`$, and the truncation error is centered before applying the preceding estimates. By (2) the two acceptance events differ on probability $`o(1)`$ and conditioning costs $`o(1)`$ TV.

### A moving interval after projection

Let $`f_z`$ be the conditional density of $W$ and $`\nu`$ the density of $`N(0,(\sigma^2+2K)I_{2r})`$. The [weighted estimate `830227665`, (1)](j20-synth-projection-cover.md) with centered projections with subgaussian parameter $K$ gives

```math
 \mathbb E_\Pi\int f_z^2/\nu\le (1+2K/\sigma^2)^r .
```

Indeed the Gaussian square integral contributes the factor $`[(\sigma^2+2K)^2/(\sigma^2(\sigma^2+4K))]^r`$ times the exponential of the squared projection norm divided by $`\sigma^2+4K`$. Linearize the latter with a standard Gaussian, apply the direction bound and integrate, giving the factor $`[(\sigma^2+4K)/(\sigma^2+2K)]^r`$.

At each word average $`\mathbf1_{\{|\ell(z)+F(w)|\le1\}}f_z(w)/\nu(w)`$ over $N$ common iid draws from $`\nu`$. This unbiased estimate of the noisy acceptance probability has expected $`L^1(\Pi)`$ error at most $`\sqrt{(1+2K/\sigma^2)^r/N}`$ by the same second moment bound, even though the event depends on $z$. Normalize once, at TV cost at most the error divided by the noisy mass $p$ bounded away from zero. Some realization attains this bound. Each nonempty term has quadratic background score $`\log\Pi(z)+\log f_z(w)`$ and one affine interval restriction on $`\ell(z)`$. By [`670221416`, (1)](j20-mix-interval.md) from [Hansen and Podolskii, Theorem 7](https://cs.au.dk/~arnsfelt/Papers/exactcircuits.pdf#page=4), the resulting count for TV $`\epsilon`$ from the noisy conditional law is at most

```math
 K_{2n}\left\lceil (1+2K/\sigma^2)^r/(p\epsilon)^2\right\rceil,\qquad K_{2n}=O(n^6\log^2(n+1)).
```

Take $`\sigma=\epsilon=\exp(-\sqrt{n/(r+1)})`$. This proves sufficiency, including arbitrarily large affine drift.

## Matched spectra and different costs

For odd $`k\ge5`$ take $`n=22k+2`$. Use a product law, fair on $k$ active pairs $`x_i,y_i`$ and two additional first signs $`u,v`$. Each other site independently takes its prescribed sign with probability $`1-2^{-3k}`$, hence has absolute mean $`r=1-2\cdot2^{-3k}`$. These are ordinary finite fields.

Use the following disjoint parts of $A$, with other entries zero.

* Give each active pair weight $`1/k^2`$.
* Give $u$ and $v$ separate groups of $10k$ frozen second signs, with each facing weight $`1/(10k)`$.
* On $k$ other frozen pairs with prescribed signs positive use weight $`d\gt0`$ with $`kd^2=1-k^{-3}-2/(10k)`$.

Prescribe unused signs positive. The two cases differ only in the positive counts of the two groups. Use $`(10k,5k)`$ in the hard case and $`(8k,9k)`$ in the easy case. Their prescribed group averages $`(a,b)`$ are respectively $`(1,0)`$ and $`(3/5,4/5)`$.

The same $A$ has unit Frobenius norm and operator norm $`O(k^{-1/2})`$. All marginal variances agree, so both cases have identical $B$, even before taking singular values. In both cases

```math
 \|B\|_{\rm F}^2=k^{-3}+2(1-r^2)/(10k)+kd^2(1-r^2)^2\to0,\qquad \mathbb E T=kdr^2 .
```

The affine part has the same variance since the control contribution $`r^2(a^2+b^2)`$ equals $`r^2`$ and the other contribution is unchanged. Independence gives $`\mathrm{Var}(T)=\mathrm{Var}(\ell)+\|B\|_{\rm F}^2`$.

With probability $`1-o(1)`$ all frozen signs are correct. Then

```math
 T-\mathbb ET=au+bv+Z/k^2+d_0,\qquad Z=\sum_{i=1}^k x_i y_i,\qquad 0\lt d_0=kd(1-r^2)\lt 1/(2k^2)
```

for all sufficiently large $k$. Since $Z$ is odd, the hard event is precisely $`uZ\lt0`$ and the easy event is $`u\ne v`$. Both masses tend to $`1/2`$, so the conditional laws have $`o(1)`$ TV from these ideal pinned laws. In the easy case a single quadratic component in closure imposes all pins and $`u=-v`$.

For the hard case restrict any proposal to the pins, increasing overlap with the ideal target unless there was already zero overlap, in which case the lower bound is immediate. Within each component condition on $`u,v`$, orient the second active register by $`y\mapsto -uy`$ and drop the controls. At most $4M$ quadratic labels remain. The transformed ideal target is uniform on active pairs conditioned on $`Z\gt0`$. [`f9abf67f5`, (1)](j20-mix-profile.md) applied to the positive half-line gives, for subexponential lists, the lower bound

```math
 \liminf\mathrm{TV}\ \ge\ 2(\Phi(1)-\Phi(1/2))\gt0.299 .
```

Indeed $`[0,1]`$ has probability $`2\Phi(1)-1`$ under the limiting positive half-normal and at most $`2\Phi(1/2)-1`$ under any mixture of standard normal translates. One can enlarge bounded lists to a diverging subexponential budget. Thus TV $`1/8`$ requires exponentially many labels by subsequence selection. Padding fewer than 44 unused frozen sites per register covers all lengths.

A vanishing interaction can therefore decide a fixed fraction of the accepted words when the leading affine part puts mass on a threshold. The size of that boundary mass and the residual statistic there matter. A full criterion in the singular case remains open.

## Evidence and scope

The [field comparison `d45de6faf`](j20-depend-spectral-residual.md) concerns weak additive tilts on a triple matching. Here the loss of residual variance interacts with a discontinuous acceptance test. KLR gives a representation of the background and EKZ a variance inequality. Neither gives a label converse for the conditioned law. The additional steps over `3132625c2` are the variance floor, centered estimates, handling arbitrary shifts on free coordinates, retaining the affine restriction in each sampled component, and the matched counterexample. These arguments make no priority claim.

[Python](j20-mix-weighted-band.py) checks 85,648 threshold cases at odd $k$ from 5 to 205, 64 projected affine comparisons and the normal gap. [Lean](j20-mix-weighted-band.lean) checks `center`, `frozen`, `cutoff`, `hard` and `easy` with trust zero and standard axioms. These cover scalar identities, a variance estimate and threshold implications. The probabilistic and asymptotic statements are hand proofs.
