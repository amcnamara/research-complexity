# Subcubic intact-row products with two mixed layers

**BRIDGE · author candidate for [signed](../../../../../../OBLIGATIONS.md) · 30 December 2026 UTC.** Start `312c26196cfc328a4e949d5b01f1c120347a36c2`. Throughout this ticket $`n=p=m`$ is the matrix order. In the notation of [Mixed faces](../../../../SPRINT.md) the original word length is $`3n`$ and $`D=3n(3n+1)/2`$.

## Decision

**Yes, the interface beats cubic order.** There is one deterministic graph of $`O(n^{2.6251})`$ physical binary maxima including flag preprocessing. For every real $`B\in[0,1]^{n\times n}`$ and $`Z\in[-1,1]^{n\times n}`$, it simultaneously outputs $`T_j=q^\top Z`$ whenever the entire row $`B_j=q`$ is binary, irrespective of all other rows. This includes the stated sum-norm-one sphere. Real affine wiring and reuse are free. Only the flags need separate preprocessing. The graph then uses two successive parallel layers of mixed comparisons and affine outputs. There is no run-time randomness or error, and the graph is nonuniform.

The [two-copy completion, (8)–(11)](../mf-convex/completion.md) at `0278262bb61fd49291925b40d39db9058f33589e` now gives the **same subcubic order for a positively homogeneous convex majorant** in the projection, exact on open neighborhoods of all prescribed tests. Both product copies and the quadratic overhead are charged. The wrapper can use further comparisons. At a single positive unit mixed price with every other price zero it gives four against support one, so it supplies no all-price support identity.

**The stronger $`o(n^{5/2})`$ question remains open for the full interface.** The first-layer grouping used here provably prevents that target, even with arbitrary second-layer fanout. No unrestricted superquadratic lower bound follows. The present upper bound also leaves the earlier $`o(n^{5/2}/\sqrt{\log n})`$ target for convex completion open.

## Proof record

| Evidence | Content |
|---|---|
| [Initial construction, (1)–(6)](tiles.md) · `0e01a865cbf03877468625f3617793a4f922ef13` | Continuously recode each word so it has at most one fractional bit and preserve every intact row. Clip the table once per group of output rows and recover the sparse remainders through sums over isolating subsets. This gives $`O(n^{2.827})`$ and establishes the fast binary read used below. |
| [Improved construction, (7)–(8)](routing.md) · `31bffe08f28c18566444569b555964d4d8d70074` | Take groups of order $`\sqrt n`$. Split inner intervals until singleton width, preparing every height in advance. Repeated maxima over peers in a sparse graph give continuous assignments to shared sums. Each destination has at most one contributing strip. Use rectangular products in parallel on the resulting integral left operands, with direct terminal reads. |
| [One shared comparison, (9)](fanout.md) · `9018b425d64db049098e1b7e7b2dcfe56648b644` | A common first hinge feeding every second gap leaves at least $`p(m^2-2)`$ second comparisons when it is the only first mixed hinge. A matching leading-order example uses $`1+pm+pm^2`$ total and has coincident ties. More generally the loss is the rank of first table directions at possible ties on the indicated product of segments. |
| [Limit of the grouping method, (10)–(12)](groups.md) · `6fae0105bece797a96929647cdbb587ff2714ece` | For disjoint first-layer groups, allow arbitrary controls in small groups and a bounded number of shared coordinate maxima per column in large groups as specified there. Then $`\Omega(n^{5/2})`$ comparisons are necessary. Fixing fractional rows holds the column maxima constant while other rows traverse whole segments. |

At a nonzero destination the payload arriving at a second-layer read depends on the flags **through first-layer clips** as well as on the signed table. Consequently the group of second comparisons using a given rank term need not have access to just one fixed linear form of the original table. This is where the graph leaves the [previous scalar-block obstruction](../mf-convex/directions.md). All first-layer gates are counted directly. The charge in (9) only uses the rank that remains after fixing the potentially switching first directions.

**Next decision.** To approach the little-oh target, test first-layer controls that combine overlapping groups of rows before the clips. The necessary condition from (10) applies to every restriction to coordinate segments. In particular for $`s=\lfloor\sqrt n\rfloor`$ rows varying on all axes, at least $`n^2-o(n^2)`$ first gaps must still be flag-dependent in any successful graph, on every such restriction. Merely changing the sizes of disjoint groups or speeding up the final products within the displayed scheme cannot suffice.

## Sources and scope

The original [shared products, §3](../mf-bridge/proof.md) at `6e6a8a286b77e31535b2cd2f9a3ada3968503b7d` and the [finite-box weighted prefixes, step 2](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-finite-box/cuts.md) at `e5ed1e52779830593c1ee3ad8331f7b0903cd0c5` multiply integer counts by bounded real values. The earlier joint guard turns off if one row is ambiguous. Here validity of a count is guaranteed locally whenever its routed payload can be nonzero. The new sufficient construction uses no supplied support graph.

