# Provenance and verification

The [finding](result.md) is an author candidate. The principal new claim to check is the simultaneous family in [diagonals.md](diagonals.md) at the full mixed scale. The old count, the local approximation statement and the projection and circuit consequences are separate claims. Priority remains open.

## Relation to the program

* The [experiment](../../../../EXPERIMENT.md) at `d3e8bf007d295f201c6dd7126941b1b8586c5724` and [row identities](../one-host/faces.md) at `8e1ef549228e75845525898c0b52a5d73d57f770` specify the display. The [preceding cost test](../aggregate-cost/scalar.md) at `c312c680337d40247466c4af8a0bb7f2b7b9d88f` gives dimension, a linear-in-dimension lower bound, a projected matching control and the affine changes for order and self-linking. The new obstruction is on the full displayed scores. The physical interpretations inherit all hypotheses of [the parent result](../aggregate-cost/result.md) at that pin.
* The [supervisor's independent orders](../../reports/2026-12-30-025116-prefix-faces.md) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2` were supplied in the question. That proof already gives a superlinear inequality and signed maximum count on correlation scores, counts complete ternary records, prices matching calls using laminar sets and gives the general grid ceiling. The [audit](../../reports/2026-12-30-025116-audit.md) at `09b64bef1871e1a1f9d278a7c80f05f67efc3b2e` distinguishes a count of faces from a stronger slack target. Here the quadratic array consists of the actual row edges. An order on every diagonal can be priced simultaneously while only linearly many bit labels are used. The generic tilt in [slice.md](slice.md) treats bounded price boxes with error and may depend on the candidate representation.
* [Signal paths](../face-transfer/paths.md) at `7cecdb211e36eaa20dd5b92ace30cbc71a817810` and [availability](../aggregate-ports/availability.md) at `d1b2f9edefd5f2aa8d66fc69f5b2b81c9eae3b5c` supply precedents for the bindings. [Directional comparison](../face-transfer/directions.md) at `be060ebd61fe5310eb9156d82b0eb2715928a859` treats support faces at a common price. [Covering projected vertices](../one-host/old-faces.md) at `ec884b52b76d3c064a5d51efa45f39fe947c3dc2` asks how many old objectives can cover one new face. Here the lower bound counts different new faces on a single positive side even when its optimizer labels are completely hidden.
* The [two-port signed control](../signed-control/control.md) at `3e493a41da93a353bd049315c7d321267a191113` supplies the matching multigraph comparison. We keep parallel labels to bound the vertex count, sharpen the tree encoding and count a simultaneous chain and permission family in the other direction.

## External comparisons

1. [Castillo and Ferroni, v1, Theorem 3.1](https://arxiv.org/pdf/2608.27247v1#page=6) use an encoded triangular height on subsets of a cube and the permutation equality on prefixes. Their extra vertices give simplicial **facets** of a specially constructed binary polytope. I located this direct precedent after making the array argument. The triangular step has prior art. Their theorem leaves the host, the single aggregate and the simultaneous diagonal constraints here to be proved. For context see the [Fleiner, Kaibel and Rote bound](https://page.mi.fu-berlin.de/rote/Papers/pdf/Upper%2Bbounds%2Bon%2Bthe%2Bmaximal%2Bnumber%2Bof%2Bfacets%2Bof%2B0-1-polytopes.pdf#page=1) ([journal record](https://doi.org/10.1006/eujc.1999.0326)) and [Friedland, v2, Theorem 1.1](https://arxiv.org/pdf/2608.17127v2#page=2) on unrestricted binary facets. Our original mixed faces can have large codimension. The image in the facet claim has one extra real coordinate.
2. [Edmonds, Theorem P](https://www.math.u-szeged.hu/~hajnal/courses/MSc_Optimalizalas/Edmonds.pdf#page=1) ([journal](https://doi.org/10.6028/jres.069b.013)) gives the matching constraints. [Svensson and Tarnawski, v2, Section 2.2, Lemma 2.2 and following discussion](https://arxiv.org/pdf/1704.01929v2#page=11) ([proceedings](https://doi.org/10.1109/FOCS.2017.70)) give the laminar tight-cut method. We give the dual proof and an explicit count. [Fukuda, Proposition 2.1](https://www.cs.mcgill.ca/~fukuda/download/paper/minksum031007jsc.pdf#page=5) ([journal](https://doi.org/10.1016/j.jsc.2003.08.007)) gives uniqueness of the common-direction face decomposition of a Minkowski sum. The exact transfer uses this standard fact. [Robustness](robust.md) needs a separate argument because the identity may fail.
3. [Masden, v1, Theorem 14, Lemma 16 and Theorem 20](https://arxiv.org/pdf/2207.07696v1#page=4) ([journal](https://doi.org/10.1137/24M1646996)) treats ternary sign sequences for ReLU networks. For generic supertransversal networks the cubical dual already gives the bound $`2^{G-d}\binom{G}{d}`$ for vertices by counting $d$-faces of the $G$-cube. Our short incidence proof permits degeneracies and shared affine inputs. The main use here is to **force** such points at separate tilted minima for every passing graph. No originality is claimed for counting faces of a cube.

### Search coverage on 30 December 2026 UTC

I checked shared program and history results, semantic search, the offline academic graph and external primary statements. Search terms included exposed faces, common summands, counts for perfect matching and correlation, tight cuts, prefixes and permutations, binary facets, support differences and ternary sign sequences. The local snapshot reported arXiv release 316 through 29 December, July 2026 Crossref links to arXiv, and S2AG CS v2 dated 10 November 2026 with restricted endpoints and citing years from 2020.

The S2AG views gave $347$ incoming records for Edmonds, $48$ for Svensson and Tarnawski under either identifier and $28$ for Fukuda. The two recent facet preprints lacked corresponding S2AG endpoints in these checks. Masden's preprint returned $24$ incoming and $21$ outgoing, with no separate match for the journal DOI. The additional OpenAlex requests returned $73$ citing records for Svensson and Tarnawski under either identifier, $29$ for Fleiner, Kaibel and Rote, two for Friedland and zero for Castillo and Ferroni. The Edmonds refresh failed authorization. Counts under alternative identifiers overlap. Outgoing coverage was incomplete, in particular in the refreshed views. I have not established equivalence of all editions, exhaustive citation coverage or priority for the asymptotic counts or robustness. No conclusion uses a negative search result.

## Replay from the repository root

```sh
s=programs/geometric-complexity/sprints/cancellation-boundary
d=$s/runs/cancellation-boundary-dec29/tickets/aggregate-faces
for check in arrays chains noise; do
  python3 -B "$d/$check.py" || exit 1
done
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for file in Prefixes Robust; do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/$file.lean" || exit 1
  done
) || exit 1
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

* [arrays.py](arrays.py) checked $25$ and $1665$ matching and selector labels at sides two and four, all $3456$ side-four order tuples and their $17$-label simplices, and label budgets through side $512$. It checks arithmetic, perturbations of individual signals, ports and disagreement. It does not enumerate all completions of the host.
* [chains.py](chains.py) compared chain ties with ordinary perfect matchings through twelve vertices and checked all $1024$ permission masks at eight vertices. [noise.py](noise.py) tested $6912$ boundary perturbations, $31104$ neighboring order changes and three unsampled dips.
* [Prefixes.lean](Prefixes.lean) checks the moment shift, variance identity, diagonal criterion and prefix minimization with equality. [Robust.lean](Robust.lean) checks a spread bound, strict boundary estimate, coordinate inequality and strict separation given monotonicity. Lean 4.19.0 at `6caaee842e94` used the sibling Mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The eight `#print axioms` outputs used only `propext`, `Classical.choice` and `Quot.sound` in total.

The full wiring proof, choice of coefficients, exposure, counting, duality, interpolation, existence of the minima, generic tilts, projection and circuit arguments are hand proofs. Neither the physical geometry nor the external theorems have been reverified by these tests.
