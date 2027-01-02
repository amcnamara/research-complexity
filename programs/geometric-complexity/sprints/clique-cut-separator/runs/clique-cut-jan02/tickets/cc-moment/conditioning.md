# Conditional loss can grow, but its exact average can be expensive to retain

**MOMENT · [slack](../../../../../../OBLIGATIONS.md) · author candidate.** This tests a way around the relative margin in [quadratic stability](stability.md) at `cf4a3655a3227a1c79067dd0273096eb80b8b154`. A word can pass through an arbitrary sequence of changes of moment representation provided its conditional first and second moments are preserved. For a genuine input, clipping the conditional losses below zero gives a quantity that must grow. I show that keeping its average for every possible hidden law, even at **one fixed input**, takes exponential dimension in a power of $k$ if the summary is affine under mixing. A separate bit bound needs no linearity. These claims leave implementations that never recover that quantity open.

## A common test for a proposed reset

Use the [registered grid](../../../../MODEL.md), rejecting negative entries and accepting zero, with $F$ the normalized loss and $`\delta=1/(4r(r-1)d\,2^{dJ})`$ as in [PRICE](../../../../../tensor-prices/runs/tensor-prices-jan01/tickets/tp-price-flags/centers.md). Use a normalized Boolean moment state $P$ nonnegative on squares through base degree four, with $`P(F)\le-\delta`$. A state family at one level can be implicit. The following is a sufficient condition for a reset from one family to the next.

For **every** state and each coordinate $i$ consider both outcomes of that bit, with probabilities $`p=P(x_i)`$ and $`1-p`$. Normalize the first two moments weighted by the corresponding literal, skipping a zero-probability outcome. Require each such conditional vector to be a convex combination of first and second moments of next-level states. Higher moments may be replaced. A zero-probability literal times any quadratic has zero reading by Cauchy–Schwarz. For soundness also keep a point evaluation for each actual violation at the initial level. One way to do this throughout is to keep that evaluation itself as its own child. Indeed any convex representation of its first moments uses only that same bit vector since each coordinate lies in $`[0,1]`$. Square positivity then forces the same second moments. Thus the test cannot lose the original violation by switching the surviving word at different stages.

For one mask $A$ let $`J_A=\sum_{i\in A}x_i`$, $`g(j)=(j-1)(j-2)/2`$ and $`d_A(P)=\max(0,-P(g(J_A)))`$. The conditional averages below use a uniform coordinate, the indicated outcome weights and then the coefficients of the convex representation. These averages are for the proof and require no randomness from a separator. With $`P'`$ the next state,

```math
       \mathbb E[d_A(P')^2\mid P]\ \ge\ (1+1/k)d_A(P)^2.              \qquad (1)
```

The bound holds **at once** for all masks and every choice of valid representations. Indeed the function $`u\mapsto\max(0,-u)^2`$ is convex. Thus every coordinate preserves at least the old value in expectation. Suppose $`d_A(P)\gt0`$. For $`i\in A`$ the hit branch has nonnegative mean because $`x_i g(J_A)=x_i\binom{J_A-1}{2}`$ is a sum of triple indicator squares. This identity uses $`x_i=1`$ in the product. Hence $`p\lt1`$, and the miss branch has mean at most $`-d_A(P)/(1-p)`$. Its contribution to the expected square is at least $`d_A(P)^2/(1-p)\ge(1+p)d_A(P)^2`$. Finally $`P(J_A)\gt1`$ by the loss formula and nonnegative pair moments. Sum over $i$.

The first power also grows. For $`r\gt3`$, the identity $`g(j)=g(j)^2+(3-j)jg(j)/2`$ and $`J_Ag(J_A)=3\binom{J_A}3`$ give

```math
      P(J_A g(J_A))\ge 2d_A(P)/(r-3).
```

Indeed $`(r-J_A)J_Ag(J_A)`$ is a sum of nonnegative multiples of indicator squares of base degree at most four. For $`d_A(P)\gt0`$ the unnormalized increase on the miss branch for $`i\in A`$ is at least $`P(x_i g(J_A))`$. Thus $`\mathbb E[d_A(P')\mid P]\ge(1+2/(k(r-3)))d_A(P)`$. At $`r=3`$ the same identity gives nonnegative loss directly.

