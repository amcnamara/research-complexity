# Which tests survive a timeout exception?

[Exact theorem](exact.md) · [Pilot identities](pilots.md) · [Feedback](feedback.md) · [Delay](delay.md)

## A distinct timing condition

Keep the caps, observation model and all error requirements. For this comparison only, allow a private **plan** $P_i$ determined by local pair read $k$ in the same timing convention. Require its agreement with the actual high label $F_i$ whenever at least one member of the pair hits. On no-hit paths allow the plan to differ from the default. The exact theorem takes no such exception. Its proof prompted this comparison. An earlier result's example choosing $b$ first was of this weaker kind.

All three pilot calculations preceding the exact theorem still apply with the signs of the plans. In fact it suffices that the probability of a discrepancy **on a relevant group** tends to zero for a uniform input and group. To see why this includes the no-hit exception, in every relevant group one pair singleton is selected by the [loss charge](exact.md#why-that-label-costs-the-claimed-coefficient). The probability that such a singleton fails to hit is $`O(\gamma 3^d)=o(1)`$. Thus

```math
|\mathbb E P_i\tau(s_i)-\mathbb E F_i\tau(s_i)|
\le 2P(P_i\ne F_i,\ s_i\in\{10,01\})=o(1).
```

Here $P_i$ uses signs $`+1,-1`$ for $a,b$ respectively. Equation (2) holds with the plan advantage up to this error. In the remaining tests use the plan from the start, including on all marked groups, and evaluate the plan in each replay. Its predictability is exactly the property used there. This avoids assuming any bound on the discrepancy conditional on a rare mark. In the delay test one may use the time at which the plan becomes known.

Consequently even under this relaxation **any** strict improvement needs the delays in (10). A single batch of choices depending arbitrarily on all pair pilots, tapes and all third truths still has the bound (6) with zero feedback term. This includes global selection of the report after those choices. Neither test implies the exact theorem in this weaker model.

## A genuinely hidden plan under one short report

Here is a control for the concern that the backward report inequality alone might forbid a private order. First request one reading of $a$ in every group. Choose $a$ first for reply zero and $b$ first for reply one. Keeping the initial votes, complete the chosen stream to gap $`D_*=\lceil\log_3(192/\eta)\rceil`$ before advancing the other member. Complete all three streams in every group. For small slack $`1\lt d\le D_*`$, so the plan works on every hit. Cap at $`6nD_*`$ reads, using a fixed legal report on timeout. Pre-generating the independent streams shows that the uncapped total is the sum of $3n$ independent durations whatever their order. The same drift and fixed-slack concentration as in [the matching schedule](exact.md#a-matching-schedule-including-every-timeout) give timeout probability below $`\eta/32`$ eventually.

Make a single global list of answer vectors. For every possible estimated answer word the list must contain an entry differing in exactly $`j=\lfloor np\rfloor`$ positions of **each** of the three types, $`p=1/3-\eta/4`$. A random entry works with probability $`2^{-3n}\binom{n}{j}^3`$. The reciprocal times $`3n+1`$ entries suffice by a union bound. Fix such a list, send a single fixed-width index, and apply the public translation and group shift as in the matching schedule. The width is $`3n(1-H_2(p))+O(\log n)`$ and fits the cap. The error per answer is at most $`p+\eta/64+\eta/32+\eta/32`$ eventually, including measurement, timeout and optional shift rounding. The maximum read coefficient tends to two.

Under a uniform word, even given that entire word and the algorithmic tapes the signs of the plan have entropy $`nH_2(1/4)`$ bits, from independent first replies. Conditioning also on the report can reduce this by at most its width. The remaining entropy per group is at least $`H_2(1/4)-3(1-H_2(1/3)) -3\eta`$, positive for small slack. This proves compatibility with one near-minimum report and a private plan determined by the histories. It gives no read saving. By (15) its positive probability of selecting $b$ forces a positive probability of missing the actual label.

## A longer report with the smaller local read price

The [parent sampler](https://github.com/amcnamara/research-complexity/blob/3685cc770a1d2a788af6a72f8407f0309ffcac66/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-thresholds/coupling.md#maximum-cost-and-individual-errors-with-raw-storage) uses a stopped preliminary gap. To enforce a hard preliminary length even if using the preliminary outcomes to make a decision, instead use exactly $t$ reads per member for the largest odd $`t\le k/2`$. Their majority error $`e_t`$ tends to zero and $`t=o(L)`$. Let $o$ be the majority pair. Draw the plan independently and fairly on a tape, with sign $f$. Finish its member before the other ever passes $t$ reads. As in the parent, complete $c$ as well.

For exact completed values use the notation of [the pilot experiment](pilots.md#experiment). For a candidate $Y$ give it probability

```math
Q_p(s,w)\big(1+\beta_w f\tau(o\oplus J)\big),
\qquad \beta_0=p/(1-p),\quad \beta_1=1 .
```

Here $`Q_p`$ is the law induced by independent answer errors of probability $p$. By [the normalization and skip test](../sb-thresholds/coupling.md#which-observations-are-needed) the probabilities sum to one. Every atom where the first member's coordinate of $s$ equals one is available without the other truth. Draw one of these atoms or a residual symbol. Only on the residual complete the other member and draw conditionally among the remaining atoms. Averaging over $f$ gives error $p$ on each type for every truth and preliminary outcome. At $`p=1/3`$ the wrong relevant mass and skip fraction are $`(1+10e_t)/27`$ and $`(17-10e_t)/27`$, respectively, by the same three cases of zero, one and two majority mistakes.

For actual reads use $`p=1/3-\eta/4`$, $`D=\lceil\log_3(128/\eta)\rceil`$ and replace completed values by the stopped majorities at $D$. Pre-generate all three streams to couple with the exact case. The chance of changing any of these values is at most $`3/(1+3^D)`$. Finite dyadic sampling can add at most $`\eta/64`$ in variation by rounding the draws on their positive supports. The skip fraction in expectation is at least $`17/27-(10/27)e_t-O(\eta)`$, by bounded derivatives of the finite table near $1/3$. Use

```math
s_*=\left\lfloor n(17/27-2e_t-\sqrt\eta)\right\rfloor,\qquad
T=2\left(3nD-(D-t)s_*+n\right).
```

Uncapped independent groups give at least $`s_*`$ skips except with probability at most $`\eta/64`$ eventually by Chebyshev. On timeout with that many eventual skips the sum of the first $T$ correctness signs, counting correct as $+1$, is at most $`3nD-(D-t)s_*`$. Each eventual skip stream contributes at most $t$ even partway through, and other streams at most $D$. The sum has mean $`T/2`$ and variance $`3T/4`$ with fresh unused signs appended if necessary. Its shortfall probability is at most $`3T/(4n^2)\le\eta/64`$ eventually. Send fixed reconstruction on timeout. The per-question bound is at most $`p+3/(1+3^D)+3\eta/64\lt1/3`$ on every word. The maximum read coefficient tends to $128/81$.

This uses $3n$ report bits and can miss the actual label on no-hit paths. The [independent-order deficit (9)](../sb-thresholds/coupling.md#what-fails-at-the-required-rate) still applies to its limiting law because the preliminary error tends to zero and the order is on a tape. Such a law requires at least $`8/27+(4/27)(1-H_2(1/4))`$ extra bits per group in the limit, about $0.324$. Neither omission decisions nor a branch-specific reader were granted for free.

## Controls with earlier information

With the question known before observation, take three readings of each of its at most two physical bits. Each majority error is $5/32$, so the union bound gives $`5/16\lt1/3`$ on each word. One bit reports the answer. With late questions and a private plan chosen before **either** member of its local pair is observed, [the zero-read prediction bound](../sb-thresholds/pilot.md#statement) already forces $46/27$ even if allowed negligible disagreement on relevant groups. The new exact continuation argument handles every growing pilot below the high gap, and the delay test distinguishes some growing pilots even under the weaker rule.
