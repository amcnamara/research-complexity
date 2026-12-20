# Certifying a reverse generator by paired regression on actual suffix laws

RANK · `j20-rank` · 20 December 2026 · [tree decision](../information-dec20/i20-rank-oneshot-flow.md) · [likelihood tests](j20-rank-score.md) · [posterior recursion with repeated observations](../information-dec20/i20-rank-exactpath.md)

## A different sufficient operation

For an unknown law $P$ on $N$ letters with alphabet sizes at most $q$, assume ordinary rank at most $r$ at every full prefix cut. Each independent training word can supply one more conditional suffix at a cut chosen before drawing that word. Both suffixes start at the **same realized prefix**. No probability values, extra visits to that address or descendants of the additional suffix are used.

Here is a polynomial validation and correction step for **arbitrary supplied lists of bounded suffix tests**, beginning if desired with empty lists. With high probability it returns either

* a reverse law within prescribed whole-word TV, with an evaluator using the lists, or
* a new scalar test revealing a large regression error at one cut, with an evaluator using the existing lists at two adjacent cuts.

The second test need never be evaluated on all suffixes. The residual equations are measured under the **actual suffix marginals**. There is no search for a common rule meeting constraints on every input of an implicit tree. A polynomial number of successful corrections suffices. Under nonnegative rank at most $r$, validation success gives rational forward instruments with polynomial paid dimension in $`2^r,N,q,1/\varepsilon`$ for TV $`\varepsilon`$.

The remaining cost is **keeping the new tests cheap to evaluate**. A replacement need preserve only an observable scalar correlation in norm, with polynomial slack. It may even be unrelated to the requested test on most suffixes. This gives a reduction for polynomial training, including a way to check replacements using the permitted observations. The direct recursive description has polynomial length but can request exponentially many different shifted arguments. This calculation does not establish that a cheap replacement always exists.

## Target and regression in unknown coordinates

Let $`\pi_t,\mu_t`$ be the true prefix and suffix marginals at cut $t$. Use the space $`V_t\subset L^2(\pi_t)`$ spanned by the columns

```math
x_t(w)(u)=P(w\mid u),\qquad p_t(w)=x_t(w)/\mu_t(w).
```

Use positive supports for ratios and arbitrary values at missing suffixes. The space has dimension at most $r$ and contains the constant one. The mean of $`p_t(w)`$ over prefixes is one on the support. By the Hilbert–Schmidt bound for conditional expectation,

```math
\mathbb E_{\mu_t}\|p_t\|_2^2\le r.
\qquad (1)
```

Indeed the operator from $`L^2(\mu_t)`$ to $`L^2(\pi_t)`$ with kernel $p_t$ is a contraction of rank at most $r$. Write $`D_a h(u)=P(a\mid u)h(ua)`$, with value zero on missing extensions. It carries $`V_{t+1}`$ into $V_t$, has operator norm at most one by squaring the probability, and satisfies

```math
\sum_a\|D_a h\|_{L^1(\pi_t)}=\|h\|_{L^1(\pi_{t+1})}.
\qquad (2)
```

Suppress $t$ and use a plus for $t+1$. If $`d_a(w)=\mu_t(aw)/\mu_+(w)`$, then $`d_a(w)p_t(aw)=D_a p_+(w)`$.

For a column of scalar suffix tests $`\phi(w)`$ bounded individually by one in modulus, define

```math
F=\mathbb E_\mu[(p-1)\phi^\top],\quad
C=I+\mathbb E_\mu\phi\phi^\top,\quad
g(w)=1+F C^{-1}\phi(w).
```

Both endpoints have empty lists, so $g=1$. This is the minimizer of

```math
\mathbb E_\mu\|p-1-A\phi\|_2^2+\|A\|_{\rm F}^2
\qquad (3)
```

over column maps $A$. Thus $`\langle 1,g(w)\rangle=1`$ everywhere, $`\mathbb E_\mu\|p-g\|_2^2\le r`$ and $`\mathbb E_\mu\|g\|_2^2\le4r`$. Given another bounded scalar test $h$, define its defect