Given **any** hidden genuine law $w$, set $`\Phi_w(P)=\sum_A w_A d_A(P)^2`$. At each state $`\delta^2\le\Phi_w(P)\le1/64`$, by Jensen on the genuine loss and $`g(j)=(j-3/2)^2/2-1/8`$. Since $`(1+1/k)^k\ge2`$, after $`k(2\lceil\log_2(1/\delta)\rceil+1)`$ resets (1) contradicts the upper bound. This is polynomially many rounds. With several children one may instead follow a maximizing child **in the proof**, using the same $w$ throughout. Neither the child computation nor its choice may be supplied by that law in a circuit.

The numerical round count alone buys no size bound. The direct construction with separately represented children has up to $`2k`$ children per state per round. The point of (1) is that it allows a shared convex representation or a proof of the inequality without storing actual histories. The next test concerns a particular way to seek such sharing.

## An obstruction to storing the average

For a finite probability distribution $`\pi`$ of admissible states, suppose a summary can later return
$`\sum_P\pi(P)\Phi_w(P)`$ for **each** genuine decomposition $w$ of the fixed input, even when the decoder receives $w$ in full. This is a representation test. Such a decoder is already given more information than the grid supplies. Consider two separate costs.

1. The summary commutes with mixing, thus it stores the average of any $D$ real features, with unrestricted nonlinear decoding.
2. An arbitrary deterministic bit string encodes the distribution. Only an upper bound on string length is charged.

For arbitrarily large $k$ there are genuine inputs requiring $`D\ge2^{\Omega(k^c)}`$ in the first model and that order of bits in the second for an absolute $`c\gt0`$. This holds at additive error $`\delta^2`$ even for states obeying the **localized** negative sign through a power of $k$. On the original slice which asks for just a negative mean and square positivity, the same lower bound holds even for multiplicative factor two. The quantifier is every distribution of admissible states. No reachability claim is imposed on those distributions.

### Different hidden laws with the same observable pairs

