# Reading all digits across overlapping layers

**RATIONAL · author candidate · 2 January 2027 UTC · [slack](../../../../../../OBLIGATIONS.md)**

Two adjacent digits can reveal a growing number of intersecting masks, even when no participating label identifies an individual mask and all the masks across levels span the whole real space. A separate calculation merges different layouts in the physical pair array. It lets the list replace the hidden laws by one common representation. Both results have explicit hypotheses.

**The proposed list fails on genuine inputs.** An equal mixture with $`r-1`$ fixed labels and at least seven choices of the last label defeats it at every integral rescaling. This closes the specified rule. The polynomial and quasipolynomial prices on the [full grid](../../../../MODEL.md#the-registered-test) remain open.

## What remains even when every common assignment is available

Every smaller signed word has a bitwise affine image in two crossed balanced layouts whose scales are in ratio two. At mask size $s$ let $`\nu`$ count binary ones and put
```math
         D=4+6\nu(s)+\nu(s(s-1)),\qquad R=512s\lceil\sqrt D\rceil .
```
At target size $R$ and field width $W$ one can use any source width up to $`W-64\lceil\log_2(3R)\rceil`$. This includes the entire registered source grid at all sufficiently large sizes. All physical pair entries are positive, and the mass and singleton vector are fixed. The source controls give the same common zero, simultaneous mixtures, ties, strict losers and free cases in the exact projected readings. Every source bit appears $`4D`$ times up to complement. Hamming distances multiply by $`4D`$, hence the shift rescales by that factor for every admissible positive value on the image.

* [Routing](routing.md) · `80dcc5e8a65493cba6c17a979340119d3ab755b9`. Shared endpoints and distinct physical edges suffice. Duplicate names keep identical decoded images in this version.
* [Twin correction](twins.md) · `3b292ef5e0d51c5c5ef242e1e43ccc5911bffebd`. Every second target field can instead be zero. Duplicate source names now differ as physical arrays and retain identical common readings. The adjustment for complementing a bit range is a fixed trade of loss zero on the common cube.

An unrestricted lift for either slice gives a source separator by affine substitution at no extra inequality cost. For **pure lists**, the implication also works constructively by reading at most one long term per proposed mask and deleting the two saturated controls. This uses exposure of the positive face, so any genuine real explanation works. No inverse of an arbitrary continuous slot as a pure list is asserted.

## One list and its exact limits

Use the [combined rule and boundary](boundary.md) at `2560092bf68da8afdf2e1d8b6fe67c6308b71d86`. The only public input is the binary word, including cancellations. Every guessed branch supplies positions to one common real allocation. The final equality is on the actual physical pairs. One optional continuous position with singleton floor $`1/4`$ and every cut through size eight covers the high-frequency controls. With $`n=3r`$ labels here, $C$ Boolean gates, $P$ pure proposals and $N$ input bits, the physical cost is
```math
               O(N+C+Pn^2+n^8)
```
inequalities and $`O(w+\log n)`$ coefficient bits for field width $w$, with equations free. All generation and failed guesses are charged. The size is polynomial for the fixed caps there and quasipolynomial for polylogarithmic caps. Every accepted corner is safe. Completeness holds on the following families.

| Evidence | Sufficient hypothesis and conclusion |
| --- | --- |
| [Regrouping](carry.md) · `392b7cc325363913aec98c5d6001a77877fd8179` | Disjoint equal-size signed terms may be regrouped on every digit. Triangle parities recover the relative signs despite the carry. A single variable-size term can instead pay for actual one-label descents. A collision shows why the mixed entries need care. |
| [Intersecting terms](intersect.md) · `a4047e3701b6e5b52194f29c4c3bc18168498d0f` | At each digit use the binary span of current and next columns. Independent current pair products modulo that span suffice in the unsigned setting with joint column independence. A signed version with missing diagonal uses deletion rank, a support condition and third-degree independence. Linearization reads all directions with no exponential dependence on the active count. |
| [Simultaneous correction](merge.md) · `acdf992fc15ef8e7292ef86ee54790400d1dc09b` | All layers put positive weights on their tight masks. A common filler core allows bounded variation of exterior fillers. Within the stated radius, conflicts or short positive projections suffice. A quantitative kernel and degree-four designs pay for every correction on one common list. |
| [Visible assignments](visible.md) · `9b3905e630003640b6093fbf8519ea374a886c64` | For common marker and filler sets the centered pair matrix dominates the signless Laplacian of the hidden opposite links. A linear rule on side counts, including balanced sizes and fixed total sizes, makes its diagonal visible up to a charged exception set. The recovered cube supports either signed readout. |

The projection tests need a positive explanation of the **whole quadratic** using the listed terms. Mixed coefficients alone do not certify the affine part. On the genuine exception family every law is forced, and all distinct pair products of the current columns are the same core indicator. The linearized space is too large. The continuous position cannot contain all the rare leaves because every component must saturate the core. Choosing a separate position for each leaf immediately handles that family. This gives no obstruction to arbitrary bitwise list generators or to real redesign of the full separator.

**Next decision.** For the true common cube, seek a way to pay a whole group of unresolved terms from its aggregate moments when the linearized space has excess dimension. The first test is whether the next higher digit can be read without specifying the integer carries inside such a group. The saturated slice above prevents treating the mere visibility of the cube as that step.

## Verification and comparison

[The physical stress](stress.py) gives 66 changed edges with at least 94 bit flips at each edge across the carry and borrow tests. It recovers both forced length-six terms, checks all 128 common readings and 31 ties, and tests the four-bit deficit. [The witness check](witness.py) constructs the actual laws for [coupling (2)](../cc-marginal-coupling/coupling.md#one-deficit-for-all-blocks) at `40d790857fd93590e367000b2fee15cab73212bc`, using [faces.py](../cc-marginal-coupling/faces.py) at `dcfbbe83a916dd0e71924ed84f5ec98a252b0b6c` and [coupling.py](../cc-marginal-coupling/coupling.py) at `46c51760fcdda8cb89da0e0135eb0dc4e315a793`. It verifies 393,216 cut losses on the tie and both neighbors at one mass and singleton vector. The negative measure has one negative atom of weight $`-1`$. The common tests also cover both equal-pair parity laws, all names by subtraction, zero, negative entries, $`t=2`$, losses $`-2^{-j}/8`$ through $`j=2048`$ and the free $`t=5/2`$ case.

From the repository root run the following.

```sh

set -e
S=programs/geometric-complexity/sprints/clique-cut-separator
D=$S/runs/clique-cut-jan02/tickets/cc-rational-digits
python3 -B "$S/controls.py"
for f in "$D"/*.py; do python3 -B "$f"; done
node graph/github_math.cjs "$D"/*.md
(cd lean
 export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
 for f in "../$D"/*.lean; do
   "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$f"
 done)

```

The exact scripts and the 22 Lean declarations cover the specified finite cases and scalar steps. Lean reports at most `propext`, `Classical.choice` and `Quot.sound`. All assembled recovery, transfer and resource arguments are author proofs. Independent review remains open.

The [prior sign restriction](../cc-rational-overlap/result.md) at `657e62084c072084f03b95fa9232ca0bab4f7519` does not cover this access to digits. The [two matching centers](../cc-parabola-overlap/crossings.md#family-and-result) at `a7ba3a4553fee305b3237cf906459a92a0477cf7` already have a joint smaller price despite exponentially many descriptions. The matching and canonical controls cited in the routing proof use fewer varying edges per vertex. Here a wider range of assignments can be recovered from counts, and sharing endpoints buys the stated label and width bounds. No assumption about multiple rounds of uniform outside sampling enters these proofs.

The digit calculations compare with [two-graph switching](https://arxiv.org/pdf/1812.11157#page=2) and [Kueng and Tropp, Theorem II](https://tropp.caltech.edu/papers/KT21-Binary-Component-I.pdf#page=7). The hidden graph argument uses the known [signless kernel](https://www.storre.stir.ac.uk/bitstream/1893/18460/1/Signless%20Laplacians%20Open%20Archive.pdf#page=4). The transitive design estimate is the constant-diagonal case of projection leverage, compare [Woodruff, Definition 16](https://arxiv.org/pdf/1411.4357#page=26). The needed identities are proved locally. The comparison claims no priority for these tools.

On 2 January 2027 UTC the local records, [academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph), semantic search and public texts were compared for these operations. Citation and reference lookups included `1812.11157`, `1907.13603` and `1411.4357` under arXiv, repository DOI and journal identifiers `10.1090/proc/14872`, `10.1137/19M1278612` and `10.1561/0400000060`, plus `10.1016/j.laa.2007.01.009`. The last DOI and the SIAM publication identifier had no local matches. Several reference sets were empty. Snapshots were arXiv 316 with supplements through 2026-12-29, July 2026 Crossref to arXiv and S2AG CS v2 dated 2026-11-10 with citing years from 2020. The semantic index flagged stale records, so recent local notes were read directly. Coverage of alternate editions, earlier citations and material outside these snapshots is incomplete. Priority remains open.
