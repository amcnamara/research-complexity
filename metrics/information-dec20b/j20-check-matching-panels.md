# Adaptive sign panels and the containment premium

CHECK · `j20-check-matching-panels` · 21 December 2026 UTC · start `3946e4f00`. **Confirmed** the detection result in [VALUE `42ee70940`](j20-value-matching-panels.md). I knew the ticket, earlier single-triple detection and weak sampling checks. I tested repeated use of one vertex, selection by the current likelihood tensor, and the simultaneous bound on both projection ranges. My proof uses an exponential square estimate and a truncated first contraction in place of (5) and (7).

Set $`n=3m`$ and $`k=\lfloor\sqrt n\rfloor`$. Test fair independent signs against a fixed unknown perfect matching of independent triple blocks with density $`1+\epsilon_e\chi_e/2`$ relative to fair signs on each block. Here $`\chi_e`$ multiplies the three signs and $`\epsilon_e=\pm1`$. One query chooses at most $k$ vertices before a fresh word and receives their signs. Private randomness and computation are free. A deterministic cap giving both error probabilities at most $`1/3`$ costs $`\Theta(k\log k)`$ words. Replacing the response by exact containment costs $`\Theta(k)`$ queries.

## Stopping and dependence

For the lower bound take known parts of size $m$, uniform independent matching permutations into parts two and three and positive signs. Let $`T=o(k\log k)`$ and include the algorithm's private coins in the history. Stop applying each true tilt after $`\tau=\lfloor0.001\ln k\rfloor`$ inclusions. A proper triple marginal is fair and contained true edges are disjoint. Against fair replies the stopped likelihood is therefore the product over matching edges of $`L_e`$, the product of their first at most $`\tau`$ tilt factors along this very path. Always $`k^{-0.001}\le L_e\le k^{0.001}`$. This pointwise likelihood weights the uniform matching prior.

For completeness, prescribe up to $k$ feasible edges. For any remaining candidate $e$, the cyclic switch on three residual edges of the parent sends each endpoint of $e$ to a distinct new edge and each pair of ordered peers to a distinct image. From that image identify the three rows by which endpoint they carry, then undo the cycles. The weight ratio is at least $`k^{-0.006}`$. Counting $`\Theta(m^2)`$ choices bounds conditional inclusion by $`O(k^{0.006}/m^2)`$, also with one more prescribed edge.

Given inclusion of $e$, the expected number of previously touched peers in the residual matching is thus at most $`O(Tk^3 k^{0.006}/m^2)=o(m)`$. For each new edge even a fixed repeatedly queried endpoint has at most $`Tk^2=o(m^2)`$ touched pairs. For a fixed matching the ordered peers map injectively to the pair of other endpoints of that new edge. Thus a fraction $`1-o(1)`$ of choices averaged under the conditional matching law avoid every touched peer and image edge. On these choices the multiplier is exactly $`1/L_e`$. Using injectivity again gives
```math
 \Pr(e\in F\mid\text{history and prescriptions})\le C L_e/m^2.
```

For the next panel write $D$ for its number of active true edges, where active means strictly below the stopping count. Repeated prescription gives $`\mathbb E\binom Dj\le (C k^{3.001}/m^2)^j/j!`$. Group the conditional likelihood's Walsh coefficients by union of selected vertices. For degree $`3j`$ the coefficients are nonnegative and their sum is $`2^{-j}\mathbb E\binom Dj`$. The sum of squares is bounded by the square of that sum, including all collisions of different matchings. Therefore the conditional chi-square to fair is $`O(k^{-1.998})`$. Relative entropy adds conditionally, giving TV $`o(1)`$ for the entire stopped transcript.

## Independent uniform estimate on the fair path

Let $S$ be the maximum trilinear norm (three unit Euclidean tests) of the likelihood tensor restricted to at most $k$ vertices per part, over all prefixes. The predictable tensor $`H_t`$ is its pre-update value on active cells of the chosen panel and zero elsewhere. Entrywise nonnegative domination bounds its norm by $S$, by testing with absolute vectors. Each update is half of $`H_t`$ modulated by fresh independent sign arrays along the three modes. Sharing signs within one mode is essential.

