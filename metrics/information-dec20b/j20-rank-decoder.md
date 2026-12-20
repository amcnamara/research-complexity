# Learning with one paired continuation by nonlinear interval decoding

RANK · `j20-rank` · 20 December 2026 · [weighted expansion](j20-rank-weighted.md) `1642aac2e` · [paired tree](../information-dec20/i20-rank-oneshot-flow.md) `3bbce4d6a` · [classification](j20-rank-classify.md) `5a28dbc8c`

## Claim and observation model

Let $P$ be an unknown distribution on $N$ letters with alphabet sizes at most $q$. Assume ordinary rank at most $r$ for the entire prefix by entire suffix probability matrix at every cut. Each independent original word permits one additional independent suffix drawn conditionally on the realized prefix at a cut chosen before drawing this word. New cuts can depend on previous training. There is no chosen history, extra visit to a selected address, continuation from a repeat, probability query, given basis, fidelity bound or lower bound on positive probabilities.

The following bounds hold for rational $`0\lt\varepsilon,\beta\lt1/2`$.

* An evaluable reverse sampler to whole-word TV $`\varepsilon`$ with failure probability at most $`\beta`$ can be learned in samples, bit work, description length and evaluation time polynomial in $`N,q,2^r,1/\varepsilon,\log(1/\beta)`$ and input lengths.
* If the ranks are **nonnegative** ranks at most $r$, the same resources suffice to learn rational forward quantum instruments with polynomial paid dimension and the same guarantee. Instruments may depend on position and horizon. Every persistent label counts. The reverse sampler is used offline.
* In particular these conclusions are polynomial at logarithmic rank of the indicated kind. By the [classification implication](j20-rank-classify.md), at logarithmic nonnegative rank the same access with one unknown Boolean label per original also suffices to predict the label given an independent continuation at the designated cut to arbitrary additive Bayes error.

The rank-only statement removes the upper ratio assumption of the weighted expansion at the price of exponential dependence on **ordinary** rank already in the reverse learner. We learn a nonlinear decoder of a list of test means. The decoder returns a row on a whole interval. Its errors are bounded at actual prefixes and averaged only after composition. The core auxiliary bound concerns arbitrary linear relations among inputs, including ones with arbitrarily many terms. A two-input triangle estimate alone would not justify the argument.

## Arrays and the decoder guarantee

For an interval $S$ and a list $g$ of $m$ terminal tests on the word after it, each of modulus at most one, the target row at a positive prefix $u$ just before $S$ is
```math
F_u(s)=P(s\mid u)\mathbb E[g(Y)\mid us].
```
Set missing entries to zero. An array $f$ of such rows of numbers indexed by $s$ has norm $`\|f\|=\sum_s\|f(s)\|_\infty`$. Thus $`\|F_u\|\le1`$. A probe $`\Lambda`$ picks one signed coordinate at each $s$ and sums over $s$. It corresponds to an observable test of the full continuation, by applying that choice to $`g(Y)`$. Its true conditional mean is $`\Lambda F_u`$. Write $`x_u`$ for the vector of such means on a returned list.

The trained decoder returns a function $G$ of a vector $x$ on this list, together with a norm $`\delta`$ on the vector space of inputs. It satisfies
```math
\begin{aligned}
\delta(x)&\le\|x\|_\infty\le\|G(x)\|+6\delta(x),\\[0pt]
\left\|\sum_j a_j G(x_j)\right\|
&\le 64\left(\left\|\sum_j a_j x_j\right\|_\infty+
                   \sum_j |a_j|\delta(x_j)\right).
\end{aligned}
\qquad (1)
```
The second inequality holds for all finite real combinations. We also get $`\|G(x)\|\le64\|x\|_\infty`$. The statistical guarantee concerns the mean of $`\|G(x_u)-F_u\|+\delta(x_u)`$ under the true prefix marginal. Evaluation at a specified $s$ is cheap, even if the array has exponentially many entries.

## A calculation before decoding