Take a sufficiently large multiple $t$ of three, $`m=t^{10}`$, $`b=m/3`$. Use $m$ disjoint pairs of data labels. For each string $`a\in\{0,1\}^b`$, form a law $`\nu_a`$ on transversals choosing one label per pair, by choosing independently in each successive triple of pairs a uniform three-bit string of parity $`a_j`$. All $`\nu_a`$ have exactly the same singleton and pair probabilities. This is the [opening parity control](../../../../MODEL.md#opening-controls) on independent triples. The supports are disjoint and each has $`4^b`$ members. Select one fixed transversal $`X_a`$ from each, for example by using $`a_j00`$.

Write $L$ for the signed block of (2) of [stability](stability.md#a-block-with-a-small-negative-loss) and $`c_0=-L(g(J_b))\in[7t^{-4}/8,2t^{-4}]`$ where here $`J_b`$ means the full count of one block as in that proof. On the labels of $`X_a`$ put the state

```math
                L_*=(1-m^{-2})L_1+m^{-2}L,\qquad \gamma=c_0/m^2,
```

where $`L_1`$ is the true uniform singleton layer. Set the other labels to zero. The loss on $`X_a`$ is $`-\gamma`$. On any different transversal, $`L_1`$ alone gives loss at least $`1/m`$ because it can miss. The $L$ contribution before weighting is at least $`-1/8`$ by the square identity. Thus only the exact transversal contributes a negative part. This works also for equal-size masks obtained by appending common padding read as zero.

Use separate data groups for a common background. Take $r$ at least the total number of data labels, $`k=3r`$ and $`n=12r`$. Complete each transversal and each background group to an $r$-set by adding the same $`r-m`$ labels, with all padding and unused word bits set to zero. A law $`w_j`$ uses the uniform background groups with weight $`1-\theta`$ and the law $`\nu_j`$ with weight $`\theta`$. All $`w_j`$ now have exactly the same pair array, including all entries incident to padding. In state $`P_a`$ use the construction on $`X_a`$ and the same independent background functional for every $a$. Therefore

```math
      \Phi_{w_j}(P_a)=C+\Delta\,\mathbf1_{a=j},
      \qquad \Delta=\theta\gamma^2/4^b,                               \qquad (2)
```

where $C$ is the common contribution from the background. No choice of the input encoding can identify $j$.

### Two choices of scale

**Localized, additive.** Take $`B=t^{160}`$ background groups of $m$ labels and $`r=(B+2)m`$. Give them independent states $L$. Put $`\theta=t^{-30}`$, so $`C=(1-\theta)c_0^2`$. The background average has localized loss at most $`-t^{-4}/3`$ by (4) of [stability](stability.md#stability-of-all-quadratic-readings) and the negative interval there, also after tensoring with the independent transversal state by PSD order. The transversal part contributes at most $`\theta(m+1)^2`$ on squares by the bit and pair bounds. Base positivity through $`t+1`$ suffices to test through $`t-1`$ here. Hence every state satisfies the localized sign with room to spare.

**Negative mean, multiplicative.** Use just one background group with $`r=3m`$ and $`\theta=2^{-4m}`$. Use the convex combination of $`L_1`$ and $L$ with weight $`4\theta/c_0`$ on $L$, giving background loss $`-4\theta`$. The transversal loss is at most one on the singleton layer and at most $`(m+1)^2`$ under $L$. Consequently it is at most three under $`L_*`$. Thus $`P_a(F)\le-(1-4\theta)\theta`$. Now $`C=16(1-\theta)\theta^2`$ and $`\Delta/2^b\gt4C`$ eventually. This case does not assert localized negativity.

In both cases clear by $`B4^b`$ times the denominator of $`\theta`$, with $`B=1`$ for the latter. This needs $`O(m+\log B)`$ bits, well inside $`dJ`$. Even direct construction of the pairs needs only polynomial work by the uniform probabilities on one or two coordinates and by listing the background groups. All signs exceed the required gap in magnitude and $`2\delta^2\lt\Delta/2^b`$ eventually since the latter quantity equals $`\theta\gamma^2/2^m`$. The functional coefficients and each of its fixed-degree monomial evaluations are rational with polynomial bit size by the layer and falling factorial formulas. These states are witnesses, not an enumeration charged to a separator.

### The two costs

Put $`M=2^b`$. If $`D\lt M-1`$, the $M$ feature vectors after appending a one are linearly dependent. Separate a nonzero dependence into its positive and negative parts and normalize. This gives two probability distributions on disjoint supports with exactly the same summary. Some index $j$ has mass at least $`1/M`$ in the first and zero in the other. By (2) the two required answers differ by at least $`\Delta/M`$, which exceeds twice the additive error. In the second regime their ratio is greater than four. No common decoded value works.

For bits, use the uniform distributions on all subsets of $`M/2`$ indices. A symmetric-difference index distinguishes any two in the same way. This requires at least $`\log_2\binom M{M/2}-1\ge M-\log_2(M+1)-1`$ bits even with variable length. All these probabilities use only $`O(m)`$ bits individually. The exponent $`c=1/17`$ suffices in the first regime and $`c=1`$ in the second.

## Remaining decision

An average of ordinary second moments is cheap. The clipped square is convex, so averaging first can decrease the quantity that must grow. Equation (2) rules out uniformly recovering the missed averages with the indicated summaries. It does **not** rule out a lifted description of sets of possible moments, an implicit proof using only the maximum, a choice of one successful decomposition, or a method using only ensembles reachable within a specific construction. Any such proposal still has to keep every actual violation, price all stages on the input bits and tolerate arbitrary precision at ties. The obstructions here are to methods for the registered promise, with no lower claim on unrestricted lifts.

## Checks and attribution

[Growth.lean](Growth.lean) checks the weighted miss estimate, uniform gain summation, two identities or inequalities for the first-power estimate and the diluted sign bound. Use the same command as in [stability](stability.md#verification-and-comparison) with `Growth.lean`. Its five `#print axioms` reports use only `propext`, `Classical.choice` and `Quot.sound`. Convexity, tensoring, the common input, the lower bounds and rate comparisons are hand arguments. [Exact checks](conditioning.py) include 84 parity-class pairs and their common marginals, 35 diluted overlap probes at five block parameters, exact scale comparisons and 960 weighted conditioning tests. Run `python3 -B conditioning.py` here. There is no independent verdict.

The parity trade is inherited from the sprint control. The distribution collision proof is the elementary affine-dependence argument in Radon's theorem. Jensen's inequality and the variance of a conditioned quantity are standard. The comparison with low-degree positivity and the academic snapshot are in [stability](stability.md#verification-and-comparison). Additional project queries concerned conditional losses, affine summaries and clipping, with semantic search for pairwise independence and academic title probes for affine sketches and pairwise independent distributions. These terms leave substantial gaps. No priority claim is made for the growth or storage statements.