Use an internal Euclidean $`k^{-2}`$ net on each support in the unit ball restricted by $`\|x\|_\infty\le k^{-0.496}`$. The total log size including supports and triples of tests is $`O(k\log k)`$. Removing larger coordinates loses at most $`k^{0.496}`$ in one-norm by the unit square sum. Rounding adds at most $`k^{-1.5}`$. Against any likelihood tensor the total contraction error is at most $`3 k^{1.001}(k^{0.496}+k^{-1.5})=o(k^{1.5})`$. Set $`p=\lceil k\ln^2 k\rceil`$ to dominate this log size and $T$.

For any fixed matrix $A$ and fair independent sign vector $u$,
```math
 \mathbb E e^{s\|Au\|^2}\le e^{2s\|A\|_F^2},\qquad s\ge0,\quad 4s\|A\|_{\rm op}^2\le1. \qquad (a)
```
Insert a standard normal vector $g$ via $`\exp(\sqrt{2s}\,g^\top Au)`$, average signs first and bound cosh by its Gaussian counterpart. Integrating over $g$ gives the product of $`(1-2s\sigma_i^2)^{-1/2}`$ over singular values. Use $`-\ln(1-t)\le2t`$ for $`0\le t\le1/2`$. This works conditionally on the complete past.

### Principal projections

For each mode retain the left singular vectors of the associated flattening with singular value at least $`k^{1.47}`$. Frobenius and maximum row norms are at most $`k^{1.501}`$ and $`k^{1.001}`$. Thus each retained frame $`V_t`$ has at most $`k^{0.062}`$ columns, each with maximum entry at most $`k^{-0.469}`$. Let $`U_t`$ multiply its rows by the fresh signs. For fixed net $x$, use (a) with $`A=V_t^\top\mathop{\mathrm{diag}}(x)`$. Its squared operator norm is at most $`k^{-0.992}`$ and its squared Frobenius norm at most $`k^{0.062-0.992}`$. Iterating with $`s=k^{0.992}/4`$ and taking the exponential tail at log cost $p$ gives, simultaneously on every net,
```math
 \sum_t a_t^2\le 2T k^{0.062-0.992}+4p k^{-0.992},\qquad a_t=\|U_t^\top x\|.
```
This is $`O(k^{0.070}\ln^2 k)`$. Terms with $`a_t\le k^{-0.1}`$ contribute $`o(1)`$ to the cubic sum.

Condition just before the later update for two different times. The inner product of any pair of columns has subgaussian variance proxy at most $`k^{-0.938}`$ even on identical supports. With high probability every such product is bounded by $`k^{-0.4}`$ by a polynomial union bound. Hence the cross-frame operator norms are at most $`k^{-0.338}`$. For any $l$ frames their concatenated Gram matrix has norm at most $`1+l k^{-0.338}`$, by summing cross terms and applying Cauchy to the block norms. At $`l=\lceil k^{0.22}\rceil`$ the bound is $`1+o(1)`$. This rules out $l$ terms above $`k^{-0.1}`$, and on all such terms the square sum is at most $`1+o(1)`$. Thus $`\sum_t a_t^3\le1+o(1)`$. Hölder across modes bounds the absolute sum of principal contractions before the update factor by $`(1+o(1))S`$.

### Three residuals

Telescope the three projections. Each residual has Frobenius norm bounded by the original and flattening operator norm at most $`k^{1.47}`$ in the mode where the discarded projection acts. Earlier projections act as right contractions in that flattening. Multiplying all three modes by their respective test coordinates scales both bounds by at most $`k^{-1.488}`$. Write $`F=k^{0.013}`$ and $`D=k^{-0.018}`$ for the resulting bounds.