The intermediate representation has a parameter $`y\in\mathbb R^r`$, an evaluable array $`B(y)`$, and a known norm $d$ given by the maximum of finitely many absolute linear forms. Call this the raw representation. It obeys
```math
\sum_j a_j y_j=0\quad\Longrightarrow\quad
\left\|\sum_j a_j B(y_j)\right\|\le\sum_j|a_j|d(y_j).
\qquad (2)
```
Taking the single term at zero gives $`B(0)=0`$. For each actual prefix there is an analysis parameter $`y_u`$ with raw cost
```math
c_u=\|B(y_u)-F_u\|+d(y_u).
```
It is unnecessary to recover $`y_u`$ or the cost from the data.

We will use a calculation of sums on this representation. For each input let $`H(y)=\|B(y)\|+d(y)`$. It suffices to sample a pair consisting of a word $s$ and a nonnegative weight $W$ with
```math
\mathbb E[W\mathbf1_{\{s=b\}}]=\|B(y)(b)\|_\infty,\qquad
\mathbb E W^2\le 2H(y)^2 .
\qquad (3)
```
This is computation on the learned representation with fresh internal randomness. It uses no observations. The construction below establishes (3) inductively.

### Approximating a scalar linear functional

For any linear functional $f$ of norm at most one on the arrays there exists a linear form $`l_*`$ on the parameter space with $`|fB(y)-l_*y|\le d(y)`$ for every $y$. On the free vector space with generators $`[y]`$ for nonzero parameters, give $`\sum a_y[y]`$ norm $`\sum |a_y|d(y)`$. The functional taking $`[y]`$ to $`fB(y)`$ has norm at most one on the kernel of the map taking $`[y]`$ to $y$, by (2). Subtract a Hahn–Banach extension of this restriction. The remainder factors linearly through the parameter space, proving the assertion.

Use a $`1/8`$-net in the unit ball for $d$, in its own norm with points in that ball. Estimate $`fB(y)`$ at each net point within $`1/8`$. Solve the rational linear feasibility problem for a form fitting those values within $`9/8`$. It is feasible by the preceding paragraph. The difference from $`l_*`$ is at most $`9/4`$ on the net, hence at most $`(9/4)/(1-1/8)`$ on the ball. Rounding coefficients with cost at most $`1/4`$ on the ball gives
```math
|fB(y)-ly|\le 5d(y)\quad\text{for all }y.
\qquad (4)
```
No continuity of the array decoder at ties is needed.

### Finding a short list

Consider $`Q(y)=p(B(y))`$ where $p$ is a seminorm bounded by the array norm. In both applications $p$ is a sum over words of local norms. At a given parameter $v$ one can evaluate a supporting functional $`f_v`$ pointwise, with $`f_v B(v)=Q(v)`$ and $`|f_v b|\le p(b)`$ for every array $b$. All evaluations at a word use its local summand. For the array norm use the signed maximizing coordinate with a fixed tie rule.

Start with $`n=d`$. Estimate $Q$ within $`1/8`$ on a $`1/8`$-net of the unit ball of $n$. If an estimate exceeds 16, take that point $v$, fit (4) for $`f_v`$ using the **original** $d$, and replace $`n(y)`$ by $`\max(n(y),|ly|)`$. Store the supporting functional and $l$. Repeat until there is no violation. The output satisfies
```math
d\le n,\qquad Q\le32n,\qquad n\le Q+5d .
\qquad (5)
```
The last bound is (4). For the middle one let $L$ be the supremum of $Q$ on the last ball, finite by the size bounds below. Write $y$ there as a net point plus a vector of norm at most $`1/8`$ in $n$. By (2) the cost for that addition is at most $`2+1/8`$. The smaller vector has $Q$ at most $`L/8+1/4`$ by (2) applied to rescaling by eight. Thus $`L\le16+1/8+2+1/8+L/8+1/4`$, which suffices.

Each update has $`|lv|\gt10`$. The translate by $`v/2`$ of half the previous ball lies inside it and at least half this translate violates the new inequality, by symmetry and the value at its center. Thus volume drops by a fraction at least $`2^{-r-1}`$. For ratios of outer to inner radii bounded by $M$, at most $`2^{r+2}r\log(2M)`$ updates suffice.


