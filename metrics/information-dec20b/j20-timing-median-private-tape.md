# The first batch needs coordination to attain the single-broadcast price

TIMING · `j20-timing-median-private-tape` · 21 December 2026 UTC · start `90c512b01`. I knew the [public-tape sampler `c5c97f426`](j20-timing-single-header-price.md), [one-bit rejection transfer `af2ebe653`](j20-timing-median-uplink.md), [cyclic cut test `90c512b01`](j20-timing-median-confidence.md) and the board's deterministic grouping comparison. I first tested fixed sketches of prefix frequencies. A fixed pilot can be defeated by hiding the informative exits in windows where its variation is small.

## Claim

Let $`L=\lceil\log_2 m\rceil`$. Fresh users each have an independent draw from the same law on $`[m]`$ with cumulative distribution function $F$. Each sends one private bit at local privacy $`1/2`$ per fixed setting. There are two fixed noninteractive batches, with one fixed-length public message between them. Private coins of users and server are mutually independent. There is **no initial shared tape**. Asymmetric channels indexed by user identity are allowed. All shared seeds communicated later, framing and instructions count inside the public message. Order, timing, user selection and silence transmit no extra data.

For every fixed $C,H$, for all sufficiently large $m$, no such scheme using at most $`CL`$ users and $`H\sqrt L`$ public bits returns a rank $r$ with
```math
 F(r-1)\le0.55,\qquad F(r)\ge0.45
 \qquad (1)
```
with probability at least $`2/3`$ for every input law. In particular, at sufficiently large fixed $C$ the free public tape in the population result changes feasibility. An arbitrary server lottery on the paid message after seeing the pilot is covered.