```math
v_t(h)=\mathbb E_{\mu_t}[(p_t-g_t)h].
\qquad (4)
```

The norm of this vector is observable to any polynomial precision. Each column of $F$ is the conditional expectation of a suffix test given the prefix, minus its unconditional mean. A pair estimates every inner product by multiplying the two tests, one on each suffix. The same applies to $h$ and to columns $`D_a F_+`$ by prepending the letter indicator to a centered test. The means and $C$ use singles. No prefix feature is ever evaluated at a chosen history.

Adding $h$ to the list decreases the minimum in (3) by at least $`\|v_t(h)\|_2^2/2`$. Keep the old columns and use $`v_t(h)/2`$ as the extra one. The cross term decreases the cost by the full squared norm, while the two quadratic charges together use at most half of it. The sum of minima over cuts starts at most $Nr$ and stays nonnegative.

## Adjacent tests

Take rational $`0\lt\varepsilon,\beta\lt1/2`$ and use

```math
M=\lceil\max(10^6,N,q,r,10^4/\varepsilon^2)\rceil,
\qquad B=M^{12},\qquad \delta=M^{-26}.
```

Use the following vectors in $V_t$ and scalars for the transition at suffix $w$ of cut $t+1$,

```math
z_a=D_a g_+(w),\qquad b_a=\langle1,z_a\rangle .
```

The numbers $b_a$ sum to one by (2)'s underlying signed identity, but some may be negative. Use a common orthonormal coordinate system padded to $r$ dimensions for the current vectors. Hats indicate computed coordinates or scalars, uniformly accurate to $`M^{-100}`$ as justified below, after analysis-only isometric embeddings. Let $`\bar g(aw)=g(aw)`$ if $`\|\widehat g(aw)\|\le B`$, and set $`\bar g(aw)=1`$ otherwise. Call the latter rows exceptional and use the corresponding approximation to one in the computed representation. This makes $`\|\bar g\|\le2B`$ everywhere, and

```math
\mu_t(\text{exceptional})\le16r/B^2,\qquad
\mathbb E_{\mu_t}\|g-\bar g\|_2\le16r/B.
\qquad (5)
```

Use (1), the bound on $g$ and that exceptional norms exceed $B/2$. This replacement is made **only on the incoming row** at cut $t$. At the next step the raw $g_+$ determines $z_a$.

Define $`H(aw)=\mathrm{sign}(\widehat b_a\widehat{\bar g}(aw)-\widehat z_a)`$ coordinatewise, zero at a tie. Check the defects (4) for the following scalar tests, at all adjacent cuts.

* At cut $t$ use each coordinate of $H$.
* At cut $t+1$ for each fixed $a$, use each coordinate of $`H(aw)`$, the scalar $`\langle H(aw),\widehat{\bar g}(aw)\rangle/(2rB)`$, and $`\mathbf1_{\{\widehat b_a\lt0\}}`$, as functions of $w$.

The dot product test may be rounded to a dyadic within $`M^{-100}`$ and clamped to the unit interval with signs. The endpoint defects vanish. I show that if all tested norms are at most $`2\delta`$, then the following row rule has small residual. Take $k_a$ proportional to $`(\widehat b_a)_+`$, with a fixed default if needed. The positive sum is at least one minus $`qM^{-100}`$ on the accuracy event. Then

```math
\mathbb E_{\mu_+}\sum_a
\|k_a(w)\bar g(aw)-D_a g_+(w)\|_2\le M^{-8}.
\qquad (6)
```

Indeed, first test the signed row $b$ against $H$. The identity used in this test is

```math
b_a\bar g(aw)-z_a
=d_a(\bar g(aw)-p_t(aw))
+(b_a-d_a)\bar g(aw)+D_a(p_+-g_+).
\qquad (7)
```

Integrate the inner product with $`H(aw)`$ against $`\mu_+(w)`$ and sum over $a$. The first term has absolute contribution at most $`2r\delta+16r^{3/2}/B`$ by the current tests and (5), using the change of measure $`\mu_+ d_a=\mu_t(aw)`$. For the second term use $`b_a-d_a=\langle1,D_a(g_+-p_+)\rangle`$. The successor dot product tests bound it by $`4qrB\delta+M^{-80}`$, including the rounding and coordinate errors by Cauchy–Schwarz and $`\mathbb E\|g_+-p_+\|\le\sqrt r`$. The last term costs at most $`2qr\delta`$ by the successor coordinate tests and the operator bound on $D_a$.