* [Alman et al., Table 1](https://arxiv.org/pdf/2404.16349v2#page=3) and [§3 on tensors and rank](https://arxiv.org/pdf/2404.16349v2#page=9) supply the quantitative premise. For any fixed $`\epsilon\gt0`$ the count is $`O(n^{1+\omega(1,2,1)/2+\epsilon})`$ using real rank. The exponent $`2.6251`$ takes the published $`3.250035`$ upper bound with strict slack. By cyclic permutation the same exponent handles shape $`(b,b,b^2)`$. Taking a fixed sufficiently large tensor base and then its powers keeps only polynomially many distinct coefficient multiplicities in the logarithm of the order. The elementary [seven-product choice](https://doi.org/10.1007/BF02165411) already gives a power saving with a weaker exponent.
* [Parekh, Phillips, James and Aimone, SPAA 2018, Theorem 4.9](https://arxiv.org/pdf/2006.14652#page=8) give subcubic threshold circuits at suitable constant depth for matrices of logarithmic-bit integers. Their input representation, threshold primitive and depth differ from two layers of continuous maxima on a real table and a potentially fractional flag background. [Gold and Sharir, §4, Theorem 14](https://arxiv.org/pdf/1605.08107#page=9) review Matoušek's dominance grouping. Splitting at ranks is a related idea. Routing here must remain continuous at all ties.
* For the first construction compare [Shangguan and Ge, §I](https://arxiv.org/pdf/1501.03566v2#page=2) on disjunct matrices. For the improved version compare [Berinde et al., Definition 5 and Proposition 6](https://arxiv.org/pdf/0804.4666#page=6) on unbalanced expanders. The elementary existence bounds are reproved locally. The use of real score decreases and the interval increments in (7)–(8) is the step ensuring a single continuous computation. For the restricted lower bounds the topological premise is [Borsuk–Ulam, version (BU1a)](https://www.maths.ed.ac.uk/~v1ranick/papers/matousek1x.pdf#page=34), also used in the [prior direction bound](../mf-convex/directions.md).

**Priority open.** I searched the programs and combined semantic indexes for partial matrix products, clipping, sparse recovery, dominance products and disjunct matrices. Academic searches used dominance products, disjunct matrices and unbalanced expanders. I also checked external sources for threshold circuits, rectangular multiplication, expanders and matrix products. I sampled both citation directions under arXiv identifiers 2404.16349, 2006.14652, 1605.08107, 0804.4666 and 1501.03566 and publication DOIs `10.1137/1.9781611978322.63`, `10.1145/3210377.3210410`, `10.4230/LIPIcs.ISAAC.2017.39`, `10.1109/ALLERTON.2008.4797639`, `10.1109/TIT.2016.2614726` and `10.1007/BF02165411`. The S2AG CS v2 snapshot dated 2026-11-10 filters both endpoints to CS, with citing years from 2020 and abstracts from 2018. ArXiv release 316 included updates through 2026-12-29. Crossref links were from July 2026 and OpenAlex updates partial. Several records had no offline references, the SODA, Allerton and Strassen DOIs were unresolved locally, and the disjunct-matrix preprint had an inconsistent title association. The linked primary statements were used. These searches leave coverage gaps.

## End-to-end check and replay

[circuit.py](circuit.py) builds an order-four instance with two-row groups, a seven-product top computation and direct reads at singleton width. The small graph uses three subsets containing a central index paired with each of its three peers, plus three private peer subsets. All vertices except possibly the center have a private neighbor, and the center clears in the next round if delayed. The program counts actual maxima and propagates the number of mixed comparisons in series. The height is the scale unit for the normalized product, carried as a scalar in the homogeneous wrapper. The measured two-layer depth is for the **product**, as required. The entire scalar wrapper has extra computations.

For each of 64 full prices the test substitutes two complete products in [the prior convex graph](../mf-convex/majorant.py), comparing against its separate reference formula using [binary enumeration](../mf-convex/check.py) at `0278262bb61fd49291925b40d39db9058f33589e`. It includes zero table height, dense perturbations, unrestricted prices, mixed signs, fractional rows next to intact ones, and both orientations. Each of the 128 copies used 1,736 pure comparisons including the input clamp, 1,056 first mixed comparisons and 720 second mixed comparisons. It also checks the intact entries directly and exact support at the test centers and perturbations. This small instance verifies the wiring, without testing the advanced rectangular exponent.

The four notes specify the coverage of their separate exact tests and Lean lemmas. All eleven printed Lean statements checked under Lean 4.19.0 with only `propext`, `Classical.choice` and `Quot.sound`. The graph theorems and transfer are hand arguments. No independent verification of the new results is claimed. Run from the repository root.

```sh
set -e
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-two-layers
for f in tiles routing fanout groups circuit; do python3 -B "$d/$f.py"; done
(cd lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
"$HOME/.elan/bin/lean" --version
for f in Windows Routing Groups; do "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean"; done)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
