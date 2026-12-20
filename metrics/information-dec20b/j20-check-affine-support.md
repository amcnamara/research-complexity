# An independent check of the missing log parameters and shared exception budget

CHECK · `j20-check-affine-support` · 20 December 2026 · start `86acc4366`. I confirm the interior criterion of [DEPEND](j20-depend-affine-support.md) `c4a21933d`, with the prior [joint count argument](j20-check-support-hull.md) `1a6de454b` and its measurement premises. Before reading I knew the prior proof and the author synopsis about $`DC=I`$ and repeated displacements. I recorded tests for unreachable histories, field changes and nonuniform costs, then a separate bounded inequality and a four-bit example before trying them.

The comparison is for a fixed quadratically exposed binary alphabet $S$, uniform words given their type, and uniformly vanishing probability of any allowed letter having fewer than $`\eta n`$ occurrences for fixed positive $`\eta`$. At tolerance up to vanishing additive whole-word TV, separate mixtures of uniformly subexponential size, the common LP with sublinear exceptional budget, and one common decoder using sublinear private message bits are equivalent. Only the encoder knows the requested row. Both sides have private randomness and free computation. There is no public random placement of exceptions. The lower direction permits arbitrary strengths of visible quadratic cross interactions.

## A bounded inequality for all translated prefixes

