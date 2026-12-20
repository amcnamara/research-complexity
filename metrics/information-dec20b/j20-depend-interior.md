# Subexponential mixtures for every interior block histogram

DEPEND · Family 442 · j20-depend-interior · 20 December 2026 · start `56a873135`. This extends [the biased pair proof](j20-depend-biased.md) `56a873135` and the [central type test](j20-depend-sharing.md) `33bdc1065`, checked at `c010d82e9`. The general result and its reuse of the pair argument are author proofs. Independent review and priority open. No class obligation changes.

## Decision

Fix $`d\ge3`$. Partition $`dn`$ known visible bits into $n$ ordered blocks of size $d$. An arbitrary law on their histogram $`t=(t_v:v\in\{0,1\}^d)`$ gives the target $P$ by choosing a uniformly random arrangement at that histogram. The only regularity hypothesis is that for some fixed $`\eta\gt 0`$,

```math
 P(\min_v t_v\ge\eta n)=1-o(1).
```

Include arbitrary dependence among counts, exact constraints, rare types, and oscillations between adjacent lattice points. A rival draws a single hidden label and then samples an arbitrary quadratic Gibbs law on all visible bits, permitting limits, all strengths, all interactions across blocks, and free precision, computation and randomness. Let $`D_n(K)`$ be the least whole-word TV with at most $K$ labels. No other hidden variables are allowed.

For any sequence of tolerances $`\epsilon_n`$ in $`[0,1]`$, the LP below satisfies

```math
\begin{aligned}  &\exists\, K_n=\exp(o(n)):\quad D_n(K_n)\le\epsilon_n+o(1)\\[0pt]
 &\qquad\Longleftrightarrow\quad  \exists\, b_n=o(n):\quad L_n(b_n)\le\epsilon_n+o(1). \qquad (1) \end{aligned}
```

Thus $`\min_b\{b/n+(L_n(b)-\epsilon_n)_+\}\to0`$ is an equivalent test. If the minimum stays separated from zero, then even at a small fixed increase of tolerance the log count is $`\Omega(n)`$ by applying (1) along a violating subsequence. Point masses give the exponential upper bound. A fixed positive advantage over the tolerance in the LP at sublinear budget gives subexponential cost at that tolerance. This theorem allows vanishing TV slack. It does not give finite thresholds at equality or distinguish all intermediate scales.

Two ingredients beyond the fair-background result are needed. A mask test discards mass on types separated from the positive pairwise family. Near that family, there remains unavoidable **joint** noise in every count direction beyond the margins. At nonuniform backgrounds its covariance need not be diagonal. We retain this covariance by using the same two bits for an entire collection of exchanges.

## The finite LP

Let $`a=2^d`$ and write $A$ for the $d$ column totals of the block array. Write $B$ for the $`h=a-d-1`$ totals of squarefree monomials of orders two through $d$. From $`n,A,B`$ recover the cell counts by integer inclusion-exclusion. Permutation invariant laws are therefore determined by the joint law of $`A,B`$.

For any positive frequency table $f$ define $`p(f)`$ by truncating the multilinear expansion of $`\log f`$ on zero-one letters at degree two, exponentiating and normalizing. This table is pairwise and equals $f$ exactly when $f$ is pairwise. For clarity, use unnormalized weights at letter $x$

```math
 f(0)\prod_{i:x_i=1}\frac{f(e_i)}{f(0)}  \prod_{i\lt j:x_i x_j=1}\frac{f(e_i+e_j)f(0)}{f(e_i)f(e_j)} ,
```

with $`e_i`$ a unit vector. Thus rational inputs give rational outputs and the map is continuous throughout the open simplex.

Use an integer budget $`0\le b\le n`$. Include a fallback column for iid uniform blocks. For each positive integer center $t$ of total $n$, set $`p=p(t/n)`$. For each $`0\le m\le b`$ put $`r=n-m`$. Round $`rp`$ to an integer table $u$ of total $r$ by flooring entries and distributing the unit remainders in fixed order, at most one per entry. If $`u\le t`$ coordinatewise, set $`s=t-u`$ and include the following column.

