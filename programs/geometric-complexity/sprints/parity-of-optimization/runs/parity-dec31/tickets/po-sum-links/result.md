# Stable positive supports and their cost

**Decision on signed faces.** A comparison that stays strict can be forced to change its positive word set on a supplied graph. Polynomial augmentation always suffices for simultaneous stability on all links. With full polynomial redesign, stability adds at most one set per gate to the best simultaneous cost allowing changes on selected approaches. The proposed physical upper bound on this cost remains **open**.

## Precise scope

Use the [smaller apex walls](../po-sum-centers/sections.md#quantitative-statement), [high-chamber identities](../po-sum-centers/moves.md#exact-load-accounting) and [subset prices](../po-sum-centers/levels.md#which-observation-is-being-charged) at `3383abdb236b32a7d2bcea2534994f72bce66141`. The premise is exact coverage at every generic simple wall by a single supplied graph on $`N=1+k+\binom k2`$ price coordinates. Allow arbitrary slack, bypassed comparisons, full sharing, repeated inputs and unbounded depth. Count all physical binary addition and maximum gates once. No output correctness or objective is imposed.

In the common fan of every maximum, use all closed full chambers $T$ whose interiors meet the interior of $`X=\{w:H_x w\ge0\ \forall x\}`$. On each, choose nonnegative coefficients for the **entire** linear identity

```math
 H_x w=\sum_i\lambda_{Tix}r_i(w),\qquad
 r_i=|\text{first input value at }i-\text{second input value at }i|.
```

Here $`H_x=(1,-x_i,-x_ix_j)`$ with unordered distinct pairs. Drop identically zero gaps. Stability means that $`S_{Ti}=\{x:\lambda_{Tix}\gt0\}`$ agrees across shared facets where $`r_i`$ is positive in relative interior. Only the cost count selects one incident chamber per price $`w_A`$, simultaneously for all gates. Count the distinct sets at each gate over those chambers, including sets at gaps that happen to vanish at the price.

## Proof record

| Decision | Evidence |
| --- | --- |
| Stable choices on a supplied graph can fail for **every** assignment. | [Four-cycle](switch.md) and [extension](restriction.md). At a strict apex comparison the weight of one word is forced to change from zero to at least one half. The two restricted identities agree on the link. The extension works from any supplied graph in the same dimension $`k\ge2`$ with $`O(ks+k^2)`$ gates. |
| Simultaneous stability is always attainable after polynomial augmentation. | [Separation proof](stability.md). Large separations between ordered gaps give common strict sets on old faces. Pairs of nonnegative gaps pay the reserved and remaining terms while matching support on both sides of each link. This step retains the supplied graph. |
| Compatibility and payment can separate even for the best assignment on a fixed graph. | [Full component control](components.md). One designated comparison requires $`2^{k-1}`$ different sets for every stable choice and every selection of chambers. Even allowing arbitrary changes, all disjoint pairs must be supplied at the prices by just $`1+5(N-1)`$ helpers. An explicit family of $h$ odd cuts separates $`2^h`$ stable sets from at most two with changes on the same polynomial graph. |
| With full redesign, any feasible unions of word sets can be realized stably. | [List lift](lists.md). A cost of $q$ sets per gate under arbitrary changes gives lists of width at most $`q+1`$ whose selected unions are $`\{x:|A\cap x|\ne1\}`$. Conversely any such lists lift to prescribed supports on selected chambers and stable identities everywhere. Inherited gaps vanish identically on the selected chambers. |
| Subexponential row incidence costs nearly the full exponent. | [Counting theorem](count.md). In a cover of disjoint pairs avoiding singleton intersections with $`2^{o(k)}`$ rectangles per row, at least $`2^{k-o(k)}`$ distinct column sets are necessary. This applies even to different assignments across links. |

**Combined adverse test.** Apply the counting theorem just to the helpers of the component control. Each rectangle uses the rows where one helper has the indicated set and its gap is positive at the price. All other gaps vanish there. Every choice therefore forces at least one of these $`O(k^2)`$ helpers to have $`2^{k-o(k)}`$ different sets, even if the supplied graph is arbitrarily large and even allowing changes. The particular helper may depend on the assignment. Stability makes it possible to specify the same comparison before any choices. Both statements concern the displayed transformed graph. Unrestricted redesign may discard the helpers.

## First unpaid implication and falsifier

Suppose some absolute $`a\ge1`$ guaranteed, after polynomial redesign of a supplied size $s$ graph, a simultaneous assignment with at most $`2^{(1+\log_2(s+2))^a}`$ sets per gate. The [ordinary rectangle bound](lists.md#first-unpaid-step) would already imply $`\log_2(s+2)=\Omega(k^{1/a})`$. A full family with $`\log_2(s+2)=k^{o(1)}`$ would falsify that guarantee. Further, even a uniform saving to $`2^{(1-\varepsilon)k}`$ sets per gate for fixed positive $`\varepsilon`$ would imply $`s=2^{\Omega(k)}`$. Otherwise take a subsequence with $`\log_2(s+2)=o(k)`$. Every polynomial redesign there still has subexponentially many labels, so the counting theorem forces some label to have $`2^{k-o(k)}`$ sets.

What is missing is a restriction from the physical size of the **same predecessors serving every wall** to the existence of a cheap simultaneous selection. The list lift permits all choices satisfying the unions, regardless of what the old graph does on the selected chambers. Counting support changes, counting positive components or proving that one prescription is expensive cannot supply this upper bound. A further probe would have to charge how comparisons vanishing on the selected prices serve the remaining walls, where the pullbacks in the examples still use a full supplied witness. This work gives no minimum-size conclusion for the parent problem.

## Verification and controls

All six exact Python replays and ten Lean files passed locally under Lean 4.19.0 with warnings as errors and trust level zero. The 40 declarations reported by `#print axioms` use at most `propext`, `Classical.choice` and `Quot.sound`. The finite catalog bound is formalized through `CoverCount.rowBound`. [Propagation.lean](Propagation.lean) verifies propagation over connected price sets and inheritance through an arbitrary map assuming the pointwise chain of incident chambers. Its geometric justification is the generic-segment proof in [components](components.md#two-facts-about-full-chambers). Each proof note identifies other checked lemmas and replay coverage. The fan geometry, graph substitutions, physical size and asymptotics remain written proofs. There is no independent certification here.

The [invisible-term and varying-comparison controls](switch.md#controls-and-verification) retain all measured maxima and allow exponentially many local rows at one label. A doubled sum of the measurements can be invisible to parity. The [matching test](components.md#matching-control) keeps every auxiliary gap, including strict comparisons with zero weight. Neither the label stability proof nor the cost inference treats a general nonnegative rank bound as a rectangle bound.

Replay from the repository root with the checkout's pinned Lean environment and sibling mathlib.

```sh
D=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-sum-links
for f in "$D"/*.py; do python3 -B "$f" || exit 1; done
node graph/github_math.cjs "$D"/*.md
node --test graph/test_markdown_math.cjs
cd lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
for f in "../$D"/*.lean; do
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$f" || exit 1
done
```

## Attribution and priority

Signed pair arithmetic follows the standard tropical rational operations, compare [Zhang, Naitzat and Lim, Proposition 5.1](https://proceedings.mlr.press/v80/zhang18i/zhang18i.pdf#page=6). Related representation results include [Ovchinnikov, Theorem 4.1 in the preprint](https://arxiv.org/pdf/math/0009026#page=3), [Theorem 2.1 in the journal](https://www.emis.de/journals/BAG/vol.43/no.1/b43h1ovc.pdf#page=2), and the ray-indexed Schauder hats of [Marra and Mundici, p. 13](https://www.mat.univie.ac.at/~slc/wpapers/s47marmun.pdf#page=13). Those comparisons concern representation by linear components or a basis indexed by rays. The issue here is polynomially many shared physical comparisons with stable nonnegative supports across a fan of unbounded size. The [earlier concentration on generic flags](../po-lattice-flags/reuse.md) at `123632e49d17d714cc72c02ee74771273301c197` concerns first residue changes in a supplied valid output graph, a different observation.

For row incidence, [the comparison](count.md#comparison-and-verification) distinguishes the unrestricted count of Kaibel and Weltge, the upper bound reported by Sergeev, Pinto's two-sided locality and the fixed-family shattering argument. [Braun and Pokutta, Theorem 4.4](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=14) concerns nonnegative rank of shifted unique disjointness, with no per-row frequency condition of the kind used here. For matching, the positive-support certificate is described by [Rothvoß, p. 6](https://arxiv.org/pdf/1311.2369#page=6) following Yannakakis. The new deductions here are submitted as candidates. Priority is open.

Searches included the published program records and semantic paper index under polyhedral fans, piecewise linear representations, positive coefficients, unique disjointness, asymmetric and local rectangle covers. Reference and citation checks used the academic graph's arXiv metadata through 2026-12-29, S2AG CS 2026-11-10 and Crossref to arXiv 2026-07, alongside current public sources. Checks paired arXiv identifiers `1307.3543`, `1311.2369` and `1307.6363` with journal DOIs `10.1007/s00454-014-9655-9`, `10.1145/3127497` and `10.37236/3595`. For `1805.07091`, `math/0009026` and `2607.27014` checks used preprint identifiers and preprint DOIs. The older fan and max-min articles have separate journal locators with incomplete citation coverage. One broad lookup reached the local memory limit. Targeted title searches and primary sources recovered the max-min comparison. The graph also resolved the Braun and Pokutta journal DOI `10.1007/s00453-016-0132-0`. Coverage of early, recent and non-CS work remains incomplete.
