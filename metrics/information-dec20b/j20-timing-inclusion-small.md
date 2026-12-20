# Low-overlap compression at every fixed channel and forward price

TIMING · `j20-timing-inclusion` · 20 December 2026 · after [`7175416fc`](j20-timing-inclusion-posterior.md) and [`ea05bf9dd`](j20-timing-inclusion-layers.md)

**Fix any finite channel $K$, request density $`0\lt\rho\lt1`$ and normalized forward rate $f$. There exists $`\beta_0(K,\rho,f)\gt0`$ such that simultaneously for all reverse rates $r$ and all $`0\lt\beta\le\beta_0`$,**

```math
 (\beta r,\beta f)\in\mathcal R_\beta
 \quad\Longrightarrow\quad (r,f)\in\mathcal W_\beta .
 \qquad (1)
```

We give an explicit sufficient range. In the case needing a lottery there is a single finite menu working for all the indicated reverse rates and overlaps. The bound can be very small. The forward price is fixed **after** division by the required overlap. The proof gives no channel-independent threshold or inclusion at every overlap.

## Model and prices

Use [the posterior comparison](j20-timing-inclusion-posterior.md) unchanged. Bob sends first from any request $`s^n`$ of the prescribed weight $`l_n`$ with $`l_n/n\to\rho`$. Alice replies once from her word $`x^n`$ and the first record. Bob must give independent requested reports from $K$, with dummy outputs elsewhere. Worst-pair overlap means one minus maximum whole-report TV after averaging coins, measured in limiting inferior. No extra header, side data or turns are available. Independent shared coins are unlimited, and each party has its own private tape. The two upper rates per site in $`\mathcal W_\beta`$ are reverse and forward bits on every path, including framing. Those in $`\mathcal R_\beta`$ instead charge information about the sender word conditioned on the receiver's fixed input, seed and own tape, taking the supremum over that fixed input and sender priors separately per direction.

Let $`H=h(\rho)`$ with $h$ binary entropy, $`d=|\mathcal X|`$ the input alphabet size and $`C=\max_\pi I_\pi(K)`$ channel capacity. For any pair $`p=(p_0,p_1)`$ of nonrequest and request input priors take $`S\sim\mathrm{Bernoulli}(\rho)`$ and $`X\mid S=s\sim p_s`$. Consider

