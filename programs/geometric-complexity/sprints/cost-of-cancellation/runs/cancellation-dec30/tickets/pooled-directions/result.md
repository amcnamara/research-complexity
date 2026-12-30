# What survives pooling the two lists

**Author candidate for the slack obligation.** The two proposed repairs fail on the full set of pairs. The obstruction that survives arbitrary new signed readings is a tradeoff. On the stated numerical supports, **either width is cubic or the joint dimension of the nonlinear readings is of counting order at every endpoint**. This remains true if every internal product of the recursive payment can transmit. The tradeoff leaves unrestricted feasibility on these supports open. Even maximal rank on the proposed restrictions can be supplied by terms with sum zero.

## Statement and cost

Use [the exact model (1)](fibers.md). Let $`N=m^2`$, $D=3m(3m+1)/2$, $`L=\Theta(\log m)`$. The same $r$ nonnegative products pay Hamming distance on all ordered binary matrix pairs $A,B$. Signed rows $`u_\ell(A)`$ and columns $`v_\ell(B)`$ vanish where their respective payment side vanishes. They must give $`X\mapsto(A-B)X`$ by summing their outer products, simultaneously on all pairs. No precision, norm or lower payment bound is used. A tuple supplies its coefficients before the other tuple is known. Count every physical position once.

Fix a column $B$ and its fiber of all sampled bits and total parity. Combine the contributions of each raw cell into a matrix function of $A$. Let $`H_B`$ be the dimension of the span of the rows of **all** these functions together, modulo the restrictions of affine row functions to this fiber. This can only decrease from the corresponding dimension of the original active input readings. For the permissions below, [the main bound (39)](entropy.md) at `ed2e3ec1ca8ee64cf38ba961490e66eb89f8894d` is

```math
                       \frac{r}{m^3}+\frac{H_B}{NL}=\Omega(1).
```

Use the [two sampled lists and the payment residual](../hamming-width/sharp.md) at `2eec908ffff9ad760dd55d9fb8002fc5c41c350d`. The bound covers arbitrary raw multiplicities, both samples and arbitrary resampling. With the residual silent it only needs a linear signature of rank at most $`256(N/L)\ln L`$ including parity. With the residual open, use [the actual pruned recursive circuit](residual.md) at `22c5e0ac5f705d2d6ef28aabac0b106db92bdf53` with separate bucket trees of arbitrary shape and a total parity tree. Both versions allow $o(N)$ unrestricted extra positions, arbitrary pooling, arbitrary decompositions within the numerical supports and free choice of the odd maps. The bound holds separately with sides exchanged.

* If at **one** endpoint the independent nonlinear corrections have dimension $o(NL)$, the cost is $`\Omega(m^3)=\Omega(D^{3/2})`$. Under $`o(NL/\ln L)`$ the leading lower bound is $`(1-o(1))m^3`$ there and $`(2-o(1))m^3`$ for a uniform bound across columns, by [(33)](intersection.md) at `c7d5d585d10e4189baa2d00594d1f628d359312c`. Free odd maps permit the usual raw realization at $`2m^3`$ signed positions plus lower-order payment overhead.
* At the original counting width, a full assignment requires $`\Omega(NL)`$ previously unused raw positions **on each side at each tuple** relative to the old and new unpadded repairs. Even within a cell the combined map must often vary by rank $`\Omega(L)`$ under a common translation preserving its orientation. See [(22)–(24)](supports.md) at `6ae91686a1221730f8b46d28746d3b407768ed4a` and [the extension to all gates](residual.md). These positions may already be paid for. The results count neither the two endpoints twice nor edits as additional width.
* A different sufficient condition at one endpoint yields [(30)](residual.md). If each active raw input reading becomes affine after fixing a bounded number of other cells there, with possibly different choices per reading, width is $`\Omega(NL^2/\ln^2 L)=\omega(D\log D)`$. Also see [the character and degree bounds (2)–(5)](fibers.md) at `609c8cc26a74c3374bf55f7063e0d717ead6743b` and [the displacement bounds (15)–(18)](mixing.md) at `b6f15e5bc2a0c2c4fbe818ee1e882d2f72329c1d`. The latter allow arbitrary polynomial corrections as specified there.

