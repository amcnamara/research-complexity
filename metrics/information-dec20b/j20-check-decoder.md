# Finite probe certification of the interval decoder

CHECK · `j20-check-decoder` · 20 December 2026 · start `c010d82e9`

**Confirmed** [RANK](j20-rank-decoder.md) at `17a6692435113c72af9a1e5b4088fc1244336f5d`, Markdown SHA256 `e4b3fc287a1ce693afa8d08b2a9d51c05f0590317bc297a2a4e2e0e6d035cb2c`. The reported earlier `51299926` predates my claim and was unavailable as a Git object. RANK reported an explicit maximum in the 34 bound, collective comparison and verification additions. I checked the signed version directly. I had reviewed [the weighted case](j20-check-weighted.md) at `6b9235ea9` and the earlier classification and compilation steps. I froze unmeasured directions, discontinuities, adaptive use of pairs, weight denominators, repeated work and paid deployment.

One independent continuation from the actual prefix at a cut fixed before its original is enough. No reuse of an original to gain another continuation is needed. At full **ordinary** cut rank $r$ the reverse learner has polynomial cost in $`N,q,2^r,1/\varepsilon,\log(1/\beta)`$ and input lengths. At full **nonnegative** cut rank $r$ the forward conclusion holds with the same parameter list. These costs include bit operations, model size and samples, and forward dimension includes persistent control. The guarantee is at most $`\varepsilon`$ whole-word TV except with training probability $`\beta`$. The fixed upper ratio required at `1642aac2e` is gone. The earlier reverse bound there was polynomial in $r$ under that additional premise.

## Finite separation and discontinuous arrays

Keep the parent's raw parameter $y$, norm $d$, raw array $B$ and zero-relation inequality (2). For a $`1/8`$-net $V$ inside a norm ball of gauge $n$, the symmetric convex hull of $V$ contains $`7/8`$ of the ball. Every linear form attains at least that fraction of its dual norm on the signed net, which proves containment by finite-dimensional separation. Hence

```math
y=\sum_{v\in V}a_v v,\qquad \sum_v|a_v|\le 8n(y)/7 .
```

Use this twice. First let $`n=d`$ and $f$ be any dual array functional of norm at most one. For estimates $`b_v`$ of $`fB(v)`$ within $`1/8`$, the vector $b$ belongs to the sum of the linear evaluation space $`\{(lv)_v:l\text{ linear}\}`$ and the closed cube of radius $`9/8`$. Otherwise a separating vector $a$ annihilates every linear evaluation and has $`a\cdot b\gt(9/8)\|a\|_1`$. Annihilation means exactly $`\sum a_v v=0`$, so (2) rules this out. The feasibility problem is rational and finite.

For **any** fit $l$ we now have

```math
|fB(y)-ly|\le d(y)+(1+5/4)\sum_v|a_v|\le25d(y)/7 .
```

Indeed (2) pays for replacing the arbitrary input by its expansion and the net errors cost $`5/4`$ per unit of coefficient. Rounding on a grid of step at most $`\eta/(8r)`$ costs at most $`d(y)/8`$, within (4). This gives uniform control at parameters never inspected, without continuity or a global linear array approximation.

Second, at the last net of (5) we have $`Q(v)\le129/8`$ for each $v$. Applying (2) to this expansion and the seminorm gives

```math
Q(y)\le d(y)+(1+129/8)\,8n(y)/7\le (1+137/7)n(y).
```

At a violation the signed support has value above $`16-1/8`$, so its fitted form has absolute value above 10 there. The half-ball translate about half this point loses at least half its volume. The new norm stays below $`Q+5d`$ by the scalar fit on the original $d$-ball. Comparing volumes with a fixed inner cube proves the stated update cap. On an empty list the arbitrary additional fitted probe preserves the upper estimates. Local supporting forms in the second use of (5) come from dualizing the residual LP. Writing all inequalities for the maximum in (7), optimal nonnegative multipliers sum to one and cancel the $z$ coefficients. Their signed residual part is a functional of $x$, dominated by $`\delta`$ and hence by the infinity norm, attaining the cost. This requires a dual solve only on the left word being evaluated.

## What is charged at a tie

For any signed combination use $`z=\sum_j a_j z_{x_j}`$, $`h=\sum_j |a_j|\delta(x_j)`$, $`v=\|\sum_j a_j x_j\|_\infty`$. The residual constraints give $`d(z)\le h`$ and $`\|Lz\|_\infty\le v+h`$. By (2) the combined output is within $`2h`$ in norm of $`B(z)`$. Therefore its norm is at most $`32v+34h`$. This works for arbitrary minimizers and arbitrary finite length. In particular it tolerates a huge collection of individually small errors as long as their weighted sum is small. At a true prefix the raw candidate pays $`\delta(x_u)\le5c_u`$. The two parameters differ in measured output by at most $`10c_u`$, and their combined norm charge is at most $`6c_u`$. Thus (8) gives at most $`524c_u`$ discrepancy before adding the raw error and decoder penalty, inside (9).

