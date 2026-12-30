# Replacing the block lift

**PAYMENT · [Slack obligation](../../../../../../OBLIGATIONS.md) · Author candidate, 30 December 2026.** The cubic count persists under complete replacement. Its interpretation changes. With growing blocks the ordinary cost of the fixed body is already supercubic, and the minimum total with stable payments is asymptotically the same as the ordinary minimum. Keeping a supplied presentation can require a cubic addition even when an equal-size replacement already works.

## Decision for the fixed body

Use [the common experiment](../../../../SPRINT.md#the-common-experiment) with $`p=m`$, $`d=m^2`$, $`D=3m(3m+1)/2`$, $`k\mid m`$. Fix the [projected block body](cells.md#1-experiment-and-conclusions) $`K_k`$ with its guard. For each test require one affine choice of nonnegative multipliers for all mixed directions on an open box around zero. It must express the perturbed loss exactly at **every** feasible lifted point. One real lift serves all tests, equations and affine outputs are free and fibers may be unbounded. Use one preimage per atom chosen before testing. The stability budget at each test and label is $`\sum_i\|v_i\|_2\|F_i\|_{L^2}\le\gamma d`$ on uniform independent bank words, with the actual slopes and slacks.

Let $`c_\gamma`$ be the minimum inequality count under these conditions, $`\gamma\ge1`$. The following conclusions separate costs that can differ for the same visible body.

| Quantity | Finding | Evidence |
|---|---|---|
| Minimum total without a norm constraint | Exactly $`\mathrm{xc}(K_k)`$. Combining two-sided axis certificates gives one affine family on a sufficiently small box. | [Cells, Section 1](cells.md#1-experiment-and-conclusions) at `daeb33e9c9659cc222ef1cebf4632d3bac7391f1` |
| Minimum total with stability | $`\mathrm{xc}(K_k)\le c_\gamma\le\mathrm{xc}(K_k)+4pd+O(d)`$. Every replacement costs at least $`4pd`$, sharp on the active one-bit piece. | [Visible cell count and construction](cells.md#2-exact-rectangle-count-after-projection) |
| Growing block size | For $`k\ge2`$, $`\mathrm{xc}(K_k)\ge p(m/k)^2(3/2)^{k-2}/2`$. Hence $`c_\gamma/\mathrm{xc}(K_k)=1+O(k^2(2/3)^k)`$. | [Two masks with the same mixed coefficients](blocks.md) at `b208774fd70b0256e169c37a3b123368d24e4d56` |
| Mean paid by responsive inequalities | The maximal common radius is $`1/(pd)`$. At radius $\rho$ up to this limit, minimum mean $`\rho d/4`$ is attainable simultaneously, at exactly $`3pd`$ responsive slots nonzero on atoms. The stable upper bound above still works. | [Sharp payments](payment.md#1-radius-and-sharp-mean) at `66e35d07b68f1c78888c3f4d141f599004286e4b` |
| Extra inequalities keeping the old tables | For bounded $\gamma$ and growing $k$, $`\Theta(pd)`$. The same conclusion holds for the first of the two equal-size lifts below. | Sections 1–2 below |

The [spectral tests](payment.md#2-a-spectral-estimate-that-tolerates-large-individual-entries) count responsive slots without stability even for general admissible outer lifts when mean payment is below twice the minimum by a fixed factor. On the active piece alone they also suffice at the maximal radius $`1/m`$ using only the total loss budget. The full guard prevents assuming this larger radius.

## 1. Equal dimensions and counts, different minimum norms

Take $`k\ge2`$. Use the [original block presentation](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-190002-available-slots.md#a-genuine-lift-with-the-required-ties) at `906ca09701e3abdc9e94008b06079043e27dddc1`. Add one private interval $`0\le z\le C`$ for each label, opposite bit pair and assignment of its two values. Choose its cap by one of the following two rules.

* In the first lift $C$ sums **two** pattern masses in the corresponding block table. Fix the two indicated bits and set all other bits of both blocks to zero in one pattern and to one in the other.
* In the second lift $C$ sums **all** pattern masses with those two indicated bits, as in [Paid cells, Section 3](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-191502-paid-cells.md#3-one-affine-family-of-actual-payments) at `00e4f45e80b0b3a2ce6fb05445173586aa57780b`.

Both project onto the entire original feasible set by forgetting $z$, so the guard and all fractional points agree. Each adds $`4pd`$ dimensions and $`8pd`$ inequalities. All new bounds are facets relative to the affine hull. Each cap is positive somewhere and hence positive throughout the base relative interior. There one can vary all intervals independently, or fix just one endpoint with the others interior. This supplies full dimension and codimension one, respectively. Deleting a bound and keeping the variable would enlarge that lift.

At any one-selector atom the guard weight is zero by $`H=0`$. Deterministic bit marginals force every original block table, irrespective of section. Thus every new slack is supported on at most the patterns in the corresponding cap. In the second lift give the two bounds of each interval the same multiplier from [the radius construction](payment.md#1-radius-and-sharp-mean). They sum to the cell. The residual mismatch fraction $`1-m\rho`$ can use the old pattern inequalities by summing out the other bits, with constant multipliers. This gives actual payments on the whole box, even at maximal radius, with minimum responsive mean. At a label there is one responsive cell per pair. If its two slacks have norms $u,v$ then $`u^2+v^2\le1/4`$ by nonnegativity and the norm of their sum. Hence $`u+v\le1/\sqrt2`$, giving stability parameter at most one for every section.

**First lift.** At any label write $`Z=\mathrm{vec}((2x-1)(2y-1)^\top)`$ for the sign matrix. Coefficient comparison in the actual identity gives

```math
 \sum_i v_i\mathbb E[F_i Z^\top]=I_d/4 .                              \qquad (1)
```

Indeed all affine bit corrections disappear and each mixed monomial pairs with its own sign product at $`1/4`$. For any function $f$ supported on one prescribed pair of block patterns,

```math
 \|\mathbb E[fZ]\|_2\le k2^{-k}\|f\|_2.
```

Conditional on the pattern the sign second-moment matrix in either bank is the direct sum of a fixed sign outer product and an identity on the free bits. Its largest eigenvalue is $k$. Independence between the banks gives conditional second moment at most $`k^2`$ for a unit linear reading of $Z$. Multiply by the event probability $`4^{-k}`$ and apply Cauchy–Schwarz. For a union of two patterns the bound increases by at most $`\sqrt2`$, by splitting the function over the disjoint events. All base slacks at the label are constant or single-pattern indicators. Taking traces in (1) therefore forces normalized cost at least

```math
 \frac{1}{d}\sum_i\|v_i\|_2\|F_i\|_2\ \ge\ \frac{2^k}{4\sqrt2\,k} .       \qquad (2)
```

This holds for every section and every test, even allowing an arbitrarily small neighborhood. Conversely ignore the new intervals, sum the ordinary cell multipliers with intercept $`1/m`$ onto each underlying pattern and use the same guard rule. Each pattern has slope norm at most $k$, and its indicator has norm $`2^{-k}`$. Summing over $`(m/k)^2 4^k`$ patterns gives normalized cost at most $`2^k/k`$, with the maximal box. The unaugmented table lift obeys both bounds too.

**Optional minimum-mean comparison.** A pattern multiplier responds as soon as any one of its coordinates does. Combining all center payments into it can then overcharge the responsive part. Here is a variant in which both lifts also attain the minimum mean. In both add the same explicitly redundant inequalities. Divide each block into two parts of sizes $`\lfloor k/2\rfloor,\lceil k/2\rceil`$. For each table include nonnegativity of each subtable entry obtained by marginalizing to a part on each side. These are linear sums of old entries. This costs at most $`4p(m/k)^2 4^{\lceil k/2\rceil}`$ extra inequalities per lift, a vanishing fraction of the table count.

Use the radius $`\rho=1/(pd)`$. In the first lift keep the fine pattern slopes and put exactly $\rho$ times the slope's $`\ell_1`$ length on each as intercept. Per pair of bits the part still owed is

```math
 [u\ne q]\,(1/m-\rho v),
```

where $u$ is the chosen bit, $q$ its specification and $v$ the opposite bit. This nonnegative charge uses only their subtable entry and has constant multiplier. Add all such charges on each corresponding subtable. The identity holds throughout the lifted set by marginalization. At the deterministic atoms the absolute slope sum has no cancellation, so the mean is minimal. In the second lift keep the earlier minimum-mean payments. For each added subtable slack the ratio of mixed moment length to nonzero slack norm is at most $`\lceil k/2\rceil 2^{-\lfloor k/2\rfloor}`$ by the same conditional second moment calculation. Taking the larger of this bound and $`\sqrt{2}k2^{-k}`$ in (1) still forces exponential normalized cost in the first lift for every section, while the second stays bounded. This variant charges the extra rows explicitly.

## 2. How much must change

The projected bound in [Cells](cells.md) counts **all** inequalities in the replacement. Separately, a bounded norm forces many of the actual responsive slots to have substantial support, even on a completely new lift. This gives a direct comparison with the retained description. The following elementary fourth-moment version suffices for fixed $\gamma$. For variable $\gamma$ the [review of the mixed-readings bound](../mf-check-stability/review.md) at `4f83bc76d208561bae3ea59f1db0a410f50e2e95` gives a better dependence for the total count under its hypotheses.

Fix a section first. At a label, any real $f$ supported on a fraction $u$ of the uniform word pairs satisfies

```math
 \|\mathbb E[fZ]\|_2\le \sqrt3\,u^{1/4}\|f\|_2 .                        \qquad (3)
```

Indeed for independent sign vectors $\sigma,\omega$ and any matrix $W$ of Frobenius norm one, $`\mathbb E(\sigma^\top W\omega)^4\le9`$. Conditional on $\omega$ the fourth moment is at most $`3\|W\omega\|^4`$ by expansion of a sign sum. Expand the squared sum of squared row readings and bound each pair by Cauchy–Schwarz and the same sign estimate, giving $`\mathbb E\|W\omega\|^4\le3`$. Apply Cauchy–Schwarz first to the product of $f$ with the reading restricted to its support, then to the second moment on that support.

At each test and label call a slot large there if its slope is nonzero, its mixed moment is nonzero, and its support has probability greater than $`u_0=(16\sqrt3\gamma)^{-4}`$. Project orthogonally off the span of the large slope vectors, of dimension $s$. Taking traces of the projected (1) gives

```math
 (d-s)/4 \ \le\ \frac{1}{16\gamma}
           \sum_i\|v_i\|_2\|F_i\|_2\ \le\ d/16.
```

Thus at least $`3d/4`$ large slots are necessary. The projection of the remaining rank-one terms cannot increase either vector norm. This argument allows any steeper slopes paid by making the box smaller.

Now sample the test independently and uniformly by label. For a fixed slot let $`t_j`$ be the probability the chosen winning fiber at label $j$ meets its support. This is the mean of the two support projection probabilities, hence at least the square root of the support probability. Put $`\mu=\sum_j t_j`$. Whenever the slope is nonzero, the center multiplier is strictly positive by the open box. Its slack vanishes on **every** lift of a winner, so the probability of such a slope is at most $`\prod_j(1-t_j)\le\exp(-\mu)`$. At most $`\mu/\sqrt{u_0}`$ labels can count the slot as large. Its expected count over labels is at most $`768\gamma^2/\mathrm e`$, using $`\mu\exp(-\mu)\le1/\mathrm e`$. No independence across slots is needed. Consequently at least

```math
                   \frac{\mathrm e\,pd}{1024\gamma^2}                   \qquad (4)
```

distinct responsive inequalities must be large somewhere. All calculations hold for every section meeting the budget, including a designer's optimized section.

For sufficiently large $k$ when $\gamma$ stays bounded, **none** of the first lift's old inequalities can count for (4). They have zero mixed moment or support probability at most $`2\cdot4^{-k}`$. In the optional variant include also $`4^{-\lfloor k/2\rfloor}`$ as a possible upper bound. Pulling these slacks back through a feasible affine map to the original lift through which the output factors preserves the restriction at every atom. Hence retaining them requires $`\Omega(pd)`$ genuinely new inequalities. Appending the second lift's intervals suffices. Yet replacing the first caps by the second achieves this at exactly the same total count. Neither equal-size presentation is asserted to be minimum.

## 3. What transfers and what to check next

The [earlier equal-count example](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/common-remainder/lifts.md) at `98948fca54c44492611951aa68aab0071368596e` concerns common subtraction. Its product and coupled bounds describe the same projections, as [tested here](cells.md#4-boundaries-and-verification). The interval example concerns actual price multipliers in the sprint display. It uses [the earlier pattern estimate](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-184502-mixed-readings.md#5-sharp-control-for-the-support-estimate) at `29c0c5cb148a9b95a744984604b98397a033c986` and the paid-cell construction. The [fixed-lift moment result](../mf-norm/checks.md) at `1c3a219bcde82f77c7d5a2e565f2458337efa790` permits alternative signed functions at each label. A moment representation alone does not supply (1) of [the payment experiment](cells.md#1-experiment-and-conclusions) throughout the lift. The companion notes give primary sources and search limits. No priority claim.

For this body the remaining additive question is whether one can attain stability at exactly $`\mathrm{xc}(K_k)`$ or at smaller extra cost than order $pd$ above that minimum. The equal-count comparison alone cannot decide it. For the wider sprint, a distinct test is whether any putative subcubic outer lift can be restricted to a section containing every one-selector atom on which actual affine optimal multipliers achieve radius greater than $`12/(13m)`$ by a fixed factor, with subcubic additional cost. [The radius bound](payment.md#4-the-full-active-radius-even-without-minimizing-the-payment) would rule this out. The guard example shows why the section matters. A changing optimizer loses the common columns, so none of these decisions improves the two unrestricted counting bounds.

**Verification.** [Intervals.lean](Intervals.lean) proves local inequalities for two patterns, sign fourth moments, the support estimate given the Cauchy bounds, the projected trace and the final count. Lean 4.19 at trust zero reported only `propext`, `Classical.choice` and `Quot.sound`. [intervals.py](intervals.py) checks 177,792 pattern cases, 10,368 fractional coordinates including the separately paid complement, and 530 fourth moments. The global geometric, support and asymptotic arguments are hand proofs. No independent verdict on this ticket.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-payment
for f in cells blocks payment intervals; do python3 -B "$d/$f.py" || exit 1; done
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" && for f in ../"$d"/*.lean; do "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$f" || exit 1; done)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
