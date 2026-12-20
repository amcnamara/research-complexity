# A paired reply defeats the posterior from all the other inputs

TIMING · `j20-timing-inclusion` · 20 December 2026 · obstruction after [the common base](j20-timing-inclusion-base.md) and [the rate comparison](j20-timing-inclusion-scales.md)

**A proposed extension of the common-base proof fails for a fixed finite channel at the actual worst-pair receiver rates.** Keep Bob's first record and give a sampled site *all the other input letters*. The resulting membership posterior can still be too weak for any one-site response at the paid forward price. This remains true after any sublinear number of membership pins. A single reply bit can serve both possible orientations of a pair, with a strict gain over the proposed extraction.

This is a failure of a proof strategy. The protocol below attains vanishing TV and hence admits wire compression by [`3cdd23283`](../information-dec20/i20-timing-compress.md). It does not refute receiver-to-wire compression with redesigned signals.

## Claim and test

Use the [two-message coordinate model](j20-timing.md#model-and-comparison) with half density, unlimited independent shared coins and independent private tapes. Bob sends first from his fixed-weight request word, Alice replies once from her word and the first record, then Bob alone reports. There is no preliminary header. Charge receiver information with the recipient's input fixed, conditioning on the recipient's tape and public seed, taking separate suprema over recipient values and sender priors. Write $`n=2m`$, with $m$ requests. All displayed prices in this note are **bits per pair**, so divide by two for per-site prices. For odd lengths set aside an arbitrary nonrequest identified by Bob for logarithmic overhead and delete it.

Let $J$ consist of the seed and first word. In the test take membership $`S^n`$ uniform at that weight and generate independent letters $`X_i`$ given membership with conditional priors $`p_0,p_1`$. Let $W$ augment $J$ by any $`o(n)`$ bits sampled from $`S^n,J`$ alone. At an independent uniform site $I$ put

```math
 U=(I,W,X_{-I}),\qquad S=S_I,\qquad X=X_I .
 \qquad (1)
```

The test draws a potential report $Z'$ by a channel $`D_U`$ from $X$, requiring $`\mathbb E[D_U\mid S=1]=K`$ for the prescribed channel $K$ and charging $`2I(X;Z'\mid S,U)`$. Equivalently this is a one-site first experiment with the same posterior law as (1) and an arbitrary continuation. Additional randomness at fixed posterior cannot help by convexity of information in the channel. Folding a more general one-site reply and requested decoder into the potential report can only decrease its charge.

There is a **fixed** channel $K$, a pair of full-support priors and a sequence of protocols with vanishing worst-pair whole-report TV such that

```math
 \limsup_m J_f(2m)/m
 \lt \liminf_m 2I(X;Z'\mid S,U)
 \qquad (2)
```

for every such sequence of augmented records and channels, even with requested row errors tending to zero. Here $`J_f`$ is the full forward receiver cost. The actual reverse information is bounded explicitly below. The usual mixed context [at `7175416fc` (8)](j20-timing-inclusion-posterior.md#prices-after-retaining-overlap) uses true **future memberships**. Replacing those by the remaining inputs would help align tests ordered by degradation, since their first signals would then inherit the order. Inequality (2) blocks this step.

## Letter and cost

A letter contains a bit and an $N$-bit payload. At a requested site the primary bit always reports one on input one. On input zero it is an independent fair bit. Separately, on input one the payload is revealed with probability $`\tau=c/N`$, otherwise a blank. On input zero this field is always blank. Set

```math
 c=\tfrac12\log_2(19)-1 .
```

Take a small positive constant $`\theta`$, put $`\delta=\theta^{3/2}`$ and choose a finite $N$ so large that $`\tau\le\theta^2`$. We will fix these parameters before the length limit.

Write $u,v$ for the fractions of input ones among nonrequests and requests respectively. Put $`x=1-v`$, $`y=1-u`$. Let $h$ denote binary entropy. For a channel reporting one on a zero with probability $z$ and always on a one, write

```math
 G(b,z)=h((1-b)(1-z))-(1-b)h(z),\qquad
 F(z)=G(u,z)+G(v,z),\qquad L=F(1/2)+cv .
```

Here $b$ is the input proportion of ones and the dependence of $F,L$ on $`u,v`$ is implicit. The strictly concave function $L$ has its unique maximum $`L_*`$ at $`u_*=3/5,v_*=9/10`$. Indeed the derivative of $`G(b,1/2)`$ in $b$ is $`1-\tfrac12\log_2((1+b)/(1-b))`$. These two proportions and independent uniform payloads in both populations define the test in (1).

## Bob's first record

Uniformly select $`\lfloor\theta m\rfloor`$ requests and as many nonrequests, and match the two sets by a uniform bijection. Reveal the unordered pairs with no orientation. From the two remaining populations draw disjoint uniform calibration samples of $`\lfloor\delta m\rfloor`$ each. Reveal the sample locations and memberships. Use private randomness and send the literal matching and samples. In addition Bob sends membership bits at $`\lceil\sqrt m\rceil`$ independent public uniform positions, sampled independently of everything else. These select the regime only.

Independently Bob includes a flag at each request with probability $`\tau`$, never off requests. Alice sends the payload at every flagged site whose input is one, with a presence bit at every flag. Bob can report the payload field exactly. The primary procedure ignores these flags, so the two fields have the required independence at every fixed word pair.

The reverse rate is at most

```math
 \theta+2\delta+2h(\tau)
 \qquad (3)
```

in the limit per pair. For uniform membership, conditional on matching and samples, pair orientations are independent fair bits and the remaining unsampled unpaired memberships are uniform balanced. Thus conditional entropy is the number of pairs plus the log central binomial coefficient for those remaining positions. Subtract from the initial entropy to get $`m(\theta+2\delta)+o(m)`$. This maximizes information for that kernel by permutation symmetry and concavity in the prior. The extra public sample costs sublinear entropy, and the flags cost at most $`2mh(\tau)`$ by subadditivity and the marginal bound. The first record is fixed by the protocol's actual randomization, with no promotion of private tapes. In particular (3) prices information, and sending a matching literally may use far more wire bits.

## Alice's primary reply

The public sample gives a uniformly consistent estimate of $`u,v`$. Use the paired procedure when that estimate is in a small closed neighborhood of $`(u_*,v_*)`$ contained in the interior of the square. Otherwise use the ordinary independent primary channel at every site and send its full result. The paired procedure will be valid uniformly on a slightly larger compact neighborhood. Use a branch bit in the reply. At each fixed pair of words the selector is independent of both candidate procedures.

On each pair Alice sends the OR of the two input bits as the primary answer for the requested site. Among **all** unpaired sites with input zero she chooses a uniform subset of a random size $R$ below. She sends a vector reporting zero on that subset and one at every other unpaired position. No knowledge of pair orientations is assumed.

Define, at the true $`x,y`$,

```math
 \begin{aligned}
 g&=\frac{1/2-\theta y}{1-\theta},\qquad w=\frac{x}{x+y},\\[0pt]
 V&=(y-g)^2\theta(1-\theta)x(1-x)
 +x^2y(1-y)(\theta+\theta^2/\delta)+\theta x(1-x)y(1-y),\\[0pt]
 B&=(1-\theta)xg(1-g)(1-w),\qquad
 s=\frac{x/4-V-B}{w^2}.
 \end{aligned}
 \qquad (4)
```

As $`\theta\downarrow0`$, uniformly in this compact neighborhood, $`g\to1/2`$, $`V\to0`$, and $`s\to x/(4w)\gt0`$. Choose $`\theta`$ sufficiently small. Evaluate $`\widehat g,\widehat s`$ by (4) on the **calibration** sample zero fractions $`\widehat x,\widehat y`$. Choose the working neighborhood inside a still larger compact interior rectangle for these evaluations. Use a fixed fallback for estimates outside that rectangle. This event has uniformly vanishing probability on the working neighborhood. With $D$ the total number of unpaired input zeros and $G_0$ a fresh standard normal, take

```math
 R=\mathrm{round}\left(\widehat gD+\sqrt{m\widehat s}\,G_0\right)
 \quad\text{clipped to }[0,D].
 \qquad (5)
```

Only its finite law is needed. All samplers here can be approximated to arbitrarily small uniform TV with finite private coins, with no change in limiting information by choosing the errors sufficiently small at each length. Literal transcript alphabets are finite.

## Why the whole report converges

Conditional on the fixed words, primary zeros are confined to requested zero inputs. Their set is exchangeable there by the permutation symmetry of the sampling and reply, which ignore payloads. Thus it suffices to prove TV convergence of their count to $`\mathrm{Bin}(mx,1/2)`$. The following argument works along any sequence of types converging inside the working neighborhood, giving uniformity by compactness. In centering expressions use the actual moving $`x,y`$, and in limiting variances use their limits. Integer rounding in group sizes changes centers by bounded amounts.

Write $P,Q$ for the numbers of zero inputs among paired requests and paired nonrequests, $T$ for the count among sampled nonrequests in the calibration group, and $A$ for the number of pairs with both bits zero. Center $`P,Q,T`$ at $`m\theta x,m\theta y,m\delta y`$, dividing by $`\sqrt m`$ to give $`P',Q',T'`$. Their joint limit is centered normal with $`P'`$ independent of the others and

```math
 \begin{aligned}
 \mathrm{Var}(P')&=\theta(1-\theta)x(1-x),\\[0pt]
 \mathrm{Var}(Q')&=\theta(1-\theta)y(1-y),\qquad
 \mathrm{Var}(T')=\delta(1-\delta)y(1-y),\\[0pt]
 \mathrm{Cov}(Q',T')&=-\theta\delta y(1-y).
 \end{aligned}
```

Indeed these are uniform counts without replacement from the two populations. After drawing $Q$, draw $T$ from the remaining population. Its conditional mean has centered linear coefficient $`-\delta/(1-\theta)`$ on $`Q'`$, with asymptotically independent normal residual. Conditional on $`P,Q`$, the matching count $A$ is hypergeometric with mean $`PQ/\lfloor m\theta\rfloor`$. Subtracting this mean and dividing by $`\sqrt m`$ gives an asymptotically independent centered normal of variance $`\theta x(1-x)y(1-y)`$.

Let $`D_1=mx-P`$ be the number of unpaired requested zeros. The predicted total count before the random perturbation has fluctuation

```math
 \frac{A+\widehat g D_1-mx/2}{\sqrt m}
 =(y-g)P'+x(Q'-\theta T'/\delta)
 +\frac{A-PQ/\lfloor m\theta\rfloor}{\sqrt m}+o_P(1).
 \qquad (6)
```

Here the mean cancels by $`\theta y+(1-\theta)g=1/2`$. The variance of the limiting sum is $V$ in (4). In particular the negative covariance from disjoint samples contributes a **positive** cross term. Clipping in (5) is negligible. Since $`D_1/D\to w`$ in probability, the centered and scaled $`A+R D_1/D`$ has limiting normal variance $`V+w^2s`$.

Finally the count contributed by the uniform subset of size $R$ is conditionally hypergeometric with mean $`R D_1/D`$ and variance divided by $m$ tending to $B$. This last sampling supplies local smoothing. To spell out the limit used here, for population $N'$ with marked proportion $p$ and sampling fraction $b$ in compact interior ranges, the hypergeometric mass at $k$ is

```math
 \frac{\binom{N'p}{k}\binom{N'(1-p)}{N'b-k}}{\binom{N'}{N'b}} .
```

On any fixed multiples of $`\sqrt{N'}`$ about its mean, Stirling's formula and a second order Taylor expansion give the centered normal density at that integer with variance $`N'p(1-p)b(1-b)`$, times $`1+o(1)`$ uniformly. Indeed the linear entropy terms cancel, the quadratic term in the natural log is $`-(k-N'pb)^2/(2N'p(1-p)b(1-b))`$, the third derivatives are bounded on compact interiors and the square-root prefactors give the normalizing constant. Exact variance and Chebyshev bound the tails uniformly. Compare [Lahiri, Chatterjee and Maiti, v1, Lemma 3.1](https://arxiv.org/pdf/math/0602276v1#page=7) for a local estimate. These bounds justify also the preceding conditional normal limits by conditioning on typical parameter values.

For the last hypergeometric draw, add an independent uniform jitter in half a lattice step on each side and scale by $`\sqrt m`$ after centering. In integrated absolute density difference, its conditional residual tends uniformly on typical parameters to the centered normal of variance $B$, by the local estimate and tails. After averaging this leaves convolution of the random center with that fixed normal. The density converges pointwise by weak convergence of the centers, hence in integrated absolute difference since the densities and the limit have mass one. The variance is $`V+w^2s+B=x/4`$ by (4). The jittered target binomial has the same density limit by the binomial Stirling estimate. Jitter and common rescaling preserve TV exactly on integer laws. This proves the required whole-report statement. Merely matching the mean in (6) would not justify it.

## Forward charge

At fixed membership and any prior on input words the price is the information about Alice's word in the reply given the first record. Conditional on that record Bob's residual tape has no influence on the reply. We can give Bob the type $`u,v`$ and branch index at logarithmic cost. The payload field adds at most $`m(cv+\tau)`$ bits on average within type, by counting presence bits and the lengths of sent payloads. The flags are independent of type and regime selection.

On the paired branch the primary price per pair is at most

```math
 \theta h(xy)+(1-\theta)F(1-g)+o(1).
 \qquad (7)
```

Indeed bound the reply entropy given the first record by describing counts and the three patterns, on pairs, unpaired requests and unpaired nonrequests. These sets are known at Bob. Their respective zero fractions converge in probability to $`xy,xg,yg`$, by the same sampling estimates. Entropy is at most the expected log sizes of the three type classes plus logarithmic overhead. Subtract at least the expected $`\log_2\binom D R`$ from the reply entropy because conditional on the input and the first record, even given $R$, the subset is uniform. Its normalized contribution tends to $`(1-\theta)(x+y)h(g)`$. This proves (7). The estimates are uniform over fixed words on the working neighborhood, hence also any input prior after conditioning on type. The selector uses independent sampling given the words. The fallback branch of independent primary responses costs at most $`F(1/2)+o(1)`$ by the same entropy argument or conditional subadditivity. Outside the validity neighborhood the bounded normalized reply size controls the vanishing probability of selecting the wrong regime.

Evaluate $F$ and its derivative at the maximizing pair $`u_*,v_*`$ from now on unless specified. Put

```math
 k=-F'(1/2)=4/5+\tfrac1{10}\log_2(19),\qquad
 d_{\rm pair}=h(1/25)+k(u_*-1/2)-F(1/2).
```

By compactness, strict maximality of $`L_*`$ and the uniform Taylor expansion of (7) near that point,

```math
 \limsup_m J_f(2m)/m
 \le L_*+\theta d_{\rm pair}+o(\theta).
 \qquad (8)
```

For detail, $`1-g=1/2+\theta(u-1/2)/(1-\theta)`$. On any sequence approaching the maximizing value as $`\theta\to0`$ the types must tend to $`u_*,v_*`$, where the paired regime is chosen with probability tending to one in the block limit. Elsewhere the limiting leading term is strictly smaller on compact sets away from that point. The payload presence overhead $`\tau`$ is $`o(\theta)`$. Here and below remainders in $`\theta`$ are taken **after** the block limit for each fixed channel.

## What the sampled posterior sees

At the test prior the posterior in (1), as a probability law on $`[0,1]`$, can be used as follows for any bounded Lipschitz function. Up to an expectation error $`O(\delta+\tau)+o_m(1)`$ times the norm and Lipschitz constant, it is the mixture of

* a constant fair posterior with weight $`1-\theta`$,
* the posterior from seeing the partner input bit with weight $`\theta`$. Its probability of a one in the partner is $`u_*`$ given a request and $`v_*`$ given a nonrequest.

To verify this, first ignore arbitrary extra pins. Conditional on Bob's record, pair orientations not fixed by a sample or flag are independent fair bits. Each pair contains exactly one possible flagged site, so absence of both flags has orientation-independent likelihood. The exposed pair fraction is $`O(\tau)+o_m(1)`$ in expectation. A partner's payload has no orientation information. Among unpaired positions the calibration samples, flags and public samples fix in expectation at most $`O((\delta+\tau)m)+o(m)`$ memberships. The remaining unknown unpaired memberships are uniform at a fixed count independent of the unresolved orientations, since all compatible choices have equal likelihood. Their common unconditioned fraction differs from half by $`O(\delta+\tau)+o_m(1)`$ in weighted mean.

Here is why the other inputs and any sublinear pin record cannot further change this description substantially. Given the first record take blocks consisting of each pair together and each unpaired position separately. Their membership total correlation is at most $`\log_2(2m+1)`$, by the binomial mode bound on the uniform count portion. Adjoining all inputs locally to these blocks leaves that total correlation unchanged since the input channel is product. If $E$ is the extra pin record, then

```math
 \sum_D I(S_D;X_{-D},E\mid J,X_D)
 \le \log_2(2m+1)+H(E).
 \qquad (9)
```

Here the sum uses the blocks $D$ determined by $J$, understood conditionally at each record before averaging, with entropies of the pin record bounded by its length. Indeed subtract at least $`H(S^n\mid X^n,J,E)`$ from the sum of $`H(S_D\mid J,X_D)`$. Without the pins this difference is the total correlation of the joint blocks minus that of the input blocks, and adding pins can cost at most their entropy.

For $`i\in D`$ remove the local input $`X_i`$ from the conditioning in the corresponding information, retaining the partner if present. This increases the bound by at most a fixed factor. Given the block memberships, $`X_i`$ is a fresh channel draw independent of the rest. Its two rows have common mass $`1-|u_*-v_*|=0.7`$, including the identical independent payload. It is therefore a postprocessing of the membership bit erased with that probability. The chain rule gives at least $0.7$ times the information before this draw remaining after the draw, just as in [`ad90c5c00` (2)](j20-timing-inclusion-scales.md#what-the-two-input-rows-predict-about-price). By data processing to $`S_i`$, Pinsker and averaging, (9) now gives $`o_m(1)`$ mean absolute change of the posterior at a sampled site. There are at most two sites per block. This proves the stated posterior description.

## Lower bound for every potential response

The report must reveal uniform payload information at least $`cv_*`$ per pair from requested ones. To see this, split the input information into the bit term and the payload term given the bit. In the latter retain just requested ones, then drop the signal from the conditioning by convexity in the channel since the payload is independent of the signal given the bit and membership. For the bit term retain just the primary answer, averaging over the independent payload. Allowing row errors tending to zero does not change the limiting lower bounds. Formally take a subsequential limit of the joint law of the posterior and potential channel on their compact product. The input and output alphabets are fixed in the block limit, so all prices are continuous and requested row equalities hold exactly in that limit.

On every signal of positive posterior the primary answer on input one must now be one almost surely. Write $z$ for the conditional probability of reporting one on zero. When the posterior is zero, ignoring any primary price there gives the same lower bound as choosing $`z=1`$. The requested average of $z$ must be $`1/2`$. At posterior $q$ the expression

```math
 \phi(q)=\min_{0\le z\le1}
 2\big[q G(v_*,z)+(1-q)G(u_*,z)+q k z\big]
```

is bounded and Lipschitz, being a minimum of affine functions with uniformly bounded slopes. It vanishes at zero. The primary information per pair is at least $`\mathbb E\phi(q)-k/2`$. At $`q=1/2`$ the minimizing $z$ equals $`1/2`$ by convexity and the definition of $k$. On the paired component its expected value is

```math
 B_*=\sum_{(a,b)\in\{(2/5,1/10),(3/5,9/10)\}}
 \min_{0\le z\le1}
 \big[a G(v_*,z)+b G(u_*,z)+a k z\big].
 \qquad (10)
```

The coefficients are the respective partner probabilities on request and nonrequest. Thus

```math
 \liminf_m 2I(X;Z'\mid S,U)\ge
 L_*+\theta\big[B_*-k/2-F(1/2)\big]-O(\delta+\tau).
 \qquad (11)
```

The [rational certificate](j20-timing-inclusion-pairs.py) gives

```math
 B_*-h(1/25)-k u_*\ \gt\ 0.031 .
 \qquad (12)
```

For reproducibility, minorize the two convex objectives by their tangent lines at $`538/10000`$ and $`8612/10000`$, respectively, and minimize each line at its cheaper endpoint. Use $`\partial_zG(b,z)=-(1-b)\log_2((1-(1-z)(1-b))/((1-b)z))`$. For a positive rational argument $r$, bounding $`r^{8192}`$ between successive powers of two gives certified log endpoints. The resulting lower margin is at least $`32414179/1024000000`$. Equations (8) and (11) now imply (2) for all sufficiently small fixed $`\theta\gt0`$ and the specified finite $N$. No entropy limit in a growing payload alphabet is taken inside a protocol.

## Consequence at fixed overlap

The same issue cannot be removed by first mixing this protocol with public failure and then [retaining the two outer posterior tails](j20-timing-inclusion-base.md#selecting-the-two-tails) at the required fixed mass $`\beta`$. On a public inactive branch use constant messages and output. Both normalized receiver budgets are unchanged after division by $`\beta`$ and the worst-pair overlap is at least $`\beta-o(1)`$. On this branch the posterior tends to the point mass at one half even after sublinear pins, by (9) with singleton blocks. In any subsequential limit the combined posterior law is $`\beta\mu+(1-\beta)\delta_{1/2}`$ for the active law $`\mu`$. Any retained sublaw of mass $`\beta`$ with mean one half, after normalization, is below $`\mu`$ in convex order. Indeed subtract a supporting line at one half from any piecewise linear convex function. The remaining function is nonnegative and the inactive atom contributes zero. In particular the concave $`\phi`$ used in (11) has expectation at least its active value. The gap persists.

This obstruction uses the real protocol and the worst-input charge. The failure is specific to the proposed signal (1) and its garblings, even with arbitrary one-site continuations. Other mixed contexts, collective replies, and redesigning the first word remain available. In particular this supplies no counterexample to the full inclusion and leaves its validity open.

## Checks

[Python](j20-timing-inclusion-pairs.py) certifies (12), checks 75 conditional subset laws and samples 120,000 count trials at each of two lengths with and without the variance correction. The latter is a numerical diagnostic at $`\theta=0.01`$, separate from the small-parameter existence proof. [Lean](j20-timing-inclusion-pairs.lean) checks the covariance algebra in (6), the variance adjustment, mean and final gap arithmetic. The four declarations report only `propext`, `Classical.choice` and `Quot.sound` at trust zero. The protocol, asymptotic probability, posterior and entropy arguments are handwritten. Priority and independent review remain open.

```sh
p="$PWD/metrics/information-dec20b/j20-timing-inclusion-pairs"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```