Expose the distinguished mode's signs first for this estimate. The resulting matrix $B$ has vectorization given by the transposed flattening applied to those signs. By (a) with $`s=1/(4D^2)`$,
```math
 \Pr(\|B\|_F>R\mid\text{past})\le e^{-p},\qquad R^2=2F^2+4pD^2.
```
Replace $B$ by zero on failure. A union bound over times, residuals and tests gives no replacement with high probability. For the modified process, conditional on this first exposure, the other two sign vectors $`u,v`$ are independent. Averaging over $v$, then applying (a) to $`B^\top u`$ at $`s=1/(8R^2)`$, gives
```math
 \mathbb E\exp(|u^\top Bv|/(2R))\le 2\mathbb E\exp(\|B^\top u\|^2/(8R^2))\le2 e^{1/4}.
```
Iterate over time **without conditioning on future clipping success**. The absolute sum at a fixed test exceeds $`2R(p+T\ln(2e^{1/4}))`$ with probability at most $`e^{-p}`$. Union bounding gives a total residual bound $`O(p k^{0.013}+p^{3/2}k^{-0.018})=o(k^{1.5})`$ for every prefix. The polynomial exponents are $`1.013`$ and $`1.482`$ before logarithms.

The initial all-ones tensor costs at most $`k^{1.5}`$. Consequently $`S\le k^{1.5}+(1+o(1))S/2+o(k^{1.5})`$, so $`S\le3k^{1.5}`$ with high probability. Contracting with indicators proves the desired simultaneous $`3k^3`$ bound on panel sums.

## Returning to the original experiment

Transfer the simultaneous event to stopped transcripts by TV. Count active true hits only on steps started before the first violation. This is predictable, and the posterior bound gives conditional mean at most $`3C k^3/m^2=O(1/k)`$ per such step. The total expected count is $`o(\tau)`$. Markov plus the violation probability shows that no true triple reaches the cap with high probability. Couple stopped and original experiments on the same prior up to this time. Thus the original prior transcript has TV $`o(1)`$ from fair, incompatible with both errors at most one third.

For the upper bound a random panel has mean contained count $`\mu=m(k)_3/(n)_3=\Theta(1/k)`$ and second factorial moment at most $`\mu^2`$ by disjointness. Thus $`O(k)`$ independent panels suffice to get a hit with high constant probability. With $`O(\log k)`$ fresh words each, the threshold $`1/4`$ on absolute empirical triple products and a Hoeffding union bound over $`O(k^4)`$ tests suffice. Exact containment needs one query per panel, with matching lower order by the union bound along the all-negative response path.

[Balkanski, Hanguir and Wang, COLT 2022, pp. 1–2](https://proceedings.mlr.press/v178/balkanski22a/balkanski22a.pdf) ask edge-detection queries on unrestricted subsets for learning. [SYNTH `3946e4f00`](j20-synth-panel-prior.md) separates a designated panel from global detection and notes that independent fixed crossover in containment still permits order $k$ queries. The adaptive tensor estimate is what rules out global regrouping for the sign oracle. [Latała, Theorem 1](https://arxiv.org/pdf/math/0505313v2#page=2) gives Gaussian chaos bounds by partition norms. The proof here requires only (a) and the indicated exposures. No generation or priority finding.

[Python](j20-check-matching-panels.py) checks 32,768 paths of three adaptive panels reusing one pivot with two of three vertices in each other part. This enlarged small panel stresses dependence. Greedy selection leaves the first panel layout at 940 of 1,057 histories. Marginal TV $`185/4608`$ is below joint TV $`571/9216`$ and the crossing probability $`149/288`$. [Lean](j20-check-matching-panels.lean) checks the determinant logarithm and block cross-term arithmetic at trust zero using `propext`, `Classical.choice` and `Quot.sound`. The general probability proof is handwritten. Parent checks replayed. Archive terms included induced containment and square-root panels.

```sh
python3.13 -B metrics/information-dec20b/j20-check-matching-panels.py
p="$PWD/metrics/information-dec20b/j20-check-matching-panels.lean"
(cd "$HOME/Workspace/math" && lake env lean --trust=0 -DwarningAsError=true "$p")
```
