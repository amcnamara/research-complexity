# Eight boxes suffice in four coordinates at the rounded lower bound

**MINIMALITY · decoder · candidate.** In the [exact hidden-label model](../sb-array/square.md#costs-and-the-box-formulation) at `853ec9cb59cd920eed4b55772bd551c810bd13a5`, let $t=4$ and allow $M$ boxes with $8\le M\le10$. For every positive $h,b$,

```math
K=\lceil 2h/3\rceil,\qquad Q=bK.
```

This includes $p=3$, even for single-bit entries and every remainder modulo three. The result follows from established geometric ingredients with a common decoder. It requires no assumption on the patterns in other optimal layouts.

## Price of the projection

Use $`[h]=\{0,\ldots,h-1\}`$ and $k$ for a proposed maximum side size. Any supplier partition enlarges to a box cover by using its projections. Conversely one can assign each word the first containing box, shrinking projections. Varying the unrestricted table on a size-$k$ projection of a partition forces at least $2^{bk}$ reports. The reader knows only the coordinate, index and bit to query, in addition to the report. Different patterns on this projection must be distinguishable by one of those queries. In particular $Q\ge bK$ for deterministic exact answers at fixed length.

The discrete form of [Kopparty and Sha, *Small Shadow Partitions*, v1, 29 October 2024, Theorem 3.6 and Appendix A](https://arxiv.org/pdf/2410.22040v1#page=8) requires at least $L_d$ boxes in dimension $d$, where

```math
L_0=1,\qquad L_{d+1}=\lceil hL_d/k\rceil.
```

Indeed every slice needs $L_d$ boxes and each box meets at most $k$ slices. If $3k\lt 2h$ the four successive bounds are at least $2,4,7,11$. Thus $k\ge\lceil 2h/3\rceil$. At $k/h=2/3$ the iteration gives $2,3,5,8$. This prices arbitrary shapes by their projections, without imposing cyclic intervals.

## Cover and report

Take the path on four vertices in [Kuang and Wang, *Covering the ternary cube by binary subcubes*, v1, 13 August 2026, equation (3) and Lemma 2.2](https://arxiv.org/pdf/2608.13252v1#page=3). In this forest the vertex sets inducing only even degrees are precisely independent sets. For each, omit color zero at selected vertices, one at unselected vertices with an odd number of selected neighbors and two elsewhere. The eight omitted words are

```text
2222  2210  2101  1012  1020  0122  0110  0201
```

Every ternary word differs from some listed word at **all four positions**. This finite fact is also checked directly below. Color index $i$ by $i\bmod 3$. For a label, take all indices except the omitted color at each position. The supplier picks a label avoiding its four colors before knowing the requested coordinate. At least $r=\lfloor h/3\rfloor$ symbols are omitted per side.

In each consecutive triple of indices the reader's three fixed outputs are $x,y,x+y$, for words of $b$ bits with addition by exclusive or. The observer can match either two entries by choosing $x,y$, since the label and requested coordinate tell it the omitted color. It sends these two words per triple, followed by all remaining entries. The reader takes the queried bit of the prescribed output for its index. This costs $b(2r+h-3r)=b\lceil 2h/3\rceil$ bits with no label header. These are public deterministic maps with zero error on all legal queries.

Together with the [parent regimes](../sb-array/result.md#what-the-reader-gets) this leaves **no gap for any $p\le3$**, conditional on those hand arguments. The other missing case $t=p=3$ uses two balanced blocks on each axis. Volume gives $8K^3\ge h^3$, and the offset within the block decodes a list padded to $\lceil h/2\rceil$ entries. The reasoning for $t=4$ above stands separately from the parent localization theorem.

## Replay and scope

* [Eight.lean](Eight.lean) proves `Eight.path_cover` on the 81 ternary inputs, `Eight.parity` for an arbitrary additive commutative group, and `Eight.lower` under the four numerical slice inequalities. The first uses `propext`, the other two also use `Classical.choice` and `Quot.sound`. Slicing, replication and the bit accounting remain hand deductions.
* [eight.py](eight.py) derives the eight words and checks every supplier word and every side pattern for $1\le h\le20$ at $b=1$ and $1\le h\le10$ at $b=2$. Respectively 722666 and 25333 words, 87373 and 58977 projected patterns, counting each omitted color separately.
* Run `python3 -B eight.py` and use the [parent build instructions](../sb-array/square.md#attribution-and-replay) with `Eight.lean`. Lean 4.19.0, mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, `--trust=0 -DwarningAsError=true`.

The two preprints supply the projection count and a construction on three letters. No priority claim for those, the small covering number or its elementary lift. The decoder conclusion concerns a different optimization with a fixed report alphabet. Independent review remains open.