## From a raw representation to a decoder

Run (5) with $`Q(y)=\|B(y)\|`$. Use the supporting probes on its list as the returned tests. Include one arbitrary signed coordinate probe fitted by (4) if the list is empty. Let $L$ have the fitted forms as rows. We have
```math
\|B(y)\|\le32\max(d(y),\|Ly\|_\infty),\qquad
\|\Lambda B(y)-Ly\|_\infty\le 5d(y)
\qquad (6)
```
where $`\Lambda`$ stacks these probes. Given $x$, solve the rational linear program
```math
\delta(x)=\min_z\max(d(z),\|x-Lz\|_\infty),\qquad
G(x)=B(z_x)
\qquad (7)
```
for a fixed choice of minimizer $`z_x`$. The minimum is attained by coercivity. This is a norm by the triangle inequality, homogeneity and definiteness. It is at most $`\|x\|_\infty`$ by using zero. Equation (6) gives $`\|x\|_\infty\le\|G(x)\|+6\delta(x)`$ and $`\|G(x)\|\le64\|x\|_\infty`$.

For any parameters $`z_j`$ let $`z=\sum a_j z_j`$. Comparing with $`B(z)`$ by (2) and then using (6) yields
```math
\left\|\sum a_j B(z_j)\right\|\le
32\left\|\sum a_j Lz_j\right\|_\infty+34\sum |a_j|d(z_j).
\qquad (8)
```
For (1) insert the minimizers and retain the maximum in (6). Both $`d(z)`$ and $`\|Lz\|_\infty`$ at the combined parameter are at most $`\|\sum a_j x_j\|_\infty+\sum|a_j|\delta(x_j)`$. Only the two units from (2) are extra. This gives 34 in place of 64.

At a true prefix $`x_u=\Lambda F_u`$. The parameter $`y_u`$ in the raw cost has $`\|x_u-Ly_u\|_\infty\le5c_u`$, so $`\delta(x_u)\le5c_u`$. Use (8) on $`z_{x_u}`$ and $`y_u`$ with opposite signs. We get
```math
\|G(x_u)-F_u\|+\delta(x_u)\le 2048c_u .
\qquad (9)
```
There is no requirement to estimate the individual $`x_u`$ by repeating observations at $u$.

## How two intervals compose

Construct a **raw** representation for a requested interval as follows. At a single letter measure all columns given by the terminal tests multiplied by the individual letter indicators, in one Gram matrix. The leaf construction is detailed below. Otherwise split into left $A$ and right $D$ of lengths differing by at most one.

1. Construct a raw representation on $D$ with the original tests $g$, then convert it to a decoder by (6)–(7).
2. Use its list of probes applied to $g$ as terminal tests for $A$. Construct the raw representation $`B_A,d_A`$ there. The parameter $y$ of this left call remains the parent parameter. At a word $a$ set $`x_a=B_A(y)(a)`$.
3. Define
```math
B(y)(a,b)=G_D(x_a)(b),\qquad Q(y)=\sum_a\delta_D(x_a).
```
Use (5) on $`B_A,d_A`$ for this $Q$, then take $`d=4096 n`$. This instance of (5) uses the local dual functional of the norm $`\delta_D`$. It exists and can be computed from linear programming duality in (7). Indeed the dual ball consists of the functionals on $x$ dominated by the quotient cost (7). A dual optimizer has value $`\delta_D(x_a)`$ there and is bounded by the infinity norm everywhere. Only a local optimization at the given $a$ is needed.

For a zero relation in $y$, apply (1) at each $a$ and sum. The first part costs at most $`64\sum_j|a_j|d_A(y_j)`$ by (2) on the left. The rest costs at most $`64\sum_j|a_j|Q(y_j)`$. By (5) the combined cost is covered by $d$. This proves (2) for the parent.

