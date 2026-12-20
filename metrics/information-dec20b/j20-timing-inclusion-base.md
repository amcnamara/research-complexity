# A common first signal from separately accepted experiments

TIMING · `j20-timing-inclusion` · 20 December 2026 · after [the independent comparison](j20-timing-inclusion-posterior.md) and [low-overlap coding](j20-timing-inclusion-small.md)

**The scaled receiver budgets must buy a common signal for every independent test, plus enough for a refinement for any one correlated test.** This condition is independent of the target overlap. The same first signal works even when success in the original protocol is almost disjoint between tests. The proof selects two tails of one common posterior distribution. Conditional dependence among membership bits pays for the remaining refinement.

## Claim

Keep [the same two-message model](j20-timing-inclusion-posterior.md#the-two-rates-and-the-deficit). Bob sends one word from a membership word of prescribed weight $`l_n`$ with $`l_n/n\to\rho\in(0,1)`$. Alice sends one reply from her word and Bob's message. Bob reports independent outputs of a fixed finite channel $K$ on the requested letters, with dummies elsewhere. There is unlimited independent shared randomness and each party has a private tape. The required limiting inferior overlap $`0\lt\beta\le1`$ is one minus worst-pair whole-report TV after averaging coins. Suppose $`(\beta r,\beta f)\in\mathcal R_\beta`$. These are upper rates per site on information received, reverse then forward, conditioning on receiver input, own tape and seed and taking suprema over that input and priors on the other word.

For $`S\sim\mathrm{Bernoulli}(\rho)`$, let $`p=(p_0,p_1)`$ specify the input laws given membership. Use $X$ for the input. A signal $T$ is drawn from $S$ alone. A potential report $Z'$ is drawn from $`X,T`$ using a channel $`D_T`$. Impose

```math
 \mathbb E[D_T\mid S=1]=K,\qquad F_p(T,D)=I(X;Z'\mid S,T)\le f .
 \qquad (1)
```

The equality is on every row including unused ones. Write $`A(T)=I(S;T)`$ and $`A_p(T)=I(S;T\mid X)`$.

There is **one** signal $U$ with $`A(U)\le r`$ having both properties below.

1. For every $`p=(\pi,\pi)`$ there is a solution to (1) with $`T=U`$.
2. For every $p$ there is a refinement $`T=(U,L_p)`$ drawn from $S$ and a solution to (1) with

```math
 A(U)+I(S;L_p\mid X,U)
 = I(X;U)+A_p(T)\le r .
 \qquad (2)
```

The refinement may depend on $p$. In particular, [the side charge](j20-timing-inclusion-small.md#the-same-first-record-has-a-price-in-every-correlated-test) of `610e7599e` can use $`I(X;U)`$ for this **same** independent-test signal across all priors. This implies its Pinsker bound by the same binary divergence calculation. The independent continuations can also be made common by minimax as explained below.

## One record before selection

Fix a finite family of full-support tests $p$. Use first record $J$ consisting of seed and Bob's message, with membership $`S^n`$ uniform on words of weight $`l_n`$. In trial $p$ draw $`X^n`$ by the product of the specified conditional laws and run the protocol with reply $M$ and report $`Z^n`$. Let $`E_p`$ indicate retention of the pointwise overlap with the ideal report, thinned to the same acceptance probability $`\beta_n\to\beta`$ at every word pair as in [the selected information bounds](j20-timing-inclusion-posterior.md#prices-after-retaining-overlap) of `7175416fc`. Write $`d=\log_2(1/\beta_n)`$. Use finite records by the finite reduction cited there.

Define a master law $P$ of $`S^n,J`$ and all flags by drawing the flags independently given $`S^n,J`$ from their trial conditional probabilities. In trial $p$, keep the actual flag $`E_p`$ and draw **only the others** by this rule with fresh independent randomness. Its marginal on this whole record is exactly $P$. Let $`Q_p`$ denote the trial law conditioned on $`E_p=1`$. Under $`Q_p`$ the words keep their original law. Divergence to the trial before retention is at most $d$. The selected words and report have divergence at most $`d+\log_2(n+1)`$ to the iid target with membership probability $`a=l_n/n`$.

Append fixed membership pins to the master record as follows. In an independent trial before retention, $`(X^n,M)`$ and membership are independent given $J$ and the **other** flags. Under $`Q_p`$ their conditional information is therefore at most $d$. While an independent trial has a site with conditional information above $`n^{-1/2}`$ about $`(X^n,M)`$ given the current record, append that membership bit for all trials. Conditioning on the trial's own flag is redundant under $`Q_p`$. Every pin decreases the sum of these block informations by more than $`n^{-1/2}`$ by the chain rule. Thus there are $`O(\sqrt n)`$ pins for the fixed family. Let $W$ consist of $J$, all flags and the pins.

For any law $H$ define $`T_H(W)=\sum_i H_H(S_i\mid W)-H_H(S^n\mid W)`$, using the subscript to indicate the law. Sample an independent uniform site $I$ and write $`B=(I,W)`$. Let $m$ be the law under $P$ of $`q=P(S_I=1\mid B)`$ and $`m_p`$ its law under $`Q_p`$. Since $W$ includes every flag, the posterior at a given $B$ is unchanged by conditioning on the trial flag. Moreover every law has mean $a$ by the fixed weight. Thus

```math
 \beta_n m_p\le m,\qquad
 \beta_n T_{Q_p}(W)\le T_P(W),\qquad
 n A(m)+T_P(W)\le n\beta r+o(n).
 \qquad (3)
```

Here $`A(m)=h(a)-\int h(q)\,dm`$ for binary entropy $h$. The middle bound averages the nonnegative total correlation at each record. For the last, the left side is $`I_P(S^n;W)`$ plus the initial total correlation at most $`\log_2(n+1)`$. The flags and pins cost sublinear entropy. The original information is bounded by the reverse price by the order of moves.

## Separate refinements

In trial $p$ use $`Q_p`$ and suppress site subscripts. For a correlated test set $`B'=(B,X_{\lt I},S_{\gt I})`$, $`V=M`$. For an independent test use $`B'=B`$, $`V=(X_{\lt I},M)`$. In either case

```math
 \begin{aligned}
 I(X;B'\mid S)+I(S;V\mid X,B')+I(X;Z\mid S,B',V)&=o(1),\\[0pt]
 I(X;V\mid S,B')&\le f+o(1),\\[0pt]
 I(S;B'\mid X,B)&\le T_{Q_p}(W)/n+o(1).
 \end{aligned}
 \qquad (4)
```

These are [(6), (8), (10) and the independent pin argument](j20-timing-inclusion-posterior.md#prices-after-retaining-overlap) at `7175416fc`. To check the use of those inequalities, **omit** $`E_p`$ from $W$ in the trial before conditioning. Everything added to $J$ then depends only on membership and $J$ with fresh coins. This preserves the product input given membership and first record, the reply kernel and the decoder kernel. Appending the true flag costs at most one bit in the forward chain, giving $`\beta_n I_{Q_p}(X^n;M\mid S^n,W)\le n\beta f+o(n)`$. Under the selected law the omitted flag is constant. The independent case has the required marginal pin bounds simultaneously, and its last line in (4) is zero. No strategy table is given to the other player.

Project to the law obtained by drawing $`S,X`$ with their original one-site law, then $`B'\mid S`$, $`V\mid X,B'`$, $`Z\mid S,B',V`$ from the selected conditional laws. The first line of (4) is precisely the divergence cost, giving TV $`o(1)`$. The other two prices change by $`o(1)`$ by conditional entropy continuity on the fixed input and membership alphabets. The projection preserves the marginal on $`S,B,B'`$. Compose the reply with the requested decoder to give a potential report channel at $`B'`$, completing null kernels arbitrarily. Its forward price can only decrease. The sampled input, membership and report tend in TV to the one-letter target by the iid divergence bound. Full support thus gives the requested channel equality on all rows up to $`o(1)`$.

## Selecting the two tails

For any finite measure $m$ here of mass one and mean $a$, among all laws $v$ of mean $a$ with $`\beta_n v\le m`$ there is a **greatest** in convex order. For $`\beta_n=1`$ use $m$. Otherwise slide an interval of length $`1-\beta_n`$ along the quantile axis of $m$. Its mean varies continuously from at most $a$ to at least $a$. Delete such an interval of mean $a$ and renormalize the two remaining tails to get $`\widehat m`$. Split atoms when needed.

For each convex piecewise linear function take its secant through the endpoints in value space of the deleted part. The function minus the line is nonpositive inside and nonnegative outside. If the endpoints coincide use a supporting line there. The signed difference $`\widehat m-v`$ has the same weak signs away from the endpoints, and its integral against the line is zero by mass and mean. This proves the order, sufficient for all convex functions by interpolation on the finite support. Also,

```math
 \beta_n A(\widehat m)\le A(m)
 \qquad (5)
```

by integrating the nonnegative divergence of the Bernoulli posterior from the Bernoulli prior.

In particular a signal $U$ with posterior distributed as $`\widehat m`$ can simulate each selected $B$ by postprocessing. This is the finite martingale coupling criterion, compare [Leskelä and Vihola, v1, Theorem 3](https://arxiv.org/pdf/1404.0999v1#page=2). For detail, with support values $`x_i`$ of $`\widehat m`$ and $`y_j`$ of $`m_p`$, seek a transport having mean $`y_j`$ in column $j$. Infeasibility gives by linear separation coefficients satisfying $`a_i+b_j+c_j x_i\ge0`$ for all pairs but

```math
 \sum_i \widehat m_i a_i+\sum_j (m_p)_j(b_j+c_j y_j)\lt0 .
```

The convex function $`\max_j(-b_j-c_j x)`$ would have strictly smaller expectation under $`\widehat m`$, impossible. Given $U$ draw the column by this transport, then draw the original $B$ given its posterior value. Since the posterior is sufficient for binary membership, the required $`S,B`$ law results.

Given $`S,U`$, generate $B$ by that postprocessing, then $`B'`$ conditionally on $`S,B`$ as in the projected law, independently of $U$ there. Take $`L_p=B'`$ which includes $B$. Then

```math
 I(S;B'\mid X,U)=I(S;B'\mid X,B,U)\le I(S;B'\mid X,B).
```

The equality uses the postprocessing and the inequality follows by dropping $U$ in the positive entropy and keeping the noise entropy unchanged. The forward price and requested average are unchanged since $X$ is generated from $S$ alone. For independent tests average out $B$ given $U$ to obtain the channel at $U$ directly. Its cost cannot increase by convexity in the channel. Combining (3)–(5) gives (2) with $`o(1)`$ slack for every test **at once**.

## Limits and wire consequence

Use as base signal the posterior itself. A refinement can be represented by a joint law of that posterior, the refined posterior and the potential channel. The conditional mean of the refined posterior given the base must equal the base value. Conversely this martingale condition realizes the experiment by first sampling the tuple and then membership given its refined posterior, or equivalently disintegrating given membership. For an independent test require equality of the two posterior values, averaging any residual random channels at a fixed base value. The martingale constraint is closed by testing against continuous functions of the base. The prices are continuous integrals, including the difference of the two averaged posterior entropies of membership given the input in (2). Thus compactness on these compact spaces proves the claim for any finite family, and approximation by full-support tests extends it to the boundary. The sets of admissible base laws are compact by projection, so finite intersection gives one base for all tests.

For the independent tests the response may be common. At the fixed base law consider all joint laws with a random channel satisfying the equality of (1). The admissible set is compact and convex. Each forward price is linear on that set and concave in the input prior. A separating nonnegative combination of finitely many infeasible forward bounds would give an infeasible mixture prior, as in [the common minimax proof](j20-timing-inclusion-posterior.md#common-coding-and-minimax). Average the resulting random channel at each base value. For any fixed finite set of correlated tests and any positive rate slack, finite supports suffice preserving all channel equalities exactly. Keep the entropy and channel moments and forward prices on a finite net for independent priors. First preserve conditional moments for each refinement at fixed base, including the martingale mean. Then preserve their averages, the base mean and base costs by finite convex combination reduction on the compact set of possible tuples of conditional measures. Uniform continuity controls the net error.

Consequently **all independent priors plus one correlated prior can be served at once at vanishing error** in the following precise sense. Restrict the pairs to empirical conditional laws approaching that union. Use any fixed slack and the finite approximation just described for the chosen correlated prior. Bob transmits both the base and this refinement with independent shared clocks. The base uses the marginal proposal at cost $`A(U)`$. Alice decodes the refinement only on the correlated branch with the product proposal given $`X,U`$ at the chosen test. Its mean log ratio per site there is the increment in (2). Bob knows the true signals. Include a public random sample of $`\lceil\sqrt n\rceil`$ membership bits in his word. Alice estimates the empirical pair from it and her word, chooses the closer of the two sets and declares her branch in one reply bit. Membership density is interior, so the empirical estimate is uniformly consistent. Use fresh clocks independent of this sample. Alice sends the potential report using only the base on the independent branch and both signals on the correlated one. Bob proposes the product given membership and the relevant signals, with a finite word mixture for the independent net.

Smooth proposals slightly for bounded log ratios. At fixed slack, continuity preserves the rate bounds in neighborhoods of the designated sets. The [shared clock argument](j20-timing-inclusion-posterior.md#common-coding-and-minimax) gives vanishing error there by concentration at each fixed pair. The ideal report is exactly right on either branch because the selector is independent of the clocks and both requested channel equalities hold on every row. Every label and sample is counted on every path. For any prescribed vanishing neighborhood radius decrease the slack sufficiently slowly. This is a restriction of the test family only. Serving several correlated tests can require a way to share the **bits** for their different refinements. Equations (1)–(2) do not yet give that sharing or settle general receiver-to-wire inclusion.

## Two-test check

For [the channel at half overlap](j20-timing.md#consequences-for-the-wire-comparison) used at `e98782f44` take half density, short length $`m=100000`$, long length $`N=101800\cdot8192`$ and long reveal probability $`t=1/8192`$. Fix $`f=51004`$. Use uniform payloads with short probabilities $`a,g`$ on requests and nonrequests. For a solution to (1), mark the signal values of positive request posterior. On them every short row must be reported perfectly by the average equality, hence almost surely. On requested long rows convexity gives at least $`tN`$ bits on average within the long class. If the nonrequest mark probability is $d$, conditioning on the class in the input information gives $`2f\ge ma+Nt(1-a)+mgd`$.

Thus the base from the independent all-short test has $`d\le d_0=0.02008`$. At $`(a,g)=(0.001,1/3)`$ the refinement has $`d\le d_1=0.006294`$. Write $`P_{a,g}(d)`$ for the conditional membership information of a mark with these class probabilities, no misses and nonrequest probability $d$. Increasing $d$ is postprocessing. Applying data processing to **both** terms on the right in (2) gives

```math
 r\ge P_{1,1}(d_0)-P_{a,g}(d_0)+P_{a,g}(d_1)\gt0.96126962 .
```

Indeed the first difference is the information between input and the degraded base mark. The numerical bound uses [the earlier log calculation](j20-timing.md) and the same two probabilities. This recovers the two-test obstruction without a chain of latent input indicators.

[Python](j20-timing-inclusion-base.py) enumerates vertices and compares all convex-order knots in 1,974 rational tests, checks 96 exact flag probabilities and evaluates the mark prices numerically. [Lean](j20-timing-inclusion-base.lean) checks affine cancellation, price addition and the entropy subtraction step at trust zero. The selection, compactness and coding arguments are handwritten. Priority and independent checking remain open.

```sh
p="$PWD/metrics/information-dec20b/j20-timing-inclusion-base"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```
