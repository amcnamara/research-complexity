# Evidence and search limits

## Status of the comparison

The [attribution note](prior.md) uses published results and selected preprints as comparisons. Its shared-height calculation is a hand derivation. [The network comparison](conversion.md) uses the numbering of Hertrich–Loho v4, 28 May 2026. The [SIAM record](https://doi.org/10.1137/25M180130X) is dated 9 November 2026. The journal PDF was inaccessible here. The linked v4 statements and proof, including the output convention, were checked. The [lift refinement](lifts.md) uses established polyhedral results. No published result was imported as an independent project verdict. No class or priority conclusion follows.

**Further comparison on signed circuits.** Sameh Mohamed's [22 December v3, Lemma 7.1](https://zenodo.org/records/25544872/files/minkowski-summands.pdf#page=15) and [25 December v3, Lemma 13.1](https://zenodo.org/records/25629908/files/price-of-subtraction.pdf#page=23) both credit Hertrich–Loho Proposition 4.2. They split binary max, addition and subtraction gates with nonzero real scalar multiplications into monotone scalar tropical circuits. For $s$ gates in total the positive circuit has **Further comparison on signed circuits.** Sameh Mohamed's [22 December v3, Lemma 7.1](https://zenodo.org/records/25544872/files/minkowski-summands.pdf#page=15) and [25 December v3, Lemma 13.1](https://zenodo.org/records/25629908/files/price-of-subtraction.pdf#page=23) both credit Hertrich–Loho Proposition 4.2. They split binary max, addition and subtraction gates with nonzero real scalar multiplications into monotone scalar tropical circuits. For $s$ gates in total the positive circuit has 2\,\mathrm{size}_{+} + W\le8s`$ with additions counted by **Further comparison on signed circuits.** Sameh Mohamed's [22 December v3, Lemma 7.1](https://zenodo.org/records/25544872/files/minkowski-summands.pdf#page=15) and [25 December v3, Lemma 13.1](https://zenodo.org/records/25629908/files/price-of-subtraction.pdf#page=23) both credit Hertrich–Loho Proposition 4.2. They split binary max, addition and subtraction gates with nonzero real scalar multiplications into monotone scalar tropical circuits. For $s$ gates in total the positive circuit has \mathrm{size}_{+}`$ and incoming maximum wires by $W$. Their displayed replacement for a maximum uses one maximum after adding the two cross terms. Its comparison equals the original comparison because both arguments acquire the same shift. This is another reason to attribute splitting to prior work. A bound on $s$ does not price only physical maxima when arbitrary linear forms are free. These are preprint comparisons, with no downstream reliance on the assignment results.

The [positive-scalar tropical bounds](https://arxiv.org/pdf/2607.11540v2#page=3) of Hertrich and Stargalla, v2, Theorems 1.1–1.2 and Corollaries 1.3–1.4 concern matching and directed spanning trees under different sign assumptions. [Masden](https://doi.org/10.1137/24M1646996) appeared in June 2025. References to Theorem 14 and Lemma 16 here follow [arXiv v1 of 15 July 2022](https://arxiv.org/pdf/2207.07696v1#page=4). The conditional codimension count there cannot be applied to arbitrarily repeated identical comparisons.

## Search on 30 December 2026 UTC

The starting checkout was `d4db31edbfa303d83a1a78e3e0998a5a488641fb`. I compared the [marked-cover closeout](../../../../../marked-covers/runs/marked-covers-dec29/reports/2026-12-29-183405-closeout.md), [cancellation closeout](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-040616-closeout.md) and [sprint comparison](../../../../PRIOR-ART.md) there. The historical claims and the later block construction have separate pins in [prior.md](prior.md). The marked geometry gives a different realization problem. The sparse and dense displays, robustness, matching calls and the integer box each need their own transfer.

I searched the programs and local history, used lexical and vector searches in the papers collection, and followed terms and identifiers in the offline academic graph. I compared primary statements and references on arXiv, Hexagon, author sites and publisher or repository copies. Search families included correlation, Boolean quadric, cut and binary polytopes, counts of faces and facets, ordered prefixes, supermodular concave envelopes, staircase triangulations and Cayley embeddings, virtual extensions, signed circuits, ReLU complexes and activation signs. In particular, the supermodular search located Xu–Adams–Gupte, and the citation search from Goemans located Dewez–Gillis–Glineur. Neither a title nor a citation edge was used as a theorem statement.

The local sources were arXiv release 316 with updates through 29 December, Crossref links to arXiv from July 2026, and S2AG CS v2 from 10 November 2026 with CS endpoints and citing years from 2020. Selected incoming and outgoing **S2AG edge counts** follow. Each row uses linked identifiers once. The figures are search coverage, including records outside the question.

| Seed | Incoming | Outgoing |
|---|---:|---:|
| Goemans, `10.1007/s10107-014-0757-1` | 35 | 0 |
| Fukuda, `10.1016/j.jsc.2003.08.007` | 28 | 0 |
| Dewez–Gillis–Glineur, `10.1016/j.dam.2020.09.028` | 5 | 18 |
| Grande–Padrol–Sanyal, `1601.02416` and `10.1007/s00454-017-9925-4` | 2 | 0 |
| Hertrich–Loho, `2411.03006` | 12 | 45 |
| Masden, `2207.07696` | 24 | 21 |
| Vielma, `1704.03954` and `10.1007/s10107-018-1258-4` | 14 | 0 |
| Bach, `1111.6453` and `10.1561/2200000039` | 233 | 0 |

**Gaps.** Searches included both preprint and journal identifiers where located. Separate S2AG endpoints for the recent Hertrich–Loho and Masden journal DOIs did not appear. The OpenAlex update found 23 incoming entries for each of the two Hertrich–Loho identifiers, 34 for Masden's DOI, two for Qu–Lee `2610.35689` and zero for Castillo–Ferroni `2608.27247`. These counts overlap. The shared requests recorded incomplete refreshes because that provider did not supply outgoing references. An S2 update for `2411.03006` separately listed 18 incoming and 55 outgoing. The arXiv editions of Xu–Adams–Gupte and Qu–Lee lacked matching CS endpoints in the batch checks. A citation from a paper on beta-acyclic hypergraphs to `2012.06394` does not make the two works editions of each other. The December Castillo–Ferroni paper is a separate Hexagon identifier. Recent material can postdate the entire citation snapshot. The search does not rule out an earlier packing or a sharper signed comparison count.

At 05:46 UTC the shared queue still listed page requests for `1111.6453`, `math/9909177`, `2608.17127` and `2607.11540`, and citation requests for `2012.06394`, `2610.35668` and `10.1016/j.dam.2020.09.028`. These were indexing gaps. The primary passages used here were directly available. The theorem numbers refer to the linked editions, without assuming that an unseen revision retained the numbering.

## Formal coverage and replay

[Omit.lean](Omit.lean) counts all codes with a set of at most $D$ marked indices and one bit at each remaining index. `Omit.bound` proves the injection bound assuming the full choices are fixed on marked indices and the marked set and choices together determine the object. Apply it to one representative price per exposed face. Terms with $j\gt G$ vanish. Both `#print axioms` reports use only `propext`, `Classical.choice` and `Quot.sound`. Lean 4.19.0 at `6caaee842e94` used the existing Mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The basis construction, optimization, dimension bounds, limiting argument, source comparisons and asymptotic estimates are outside this file. No numerical search was used as proof.

From the repository root run

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/count-prior
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" --trust=0 -j2 -DwarningAsError=true "../$d/Omit.lean"
)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