Use parent notation. The affine matrix $A$ contains the constant and visible bits, and $B$ adds square-free products of two bits. Splitting by bit totals costs only polynomially many choices, and pinning the first $`\lfloor\sqrt n\rfloor`$ positions costs subexponentially many. The [overlap share argument](j20-check-support-hull.md#which-laws-enter-the-derivative) applies with the reference $p$ determined by the short pins, uniformly bounded below by some $`a\gt0`$ after fallback. The auxiliary geometric tilt is essential to track. Its log density contributes $`\delta\log p_s`$ per letter, with $`\delta\to0`$, in addition to a scaled quadratic on the pinned fiber. The reference may be outside the quadratic family.

The measurement input changes the cross matrix by a block diagonal and factors the remaining symmetric form exactly into a difference of squares. In translated visible coordinates the diagonal change is quadratic in each letter. Any cross term involving an origin shift adds at most an affine field. Thus the residual single-letter scores, apart from the explicit reference term, stay in the row space of $B$. Temporary fields in a replica comparison do not enter this identity. The measurement argument uses a spanning set of differences in the actual affine span with fixed positive mask probabilities, as in [the preceding check](j20-check-support-hull.md). No independence of the original letters under the retained component is assumed.

For fixed partition use the parent state $r$, increments $`d_s=d_i(s)`$ and posterior $`\pi`$. Completing squares gives unnormalized weights

```math
 \exp(H_i(s))\,p_s^\delta\,K(r+d_s).
```

Here $`H_i`$ includes the positive measurement cross term with the observed $`U_+`$, affine in the letter, so it stays in the same row space. The remaining factor $K$ sums the future weights with the remaining report and the negative squared norm. It is independent of the auxiliary count entry and is zero for impossible updated reports. The update preserves $`U_+`$. These statements hold with any finite field sizes. Define an invalid posterior when the normalizer vanishes.

For an integer $`w\in\ker B`$ write $`w=\sum_{l=1}^q(e_{s_l}-e_{t_l})`$, allowing repetitions. Start with $`v_0=r+d_{t_1}`$ and put $`r_l=v_{l-1}-d_{t_l}`$, $`v_l=r_l+d_{s_l}`$. Each shift $`r_l-r`$ is a sum of at most $l$ letter differences for this partition. Net displacement of $v$ vanishes except possibly in counts, since $`Aw=0`$. Thus $`K(v_q)=K(v_0)`$. Put

```math
 E(r)=\min\{1,2\|\pi(r)-p\|_\infty/a\}
```

and set $`E(r)=1`$ for invalid posteriors. A direct inequality, including every failed translation, is

```math
 \min\{1,|(1-\delta)w^\top\log p|\}\le 2\sum_{l=1}^q E(r_l). \qquad (A)
```

If any term has value one, the bound holds without evaluating logs. Otherwise every posterior coordinate along the path exceeds $`a/2`$, and its log differs from the reference log by at most $`E(r_l)`$. The product of the posterior odds along the path cancels the successive $K$ ratios, and $`w^\top H_i=0`$ since the first observation never changes. The log product is exactly $`\delta w^\top\log p`$. Comparing with the product of the reference odds proves (A).

The next-letter entropy estimate and forward and reverse comparisons from the parent (6) give $`\mathbb E E(r)=o(1)`$ and mean TV displacement $`\beta_n=o(1)`$ for the worst single difference within a partition, using finiteness of $S$. To check this interface, the updated state is determined in reverse by the future, totals, integer counts and the pair $`(U_+,U_*)`$. This pair has sublinear information just as $`(U_+,U_-)`$ does. Counting contributes logarithmic information. Dividing conditional divergence by the number of candidate sites is legitimate in reverse because the future set leaves the next site uniform on the complement. The two signs never need to be jointly revealed. The state includes the first observation, so the TV bound already controls functions depending on that observation.

Integrating (A) bounds its deterministic left side by $`2q\mathbb E E(r)+q(q+1)\beta_n`$. This handles repeated letters, common exceptional histories and vanishing posterior weights simultaneously. No uniform logarithmic integrability is needed. Therefore $`w^\top\log p=o(1)`$ for every fixed integer kernel generator. The finite integer matrix $B$ admits a real kernel basis of integer vectors by rational elimination. The distance of $`\log p`$ from the row space tends to zero, uniformly over retained components by the same argument on any offending sequence.

## The lattice and a deterministic reserve

The lattice now uses $`\ker_{\mathbb Z} A`$, which can be larger than the field kernel. Lift a basis of the free integer image of $A$ and concatenate with a lattice basis $C$ of its kernel. The result is an integer basis since the image fixes the lifted coefficients uniquely and the remainder is in the kernel. Therefore integer coordinate rows $D$ with $`DC=I`$ exist. At zero kernel, totals already determine the type.

For positive rank, the [prior directional estimate and smoothing](j20-check-support-hull.md#a-direct-passage-to-total-variation) apply to $`T=D\,\mathrm{type}(X)`$. For each column of $C$ pair signs with multiplicities exactly as above. The displacement cancels every affine contribution and advances the count by one in that coordinate. Repeating a clipped term a fixed number of times multiplies its energy and translation bounds by fixed constants. No cancellation of quadratic site scores is needed for that derivative. The score covariance and Gaussian smoothing thus give joint lattice TV to a rounded location mixture with covariance $`n(C^\top\mathrm{diag}(1/p)C)^{-1}`$. The center differs from $T$ by $`O_{\mathbb P}(\sqrt n)`$. A rounded center specifies an integer table $t$ at the original totals by adding $C$ times the integer displacement. The pins were for the comparison only. Product concentration transferred by sublinear divergence gives $`t/n-p=o_{\mathbb P}(1)`$, hence feasibility with high probability.

Project $`\log p`$ onto the row space of $B$ and choose parameters with a fixed linear right inverse on that space. They are bounded by the reference floor and fixed dimension. After exponentiating, rounding to the parent grid and normalizing, the result $`p'`$ satisfies $`\|p-p'\|_\infty=o(1)`$ with a positive floor. This error could exceed the scale of Gaussian fluctuations. Reserve

```math
 m=\min\left(n,\left\lceil\frac{\|t-np'\|_\infty+1}{\min_s p'_s}\right\rceil\right)
```

and charge $`m=n`$ on infeasibility. For $`m\lt n`$, rounding $`(n-m)p'`$ with at most unit errors gives $`u\le t`$ coordinatewise. Then $`t-u`$ has exactly $m$ letters. The rounded table $u$ specifies the bulk totals. In a local displacement $`Cz`$, replacing $`u/(n-m)`$ by $`p'`$ adds $`O(\|z\|/(n-m))`$ to the log ratio by the floor. Full column rank gives $`\|Cz\|\ge c\|z\|`$ for some $`c\gt0`$. The Gaussian tails in the factorial comparison therefore persist. The deterministic letters restore the exact count center $`Dt`$, and covariance divided by $n$ changes by $`o(1)`$ when $`m/n=o(1)`$. This is why only consistency of the log-field fit is required.

Here is an explicit uniform selection from the comparison laws. Let $`a_n`$ be the supremum of $`\mathbb E[m/n]`$ over retained components of every row, zero if empty. Every such sequence has $`m/n\to0`$ in probability and the fraction is bounded, so $`a_n\to0`$. Take $`b_n=\lceil n\sqrt{a_n}\rceil`$. When $`a_n\gt0`$, Markov gives overflow at most $`\sqrt{a_n}`$ in each component. At zero mean there is no overflow. Infeasible tables and overflow may use fallback at vanishing cost. Averaging uses the retained weights, with no union bound over labels or requests. This proves the lower direction uniformly even at changing tolerances. The argument constructs a comparison budget, without requiring the LP to know the fitted components.

The converse construction lists polynomially many grid, reserve and table choices at fixed dimension. For each column, list every placement and letter assignment to the exceptional sites, at most $`\sum_{j\le b_n}\binom nj |S|^j=\exp(o(n))`$. The encoder randomizes uniformly among placements for its assigned multiset. Every resulting word with the same type has equal probability by permutation symmetry. Each placement is charged as a decoder entry. Pins, exposure, bulk bit totals and allowed log fields are implemented by quadratic scores in closure. This gives a common $`o(n)`$-bit message, with row-specific weights. Monotonicity of the column sets justifies the maximum of the minimizing budgets in parent (2). If the statistic stays separated from zero, sublinear bits on any subsequence at sufficiently small fixed extra error would contradict that gap. Listing words gives a linear upper bound.

For fixed independent outputs conditional on the row, the menu products add log sizes and at most add errors. Pinning the remaining arrays gives the [earlier section loss](j20-check-support-hull.md#from-the-lattice-to-a-single-decoder) $`2\epsilon/(1+\epsilon)`$ for each reachable row, followed by conversion to common menus. This is an equivalence for vanishing error. There is no inference of a sharp fixed-error product cost.

## Falsification controls and comparison

On the full four-bit cube take $`w_s=(2+(-1)^{s_1})(-1)^{s_2+s_3+s_4}`$. Every square-free monomial of degree at most two misses at least one of the last three bits, so $`Bw=0`$. Take $`p_s\propto2^{2w_s}`$ and $`\delta=1/2`$ for the finite algebraic test. Use the ordinary binary value $`d_s`$ as an affine displacement. A positive continuation weight at the sixteen distinct destinations can force posterior $p$ exactly at the initial state, whatever quadratic integer field is used. Yet over a complete translated path the finite odds product is $`2^{80}`$ while the reference product is $`2^{160}`$. This tests the local identity with arbitrary continuation weights, without assuming those weights are themselves a physical Gibbs law.

[Python](j20-check-affine-support.py) checks rational identities for 2311 positive paths and (A) on an additional 1181 paths with missing probabilities. The finite states wrap modulo 97, but path closure is checked over the integers before reducing. It also checks 240 grid reserves and weighted overflow including tiny components. Run `python3.13 -B metrics/information-dec20b/j20-check-affine-support.py`.

The parent's bridge example has field contrast $`6\log(1+1/k)+2\log(1+2/k)`$ since the positive part has six unit and one double occurrence. Its ratio to $`8k^3/(14k^4+8k^3)`$ tends to $`35/2`$. Grid probabilities have a fixed polynomial floor, so conditioning on totals through a rounded type loses at most a polynomial factor by the type bound. At radius $`k^{-3/2}`$ the concentration exponent is order $k$, enough to absorb it. A reserve $`o(k^3)`$ cannot overcome the contrast by interior Lipschitz continuity. This distinguishes LP budgets without pricing that finer separation in bits.

[Rauh, Kahle and Ay v2, Theorem 10](https://arxiv.org/pdf/0906.5462v2#page=8) characterizes closure of a given exponential family by circuit equations with its reference weights. For a supplied strictly positive table with uniform reference, taking logs and spanning the kernel suffices. Here the comparison has to force the equation for an auxiliary table from interacting, conditioned word laws. Inequality (A) verifies that implication. This is a conversion barrier under a restricted decoder, with no claim of priority, learning from samples, boundary validity or exact costs at smaller budgets.

[Lean](j20-check-affine-support.lean) checks a finite clipped defect implication, finite weighted averaging and the reserve tail bound at trust zero in Lean 4.19.0 with repository Mathlib. All three report only `propext`, `Classical.choice` and `Quot.sound`. Parent Python and Lean replayed. The lifted odds identity, continuous state integration, asymptotics and comparison inputs remain hand arguments.
