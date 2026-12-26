# One label for a count and a spectral observable

DEPEND · `cr-reuse` · Hand derivation using [the count comparison](reuse.md) at `93dec92479739a1cdf83e144696d49fee1e13f17` and the [checked spectral thresholds](../../../../../../../../metrics/information-dec20b/j20-check-spectral-profile-limit.md) at `69181518ee3a56a2441a90eb67bf151dd43ce08f`. The combined result has no independent review. The earlier spectral argument uses the [dense fluctuation lemma (3)–(6)](../../../../../../../../metrics/information-dec20b/j20-mix-dense.md) at `bdf00afc4a219c99ea37f565e62226319f005b94` as an input. I use that hand proof too.

**Consequence.** Each of two independent sources can be within $`0.27`$ TV of a single quadratic, yet their product can require order $`\sqrt n`$ labels at that tolerance even with arbitrary interactions between the two registers in every proposal. Both collective variables can have the **same joint law** in a second example where one label suffices. This tests simultaneous reuse under one whole-word error budget.

## Source and rule

Use the positive count law in [equations (1) and (6)](reuse.md) on $N$ bits $u$, with $`m\le N`$ fair head bits in the reference $A$, count $T$, parity $`\chi=(-1)^T`$ and fixed $`0\lt\rho\lt1`$. Independently append a spectral register $`w=(x,y)`$ of two sign words of length $n$. Use the checked model, writing $U$ for the uniform spectral law. Matrices $C,B$ are disjoint singular parts of a unit Frobenius matrix. The head $C$ has $r$ equal nonzero singular values, $`r\to\infty,\ r=o(n)`$, and $`v_n=\|B\|_{\rm F}^2\to v\in(0,1)`$, $`\|B\|_{\rm op}=O(n^{-1/2})`$. Write

```math
 H=x^\top C y,\quad Z=x^\top B y,\quad S=H+Z,\quad
 P_s(w)\propto U(w)\exp(-cS^2/2),\qquad c\gt0.
```

Fix $c$. Let $P$ be the product target. The proposal uses the [same costs and freedoms](reuse.md) on **all** $`N+2n`$ sites, with a single label. In particular cross interactions are unrestricted. All source parameters are known. For the asymptotic rule assume $`m\to\infty`$ with no relative growth restriction.

For a fair sign $L$ independent of $`G\sim N(0,1)`$ put

```math
 f_q(z)=\sqrt{1+q}\exp(-qz^2/2),\qquad
 D(a,q)=\mathbb E\big[((1+aL)f_q(G)-1)_+\big]. \qquad (7)
```

Take one choice per column. Each cell gives the remaining parameter and the order of bits charged.

| Count choice $`(a,\ell_a)`$ | Spectral choice $`(q,s_q)`$ |
|---|---|
| Keep the reference $`(\rho,0)`$ | Keep uniform $`(c,0)`$ |
| Fit the source $`(0,\log_2 m)`$ | Fit the head and shift the residual $`(cv,r)`$ |
| | Fit the source $`(0,n)`$ |

For fixed $`0\lt\epsilon\lt1`$ unequal to any of the six values in (7), form

```math
 C_\epsilon=\min_{D(a,q)\lt\epsilon}\max\{\ell_a,s_q\}. \qquad (8)
```

If zero, one label suffices eventually. Otherwise both minimum fixed address bits and infimum Shannon label entropy are $`\Theta(C_\epsilon)`$. The maximum in (8) prices a sum up to a factor two. It does not give exact rates in the exponent. Achievability uses a single list with product indices. The converse applies even if the list does not factor.

Here $`D(\rho,0)=\rho/2`$ and $`D(0,q)`$ is the checked Gaussian threshold. For $`a,q\gt0`$, $`D(a,q)`$ strictly exceeds both separate errors. Averaging the positive part first over signs loses strictly when the two likelihoods straddle one, which holds on an open interval around $`f_q=1`$. Averaging instead over $G$ loses strictly for the plus sign. For fixed $a$, $D$ increases strictly with $q$. Indeed for each sign compare a weighted centered Gaussian of variance $`1/(1+q)`$ to the standard Gaussian. The positive difference is attained on a centered interval or the empty set. Every fixed nontrivial centered interval gains mass strictly under shrinkage, and the plus sign has a nontrivial optimizing interval for $`q\gt0`$. The case starting at zero follows by the same positive-part argument.