**Proof route.** Read [(35)–(36)](intersection.md#one-endpoint-and-three-differences), [(41)–(42)](entropy.md#three-disjoint-sets-of-cells) and [(31)](residual.md#cut-the-summation-trees-and-bound-the-return-sums-separately). At a fixed column compare two changes and their binary sum. Their overlap survives in the target. Two disjoint compensation sets let a high-rank overlap of just $O(m)$ cells occur inside changes of size $O(N/L)$, despite all sampled bits staying fixed. The residual costs $o(N)$ rank there after restricting the test by a few more parities. Outside the overlap only nonlinear directions survive the comparison. Freeze a cell providing many of these directions. Rank-nullity makes the next charge independent of the previous one. The entropy argument works again on the remaining dense set.

## What the two samples can and cannot do

The [parent comparison (27)–(28)](../even-directions/result.md) at `87638ddca4e5c667928d3f0b7d49285bab69d1ac` has two existence families. The first sample hides an eleven-dimensional binary space of even changes. With separate lists and no residual readings it fails the old test even after reassignment. Pooling repaired two cosets. The second sample reads individual pivots and repaired all within-coset pairs. On the **entire** cube neither exhibited repair can extend merely by reassigning the signed values on its previously used positions.

The [simultaneous controls (6)–(14)](joint.md) at `307afd5961d4ff1be34e3b8517345954865b6fa0` make additional legal choices in those families, on one common encoder along an unbounded subsequence. Each sample has its own exact numerical payment. The same $O(NL)$ positions per payment keep all ties and every prescribed odd answer on the entire cube. They use zero residual readings.

| Sample | New even pairs covered with one assignment |
|---|---|
| First, pooled | All even pairs in a union of $`2^{m+1}`$ old cosets. The same sampled positions can transmit even differences and cancel odd contributions. |
| Second, still separate | All those pairs and every common translate of them. |

An explicit even change of two cells on shift twelve gets zero instead of a nonzero map in both new assignments. For these controls and the old ones [the edit proof](supports.md#what-must-change-in-the-two-controls) also requires $N-o(N)$ new uses or changes of permissions under unrestricted edits. This comparison starts from those assignments. The new coincident masks are not guaranteed in a sample already drawn.

**Adverse case.** On both new controls [the opposite orders in (29)](padding.md) at `df42b5b935d76491c056b921cae98313e675f262` and [the paired signs in (43)](null.md) at `37f1ef60a187537df544bf43dc1bc4373ea8dc23` together give full joint output dimension on every sufficiently large release and joint function dimension $`\Omega(NL)`$ at every endpoint, even modulo degree $`\lfloor N/4\rfloor`$ on the original fiber. On the second sample the actual nonzero signed sides pass **every weighted rank test**, including repeated tuples. They still give the same wrong even answer. All added terms together give zero on every pair. A [scalar contraction (19)–(20)](scalar.md) even realizes all pairs at maximal necessary degree for its parity test. The contraction loses the noncommuting matrix directions.

## Redesign and transfer

For arbitrary payments [(21)](threshold.md) forces high threshold degree of many actual signed supports on every matching cube at counting width. Bounded degree there would give $`\Omega(D^{5/4})`$ under the source bound stated there. But a single row parity can handle **all** those matching edges together, retaining the other equations and ties, at width at most $4s+18N+4m-8$ starting with an optimal width $s$ for even $m$. This is a comparison to the unknown optimum.

By [the supervisor's (1) and (3)](../../reports/2026-12-30-075327-hamming.md) at `ff6899888e36814958d2dd2fe5b50cc579904cb4`, the unrestricted supported minimum satisfies $`s\le k\le2s`$ for the least nonnegative rank of the small positive signed perturbation, with $`k\le3b+4N`$ for the positive real lift and $`k\le6(G+1)+4N`$ for physical binary maxima with bounded absolute error on all real prices. No bound on the competing summand is needed there. Conversely [the repeated-comparison upper (32)](../dense-mixtures/repeated.md) at `045ae13d5bd828b1c537374acf54b7b4b91db15c` together with that reduction already gives a subcubic finite upper $`O(m^{\log_2 7}\log m)`$ under redesign. The cubic conclusion of (39) cannot transfer unchanged to that unrestricted minimum. Neither the permissions nor a small $`H_B`$ have been recovered from arbitrary competitors. No new unconditional lower bound above counting for the original prices is claimed.

**Next decision.** Test whether an irredundant simultaneous assignment can maintain the rank forced by (36) on successive slices on both sides. A useful negative test must survive deleting collections summing to zero and replacing the decomposition on the same permissions. An $o(NL)$ upper bound at even one endpoint after such a replacement would rule out the two pooled counting payments by (39). A positive solution must handle even changes between arbitrary translates, including the displayed missed pair.

## Attribution and priority

* [Gál, conference text, Definition 3.1, Lemmas 3.2–3.3 and Theorem 3.4](https://web.vu.lt/mif/s.jukna/boolean/Gal-span-programs.pdf#page=4) is the closest rank model. It embeds rank-one matrices in allowed rectangles, tests by entrywise weighting and identifies the all-ones decomposition cost on the canonical Boolean cover with span program size. Here the output is a matrix difference, the slots also pay exact distance, and (36) measures the combined directions used at one endpoint across three different inputs. The numbering cited is for that text. The journal identifier searched was [10.1007/s000370100001](https://doi.org/10.1007/s000370100001).
* The entropy convexity is [Cheng, arXiv 1409.1668v2, Lemma 1](https://arxiv.org/pdf/1409.1668v2#page=2), crediting Wyner and Ziv, [IEEE 1973, Part I](https://doi.org/10.1109/TIT.1973.1055107). The application here uses different bit densities in disjoint sets to control the **intersection rank and weight simultaneously** after revealing two common linear signatures. The proof of (40) is included. [Theorem 4.1 of the orthogonal array review](https://arxiv.org/pdf/2505.15032#page=12) credits Bose for the classical dual-distance relation. That relation guarantees uniform projections up to a fixed strength. Our short-check and translated character arguments allow short relations and count the cells they can affect. The original Bose edition and year were not independently resolved.
* [Spielman, IEEE 1996, Lemma 3 and Theorem 19](https://www.cs.yale.edu/homes/spielman/PAPERS/linearTimeIT.pdf#page=7) supplies the historical linear-size encoding comparison. The internal gate restrictions use the repository's specific construction. [Ivanov, arXiv math/0305419v1, Section 8](https://arxiv.org/pdf/math/0305419v1#page=15) gives the classical generating product behind [the scalar control](scalar.md). The separately supported residue factors and the odd correction are the application here.
* Only the threshold comparison uses the [OpenAI sensitivity statement and theorem](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/Combinatorics/GotsmanLinial/Main.lean#L115). This was read at source level, without recompiling that project. [Kane, arXiv 1210.1283v1, Theorem 2](https://arxiv.org/pdf/1210.1283v1#page=1) supplies the fixed-degree comparison up to subpowers. Neither is a premise of (39).

**Priority open.** Searched the shared lexical and semantic collections and academic graph by construction, span programs, sparse signatures, orthogonal arrays, entropy, threshold functions and generating products. Checked citation records under available preprint and publication identifiers, including the Spielman conference and IEEE versions and the Cheng preprint and journal search. Several journal keys gave no resolved citation identifier. The local snapshot covers S2AG CS v2 dated 10 November 2026 with CS citations from 2020, arXiv release 316 with metadata through 29 December, Crossref to arXiv from July and selected updates. Missing older, non-CS, recent and version-specific links limit the comparison. Pending local PDF requests at handback cover arXiv 1210.1283, 2505.15032, 1409.1668, math/0305419 and the separate lead 2610.08708. OpenAlex and S2 records for math/0305419 were also pending. The separate lead supplies no premise.

## Verification and replay

Author proofs, with no independent verdict. Run from this ticket directory with `python3 -B` followed by each filename. The tests cover finite identities, examples and bookkeeping. The asymptotic estimates and the full implications are hand proofs.

| Check | Coverage |
|---|---|
| [intersection.py](intersection.py) | 11,968 exact entropy chain comparisons, 7,456 double pivot extensions, 1,177 distinct pivot records, 192 quotient restrictions and 3,520 three-change tests on actual scalar factors |
| [entropy.py](entropy.py) | All 4,096 two-row binary signatures on six cells and 90 ordered partitions each. Entropy tolerance $`10^{-12}`$. Exact changes for 737,280 equal observations |
| [residual.py](residual.py) | 144 small forests including heavy buckets and chains, 187,016 nonzero changes, 4,612,954 changed gate states and 256 component markings |
| [joint.py](joint.py) | Small analogues of both samples, 4,608 odd tests, 512 internal even and 1,024 other translated even tests, 64 shared orientations, an outside failure and batching and inverse checks |
| [padding.py](padding.py) and [null.py](null.py) | 11,968 subspace and bucket choices, exact sampling bounds, 4,879 separated frequencies and 256 sign and orientation tests |
| [fibers.py](fibers.py) and [supports.py](supports.py) | 9,862 nested equation tests, 3,740 raw tests, 14,826 cyclic batches, 8,580 translations, 1,869 releases, 41,066 permutations, 256 ordered matching pairs and paired cancellation |
| [scalar.py](scalar.py) | 25,856 rational ordered-pair checks plus quotient ranks |

[Intersection.lean](Intersection.lean) checks the rank drop, test quotient bound and overlap identity. [Pooled.lean](Pooled.lean) checks character orthogonality and extension, the scalar cut telescope, shear entry and mixed excess. [Telescope.lean](Telescope.lean) checks opposite orders, the single cell condition and the release arithmetic. With the checkout's Lean 4.19.0 all twelve printed axiom reports use only subsets of `propext`, `Classical.choice` and `Quot.sound`. This does not formalize the asymptotic packing, selection of the encoder, full factor construction or transfer.

For the tested sibling dependency layout, run from the checkout root.

```sh
ticket=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/pooled-directions
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for file in Intersection Pooled Telescope
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$ticket/$file.lean" || exit 1
  done
)
```
