# Positive binary reports under two communication prices

CHECK · `j20-check-binary` · 20 December 2026 · start `041831b05`

**Confirmed** [TIMING's binary gap](j20-timing-inclusion-binary.md) at `91bb7e18c` and the use of [the profile bounds](j20-timing-inclusion-profiles.md) at `5096e261a`. For every fixed interior request density $`\rho`$ there is an open set of positive binary channels $K$ and forward budgets $f$ where $`w_\beta\lt b_\beta`$ for every sufficiently small fixed positive overlap $`\beta`$, with one threshold throughout the set. This comparison is retrospective. I knew the ticket and the [posterior](j20-check-posterior.md), [endpoint](j20-check-endpoint.md) and [two-message](j20-check-timing.md) reviews. I froze optimal ties, correlated priors, vanishing branches and changes of price before reading. My tests use the explicit optimizing output law, a direct grid of binary experiments and finite shared clocks.

The task in both models is to generate the entire report at worst word-pair TV at most $`1-\beta`$ in the limit, after averaging the coins. Bob knows a request word of prescribed weight fraction approaching $`\rho`$. Alice knows the input word. Bob speaks first, Alice replies once, and Bob reports conditionally independent channel outputs on requests and dummies elsewhere. Shared independent coins are unlimited, private tapes independent. In nats per site the least reverse wire cap $`w_\beta`$ uses forward cap $f$, counting every path and framing. The least normalized reverse receiver price $`b_\beta`$ uses actual receiver caps $`(\beta b_\beta,\beta f)`$. Each charge fixes recipient input and conditions on own tape and seed, maximizing over recipient inputs and sender priors. Use closed limiting upper rates.

## Check the separating functional

Use the pin's $`(q,D)`$ with $`\mathbb E q=\rho`$, $`\mathbb E qD=\rho K`$. For the optimizing prior $p$ and posterior $`q\gt0`$ set $`a=kq(1+\eta)`$, $`b=kq(1-\eta)`$. For proposed output probability $T$ put $`Z_-=1-T+Te^{-a}`$ and $`Z_+=1-T+Te^b`$. The weighted sum of the two log normalizers has negative second derivative. Its maximizer is

```math
T=\left[\frac{p}{1-e^{-a}}-\frac{1-p}{e^b-1}\right]_{[0,1]} .
```

Indeed clearing the positive denominators in its derivative gives an affine decreasing numerator with this unclipped zero. Optimizing each row by subtracting its divergence to the tilted row gives $`r=Te^{-a}/Z_-`$, $`s=Te^b/Z_+`$, including the unique constant rows at either boundary. The weighted divergence to a proposed output exceeds the information by the divergence of the actual output to that proposal. Hence the joint optimum is consistent and unique.

At symmetry $`p=T=1/2`$, $`G(q)=\ln\cosh(kq/2)`$. Subtract its chord. The strictly convex remainder is negative inside and has strictly opposite derivative signs at the ends. Thus for slopes near the chord and small entropy penalty $`\lambda\gt0`$, all global maxima of $`G+\lambda h-uq`$ lie in fixed small endpoint neighborhoods. Each has one interior maximizer. In fact the derivative at the inner boundary keeps its strict sign while the entropy derivative at the outer boundary forces the opposite sign. The second derivative times $`q(1-q)`$ equals $`q(1-q)G''-\lambda`$, with exactly one simple zero in each neighborhood by strict endpoint monotonicity. Hence both maxima have strictly negative curvature. The difference of their heights decreases strictly with $u$ and crosses zero by comparing slopes on opposite sides at zero penalty and taking a small perturbation. The equalizing contacts approach the endpoints as the penalty decreases to zero by the strict chord inequality. Now **fix** the penalty. Both contacts and the equalizing slope continue smoothly by the two nonzero curvatures and slope derivative $`q_- -q_+`$. A uniform gap on the compact complement prevents other ties, even where the proposal formula clips. At zero posterior the value is continuous by the original maximization on a compact set.

At fixed $D$ the information derivative $g$ in the prior is the difference of the two row divergences to the output, so at the optimum

```math
g=b s+a r+\ln Z_- -\ln Z_+ .
```

At symmetry it vanishes along the whole positive posterior axis. Thus the moving contacts add no first-order term. At fixed $q$ write $`x=kq/2`$, $`m=\tanh x`$, $`p=1/2-c\eta`$. The explicit proposal gives $`T'=-c/m-x(1-m^2)/(2m^2)`$. Differentiating the divergence difference cancels the direct changes of $a,b$ against the normalizers. Both row velocities equal $`T'+cm`$ by the logit relation and consistency. Hence

```math
g'/4=(x-m)T'+cxm=\frac{m-x(1-m^2)}m\left(c-\frac{x(x-m)(1-m^2)}{2m[m-x(1-m^2)]}\right).
```

The coefficient is positive by $`\sinh(2x)\gt2x`$. The subtracted threshold tends to $`1/4`$ at zero by the cubic expansion of the hyperbolic tangent and to zero at infinity. Choose $k$ large and then the fixed penalty small to order the thresholds strictly and bracket $`\rho`$. Weights interpolating $`\rho`$ are positive and smooth. Their derivatives multiply zero at symmetry. The derivative of the weighted mean of $g$ has one zero strictly between the thresholds. Bracket this zero strictly inside the interval. For sufficiently small positive $`\eta`$ the mean has opposite signs at the bracket ends, with separate derivatives giving $`g_-\lt0\lt g_+`$ throughout. Continuity supplies exact cancellation. This order avoids any assertion of uniformity at zero posterior.

Use (10) of the pin for $`K,f,R`$. The mean cancellation and concavity maximize independent forward information at $p$. The pointwise slack in the joint maximization integrates to

```math
\mathbb E I_p(D)-f+\lambda(A-R),\qquad A=h(\rho)-\mathbb E h(q).
```

Any independent feasible law at $`A\le R`$ must have zero slack almost surely. Its two channel values and weights are forced, allowing only splitting of identical atoms. Thus $`r_0=R\gt0`$ even against arbitrary redesigned signals. The requested input prior alone has forward derivative $`w_+(q_+-q_-)g_+\gt0`$, ruling out that law for the common test. Compactness gives $`r_c\gt r_0`$. Testing the constant posterior with channel $K$ gives $`C(K)\ge f+\lambda R`$. At a capacity prior of the informative channel $K$ both contacts have positive information even on nonrequests. Dropping that part and using convexity in the channel proves $`f\gt\rho C(K)`$.

These strict margins persist. Both minima are lower semicontinuous by compactness of probability measures on the posterior and channel cube. To bound $`r_0`$ from above nearby, mix in any small positive share of full revelation with constant off-request output. The resulting forward slack pays for a still smaller share $`\gamma`$ of a constant posterior carrying channel $`K+(K'-K)/\gamma`$. This is legal locally by positivity, restores both rows exactly and costs at most $`\gamma\ln2`$ extra forward. This covers nearby budgets as well. At symmetry output and input relabeling and averaging make both forward terms peak at the fair prior, so the separation cannot be extended to the symmetric limit by continuity alone.

## The receiver lower bound needs two tests on the same first record

Let $`S,X,U`$ denote membership, input and first signal at one site, with input priors $`p=(p_0,p_1)`$ given membership. Use $`A_p=I(S;U\mid X)`$, $`F_p=\mathbb E[(1-q)I_{p_0}(D)+qI_{p_1}(D)]`$, $`r_p=\min_{F_p\le f}A_p`$ and $`t=\sup_p r_p`$ with the same exact moments. Independent-prior minimax gives $`r_0=\sup_v r_{(v,v)}`$. Indeed at a fixed unconditional cap, failure of a common independent forward test reduces by compactness to finitely many priors. Separating their vector of costs from the lower orthant gives nonnegative weights. Concavity in the input law contradicts feasibility at the mixture prior.

I use the [independently checked posterior identities](j20-check-posterior.md) at `baa388b9d` for `7175416fc`. Here is how they enter the [small-overlap step](j20-timing-inclusion-small.md) at `610e7599e`. Fix a protocol sequence at receiver caps $`(\beta r,\beta f)`$. Take membership uniform of the prescribed weight and draw inputs independently conditional on it. Before retaining overlap, the first record (seed and Bob's message) depends only on membership. Given membership and that record Bob's private tape conveys nothing about Alice's input or reply. The receiver supremum allows each conditional sender prior. In particular Bob's first charge to Alice dominates **unconditional** first information at uniform membership by testing this same sender prior with a fixed Alice word.

In a separate full-support independent test approaching $`r_0`$ within $`\epsilon`$, retain equal mass $`\beta_n\to\beta`$ of common report probability at every word pair. Use the pinned membership coordinates and an extra simulated acceptance bit from the conditional law given membership and first record in that test. The [independent test argument](j20-check-posterior.md#recovering-the-second-deficit-choice) gives the resulting augmented record $W$ with

```math
\sum_i I(S_i;W)\ge n\beta(r_0-\epsilon)-o(n),\qquad I(S^n;W)\le n\beta r+o(n).
```

The simulated bit and pins cost sublinear information and are ignored by the protocol. They are sampled without the actual inputs or reply, so these bounds on the membership and record law survive **every** correlated test.

For such a test let $`v=|p_0-p_1|`$ and $`a`$ be the actual request fraction. At posterior $q$ of one site the displacement in input probability is $`(q-a)(p_1-p_0)`$. Pinsker for this input and the chi-square upper bound on membership divergence give a ratio lower bound $`2a(1-a)v^2`$ in the sense of multiplication, also at zero displacement. Input total correlation is at most $`\ln(n+1)`$ by the binomial mode bound and product data processing. Thus

```math
I(X^n;W)\ge 2a(1-a)v^2\sum_i I(S_i;W)-\ln(n+1).
```

Separately retain actual overlap in this correlated test. Conditional information $`I(S^n;W\mid X^n)`$ plus $`\ln2`$ dominates $`\beta_n`$ times that conditional information under selection. The latter divided by $n$ has lower limit at least $`r_p`$. Indeed the reverse chain can drop past membership and future inputs from the posterior entropy, using context $`(i,W,X_{\lt i},S_{\gt i})`$ with the fixed-weight correction $`\ln(n+1)`$. The [mixed increments](j20-check-posterior.md#exact-opposite-increments) give vanishing three sequential information defects and forward cost at most $`f+o(1)`$. Project onto the three kernels, fold the requested decoder into the potential channel and pass to a limit. Equal thinning preserves input law, and the projected requested rows converge to the true channel at full support. At boundary priors take full-support limits in the compact exact-moment constraints. The same selected argument for wire costs, charging seed dependence by at most $`\ln(1/\beta_n)`$ and messages by their lengths, gives $`w_\beta\ge t`$ without dividing lengths by overlap.

Before actual selection the two information terms add exactly to $`I(S^n;W)`$ because $W$ is generated from membership alone. Sending $`\epsilon`$ to zero gives

```math
r\ge r_p+2\rho(1-\rho)v^2r_0 .
```

Put $`H=h(\rho)`$, $`\Delta=r_c-r_0`$, $`L=f-\rho C(K)`$ and $`\delta=\Delta^2/(4H)`$. The other bound comes from (4) of `7175416fc` with deficit $`r-r_0`$. At interpolation weight $`s=\Delta/(2H)`$, mix its common scheme with full revelation of weight $s$. The forward excess $`sL/(1-s)`$ is exactly affordable. Thus $`\Delta\le(1-s)(r-r_0)/s+s(H-r_0)`$, giving $`r\ge r_0+\delta`$.

If $`v\le v_0=\delta L/(2Hf)`$, use a common independent optimum. Its forward price at $p$ is at most $`(1+v)f`$ by testing the independent prior proportional to the rowwise maximum of the two input distributions. That prior contains each with weight $`1/(1+v)`$, so concavity and nonnegativity suffice. Full revelation of weight $`vf/(L+vf)`$ restores feasibility with reverse increase at most $`\delta/2`$. Thus $`r_p\le r_0+\delta/2`$ in this range. The carried information bound handles the rest. In nats as in bits, the resulting (5) of `5096e261a` is

```math
b_\beta\ge t+\min\{\delta/2,2\rho(1-\rho)r_0v_0^2\}.
```

The minimum has a uniform positive lower bound $G$ in the neighborhood above. The order of limits matters. The selection corrections vanish for each fixed positive overlap before the threshold is used.

## Independent wire construction at this gap

Cover the square of binary prior pairs by a finite grid. At each center choose a finite exact-moment optimizer of $`r_p`$ by preserving those moments and the two costs by convex combination reduction. Mix in full revelation at a fixed small weight $w$ with $`wH\lt G/8`$. The forward slack is at least $`wL`$. For a fixed experiment both prices depend uniformly continuously on the two priors, uniformly over experiments by the compact single-atom entropy formulas. Hence with one sufficiently fine grid for the neighborhood, each center's modified experiment costs at most $`t+G/4,f-wL/2`$ on its cell. Use the perturbed channel itself in designing the grid experiments. Only the grid size must be common.

Guess a center publicly from the $N$ entries. No party needs to know whether its cell is correct. Generate the signal word from membership by independent coordinates. Generate a potential report word from input and signal similarly. On requests the ideal law is exactly the desired product by the moment equations. For this ideal experiment let $P$ be the sender's target law for a round. The recipient's proposal $Q$ mixes product proposals over **all empirical joint types** of membership and input, with equal weight once per word. For a proposed type use its implied conditional signal law given input in the first round and potential output law given membership and signal in the second. Complete null rows arbitrarily. Alice knows her input for the first proposal. Bob knows his membership and ideal signal for the second.

For the actual type's proposal, the log ratios summed over sites have means per letter $`A_p,F_p`$ at the actual density and conditional type. Changing density costs $`o(1)`$ by continuity for each fixed menu. The summands are independent across sites under the ideal draws conditional on the word pair. Their absolute values are $`O(1+\ln n)`$, since on a used row the true input pair contributes at least $`1/n`$ times its fixed positive kernel factors to the joint proposal numerator. The type mixture adds at most $`4\ln(n+1)`$ to each log ratio. Thus in a correct cell both ratios lie below the log message counts by a linear margin with probability tending uniformly to one, using caps $`t+G/2,f`$.

Here is a finite alternative to [Li and Anantharam, v2, Lemma 1](https://arxiv.org/pdf/1812.03616v2#page=3), which supplies a Poisson matching bound. On each possible word $y$ publicly draw an independent unit exponential $`E_y`$ and independent uniform label among $M$ messages. Send the label of the minimizer of $`E_y/P(y)`$. Decode by minimizing $`E_z/Q(z)`$ in that label, with fixed fallbacks on nulls. Conditional on winner $y$, the minimum has unit exponential law independent of the winner, which itself has law $P$. At minimum $`t'`$ each other clock has residual unit exponential above $`t'P(z)`$ by memorylessness. With $`d=P(y)/Q(y)`$, conditional also on labels, the integrated error for $`Q(y)\gt0`$ is

```math
\frac{B}{1+B},\qquad B=\sum_{z\ne y:\,\mathrm{label}(z)=\mathrm{label}(y)}(dQ(z)-P(z))_+ .
```

Averaging gives at most $`d/M`$. Zero proposal at the winner can be counted as failure. Use fresh clocks on the second ideal round and a union bound against the actual execution up to first disagreement. This avoids conditioning the target on first-round success. Fixed-length binary labels cost at most the desired nats plus constant framing per round. Thus the worst whole-report overlap is at least $`1/N-o(1)`$ by keeping just a correct guess. There is no additional factor for the second round. This proves strict separation for all fixed $`0\lt\beta\le1/N`$.

I also checked the profile shortcut in (1) of `5096e261a`. In bits, $`H_q(S\mid X)`$ is concave in $q$, zero at the ends and bounded by binary entropy. Its increments over length $`1/m`$ or less have absolute value at most $`h(1/m)`$ by comparison to endpoint increments. Quantizing the interior grid values into $m$ bins bounds reverse spread by $`2/m+4h(1/m)`$ within each of at most $`m^{m-1}`$ cells. A mixture of priors may leave its cell. Its reverse cost dominates the averaged costs by concavity of $`H(U\mid X)-H(U\mid S)`$ for finite signals. The within-cell spread thus gives uniform reverse feasibility for the mixture optimizer with the stated allowance. Separating the forward tests under these reverse caps as above gives a common experiment per cell. A finite prior net and exact moment preservation allow arbitrarily small extra rate slack. The same word construction works with that slack, then closure removes it. Multiply the bit allowance by $`\ln2`$ here.

## Evidence and limits

[Python](j20-check-binary.py) encloses the two derivative thresholds at $`m=1/3,63/65`$ by rational log bounds and checks 15,552 conditional collision bounds on skew and sparse laws. These controls test threshold separation independently of the contact locations. [Lean](j20-check-binary.lean) checks adding the two first-record charges, the collision inequality and revelation slack at trust zero with only `propext`, `Classical.choice` and `Quot.sound`. I replayed both parent Python and Lean files. The archive search for posterior pricing recovered `7175416fc`. The local Poisson matching and pinned Mathlib name searches supplied no ready theorem for both charges after retention. The analytical, entropy and coding steps here are hand proofs. Reproduce with

```sh
p="$PWD/metrics/information-dec20b/j20-check-binary"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```

The missing condition for a price-preserving conversion here is compatibility of the first record across input tests. A menu can succeed on a publicly guessed cell at the prescribed small overlap while a scaled information budget charges the first record across all tests. A wire cap bounds unscaled information by message entropy up to vanishing per-letter framing. Dividing the proposed information caps by overlap changes that comparison. Whether $`w_\beta\le b_\beta`$ always holds remains open in this review. I did not check the separate default-output theorem at `d46d4a402`, the ratio family, efficient execution, learning or priority.