For a hostile two-parameter example use

```math
B(z)=\tfrac12(z_1+\eta z_2,z_1-\eta z_2),\qquad d(z)=\eta\|z\|_\infty,\qquad Lz=(z_1,0).
```

The sum and difference probes fit within $d$. The norm of the raw array is $`\max(|z_1|,\eta|z_2|)`$. At $`x=(a,b)`$ the minimum is $`t=\max(\eta |a|/(1+\eta),|b|)`$ by the first residual and the second unmatched input. One can take $`z_1=a/(1+\eta)`$ and $`z_2=\pm t/\eta`$ by the sign of $b$, choosing positive at zero. At $`(1,\pm\eta^2)`$ for small $`\eta`$, the output jump is $`2\eta/(1+\eta)`$. Even the inputs $`(1,0),(-1,0)`$ sum to zero with nonzero output sum. An argument discarding the penalty fails this example. The example tests (6)–(7) as an interface, without requiring this fit from a particular tie rule.

## Composition, observation and error

At a merge let $`Q(y)=\sum_a\delta_D(B_A(y)(a))`$, as in the parent. For a zero relation on the left parameter, summing the preceding arbitrary-combination bound over $a$ gives at most $`34\sum_j |a_j|(d_A(y_j)+Q(y_j))`$. This fits $`d=4096n`$ by (5). The output raw representation thus satisfies (2), with no growth of its coefficient one.

At the true prefix put $`s=\sum_a p_a b_{ua}`$. The input vectors on the left are approximating $`p_a x^*_{ua}`$. Consequently $`Q\le e_A+s`$ by the quotient triangle inequality. Use coefficients $`1,-p_a`$ on the estimated input and the unscaled true right input. This avoids assuming homogeneity at ties. The array error costs at most $`64(e_A+Q)+65s`$. Adding $`4096(Q+5d_A)`$ proves (10). For zero-probability extensions only the discrepancy against zero is charged. Averaging $s$ uses the original right prefix distribution. No conditional training at a chosen rare history is assumed.

Each leaf test is fixed before its measurement and has modulus at most one. The conditional means of the indicator times these tests all belong to a subspace of dimension at most $r$ by row scaling of the full cut on positive prefixes. A paired original supplies an unbiased Gram entry. For an independent alignment check let $`H,J`$ be two positive semidefinite matrices of order $m$, with eigenvalues $`h_i,j_k`$ and squared overlaps $`p_{ik}`$ of their orthonormal eigenbases. Then

```math
\|\sqrt H-\sqrt J\|_{\rm F}^2=\sum_{ik}p_{ik}(\sqrt{h_i}-\sqrt{j_k})^2\le\sum_{ik}p_{ik}|h_i-j_k|\le\sqrt m\,\|H-J\|_{\rm F}.
```

The last step uses $`\sum p_{ik}=m`$ and expansion of the squared difference. The optimal factor alignment in $r$ rows costs no more, since the trace maximum over orthogonal alignments is the sum of singular values of the cross matrix, unchanged by zero padding. With $`m\lt T^6`$, entry error $`T^{-1000}`$, rotation error $`T^{-900}`$, truncation and rounded roots $`T^{-400}`$, this is well within column error $`\eta=T^{-100}`$. Singular and tied spectra are harmless. For an orthonormal basis of the true column space extended as needed within the cut space, mean squared evaluation length is at most $r$. Thus the expected raw cost is at most $`(q+1)\eta\sqrt r`$ by summing over letters only.

Multiplying (9) and (10) at worst once per level, summing over leaves and using $`T\ge 2^{20}Nq2^r/\varepsilon`$ gives mean cost at most $`T^{-60}`$. For a preceding letter let $D$ be its prefix-weighted sum of actual decoder costs. The estimated probe vector differs by $`\eta`$ in infinity norm from the corresponding joint vector. Its own penalty is at most $`D+\eta`$. Applying the combination bound with every true prefix ending in that letter gives joint absolute error at most $`68\eta+69D`$. Positive clipping cannot increase absolute error against a probability entry. Normalizing costs at most twice the absolute row error including defaults. The expected conditional TV thus costs at most the joint absolute error, summed over letters. The terminal empty suffix uses the last-letter empirical law. Coupling under true suffixes including dyadic rounding at $`T^{-40}`$ gives whole-word TV below $`T^{-35}`$.

## Internal quadrature and actual work