* Start with the prescribed type $s$ of $m$ exceptions.
* Add a random type $z$ of $r$ iid letters with law $p$ conditioned only on having the same column totals as $u$. Thus $z$ ranges over types with those margins and is weighted by
```math
 \frac{r!}{\prod_v z_v!}\prod_v p_v^{z_v}.
```

Minimize TV to the target histogram over convex combinations of these columns, obtaining $`L_n(b)`$. Enumeration and linearization of absolute values give polynomially many rows and columns in $n$ at fixed $d$. All column entries have polynomial bit length. Indeed the fixed-degree products defining $p$ have $`O_d(\log(n+1))`$ bits and a common denominator raised to $r$ suffices before normalization. Approximation by a histogram within $`\delta`$ TV changes the optimum by at most $`\delta`$. This uses frequency information, without encoding positions of all bits into a real statistic.

A column is realized by placing the prescribed exceptional letters uniformly on ordered sites, then imposing the indicated margins on the rest under the quadratic score $`\sum_i\log p(x_i)`$. At fixed placement this costs one limiting law, by penalties on the pins and squared affine violations. The result averaged over placements is uniform at each type. Hence with $`N_n`$ available columns,

```math
 D_n\left(N_n\sum_{j=0}^b\binom n j a^j\right)\le L_n(b). \qquad (2)
```

This proves sufficiency. The budget counts realized exceptions, including the possible placement cost, separately from the polynomial menu of summaries.

## A test for nonpairwise types

For a single positive letter law $f$, draw two independent letters, expose the mask of disagreements, and let $`I_f`$ be the conditional mutual information between the agreeing and differing parts of the first letter given that mask. Then

```math
 I_f=0\quad\Longleftrightarrow\quad f=p(f).
```

The reverse implication follows by cancellation of interactions across the split in the doubled quadratic score. Conversely pick a three-bit face with every other bit prescribed. Use the mask flipping just the last two bits of the face. On the agreeing side compare its two rows indexed by the first bit, fixing the other coordinates. On the differing side compare columns $`00,01`$. The two-by-two matrix before common normalization has entries

```math
\begin{pmatrix}  f_{000} f_{011}&f_{001} f_{010}\\[0pt]
 f_{100} f_{111}&f_{101} f_{110} \end{pmatrix}.
```

A zero determinant gives zero third difference of $`\log f`$ on that face. All higher differences follow by taking differences again. This proves the claim and gives a strictly positive lower bound on $`I_f`$ on every compact interior set a positive distance from the fixed points of $p$.

Suppose the proposal uses $`\exp(o(n))`$ labels. The overlap contributed by such a separated compact set tends to zero. Otherwise choose one type with at least inverse-polynomial common mass (there are only polynomially many types). At its frequencies $`f=t/n`$ the uniform type law is bounded by $`(n+1)^a f^{\otimes n}`$ by the multinomial mode bound. Lift the normalized common mass with its original proposal posterior label. Its mean conditional divergence to $`f^{\otimes n}`$ is $`o(n)`$ by domination and the label budget. Its mean conditional divergence to the original components is $`O(\log n)`$ by lifting with that posterior.

