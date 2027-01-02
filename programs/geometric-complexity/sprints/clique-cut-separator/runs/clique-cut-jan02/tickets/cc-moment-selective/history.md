# Unlimited exact tests with adaptive choices of visible rows

**MOMENT · [slack](../../../../../../OBLIGATIONS.md) · candidate method obstruction.** Consider scalar word inequalities valid in expectation on the **current** moment relaxation. Localize them by squares and repeat, possibly changing directions at every step. In the model below there is a genuine input on which the negative slice survives at **every depth**, with **zero required margin**. It also survives separate word inequalities proved from the selected views and the indicated integer roundings. Neither the total number of directions nor coverage of a common list of masks is restricted.

The restriction is on what one new scalar test can jointly see of a **word**. The entire signed input may be used for each choice. The result allows the observed loss itself in every test. In particular it does not assume that the current relaxation is built from local input data.

## Input and initial slice

Use [the positive arrays](hidden.md) at `54a57813c113017393be6f9b8a14b7be938906f2` with [the histogram parameters](histogram.md) at `ddea60e48481ff9b334a2c506e9b8c277abe072b`. Let $`t\ge12`$ grow. Thus $`m=2048t^2`$, $`G=2^{18}m^4`$ and $`k=6Gm^2=\Theta(t^{12})`$. The input is $`Y^0`$ or $`Y^+`$, with $K$ any of the indicated scales. Both are required by the [registered promise](../../../../MODEL.md#the-registered-test). On the latter every word in mode $`01`$ has strictly positive loss. Use normalized Boolean readings $T$ through degree $`2u`$, positive on squares through base degree $u$, where $`2\le u\le t/2`$. Impose on squares through base degree $`u-1`$ the constraint

```math
                         -1-\mathcal L\ge0,                             \qquad (1)
```

where $`\mathcal L`$ denotes **unnormalized** word loss. Here it is integer-valued, even on the opposing $`Y^-`$. Every actual violation on that neighbor is a minimizer at $`-1`$. A smaller positive grid gap in (1) also works. The construction uses (1) only on these arrays. It would be unsound to impose a unit gap for all arrays without clearing the denominators.

One can even impose all comparisons $`\mathcal L(y\oplus U)-\mathcal L(y)\ge0`$ on the same squares for changes of at most $t$ label bits of the word $y$. On general inputs comparisons preserve a minimizing representative and can lose other violating words. They are an optional strengthening for this lower test. The opposing input here keeps **all** its violations under these comparisons.

## What can be added

Choose any finite number of tests in any adaptive order. A basic test uses a real polynomial $`p(y)`$ of degree at most $`2u`$ with a valid expectation bound $`T(p)\ge h`$ on the current slice. Retain $`T((p-h)f^2)\ge0`$ for every multiplier $f$ that fits the degree limit. The next bound may rely on **all** earlier inequalities. If $p$ is integer-valued on actual words, rounding $h$ up is allowed in the integer case specified below. Words already satisfying the slice retain their point evaluations under these operations.

Here is the hypothesis on each $p$. It need hold only on the [substitution](hidden.md#making-and-moving-the-edges), a subcube parametrized by the underlying bits $x$. Give the test the following word information.

* It can inspect [count profiles](hidden.md#profiles-and-target) adaptively, using at most $b$ named rows along any path. Give it the joint profile of all names so far on each inspection. It may use the full input, the previous tests and the preceding replies to select new names. Different tests have unrelated trees. A more general allowance is any adaptive inspection of at most $`2b`$ underlying bits. This includes the profiles because a new name exposes at most two more bits, and outside the exposed bits every pair of twins contributes a fixed count in its cell.
* At a leaf the value may be any polynomial of weighted degree at most $`2u`$ in the aggregate counts
  $`C_j=\sum_{i=1}^G\binom{J_i}{j}`$, $`1\le j\le2u`$, with cost $j$ for $`C_j`$. The coefficients may be arbitrary functions of the leaf. In particular $`\mathcal L=2K(G-C_1+C_2)+\sigma`$ is available. The group structure used for these sums is granted even if it is expensive to obtain. All other dependence on the input is free in this lower estimate.

For rounding in the basic test require the leaf polynomial to take integer values at all integer vectors of the $`C_j`$, including the signed vector below. Integer coefficients suffice. No integrality is needed without rounding. A test can also just supply **any** word inequality which holds on the entire substituted subcube and uses only the adaptive inspection, without the aggregates. In particular this covers separately proved nonnegative functions of profiles. For an actual separator such a test would still need a justification applicable to each violating word. This extra allowance only strengthens the obstruction.

**Conclusion.** If $`u+2b\le t`$, no such sequence empties the slice. Even products of up to $`L\le2u`$ acquired scalar inequalities, multiplied by squares, can be added when $`u+2bL\le t`$ and the sum of their word degrees including the square is at most $`2u`$. Any number of products with this property can enter at any time. In particular one may take $`L=2u`$ with $`u,b`$ both polylogarithmic in $k$. A shared test is counted once. The proof makes every indicated inequality hold simultaneously. It does not charge the paths of a tree as separate physical gates.

## Integral populations

Use a small variant of the [signed population](histogram.md#a-signed-population). With $`j_i=2048i^2`$ put

```math
 n_0=-G/512,\quad n_2=G/2,\quad
 n_{j_i}=\left\lceil\frac{G}{512j_i^3}\right\rceil,\quad
 n_1=G-n_0-n_2-\sum_i n_{j_i}.
```

All are integers and $`n_1\ge G/2`$, using $`\sum_i 1/j_i\le1/1024`$ and $`t\ll G/1024`$. The rounding adds at most $`tm^2/2`$ to the upper estimate for the loss, so

```math
 b_g=\sum_j n_j g(j)
  \le -G/512+\frac{G}{1024}\sum_i\frac1{j_i}+\frac{tm^2}{2}
  \lt -G/1024.
```

The proof of [histogram positivity](histogram.md#one-group-and-the-effect-of-repeated-draws) applies unchanged. Before prescribing groups each positive count is at least $`G w_j`$ with the weights there, and $`|n_0|=G\eta`$. The interpolation leverage is at most $`3/8`$. Prescribing at most $t$ groups at the middle layer still leaves half of that layer and $`n_{\min}\ge256m`$. These were the only bounds on the counts in the proof of positivity.

## The surviving readings

Substitute the label bits in each signed reading from the modified histogram family and truncate to $`2u`$. Affine substitution does not increase degree. On any multiplier square in the initial test the loss acts as the same scalar $`2K b_g+\sigma\lt-1`$. This proves (1). In particular, merely reusing tighter and tighter expectation bounds on the whole loss cannot force a contradiction.

**Optional comparisons.** If any constant zero is flipped, one copy pair and an anchor can be chosen unchanged, since each orientation has $`m\gt t`$ copies and there are $`Gm\gt t`$ anchors. A padded mask of [step 2](hidden.md#completing-the-array) containing the flipped zero then hits at least three. With no flipped zero but some changed copy, pair the changed copy with an unchanged opposite and take an unchanged anchor. The two masks with and without the anchor incur total loss one, since the new pair sum is zero or two. With only an anchor change the corresponding one-anchor mask misses.

Each of these penalties pays at least $G$ before scaling. All auxiliary masks in the genuine list for $Y$, after any fixed change, have nonnegative losses on the relevant squares. Indeed each uses at most two underlying bits, so one can sum over their assignments with indicator squares, within degree $`u-1+2\le t`$. Each of the $G$ weight-two main masks after the change pays at worst $`-2/8`$ on squares by completing a square. The signed four-edge variation after any change is a constant of absolute value at most one. Consequently even the changed loss is at least $`3KG/4-1`$ on squares when a bit changes. The empty change gives equality in the comparison.

**A single test.** Put $`c_j=\sum_l n_l\binom lj`$, all integers. For a given inspection, refine each answer path by actually revealing the at most two underlying bits per new named row. This partitions the underlying cube into cylinders $E$, each fixing at most $`2b`$ bits. Omit empty paths. On $E$, denote the leaf polynomial evaluated at $c$ by $`v_E`$.

For each $E$ some family member fixes all its bits as prescribed. Its reading of $p$ is exactly $`v_E`$, by the empirical identities. If all family members have survived so far, validity on the current slice gives $`v_E\ge h`$ **for each cell separately**. For an integer test this implies $`v_E\ge\lceil h\rceil`$. For a separate profile inequality the leaf is constant without using $c$ and nonnegative already on actual assignments.

For any family member $P$ and any multiplier $f$ of base degree at most $u$, write $a$ for the applicable threshold. On the substitution,

```math
 P((p-a) f^2)
   =\sum_E(v_E-a)P(\mathbf1_E f^2)
   =\sum_E(v_E-a)P((\mathbf1_E f)^2)\ge0 .                             \qquad (2)
```

Here $f$ is also evaluated after substitution. In the first equality expand the leaf polynomial and replace aggregate factors by their constants successively. Each indicator has degree at most $`2b`$. The replacement is justified even if the leaf expression has a larger formal degree than the original test, as detailed below. In the last inequality the base degree is at most $`2b+u\le t`$. This proves induction without spending degree from one stage to the next. Each cell may use a different member to establish its bound. Equation (2) then keeps **every** member.

**Products.** For any product of at most $`L\le2u`$ acquired tests use the common refinement of just their inspections. Each joint cell fixes at most $`2bL`$ bits, and the collapsed coefficient is a product of nonnegative numbers. The last square in (2) has base degree at most $`2bL+u\le t`$. The expansion for the first equality uses monomials involving at most $`2uL+2bL+2u`$ groups, less than $`G-t`$. This suffices by [the conditional sum property](histogram.md#statement), which requires no square positivity at that expansion degree. All new product checks thus hold as well. A later expectation bound may rely on them.

**Branches and reuse.** The number of named rows paid in (2) is per test, with **no cumulative limit** for imposing valid inequalities. If an implementation instead splits the surviving set into branches by profile replies, follow any consistent assignment to the exposed bits. Restrict the family to members fixing these bits. When the path has fixed $`p_*`$ bits, each new cell consistent with the path can still be exposed provided $`p_*+2b\le t`$. Inconsistent cells have zero weight. The same proof applies at every prefix and on a shared continuation that keeps the incoming readings. Even a split by comparing a leaf expression to a threshold can be followed by taking the side containing its collapsed value after fixing the inspection replies. This last claim permits weak halfspaces and the stated integer rounding. It does not cover an arbitrary disjunction exhaustive only on actual words. There is no bound here for long paths that collectively fix more bits.

## What this excludes

At square degree and inspection budget polylogarithmic in $k$, even the product condition holds for sufficiently large parameters. All admissible exact histories leave a negative reading on a genuine input, including a strictly positive one. This rules out proving acceptance by emptiness in this class even with free generation, arbitrary real coefficients and arbitrarily many inequalities. Equivalently no improvement in the precision or ordering of these tests suffices. In contrast to the [previous depth bound](../cc-moment/depth.md) at `5c0f195b399e78dfb822b942487dcdad90201580`, the obstruction uses the information in a test and permits unlimited exact depth. It needs neither joint extension nor uniform control of mask directions on a forbidden input.

For an actual violation on $`Y^-`$, evaluation of the same word survives every expectation implication and every locally valid word test, including products, and follows its own replies under splitting. The original violation lies in the substitution. The opposing array is a check on the rule, and no coupling of decisions on the two inputs was used.

The full signed grid still permits arbitrary redesign. One important escape is a joint scalar reading of many differently exposed pairs that does not reduce to the allowed aggregates. Another is a separately justified inequality using global structure beyond the inspection. For instance knowledge of a particular group allows $`g(J_i)\ge0`$ on words. The mask in [the construction](hidden.md#making-and-moving-the-edges) is a short description once the centers have been chosen. The result imposes no hardness on finding them with a different selection rule. At an actual word, adaptive splits can also follow many bits in succession. There is no unrestricted size conclusion.

## Checks

[History.lean](History.lean) proves the scalar induction abstractly for any finite list. In `survives` one may take the cell type to be the full underlying assignments consistent with a fixed path, using a representative per joint cylinder for the weights and zero on the others. Exposure requires the value of the current test on an assignment, so only the bits on its single inspection path must be fixed. Earlier values on a refinement agree by evaluating the same assignment. The hypotheses include the empirical collapse, exposure, nonnegative weights and validity of each proposed bound. The two other lemmas check integer rounding and the indicator-square degree calculation. Use [the pinned command](histogram.md#verification-and-sources) with `History.lean`. All three axiom reports contain only `propext`, `Classical.choice` and `Quot.sound`. The Boolean substitution, construction, positivity and cell representation are hand arguments.

Run `python3 -B history.py` in this directory with [histogram.py](histogram.py) present. The [finite test](history.py) checks six integer populations, 342 scaled signs, two-query refinements on six bits, and a four-count residual moment matrix. These are arithmetic checks and do not exhaust the theorem. The prior comparisons and search limitations of [the histogram note](histogram.md#verification-and-sources) and [the pair construction](hidden.md#scope-and-comparison) apply. No priority or independent verdict is claimed.