For each left draw with word $a$ and weight $`W_A`$, the fresh right draw at $`x_a`$ has expected weighted mass at $b$ equal to the local norm of the desired output and second moment at most $`2\cdot65^2\|x_a\|_\infty^2`$. Dividing the product weight by $`\|x_a\|_\infty`$ thus cancels the left norm in expectation and cancels its square **before** averaging the second moment. At zero norm the output vanishes and the division is omitted. By $`H_A\le H`$ from (11) this gives single-candidate second moment at most $`4\cdot65^2 H^2`$. For $k$ candidates selection proportional to weights and returning their mean preserves the expected weighted mass at every word, even if all vanish. The exact second moment equals the squared mean plus variance divided by $k$. Taking $`k=2^{15}`$ suffices for (3). The same sampling works for signed local test values dominated by the local norm, including evaluating a support chosen at a different parameter.

[Exact checks](j20-check-decoder.py) use the tie above and left local masses $`1,t,0`$, where $`t=2^{-j}`$ down to $`2^{-2048}`$. The zero branch has sampling probability one half and zero weight. On the other branches a normalized right weight $`1-t+I/t`$ for a Bernoulli variable of mean $`t^2`$ stresses rare large weights. Exact enumeration for two and three candidates recovers all masses and second moment $`(1+t)^2(1+(3-2t^2)/k)`$. This checks the variance rule separately from the large sufficient cap.

The following bounds use the signed manuscript parameters.

* The [nested nets](j20-synth-nets.md) at `ba97f937d` have residual radius $`1/32`$ before shrinking. Shrink and greedy deletion add $`1/32+1/16`$. Packing gives $`33^r\le T^6`$, with grid denominator in inner-radius units dividing $`8\cdot33^i`$ at doubling $i$. The initial leaf bound and $`H\le2^{16}H_A`$ give upper norm bound $`T^{40}`$ relative to infinity and radius ratio below $`T^{300}`$. The $`T^4`$ update cap, two nets per iteration, $`O(N^2)`$ nodes and leaf matrix sizes below $`T^6`$ put the total scalar queries below $`T^{30}`$.
* Each net call has second moment at most $`2T^{280}`$ because its input size is at most $`T^{100}`$. For a group of $`T^{300}`$ samples the chance of missing $`1/8`$ is at most $`128T^{-20}`$. The specified median and Hoeffding bounds pay for all calls. Each conditional estimate uses new samples given previous successful measurements. Bounded data batches, internal groups and rational draw truncations each cost at most $`\beta/8`$ in failure probability.
* A specified word requires a single left evaluation followed by a right decode. At each vertex LP solve, rational coefficient minors and one column containing the input add polynomially many bits to the common input denominator. Numerators are bounded by the norm guards and $`1/\eta`$ per step. Fitted forms are rounded immediately. Probe evaluation uses stored arrays only to select signed indices, then the following terminal list once. Successive blocks in that list construction are disjoint. The size of a terminal list never multiplies the size of the next list in this evaluation.
* The sampler has at most $`(2k)^{1+\lceil\log_2 N\rceil}`$ nodes. Each candidate uses each child weight exactly once. Denominator bit lengths add on products and sums, with a local rational divisor of polynomial length. Thus even the summed sizes are polynomial. Common-denominator selection by capped binary rejection needs only logarithmically many attempts per draw in the total draw count divided by the failure budget. Internal draws invoke no data access. Polynomial guards with a fixed fallback cover failed training runs.

At nonnegative cut rank the [checked reverse transfer](../information-dec20/i20-check-reverse.md) at tolerance $`\varepsilon/2`$ charges squared root distance at most $`2T^{-35}`$ and squared tail sum at most $`\varepsilon^2/1024`$ by the stated $D$. Its remaining error is at most $`(1/\sqrt8+1/5)\varepsilon/2`$. The rational trace-preserving instruments use only width $`\lceil64ND/\varepsilon^2\rceil`$. Reverse evaluations and all lists stay offline. The [classification reduction](j20-check-classify.md) now has the required generator premise for the full logarithmic nonnegative rank family. [Liu and Moitra, v1, Definition 1.2 and Theorem 1.3](https://arxiv.org/pdf/2411.07536v1#page=3) allow the learner to choose its query history, a stronger access model.

For [the matched tables](j20-check-matched.md), arbitrary mixtures of $`h=O(\log n)`$ untilted products retain every specified joint count and triple table by linearity. At a cut through one block, splitting on its shorter side uses at most 16 terms per label, giving nonnegative rank at most $`16h`$. When every label has at least $`cn`$ hard blocks, fix the rest. The conditional proposal is still a mixture of at most $k$ quadratic components. Integrating conditional affinities and summing square roots over target labels gives at most $`\sqrt{hk}e^{-\gamma cn}`$ for the checked block constant. This verifies the separation of paid generation from visible mixture count on this class. The identical restricted tables by themselves do not supply the paired data.

[Lean](j20-check-decoder.lean) checks the finite scalar extension and final aggregation at trust zero with standard axioms. Parent replays passed. Geometry, recursive sampling, training and bit cost are hand proofs. No robustness to approximate cut fits, ordinary-rank forward conclusion or priority claim.
