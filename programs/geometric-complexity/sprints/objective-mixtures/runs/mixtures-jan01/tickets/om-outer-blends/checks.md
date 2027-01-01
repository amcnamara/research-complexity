# Checks on the two additions

[Author proof](blend.md) at `507eaa6622873313af799eb2a5679e973fc72a88`. The proof covers all weights in the stated union. These checks have narrower scope.

## A genuine tie with two decompositions

In one retained stage, choose three selectors in one group. For sufficiently large group size, two positions lie in the same short block in each of the three orders. Indeed the number of triples of blocks is bounded independently of group size. Place these positions adjacently in each order. Swapping them independently affects just the two orientations of this position pair. Write $`\mu_f`$ for the stage law at swap bits $`f\in\{0,1\}^3`$, $`M_f`$ for the sum of its two affected point masses with unit coefficients, and $T$ for the number of ordered pairs in the stage. Then

```math
 T\mu_{000}+M_{100}=T\mu_{100}+M_{000}.
```

Add to the left $`T\sum_{f\ {\rm even}}\mu_f`$ and to the right the corresponding odd sum. Divide both sides by $`5T+2`$. Each resulting row has the prescribed form with two additions. The laws now **differ** since the positive and negative position labels specify the orientation and the selector triple then distinguishes the parities. Yet the prices agree. Conditional on an ordered pair every bit depends on at most one swap, and both parities are uniform on any two swaps. Thus all singleton and pair means coincide.

There are distinct winning vertices of the actual $Q$ here. In either representation vary the two added weights oppositely about equality with their sum fixed. The same stage probes still match. Both masks omit a common filler, so the trial $`u=h`$ stays correct. At one of the two positive position labels, $`R_i`$ equals one weight minus the other. Its terminal is forced to opposite choices on the two sides, even if its list is unused for the row factors. Every lift of a winner must pay zero gap there. Therefore the two sides have disjoint winning vertex sets. By finiteness take a recurring winning vertex on each side approaching equality. Continuity gives both winners at equality. A fixed column works in both decompositions, as its true loss depends only on price.

## Exact arithmetic and formal coverage

[Python](blend.py) checked the following by integer or rational arithmetic.

* 5,120 opposite-pair entries at total weights $`2^{-80}`$ and one, 256 probe tests on all restrictions, and 1,365 mass trials.
* 393,216 sign slots at all corners of the six error intervals on four labels. Weights include equality, the two-to-one cutoff, zero, ratio $`2^{80}`$ and an imbalance of one at scale $`2^{80}`$.
* A projection to three selectors with four colors each, $`2^{21}`$ positions and two-position blocks. Exact multiplicities give 96 pair comparisons including 48 changes, and 216 loss bounds with one or both labels per touched pair. This checks the projection, without supplying the full collection of colorings.
* The differing part of the parity example on eight coordinates, with 1,024 equal loss comparisons and four checks of the change at a terminal. The other position bits repeat the orientation bits. Remaining selector bits are fixed given the orientation. Constant coordinates and unaffected ordered pairs are common.
* 266,240 replacement identities, including 264,192 with positive terminal deficit. These use all choices on the assigned bits, all words and four modes for an eight-coordinate list, with 243 uses of the selected-miss shift. A separate maximum with three dependent terminals checks 6,144 deterministic lift choices, including 4,023 strict losers. These are local tests, without enumerating a whole asymptotic lift.

[Lean 4.19.0](Blend.lean) checks clipping, the common pivot gap, the noisy sign product on two disagreements, both margins given that sign, the disjoint mass alternatives, the reserve polynomial and the selected misses identity. All nine axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. Stage geometry, simultaneous resource counts, support and tie arguments and the full factorization are hand proofs.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-outer-blends
python3 -B "$d/blend.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Blend.lean")
```

## Sources and limits

The [single-addition proof](../om-outer/join.md) at `c52b3fae19d48723ab035f634e3e54fc40efc0ea` uses affine singleton residuals. Its obstruction uses [KERNEL](../om-kernel/triples.md) at `9d84989ccc4c1601f8964398bae3daea0d3bc1ea`. [GLUE](../om-glue/patterns.md) at `b101f2eb66f4d24f37125832e20c935264d517ac` controls bounded moment rank. The [independent review](../om-check-patterns/review.md) at `ed91402ecaccf0d4e955e51fd655cd6822818b95` covers [DESCENT](../om-descent/profiles.md) at `82679b11ed95c501163d89990f42e3d558935f40`. Its terminal accounting applies here. The clipped pair test and the reserve on the order hull require their own verification.

[Goemans, Theorem 3](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4) and the stated Ajtai–Komlós–Szemerédi bound supply the permutation hull cost. [Braun et al., v3, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7) compares a finite nested pair with its nonnegative slack rank within one. [Hertrich and Loho, Theorem 4.1](https://arxiv.org/pdf/2411.03006#page=12) concerns full virtual representations from a network for a support function. Here the maxima give gaps on a specified mixture family and we separately pay for every joint column.

I compared published run sources, semantic matches for terminal gaps, projected moments and nonnegative slack, and sampled references and citations for the preprints and DOIs `10.1007/s10107-014-0757-1`, `10.1145/800061.808726`, `10.1287/moor.2014.0694` and `10.1137/25M180130X`. The graph covers arXiv 316 through 29 December 2026, S2AG CS through 10 November with citing years from 2020, July Crossref links and partial December updates. The historical shard reported staleness. Broad title matching hit a temporary storage limit. I checked the identifiers directly. Some reference lists are empty. Edition differences, priority and independent review of this result remain open.
