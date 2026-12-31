# Singleton energy after optimizing the grid measurements

**ESCAPE · Author counterexample for [signed reuse](../../../../../../OBLIGATIONS.md).** Fix *any* full-grid dictionary and exact decoder, including a globally optimal choice. Test it by differencing requests a unit diagonal apart, one pair for each sign word. At worst access $t$ up to the checked rate, the best sum of normalized singleton energies at activity budget $`3t`$ is typically **between $`2t`$ and $`(12+o(1))t`$**, even after seeing the test and optimizing the basis. Yet the recovered linear dimension is $`u^2`$. In particular the proposed constant-fraction charge fails by at least a logarithmic factor.

The order of the choices matters. The test distribution is fixed independently of the store. A single policy has to serve every grid request before the test is drawn. [Rechoosing that policy after the draw](#changing-the-order) can restore full energy even with the dictionary fixed. The separate [sign construction](anchors.md) forces its decoder through a sharp additive slack. Neither result decides the [sprint inequality or access targets](../../../../SPRINT.md).

## What is optimized

For integer $`u\ge2`$ put $`K=u^4`$. Fix $`L\le u^3`$ real measurements $`\langle D_i,W\rangle`$ of a real square matrix of side $u$. At each $`a\in\{0,\ldots,K-1\}^u`$ fix vector coefficients $`v_i(a)`$ with at most $t$ nonzero, recovering all of $`W^\top a`$ linearly and exactly on every $W$. The list and coefficients depend only on design and request. No other access, no randomness in the answers, no restriction on coefficients, reuse, density or address computation.

Draw a table of cells $`z_x\in\{0,\ldots,K-2\}^u`$ independently across **all** sign words $x$, including opposite words. Each coordinate is independent with probability proportional to $`\exp(-|z-(K-2)/2|/u^{7/2})`$. Freeze this table. Define

```math
 a_x=z_x+(1+x)/2,\qquad b_x=z_x+(1-x)/2,\qquad
 f_i(x)=v_i(a_x)-v_i(b_x).
```

The functions recover $`W^\top x`$ from the same dictionary in a common list of size at most $`2t`$ on **every** word. Hence $`V=\mathrm{span}\{f_i\}`$ contains the entire space of linear functions, of dimension $`\Delta=u^2`$. Indeed this is the kernel on $V$ of deleting the singleton component, so the flattening rank difference is exact. No gain from the other Fourier levels is being counted.

On uniform signs put $`p(f)=\Pr[f\ne0]`$ and $`e(f)=\|P_1 f\|_2^2/\|f\|_2^2`$, zero for the zero function. The norm squares average the full squared Euclidean length. Let $`S(F)=\sum_{f\in F}p(f)`$ and $`E(F)=\sum_{f\in F}e(f)`$ as in [the proposed charge](anchors.md#the-proposed-charge).

**Claim.** With probability tending to one, simultaneously for every list $F$ of at most $`u^3`$ directions as allowed below,

```math
                  E(F)\le(4+o(1))S(F)+o(1).                       \qquad (1)
```

Each direction may be any linear combination of components of the two endpoint response tables, with arbitrary fixed output matrices, using up to $`u^2`$ distinct arguments $`\tau x`$ per direction for coordinatewise sign masks $`\tau`$. Use the whole section evaluated at each argument, including its own cell. The choices can depend on the entire frozen table. This includes all bases of $V$, all other exact decoders with columns in the allowed space, and even families with no recovery requirement. The bounds are uniform in the preselected policies. One can preselect a menu of up to $`\exp(2^{u/2})`$ full-grid policies, with different stores, and optimize over that menu after sampling.

For $`t\le u\lfloor u/2\rfloor`$ we can always include $t$ disjoint pairs of coordinate functions, pairing within each output. Replace each pair by its sum and difference. These $`2t`$ independent functions have energy one each and exactly one in each pair is active everywhere. Extend to a basis of $V$ with a sublist of the original columns. Its size is at most $L$, its worst activity at most $`3t`$ and its energy at least $`2t`$. Re-expressing the targets in this basis gives fixed scalar measurements because their coefficients depend linearly on $W$. This proves the lower side of the stated interval. The upper side follows from (1), even charging only mean activity. The exceptional probability in the proof times $`u^3`$ tends to zero, so the same upper estimate holds in expectation.

## Comparing diagonal changes

First fix $k$ distinct masks, $`1\le k\le u^2`$. For a uniform sign $x$ write $`v(x)=(\tau_1 x,\ldots,\tau_k x)`$ of length $`d=ku`$. The tuple of cells for these arguments has the product law above since the words are distinct. Regard it as one cell $z$ in dimension $d$. For arbitrary colorings $G,H$ on the grid of dimension $d$ with a common range put

```math
 d_x=\Pr_z[G(z+(1+v(x))/2)\ne H(z+(1-v(x))/2)] .
```

For any unit $w$ put $`q_x=(w^\top x)^2`$, $`p=\mathbb E_x d_x`$ and $`Q=\mathbb E_x q_x d_x`$. We will show

```math
 (3-\rho)Q\le8\rho p+3\delta,\qquad
 \rho=\exp(u^{-1/2}),\qquad
 \delta=2u^3\exp(-\sqrt u/3) .                                   \qquad (2)
```

**Three steps.** From the minus endpoint walk to the plus endpoint by three unit diagonals. Independently at each of the $u$ original coordinates choose one of the three steps uniformly to have sign opposite to $`x_i`$, with the other two matching. Call the step words $`y_1,y_2,y_3`$. Apply the **same** choices in all copies, giving steps $`v(y_1),v(y_2),v(y_3)`$ that sum to $`v(x)`$. Read colors along the walk in order $`H,G,H,G`$. Unequal first and last colors require at least one change. Count the middle edge backwards so every comparison has the original endpoint convention.

Unless a lower cell coordinate is zero or $`K-2`$, every step stays inside. The excluded probability is at most $`\delta`$ by the union bound, since each normalizer is at least one and $`(K-2)/2\ge K/3`$. At fixed steps the new lower corner of each edge is a translate of $z$ by at most one per coordinate. This follows by tracing the three possible placements of the opposite sign on a line. The translation is injective and the ratio of old to new product mass is at most $`\exp(d/u^{7/2})\le\rho`$.

Let $`N(x,y)`$ be the probability of obtaining $y$ by independent sign flips of $x$ with probability $`1/3`$ each. For the three oriented steps the sum of marginal kernels is $`B(x,y)=2N(x,y)+N(x,-y)`$. Thus

```math
 d_x\le\delta+\rho\sum_y B(x,y)d_y,\qquad
                 \sum_x q_x B(x,y)=\frac{8+q_y}{3}.               \qquad (3)
```

For the identity, $N$ is symmetric. Conditional on one forward step $y$ the original signs are independent with means $`y_i/3`$ and variances $`8/9`$. Reversing negates the means without changing the squared mean of the projection. Multiply the inequality by $`q_x`$ and average, using $`\mathbb E q_x=1`$. This gives (2). For a single argument with **uniform** cells the same proof uses $`\rho=1`$ and $`\delta\le2u/(K-1)`$. It gives (1) with additive $`O(1)`$ instead. Tapering keeps the accumulated boundary expense negligible for many translations.

## One frozen section works for all the mixtures

For fixed masks and fixed colorings let $`I_x`$ indicate the actual comparison on the sampled cells. Put $`\eta=2^{-u/8}`$. With overwhelming probability the empirical activity and every entry of $`\mathbb E_x I_x xx^\top`$ differ from their averages over the tables by at most $`\eta`$. Here the empirical average runs through **all** $`2^u`$ words once.

* Replacing a single cell affects at most $k$ summands, one per mask. Each statistic changes by at most $`k/2^u`$. Reveal the independent cells one at a time and take conditional expectations. Each increment has conditional mean zero and absolute value at most $`k/2^u`$. Convexity between the two endpoints bounds its conditional exponential moment by $`\cosh(\lambda k/2^u)\le\exp(\lambda^2 k^2/(2\cdot 2^{2u}))`$. Multiplying these bounds and optimizing in both signs gives failure probability at most $`2\exp(-2^u\eta^2/(2k^2))`$ per statistic.
* An allowed direction is a difference $`G-H`$ with two independent linear maps of the concatenated endpoint vectors. For fixed masks and policy there are at most $`r=2ku^2L`$ real parameters for an output of side $u$. On every possible comparison of endpoints, vanishing imposes homogeneous linear equations on these parameters. There are at most $`m=uK^{2d}`$ scalar equations over all comparisons. The set of equations vanishing at any choice is determined by a basis of at most $r$ of them, since it consists of all listed equations in their span. Hence at most $`(m+1)^r`$ activity patterns occur. This counts exact zeros with arbitrarily small nonzero coefficients permitted.
* The log of this bound, the mask count in logs and the log of the number of matrix entries are polynomial in $u$. Even after the stated menu factor the union bound gives failure probability at most $`\exp(-2^{u/2})`$ for all sufficiently large $u$. This uniformity is what permits choosing the basis **after** seeing the section.

For each such function $f$, entrywise error costs at most $`u\eta`$ on any unit quadratic test. By (2) the largest eigenvalue of $`\mathbb E_x \mathbf1_{\{f\ne0\}}xx^\top`$ is at most

```math
 \frac{8\rho}{3-\rho}\big(p(f)+\eta\big)+
                  \frac{3\delta}{3-\rho}+u\eta .                 \qquad (4)
```

This bounds $`e(f)`$ by Cauchy–Schwarz against a linear vector function $`Z^\top x`$ of unit mean square norm. Indeed sum the restricted second moments of its scalar components, whose squared coefficient lengths sum to one. The same estimate works for any function supported on the change event if charged the event's probability. Summing (4) proves (1). It also prices a weighted frame with polynomial total squared norm by multiplying each bound by the corresponding squared norm. The additive errors do not justify this last inference for unrestricted total weight.

## New coefficients chosen after the section

There is a second allowance with a different cost. Fix only grid lists $`J(a)`$ of size at most $t$ in advance. On the sign word $x$ allow arbitrary new decoder coefficients on any subset of $`J(a_x)\cup J(b_x)`$, even after seeing the entire test. The **sum** of normalized energies in these coordinates is at most $`(8+o(1))t`$ with high probability. In fact each possible use of index $i$ is covered by the comparison of colors $`\mathbf1_{\{i\in J(a_x)\}}`$ and $`-\mathbf1_{\{i\in J(b_x)\}}`$. Add these $L$ patterns to the union bound. Apply (4) with their empirical activities, whose sum is at most $`2t`$. The proof needs no assumption on how often a permitted index is actually used.

Even a basis change on **formal label coordinates** can be chosen jointly with this redecoding, provided each replacement used on a sign word has its fixed expansion supported on that word's union. An invertible matrix has a nonzero determinant term. Match each new coordinate to a distinct old coordinate with nonzero coefficient in its expansion. Availability of the old match is necessary, so the same sum bound applies. This uses the determinant argument in the [startup control](../../reports/2026-12-31-220237-startup.md) in the opposite direction. With redundant measurements, membership of the physical form in a joint span via *different* expansions on different words is a broader permission. This argument does not price it.

## The checked nested dictionary

At revision `bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699` the [address review](../../../../../simultaneous-linear-queries/runs/queries-dec31/tickets/slq-check-address/review.md) verifies every sufficiently large integer size. In its notation the number of tile and path pairs is

```math
 t_*=\left\lceil\frac{u}{gR_*}\right\rceil
      \left\lceil\frac{u}{J_*}\right\rceil N_*
 \le 2^{20}u^2/\lfloor\log_2 u\rfloor .
```

There is one terminal address per pair, with at most $u$ labels. The coefficient of a label is its fixed padded output vector times the indicator of the **final tuple**, even when intermediate signed digit maps are nonlinear. Thus (3) compares colors of the actual nested endpoints. No decomposition of a digit map through addition, bounded inverse or lower bound on a label probability is used. The same proof covers the [bounded amplification variant](../../../../../simultaneous-linear-queries/runs/queries-dec31/reports/2026-12-31-bounded.md) because it requires only fixed endpoint responses. For activity at most $`C t_*`$ with $C$ fixed, (1) gives $`E=o(u^2)`$ even after the indicated optimization. The same conclusion holds at $`C T(u)`$ on any optimum since $`T(u)\le t_*`$. This charges a whole vector once through arbitrary cancellation and applies also to any hypothetical faster designs.

## Changing the order

The test rules out a guarantee on **every** induced decoder space, even in expectation for this fixed distribution. It does not rule out a favorable section, a new response space after the section, or a proof directly comparing dimension with activity times a logarithm.

Here is an explicit escape. Before drawing, store the checked nested scheme and the [sign blocks](../../../../TRANSFER.md#c-a-tight-scale-example) side by side. For block width $`h=\lfloor\log_2 u\rfloor`$ use one scalar per block pattern and output, storing the signed sum of the corresponding entries of that column. Storage is at most $`ut_*+u^2\lceil u/h\rceil=o(u^3)`$, so it fits eventually. With probability tending to one all endpoints are distinct. Each coordinate atom of a cell has mass $`O(u^{-7/2})`$ by summing the normalizer within distance $`u^{7/2}`$ of its center. Endpoints from different words are independent, so even the union bound over $`4\cdot4^u`$ pairs suffices. The two endpoints of one word differ.

For such a table, change the policy at each $`a_x`$ to answer $`b_x`$ by the nested scheme and add the block answer at $x$. Use the original nested policy elsewhere. This is one legal policy for the whole grid, chosen with knowledge of the test, with worst cost at most $`t_*+u\lceil u/h\rceil`$. Differencing now cancels every nested coefficient, leaving exactly the block columns with $`E=u^2`$. This policy depends on the draw and need not be a member of a prescribed menu. The absolute access order is the checked upper scale, with no claim of a constant ratio to an unknown smaller optimum.

If changing *all* readings and choosing new sign decoders after the test is allowed with a budget $`O(T(u))`$, attaining $`E=\Omega(u^2)`$ is equivalent to the matching lower target. The [general support estimate](anchors.md#the-proposed-charge) gives necessity. Ordinary blocks give sufficiency. Even arbitrary invertible mixing of a padded store can implement any replacement of the same full rank. Indeed the two maps from the label space onto the data dual are surjective since the unit requests recover every entry. Match bases of their kernels and lifts of the same dual basis. Thus the unrestricted-redesign question in this last order stays open. There is no solver or physical upper implication here.

## Evidence and attribution

* [Diagonal.lean](Diagonal.lean) proves the two-color change inequality, the one-coordinate second-moment update and the finite weighted comparison (2) from the two hypotheses in (3), before division by the number of words. The walk, product law, kernel identification, counting of patterns, concentration and applications are hand deductions. Lean 4.19.0 with zero trust and warnings as errors reports only `propext`, `Classical.choice` and `Quot.sound`.
* [diagonal.py](diagonal.py) tests 9,330 paths and every quadratic moment entry through five signs, and a product of two translated copies with rationally tapered weights. It hash-checks the [published toy](../../../../../simultaneous-linear-queries/runs/queries-dec31/tickets/slq-check-address/stress.py) at the pin above. On 256 grid vertices its terminal path and two mixtures of actual output vectors have change rates $`3/4,47/54,1`$ on unit diagonals. This four-coordinate toy has a large boundary. The test checks the transport formula and a separate larger box, without inferring asymptotics. Dropping endpoint consistency lets a change indicator select only a pair of opposite sign words and violates the uniform-cell bound already for eight signs. The earlier stress script also replayed successfully, including its two adverse controls and six size jumps.
* The sign construction is at `2234756a34ba52d1c5a8e6c0403194061ce76515`. The [supervisor control](../../reports/2026-12-31-220237-startup.md) at `b3410085114054fc2ae2e9ac0cbf8ded8ef51db8` optimizes the basis of one additive block space. The [parallel FOURIER proof](../ql-fourier/proof.md) at `24ce6b11990402c18ed867fcec73f66b82e62f35` gets the sharp factor two and unbounded frame weights by modifying a decoder with extra signs. I extended the diagonal comparison to simultaneous translations after reading that result. Here the grid policy can already be optimal, the section is sampled independently, and the estimate has an additive error. The older [frame price](../../../../../simultaneous-linear-queries/runs/queries-dec31/tickets/slq-metric/covariance.md) and [reselection test](../../../../../simultaneous-linear-queries/runs/queries-dec31/tickets/slq-redesign/result.md) concern related charges. Neither supplies the diagonal comparison. Credit for the nested scheme and its inputs follows the cited review. Its verdict does not cover this proof.
* [Diaconis and Saloff-Coste, 1993, Theorem 2.3, p. 705](https://www2.stat.duke.edu/~scs/Courses/Stat376/Papers/ConvergeRates/ComparisonReversMC_DiaconisSalaffCoste_AAP1993.pdf#page=10) compare Dirichlet forms via a path flow and maximal congestion. Here the discrete change indicator obeys a triangle inequality, and the weighted traffic retains a fraction of the very same directional moment, absorbed in (2). The concentration step uses the bounded-variable exponential estimate associated with [Hoeffding, 1963](https://doi.org/10.1080/01621459.1963.10500830) conditionally. Both computations are given above. No priority claim.
* On 31 December 2026 I searched published programs, local history, semantic papers and the academic graph for sparse frames, anchor choices, directional changes, metric comparison and Fourier support. The local history shard flagged staleness. S2AG CS v2 was dated 10 November, arXiv 316 updated through 29 December and Crossref-to-arXiv July 2026. Both directions of citation lookup under arXiv 1008.1498 and DOI `10.1007/s00453-015-0042-6` returned eleven citing S2AG records and no S2AG references for the [basis comparison](anchors.md#checks-and-comparisons). The two older comparison and concentration DOIs did not resolve to S2AG IDs here. Later versions, other terminology and priority remain open.

Replay from the repository root.

```sh
d=programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-escape
python3 -B "$d/diagonal.py"
node graph/github_math.cjs "$d/diagonal.md"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Diagonal.lean")
git show bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699:programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-check-address/stress.py | python3 -B -
```