Taking the sign of an approximate vector rather than the exact one loses at most twice the entrywise absolute error in its pairing. Here the integrated extra cost is at most $`M^{-80}`$ from the uniform coordinate errors, the bound on $`\bar g`$ and $`\mathbb E|b_a|\le 2\sqrt r`$. Thus these estimates bound the expected sum of absolute coordinates of (7), hence the sum of Euclidean norms. For the normalization cost, $d_a$ is nonnegative, so the negative tests give

```math
\mathbb E_{\mu_+}\sum_a(-\widehat b_a)_+
\le q(2\delta+M^{-100}).
```

Replacing $b$ by $k$ costs in expected absolute sum at most twice this bound plus $`2qM^{-100}`$ by the triangle inequality and $`\sum_a b_a=1`$. Multiplying by $2B$ and adding to the signed estimate proves (6).

## Why tests under the true suffix distribution suffice

Generate in reverse using $k$ and let $`\nu_t`$ denote the resulting suffix marginals. Stop a branch in analysis when it first reaches an exceptional row or one with $`\nu_t(w)\gt 2\mu_t(w)`$, or at cut zero. Start from the empty suffix. Associate to every visited suffix the signed column $`y_t(w)=\nu_t(w)\bar g_t(w)`$. Its prefix mean is exactly $`\nu_t(w)`$. At the root of this reverse tree it agrees with the true column.

For an unstopped node at cut $t+1$ we have $`\bar g_+=g_+`$. Thus

```math
\sum_a\|y_t(aw)-x_t(aw)\|_{L^1(\pi_t)}
\le
\|y_+(w)-x_+(w)\|_{L^1(\pi_+)}
+\nu_+(w)\sum_a\|k_a\bar g_t(aw)-D_a g_+(w)\|_2
```

by (2). At that node $`\nu_+\le2\mu_+`$. Summing over the stopped tree gives terminal absolute mass discrepancy at most $`L=2NM^{-8}`$, using (6), and including zero true mass children. This works with the theoretical stopped tree containing every child of a continued node, even if the generator gives a child zero probability.

At ratio stops the true mass is at most the discrepancy paid there. At exceptional stops the true mass is at most $`16Nr/B^2`$ in total. Refining a stopped suffix into all its full words increases absolute discrepancy by at most twice its true mass. Consequently the reverse law has

```math
\mathrm{TV}(\nu_0,P)\le 3L/2+16Nr/B^2\le M^{-6}.
\qquad (8)
```

The stopping decisions are never evaluated. In particular no test of the unknown ratio is a required query. Dropping the ratio stop and merely substituting one expectation for the other in (6) would not be justified.

## Arithmetic and cost of the correction interface

Start with at most $`M^{56}`$ tests per cut, or increase $M$ to include the initial list sizes. Perform at most $`T=M^{56}`$ rounds, appending at most one bounded scalar test per round. At each round estimate all displayed candidate defect norms to within $`\delta/4`$. If none exceeds $`7\delta/4`$ in the estimates, (6)–(8) apply. Otherwise one can append the selected candidate itself, or accept **any** proposed test at any cut with estimated defect norm at least $`5\delta/4`$. Each accepted correction decreases (3) summed over cuts by at least $`\delta^2/2`$. Therefore success must occur within the round cap when corrections are always implemented. One can also halt with the explicit violated test. The guarantee then concerns its own norm, not the nonexistence of any other test.

For example, replacing the selected test by another within $`\delta/(8\sqrt r)`$ in $`L^2(\mu_t)`$ changes its true defect by at most $`\delta/8`$ by (3) and Cauchy–Schwarz. Such replacements can instead be checked **directly** at the defect threshold. Uniform approximation and even proximity in mean square are unnecessary for that check.