[Acharya and Sun, Theorem 1 and the deterministic Hadamard groups](https://arxiv.org/pdf/1905.11888#page=7) provide a private-coin one-bit scheme for distribution estimation. Their [lower comparison in Theorem 2](https://arxiv.org/pdf/1905.11888#page=9) concerns common channels in simultaneous reporting. Here we allow different channels, a public message after the first batch and a single median as output. The obstruction applies to the whole two-batch procedure, including its ability to select new channels. It does not rely on explicitly recovering exit labels.

### Proof outline

Write $`b\asymp\sqrt L`$. At a random base-four cut, divide the digit positions into windows. In each useful window put a fixed large number $k$ of independent random components of the input law. A component chooses one level and one of four children there, then fills in the rest uniformly. A scalar bias towards one cyclic neighbor moves the median across the cut. The fixed pilot has little variation inside most windows. We delete the others **using the pilot channels**, before drawing either the components or any observations. This is where the absence of an initial public tape matters.

We bound the change in the probability of a correct-side answer as the bias varies. First the pilot marginal changes little. For the conditional answer, projection on one random component at a time yields a total squared budget independent of $k$ even after observing the pilot. An exponential bound over all message strings controls how well those projections can align with the cyclic signs along the cut. A small pilot-dependent multiplier requires a separate estimate. Every law in the argument is drawn once for all users.

## 1. Parameters and channel vectors

Absorb absolute factors into $N,H$ so the user count is at most $`Nb^2`$ and the message length at most $`Hb`$. Here is the precise choice. Take fixed large integers $g$ then $k$. Let $b$ be the largest multiple of $`gk`$ for which $`4^{b^2}\le m`$. Thus $`L/b^2\to2`$ whatever fixed constants are chosen. Put
```math
 d=b^2,\qquad t=b/g,\qquad q=t/k,\qquad D=d/q=bgk .
```
There are $q$ consecutive windows of $D$ levels each and $t$ component slots, $k$ per window. We will choose $g$ from $H$ and then $k$ large enough depending on $`g,N,H`$. All limits are in $b$ **after** fixing them. Unsubscripted order bounds may depend on these fixed constants.

Identify the first $`4^d`$ ranks with ordered base-four words and write $X$ for a uniform such cut word. As in [the cyclic cut proof](j20-timing-median-confidence.md#two-priors-over-input-laws), $`\mu_{j,a}`$ denotes the uniform law extending prefix $`X_{\lt j}`$ by digit $a$. Use $`\mu_{j,-}`$ and $`\mu_{j,+}`$ for digits $`X_j-1,X_j+1`$ modulo four. For window $l$ let $`\mu_l^*`$ be the uniform law extending the prefix just before that window.

We may assume the pilot has probabilities for each bit bounded below by $`a=1/(1+e^{1/2})`$. Indeed if a channel's success probability ranges from $u$ to $v$ with $`v\gt u`$, replace probability $p$ by $`a+(1-2a)(p-u)/(v-u)`$. The server can map the resulting two answers independently to success with probabilities $`u-a(v-u)/(1-2a)`$ and $`v+a(v-u)/(1-2a)`$. These are in the unit interval by both privacy ratios. The new channel has the same privacy bound. Use a fair bit for a constant channel. Include the postprocessing coins in the server tape. This reduction uses one-bit pilot replies.

Use one list of channels for the pilot and one list per possible message for the second batch. For any such list, use the law $`Q_i`$ at letter one as reference for reply $i$, and denote the density under input law $p$ by $`q_i(p)`$. Privacy places these densities in $`[e^{-1/2},e^{1/2}]`$. Define
```math
 B(p)=\big((q_i(p)-1)/t\big)_i \quad\text{in}\quad
 \bigoplus_i L^2(Q_i),\qquad \|B(p)\|\le g\sqrt N .
```
Use $P$ for this vector map on the pilot, $`B_w`$ on the second list for message $w$. The vector at the successive true prefixes is a bounded Hilbert-space martingale over $X$. Each vector before a step is the average of its four child vectors.

We use a second map $`\Phi`$ per list. Its coordinates in orthogonal summands indexed by subsets $S$ of users are
```math
 \Phi(p)_S=\bigotimes_{i\in S}\frac{\sqrt 2}{t}(q_i(p)-1),
 \qquad \Phi(p)_\varnothing=1 .
 \qquad (2)
```
Both its norm and its Lipschitz constant in $B$ are bounded by a constant $`M_g`$ depending only on $`g,N`$. Indeed the summand of order $s$ embeds by symmetrization into $`(\sqrt2 B)^{\otimes s}/\sqrt{s!}`$ keeping only tuples of distinct indices. The norm and the derivative series on this ball converge by factorial decay.

If all but one of the $t$ component laws are fixed, the expectation of any test valued in $`[-1,1]`$ of that batch's replies, as a function of the remaining component $p$, is
```math
 \langle U,\Phi(p)\rangle,\qquad \|U\|\le1.
 \qquad (3)
```
In fact take the product reply law when the missing component is replaced by letter one. Each new relative perturbation has mean zero under that user's base law, and is $`(q_i(p)-1)/t`$ divided by the base density. Its norm under the base law is at most that of the corresponding singleton of (2), since the base density is at least $`1/2`$. The linear maps on centered factors are contractions. Products on distinct subsets are orthogonal under the product base law. Expanding the likelihood and taking the adjoint of this contraction proves (3).

## 2. Choose the cut and discard exceptional windows

For a vector map $B$ define its path energy as
```math
 \mathcal E(B)=\sum_{j=1}^d\sum_{a,c=0}^3
 \|B(\mu_{j,a})-B(\mu_{j,c})\|^2 .
```
The conditional expected remaining energy after any prefix is bounded by a constant depending only on $`g,N`$, by orthogonality of martingale increments (the sibling sum is 32 times the conditional variance). It has an exponential tail uniformly over lists. Indeed, from any prefix stop the next time another twice that bound accumulates. Each crossing has conditional probability at most one half by Markov and bounded overshoot because each increment is bounded. Thus except with probability tending to zero
```math
 \max_w\mathcal E(B_w)\le C_{g,N,H}b .
 \qquad (4)
```
This is a union bound over at most $`2^{Hb}`$ lists.

For the single pilot we can require all the following with probability at least $`0.95`$ for large $b$.

* $`\mathcal E(P)`$ is bounded by a fixed constant. The sum over windows of the squared maximum displacement from $`P(\mu_l^*)`$ among all their child vectors is bounded by another fixed constant. For the latter use Doob's squared maximal inequality on the path in each window, summing the expected squared terminal displacements by orthogonality. The side children cost at most a constant times the path energy. Apply Markov.
* Along the path of actual pilot vectors, the sum of squared increments over **any disjoint intervals of steps** is at most $`O(\log^4 b)`$. Indeed the expected sum over all aligned dyadic intervals is $`O(\log b)`$ by orthogonality at every scale. Decompose each interval into $`O(\log b)`$ such intervals and use Cauchy and Markov.
* The CDF of the uniform average of the $`4d`$ child laws at $X$ differs from one half by at most $`0.01`$ and at least $`0.45d`$ digits are interior. This is the bounded differences estimate in the cyclic cut proof. At a level the average CDF is the rank fraction in the remaining suffix and changing one digit alters the overall average by at most $`1/d`$.

Call a window good if each pilot displacement in the first bullet is at most $`R/\sqrt b`$. Choose fixed $R$ sufficiently large that at most $`0.01q`$ windows are bad. This uses $`q=b/(gk)`$. Some further restrictions of probability tending to one on $X$ in Sections 3 and 6 will be imposed before fixing it. They are simultaneous in the quantities that will be selected from the data.

For $`|\theta|\le1/5`$, independently fill the slots in each good window with labels $`(j,a)`$, level uniform in the window and digit probabilities
```math
 \rho_{\theta,l}(j,a)
 =\frac{1}{D}\left(\frac14+\theta\big(\mathbf1\{a=X_j-1\}
 -\mathbf1\{a=X_j+1\}\big)\right)
 \qquad (5)
```
with cyclic comparisons. Use the child law of that label as the slot. In a bad window fill every slot deterministically with the average of the uniform digit and level laws in that window. The input law $p$ is the average of the $t$ slots. At the endpoints of $`\theta`$ its expected CDF at the cut is at least $`0.49+0.44/5`$ and at most $`0.51-0.44/5`$ respectively. The cyclic CDF difference is one at interior digits and zero otherwise. Independence across slots gives concentration to within $`0.01`$ with probability $`1-o(1)`$. Therefore the expected probability of answering at most the cut must change by at least $`1/3-o(1)`$ between endpoints if (1) holds.

## 3. The pilot marginal and a set of typical records

The pilot reply law varies in total variation by $`o(1)`$ over the entire parameter interval. To see this, differentiate the expectation of any bounded test through the independent labels (5). By (3) its derivative in absolute value is at most
```math
 \frac{k}D\sum_l\left\|\sum_{j\in l}
 (\Phi_{\rm pilot}(\mu_{j,-})-\Phi_{\rm pilot}(\mu_{j,+}))\right\|.
```
Over uniform $X$ the expected sum of **squares** of these window norms is bounded by $`M_g^2\mathbb E\mathcal E(P)`$. The increments are conditionally centered since replacing a digit by its opposite negates them. This estimate uses all windows before deletion. Require this sum to be at most $`\log b`$, an event of probability tending to one. The displayed derivative is then at most $`(k/D)\sqrt{q\log b}=o(1)`$ uniformly. This is an estimate in total variation, independent of transcript cardinality.

Let $`\bar p`$ be the mean input law at zero. For analysis take a reference pilot record $Y$ with independent replies under $`\bar p`$. For a good slot in window $l$, write $`m_l`$ for its mean law at zero and define, for candidate component $v$,
```math
 A_l(v)_i=\frac{q_i(v)(Y_i)-q_i(m_l)(Y_i)}
                     {t q_i(\bar p)(Y_i)},\qquad
 z_l(v)=\sum_i A_l(v)_i .
 \qquad (6)
```
Here and through Section 5 the densities refer to pilot users. The vector $`A_l`$ has the ordinary Euclidean norm on realized coordinates. The sum $S$ of these vectors over the independently chosen good slots gives exactly the likelihood of $Y$ relative to the reference as $`\prod_i(1+S_i)`$ conditional on the slots. Bad slots are already in the base.

The actual marginal at zero has bounded divergence from the reference. By convexity and the product chi-square bound on each user's divergence this costs at most twice the sum over good slots of $`\mathbb E\|P(v)-P(m_l)\|^2`$, bounded by $`8tR^2/b`$. The cross terms disappear by independence and centering. Thus an event of sufficiently small fixed reference probability has arbitrarily small fixed probability under the actual zero marginal by binary data processing.

We use a set of records of actual zero-marginal probability at least $`0.99`$ on which the following hold uniformly.
```math
 \begin{aligned}
 \max_{l,v}\|A_l(v)\| &=O(b^{-1/2}),&
 \max_{l,v}|z_l(v)|&=O(\sqrt{\log b/b}),\\[0pt]
 \sum_{\rm slots}\mathbb E_{\rho_{0,l}} z_l(v)^2&=O(1),&
 \left\|\sum_{\rm slots}\mathbb E_{\rho_{\theta,l}} A_l(v)\right\|&=O(1).
 \end{aligned}
 \qquad (7)
```
Maxima include the good-window anchors $`\mu_l^*`$. Slot sums throughout omit bad slots. For later use the empirical sibling energy of $A$ is $`O(1)`$ and for each digit $a$ the sum of squared increments of $`z_l(\mu_{j,a})`$ over disjoint subintervals within good windows is $`O(\log^6 b)`$.

Here are details to justify all these assertions from the reference. For any pair of candidates in the same window, including anchors and $`m_l`$, the coordinate differences have zero mean, size $`O(1/b)`$ and sum of second moments at most twice the squared pilot distance between the candidates. Uniformly over these polynomially many pairs, except with probability tending to zero,
```math
 \begin{aligned}
 \|A_l(v)-A_l(v')\|^2
 &\le 4\|P(v)-P(v')\|^2+O(\log b/b^2),\\[0pt]
 |z_l(v)-z_l(v')|^2
 &\le O(\log b)\|P(v)-P(v')\|^2+O(\log^2 b/b^2).
 \end{aligned}
 \qquad (8)
```
Use Bernstein on the signed sum. For the squared sum, scale each square into the unit interval and use $`e^x\le1+2x`$ there with exponential Markov. This proves the maxima. For the disjoint increments use the second path bullet of Section 2, paying for moving each endpoint from the path to its specified child by the sibling energy. Endpoints are used at most twice. The additive errors in (8) are summed at most $d$ times up to a fixed multiplier.

For the remaining bounds use Markov with sufficiently large fixed cutoffs. Expected empirical sibling energy is at most $`2\mathcal E(P)`$. The expected sum of mean squares of $z$ is bounded by $`8tR^2/b`$. Finally the aggregate mean of $A$ vanishes at zero and is linear in $`\theta`$. At either endpoint its expected squared norm is at most $`2(k/D)^2d\,\mathcal E(P)`$ by summing signed sibling differences and using Cauchy. These bounds allow arbitrarily small fixed reference failure, as required.

## 4. Projection after the pilot

Fix a record in (7). The exact conditional law of the slots is obtained in two steps. First replace each $`\rho`$ by the independent tilt
```math
 \widetilde\rho_l(v)=\rho_{\theta,l}(v)e^{z_l(v)}/Z_l,\qquad
 Z_l=\mathbb E_{\rho_{\theta,l}}e^{z_l(v)}.
```
Here $v$ indexes a label with its law. Then multiply the joint density by $`f(S)/Z`$, where
```math
 f(x)=\exp\left(-\sum_i \ell(x_i)\right),\qquad
 \ell(u)=u-\log(1+u),\qquad
 Z=\mathbb E_{\widetilde\rho} f(S).
 \qquad (9)
```
Privacy puts all realized $`S_i`$ in $`[-1/2,1]`$. Extend $`\ell`$ smoothly outside this interval with second derivative bounded above and bounded away from zero and all higher derivatives through order five bounded. For instance blend its second derivative into one in a slightly larger interval inside $`(-1,\infty)`$ and integrate twice. Then $f$ has bounded derivatives through order five in multilinear operator norm independently of dimension. Indeed the exponent is at most $`-c\|x\|^2`$ for a fixed positive $c$, its gradient grows at most linearly and its higher derivatives are bounded diagonal forms.

Each first tilt is uniformly $`1+o(1)`$ in relative density. Under their product $`\mathbb E\|S\|^2=O(1)`$. For the mean, its change under tilt is bounded by a constant times
```math
 \left(\sum_{\rm slots}\mathbb E_\rho\|A_l(v)\|^2\right)^{1/2}
 \left(\sum_{\rm slots}\mathbb E_\rho z_l(v)^2\right)^{1/2}=O(1)
```
by (7), Cauchy and bounded density of (5) relative to zero. Variance is bounded by independence. Hence $Z$ is bounded away from zero by Jensen, though this bound may depend strongly on the fixed parameters.

### A covariance estimate with leading constant one

For independent slots under the first tilt let $`S=\sum_s A_s`$, where $s$ now indexes individual slots. For any additive real statistic $`B=\sum_s B_s`$, with $`B_s`$ a function of slot $s$, we claim
```math
 \mathrm{Var}_{\rm post}(B)
 \le (1+o(1))\sum_s\mathrm{Var}_{\widetilde\rho}(B_s).
 \qquad (10)
```
The error is uniform over the statistics. A bound by $`1/Z`$ would lose the parameter choice below.

Center the $`B_s`$ under the product tilt and normalize their total variance to one, skipping the trivial zero case. Write $`a_s=A_s-\mathbb E A_s`$, $`v_s=\mathbb E[a_sB_s]`$, $`v=\sum_s v_s`$. Expectations in the next calculation are under the product tilt. Then $`\max_s\|a_s\|\le\epsilon=O(b^{-1/2})`$, $`\sum_s\mathbb E\|a_s\|^2=O(1)`$, and $`\sum_s\mathbb E(\|a_s\||B_s|)=O(1)`$. Taylor expansion yields
```math
 \begin{aligned}
 \mathbb E f(S)B &=\mathbb E Df(S)[v]+o(1),\\[0pt]
 \mathbb E f(S)B^2 &=Z+\mathbb E D^2 f(S)[v,v]+o(1).
 \end{aligned}
 \qquad (11)
```
For the first identity subtract the constant in the expansion at $`S-a_s`$, independent of slot $s$. Replacing the derivative there by its mean at $S$ after factoring out $`v_s`$ costs $`O(\epsilon)\sum_s\|v_s\|`$. The Taylor remainder costs $`O(\epsilon)\sum_s\mathbb E(\|a_s\||B_s|)`$. For diagonal terms in the second identity, remove and restore $`a_s`$ at total error $`O(\epsilon)\sum_s\mathbb E B_s^2`$. For distinct slots $`s,r`$ center in both, leaving the mixed second difference at $`S-a_s-a_r`$. Its double integral of the Hessian differs from the Hessian there by at most $`O(\epsilon)\|a_s\|\|a_r\|`$ after evaluation on the two increments. Thus the summed error with the scalar factors is $`O(\epsilon)(\sum_s\mathbb E(\|a_s\||B_s|))^2`$. Replace the expected Hessian by that at $S$ in expectation at the same order. Completing the sum by the missing diagonal costs $`O(\sum_s\|v_s\|^2)=O(\epsilon^2)`$. No bound on the maximum scalar contrast was used.

In the expectations of $`f,Df,D^2f`$ replace $S$ by a Gaussian $G$ with the same mean and covariance. The error is $`o(1)`$ uniformly on bounded directions. Indeed replace one centered summand at a time by an independent matching Gaussian. Terms through degree two agree, and the sum of third absolute norm moments is $`O(\epsilon)`$ for both arrays. For a centered Gaussian with covariance $V$ the fourth norm moment is at most $`3(\mathrm{tr}\,V)^2`$, and each trace is at most $`\epsilon^2`$. Derivatives through order five bound the remainders.

By [Prékopa's marginalization theorem, as stated in Saumard and Wellner, Theorem 3.3](https://pmc.ncbi.nlm.nih.gov/articles/PMC4847755/), $`x\mapsto\mathbb E f(G+x)`$ is log-concave. Apply the theorem to a standard Gaussian variable and an affine image to cover singular covariance. Its log Hessian in direction $v$ at zero is nonpositive. By (11) the posterior variance equals one plus this directional log Hessian up to $`o(1)`$, since $Z$ stays bounded below. This proves (10).

### Apply the estimate to the second batch

Condition further on all server coins. The message $w$ is fixed by these and $Y$, with no additional information about slots. Let $T$ be the indicator that the answer is at most the cut. Put $`m_\theta=\mathbb E[T\mid Y,\text{server coins}]`$ and $`T_0=T-m_\theta`$. For a good slot $s$ and label $v$ define
```math
 G_s(v)=
 \frac{\mathbb E[T_0\mathbf1\{\text{slot }s=v\}\mid Y,\text{server coins}]}
      {\rho_{\theta,l}(v)}.
```
The projections coincide for all $k$ slots in one window by exchangeability, so write $`G_{j,a}`$ for such a value and zero in bad windows. For any functions $`B_s`$ the sum of $`\mathbb E_\rho G_s B_s`$ is the posterior covariance of $T$ with their sum. Use (10), Cauchy and $`\widetilde\rho/\rho=1+o(1)`$. Taking $`B_s=G_s`$ gives $`\sum_s\mathbb E_\rho G_s^2\le1+o(1)`$. Since each label in (5) has probability at least $`1/(20D)`$,
```math
 \sum_{j,a}G_{j,a}^2\le (20+o(1))D/k=(20+o(1))bg,\qquad
 \frac{d m_\theta}{d\theta}=\frac{k}{D}\sum_j(G_{j,-}-G_{j,+}).
 \qquad (12)
```
The derivative is the finite quotient rule for posterior expectation. Centering removes the derivative of its denominator. We must bound the signed sum substantially better than by Cauchy alone.

## 5. Separate a pilot multiplier

For candidate slot $v$ in a good window $l$, apply (3) to $`T_0`$ given the other slots and the pilot. With $`U_{-s}`$ the resulting unit-ball vector for the second list, exactly
```math
 G_s(v)= e^{z_l(v)}\left\langle
 \frac{\mathbb E_{\widetilde\rho,-s}
       [U_{-s} f(S_{-s}+A_l(v))]}{Z_l Z},
 \Phi_w(v)\right\rangle .
 \qquad (13)
```
Here $`S_{-s}`$ omits slot $s$. Expand the vector in angle brackets before pairing to first order in $`A_l(v)-A_l(\mu_l^*)`$ about the anchor. Its constant has norm at most $`1+o(1)`$, because $`\|U_{-s}\|\le1`$, $`Z_l=1+o(1)`$ and replacing one slot by its anchor changes $f$ by $`O(b^{-1/2})`$. Its linear part has Hilbert-Schmidt norm $`O(1)`$ by the representation as an average of rank-one maps with bounded gradient divided by $`Z_lZ`$.

We need a feature family **defined before seeing the cut digit**. By the channel reduction in Section 1 and (6), $`A_l(v)-A_l(\mu_l^*)`$ is the image of $`P(v)-P(\mu_l^*)`$ by a linear map of bounded norm. Evaluation at a realized bit costs at most $`1/\sqrt a`$ in each reference space, with $a$ the fixed lower bound on reference bit probabilities. Define at **all** windows
```math
 W_{j,a}=\Phi_w(\mu_{j,a})\ \oplus\space
 \left[\Phi_w(\mu_{j,a})\otimes b^{1/4}
 \Pi\big(P(\mu_{j,a})-P(\mu_l^*)\big)\right],
 \qquad (14)
```
where $`\Pi`$ projects onto the centered ball of radius $`R/\sqrt b`$. The projection is inactive in good windows. This feature depends only on earlier digits at each level for fixed candidate digit and message. Absorb the linear map and the inverse scaling into the coefficient vector. Thus there exists one vector $`u_l`$ per window of norm at most two for large $b$ such that
```math
 G_{j,a}=e^{z_{j,a}}(P_{j,a}+E_{j,a}),\qquad
 P_{j,a}=\langle u_l,W_{j,a}\rangle,
 \qquad |E_{j,a}|=O(1/b),
 \qquad (15)
```
where $`z_{j,a}=z_l(\mu_{j,a})`$. Set all coefficients, errors and scores to zero in bad windows. The linear-part coefficient has norm $`O(b^{-1/4})`$ even if the implicit constant depends on $k$. The scalar $`P_{j,a}`$ denotes a projection, distinct from the pilot map $P$. From (7) and (12) we obtain
```math
 \sum_{j,a}P_{j,a}^2\le30bg
 \qquad (16)
```
for sufficiently large $b$. Moreover the sibling energy of $W$ satisfies
```math
 \mathcal E(W)\le C_* b,\qquad C_*=C_*(g,N,H)
 \qquad (17)
```
with the same sibling sum convention. Indeed by (2), (4) and nonexpansion of projection the energy is bounded by a constant depending only on $`g,N`$ times
```math
 (1+R^2 b^{-1/2})\mathcal E(B_w)+b^{1/2}\mathcal E(P).
```
Take $`C_*`$ independent of $k$ by increasing the lower threshold on $b$ **after** fixing $k$. Also $`\max\|W_{j,a}\|\le2M_g`$ eventually.

For the signed sum we need a better remainder estimate than summing the absolute bound in (15). The vector Taylor remainder has norm $`O(1/b)`$ and Lipschitz constant $`O(1/\sqrt b)`$ in $A$ on the relevant ball, since the second derivative is bounded. After pairing, each sibling difference of the scalar remainder is bounded by a constant times
```math
 b^{-1}\|B_w(\mu_{j,-})-B_w(\mu_{j,+})\|
 +b^{-1/2}\|A_l(\mu_{j,-})-A_l(\mu_{j,+})\| .
```
Summing by Cauchy over $`b^2`$ levels gives $`O(\sqrt b)`$ by (4) and Section 3. Multiplying by $`e^z`$ changes the sum of differences by at most $`O(b\max|z|)=o(b)`$ using (7) and (15).

## 6. Martingale estimates uniform in the selected directions

For any fixed scalar table $`h_{j,a}`$ define
```math
 T_{j,a}=h_{j,a-1}W_{j,a-1}-h_{j,a+1}W_{j,a+1}
```
with cyclic indexing. Given earlier digits the vector at the next uniform digit takes opposite values in pairs, regardless of the fixed table. Write $`l(j)`$ for the window index. For fixed vectors $`v_l`$, scalar $`\xi`$ and one fixed message,
```math
 \mathbb E_X\exp\left(
 \xi\sum_j\langle v_{l(j)},T_{j,X_j}\rangle
 -\frac{\xi^2}2\sum_{j,a}\langle v_{l(j)},T_{j,a}\rangle^2\right)\le1.
```
This follows by conditional symmetry and $`\cosh x\le e^{x^2/2}`$. Integrate over independent centered Gaussians of variance $`\sigma^2`$ per coordinate in the finite feature spaces. Markov and a union bound over both signs, the messages and a finite family of $U$ scalar tables give an event of probability $`1-o(1)`$. On it change Gaussian means to **any** vectors $`u_l`$ of norms at most two. Jensen with the density ratio yields for positive $`\xi`$
```math
 \begin{aligned}
 \xi\left|\sum_j\langle u_{l(j)},T_{j,X_j}\rangle\right|
 &\le Hb\ln2+\ln(2Ub)+2q/\sigma^2\\[0pt]
 &\quad+\frac{\xi^2}2\sum_{j,a}
 \left(\langle u_{l(j)},T_{j,a}\rangle^2+\sigma^2\|T_{j,a}\|^2\right).
 \end{aligned}
 \qquad (18)
```
The union bound is over choices specified before sampling $X$. The coefficients in (15) can depend on the full cut, record, message and parameter. The proof uses (18) twice with two fixed choices of the parameters and table sets. Thus the required events can indeed be imposed when choosing $X$ in Section 2.

**Leading term.** Take the sole table identically one. The first quadratic sum is at most $`4\sum P_{j,a}^2\le120bg`$. The second before scaling is at most $`C_* b`$. Set $`\sigma^2=1/(1+C_*)`$, then take $`k\ge 2/\sigma^2`$, so $`2q/\sigma^2\le b`$. At $`\xi=1/\sqrt g`$, (18) yields
```math
 \left|\sum_j(P_{j,-}-P_{j,+})\right|\le(H+65)b\sqrt g .
 \qquad (19)
```
Only the two estimates (16) and (17) were needed, with the second absorbed by a choice of $k$.

**Multiplier correction.** Approximate the table $`e^{z_{j,a}}-1`$ to within $`2b^{-5/8}`$ in each entry by a piecewise constant table. Across each window and digit, start a new segment when the value first differs by more than $`b^{-5/8}`$ from its value at the segment start. The successive jump intervals are disjoint in steps. By Section 3 and bounded derivative of the exponential on this range, there are $`O(q+b^{5/4}\log^6 b)`$ segments in total. Round their values to integer multiples of $`b^{-5/8}`$. Use as a fixed menu all such tables with at most $`b^{4/3}`$ segments and magnitudes at most $`(\log b)/\sqrt b`$. Recording digit, endpoint and rounded value takes $`O(\log b)`$ bits per segment, so $`\ln U=O(b^{4/3}\log b)`$. This menu is only a counting argument. It is never transmitted.

The approximation costs $`o(b)`$ in the signed sum by (16) and Cauchy, since $`b^{-5/8}b\sqrt{bg}=o(b)`$. For the rounded table the first quadratic sum in (18) is now $`O(g\log^2 b)`$ by (16). For the second unscaled sum use the sibling differences of the multiplier. By (8), summing over levels and all digit pairs,
```math
 \sum_{j,a,c}|z_{j,a}-z_{j,c}|^2=O(\log^2 b).
```
The exponential is Lipschitz here. Rounding including segmentation adds $`O(b^2 b^{-10/8})=O(b^{3/4})`$ to this order of squared error. In each weighted vector difference subtract and add the first multiplier times the second vector. By (17), the feature norm bound and the last estimate the unscaled squared norm sum is $`O(\log^2 b+b^{3/4})`$. Take $`\sigma^2=b^{-1/2}`$, $`\xi=b^{5/8}`$. Dividing the right side of (18) by $`\xi`$ now gives
```math
 O\left(
 b^{-5/8}(b^{4/3}\log b+b^{3/2})
 +b^{5/8}(\log^2 b+b^{1/4})\right)=o(b).
```
This proves that the entire multiplier correction is negligible. An arbitrary table of small bounded multipliers need not satisfy this estimate. Both the segment count and the sibling estimate use the fixed pilot.

## 7. Contradiction

Equations (12), (15), (19) and the two remainder estimates give, on every record in (7) with the stated energy and segment bounds, for **every** parameter in (5) and every choice of server coins,
```math
 |m_\theta'|\le (H+65)/\sqrt g+o(1).
```
Choose $g$ so large that the first term is less than $`0.1`$. The choice order is $`N,H`$, then $g$, then $`C_*`$ and $k$, then all record cutoffs and finally sufficiently large $b$. Replace each endpoint pilot marginal by the actual zero marginal, costing $`o(1)`$ by Section 3. Under that common measure integrate the conditional derivative over the interval of length $`2/5`$ on good records. On the remaining records bound the difference by one. The resulting total change is at most $`0.04+0.01+o(1)`$, contradicting Section 2. In particular the public string may include a fresh seed. Every second-list feature was tested simultaneously for all those strings.

## Scope and reproducibility

The essential difference from [the positive result `c5c97f426`](j20-timing-single-header-price.md) is the ability there to vary the first-batch assignments and maps by independent public randomness. If a shared tape selected the pilot, discarding different windows for each realization would choose the underlying population after seeing the tape. That would contradict the order of quantifiers. [SYNTH's finite-list reduction `5b16bbe49`](j20-synth-median-seed.md) gives a sufficient initial shared seed of $`2\log_2\log_2 m+O(1)`$ bits. This proof separates zero from that upper bound. It does not determine the minimum seed length or the optimal no-tape message length.

The asymptotic proof and the selection of constants are hand arguments. [Python](j20-timing-median-private-tape.py) checks 150 binary channel identities, 160 tensor contractions and 480 adaptive posterior derivatives. Omitting centering in (12) changes the calculated derivative by over $`0.32`$ in one test. In the Gaussian weight control for (10), the variance ratio of a two-slot contrast goes from $`1.462`$ at two slots to $`1.00049`$ at 1024. An exact finite bound by one would be false. [Lean](j20-timing-median-private-tape.lean) checks the scalar variance implication, projection inequality, sibling quadratics, leading penalty arithmetic and binary rescaling at trust zero. It does not check the Gaussian replacement, uniformity or the full theorem. I found no direct published implication. Independent review and priority remain open.

```sh
python3.13 -B metrics/information-dec20b/j20-timing-median-private-tape.py
p="$PWD/metrics/information-dec20b/j20-timing-median-private-tape.lean"
(cd "$HOME/Workspace/math" && lake env lean --trust=0 -DwarningAsError=true "$p")
```
