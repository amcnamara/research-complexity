# Verification, adverse tests and sources

## Reproduction

From the repository root use the pinned Lean toolchain. These commands require no search index.

```sh
set -e
d=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local
python3 -B "$d/audit.py"
for f in "$d/Line.lean" "$d/Extract.lean"
do
    (cd lean && "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true "../$f")
done
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```

### What Lean checks

The two files use the Lean 4.19.0 standard distribution. All seven `#print axioms` commands reported precisely `propext`, `Classical.choice` and `Quot.sound`.

* [Line.lean](Line.lean) proves `halesJewett` by constructing a subspace insensitive to a pair of letters and inducting on the alphabet list. Finiteness is expressed by a covering list. The finite row type is chosen **before** the coloring. Given the rows, `simultaneous` proves vector equality between one winning and one losing word, and `impossible` rules out every Boolean decoder of that vector. In the encoding `none` is a full row, `some a` a row missing its chosen position for letter $a$. Each bit must be invariant under changing any collection of full rows to omissions of its own letter.
* [Extract.lean](Extract.lean) proves `extract`, the implication from simultaneous minimality, monotonicity, a witness per row and private sets outside the mandatory background to [the restricted function (3)](rows.md). It also proves `step`, `tree` and `eraseLow` for arbitrary finite ternary trees. Leaf scores may only increase from base and must dominate the actual answer. At base root score the actual answer equals the answer after deleting low leaves, as in [(11)](line.md#applying-it-to-an-arbitrary-fixed-projected-subtree).

The finite-field rank and overlap estimates, probabilistic existence of the restriction, its embedding into the row encoding, the low threshold estimates, the [positive circuit extension](controls.md) and the K3 resource comparison are hand arguments. No independent review of this result is claimed.

### Finite adverse controls

[The Python check](audit.py) uses exact arithmetic. The small parameters below test particular implications. They do not sample the asymptotic K3 schedule.

* At $`m=53,c=6`$ the 2,756 nonconstant affine maps give rank six for the chosen 25-pair matchings. A perturbed identity matching has rank seven, below $`6c/5`$, even with one pair off the diagonal. The sample solution $`P(X)=Q(X)=X(X-51)`$ demonstrates that [(2)](overlap.md#rigidity-of-a-matching-of-small-rank) need not identify every pair. A matching on the parabola has rank nine and admits $`P(X)=X^2,Q(X)=X`$, which violate the fractional linear conclusion. The rank hypothesis matters.
* For $`k=6,c=3`$ the first three values determine all six by constant second differences. At $`m=11`$ direct coefficient enumeration agrees with this calculation. Two disjoint qualifying three-point rows have 25 qualifying supports in their union. Deleting one point from each leaves a winner in **all nine cases**. Disjointness of the planted rows alone would give a false premise for the line argument.
* At $`m=211`$ a union of four disjoint three-point rows supports exactly those four witnesses. Each of two actual projections has three fixed ones forming a losing set, so both have constant score one. The first tests the middle positions on rows $`\{0,1\}`$ or $`\{2,3\}`$. The second tests both outer positions on rows $`\{0,2\}`$ or $`\{1,3\}`$. The code checks both truth tables against polynomial images, on all 4,096 subsets of the 12 positions. Each leaf is incomparable with the seed. Together they accept 217 words and miss 1,478 winners. A simultaneous pass always includes a full row since the two chosen pairs intersect. This implication holds on the whole field because the leaves read only the 12 positions and $h$ is increasing.
* The last test checks all 65 binary lines on those four rows. Twenty are monochromatic. For a common vector equality it minimizes the winner and maximizes the loser, obtaining sizes three and 15. It checks the order of **both** leaf answers and tests every single deletion and addition for extremality, including extensions of the loser outside the 12 positions.

## Prior comparisons and limits of the search

The underlying polynomial image function goes back to [Harnik and Raz, STOC 2000](https://doi.org/10.1145/335305.335349). The precise cutoff and target used here are those of [Kardeş v1, §3, equation (3)](https://arxiv.org/pdf/2612.00464v1#page=6) and [Theorem 3.2, equation (6)](https://arxiv.org/pdf/2612.00464v1#page=7) under the [fixed family conventions](https://github.com/amcnamara/research-complexity/blob/32c46314a1a243d4820e21451c49dafd7e1e00d9/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-mixed/result.md#fixed-family-and-cost). The [closure and trimming estimates of Cavalar, Kumar and Rossman v2, Lemmas 2.10–2.18](https://arxiv.org/pdf/2012.03883v2#page=7) concern positive circuit approximation. See also the [Algorithmica publication](https://doi.org/10.1007/s00453-022-01000-3). For the extension, [(13)](controls.md#sparse-unions-and-a-positive-test) uses a fixed union of images and an arbitrarily small fixed additive tolerance. The [pinned product calculation](https://github.com/amcnamara/research-complexity/blob/afb24aa47598bb40fcb46b32885434e721aea98c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-one/essential.md#separation-estimate) gives the constants, via the [earlier sampling note](https://github.com/amcnamara/research-complexity/blob/fb7aa3d63777f89809b4401c09ad84d33b91a18e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy/sampling.md#product-sampling) crediting [Nunley, Hexagon v1, §3](https://hexagonmath.org/pdf/2612.04373v1#page=6). The [wire and adaptive bounds in Theorems 2 and 3](https://hexagonmath.org/pdf/2612.04373v1#page=2) there charge total input multiplicity at special gates for clique. Here a fixed list of observers can each read almost the whole seed, with linear total multiplicity. The restriction is on positions omitted by each observer.

The combinatorial line theorem is due to [Hales and Jewett](https://www.jstor.org/stable/1993764). The proof in Lean uses the insensitivity method of [Shelah, §1](https://shelah.logic.at/files/95445/329.pdf#page=5). The closest communication comparison is [Shraibman v2, Theorems 2 and 4](https://arxiv.org/pdf/1706.02277v2#page=4) and the [journal article](https://doi.org/10.1016/j.ipl.2018.07.002). The partition formulation already connects lines to simultaneous constraints from observers missing different parts of an input. Here the parts must be realized inside **one** prescribed polynomial image function. The sets of omitted coordinates may overlap arbitrarily and the private coordinates are chosen after seeing all the witnesses. The main additional work is [the overlap estimate](overlap.md), [the common minimization](rows.md) and [uniform hitting](hits.md), followed by handling the score or a positive circuit seeing all coordinates.

On 26 December 2026 the program and public semantic searches covered polynomial images, projections, monotone complexity, disjointness, multiparty communication and combinatorial lines. Some local vectors were stale. The academic index included S2AG CS v2 of 10 November 2026 (abstracts from 2018, in-subset citing papers from 2020), July 2026 Crossref to arXiv links and arXiv changes through 25 December. Reference and citation checks used preprint and journal identifiers where available. The CS graph returned 17 incoming links for Harnik–Raz, 24 for the CKR record and six for the Shraibman preprint. It did not resolve the Shraibman journal DOI, the early Ramsey papers or the Kardeş preprint for citation traversal. The Nunley source was read directly on Hexagon and has no citation traversal here. Coverage of references, mathematics and recent work is incomplete. The theorem locators above refer to the indicated versions. Priority and possible other formulations of the overlap and embedding arguments remain open.
