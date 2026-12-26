# What the full K3 pins force on a table of graph cutoffs

**Decision for [transfer](https://github.com/amcnamara/research-complexity/blob/aa2631550f77590a8dc46c66d5c4146574b889cf/programs/negation-lower-bounds/OBLIGATIONS.md), candidate.** Keep the unrestricted cutoff question open. Exclude all selectors whose nonconstant graph sections occur only on short inclusion intervals of tree words. Also exclude selectors with small changes on almost all individual tree coordinates and those preserving either endpoint profile. These exclusions hold at all sufficiently large lengths, even with unlimited circuit size.

There is a reason to insist on **all** the pin equations and **one** ordered table. On an infinite subsequence, one polynomial positive circuit already matches every graph-edge pivotal count at every weight. Its nonconstant sections form an antichain, which the full pins rule out. On the same lengths one ordinary circuit using a single cutoff per tree word gets the graph pivotal counts exactly, all pins exactly on three bands of active weights, and very small absolute errors elsewhere. Neither construction decides exact feasibility with both orders.

## The simultaneous witness

Use [Kardeş v1, equation (6)](https://arxiv.org/pdf/2612.00464v1#page=7) with [the fixed parameters, seed and padding](https://github.com/amcnamara/research-complexity/blob/aa2631550f77590a8dc46c66d5c4146574b889cf/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host/family.md#the-fixed-output). There are $`Q=\binom w2`$ graph edges on $`w=\lfloor\sqrt{n/8}\rfloor`$ vertices, $`r=2m(2^j-1)`$ tree bits in the two branches and an ignored suffix. K3 takes the majority of the branch votes and the presence of a $`k=\lceil w/2\rceil`$ clique. Write $`e=\binom k2`$.

A pin fixes any named bit to either value and counts positive words at **each** remaining Hamming weight. For an increasing control the suffix is forced irrelevant by zero influence. Remove its known binomial convolution. With tree support $X$ and graph support $Z$, the desired answer is
```math
[\,|Z|\ge\tau(X)\,],\qquad
\tau(X)\in\{0,\ldots,Q+1\},\qquad
X\subseteq Y\ \Longrightarrow\ \tau(X)\ge\tau(Y).
```
There is no group factorization. Every set $`\{X:\tau(X)\le s\}`$ must be upward closed and these sets must be nested in $s$. The [three equations (2)](integers.md#the-exact-equations) at every total weight specify the number of winners, the sum of their graph weights and their full vector of tree incidences. Together they are equivalent to all the named pins in this model. A graph pivotal count is just the difference of two graph pins at one remaining weight.

Size means one nonuniform DAG on the original labels, with each physical binary AND, binary OR and unary NOT charged once, including input negations. Wires, constants and arbitrary fan-out are free. Depth and redesign are unrestricted. Positive size allows no NOT. No construction uses padding as advice or assumes that a list of distinct threshold tests lower bounds the size of their shared circuit.

## Two necessary behaviors of any exact ordered solution

* **Long constant intervals.** [The interval proof](intervals.md) gives a tree subcube of dimension $`\Omega(\sqrt{w\ln w})`$ on which every graph section is nonconstant. Inside it a subcube of dimension $`\Omega(\sqrt w/m)`$ has one common nonconstant threshold. All these thresholds lie in a band of width $`O(\sqrt w)`$ around a common missing-edge count of order $w$. For any fixed $`0\lt\epsilon\lt1/2`$, **any** prescribed set of $s$ leaf positions with $`w^{1+\epsilon}\le s\le w^{2-\epsilon}`$ supplies the free directions of some constant subcube of dimension $`\Omega_\epsilon(\sqrt{(s/w)\ln w})`$. The proof finds a bias with graph rejection derivative at least of order $`w^{3/2}`$, then uses the named tree pivotal probabilities to bound the change along random inclusion chains.
* **Large jumps elsewhere.** [The deletion proof](nesting.md) gives a set of $`e+o(w)`$ tree ones with a positive cutoff $`o(w)`$. Every deletion of $`\lceil10w/\ln w\rceil`$ of those ones takes it above $w$. All but fewer than that many of the positions must individually allow jumps larger than $`\lfloor(\ln w)/20\rfloor`$ somewhere below this set. At the first graph crossing the count profile on the empty graph must drop below the AND of the two branches after exact agreement on every earlier tree layer. A linear number of named tree incidences incur large deficits. The dual argument gives a loss of rejections on the full graph.

These tests strengthen [the previous extreme and cutoff counts](https://github.com/amcnamara/research-complexity/blob/1ecfc70aa47636039f0c2403cbb6a1db28584135/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-symmetry/ends.md). A single gate output can enable many thresholds, and a fixed threshold on a subcube is easy. The conditions give no superpolynomial size bound on their own.

## How far the constructions go

The rows of this comparison refer to **different** witnesses. They cannot be combined by selecting the appropriate output at the varying input weight without a new proof of order.

| Witness | Simultaneous guarantee | Size and lengths |
|---|---|---|
| [One random graph cutoff shared by the branch disagreements](integers.md#the-exact-equations) | Both orders, all pins in expectation | Fractional feasibility at all lengths. No deterministic inference. |
| [One Boolean table indexed by tree word and edge count](integers.md) | All integer equations including every incidence and word capacity. Neither order required. | [Ordinary size](price.md) $`O(n^5)`$ for $`r-Q\ge200mj^2`$ |
| [Different positive outputs for the total weights](price.md#positive-gates-for-one-requested-total-weight) | Each output has both orders and matches all incidences at its designated weight | $`O(n^6)`$ for the whole DAG under the preceding length condition |
| [One positive output](crossings.md) | Both orders and every graph pivotal count exactly. Full pins fail. | $`O(n^3)`$ for $`r\ge1.99Q`$ |
| [One deterministic cutoff per tree word](middle.md) | All graph pivotal counts, exact pins on three active bands, uniform absolute pin-fraction error $`\exp(-\omega((\ln w)^2))`$ in the gaps. Tree order unproved. | Ordinary $`O(n^8)`$ for $`r\ge1.99Q`$ |

Both length conditions hold infinitely often. In the [subsequence argument](integers.md) take the fractional part of $`\log_2 g(L)`$ tending to $.999$ for the stronger one. In the last row the [two tails](tails.md) are weights through $`\lfloor e+.001Q\rfloor`$ ones and through $`\lfloor .501w\rfloor`$ zeros. The middle spans $`\lfloor .70Q\rfloor`$ through $`r+Q-\lfloor .40Q\rfloor`$ active ones. The simultaneous middle and tail construction uses four columns per middle diagonal, each adjustable by moving selected words between consecutive thresholds. It preserves the graph crossings when joining the three ranges. After padding the exact graph differences and uniform error estimates persist. The exact middle guarantee applies before padding. Tiny normalized errors can represent large integer discrepancies.

**First missing implication.** Even without tree order the four-column repair lacks guaranteed supplies of switches on the two gaps. Preserving the up-sets in the tree while moving the switches adds a further condition. A useful next test is to fix the graph pivotal counts and try to realize the missing **totals and tree incidences** by ordered rows across the two joins, with explicit capacity for corrections. For a positive answer one must also price the whole map from tree words to graph tests. For exclusion one must allow both long constant intervals and the jumps on other parts of the tree cube.

The [signed-certificate comparison](https://github.com/amcnamara/research-complexity/blob/7b27e624edb64455af28eb99bcdfb189abcd9ac7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share/projection.md) would further require a cheap control dominating the relevant minimized signed costs. No such comparison follows from the approximate construction or from counting threshold dependencies. The K3 negation lower budget is unchanged.

## Prior work and checks

The [pin identities and original influential-bias test](https://github.com/amcnamara/research-complexity/blob/f3a72ccfd14f4155e91f8f0bd56ec586755d8932/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-pins/result.md) and [previous symmetry result](https://github.com/amcnamara/research-complexity/blob/1ecfc70aa47636039f0c2403cbb6a1db28584135/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-symmetry/result.md) supply the starting comparisons.

* [Marichal, Theorem 1](https://arxiv.org/pdf/1211.4999v2#page=4) and its [journal version](https://doi.org/10.1016/j.jmva.2013.11.002) give pivotal formulas for system subsignatures. The inverse problem here asks for simultaneous integral realizations with order and costs.
* The positive simulation on one slice is classical. See [Wegener, Section 2](https://www.sciencedirect.com/science/article/pii/0304397585902099) for the Berkowitz comparison and [Valiant's slice paper](https://doi.org/10.1137/0215037) for the related setting. We rederive a sufficient gate bound and keep the outputs separate.
* For single-incidence moves see [Li and Miklós, journal p. 3](https://eprints.sztaki.hu/10899/1/Li_1_36073445_ny.pdf#page=3) and the [preprint](https://arxiv.org/abs/2312.00555). [Greenhill, Isaev, Makai and McKay, Theorem 1.1](https://arxiv.org/pdf/2106.08100v2#page=4) and [journal record](https://doi.org/10.1017/S0963548322000190) address degree-sequence enumeration under hypotheses on the parameters. Here the supplies for both directions come from specific disjoint cylinders in the same Boolean table. We use no general graphicality or enumeration theorem.

I searched the shared program index and academic graph for graph cutoffs, pin profiles, pivotal counts, degree realizations, rounding and slice circuits, and checked primary statements. Local coverage reports S2AG CS of 2026-11-10 with citing years from 2020 and abstracts from 2018, Crossref to arXiv of 2026-07 and arXiv metadata through 2026-12-25. Both identifiers for Marichal gave one S2AG citation with no indexed references. Wegener and Valiant gave one and three respectively with no indexed references. The Li and Miklós preprint gave four citing items and 21 references, while the [journal DOI](https://doi.org/10.1016/j.disc.2025.114498) lacked an S2AG match. The Greenhill et al. identifiers gave two citing items and 16 S2AG references. Kardeş lacks S2AG coverage. These searches are incomplete. Priority is open.

**Verification is partial.** Six Lean files cover 19 local statements on weighted transfers, rounding, switches, jumps, quotas and intervals. Their printed axioms are contained in `propext`, `Classical.choice` and `Quot.sound`. The three scripts check finite examples, rational margins, 49,146 binomial allocations and 9,828 signed repairs. The probability bounds, existence of the full supplies, construction of the simultaneous assignments, asymptotics and gate accounting are hand proofs. No independent verification of these candidates is claimed.

Run from the research checkout with the existing pinned sibling build.

```sh
set -e
ev="$PWD/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-cutoffs"
for f in switches bounds middle
do
  python3 -B "$ev/$f.py"
done
node graph/github_math.cjs "$ev/"*.md
(
  export PATH="$HOME/.elan/bin:$PATH"
  cd ../math
  test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
  test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
  export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
  for f in Carry Jumps Prefixes Quotas Intervals Diagonal
  do
    lean -t0 -DwarningAsError=true -j 2 --root="$ev" "$ev/$f.lean"
  done
)
node --test graph/test_markdown_math.cjs
```
