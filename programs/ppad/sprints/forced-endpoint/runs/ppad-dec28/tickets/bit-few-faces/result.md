# A bound on actual full triangles changes the signed threshold

**Candidate for [alternative](../../../../../../OBLIGATIONS.md).** On succinct boards with polynomially many full triangles, deciding whether the right charge is positive is many-one equivalent to comparing **two polynomially bounded witness counts**. The same classification holds with one arbitrary full triangle supplied. With polynomial box side the matching problem is the common bit of a directed graph with polynomially many endpoints. In that case both the radius and very small face caps matter for deciding from a supplied triangle.

## Domain and reductions

Use the [exact exterior, directions and print](counts.md#geometry-and-signs). Count all $F$ triangles with three distinct labels across both literal halves, with no cancellation. Require $`F\le P(N)`$ for a fixed known polynomial of the full printed length $N$. The input gives no count or list. Keep sign agreement of nonzero boxes within each half and coverage of every occupied box by a charged box of that half within radius $R$. Read the entire explicit list, including all wires, allowing physical gate reuse. Test $`d\gt0`$ where $d$ is the signed right sum. The witness variant must work given **any** full face address. Both outcomes off promise are free. All maps are uniform, deterministic, exact and preserve both promised sides. For the growing caps, any fixed positive polynomial power works by padding.

| Restriction | Without a witness | With an arbitrary witness |
|---|---|---|
| Succinct box side $S$, even $`t=2,R=0`$ | Compare two few counts | Same, with fixed witness in the reduction |
| Polynomial $S$, unrestricted legal radius | Common bit at locality $12$ with few endpoints | Same, using $`R=t-1`$ for hardness |
| Polynomial $`S(R+1)`$ | Same graph comparison already at $`S=36,R=0`$ | Polynomial time |
| Polynomial board width $W=tS$ | Polynomial time | Polynomial time |

Here “few” means bounded by a known polynomial in the respective print. The first two rows give reductions in both directions. The last row assumes the extra bound on $W$. The first row still holds with $`S=2^{\Theta(N)}`$. [Scaling](scale.md) projects onto the high coordinate bits, preserving the prescribed unit exterior edge and every oriented face. It charges the increased address widths.

* [Count comparison](counts.md). A circuit with $A$ positive and $B$ negative words gives $`d=3(A-B)-1`$ and $`F=6(A+B)+3`$. The bias keeps both halves charged even at equality and unit gap. Conversely a face address has one canonical encoding and only actual full right faces contribute. A cap on $`|d|`$ alone can conceal exponentially many cancelling pairs. A [per-box port cap](counts.md#two-independent-tests-of-the-resource) and a global face cap do not imply one another.
* [Small boxes](small.md). Matching opposite perimeter ports by rank leaves exactly $`|d|+|1-d|\le F`$ answers, all agreeing. The converse gives $E$ faces for $E$ other endpoints or $`3E+2`$ with a supplied face from a fixed pair. Summing the charges of just the boxes voting one represents the **bit itself** with unsigned cost at most $F$. The reviewed trace bijection applies after matching. These graph transformations need the pinned layout and incidence arguments linked in that note.

## How close to Few?

Use the standard [Few and FewP definitions](https://www.uni-ulm.de/fileadmin/website_uni_ulm/iui.inst.190/Mitarbeiter/toran/few.pdf#page=3). Statements about a class of total languages refer to languages mapping into the promise on **every input**. No bound on a verifier's path count on arbitrary off-promise boards is inferred.

* A single comparison contains FewP and coFewP and lies in Few by combining both small counts in one polynomial radix. Every Few decision reduces to polynomially many nonadaptive, individually promised threshold queries. The [truth-table closure statement](counts.md#relation-to-few-and-fewp) is exact.
* For any polynomial-time predicate of a count bounded by $`O(\log n)`$ on length $n$, [one question suffices](weights.md#sharp-range-for-arbitrary-predicates-of-a-count). Sorted subsets and integer finite differences keep the number of active pairs polynomial. For each polynomial-time computable polynomially bounded superlogarithmic ambiguity, there is an oracle where even the parity predicate has no such many-one reduction.
* With polynomial $S$, both the bit and its complement have at most $F$ accepting box witnesses. [One oracle](small.md#strict-inclusions-with-one-oracle) makes all four inclusions below strict. Write $`\mathcal S`$ for the total languages mapping to polynomial-side boards at unrestricted legal radius, and $`\mathcal C`$ for those mapping to succinct boards. Either witness convention works.

```math
 \mathrm P\ \subseteq\ \mathcal S\space
 \subseteq\ (\mathrm{FewP}\cap\mathrm{coFewP})\space
 \subseteq\ \mathcal C\ \subseteq\ \mathrm{Few}.
```

The inclusions hold for ordinary prints. **Strictness is relative.** The oracle version pays for address wires and all queries, including those made by the reduction. These results give no unconditional time lower bound. In particular whether all of Few reduces by one ordinary comparison remains open here.

## Sharp controls

For parity of at most $n$ marks in a universe of $`4^n`$ addresses, allow polynomially many adaptive membership queries to inspect each term or face, with shared computations permitted. The [exact worst-case unsigned costs](weights.md) for sufficiently large $n$ are

```math
 \begin{array}{lr}
 \text{Single strict comparison} & (3^n-1)/2\\[0pt]
 \text{Exterior and agreement alone} & 3^n\\[0pt]
 \text{Exterior, agreement and coverage} & 3^{n+1}-2^{n+1}.
 \end{array}
```

The familiar symmetric subset expansion already attains the first price. The signed test on random restrictions proves optimality even against asymmetric, adaptive tests including negative queries. The further factor approaching three from imposing coverage comes from persistence of a face on adding a random mark. With high probability both halves must then be occupied and neither can have zero charge. The final construction has $`|d|\le2`$. The price measures physical faces, including both triangles of an isolated cancelling pair. The single printed label circuit is reused at all positions, so its gate count can remain polynomial while that price is exponential.

[At the smallest caps](small.md#radius-and-the-first-small-constants), a supplied face and polynomial $S$ give polynomial time through $`F\le3`$ even at unrestricted radius. If the supplied box is neutral it already consumes two faces, forcing the last into the same half. The next possible count is five. A relative path example with five faces excludes this conclusion for all oracles. At exponential $S$ already three suffice for that example with a fixed negative face at radius zero. Nevertheless at most three faces still give two-sided unambiguous certificates when a face is supplied. Without a supplied witness a single full face suffices for a relative obstacle even on constant boxes.

## Comparison and evidence

I had worked on merged and unary mass and knew the basic counting classes. Before reading the seam construction for this decision I predicted the radix upper bound, planted opposite pairs, a fixed answer on a long seam, and local extraction at small scale. After comparing the [earlier seam result](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/result.md) I tested whether a general predicate on a few count could be converted without exponentially increasing the unsigned count. The signed restriction bound and the small constant cases address that risk. No linked independent review is claimed.

* **Signed geometry.** Kontogiannis, Panageas, Pollatos and Yan, [v3, 26 October 2026, Section 4, Lemmas 4.3–4.5](https://arxiv.org/pdf/2609.23879v3#page=25), already supply the endpoint, fully colored triangle and signed zero correspondence in their field construction. See also Friedl, Ivanyos, Santha and Verhoeven, [v1, Definition 8, Theorems 1–2 and Fact 3](https://arxiv.org/pdf/quant-ph/0505185v1#page=5) for oriented boundary cancellation. The present claims concern the particular printed exterior and half, unsigned budget, and cost of supplying an arbitrary face. The withdrawn analytic degree claim is excluded.
* **Prior internal comparisons.** The [slot construction](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/maps.md), [transfer via ports and routing](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/boxes.md), [clipped perimeter](https://github.com/amcnamara/research-complexity/blob/2a0932b4734483f486e215e0be9581e65cfb017a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-neutral-patches/result.md#an-observable-valid-on-every-component), [three-port special case](https://github.com/amcnamara/research-complexity/blob/3c8bf59bd99097072b3e9ad8b53e4ed66f026135/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-sparse-ports/geometry.md#a-sparse-change-along-the-seam) and [reviewed trace lemma](https://github.com/amcnamara/research-complexity/blob/1ab26ca31db20960d262f325e7ac7810cec5323b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-agreement/review.md) are used with their existing hypotheses. The actual face counts through those maps, the general restriction test, coarsening and address scaling are checked here. The [earlier literal mass identity](https://github.com/amcnamara/research-complexity/blob/1e0b9841b4de6db68597632f3439e74ff58ac086/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unary-gap/costs.md) gives the same parity coefficients in a different resource model.
* **Few counts.** Köbler, Schöning, Toda and Torán, [Definitions 2.2–2.3](https://www.uni-ulm.de/fileadmin/website_uni_ulm/iui.inst.190/Mitarbeiter/toran/few.pdf#page=3), distinguish existence and a general count predicate. Fenner, Fortnow and Kurtz, [Theorem 5.9 and Corollary 5.10](https://www.cse.sc.edu/~fenner/papers/gaps.pdf#page=17), distinguish a polynomially bounded gap from the two counts before subtraction. The former yields the earlier SPP classification. The parallel threshold queries here always respect the new unsigned promise. Compare Thakur's [2004 thesis, Theorems 3.7 and 3.14](https://urresearch.rochester.edu/fileDownloadForInstitutionalItem.action?itemFileId=1025&itemId=858#page=24) and [Hemaspaandra and Thakur](https://doi.org/10.1016/j.tcs.2004.03.004) on truth-table hardness and oracle limitations for nontrivial counting properties. Here the comparison is fixed, and the obstruction charges the active terms of both signs at once.
* **Binomial expansion.** Compare Hemaspaandra, Juvekar, Nadjimzadah and Phillips, [MFCS 2022, proof of Theorem 4.7](https://doi.org/10.4230/LIPIcs.MFCS.2022.57), on tuning counts by selecting subsets of accepting paths. Ikenmeyer and Pak, [v1, Sections 2.5 and 4.3](https://arxiv.org/pdf/2204.13149v1#page=12), treat closure properties in the binomial basis and oracle obstructions. The argument here controls a growing alternating sign pattern on a sparse domain by actual unsigned cost on its largest layer. The elementary derivations are included.

Priority is unresolved. I checked program and historical sources, semantic paper search and the [offline graph](../../../../../../../../graph/knowledge/README.md#academic-graph), including synonyms for few accepting paths, polynomial ambiguity, signed seam, counting properties and the binomial basis. Searches included citations and references under arXiv 2609.23879, 2109.14764, 2204.13149 and quant-ph/0505185, with recorded DOI counterparts, and DOI leads 10.1109/SCT.1989.41826, 10.1016/0022-0000(92)90022-B, 10.1109/SCT.1991.160241, 10.1016/S0022-0000(05)80024-8 and 10.1016/j.tcs.2004.03.004. The S2AG CS snapshot of 10 November 2026 covers citing years from 2020, Crossref to arXiv is from July 2026 and the local arXiv window extends through 25 December 2026. The DOI vector index warned of staleness. Several journal records did not resolve, and both the signed field preprint and Sperner flow had empty local link lists. External primary statements supplemented the searches. The theorem locators refer to the linked editions. Other versions and coverage outside these sources remain unchecked.

## Checks and next decision

[faces.py](faces.py) inspects 93 signed tables with 23 ties and 1,659 full faces plus ten resource controls. [checks.py](checks.py) checks 93,474 transcript restrictions, 18,434 predicate and size cases and 34 small boards. [small_check.py](small_check.py) uses a pinned neighboring fixture for three placements on each of 15 paths, and tests 108 charge multisets. [scale_check.py](scale_check.py) checks 33 boards with 17,703 original faces at three scales. These are finite checks. [Weights.lean](Weights.lean) verifies eight finite lemmas on the test weights, transcript factorization, board inequality given the per-subset signs and defects, the fictitious empty case, vote and bias. Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound` or subsets. The averages, geometry, wiring, complexity classes, probability and oracle stages remain hand proofs.

A distinct next decision is how many **individually promised** threshold queries are needed for a general predicate of polynomially many witnesses. On the sparse parity test the current lower bound rules out one many-one question while querying every cutoff suffices. A first test would allow two parallel comparisons with arbitrary Boolean decoding. No question may exceed its unsigned budget on any permitted input.

Replay from the repository root with the pinned sibling math checkout.

```sh
set -eo pipefail
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-few-faces
for f in faces checks small_check scale_check
do
  python3 -B "$d/$f.py"
done
node graph/github_math.cjs "$d"/{counts,weights,small,scale,result}.md
node --test graph/test_markdown_math.cjs
work="$PWD/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-few-faces"
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/Weights.lean"
```