Use the actual parameter $`y_u`$ of the left call. Write $`p_a=P(a\mid u)`$, and let $`x^*_{ua}`$ be the true probe vector for $D$ at the extended prefix. The actual target of $A$ at $a$ is exactly $`p_a x^*_{ua}`$. Let $`e_A`$ be its raw array error at $u$, and write $`b_{ua}=\|G_D(x^*_{ua})-F^D_{ua}\|+\delta_D(x^*_{ua})`$. Set terms of zero weight to zero. Then
```math
\begin{aligned}
Q(y_u)&\le e_A+\sum_a p_a b_{ua},\\[0pt]
\|B(y_u)-F_u\|&\le64(e_A+Q(y_u))+65\sum_a p_a b_{ua},\\[0pt]
c_u&\le 2^{15}\left(c^A_u+\sum_a p_a b_{ua}\right).
\end{aligned}
\qquad (10)
```
The second line applies (1) to the two inputs $`x_a`$ and $`x^*_{ua}`$ with coefficients one and $`-p_a`$, then compares the latter output to its target. For the third line use $`d\le4096(Q+5d_A)`$. Thus averaging the right cost uses **exactly its own prefix distribution**. There is no rank or conditioning factor per level.

## Quadrature with bounded work per level

At a leaf, (3) follows by drawing a letter proportionally to the local norms and giving it the total norm as weight, with a zero weight default. For a decoder at $x$ use the raw sampler at $`z_x`$. Its second moment is at most $`2\cdot65^2\|x\|_\infty^2`$ by (6)–(7). For the merge,
```math
H_A(y)=\|B_A(y)\|+d_A(y)
\le \|B(y)\|+6Q(y)+d_A(y)\le H(y)
\qquad (11)
```
by (1) and (5).

Draw a left word $a$ with weight $`W_A`$ from (3). Evaluate $`x_a`$, then draw a fresh right word conditional on this input with decoder weight $`W_D`$. The candidate weight $`W'=W_A W_D/\|x_a\|_\infty`$ is taken as zero at a zero denominator. At such an $a$ the desired array is zero. Taking successive expectations proves the first identity in (3) at the parent. Its second moment is at most $`4\cdot65^2 H_A(y)^2`$.

Independently generate $`k=2^{15}`$ such candidates. Select one with probability proportional to its weight and return the **average** candidate weight, using the zero default when needed. Conditional expectation preserves every weighted word indicator. The second moment is at most
```math
\|B(y)\|^2+(4\cdot65^2/k)H_A(y)^2\le2H(y)^2.
```
This proves (3). The constant branching is large, but the depth is logarithmic. Simply multiplying the weights down the tree without this resampling would not justify polynomial quadrature.

To measure $`fB(y)`$ in (4) or $Q$ in (5), evaluate the local summand at the sampled word, divide by the local array infinity norm and multiply by $W$, again using zero at zero. Each mean is correct and the same second moment bound applies. For a supporting functional chosen at $v$ but measured at $y$, compute the local selector or dual optimizer using $v$ at the sampled word, then apply it to the array evaluated at $y$. Everything needed in this step is frozen before the estimation.


## Leaves and whole-word loss

Take
```math
T=\lceil 2^{20}N q 2^r/\varepsilon\rceil,\qquad
\eta=T^{-100},\quad M=T^{300}.
```
Use $`d(y)=\eta\|y\|_\infty`$ at leaves. Let $V$ be the span in $`L^2(\pi)`$ of the conditional suffix columns at the starting cut, with $`\pi`$ the prefix marginal. It has dimension at most $r$. Each of the $`qm`$ columns for the leaf is the conditional mean given this prefix of a bounded function on the suffix, hence lies in $V$. Each has norm at most one. Measure their Gram by multiplying two indicated tests, one on the original suffix and the other on its independent sibling. The expectation is exactly the required inner product. The empty prefix uses independent words.

