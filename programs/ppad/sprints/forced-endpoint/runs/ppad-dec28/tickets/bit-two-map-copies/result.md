# One copy per map suffices for exact subdivision

**Yes, as a candidate for [structure](../../../../../../OBLIGATIONS.md).** For old and new locality two, the [construction](construction.md) gives a uniform positive projection of fixed-width descriptions, including the variable wiring. On **every** valid source it gives exactly the old mutual graph with directed edges subdivided, plus isolates. Zero stays the distinguished source. Every embedded vertex keeps its colour and both incidence flags, including on disconnected components and mixed inputs.

| Resource | Guarantee |
|---|---|
| Vertex width for $m$ old bits | $`\Theta(m)`$ bits |
| Full print including names | $`\Theta(m\log(m+1))`$ bits |
| Each old name position | Once in the new successor and once in the new predecessor |
| Each old table or arity position | Once overall |
| Worst edge stretch | $`\Theta(2^m)`$ |
| Directed counts, blue-to-red first | $`(2^{m-1}+\delta,2^{m-1})`$ for old signed imbalance $`\delta`$ |

An [optional variant](offset.md) also attains the earlier smaller offset $`D=2^{m-1}-2^{m-1-\min(2,m-1)}`$, with counts $`(D+\delta,D)`$. It handles the predecessor colour names as parameters with one copy overall. The other resource bounds are unchanged.

Width is at least $m$ by the embedding. The lower stretch comparison uses only a matching and preservation of the embedded colours. There is no fan-out bound on the *contents* of a vertex. Output records have two named inputs. The printer fixes the shape before seeing the values and does no instance-dependent computation beyond copying literals.

## What changes at two copies

The [one-copy lower bound](../bit-linear-subdivision/bounds.md) at `dd920eac518286780f7b67a218f8b4541a422786` gives $`\Omega(m\log m)`$ vertex bits even with unbounded stretch. At linear width it forces all but $`O(L/\log\log m)`$ positions of an $L$-bit input into both maps. Combined with that candidate, the **minimum maximum multiplicity at linear width is two**, and the number of copied positions counting repetitions in this construction is $`2L-O(m)`$ for the fixed two-name format. This statement counts copies separately from the constant positions in the printout. The [ordered circuit obstruction](../bit-two-copies/two.md) at `5ec85498ff1129683dca7d371d44de50a50c6653` starts from a shared gate list. Its two-copy bound for preserving red sinks does not apply to the simultaneous local tables here.

The two arguments that make the construction work are independent in purpose.

