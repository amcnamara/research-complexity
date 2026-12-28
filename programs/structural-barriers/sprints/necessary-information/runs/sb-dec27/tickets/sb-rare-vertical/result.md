# The third vertical read retains its exact value

**Candidate answer for reuse.** Let $`\theta_D`$ be the third-read probability over independent uniform word, binary table and vertical request, with the public tape. Even with unrestricted horizontal access, the sharp lower bound is

```math
\limsup\theta_D\le1/1000\quad\Longrightarrow\quad
\liminf q/h\ge 2^{-3000/3499}=0.5519510282\ldots .
```

The [lower bound](proof.md) covers every sublinear cap on each of the three vertical intervals. The [matching construction](https://github.com/amcnamara/research-complexity/blob/69086bf0aff6957cae2f5df7b1d9f4cda8e73323/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/rare_reads.md#matching-the-credit) uses intervals of $`O(D^2)`$ bits and allows zero errors on success. In particular the optimum here is over admissible sublinear caps. Attainment for a prescribed smaller cap does not follow.

## Which guarantee survives full horizontal access?

For primes $D$ tending to infinity, $`h=D^3`$ positions in $`\mathbb F_D^3`$ carry an arbitrary word over $`[h]`$. The same $h$-bit supplier message precedes every possible demand. The observer knows a binary table on the letters and a request. It has full access on singletons and on lines of slopes $1,2,3$ in horizontal layers. On a vertical, each of at most three contiguous reads of at most $`u=o(h)`$ bits can depend on the request, table, public tape and preceding replies. The reader receives only the request, addressed letters, public tape and fixed $q$-bit report including control. Work and descriptions are free. For each fixed word, table and request before independent public coins, require success probability at least $2/3$ with at most $`b=o(D)`$ errors jointly on the line and none on a singleton.

On any subsequence with $`q\le Rh`$ for fixed $`0\lt R\lt1`$, the following entries give the coefficient $C$ in $`C\log_2(1/R)\le1+o(1)`$.

| Argument | Horizontal access | Vertical access | Coefficient |
|---|---|---|---|
| [Earlier full horizontal comparison, equation (2)](https://github.com/amcnamara/research-complexity/blob/9c320621463f091b8648ea0d07d881f7bd211536/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-all-horizontal/proof.md) | Full | Three short reads | $`7/6-\theta_D/2`$ |
| [Rare reads, lower bound](https://github.com/amcnamara/research-complexity/blob/69086bf0aff6957cae2f5df7b1d9f4cda8e73323/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/rare_reads.md#lower-bound) | Fixed number of short reads | Full access allowed after two short reads, charging entry to long access | $`7/6-\theta_D/3`$ |
| [Present argument, equation (2)](proof.md#which-product-to-estimate) | Full | Three short reads | $`7/6-\theta_D/3`$ |

Consequently at $`\limsup q/h\le 2^{-3000/3499}`$ the [earlier calculation](https://github.com/amcnamara/research-complexity/blob/055b656f6edf036e04526d686bd2154932479c51/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-all-horizontal/result.md#comparison-with-the-three-strip-saving) required $`\liminf\theta_D\ge1/1500`$. The new one requires $`\liminf\theta_D\ge1/1000`$, by taking $R$ down to the target from above. **Attaining the target under the specified allowance forces the third-read probability to converge to the allowance.**

## Why three dependent directions work

At a uniform base point any two horizontal offsets are independent. Together they fix the third. Pairwise independence by itself cannot factor three indicators. For example, take the indicators that each bit of a uniform even-parity triple is zero. All pair probabilities are $1/4$, and the triple probability is also $1/4$, twice the product of the marginals.

The [list extraction](proof.md#extract-the-lists-with-vertical-locality) fixes a common trace for all lines. Each chosen vertical trial keeps its ordered window sequence, even when it uses the third read. Empty reads can be simulated without access and removed before forming the sequence. This can only decrease the probability of requiring three windows. The credit uses the original protocol's third-read probability as an upper bound on long success. Counting only the selected trials can change that probability.

For one test letter and height, consider the three horizontal membership indicators through a point. Predict each given the **same** observations that include the vertical windows and the windows frequent on each incident strip. The vertical bit is then known. The horizontal bits may stay strongly dependent. Their conditional joint probability is at most the least of their three predictions, hence at most the geometric mean.

1. [Signed sampling](proof.md#a-projection-estimate-from-sampled-windows) estimates the mean absolute change in a prediction. [Two frequency cutoffs](proof.md#the-overlap-estimate) keep its second moment bounded. Pairs sharing only locally infrequent vertical windows cost at most $`p^{-3}`$. Pairs touching another strip's frequent set can cost $`p^{-J}`$, so their frequency needs the much smaller global cutoff.
2. [Equation (11)](proof.md#three-unrestricted-horizontals) compares the joint prediction to one using just the line's own frequent set. A second application compares the prediction using only the other two frequent sets to the mean given the common sample. In each application the target horizontal function is fixed on the strip, even if it inspects the entire message.
3. [Equation (12)](proof.md#factoring-the-predictions) factors the product of the **predictions** up to the two errors. After replacing the other factors by their own-strip predictions, their product is measurable on the other strips' sets. The tower property then permits removal of one factor. [Conditional Hölder](proof.md#joint-membership) gives weight $5/3$ on a long vertical with all three horizontals. This pays vertical credit $2/3$.
4. The [entropy calculation](proof.md#the-information-charge) charges the trace and sampled contents once at $o(h)$ bits. The extra observations used to compare predictions are averaged away before pricing the $h$ supplier bits. The cost includes the bias of the actual letters after conditioning on the common record.

## Matching the allowance

The [earlier upper bound](https://github.com/amcnamara/research-complexity/blob/69086bf0aff6957cae2f5df7b1d9f4cda8e73323/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/rare_reads.md#the-list-change) is legal with the present access rules. At $`\theta=1/1000`$ its limiting parameters are

```math
b_0=\frac{499}{3000},\qquad
x_*=\frac{1001}{2501},\qquad
c_*=\frac{2501}{1001000},\qquad
a=\frac{502}{3003}.
```

With probability $`x_*`$ serve every horizontal and the union of selected strips, covering fraction $a$ of verticals. Triple intersections have fraction $`c_*`$. There the three strip permissions suffice for a vertical, and a horizontal uses the enlarged layer list intersected with its own strip's permissions. This allows a common saving on the layer field. In the other choice serve every vertical, one uniform slope and fraction $`b_0`$ of layers. Both choices serve singletons. The limiting identities are

```math
x_*(1-a)=(1-x_*)(1-b_0)\frac23=\frac13,\qquad
x_*c_*=\frac1{1000},\qquad
1+a-c_*/3=1+b_0=\frac{3499}{3000}.
```

The [shifted strips](https://github.com/amcnamara/research-complexity/blob/69086bf0aff6957cae2f5df7b1d9f4cda8e73323/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/rare_reads.md#obtaining-the-two-fractions) and random translations give the required pointwise marginals. The construction uses $`D^{-1/4}`$ slack for finite-size costs and failure probabilities, fixed fields and one common family of binary answer tables. The third vertical field is needed only at a triple intersection in the first choice. The construction bounds that probability even for a fixed input. Its horizontal queries read at most two fields. The same comparison gives equality for each fixed allowance $`0\le\theta\le1/1000`$, with rate $`2^{-1/(7/6-\theta/3)}`$.

## Primary comparisons and scope

* [Horvitz and Thompson, 1952, equation (6)](https://ww2.arb.ca.gov/sites/default/files/2025-09/Horvitz-GeneralizationSamplingWithout-1952.pdf#page=8) give the inverse-inclusion estimator for totals. [Golovnev, Gur and Shinkar, v3, Theorem 2 and the following comparison](https://arxiv.org/pdf/2108.05970v3#page=3) discuss finding many nonadaptive probe sets inside one sample. Here a fixed trace specifies the window sets of adaptive trials. The fresh sample estimates signed changes of prediction, with a second moment controlled by pairwise set intersections.
* [Barak, Raghavendra and Steurer, v1, Lemma 5.2](https://arxiv.org/pdf/1104.4680v1#page=13) use decreases in conditional variance for categorical variables. [Anderson, Bakshi and Hopkins, v3, Theorem 1.3](https://arxiv.org/pdf/2604.22699v3#page=5) state the bounded-variance pinning bound for mean absolute covariance of a uniform pair. We use the standard second-moment budget. Each test in (4) predicts a fixed function from an entire additional set of windows.
* [Jain, Koehler and Risteski, v2, Theorem 3.2](https://arxiv.org/pdf/1808.07226v2#page=7) bound expected total correlation for a uniform subset. For the weighted version, [Manurangsi and Raghavendra, ICALP 2017, Lemma 26](https://drops.dagstuhl.de/storage/00lipics/lipics-vol080-icalp2017/LIPIcs.ICALP.2017.78/LIPIcs.ICALP.2017.78.pdf#page=11) pay inverse [tuple density](https://drops.dagstuhl.de/storage/00lipics/lipics-vol080-icalp2017/LIPIcs.ICALP.2017.78/LIPIcs.ICALP.2017.78.pdf#page=4). In one layer the ordered incident triples have mass $`1/D^2`$ each on $3D$ variables. Their condition $`\Delta/D^2\le (3D)^{-3}`$ forces $`\Delta\le1/(27D)`$. The resulting bound proportional to $`1/(\ell\Delta)`$ gives no vanishing error for a sublinear conditioning budget $`\ell=o(D)`$. It also gives no guarantee that the vertical prediction survives revealing those bits. The present proof compares the three projections on vertical storage.
* The [earlier bounded-read approach](https://github.com/amcnamara/research-complexity/blob/d8ea80fc5d8c2420f69de3b2905331350caacb91/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/read_threshold.md#more-than-two-horizontals) controls horizontal products by exposing frequent horizontal windows. A single unrestricted horizontal may require every window. The new comparison uses frequencies only on the vertical side.

These are method comparisons. The lower bound in [the written proof](https://github.com/amcnamara/research-complexity/blob/1dbdc4f5a4ddac730f5dc37a5fd972dd8936f316/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-rare-vertical/proof.md) needs no external conjecture. I checked program and historical records, lexical and semantic searches, pinned Mathlib declarations, primary statements and academic reference and citation lists under both preprint and publication identifiers where available. Terms included cell sampling, inverse inclusion, conditional covariance, window overlap, correlation rounding and local decoding. Local sources include arXiv changes through 25 December 2026, the July 2026 Crossref mapping and the 10 November 2026 S2AG computer science graph. The latter limits both endpoints to computer science, citing years to 2020 onward and abstracts to 2018 onward. Some identifiers yielded no links, historical vectors were stale and later editions were not systematically checked. **Priority remains open.**

## Verification and handback

Run `python3 -B check.py` and `sh replay.sh` here.

* [Exact tests](check.py) enumerate 8,192 triples of history mask, four-bit storage value and fresh sample. They check both equalities implementing the signed estimate, its pair moment bound and the variance budget. Two geometries at $D=41,43$ give 445,284 ordered strip pairs and one exceptional short point in each geometry. These finite overlap tests use $`p=19/20`$ and round $J$ up. The cutoff identity with $`p=T^{-2}`$ is checked separately for $T=2,3,4$.
* For each of two three-bit laws the tests run 16,384 mask and slope comparisons, including the tower equalities, (12) and the powered joint inequality before (13). Dropping the second error in (12) fails 1,000 times for even parity and 400 times for the nonuniform full-support law. Setting the error in (13) to zero fails 2,048 times for even parity. All bounds with their stated errors pass. The script also checks 24 row cases and brackets the assigned rate by integer powers. I reran the [pinned construction checks](https://github.com/amcnamara/research-complexity/blob/69086bf0aff6957cae2f5df7b1d9f4cda8e73323/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/rare_reads.py), including 1,001 three-slope parameter choices and 834 shifted masks.
* [Lean](Rare.lean) verifies the signed second-moment comparison given pair moments, the Cauchy step of (4) given the sign identity and increment budget, the scalar bound in (8), (12) given the tower identities, the squared and cubed joint comparisons given pointwise domination, and the point and mean charges. [Replay](replay.sh) uses Lean 4.19.0 with sibling Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and warnings as errors. All eight axiom checks list only `propext`, `Classical.choice` and `Quot.sound`. List extraction, probability and geometry inputs, the entropy argument, limits and construction remain hand deductions.

**Decision.** This resolves the assigned rate at candidate level. Independent review should test (4), (8) and (11) together, especially whether each prediction target and its extra conditioning stay fixed along the sampled strip. With full vertical access after the second read as well as unrestricted horizontal access, the vertical event can depend on unboundedly many windows and the bounded-overlap argument no longer applies. The rate in that joint relaxation remains open here. There is no complexity-class conclusion.