As in [the paired Gram calculation](j20-rank-posterior.md#arithmetic-and-cost-of-the-correction-interface), form $r$-row rational columns within $`\eta`$ in Euclidean norm of their true counterparts in some unknown common orthogonal coordinates. Define $`B(y)`$ by dotting the parameter with each estimated column and arranging by letter and terminal index. It is linear. For $`y_u`$ take the evaluation vector at $u$ of the true orthonormal basis in those coordinates, padded by zeros. Then $`\mathbb E_\pi\|y_u\|_2^2\le r`$, and
```math
\mathbb E_\pi c_u\le(q+1)\eta\sqrt r .
```
The maximum over the terminal indices costs nothing here. No alignment between leaves is necessary.

Call the construction on each nonempty suffix after position $i$, with the terminal test one. Convert its answer to a decoder. By (9)–(10), its mean cost is at most
```math
2^{11}N(2^{26})^{\lceil\log_2 N\rceil}(q+1)\eta\sqrt r\le T^{-60}.
```
For each possible preceding letter $a$, estimate
```math
x_a=\mathbb E_P[\mathbf1_{\{X_i=a\}}\,\Lambda(W)]
```
to infinity error $`\eta`$ using new originals, where $W$ is the suffix and the probes act on the constant terminal test. Decode the estimated vector to a signed row on $W$. It estimates the **joint** probability of $`a,W`$. In (1) take the estimated input with coefficient one and all true $`x_u`$ ending in $a$ with coefficients $`-\pi(u)`$. Their input discrepancy is at most $`\eta`$, and the norm penalty of the estimated input is at most $`\eta+\sum_{u:\,u_i=a}\pi(u)\delta(x_u)`$. Comparing the true outputs to their targets, the absolute sum error over letters and suffixes is at most $`128q\eta+129T^{-60}`$. This use of all prefixes is analytical. It requires no enumeration. At the empty suffix use empirical last-letter frequencies.

Normalize positive parts over $a$ at each suffix, with a fixed default at zero. At most twice the above absolute error is incurred in absolute conditional error averaged under the true suffix marginal, by comparing the normalizing masses. Round the rows to dyadic probabilities with TV cost at most $`T^{-40}`$ each. Coupling in reverse order gives total word TV at most $`T^{-35}`$. Off-support rows use the same algorithm and require no support oracle.

For nonnegative ranks at most $r$, apply [the independently checked forward transfer](../information-dec20/i20-check-reverse.md) with tolerance $`\varepsilon/2`$, failure budget $`\beta/2`$, base dimension $`D=\lceil(2^{12}Nr2^r/\varepsilon^2)^2\rceil`$ and width $`\lceil64ND/\varepsilon^2\rceil`$. Its root distance term is at most $`\sqrt{2T^{-35}}`$ and the [sum of canonical squared tails](../information-dec20/i20-check-nonnegative.md) is at most $`4Nr2^r/\sqrt D`$. The resulting bound is below $`\varepsilon`$. All the repeated sampling in that transfer is from the stored reverse model.

## Finite work and error accounting

### Exact nets

Use the supervisor's doubling construction, also analyzed by [SYNTH](j20-synth-nets.md) at `ba97f937d`. A norm $n$ used above is a maximum of rational absolute linear forms, with the contribution $`\eta\|y\|_\infty`$ or a larger multiple present. Its unit ball $K$ is between centered cubes of radii $a$ and $b$, with $a$ the reciprocal of the largest row absolute sum and $`b=1/\eta`$. Start with the inner cube and a grid of step $`a/8`$. At stage $i$ use $`K_i=K\cap 2^i[-a,a]^r`$. A point in $`K_{i+1}`$ divided by two is in $`K_i`$. Approximate it in the old norm by a net point $u$ and its eightfold residual by another net point $v$. Thus $`2(u+v/8)`$ approximates the original point within $`1/32`$ in the new norm. Retain candidates within $`33/32`$ of zero in that norm and shrink by $`32/33`$. Greedily keep a maximal set separated by more than $`1/16`$. This gives the required $`1/8`$-net. Disjoint translates of the ball scaled by $`1/32`$ show the size is at most $`33^r`$. The denominator in units of $a$ divides $`8\cdot33^i`$ at stage $i$. Stop when the growing cube contains $K$. All memberships are exact.

### Guards and sampling

At a leaf $`H(y)\le (2q\sqrt r+1)\|y\|_\infty`$. At a merge $`Q\le\|B_A\|`$, so $`d\le4096(Q+5d_A)`$ and $`H\le2^{16}H_A`$ by the decoder bound. In (5) the maintained norm is always between $d$ and $`Q+5d`$, including intermediate iterations. All the raw sizes and maintained norms are bounded above by $`T^{40}\|y\|_\infty`$ and the norms below by $`\eta\|y\|_\infty`$. The radius ratio is within $M$. In (4) use a common dyadic coefficient grid of step at most $`\eta/(8r)`$ before storing each form. Successive maxima and the power-of-two scaling in the merge preserve polynomial bit lengths.

Use the iteration bound following (5), rounded upward using binary logarithms. It is below $`T^4`$. Thus each terminal list has length at most $`T^4+1`$, each leaf Gram has order below $`T^6`$, and there are fewer than $`T^{30}`$ scalar estimates, including the nets, over all suffixes. Use the following margins.

* At a leaf take Gram entries within $`T^{-1000}`$, diagonalize the symmetrized matrix to Frobenius error $`T^{-900}`$ by [rational rotations](../information-dec20/i20-synth-pca.md#rational-arithmetic-without-separating-ties), keep up to the largest $r$ nonnegative entries and round square roots within $`T^{-400}`$. Rank truncation costs at most twice the perturbation relative to the true Gram. The square-root alignment bound in the cited paired calculation gives column errors below $`\eta`$. Neither ties nor rank deficiency need to be decided at population precision.
* For all bounded data means take fresh batches of at least $`32T^{2000}\log(32T^{30}/\beta)`$ observations, rounded upward. Hoeffding gives the required accuracy simultaneously except with probability less than $`\beta/8`$. Only the leaf measurements require siblings.
* On net queries $`\|y\|_\infty\le1/\eta`$, so (3) gives second moments at most $`2T^{280}`$. For each requested estimate take the median of an odd number at least $`64\log(32T^{30}/\beta)`$ of independent means of $`T^{300}`$ trials. Chebyshev gives failure probability below $`1/16`$ per group at radius $`1/8`$. The median and union bound cost less than $`\beta/8`$. All concentration arguments condition on past choices up to the first failure. The use of the current net or a detected violation to choose a new test always precedes its new samples.

### Evaluation and bit lengths

Use rational linear programming in (4), (7) and the local dual calls, with deterministic tie breaking. For (7) one can use a lexicographically selected optimal vertex in the variables consisting of the $r$ input coordinates and the cost. The feasible minimizing slice is bounded. With common denominator for the incoming vector, the denominator of such a vertex has bit length at most the incoming denominator length plus a fixed polynomial in the stored coefficient lengths and system dimensions, by clearing the coefficient matrix and using minors. The sizes are bounded by $`\|x\|_\infty/\eta`$ for the chosen parameter and $`\|x\|_\infty`$ for its cost. The same additive length bound holds for the linear leaf evaluations with a common grid. A dual supporting vector for (7) can also be selected at a vertex of the bounded dual in nonnegative inequality multipliers summing to one. LPs for fitting a form are followed by the fixed grid rounding already specified.

For a specified word the raw array evaluation calls the left evaluation once, then the right decoder once. At the leaf it uses the stored table. It never asks for the leaf's old terminal tests again. To observe a vector of terminal tests during training, each probe in a list chooses a signed index by evaluating the already frozen raw array on its own block and its stored parameter. Evaluate the following terminal vector once and use those indices. Along one such chain the successive blocks are disjoint. Evaluating all probes has a list-size factor paid by summation, without multiplying list sizes down the chain. This is different from recursively querying tests on shifted words.

One sampler call has at most $`(2k)^{1+\lceil\log_2 N\rceil}`$ nodes apart from polynomial work for each local operation. Exact candidate weights can be kept as rationals. Each candidate uses the two returned weights once and a local divisor. Summing candidates adds the denominator bit lengths, so the resulting length is polynomial in the total call tree size. Summed trial means also have polynomial bit lengths. Exact discrete draws from rational weights can be implemented by a common denominator and rejection from a binary interval with acceptance probability at least one half. Cap each draw at the ceiling of $`\log_2(8J/\beta)`$ attempts for a deterministic polynomial upper bound $J$ on the number of draws, charging the event of any cap to the failure probability. Use upper integer logarithms throughout. On estimate, norm, iteration, size or arithmetic guard failure use a fixed fallback. The bounds on the successful event give polynomial guards even on failed runs. These allowances fit within $`\beta/2`$ before forward transfer.


## Stress tests and the collective comparison

On the [nine-state amplification law](../information-dec20/i20-rank-oneshot-projection.md) at `45a644c4a` a weak signed direction of size $`2^{-n/6}`$ can produce constant TV under repeated leading-space projection. Here the right costs in (10) enter with the true conditional weights, then average under the true prefix law. An error of that size even at every leaf costs at most a fixed polynomial times that size by the depth bound. Neither the signs of the measured directions nor their spectral gaps enter (10). Both trigger schedules have rank at most nine by their paid states and satisfy the conclusion.

For a comparison on the **same observations and family**, use the two fixed positive eight-bit block laws from [the checked matched example](j20-check-matched.md), before its optional common tilt. On $n$ consecutive blocks take any unknown mixture of $`h=O(\log n)`$ products, with each label choosing arbitrarily between the two laws separately at each block. This gives the following three conclusions.

* All these laws have identical joint tables of the entire block count vector and up to three chosen bits in each block. This follows by multiplication and averaging. The records are separate for different bit choices.
* Their exact nonnegative ranks in block order, even **inside** the eight-bit blocks, are at most $`16h`$. Each product has only one crossing block and its shorter side has at most 16 words. Summing the label factorizations proves the bound. Consequently learning from whole originals with one sibling and sampling by the paid forward model cost polynomial resources at any specified accuracy as above. No label pattern or weight is supplied. This is a sufficient access model. It need not be necessary for this subclass.
* The all-easy product is pairwise. If **each** label chooses the hard law on at least $`cn`$ blocks for constant $`c\gt0`$, every fixed positive overlap costs exponentially many visible pairwise components even with arbitrary graphs and strengths. Indeed for each fixed product use the checked cubic affinity test on its hard blocks, conditioning on all other bits and averaging conditional affinities by Cauchy–Schwarz. The rival still has at most $k$ labels after conditioning, and fixing bits keeps degree at most three. Thus each product's affinity is at most $`\sqrt k\exp(-\gamma cn)`$ for the same positive block constant $`\gamma`$. Subadditivity of square root and Cauchy–Schwarz over the source labels give $`\sqrt{hk}\exp(-\gamma cn)`$ for the mixture. Overlap is bounded by affinity. Point masses in the closure give the matching exponential order as an upper bound.

Thus the identical restricted tables allow both bounded and exponential pairwise cost, even on a class uniformly learnable and sampleable in the paired model. This comparison concerns the untilted mixtures, with no assumption of a quartic log density for a mixture. It does not assert a low rank for the optional global tilt.

## Earlier results and verification

[Castillo, section 2, page 52](https://matematicas.unex.es/~extracta/Vol-20-1/20J1Masly.pdf#page=2) gives the scalar linear approximation principle for z-linear functionals via Hahn–Banach. We used the explicit relation version above, with noisy local access to each scalar functional and a learned norm. [Liu and Moitra, v1, Definition 1.2 and Theorem 1.3](https://arxiv.org/pdf/2411.07536v1#page=3) allow chosen prefix conditioning. Here one extra continuation at a realized prefix supplies the Gram. The earlier [implicit tree](../information-dec20/i20-rank-oneshot-flow.md) and [recursive list obstruction](../information-dec20/i20-rank-oneshot-lists.md) motivate the change of representation. We do not require one affine extension over earlier terminals or a list of shifted evaluations. No claim of literature priority.

[Python](j20-rank-decoder.py) exercises exact local decoder relations, paired Grams, rare and absent branches, resampling moments and the amplification control. These are small controls using population values, without running the full training budgets. [Lean](j20-rank-decoder.lean) verifies scalar net, combination, propagation and sampling inequalities at trust zero. The array construction, statistical, resource and collective arguments are hand proofs. Independent review is separate.