1. [The compiler](compiler.md) puts two arrays of gathered argument bits in the label. Each forward update physically reads one of them through the old names, and each backward update physically reads the other. A masked comparison forces the returned bits from the opposite direction. Three XORs exchange the arrays, so the graph can introduce or forget one operand while maintaining a certificate on the other.
2. [The group bound](groups.md) partitions blue heads using selector bits of the labels. A failure independent of the free group certifies a whole block of misses. Few misses remain in the other blocks. [The two directions of traversal](construction.md#open-blocks) turn at every actual red-to-blue arrival, assigning the next interval to that old edge. No correction cycle is left over. This avoids paying logarithmic depth on the first edge for every head.

The **cancellation** is a different fact. All red excursions add one crossing of each sign. Hence the signed count stays $`\delta`$ by telescoping on each subdivided edge. The specific layout makes crossings a matching, so their signed matrix on blue rows and red columns has absolute entry sum and rational rank $`2^m+\delta`$. These observations impose no requirement that a decision procedure build the layout, evaluate those statistics or pay the stretch. A separator on this image pulls back by reading constants and input literals, with a constant factor in length. The unrestricted lower-bound step remains open.

## Exposure, failed expectation and verification

I wrote [the padding](../bit-blind-padding/result.md) at `098bfedf2764c27977cc3dcb255f67dc614680d4`, [the earlier exact subdivision](../bit-no-detours/construction.md) at `7c369a26f6c1c6dd1ddfa7000a63e0a20b7c1e8a` and the cited one-copy obstruction. I had seen the separate ordered single-copy comparison. Before new comparisons I predicted a positive result using two reusable sets of address checks, with a risk of logarithmic overhead on the source path. The earlier linear padding allowed extra cycles. The exact single-copy layout cost $`O(m^2\log(m+1))`$ vertex bits. The main layout uses a larger offset. The optional variant recovers the earlier one.

[paired.py](paired.py) tests the earlier [paired addresses](../bit-linear-subdivision/control.md) at width eight, for both maps, both columns and all four settings, with $`r=2,k=1`$ in the block test. All old source paths begin at zero and end at the same blue word. Both diagonal settings put all 256 crossings on that path. On a mismatch I initially expected 252 because the other two paths require four crossings. One of their red-to-blue edges **also** takes a remaining miss in its block. The observed and accounted total on the source path is 250. The full graph has 128 crossings in each direction throughout. The old fixed-map splicing inference fails because changing the address now changes both maps.

[printed.py](printed.py) prints and parses the new lookup layer with three-bit operands. The primary copies and valid operation markers are supplied at the boundary. The test builds the displaced OR trees, reads, return updates, bit indicators and private indicator guards with the fixed zero-source flip. It checks both directions of 1,484 transitions and the initial return. The fixture uses 2,468 positions including boundary data, 1,644 printed records per direction. All 24 single literal flips change exactly one position each way. [switch.py](switch.py) separately tests corrupt declarations and arbitrary observed bits. [The diagram replay](construction.md#7-verification) checks interval ownership, endpoint signs, graph exhaustion and crossing counts.

All three Lean files check selected lemmas with Lean 4.19.0, using Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` for the group count. Their proofs and axiom reports are linked from the respective notes. The incidence, composition and size proofs are by hand. No test enumerates the entire final cube or implements the whole projection. Independent review is open.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-map-copies
for file in partition switch printed lanes paired offset
do
  python3 -B "$d/$file.py" || exit 1
done
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && for file in Groups Switch Owners
do
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/$file.lean" || exit 1
done)
```

## Attribution and scope

- [Rubinstein, v2, Definition 5.1 and Theorem 5.2](https://arxiv.org/pdf/1606.04550v2#page=22) gives the partial-circuit comparison for LocalEndOfALine, with a separate membership test and boundary outputs. [Liao, Sotiraki and Zampetakis, v1, Definition 3.7 and Theorem 3.11](https://arxiv.org/pdf/2612.13413v1#page=10) address exact search for some fixed locality. Neither statement supplies the copy and exact graph guarantees used here.
- [Lee, version 1.0.0, Lemmas 3.1, 3.3, 3.4 and Theorem 4.1(1b), pp. 9–12](https://zenodo.org/records/25293698/files/Main.pdf#page=9) supplies the prohibiting triples, shifted tests and slot approach behind the pinned earlier constructions. I used the locally indexed primary pages when direct retrieval failed. The new timed copies, paired read changes and allocation of crossing intervals are justified separately. No search hardness conclusion is imported.
- For the first failure argument compare [Lovett, Wu and Zhang, v2, Definition 2.4 and Lemma 2.12](https://arxiv.org/pdf/1909.10658v2#page=8) and the [STOC record](https://doi.org/10.1145/3357713.3384241). They bound the expected number of useful indices under a random restriction. Here the elementary count is on each fixed nonselector slice. It charges the group containing a leaf of the first failure. No random restriction theorem is a premise.

I checked program, historical, semantic and current public results for subdivision, reversible reuse, exact local endpoints, projections and first-use restrictions. The local academic graph had S2AG CS dated 2026-11-10 with citing years from 2020, arXiv 316 through 2026-12-25 and Crossref to arXiv from 2026-07. I checked incoming and outgoing leads for the cited preprints, the Lee concept and record DOIs, the Liao et al. preprint DOI, the Lovett et al. publication and Rubinstein's [FOCS](https://doi.org/10.1109/FOCS.2016.35) and [SIGecom](https://doi.org/10.1145/3055589.3055596) identifiers. Only partial incoming coverage was available, no useful reference lists, and no matching FOCS entry there. A broad full-text query ran out of temporary space. Targeted title and identifier checks completed. The historical graph reported staleness and edition coverage remains incomplete. Priority is open.

**Next decision.** Can the vertex width reach $`(2+o(1))m`$ with the same per-map copy constraint, subdivision and stretch? The earlier lower bound on positions used in both maps already forces $`n\ge(2-o(1))m`$ with fixed two-name records. This construction spends a separate output record per gathered argument plus auxiliary fields. A leading-constant improvement would have to address that physical cost.