### Concrete ordering

When $`\log m=o(r)`$ the strict comparisons simplify to

| Error interval | Number of labels |
|---|---|
| $`\epsilon\gt D(\rho,c)`$ | One |
| $`D(0,c)\lt\epsilon\lt D(\rho,c)`$ | $`\Theta(\sqrt m)`$ |
| $`D(0,cv)\lt\epsilon\lt D(0,c)`$ | $`\exp(\Theta(r))`$ |
| $`0\lt\epsilon\lt D(0,cv)`$ | $`\exp(\Theta(n))`$ |

Only equality at the three displayed thresholds is excluded for this ordering. Here the last two orders are in the spectral parameters. For $`N=m=n`$ they can describe intermediate and exponential growth in the full input dimension.

For example take $`c=1,\ \rho=1/2,\ v=1/4,\ N=m=n,\ r=\lceil\sqrt n\rceil`$. Diagonal matrices on disjoint coordinate sets with singular values $`\sqrt{(1-v)/r}`$ and $`\sqrt{v/(n-r)}`$ work. Then $`D(0,c)\approx0.16606`$ and $`D(\rho,c)\approx0.29789`$. At $`\epsilon=0.27`$ the separate counts are both one, yet the product needs $`\Theta(\sqrt n)`$ labels. Change just the count parameter to $`m=1`$. The count law can now be approximated to arbitrarily small fixed slack by one component for large $n$. Its product with spectral uniform suffices, with identical joint probabilities of $`(T,H,Z)`$ as before. Even the restricted cost at each joint level is one because the two potentials there are constant on top of a quadratic background. No assertion that these particular joint levels are cheap to impose is needed.

## Upper bounds with a joint test for error