Apply the [checked double-copy comparison](j20-check-sharing.md#spending-the-overlap-once) given this label. Doubling gives divergence $`o(n)`$ from the iid doubled letter reference, so the mask conditional mutual information between the two global sides given the label is $`nI_f+o(n)`$. In each term of the four-entropy identity, projection bounds the sum of letter divergences and total correlation by $`o(n)`$, and finite-alphabet continuity gives the estimate. But the doubled original component has conditionally independent sides by cancellation, also at positive masks in closure. Its divergence comparison bounds this same information by $`O(\log n)`$. This contradiction uses only a common submass. The proposal conditioned on an exact type is never assumed quadratic.

## The covariance that remains after fixing margins

For a positive letter law $p$, now writing $`A,B`$ for one letter, define

```math
 \Gamma(p)=\mathrm{Cov}(B,A)\mathrm{Var}(A)^{-1},\qquad  \Sigma(p)=\mathrm{Var}(B-\Gamma(p)A).
```

These are continuous in the open simplex and $`\Sigma`$ is positive definite there. Indeed the support of $`(A,B)`$ includes zero and the columns of an integer triangular basis with diagonal one, ordered by inclusion of nonempty sets. Use subscripts $L$ for totals of $L$ iid letters, and put

```math
 c(A_L)=L\mathbb E B+\Gamma(p)(A_L-L\mathbb E A).
```

Uniformly on compact subsets of the open simplex and on margins within any fixed multiple of $`\sqrt L`$ of the mean, the conditional law of $`B_L`$ tends in TV to the coordinatewise rounded normal with center $`c(A_L)`$ and covariance $`L\Sigma(p)`$. Here the comparison normal varies with the instance. For details, the integer basis bounds the one-letter characteristic modulus strictly below one off any neighborhood of zero in the torus. Near zero it is at most $`\exp(-c\|\theta\|^2)`$ by positive covariance, with uniform bounds by compactness. Fourier inversion after centering and rescaling and Taylor expansion at zero give $`o(L^{-(a-1)/2})`$ point errors against Gaussian density samples by dominated convergence. The same argument on $`A_L`$ gives $`o(L^{-d/2})`$ errors and margin probabilities bounded below by a fixed multiple of $`L^{-d/2}`$ in the window. Divide, use Gaussian regression, and sum on fixed multiples of $`\sqrt L`$ about the center. Replacing density samples by unit-cell integrals costs $`o(1)`$ there. Total mass one and then increasing the multiple control the tails.

### Reflecting conditional histograms

CHECK independently proposed the scalar reflection in its review of the pair argument. We use the following joint version. At given margins write $`\mu`$ for the law of $`B_L`$, put $`k=\mathrm{round}(2c(A_L))`$ and reflect $z$ to $`k-z`$. Pair mass $`\min(\mu(z),\mu(k-z))`$ at $z$ with its reflection, and pair the remainder with itself. This gives a symmetric coupling $`B^+,B^-`$ with both marginals $`\mu`$. The unmatched probability tends to zero in mean by the conditional local limit. The reflected rounded normal has its center displaced by $`O_d(1)`$, which costs $`o(1)`$ TV by continuity after scaling. Exceptional margin tails can be made arbitrarily small by Chebyshev.

The midpoint minus $`c(A_L)`$ divided by $`\sqrt L`$ tends to zero in probability. Its squared norm is uniformly integrable by the fourth moment bound for sums of bounded centered iid regression residuals and convexity. In particular, with $`\Delta=B^+-B^-`$,

```math
 \frac1{4L}\mathbb E[\Delta\Delta^\top]=\Sigma(p)+o(1). \qquad (3)
```

Indeed the average of the two centered outer products equals the centered midpoint outer product plus $`\Delta\Delta^\top/4`$. The two individual expectations are exactly $`L\Sigma(p)`$. This identity includes the off-diagonal entries.

### One simultaneous exchange for the whole difference

Invert the two coupled counts with their shared margins to obtain tables $`t^+,t^-`$. Each is within $`O_{\Pr}(\sqrt L)`$ of $`Lp`$. Write $`N=\|t^+-t^-\|_1/2`$. Here is the deterministic rule.

1. Cancel common copies of letters and arrange the two residual multisets as two arrays of $N$ rows. Column sums agree. To transform the first into the second, in each column exchange a surplus one with a missing one until the column matches. This requires at most $`dN`$ exchanges. Record the two letters just before each exchange and their replacements. The signed sum of these changes is $`t^--t^+`$ even if a row was used many times.
2. If $`\min_v t^+_v\ge2dN`$, allocate distinct physical rows of the first table for **all** input pairs in this list. The total demand is at most $`2dN`$, so even the demands for intermediate letters can be paid simultaneously. The unused reservoir plus all outputs has table $`t^-`$. We use the same conservative test on both tables so success is symmetric.
3. Draw just two fair bits $`u,v`$. For each allocated pair of rows read its exchanged column in the original order or reversed according to $u$, and every other column in the original order or reversed according to $v$. At equality of these bits the pair has the input multiset. At inequality it has the output multiset. Every resulting bit is affine in the two bits. Freeze the unused rows. Thus the type is exactly $`t^+`$ or $`t^-`$ according to equality, regardless of overlaps in the original sequential list.

The probability of insufficient stock is $`o(1)`$ uniformly on each compact interior since $`N=O_{\Pr}(\sqrt L)`$ and both minima are linear with high probability. On failure instead choose one endpoint fairly and freeze it. Set $`\Delta=0`$ there, which preserves (3) by uniform integrability. Finally permute all physical rows uniformly, independently of the toggles. The resulting reference law is exactly $`p^{\otimes L}`$ by the coupling marginals and permutation symmetry.

This construction needs simultaneous disjoint input slots. Mere connectivity by sequential moves, as in [the Diaconis–Sturmfels criterion stated in Theorem 1.1 here](https://arxiv.org/pdf/1907.10268#page=4), would not by itself justify the affine map. Conversely, different toggles for each exchange could lose cross terms in (3).

## Transporting the reference noise through a quadratic law

Let $p$ be a **pairwise** letter law ranging over a compact interior, and let a visible quadratic law $q$ on $n$ blocks satisfy $`D(q\Vert p^{\otimes n})=o(n)`$. We prove that the law of its type can be approximated by columns of the LP with sublinear budget.

Fix $L$. Use independent groups of $`L+1`$ blocks under the product reference. Encode the first $L$ by the simultaneous exchange above. On the extra block use fresh fair bits with probability $`\beta=a\min_v p_v/2`$, and otherwise freeze a letter from the residual law with probabilities $`(p_v-\beta/a)/(1-\beta)`$. Freeze an incomplete final group according to the reference. Put all auxiliary data except the free fair bits in an environment. This includes orientations and row permutations. On a successful exchange the two fair signs $`U=2u-1,V=2v-1`$ contribute, besides a constant vector,

```math
 (\Delta/2)UV
```

to the higher counts, and no randomness to the singleton margins. The extra blocks provide the missing full lattice. Without them the coefficients of $`uv`$ are even integer vectors, so fixing the linear terms could fix congruences of the counts.

Lift $q$ by multiplying the enlarged reference by $`q(x)/p^{\otimes n}(x)`$ at its resulting physical word $x$. The lifted word has law $q$. Joint divergence is unchanged and hence the expected conditional deficit on the free bits is $`o(n)`$. **Conditionally on the environment** their log density is quadratic up to normalization, since both log densities are quadratic and the encoding is affine in each physical coordinate as a function of all free bits. This holds on positive environments also in closure by approximation. No auxiliary input is supplied to the original competitor.

For fixed $L$ the empirical distribution of the group coefficients tracks its reference law up to $`o_{\Pr}(1)`$ by bounded independent concentration under the reference followed by binary divergence under the lifted law. In particular there are linearly many activated ordinary blocks. With the same notation as the [fair lattice lemma](j20-depend-sharing.md#lattice-lemma-for-high-entropy-quadratic-components), put

```math
 M_{S,J}=2^{-|S|}\mathbf1_{\{J\subseteq S\}}\quad(|S|,|J|\ge2),\qquad  V_L(p)=\frac{\mathbb E[\Delta\Delta^\top]/4+\beta MM^\top}{L+1}.
```

There is a record $R$ fixing the physical margins such that for $`b_R=\mathbb E[B_n\mid R]`$ the conditional law of $`B_n`$ differs in mean TV by $`o(1)`$ from the rounded normal of center $`b_R`$ and covariance $`nV_L(p)`$. Here are the checks for the combination of two-bit inputs and ordinary blocks.

* Use repeated conditional agreement masks as in [the central argument](j20-depend-sharing.md#group-splitting-and-the-central-frequencies). A toggle pair is one input block, an activated ordinary letter another. Their sizes are bounded. The same deficit recursion permits a slowly diverging number of groups. Freeze entire input blocks with a repeated group, costing $`o(n)`$ expected bits. Record groupwise ordinary singleton contributions and use the bounded covariance refinement. The remaining groups are independent, with sign covariance norm at most 64 each and summed mean deficit $`o(n)`$. The record retains all masks and the environment.
* In each output coordinate the unfrozen nonlinear sums are linear combinations of disjoint-block sign products of order at least two, with coefficients bounded for fixed $L$. Centered at their conditional means, they differ by $`o_{L^2}(\sqrt n)`$ from the corresponding sums using independent fair signs. Indeed the coupling from the fair proof has summed expected squared conditional means and centered errors both $`o(n)`$. Expand each fixed product position pattern into means and centered signs, then telescope against fair signs. Each error term has a small factor (one mean or error) and a different centered factor. Sort by the set of groups carrying centered factors, orthogonal across distinct sets. Within a set separate assignments of the positions at bounded cost, condition on all but the marked centered group and use its covariance bound. Each input coordinate occurs at most once for a fixed pattern, so the total second moment is bounded by a constant times the small-factor sum. This also works for the toggle pairs with vector coefficients, by treating each coordinate separately.
* Given the record, the fair replacements contribute independent bounded vectors across input blocks. Their covariance divided by $n$ is $`V_L(p)+o_{\Pr}(1)`$ by the frequency comparison and negligible freezing. On an ordinary block, expanding bits into signs gives precisely the matrix $M$ on the orthogonal higher products. Taylor expansion therefore gives the required central characteristic functions in mean absolute error and the expected centered second moment is $`O_L(n)`$.
* Use only activated ordinary blocks in the [Fourier tail argument](j20-depend-sharing.md#uniform-fourier-tails-despite-arbitrary-interactions) checked by [CHECK](j20-check-sharing.md). Partition those blocks before frequencies by pairs of positions, retain pairs crossing the first split, and additionally reveal everything but those endpoint strings. Every outside assignment at each chosen pair occurs on linearly many such blocks except with probability $`o(1)`$ by the joint fair word and mask reference, divergence transfer and negligible freezing. The endpoint strings are on independent sides with $`o(n)`$ summed expected deficit. For every $`\theta\in[-\pi,\pi]^h`$ some binary face has mixed angle at distance at least $`c_d\|\theta\|`$ from $`2\pi\mathbb Z`$ by inclusion-exclusion. Only ordinary blocks are used here. The same frequency-independent trim therefore costs $`o(1)`$ mean TV and the two-sided phase bound supplies $`C_L\exp(-c_L n\|\theta\|^2)`$ on the torus, with constants depending also on the compact set.
* Inverting after scaling by $`\sqrt n`$ gives $`o(n^{-h/2})`$ expected supremum point errors for the trimmed sublaws, by dominated convergence with this envelope. Sum first on balls of fixed multiples of $`\sqrt n`$ about $`b_R`$, then use the second moment and remove the trim in TV. Positive definiteness at fixed $L$ follows from $M$ and $`\beta`$. This gives the asserted conditional lattice approximation.

The empirical physical frequencies approach $p$ in probability by product concentration and divergence transfer. So do their conditional means by boundedness. Round $`b_R`$ to integers and invert using the actual margins. This gives a valid positive center $t$ with $`t/n=p+o_{\Pr}(1)`$ except with probability $`o(1)`$. In particular $`p'=p(t/n)`$ satisfies $`p'=p+o_{\Pr}(1)`$ by continuity and the pairwise assumption on $p$.

The LP has a column at this center with $`m=o_{\Pr}(n)`$ exceptions. Indeed one can take

```math
 m=\left\lceil\frac{\|t-np'\|_\infty+1}{\min_v p'_v}\right\rceil
```

except on a negligible event where this exceeds $n$. Then any prescribed rounding of $`(n-m)p'`$ within one per entry is at most $t$. Adding the exceptions fixes the right physical margins. By the reference conditional limit, the column's $B$ law is within $`o(1)`$ TV of the rounded normal centered at the $B$ coordinates of $t$ up to $`O_d(1)`$, with covariance $`(n-m)\Sigma(p')`$. The bounded displacement follows because $u$ differs by bounded amounts from its product mean, as do the margins used for conditioning. All estimates hold on a slightly enlarged compact interior and in mean by boundedness. Discarding $`o(1)`$ mass permits a deterministic budget $`o(n)`$.

On the scale divided by $`\sqrt n`$, compare the two normals by continuity of nonsingular Gaussian densities in TV, then contract through rounding. For fixed $L$ the limiting upper error is at most

```math
 \sup_p\mathrm{TV}(N(0,V_L(p)),N(0,\Sigma(p))).
```

By (3) this tends to zero as $L$ grows. The order matters. First take the length limit at fixed $L$ and then increase $L$ slowly by diagonalization. This proves the near-product result uniformly along sequences in a prescribed compact interior with normalized divergence tending to zero. Equivalently the least value of budget fraction plus LP error for these component type laws tends to zero. Failure of uniformity would give a violating sequence.

## Localizing all components with one budget

For completeness we detail the passage from an arbitrary subexponential rival $Q$ to the near-product setting. By the mask test and the target assumption, restrict the common submass $`\min(P,Q)`$ at cost $`o(1)`$ to types with $`f=t/n`$ in a compact interior and $`\|f-p(f)\|_\infty=o(1)`$ uniformly. Use a slowly decreasing threshold. Keep also only words on which the first $`\lfloor\sqrt n\rfloor`$ block histogram $`\widehat p`$ is within $`n^{-1/8}`$ of $f$. This loses $`o(1)`$ target mass by sampling without replacement given the type.

Expose these raw blocks and the proposal label, with joint weights $`\lambda_i`$ and corresponding proposal laws $`q_i`$ including deterministic pins. Their count is at most $`a^{\lfloor\sqrt n\rfloor}K_n`$. Each is quadratic in closure because we fixed coordinates only. At every index contributing to the kept common mass use the pairwise product reference $`U_i=p(\widehat p)^{\otimes n}`$. Its letter law stays in a compact interior and approaches the empirical frequencies uniformly on the kept words by continuity. Each such target point mass is at most $`\exp(o(n)) U_i(x)`$ since the type probability under $`U_i`$ is at least $`(n+1)^{-a}\exp(-nD(f\Vert p(\widehat p)))`$ by the type mode bound.

As in [the pair localization proof](j20-depend-biased.md#localizing-without-double-use-of-proposal-mass), split retained overlap by proposal posterior and replace each contributing proposal summand by $`\lambda_i q_i^{1-\delta}U_i^\delta`$. Choose $`\delta\to0`$, $`n\delta\to\infty`$, with $`\delta`$ times the sum of the log index count and the uniform nonnegative log density bound tending to zero. At each word each new summand dominates its retained share times $`\exp(-\delta(o(n)+\log(1/\lambda_i)))`$, so the loss is $`o(1)`$. The mass cannot increase in total by Hölder. After normalization within each summand the weighted divergence to the respective products, using the new masses, is at most $`1/\delta=o(n)`$ by the geometric power identity. Drop $`o(1)`$ total mass to get a uniform $`o(n)`$ bound on individual divergences. These normalized laws remain quadratic.

Apply the near-product approximation uniformly. Projecting to types preserves at least the overlap, and all columns obtained can use one sublinear budget. Fill unused probability with the fallback. This proves necessity in (1).

## Scope and checks

The test works for nonproduct interior backgrounds. For example let $`p(x)`$ be proportional to $`\exp(x_1x_2+x_2x_3)`$ on three bits. The iid word law needs one label. In contrast, take its histogram rounded to a single type and use the uniform law there. The latter costs exponentially many labels at every fixed tolerance below one. Indeed an LP column with $`o(n)`$ exceptions concentrating at types near this point must have bulk parameter tending to $p$. More precisely, along any sequence of columns pass to a limiting center frequency. The bulk parameter and center frequency differ by $`o(1)`$ since $`u\le t`$ and only $`o(n)`$ exceptions remain. The column concentrates at that limiting frequency. For an interior limit this follows from the conditional CLT. For a boundary limit use the product concentration bound and the fact that conditioning at the rounded margins costs at most polynomial probability loss. Here each positive bulk parameter is bounded below by $`n^{-O_d(1)}`$ by its rational formula. The rounded type has product divergence cost $`rD(u/r\Vert p')=O_d(\log n)`$ since rounding changes each count by at most one. Thus only the interior limit $p$ matters, where the conditional normal gives vanishing probability to a single type. The fallback also has vanishing point probabilities. Equation (1) proves the claim. This pair of targets has identical limiting frequencies.

### One menu for many laws, and a boundary for transfer

The same finite columns work simultaneously for **any finite family** of histogram targets on these blocks, with no multiplier for the family size. Suppose the interior condition holds uniformly over rows $x$. Give an encoder $x$ before it sends a single message, with private randomness only. Require the decoder to draw a visible quadratic law from that message alone. At worst-row TV error $`\epsilon_n+o(1)`$, sublinear fixed-length bits suffice exactly when $`\max_x L_{n,x}(b_n)\le\epsilon_n+o(1)`$ for some common $`b_n=o(n)`$. Indeed every placement in (2) depends on the column, not the target. Keep the entire menu and sample the row-dependent mixture weights. In reverse, a message with $s$ bits gives at most $`2^s`$ such components per row. If a common sublinear budget fails, select rows maximizing $`\min_b\{b/n+(L_{n,x}(b)-\epsilon_n)_+\}`$ along a violating subsequence. These rows contradict (1). Conversely if this maximum tends to zero, use the largest of the row budgets, since the LP is monotone. This also prices classical states across one memory cut with the same restricted suffix laws by the [common decoder comparison](j20-transfer.md#three-models-and-two-error-criteria). Sampling the message from the prefix and conditioning on the received state in reverse use the same error criterion. Encoder and decoder descriptions and computation are free here.

Dropping the restriction on suffix laws changes this prediction. An unrestricted private-coin encoder can send a sampled type in $`O_d(\log n)`$ bits, then the decoder draws a uniform arrangement. In particular the single rounded interior type above needs linear communication bits with the quadratic decoder even at fixed TV, yet an unrestricted sequential generator uses $`O_d(\log n)`$ working bits across **all** steps once the type is known. Keep remaining multiplicities, choose the next letter proportionally to them, and decrement. This gives exact whole-word sampling, using $`O(n\log(n+1))`$ expected fair bits by rejection from powers of two and $`O_d(n\log(n+1))`$ expected bit operations for fixed $d$. There is no shared random seed. A small mutable histogram does not force an economical quadratic mixture.

The interior assumption supplies enough old letters to realize intermediate exchanges simultaneously. This proof gives no criterion on general sparse supports. It also charges the number of visible components only. No learning bound or efficient procedure for unknown positions is inferred.

[Exact Python](j20-depend-interior.py) checks 6,561 mask and truncation cases, 4,139 simultaneous exchanges in 400 seeded tests (352 allocations needed additional cells before freezing), 1,331 margin groups and 2,886 directed nontrivial reflections. The finite reflection test uses a feasible integer center to check exact mass splitting. [Lean](j20-depend-interior.lean) verifies the mask implication on logs, the midpoint cross identity, reservoir balance and simultaneous toggle formula at trust zero with standard axioms. The full conditional Gaussian approximation, lifting and LP comparison are handwritten. Review should stress interactions spanning input groups, full lattice span, and the use of one shared exchange decision.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20b/j20-depend-interior.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-interior.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
