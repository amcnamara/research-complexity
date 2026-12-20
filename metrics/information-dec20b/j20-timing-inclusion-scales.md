# Two-message reverse prices agree at every power scale

TIMING · `j20-timing-inclusion` · 20 December 2026 · following [the common base](j20-timing-inclusion-base.md)

**With the forward budget held fixed, even separate one-letter schemes for every input prior imply one universal two-word wire protocol at most a squared logarithmic factor away in reverse cost.** The resulting error vanishes. At any fixed interior density the factor is uniform in the finite channel, alphabet sizes, forward budget and required positive overlap. This excludes power-law gaps in either direction as the reverse rate goes to zero. It leaves the exact comparison open.

## Prices and quantifiers

Use [the same coordinate model](j20-timing-inclusion-posterior.md#the-two-rates-and-the-deficit). Bob knows the arbitrary binary request word of weight $`l_n`$ with $`l_n/n\to\rho\in(0,1)`$. Alice has an arbitrary word of input letters. Bob sends first, Alice replies once and Bob reports independent draws from the finite channel $K$ on the requested letters and dummies elsewhere. There is no preliminary header. Independent shared randomness is free and private tapes are independent. Require limiting inferior worst-pair overlap $`0\lt\beta\le1`$, using one minus TV of the whole report after averaging coins.

For a forward price $f$, compare

* $`w_\beta`$, the minimum reverse bit rate at forward bit rate at most $f$ on every path including framing,
* $`b_\beta`$, the minimum $r$ at receiver information rates at most $`(\beta r,\beta f)`$, reverse then forward. These charge each sender word's information with the recipient input fixed, its private tape and the seed conditioned on, maximizing over recipient input values and sender priors separately.

Rates are limiting superior per site, with closure by diagonal choice. Let $`S\sim\mathrm{Bernoulli}(\rho)`$, and set $`p=(p_0,p_1)`$ for the two conditional laws of the input $X$ given nonrequest and request. Take a signal $U$ from $S$ and potential report $Z'$ from $`X,U`$, with channels $`D_U`$ satisfying $`\mathbb E[D_U\mid S=1]=K`$ on all rows including unused ones. Write

```math
 A=I(S;U),\qquad A_p=I(S;U\mid X),\qquad F_p=I(X;Z'\mid S,U).
```

Use the [separate tests](j20-timing-inclusion-small.md#model-and-prices) at `610e7599e` with

```math
 t=\sup_p\min_{F_p\le f} A_p .
```

Each prior gets its own experiment. If $`f\lt\rho\max_\pi I_\pi(K)`$, even the prior tests fail by retaining only the requested term of $`F_p`$ and using convexity in the channel. Otherwise revealing membership gives $`t\le h(\rho)`$ where $h$ is binary entropy. Put $`a=\min(\rho,1-\rho)`$. Then

```math
 \begin{aligned}
 t&\le\min(w_\beta,b_\beta)\le\max(w_\beta,b_\beta)\le w_1,\\[0pt]
 w_1&\le \min\left\{h(\rho), t\left[\frac{2J(J+5)}{a^3}+J+2\right]\right\},
 \quad J=\max\{1,\lceil\log_2(1/t)\rceil\},\qquad (1)
 \end{aligned}
```

where the second bound is zero at $`t=0`$. All logarithms are base two unless specified. The full membership bound uses enumerative transmission of the request and a shared race for the requested channel at its capacity per requested letter.

The first line uses the [prior-wise converse](j20-timing-inclusion-posterior.md#prices-after-retaining-overlap) at `7175416fc`. In (8) there the mixed signal has $`I(S;U\mid X)\le r+o(1)`$ by dropping conditioning in the reverse-order membership entropy. This is [the conditional price estimate](j20-timing-inclusion-small.md#the-same-first-record-has-a-price-in-every-correlated-test) of `610e7599e`. For wire budgets on the accepted law, apply exactly the same estimate with lengths and with at most $`O(1)`$ information in the initially independent seed after selection. Thus each prior price is necessary in both models. Conversely a vanishing-error wire protocol can be publicly activated with probability $`\beta`$, giving the receiver upper bound by conditioning on the switch.

In particular, uniformly over sequences of such problems with $a$ bounded away from zero, if **any** of the four positive prices $`t,w_\beta,b_\beta,w_1`$ tends to zero, all do and their logarithms are pairwise asymptotic. The block limit is taken at each fixed problem before varying parameters. No lower bound on $`\beta`$ across problems is needed. If normalized receiver prices $`(r,f)`$ are given, one can also use any $`0\lt r\le1`$ in place of $t$ on the right of (1) when $`r\ge t`$, by the same proof with looser prior caps.

## What the two input rows predict about price

Let $`e=\sum_x\min(p_0(x),p_1(x))=1-\mathrm{TV}(p_0,p_1)`$. Write $`\psi(e)=h(\min(e,1/2))`$. For any fixed membership experiment,

```math
 eA\le A_p\le \frac{2}{a^3}\psi(e)\, A,\qquad
 H(S\mid X)\le \psi(e).
 \qquad (2)
```


The last bound follows from the binary guess of membership using the larger weighted likelihood. Its error is at most $e$ and at most one half. For the first inequality, generate an erasure observation revealing $S$ with probability $`1-e`$. On erasure sample the input from the normalized common part of the two rows, and otherwise from the appropriate residual row. This reproduces the input and proves the inequality by data processing. Omit zero-probability branches. Compare [Polyanskiy and Wu, v4, (60) and Proposition 15](https://arxiv.org/pdf/1508.06025v4#page=18) for mutual information under erasure and the less-noisy comparison. Here a binary input to the observation allows actual postprocessing. We also need an upper bound on the information **left after** the observation.

For a posterior $`q=P(S=1\mid U)`$ put $`m_q=(1-q)p_0+qp_1`$, and in bits put

```math
 d(q)=D(\mathrm{Bern}(q)\Vert\mathrm{Bern}(\rho)),\qquad
 k(q)=d(q)-D(m_q\Vert m_\rho).
```

Averaging gives $A$ and $`A_p`$ respectively by the chain rule. Both functions and their first derivatives vanish at $`q=\rho`$. On the open interval, dropping cells absent in both rows, direct differentiation gives

```math
 d''(z)=\frac1{z(1-z)\ln 2},\qquad
 \frac{k''(z)}{d''(z)}
 =\sum_x\frac{p_0(x)p_1(x)}{m_z(x)} .
 \qquad (3)
```

Indeed subtract $`z(1-z)\sum_x(p_1(x)-p_0(x))^2/m_z(x)`$ from one, writing the one as the sum of $`zp_0(x)+(1-z)p_1(x)`$. If $`|q-\rho|\le a/2`$, every intermediate $z$ has both weights at least $`a/2`$. The sum in (3) is at most $`2e/a`$. Integrating twice yields $`k(q)\le(2e/a)d(q)`$.

Otherwise $`d(q)\ge a^2/2`$ by Pinsker. By the chain rule $`k(q)`$ is the divergence between the posteriors of membership given input at priors $q$ and $`\rho`$, averaged under $`m_q`$. Drop the subtracted entropy to bound this by the cross entropy. The joint law under $q$ is dominated by $`1/a`$ times the joint law under $`\rho`$, so the result is at most $`H(S\mid X)/a`$. This also handles endpoint posteriors. Combining both ranges and using $`e\le\psi(e)`$ proves (2).

With fair membership, $`U=S`$ and a binary symmetric input observation of crossover $`e/2`$, the ratio $`A_p/A=h(e/2)`$ needs a logarithm relative to $e$. This checks the limitation of the comparison for a fixed signal. It gives no separation for optimized protocols.

## A finite family of labels

Suppose $`0\lt t\le1`$. For each $`1\le j\le J`$ put $`b=2^{-j}`$. On the convex set of priors $`e\ge b`$, each prior separately has a solution at raw reverse cost $`A\le t/b`$ by (2) and forward cost at most $f$. Hence there is **one** signal with a single potential channel at each signal value meeting these bounds throughout this set.

Indeed use [the common minimax argument](j20-timing-inclusion-posterior.md#common-coding-and-minimax). On the compact set of posterior and channel laws preserving prior mean and exact requested channel averages, the raw cost and all forward costs are linear. If no common law under the raw cap met the bounds, a finite subsystem would already fail. Separate its compact convex set of attainable forward vectors from the lower orthant of acceptable vectors. The nonnegative separating weights sum to one after normalization. At the mixture of the corresponding priors, concavity of channel information gives infeasibility, a contradiction since $e$ is concave in the pair. Use finite signals up to arbitrary positive slack by preserving the moments, raw cost and costs on a finite net exactly. The conditional information continuity bounds for fixed input alphabet are uniform in the channel. At $`t=0`$ simply use an independent capacity prior. Raw price zero then forces $`f\ge\max_\pi I_\pi(K)`$ by convexity in the channel, so no reverse message is needed.

On the closed band $`b\le e\le2b`$ the signal for $j$ costs conditionally at most

```math
 \frac{2}{a^3}\psi(2b)\frac{t}{b}
 \le \frac{4t(j+2)}{a^3}.
 \qquad (4)
```

Here $`\psi(2b)\le2b(j+2)`$ follows from $`h(u)\le u(\log_2(1/u)+2)`$ for $`u\le1/2`$ and direct evaluation at $`j=1`$. For the final range $`0\le e\le2^{-J}`$ use the signal $`U=S`$. It costs at most $`\psi(2^{-J})\le 2^{-J}(J+2)\le t(J+2)`$ conditionally and has forward cost at most $`\rho\max_\pi I_\pi(K)`$ with constant potential channel off requests. Summing all the reverse costs gives (1). Only one forward cost need be paid.

## One word per direction

Unlike [a lottery over first kernels](j20-synth-coverage.md) at `d111ea050`, this sends a label for **every** band together. Fix positive slack and the finite signals above. Bob draws a word of signals for each band independently by site given his request, using independent [shared races](../information-dec20/i20-timing-common.md#shared-clock-rule) for the different labels. Include the full membership signal for the final range. Bob sends all padded labels at the indicated conditional rates with slack, together with the membership bits at $`\lceil\sqrt n\rceil`$ public uniform sample positions. Alice estimates the joint type of the two words from that sample and her own word. Conditional population proportions are uniformly consistently estimated since the limiting density is interior. She selects a band containing her estimated overlap, using a fixed tie rule and any fallback if a population is missing from the sample. She decodes **only its label**, then encodes the potential report word by a fresh race. The reply includes a fixed-size index of the chosen band. Bob uses his true signals and discards off-request outputs.

For detail, at a center prior in the band the reverse product proposal at Alice is the signal law given the input. The sender uses the signal law given membership. For the forward race the sender uses the potential report law given input and signal, while Bob proposes its law given membership and signal. The expected log ratios at the center are $`A_p,F_p`$ per site. Complete null kernels and smooth proposals slightly by a uniform component. At each center this adds arbitrarily little. For fixed proposals the means in the ideal experiment are bounded affine functions of the true joint frequencies. Thus a finite family of proposals works with strict margin on a neighborhood of the closed band, including the small density discrepancy. Use the uniform mixture of the corresponding whole-word proposals in each direction, losing at most the log family size relative to any one. No message to choose the proposal is needed.

The ideal log ratios against a suitable product proposal are sums of independent bounded terms. With probability tending uniformly to one they stay below the respective lengths by a positive linear margin. For a shared race with $L$ bits the disagreement bound conditional on a winning word of sender probability $P$ and proposal probability $Q$ is $`\min(1,2^{-L}P/Q)`$. Couple through first disagreement using fresh coins. Errors therefore vanish on these neighborhoods. Band choice is independent of the races at each word pair, and the probability of missing the selected neighborhood tends uniformly to zero. The ideal product report is exact on every branch by the row equalities. Continuous shared randomness can be rounded to finite shared bits up to vanishing TV since the protocol at each length induces a distribution on finite strategy tables. Let the slacks decrease sufficiently slowly. All reverse labels, the sample, the chosen index and the one reply are charged on every path.

This gives a bound on how much compression could fail even when the number of signal choices needed grows across channels. The argument pays for all the possible labels separately. It gives neither a lower bound on that expense in a redesigned code nor the exact inclusion $`\mathcal R_\beta\subseteq\beta\mathcal W_\beta`$.

## Checks

[Python](j20-timing-inclusion-scales.py) checks 6,897 rational curvature estimates, 35,280 numerical posterior comparisons including zeros, a symmetric channel control and 100 exact dyadic sums. [Lean](j20-timing-inclusion-scales.lean) checks the cell estimate in (3), tail arithmetic, (4) and its sum at trust zero. All four declarations depend only on `propext`, `Classical.choice` and `Quot.sound`. The prior reductions, entropy calculus, minimax step and coding are handwritten. Priority and independent review are open.

```sh
p="$PWD/metrics/information-dec20b/j20-timing-inclusion-scales"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```
