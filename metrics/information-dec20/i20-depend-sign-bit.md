# A single controlled bit per triple suffices

Seat 6 · DEPEND · 20 December 2026 · Family 442 · [Signed averaging](i20-depend-sign-walsh.md) at `94341c458`, [estimated fields](i20-depend-sign-fields.md) at `d0cb848c2` and [information jump](i20-depend-sign.md#a-necessary-information-jump-and-a-squared-interaction-bound) at `bedd24360`. Compare [adaptive row selection](i20-depend-adaptive.md) at `e3004101e`. Working proof with partial checks. Independent verification and priority open. No change to class obligations.

## Claim and model

Keep the [vanishing sign-drift assumptions](i20-depend-sign.md#sign-without-the-whole-conditional-row). The positive target $P$ on $r$ binary triples has fixed full conditional row floor $`s\gt 0`$, absolute alternating log contrast at least $`d\gt 0`$ at every exterior and mean sign disagreement $`\eta\to0`$ after independent conditional completion at a fixed free density $`p\gt 0`$. Denote the three visible bits of triple $i$ by $`(A_i,B_i,C_i)`$, choosing the first bit separately at each site but **the same one in all components**. Write $`D_i=(B_i,C_i)`$.

Let $Q$ be a mixture of $K$ positive laws with arbitrary mixing weights. The label $J$ is the only hidden variable. No sampling cost is charged. For each component require only that the full log odds of $`A_i`$ be affine in the other visible bits, for each $i$. Thus the component can have an **arbitrary function of the $`2r`$ partner bits** in its log weight, in addition to unary and pairwise terms involving the designated bits.

The following simple condition suffices. On the $r$ by $`3r`$ matrix of log odds coefficients charge only entries from $`A_i`$ to bits outside its own triple. The sum of $`\min(1,\theta^2)`$ on these entries must be at most $`B r`$ in every component, for fixed $B$. No condition on interactions between partner bits is needed, including interactions across triples.

Then **fixed overlap $`1-\mathrm{TV}(P,Q)\ge a_0\gt 0`$ requires $`\log K=\Omega(r)`$**, even with arbitrary overlap between components.

In fact, the charged entries may be written as $`L+R`$ with any completion on the uncharged entries of $L$, subject only to

```math
\mathrm{rank}(L)\le k_r=o(r),\qquad L_{i,A_i}\ge0,\qquad \sum_{i,l\ne i}\sum_{b\in\{A_l,B_l,C_l\}}\min(1,R_{i,b}^2)\le Br . \qquad (1)
```

The sum here ranges over all ordered $`i,l`$ with $`l\ne i`$. Take $R$ zero on the uncharged entries. These are rectangular matrices and the completion need not be symmetric. All directions can differ between labels. Taking $`L=0`$ gives the simple condition. Limits satisfying the same bounds along their approximations follow by choosing positive representatives at each size. In particular exact count constraints on the partner bits cost no budget.

## The one-bit projection test

Here is an intermediate statement for an arbitrary $Q$. Choose $`n\to\infty`$ with $`n=o(r)`$. Draw a free size $m$ uniformly in $`[n,2n]`$ among integers, then a uniform set $S$ of $m$ triples. Pin $`T=S^c`$, and test a uniform $`i\in S`$. Use $Z$ for the mask, test index and pinned assignment. Let $`u_i`$ be the $Q$ row at $i$ conditional on the pins, and $`p_i`$ the corresponding $P$ row. Mark a test eligible if the pin has positive proposal mass and

```math
\min_t u_i(t)\ge s/2,\qquad \left|\sum_t\pi(t)\log u_i(t)\right|\le d/2,\qquad \pi(t)=(-1)^{|t|}.
```

Use $`q_i(X_{-A_i})`$ for the full conditional probability of $`A_i=1`$ under $Q$, defined arbitrarily on null exteriors, and write $`u_i(1\mid D_i)`$ for the corresponding conditional probability in the coarse row. Suppose along this choice of $n$ that

```math
\mathbb E_Q\left[\mathbf1_{\mathrm{eligible}} \left|q_i(X_{-A_i})-u_i(1\mid D_i)\right|\right]\to0 . \qquad (2)
```

All expectations here include the random test. If overlap is at least $`a_0`$, the average shared mass of ineligible tests **cannot** vanish. Shared mass means integration against $`\min(P,Q)`$ on whole words. This statement distinguishes stability under $Q$ from joint stability of all eight conditional entries under the target.

### The signed average with a coarse normalization

Suppose the ineligible shared mass vanishes. Sign prediction from $Z$ has mean error at most $`2\eta`$ under $P$ by [mask refinement](i20-depend-sign.md#a-lower-bound-for-arbitrary-mixtures), since $`2n\le pr/3`$ eventually. Take the majority sign $`\tau_i`$. In the signed average of [the Walsh proof](i20-depend-sign-walsh.md#detecting-the-contrast-by-one-signed-average), retain only eligible tests. Write a word as $`(t,z)`$ with $t$ at $i$, and for each comparison letter $v$ replace the weight and height by

```math
w=Q(v,z),\qquad h_t=\log\frac{P(t,z)}{u_i(t) w},
```

omitting $`w=0`$. Explicitly, with parameter $`H\gt 0`$, $`\phi'(h)=\min(1,\max(0,1+h/H))`$ and $`\phi(-\infty)=0`$, take

```math
A=\mathbb E_{S,i}\sum_{z:\mathrm{eligible}}\tau_i \frac18\sum_v w\sum_t\pi(t)\phi(h_t).
```

Eligibility, the coarse row and sign depend only on the pins for this test. On correct exteriors $`\tau_i\sum_t\pi(t)h_t\ge d/2`$ by the two contrasts. Also $`|h_t-h_v|\le L=2\log(2/s)`$. The Taylor estimate gives a lower bound $`(d/2)\phi'(h_v)-4L^2/H`$ on the signed inner sum.

Eligible words with $`P(v,z)\ge(a_0/4)Q(v,z)`$ carry mean $Q$ mass at least $`3a_0/4-o(1)`$ by shared mass. Among those, wrong exteriors cost at most $`8\eta/a_0`$ in mean $Q$ mass. At all such heights $`h_v\ge\log(a_0/4)`$ so $`\phi'(h_v)\ge1/2`$ for large fixed $H$. On wrong exteriors the absolute contribution to the original average vanishes for fixed $H$. Indeed

```math
w\phi(h_t)=\sqrt{P(t,z)}\sqrt{Q(v,z)}\,u_i(t)^{-1/2} f(h_t),\qquad f(h)=e^{-h/2}\phi(h)
```

and $f$ is bounded. Sum using Cauchy–Schwarz for each of the eight shifts $`v=t+g`$ over binary words as in the Walsh proof. This costs at most $`\sqrt{2/s}\|f\|_\infty\sqrt{2\eta}`$. Consequently $A$ stays bounded below by a positive constant if $H$ is chosen sufficiently large.

### Why the same average must vanish

For real frequency $y$, let $`F=Q^{1/2+iy}`$, zero at null words. For each fixed mask and pin define on the free section the local operators

```math
M_i V(t,z)=w_i(t)\frac18\sum_v V(v,z),\qquad w_i(t)=\pi(t) u_i(t)^{-1/2+iy}
```

for eligible $i$ and use the zero operator otherwise. Use $`\Pi_i`$ for the orthogonal projection on the span of $`w_i`$ in that triple factor, or zero for ineligible tests. These local operators have norm at most $`C=\sqrt{2/s}`$ and operators at different sites commute even with each other's adjoints. They define operators on the whole word space by acting separately on each section. All norms use counting measure.

We first show

```math
\mathbb E_{S,i}\|\Pi_i F\|_2^2=o(1) . \qquad (3)
```

For each eligible $i$ and each exterior of the bit $`A_i`$, replace its two amplitudes by the sum probability of the two entries to power $`1/2+iy`$ times the two coarse conditional probabilities of that bit to the same power. Set a null pair to zero. The resulting vector projects to zero because for each fixed $`D_i`$ summing the two products with $`\overline{w_i(t)}`$ cancels exactly. Its squared distance from $F$ vanishes on average on eligible sections by (2) and uniform continuity of $`x^{1/2+iy}`$ on $`[0,1]`$, including at zero. The weights in this average are precisely the marginal probabilities of the bit exterior under $Q$. This proves (3).

For $`i\ne l`$, the two ranges and commutation give

```math
|\langle \tau_i M_i F,\tau_l M_l F\rangle| =|\langle \tau_i M_i\Pi_l F,\tau_l M_l\Pi_i F\rangle| \le C^2\|\Pi_i F\|_2\|\Pi_l F\|_2.
```

Signs are constant on each section and may be chosen arbitrarily on null sections. Summing this bound and the diagonal terms,

```math
\mathbb E_S\left\|\frac1m\sum_{i\in S}\tau_i M_i F\right\|_2^2 \le C^2/n+C^2\mathbb E_{S,i}\|\Pi_i F\|_2^2=o(1).
```

Now approximate $`f(h)`$ uniformly by a bounded-frequency integral of $`e^{-iyh}`$ with integrable coefficients, by [Gaussian convolution](i20-depend-sign-walsh.md#separating-the-two-phases). At a fixed frequency the resulting average is the inner product of $`P^{1/2+iy}`$ with the expected operator output in the last display. Indeed the new factor $`u_i(t)^{-1/2+iy}`$ is exactly the correction for the modified height. Cauchy–Schwarz and dominated convergence show the integral tends to zero. The uniform approximation error costs at most $C$ times its supremum by the preceding weight estimate. Taking the error arbitrarily small contradicts the lower bound on $A$.

## From a mixture to the two premises

Suppose (1) holds with $`\log K=o(r)`$ and the overlap stays at least $`a_0`$. For this proof all labels and marks are sampled under $Q$ unless otherwise indicated. The following encoding is built after revealing an initial set of $`r-2n`$ pins and **before** an independent random reveal order of the remaining $`2n`$ triples. The free sets with $`n\le m\le2n`$ and the next test index are thus exactly as above. The initial set and additional order information are independent of the whole word, and do not change its conditional laws given the same pins.

### Estimating a monotone modification of the odds

Suppress the label index. Let $`\lambda_i`$ be the component log odds of the distinguished bit given all the other bits. With $`d_i=L_{i,A_i}\ge0`$ and $`\sigma(v)=1/(1+e^{-v})`$, set

```math
M=\sigma\big(\lambda_i+d_i(A_i-1/2)\big).
```

The logit here has the form

```math
b_i+(LX)_i+(RX)_i+g_i(D_i),
```

where $`b_i`$ includes $`-d_i/2`$ and the linear function $`g_i`$ corrects the two partner coefficients of $L$. We can estimate $M$ for the actual partner pair by selecting one of four entries of an estimated table transmitted in compressed form. The table is always of the form $`\sigma(b+g_i(D))`$ with a common intercept, so its log odds are affine in the partners.

In detail estimate $`(RX)_i`$ from the initial pins only, with all coefficients of modulus greater than one used exactly if their neighbor is pinned, and a failure on that row if one is missing. For weak entries use pinned contributions divided by $`(r-2n)/(r-1)`$. Given a fixed label and word and the tested index, the other initial pins are uniform. By [fixed-size sampling](i20-depend-sign.md#estimating-the-log-weights), both the failure probability and mean squared weak error averaged over the random query are $`O(Bn/r)`$, using at most three bits per neighbor. Use an arbitrary intercept estimate at a failure.

Include $`(LX)_i`$ exactly before binning all four probabilities to mesh $`\epsilon`$. Given the label and pins the tests are affine comparisons on the image of $L$ by applying inverse logistic thresholds. As in [the field encoding](i20-depend-sign-fields.md#estimating-fields-without-the-tested-letter), all comparisons on candidate sites, with ties assigned consistently, admit a message with log alphabet size at most

```math
\log K+O\left((k_r+1)\log\frac{2r}{(k_r+1)\epsilon}\right).
```

The label is included. Decode one representative of the bin pattern so the full table remains logistic with additive partner effects. Choose $`\epsilon\to0`$ slowly and then $`n=o(r)`$ with this cost $`o(n)`$. By the Lipschitz logistic map the mean absolute error of the table entry $`\widehat M(D_i)`$ at the actual partner pair tends to zero. The encoder does not need to know the tested index or actual test partners to choose which table entries to record.

### From conditional information to the row

Given the mask, order and prefix, the mean TV distance between the joint conditional law of the message and test triple and the product of those conditional marginals is $`o(1)`$. This follows from the mutual information chain rule on the last $`2n`$ positions, using the $`o(n)`$ message bound, then Pinsker and Jensen on the $`n+1`$ tested positions.

Restrict temporarily to coarse rows with minimum at least $`s/2`$. Write $`u=u_i(1\mid D_i)`$, $`A=A_i`$ and $`q=\sigma(\lambda_i)`$. For the test variable $`(A-u)\widehat M(D_i)`$ the expectation under the product above is zero. The approximation and TV estimates therefore give mean $`o(1)`$ for $`(A-u)M`$ on these rows, counted with their probabilities. On the other hand, given the pins and partners, $q$ is the conditional mean of $A$ with the label and all other bits exposed. Hence

```math
\mathbb E[(A-u)q\mid Z,D_i]=\mathbb E[(q-u)^2\mid Z,D_i].
```

As $`d_i\ge0`$, the sign of $`M-q`$ agrees weakly with $`A-u`$, and $`|A-u|\ge s/2`$. Thus the expectation just shown to vanish bounds the sum of the mean squared discrepancy of $q$ from $u$ and $`s/2`$ times the mean absolute discrepancy of $M$ from $q$. This proves (2) by Jensen, since $`q_i`$ is the posterior mean of $q$ given the bit exterior. It also proves that $`\widehat M(D_i)`$ approaches $u$ in mean on rows with this floor.

Use the message independence estimate again, now for the bounded absolute error of $`\widehat M(D_i)`$ from $`u_i(1\mid D_i)`$. In the product law, every partner pair has probability at least $s$ on the selected rows. Therefore the whole four-entry table approaches the coarse bit conditional uniformly in the four entries, in probability on these rows. The coarse probabilities are in $`[s/2,1-s/2]`$, so their log odds can be approximated by the additive log odds of the decoded table, with vanishing error in probability. The alternating log contrast of the coarse triple is, up to sign, the alternating two-bit sum of its conditional log odds. Thus the mean proposal probability of failing the contrast test **with the floor present** vanishes.

### The floor on shared pins

Normalize $`\min(P,Q)`$ to a law $`\mu`$. Both divergences from $`\mu`$ to $`P,Q`$ are at most $`\log(1/a_0)`$. The chain rule in random reveal order, followed by Pinsker at the test step and averaging over the $`n+1`$ possible positions, shows $`p_i`$ and $`u_i`$ each approach the coarse $`\mu`$ row in mean TV under $`\mu`$. Every $`p_i`$ has floor $s$ because it averages full conditionals. Consequently failures of the $`s/2`$ floor have vanishing shared mass. This finishes the second premise of the projection test and proves the theorem.

## Boundaries and checks

One may restrict the whole argument to a fixed positive fraction of designated triples with property (1), pinning all others first and absorbing their terms into intercepts. Indeed the mean sign error restricted to this fraction still vanishes and further revealing the outside can only improve prediction. The shared divergence costs also remain bounded on average. The choice of this fraction and the designated bit within each of its triples must work across the labels for this argument.

A sharp penalty for the total of all designated bits has a natural low-rank completion with a very negative diagonal. In that representation the signed covariance step can fail. [Grouped counts](i20-depend-sign-groups.md) handle some such models separately. The present work does not establish the claim for unrestricted visible pairwise laws. It also does not bound the interaction order on the target side.

[Lean](i20-depend-sign-bit.lean) checks the scalar monotonicity comparison, averaging of the covariance estimate and the cross-term arithmetic. Lean 4.19.0 with trust zero reports only standard axioms. [Exact checks](i20-depend-sign-bit.py) verify 1,372 covariance examples and record 1,029 failures when the signs of the shifts are reversed. They test the two-projection identity and the phase-zero cancellation on 225 pairs with 3,483 null entries. The mask selection, inference, phase integration and spectral estimates are handwritten.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20/i20-depend-sign-bit.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20/i20-depend-sign-bit.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
