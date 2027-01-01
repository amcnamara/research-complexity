# Checking simultaneous physical blocks

DENSE · [faces](../../../../../../OBLIGATIONS.md) · author checks of [the packing estimate](packing.md) at `1d09588f1d15698c39936d059a8f7f4de8d16ee7`. Use [the replay commands](checks.md#replay) with [packing.py](packing.py) and [Packing.lean](Packing.lean). The Python file imports the local [cells.py](cells.py) at `f09fe3065`. No optimization packages or floating point tolerances are involved.

## Exact checks

* All 3,003 decreasing lists with eight entries on the sixths grid passed forward conversion, price equality, the prefix bound and backward peeling. The signed steps were $`(183,-200,183,-6,190,-4,-6,-197)`$. The sharp largest prefix is 350, strictly greater than the final 143. The choices of odd output included changes of just one coordinate.
* On 96 labels per bank, all 884,736 triples were checked against the edge union of 48 blocks with two labels per part. Only the 384 expected triangles occurred. All 147,072 ordered pairs of distinct triangles gave the claimed probability upper bound by the seven equality types, including a shared pair of labels.
* Two blocks with eight and ten labels per part shared the entire first part of the smaller one. The slack test used all 4,096 pairs of six-bit colorings and divisors eight and twelve. The 65,536 entries agreed exactly with the individual monochromatic indicators, including 12,288 pairs of rows with different answers at the same local indices. These are explicitly attained readings, with upper certificates given by the chain trades. They test the scaling and sharing step on a particular instance. The mean error proof covers arbitrary heights.

## Formal scope

All eight `#print axioms` reports contain only `propext`, `Classical.choice` and `Quot.sound`. The pinned toolchain passed with trust zero and warnings fatal.

* `prefix_bound` uses induction on an arbitrary number of signed drops under the decreasing mass and prefix hypotheses. `normalization`, `mono` and `error` check the fixed divisor and the absolute error calculation.
* `together` checks that additive support forces simultaneous equality for every summand. `sphere` proves the midpoint assertion with real coordinates, `triangle` checks the difference identity, and `marks` gives the two-triangle count from the weighted estimate.

The graph construction, the feasibility and ordering of trades, the price-face projection, the application of the [earlier mean-error bound](cells-checks.md), the lift accounting, the sampling bound and the asymptotic parameters remain hand arguments. The simultaneous placement also uses the proofs identified in [the local checks](local-checks.md). Independent review remains pending.

## Provenance

The graph uses [Behrend, pp. 331–332](https://pmc.ncbi.nlm.nih.gov/articles/instance/1078964/pdf/pnas01693-0039.pdf) and the progression construction of [Ruzsa and Szemerédi, *Triple systems with no six points carrying three triangles*, 1978, pp. 939–945](https://www.renyi.hu/~szemered/pub.html). The original proceedings entry was checked via the author's bibliography. For an accessible derivation in induced matching form see [Håstad and Wigderson, Appendix A, Theorems A.1–A.2](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/HW02/HW02.pdf#page=21), [conference record](https://doi.org/10.1109/CCC.2001.933891). The graph facts used here are proved in full in section 4, with no reliance on other results in that paper.

The [snapshot limits](checks.md#comparisons) apply. The offline semantic and title comparisons included the progression construction, disjoint triangles, extension complexity and nonnegative rank. The program vectors were stale. The S2AG CS subset reported 14 citations and no reference edges under the conference identifier. No corpus ID resolved for [Behrend's DOI](https://doi.org/10.1073/pnas.32.12.331) and the proceedings title was absent in the local title search. Crossref to arXiv supplied no references for either DOI. No matching arXiv editions of these three works were identified. Coverage of other editions and later work is incomplete. Priority is open. The additional claim here concerns one physical lift and all its shared slack coordinates, by using a single divisor per block and then packing the tests on a common price face.
