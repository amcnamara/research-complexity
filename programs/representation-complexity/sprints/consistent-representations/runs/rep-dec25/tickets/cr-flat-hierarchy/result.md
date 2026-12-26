# Sharp event bounds for three-dimensional flats and a remaining weighted test

DEPEND · `cr-flat-hierarchy` · [reuse](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC. Candidate hand proofs with partial formal checks. Independent review and priority remain open.

## Decision

**The unrestricted exact converse remains open.** The two-positive-pair problem can be solved for every event containing at most five cells of each three-dimensional flat. There is also a general lower bound with a loss in the error coefficient. An explicit four-bit profile shows why proving every event comparison would still leave a weighted test to handle. I found no cheaper quadratic list that refutes the proposed threshold.

Fix $`m\ge4`$ disjoint blocks of $n$ signs. The target is uniform within each negative-count parity cell with fixed profile $p$ on $`G=\mathbb F_2^m`$. Use one prechosen list of $K$ normalized exponentials of real quadratics on the visible signs, including limits, with arbitrary fixed probabilities. Each paid label may redesign all fields and all interactions, including between blocks. There are no auxiliary sites, observations or free random choices of a representation. Require whole-word TV at most $`0\lt\epsilon\lt1`$. Let $`D_s`$ be profile TV distance to the convex hull of uniform affine laws of dimension $s$.

| Condition | Consequence |
|---|---|
| $`D_3(p)\le\epsilon`$ | The [verified construction](../cr-equality/review.md) at `5194c2325487c7e91bbd3a5c85b8e251bddfebc4` gives $`O_{m,\epsilon}((n\log(2n))^{(m-3)/2})`$ finite labels, including equality. |
| $`D_3(p)\gt7\epsilon/3`$ | [The general estimate](linear.md) at `7a033418bea28cc4a434c747ff2d822e7412fe94` forces $`\Omega(n^{(m-2)/2})`$. |
| Every three-flat contains at most five points of $S$ and $`p(S)\gt5/8+\epsilon`$ | [The two-pair theorem](five.md) at `6c28441e86d66d3be465b53c0ba8a10ca338d653` forces the same lower order with the original error. |
| Four blocks, six points $S$ with no affine plane, $`p(S)\gt1/2+\epsilon`$ | [The six-cell theorem](six.md) at `031ccd1f9bb6fcdb44410e3a69e11e4fa42eed96` gives $`\Omega(n)`$ with the original error. |

For arbitrary fixed $`2\le s\lt m`$, a subsequence of lists with $`K=o(n^{(m-s+1)/2})`$ obeys

```math
 D_s(p)\le\epsilon+\frac{2^s-4}{3}\xi,\qquad
 \xi=\lim_{H\to\infty}\limsup_n\sum_x (Q(x)-H2^{-mn})_+\le\epsilon ,
```

where $Q$ is the list law. Thus the sharp strict test works when the densities are uniformly integrable relative to uniform words. This extra premise is absent from the question. At dimension three this improves [an earlier square-root loss](diffuse.md) at `7eb33709b74c69c36505fed332d18d57fd357953`. All the stated rates price list length. A fixed-length address for the list uses the ceiling of $`\log_2 K`$ bits. No running time, randomness cost of drawing the weighted address, or precision bound is inferred.

## What distinguishes the predictions

* **Matching peaks and separate projections.** On five bits at TV $`1/3`$, take uniform on two planes spanning dimension five. Compare with uniform on a three-flat fixing two coordinate parities. The mass multisets agree, both are plane mixtures and every proper quotient individually admits a three-flat lift within tolerance. Their list sizes are $`\Theta(n^{3/2})`$ and $`\Theta(n)`$ respectively. [Proof and full range of tolerances](pairs.md#sharpness-beyond-separate-projections) at `987bc65fdcc588764af2653d5b1776be43f88d6b`. The saving in address length is $`(\log_2 n)/2+O(1)`$ bits.
* **Overlapping planes.** In [the ten-cell example](five.md#five-overlapping-planes-on-five-bits) each occupied cell occurs on two of five planes. The profile has $`D_3=3/8`$ and costs $`\Theta(n^{3/2})`$ throughout $`0\lt\epsilon\lt3/8`$. At equality there is a list of smaller order. Every proper quotient has an individual lift within $`1/10`$. The two hyperplanes used for the independent planes cannot be chosen here.
* **Exact separate feasibility.** For $`m\ge512`$ and $`\epsilon=1/100`$, two profiles of identical mass multiset pass every proper quotient lift test at zero error. Every rank-four affine image is itself a mixture of three-flats. Their costs are $`\Theta(n^{(m-2)/2})`$ and $`\Theta(n^{(m-3)/2})`$. The [construction](controls.md) at `a03a005457b06b5ea3b14f776de793dd781fb06c` supplies the missing mass on a collapsed line using a common collection of auxiliary **profile cells**. There are no auxiliary signs in any list. This is a probabilistic existence result.

## How the argument handles two positive pairs

Start with the [plane candidate](../cr-affine-converse/planes.md) at `1462f6e2146ad1230b9eaa1e7ff5383674aeb706`, returned at `69d6ff86861e7dc4fbad791de5c1abbd5d51bf4a`. I worked on that argument. For a difference $`d\ne0`$, two cosets of $d$ form a plane. This permits at most one positive pair in the old test. For three-flats the right object is a plane **in the quotient**. The score there can have several positive points.

First, allow every fixed finite number of independent factors in the analysis, adding their labels. Splitting at a disagreement mask doubles the factor count. Take limits at each fixed count before taking a supremum over counts. This lets equal-label products use the same bound without a recurrence in the finite constants. For nonzero differences, fixing a pivot implements the quotient. Fixing relative signs within groups realizes arbitrary choices of basis directions with quadratic weights. The product scale pays for every fixed-sign restriction.

Second, the five-point condition permits at most two positive points downstairs. Group the remaining points into pairs parallel to those two. Each pair contains at most one mixed coset. For clipped masses $`x,y`$ at the positive points and ordered full masses $`m_i\ge b_i`$ in the other pairs, [comparison (20)](five.md#what-remains-after-grouping-by-difference) establishes

```math
 3(x+y)\le\sum_i(m_i+5b_i)+o(1).
```

Averaging over hyperplanes gives a variance bound. Excluding one or two heavy entries gives conditional first and second moments. Together with the equal-label recursion they pay the two positive contributions. The [last clipping calculation](pairs.md#multiplication-clipping-and-the-exact-error) then absorbs the mass missing from the positive cells. All masks, products and restrictions are proof devices. Only the original prechosen list is used, and one word overlap carries the TV allowance.

## First missing implication

Ordinary projection domination charges the full mass of each product but controls only the product of clipped endpoint masses. On summing, this bounds the score times the clipped total. Restoring the factor lost to large atoms is the first unsupported step for an arbitrary score. The [integer table](obstruction.md) at `f07a9bb15f9ec4a5a7ab13a00a6df349b87acac1` satisfies even the ordinary equal-difference hull test and all the stated single-profile restrictions while missing a sharp event comparison. Selected ignored-cell product tests reject it. This table is an obstruction to the indicated method only.

**Next decision for reuse.** Test [the four-bit weighted profile](weighted.md) at `b08c3b354adbefbab3a43f9e684ebffc1bd8c27e` with $`\epsilon=1/156`$. Its distance is $`1/104`$, yet every event, ordinary quotient and affine restriction passes with zero allowance. A score taking values $`0,1/4,1/2,1`$ detects the gap. At difference four it has three positive pairs. The event converse alone cannot settle this profile, and the general estimate still permits a shorter list. A useful further step would control the three positive contributions at this score against the same word overlap. Review of (19) can proceed separately. The present return is evidence for reassessment of `reuse` and makes no change to the standing proof obligation.

## Attribution and priority

[Chayes, Machta and Redner, equation (13)](https://arxiv.org/pdf/cond-mat/9806312#page=7) give the duplicated Hamiltonian. For a fixed difference mask the mixed interactions cancel. We use that algebra for either sign of each interaction. The per-mask clipping, group restrictions and product comparison above require additional estimates.

The [dyadic input](../cr-dyadic/hierarchy.md#capped-tests) at `aaabbdc977f00eb62b9914c37165222975d143b7` has an [independent proof](../cr-thresholds/proof.md) at `da940943257207aec5d2839e593d6920dd0b27ca`. As explained in [the attribution note](../cr-attribution/reuse.md) at `d5c741c816f9dbd2360e23fa925f605baac21a9f`, [Huczynska, Rakhmonov and Yip, Theorem 4.9, (4.4)](https://arxiv.org/pdf/2609.07855v1#page=13) supply functional rearrangement for the older matched-weight input. Rearranging the scores here need not preserve the incidence of the two positive points with the comparison hyperplanes.

[Montúfar, Kybernetika 49 (2013), Lemma 4](https://www.kybernetika.cz/content/2013/1/23/paper.pdf#page=6) and [the preprint](https://arxiv.org/pdf/1008.0204v4#page=6) treat covering conditions for mixture inclusion of whole families. The present problem prices approximation of a single sequence of lifted profiles at prescribed positive TV. The tuples used to construct a list need only their uniform conditional laws. I found no deduction of the stated sharp event bounds from those covering conditions.

I searched program and historical records, the academic index and public sources for parity cells, affine mixtures, visible Ising models, quadratic exponential families and functional rearrangement. Local discovery used S2AG CS dated 10 November 2026, Crossref to arXiv of July 2026 and arXiv metadata through 25 December. Some historical semantic vectors were stale. The 26 December OpenAlex snapshots gave two citing records on `2609.07855`, seven on `1008.0204` and 54 under both `cond-mat/9806312` and its [journal DOI](https://doi.org/10.1023/B:JOSS.0000026726.43558.80). The latter counts describe a shared record. Reference and citation coverage was partial. The separate title identifier `17217467` gave one S2AG citation and no references. Some corpus identifiers, a separate journal DOI for the covering article and a second publication for the rearrangement were unresolved. Priority remains open.

## Verification

Run from this ticket directory with Python 3.14 and the standard library.

```sh
for file in controls.py six.py obstruction.py pairs.py five.py weighted.py
do
    python3 -B -W error "$file" || exit 1
done
```

All six passed. In particular [five.py](five.py) checks the overlapping example and 12,735 simultaneous exclusions. [six.py](six.py) covers all 448 six-point sets and 6,720 directions, along with finite restriction and ordered word-pair counts. [controls.py](controls.py) checks the separate lift construction on small incidence examples. [pairs.py](pairs.py) checks 567 directions with two positive pairs. [obstruction.py](obstruction.py) verifies the weaker covers and stronger failures, and [weighted.py](weighted.py) enumerates every four-bit event.

In a Lean 4.19.0 project with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, run `lake env lean --trust=0 -DwarningAsError=true /absolute/path/to/File.lean` for each of the following files.

| File | Formal scope |
|---|---|
| [Flat.lean](Flat.lean) | Four inequalities for the earlier error bound |
| [Recursion.lean](Recursion.lean) | Six finite inequalities for the linear and six-point recursions |
| [TwoPairs.lean](TwoPairs.lean) | Three scalar steps including the full clipping payment |
| [Five.lean](Five.lean) | Four steps for the dispersed and heavy cases of (20) |

All 17 `#print axioms` reports list only `propext`, `Classical.choice` and `Quot.sound`. The geometric claims, product and cut estimates, input moment comparisons, limiting arguments, list transfer and existence arguments remain hand proofs. The computations and Lean checks are internal coverage. They do not provide independent verification.