Here are details ensuring polynomial overhead per round, excluding the cost of generating and evaluating the proposed tests. Assume dyadic bounded test outputs of polynomial bit length. Use at most $`M^{56}`$ additional proposals per round for definiteness. Each proposed list can depend on earlier batches and all data used to define $H$. Freeze the list before fresh validation.

* For a cut's coordinates estimate the joint Gram of one, the raw conditional columns of all current tests, and those of all next tests and next constants multiplied by leading letter indicators. All these columns lie in $V_t$. The total size is below $`M^{60}`$. For any defect check include the new test as well. Independently estimate raw means and second moments under the suffix marginal. Fresh original words suffice for these latter quantities. All scalar observations have modulus at most one. For the Gram use a new pair from that cut per word. At the empty prefix two independent originals suffice.
* Use absolute accuracy $`M^{-3000}`$ per entry. There are fewer than $`M^{300}`$ entries summed over the capped algorithm, even if computing each candidate's augmented Gram separately. Batch size $`\lceil 8 M^{6000}\log(8M^{300}/\beta)\rceil`$ or a larger integer chosen by binary bit lengths suffices by conditional Hoeffding and a union bound for failure probability below $`\beta/2`$. Use fixed dyadic rounding within one quarter of the accuracy and clamp. The cap applies also on the failure event.
* Use [the Gram alignment argument](../information-dec20/i20-rank-oneshot-flow.md#what-matrices-a-sibling-can-supply) with [rational Jacobi rotations](../information-dec20/i20-synth-pca.md#rational-arithmetic-without-separating-ties), taking diagonalization Frobenius error $`M^{-2900}`$. Keep the top $r$ nonnegative directions and round square roots to $`M^{-1400}`$. The truncated Gram differs from the true one by at most $`4M^{-2900}`$ in Frobenius norm by best rank approximation. The square root estimate in the cited argument with dimension below $`M^{60}`$ gives simultaneous column errors below $`M^{-1200}`$ after isometric alignment, including rounding. To use a common $r$-dimensional space directly, the best squared discrepancy over orthogonal alignments of two padded factors $A,D$ with $r$ rows is $`\|A\|_F^2+\|D\|_F^2-2\|AD^\top\|_*`$ by singular value decomposition. Adding zero rows does not change this value. Each alignment is local to one comparison. No transport of empirical axes between two cuts is assumed.
* Center by subtracting the estimated mean times the constant column, or times the leading-letter constant for shifted tests. Use the same estimated inverse of $C$ to form both $g$ and its shifted image. On success the empirical inverse has operator norm at most two and differs by at most $`2M^{-2940}`$ by the inverse identity. The centered column matrices have Frobenius norms below $`M^{32}`$, and the vectors of bounded tests have norm below $`M^{30}`$. The centered matrix errors are below $`M^{-1100}`$. Multiplication therefore gives uniform coordinate errors much smaller than $`M^{-100}`$ for the fitted functions, the shifted vectors and their inner products with one. For (4) use the same matrices with the empirical vector $`\mathbb E_\mu\phi h`$ in place of the argument $`\phi(w)`$, subtracted from the new centered column. This gives the same precision for defect norms. Alignment may change on a fresh validation batch because only scalar frozen tests are reused.

All inversions can use rational elimination with polynomial bit lengths by minors. Abort on singularity or a failed norm guard on the inverse. The sign and threshold decisions use the computed quantities, so near ties do not require identifying any exact sign of the population estimates. The requested tests have dyadic outputs after the indicated rounding. Every new round can use the same precision. Earlier scalar formulas use bounded outputs and are stored once.

For nonnegative rank at most $r$, round the reverse rows to dyadics with TV at most $`M^{-4}/N`$ per row. This gives an evaluable reverse law $Q$ with $`\|\sqrt P-\sqrt Q\|^2\le4M^{-4}`$ by (8). Use [the checked transfer](../information-dec20/i20-check-reverse.md) with tolerance $`\varepsilon/2`$, failure budget $`\beta/2`$, base rank $`D=\lceil(2^{12}Nr2^r/\varepsilon^2)^2\rceil`$ and width $`\lceil64ND/\varepsilon^2\rceil`$. The [canonical tail estimate](../information-dec20/i20-check-nonnegative.md) makes the sum of squared tails at most $`4Nr2^r/\sqrt D`$, so the resulting TV is below $`\varepsilon`$. Only the width register persists in the rational forward instruments. The clock and horizon may select instruments. Later repeated sampling uses the fitted law alone.

## Scope, control and unresolved work

The following suffices for polynomial bit work at logarithmic nonnegative rank. Keep each stored scalar evaluator within a fixed polynomial cost bound. When presented with a large-defect test as above, find a replacement within that bound passing the observable check, in polynomial work. Indeed one **new** evaluation only uses polynomially many calls to the stored evaluators. The calls at cut $t+1$ can include evaluations at other arguments $aw$ at cut $t$. If the new expression is stored unchanged, a later call can prepend another letter. Memoizing by the pair of expression and argument can still encounter all words in a growing interval. For example the syntactic recursion that adds both prefix shifts of an earlier expression at each layer doubles the distinct arguments. This statement of the cost does not prove such an expansion is needed for large-defect tests generated by regression. A rule that passes all checks never needs the earlier log-likelihood stopping estimate or a uniform tree dual.

As a control, give the learner the following lists on the [rank-nine amplification example](../information-dec20/i20-rank-oneshot-projection.md). At each cut after the first letter, classify the remaining slots, ignoring the last sign.

* A filler first means stopped. No slots left is a single class.
* All digits split into the three constant strings and a nonconstant class.
* An immediate trigger is classified by its unordered pair. A later trigger is classified by the preceding active digit.

Use defaults for invalid strings. With the final sign replaced by a fair independent one, the conditional density columns are constant on these classes. In fact the likelihoods for neutral, stopped and active groups are identical within each all-digit class. For a trigger after a positive number of digits only one active group is possible, so its positive scalar likelihood cancels on normalization. The other classes have fixed likelihood vectors up to scalar. Write $p^0$ for this posterior. Restoring the small bias $`d=2^{-n/6}`$ preserves the suffix marginal since the prefix signs are balanced. On these cuts $`|p-p^0|\le d p^0`$ pointwise. The comparison law here changes only the last letter, so the prefix measure before that letter is the same. This argument covers both trigger schedules in the example.

Repeat each class indicator $`m=M^{55}`$ times. The competitor in (3) spreading $`p^0-1`$ for that class equally over its copies would pay its squared norm divided by $m$, potentially large for a rare group. On the schedule $`1/(64n)`$, every group has sufficient weight. Every present group has probability at least $`1/(256n)`$ since the active mass stays bounded below and the first trigger creates that much stopped mass. Thus $`\|p^0\|_2^2\le256n`$ by normalization on the groups. It follows that the regression loss is at most $`9d^2+12(256n+1)/m`$ by (1). For fixed tolerance and all sufficiently large $n$ its square root is below $`\delta`$. This makes every possible bounded test defect below $`\delta`$ by Cauchy–Schwarz, despite amplification of the original spectral rule. For the constant trigger probability we assert the class identity only, without this uniform group bound. These supplied lists check the mechanism. They are not a discovery algorithm for hidden classes.

The [earlier implicit decision](../information-dec20/i20-rank-oneshot-flow.md) already gives polynomial sample complexity with quasipolynomial training at logarithmic rank. Here even the regression computations are polynomial except for the construction and evaluation of the scalar tests. The [repeated-observation learner](../information-dec20/i20-rank-exactpath.md) estimates nonlinear functions of conditional means at a sampled prefix. No such estimate is used in (3)–(7). [Liu and Moitra, v1, Definition 1.2 and Theorem 1.3](https://arxiv.org/pdf/2411.07536v1#page=3) allow chosen prefix queries. No priority claim.

[Python](j20-rank-posterior.py) checks actual and fitted suffix laws, moment updates, signed rows, stopped trees and the supplied-list control on small examples. [Lean](j20-rank-posterior.lean) checks scalar regression, residual and stopping identities at trust zero. The probabilistic and matrix arguments and resource bounds are hand proofs.