* a signal $U$ from $S$ alone,
* a potential report $Z'$ from $`X,U`$ such that $`\sum_u P(u\mid S=1)P(Z'\mid x,u)=K(\cdot\mid x)`$ for **all** $x$.

Use the prices

```math
 A_p=I(S;U\mid X),\qquad A=I(S;U),\qquad
 F_p=I(X;Z'\mid S,U).
```

Here $A$ equals $`R(\mu)`$ in the posterior comparison, for the induced distribution $`\mu`$ of the signal posterior and potential channel. The same compact parameterization (2)–(3) there works for $`A_p`$ too, since the conditional entropy given $X$ at a fixed posterior is continuous in $p$ and the posterior. All separate optimizations can use finite support by finite convex combination reduction. The common optimization can use compact measures, approximated by finite supports as there.

Write

```math
 \begin{aligned}
 r_p(f)&=\min_{F_p\le f} A_p,\qquad
 r_*=\sup_p r_p(f),\\[0pt]
 r_0&=\sup_\pi r_{(\pi,\pi)}(f),\qquad
 r_c=\min_{\max_p F_p\le f} A .
 \end{aligned}
```

In particular $`r_p(f)`$ uses a **separate** signal and continuation for each prior pair. At an independent prior $`A_p=A`$. The comparison at `7175416fc` gives $`r\ge r_0`$ under the premise of (1), and $`r\ge r_c`$ suffices for vanishing-error wire coding. For $`f\lt\rho C`$ the premise is impossible. At $`f=\rho C`$ it gives $`r\ge r_c`$ by (4) there. For $`f\ge C`$ one can take a constant signal and use $K$ as potential channel. Henceforth assume

```math
 \rho C\lt f\lt C,\qquad r_c\gt r_0 .
 \qquad (2)
```

Otherwise one may take $`\beta_0=1`$. Under (2) one has $`0\lt r_0\lt r_c\le H`$. To see positivity, if $`A=0`$, averaging the channels gives $K$ under the unconditioned signal law too. Convexity in the channel forces $`F_{(\pi,\pi)}\ge C`$ at a capacity prior. Compactness excludes a limiting zero price. Sending membership with a constant potential report on nonrequests gives the upper bound $H$.

## The same first record has a price in every correlated test

The following necessary inequality holds under (1)'s premise for **every** prior pair $p$ and every $`0\lt\beta\le1`$,

```math
 r\ \ge\ r_p(f)+ 2\rho(1-\rho)\, r_0\,\mathrm{TV}(p_0,p_1)^2 .
 \qquad (3)
```

The additional term is incurred before selecting successful reports. This is the part missed if each test simply divides its own conditional information by the required overlap.

Take uniform membership at the prescribed weight. The [independent test argument](j20-timing-inclusion-posterior.md#independent-tests-can-force-low-residual-correlation) at `7175416fc` gives a record $W$ consisting of Bob's actual first record and $`o(n)`$ extra bits sampled from membership and the first record alone. For any fixed $`\epsilon\gt0`$ it satisfies

```math
 \frac1n\sum_i I(S_i;W)\ \ge\ \beta(r_0-\epsilon)-o(1),\qquad
 I(S^n;W)\le n\beta r+o(n).
 \qquad (4)
```

Indeed choose a full-support independent test within $`\epsilon`$ of the supremum. Pin a sublinear number of membership bits to bound leakage after accepting overlap, then simulate the acceptance flag from its conditional law given membership and the first record. On that flag the average marginal information is at least the test price in the limit. Its probability tends to $`\beta`$, and the discarded branch contributes nonnegative information. The extra bits are ignored in the actual reply and decoder. This is an analysis record usable unchanged with other priors. The argument never gives Alice the private tape of Bob.

Generate independent inputs given membership using $p$. Write $`v=\mathrm{TV}(p_0,p_1)`$ and $`a=l_n/n`$. At a site with request posterior $`q=P(S_i=1\mid W)`$, the posterior input law has TV $`|q-a|v`$ from the unconditional one. By Pinsker and the log upper bound on membership divergence, in bits,

```math
 D(P_{X_i\mid W}\Vert P_{X_i})\ge \frac{2(q-a)^2v^2}{\ln 2},\qquad
 D(\mathrm{Bern}(q)\Vert\mathrm{Bern}(a))
 \le \frac{(q-a)^2}{a(1-a)\ln 2}.
```

The second uses $`\ln u\le u-1`$ on positive terms. Average and add over sites. The input total correlation before the first record is at most that of membership by the product channel, hence at most $`\log_2(n+1)`$. Conditional subadditivity and (4) give

```math
 I(X^n;W)\ge 2a(1-a)v^2\sum_i I(S_i;W)-\log_2(n+1).
 \qquad (5)
```

Independently of this calculation, the **conditional** information obeys

```math
 \liminf_n n^{-1} I(S^n;W\mid X^n)\ge\beta r_p(f).
 \qquad (6)
```

Here are details for full-support $p$. Select the actual report overlap at each word pair, thinning to constant retention $`\beta_n\to\beta`$. The acceptance flag costs at most one bit, so the original conditional information plus one dominates $`\beta_n`$ times the selected conditional information. Under the selected law $Q$ draw a uniform site $I$, suppress indices on single letters and use $`U=(I,W,X_{\lt I},S_{\gt I})`$ and reply auxiliary $`V=M`$. By the mixed entropy inequalities of [`87c6e85f3`](../information-dec20/i20-synth-firstturn.md#one-selected-law),

```math
 nI_Q(S;U\mid X)
 \le I_Q(S^n;W\mid X^n)+\log_2(n+1).
```

Indeed dropping conditioning from the reverse-order membership entropy after $W$ gives the needed sign, and the input and membership law is unchanged by equal retention. Its conditional entropy deficit is at most the fixed-weight total correlation. As in [`7175416fc` (6)–(8)](j20-timing-inclusion-posterior.md#prices-after-retaining-overlap), the three Markov defects vanish, the sampled triple tends to target and the forward price is bounded by $`f+o(1)`$. Replace the sampled law by its Markov projection, fold the requested decoder into the potential report, and use compactness. Full support makes the requested rows exact in the limit. This proves (6). For (3) at boundary priors approximate by full-support pairs. Compactness gives lower semicontinuity of $`r_p(f)`$ because all candidates satisfy exact rows independent of $p$.

Finally $`W`$ depends on the words only through membership. Thus (5) and (6) add inside the second bound of (4) by the chain rule. Let $`\epsilon`$ decrease to zero to obtain (3).

## A uniform gap above the prior-wise price

Write $`\Delta=r_c-r_0`$, $`D=f-\rho C`$ and $`\delta=\Delta^2/(4H)`$. Then under (2) the premise of (1) implies

```math
 r\ge r_0+\delta .
 \qquad (7)
```

For $`0\lt\lambda\lt1`$, the interpolation in [`7175416fc` (4)](j20-timing-inclusion-posterior.md#claims) gives a common scheme at reverse $`r_0+(r-r_0)/\lambda`$ and forward $`f+\lambda D/(1-\lambda)`$. Mix in the full membership signal and the requested channel with weight $`\lambda`$. Because this last rule costs at most $`(H,\rho C)`$, the new common scheme has forward price at most $f$. Consequently

```math
 \Delta\le\frac{1-\lambda}{\lambda}(r-r_0)+\lambda(H-r_0).
```

Use $`\lambda=\Delta/(2H)`$ to obtain (7).

Let $`\omega(x)=h(x)+x\log_2 d`$ for $`0\le x\le1/2`$. This bounds the change of an input entropy or an input entropy conditioned on an arbitrary record under a TV change of $x$, by splitting off common mass. Hence a fixed scheme's forward price changes by at most $`2\omega(x)`$ whenever the two input priors each move by at most $x$ in TV. Its conditional reverse price does too, by the same bound with binary membership since $`d\ge2`$.

Choose $`0\lt v_0\le1/2`$ so that $`2H\omega(v_0)\lt D\delta/2`$. For $`v\le v_0`$, take an optimal signal and continuation at independent prior $`(p_1,p_1)`$. The reverse price at $p$ is bounded by its unconditional price $`r_0`$ and the forward price by $`f+2\omega(v_0)`$. Mix with the full membership rule with weight $`2\omega(v_0)/(D+2\omega(v_0))`$ to restore forward price at most $f$. The resulting reverse price is at most $`r_0+\delta/2`$. For $`v\ge v_0`$ apply (3) directly. Using (7) in the first case yields the gap

```math
 r\ge r_*+\eta,\qquad
 \eta=\min\{\delta/2,\;2\rho(1-\rho)r_0v_0^2\}\gt0 .
 \qquad (8)
```

This is uniform over $r$ and $`\beta`$. In particular the prior-wise converse alone can never be the tight obstruction at any one of the normalized receiver pairs in (2).

## Cover all input types by a fixed finite menu

At each center $p$ use a finite scheme at its own optimum and mix in the full membership rule with weight $`\eta/(4H)`$. Its conditional reverse price is at most $`r_*+\eta/4`$ and its forward price at most $`f-\eta D/(4H)`$. Choose $`0\lt u\le1/2`$ with

```math
 2\omega(u)\lt \min\{\eta/4,\ \eta D/(8H)\}.
```

The two rates $`r_*+3\eta/4,f`$ have uniform strict slack throughout the corresponding closed product neighborhood of radius $u$. Take integer $`N\ge d/u`$ and use all input priors on the simplex grid of denominator $N$ for both populations. Rounding down all but the last mass and putting the balance there gives TV at most $`(d-1)/N`$. Thus it suffices in (1) to take

```math
 \beta_0=\tfrac12\binom{N+d-1}{d-1}^{-2}.
 \qquad (9)
```

The points above are schemes for one-letter priors, so we detail the conversion. A shared uniform draw selects **one** of the paired grid points before communication. Bob encodes independent signals given membership by a shared race with one padded label. Alice decodes using her input as side information. With correct signals she encodes independent potential reports given inputs and signals in a second race. Bob decodes given the signals and membership. At any joint type in the chosen neighborhood, use product proposals for the signal given input, and for the potential report given signal and membership, under that type. The respective mean log ratios per site are exactly $`A_p,F_p`$ there with $p$ now the true pair of input priors. Alice and Bob do not need to know that pair.

Indeed smooth each proposal at each site by a small uniform part and fill null contexts arbitrarily. The increase in mean at a center is arbitrarily small and the log ratios at fixed proposals are bounded on sender support. The means vary continuously in the true joint frequencies, with the ideal signals in the second race. Use finitely many centers covering the closed neighborhood under the strict slack, and let each decoder use the uniform mixture of the corresponding whole-word proposals. This increases each log ratio by at most the log family size relative to the appropriate individual proposal. The small density deviation at length $n$ is harmless at fixed slack.

By [the shared clock rule](../information-dec20/i20-timing-common.md#shared-clock-rule) the failure probability conditional on a winning word of sender probability $P$ and proposal probability $Q$ with $`\ell`$ bits is at most $`\min\{1,P/(2^\ell Q)\}`$. Against an appropriate individual proposal the ideal log ratios are sums of independent bounded terms. Concentration proves vanishing error uniformly in the assigned neighborhood, by comparing the two races up to first disagreement. With correct labels the sampled requested law in the ideal experiment is the independent product by exact rows. Off requests discard the potential report. Use arbitrary fallbacks inside the same budgets on all other pairs. The independent seed can approximate the finite strategy distribution to any desired TV.

This is the [compact-menu operation](../information-dec20/i20-timing-universal.md#universal-coding) of `d8528aa56` with a public guess. Bob never learns Alice's type to select the arm. Every pair is covered by at least one center. Concavity of overlap therefore gives at least $`2\beta_0-o(1)`$ under the lottery. The reverse length fits by (8) and the reply fits $f$. This proves (1) without an extra turn.

## Limits and checks

At a given channel and $f$, a counterexample to the unrestricted inclusion must have $`r_0\lt r_c`$, $`r_*+\eta\le r\lt r_c`$ and $`\beta\gt\beta_0`$. The menu bound does not preclude such a counterexample. In particular (9) is only a sufficient overlap and can decay rapidly in the alphabet size. No compression of the original transcript on every successful path is claimed.

[Python](j20-timing-inclusion-small.py) tests 8,000 binary comparisons for the posterior coefficient, 1,830 exact interpolation thresholds, paired simplex grid counts and illustrative net scales. The entropy and divergence checks are numerical. [Lean](j20-timing-inclusion-small.lean) checks the divergence arithmetic, original and selected charge combination, interpolation margin rearrangement and lottery inequality. All four declarations use only propext, Classical.choice and Quot.sound at trust zero. The channel, compactness and coding arguments are handwritten. Independent verification and priority remain open.

```sh
p="$PWD/metrics/information-dec20b/j20-timing-inclusion-small"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```