Set $`R=A\otimes U`$. From the ratio estimate preceding [count equation (6)](reuse.md), the count likelihood with respect to $A$ is uniformly $`1+\rho\chi+o(1)`$, with $`\chi`$ fair under $A$. Also $`P\le K_0 R`$ for a fixed constant $`K_0`$, since under $U$ the pair $`(H,Z)`$ converges to independent centered normals of variances $`1-v,v`$. Use the [uniform estimates](../../../../../../../../metrics/information-dec20b/j20-mix-dense.md#uniform-estimates) on each linear combination. For any fixed slack the count side can be fit within that slack by $`O(\sqrt m)`$ components, or left at $A$ for one component.

For spectral uniform, the limiting likelihood is $`f_c(S)`$ evaluated at a standard normal. For a full fit take point masses in closure or approximate each by finite fields at fixed total slack. The remaining likelihood is then one up to that approximation. For the intermediate fit use the actual comparison in [the checked construction](../../../../../../../../metrics/information-dec20b/j20-check-spectral-profile-limit.md#matching-the-lower-threshold-by-uniform-labels). In the limiting base normal coordinates $`(h,z)`$ use density proportional to

```math
 \exp[-(b h^2+2bhz+b^2vh^2)/2],\qquad b=c/(1+cv).
```

It has the target head marginal. Given the head, $`W=(z+bvh)/\sqrt v`$ is standard normal under this comparison, and the target to comparison ratio is $`f_{cv}(W)`$. The finite approximation in the checked construction first cuts off the head at a large fixed constant. Bounded exponential moments of $Z$ for each fixed exponent then give convergence of the absolute density difference in expectation under the uniform base. The same holds with the target density multiplied by either fixed factor $`1\pm\rho`$. This uses boundedness of the target ratio and the cutoff **before** passing to the limit. The cutoff costs arbitrarily little in limiting TV by integrability. The checked noisy observation and finite list steps approximate that cutoff comparison within any additional fixed slack using $`\exp(O(r))`$ components. Their TV cost is unchanged on adjoining an independent count factor. This invokes the earlier application of [Cuff v3, Corollary VII.2](https://arxiv.org/pdf/1208.4415v3#page=16) to the normalized tilted channel.

Multiply the two lists and encode the pair as one label. The unapproximated limiting joint TV is the positive-part integral (7), since the count likelihood factor is either one or $`1+\rho L`$, independently of the spectral factor. All fixed approximation errors can be chosen within the strict slack by the triangle inequality. Using separate error budgets for the two unfit factors would in general give a different number.

## Lower bounds with arbitrary cross interactions

Let $h$ denote label entropy in nats for a sequence of proposals $Q$. The following implication is enough for the entire comparison.

* Use $`a=\rho`$ if $`h=o(\log m)`$. One may always use $`a=0`$.
* Use $`q=c`$ if $`h=o(r)`$, or $`q=cv`$ if $`h=o(n)`$. One may always use $`q=0`$.

For **any** jointly permissible pair,

```math
 \liminf\mathrm{TV}(P,Q)\ \ge\ D(a,q). \qquad (9)
```

For $`q=0`$ the nontrivial case follows from [clipping (3)](reuse.md) with reference $R$, test $`\chi`$, threshold bound $`b_m`$ and (4). Indeed the $m$ free bits survive conditioning on the tail and all of $w$. Let $`q\gt0`$, with scale $`s=r`$ for $`q=c`$ and $`s=n`$ for $`q=cv`$.

### Preserve a single proposal for both comparisons

First smooth the **full** mixture against $R$, a positive quadratic law. For each component $`Q_j`$ use the sublaw $`V_j=Q_j^{1-\delta}R^\delta`$ of mass $`z_j`$ with $`\delta=1/\sqrt{s(1+h)}`$. Keep its unnormalized weight $`\pi_j`$ and pool all missing mass at $R$ to form $Q'$. The [power estimate (2)](../../../../../../../../metrics/information-dec20b/j20-mix-profile.md#removing-an-arbitrary-concentration-of-proposal-mass) at `f9abf67f563358456442cdbea73094c5f806e19f` permits this nonuniform reference. In detail, the expected component divergence from $R$ is at most $`1/\delta=o(s)`$ by $`\delta z_j D_{\rm KL}(V_j/z_j\Vert R)\le1-z_j`$. The new label entropy is at most $`h+\log 2`$. On overlap mass assigned to label $j$ by the old posterior, the loss fraction is at most $`\delta\log(K_0/\pi_j)`$ because that mass is bounded both by $`K_0R`$ and by $`\pi_j Q_j`$. Summing gives

```math
 \mathrm{TV}(P,Q')\le\mathrm{TV}(P,Q)+\delta(\log K_0+h)=\mathrm{TV}(P,Q)+o(1).
```

Finite scores suffice by approximating closures in TV at unchanged label weights. The normalized terms of $Q'$ are quadratic even when the count tail is strongly biased.

For the spectral argument reveal the actual count word $u$ along with the new label. By the chain rule the mean conditional divergence $`d_0`$ of $w$ from $U$ is at most the preceding expected component divergence, hence $`o(s)`$. Conditioning on the visible word makes all cross interactions fields. The dense argument only charges this **conditional divergence** for the initial record. Its comparison keeps the same law of the initial record and uses a fresh uniform word independent of that record. In particular this step does not charge the potentially large entropy of $u$ or assume that the marginal of $w$ is quadratic.

Use the following two versions of the [checked strip test](../../../../../../../../metrics/information-dec20b/j20-check-spectral-profile-limit.md#the-separating-event).

* For $`q=c`$ take $`W=S`$. Its symmetric off-diagonal block matrix has stable rank of order $r$.
* For $`q=cv`$ observe the $`2r`$ orthonormal head coordinates of $w$ in independent Gaussian noise of variance $`\tau=\sqrt{(1+d_0+2r)/n}`$ per coordinate. Compute $`\widehat H`$ on those noisy projections and take $`W=(Z+bv\widehat H)/\sqrt v`$. Under $P$ the head error vanishes in probability since its uniform mean square is $`(1-v_n)(2\tau+\tau^2)`$. Under $Q'$ conditioning on the observation adds a quadratic log weight and raises average divergence by at most $`(4d_0+4r\log 2)/(2\tau)=o(n)`$ by the same orthonormal projection bound. The normalized residual has stable rank of order $n$. The channel uses $w$ alone, with noise level fixed from the proposal law.

For both, under $P$ the scalar $W$ tends to a centered normal of variance $`1/(1+q)`$ independent of the count parity. Under $Q'$ the dense lemma gives $W$ as a shift plus an independent variable tending to a standard normal and an error tending to zero in probability. For the residual the shift includes the observed head term. Thus for every fixed radius $t$,

```math
 \limsup Q'(|W|\le t)\le\Pr(|G|\le t). \qquad (10)
```

Indeed enlarge the radius by any fixed slack, use uniform CDF convergence and Gaussian unimodality uniformly over the shifts, then let the slack decrease to zero. No parity independence is assumed under $Q'$.

### Test both likelihoods together

For sign $`\sigma=\pm1`$ put $`I_\sigma=\{z:(1+\sigma a)f_q(z)\gt1\}`$, a centered interval or the empty set. Use the common event $`E=\{W\in I_\chi\}`$. If $`a=0`$, the two intervals agree and (10) suffices. Otherwise set $`g=(\mathbf1_{I_+}+\mathbf1_{I_-})/2`$ and $`k=(\mathbf1_{I_+}-\mathbf1_{I_-})/2`$. The event indicator is $`g(W)+\chi k(W)`$.

Clip the weighted terms of $Q'$ at $`K_0R`$ as in (3), yielding a sublaw $M$. For any common randomized event, $`P(E)-M(E)\le\mathrm{TV}(P,Q')`$ since the pointwise positive difference can only decrease. The nonnegative part obeys $`M(g)\le Q'(g)`$, writing arguments of $g,k$ implicitly. For the signed part condition in the reference on the tail, $w$ and the observation noise. The threshold event for each weighted term relative to $R$ is a quadratic threshold in the remaining $m$ fair bits. The multiplier $`k(W)`$ is fixed under this conditioning. Thus

```math
 |M(\chi k)|\le\tfrac12\sum_j\min\{\pi'_j,K_0 b_m\}=o(1)
 \quad\text{if } h=o(\log m).
```

Here $`\pi'_j`$ are the new label probabilities. The last step follows from the entropy polygon in (4). Alternatively split at $`m^{-1/4}`$, losing at most $`4(h+\log 2)/\log m`$ in light mass and $`O(m^{-1/4})`$ in heavy discrepancy. This last estimate also tends to zero for **list size** $`o(\sqrt m)`$ without any small entropy hypothesis relative to $`\log m`$, by bounding the sum directly by the new list size times $`K_0 b_m`$. The spectral small-entropy hypothesis still applies.

Combining with (10), the limiting upper bound on the comparison event probability after clipping is the mean of the two standard normal interval masses. Under $P$ the limit uses the narrower Gaussian with sign weights $`(1\pm\rho)/2`$. For $`a=0`$ these weights do not matter. The difference is exactly (7). This proves (9). The two conditionings served different estimates of the **same** smoothed terms. Applying a fluctuation theorem directly to a clipped component would be unjustified.

### Extracting the bit bound

If $`C_\epsilon\gt0`$ and the entropy lower order fails, take a subsequence with $`h=o(C_\epsilon)`$ and with each ratio of $h$ to $`\log m,r,n`$ convergent in the extended nonnegative line. Use $`a=\rho`$ when the first ratio vanishes and zero otherwise. Use $`q=c`$ when the second vanishes, $`q=cv`$ when the ratio to $r$ does not vanish but the ratio to $n$ does, and zero otherwise. Each nonzero price of this pair is $`O(h)`$. Yet by (9) it must have $`D(a,q)\le\epsilon`$, hence strictly smaller by the exclusions, contradicting (8). Entropy lower bounds fixed address bits as well.

For the displayed ordering with $`\log m=o(r)`$, use (9) first with $`(0,c)`$ and $`(0,cv)`$ for the two exponential regimes. In the polynomial regime a list of size $`o(\sqrt m)`$ would have $`h=o(r)`$, giving the stronger joint test at $`(\rho,c)`$ just proved. A list of order $`\sqrt m`$ fits the count side to any fixed slack. This proves the asserted narrower equality exclusions.

The prediction concerned the two named families in parallel. Dependence between the **source** registers, overlapping sites, threshold equality and a criterion for general count potentials remain open. Representation size here is distinct from sampling. For example the diagonal spectral example admits rejection from uniform with bounded expected trials, while the count law uses a binomial reweighting and conditional chain sampling. These statements presume known weights and free exact arithmetic. No sample bound for learning parameters is claimed.
