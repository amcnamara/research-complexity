# Every crossing tuple occurs on a one-edge control with short cycles

The [two-cycle test](padding.md) leaves the signed matrix intact. This gives a sharper boundary for **four numbers** from a promised graph. Take the two directed crossing counts $`a,d`$, the entrywise variation $V$ after cancelling reverse pairs, and the rational rank $R$ of that signed blue-by-red matrix. These also determine the two directed ranks and the variation before cancellation.

* Every attainable $`(a,d,V,R)`$ occurs exactly on a locality-four family whose answer is the all-zero truth-table entry of the successor colour output. The only path with endpoints has one edge. The other nontrivial components are cycles of length at most four.
* Even if **all** new nontrivial cycles must change colour at every step, allowing lengths two, four and six lets any two promised inputs with the same answer reach identical tuples. Only functions of $`b=a-d`$ are invariant on tuples under this padding. This assertion concerns arbitrary multiplicities. Literal full layers are more restrictive.

Both constructions use $`O(m)`$ coordinates for an original $m$-bit graph. They are existence statements with the counts supplied. No procedure to extract the tuple from an arbitrary description is assumed.

## 1. The range of the four numbers

Use the [same conventions](padding.md) throughout. Write $`h=2^{m-1}`$. Let $q$ count blue–red pairs used in both directions. They are disjoint two-cycles by mutuality. After their removal there are $`k=d-q`$ negative entries and $`k+b=a-q`$ positive entries. Set $`r=R-b`$. Then

```math
(a,d,V,R)=(q+k+b,\ q+k,\ 2k+b,\ r+b),\qquad
q,k\ge 0,\quad \lceil k/2\rceil\le r\le 2k. \qquad (1)
```

This is an exact characterization over all widths, with $`b\in\{0,1\}`$ and all parameters integral. At a fixed width further packing conditions apply, for example $`q+k+b\le h`$.

**Proof of necessity.** Discard all same-colour edges as well. The support is now a disjoint union of alternating paths and even cycles. Multiple components give disjoint rows and columns. For a path of $s$ edges, the rank is $`\lceil s/2\rceil`$. The smaller side has that size. Pair consecutive vertices starting at one end and take the corresponding square minor. In path order it is triangular up to transposition, with diagonal entries of absolute value one. For a cycle of $2j$ edges, $`j\ge2`$, the matrix is $`I_j`$ minus a cyclic shift up to ordering and sign. Its kernel consists of constant vectors, so its rank is $`j-1`$.

For any such component let $`p,n`$ count positive and negative entries and $`\rho`$ be its rank. Then $`2p\le 2\rho+n`$ and $`\rho\le p+n`$. Indeed on paths $`\rho=\max(p,n)`$, and on cycles $`p=n=j\le 2(j-1)`$. Add these inequalities and use $`p=k+b,n=k`$ for the totals. The lower inequality gives $`k\le 2(R-b)`$, and the upper gives $`R-b\le 2k`$. This argument uses the promise only to set the difference to $b$. An off-promise graph can have the same difference.

## 2. Reproducing the exact tuple with a visible answer

Use a blue source with a single edge from $`(0,0)`$ to $`(b,1)`$, with the second coordinate a marker. For each listed edge set the successor at its tail and predecessor at its head. Leave all unspecified proposals fixed. This edge contributes $`(b,0,b,b)`$ and leaves the source predecessor fixed. All remaining contributions below are on disjoint vertices. Words list colours in cyclic order with different vertices at different positions.

| Word | Change in $`(a,d,V,R)`$ | Change in $`(q,k,r)`$ |
|---|---|---|
| $BR$ | $`(1,1,0,0)`$ | $`(1,0,0)`$ |
| $BRR$ | $`(1,1,2,1)`$ | $`(0,1,1)`$ |
| $BBRR$ | $`(1,1,2,2)`$ | $`(0,1,2)`$ |
| $BRBR$ | $`(2,2,4,1)`$ | $`(0,2,1)`$ |
| $BRBRBR$ | $`(3,3,6,2)`$ | $`(0,3,2)`$ |

For the triangle the two crossings share one row. For the nonalternating quadrangle they have separate rows and columns. The other ranks follow from cancellation or the cyclic shift computation.

Add $q$ reciprocal pairs. For the triangle, nonalternating quadrangle and alternating quadrangle respectively use multiplicities

```math
(t,u,v)=
\begin{cases}
(2r-k,0,k-r) & r\le k,\\[0pt]
(2k-r,r-k,0) & r\gt k.
\end{cases}
```

They are nonnegative by (1), with $`t+u+2v=k`$ and $`t+2u+v=r`$. Only one quadrangle type is needed at a time. Thus three slots suffice beyond the base. No added component contains an endpoint. In particular the red case can have arbitrarily large rank despite exactly one red endpoint. The blue case can have arbitrarily large rank with no red endpoint. For example $`q=0,k=h-1,r=2k`$ works for both colours at growing $m$ using only the nonalternating quadrangles. Section 4 prints the family with locality four and $`2m+5`$ bits per vertex. This proves sufficiency in (1) by choosing $m$ large enough for the multiplicities.

## 3. What remains invariant when every added cycle alternates?

In coordinates $`(q,k,r)`$ the increments for lengths two, four and six are

```math
(1,0,0),\qquad(0,2,1),\qquad(0,3,2).
```

They change neither the source nor $b$. With only pairs, the complete tuple invariants are functions of $`(b,k,r)`$. With pairs and fours, they are functions of $`(b,k-2r)`$. Necessity follows by raising $q$ and, in the second case, $r$ on the lower side to their respective maxima across two inputs. Equal $`k-2r`$ then forces equal $k$. Sufficiency follows from the increments. Unused vertices can be loops or isolates, which contribute zero. If every padding step must instead fill all new tag layers with reciprocal pairs, even $`h-d`$ survives when the ambient width is recorded, since both $h$ and $d$ increase by the number of new pairs. In fact $`(h-a,h-d,V,R)`$ is then complete for the tuple with width. Repeating the literal operation up to the larger width matches all entries if these four values agree. This last comparison allows the locality increase proved in [the tag calculation](padding.md).

With six-cycles as well, the last two increments have determinant one in the $`(k,r)`$ plane. There is no congruence obstruction. For an explicit nonnegative construction at common original width, add the following numbers of pairs, fours and sixes respectively.

```math
i=h-q,\qquad j=2h+3r-2k,\qquad l=3h+k-2r.
```

Using $`0\le q,k\le h`$ and (1), these lie in $`[0,h],[0,6h],[0,3h]`$. The final values are

```math
(q+i,\ k+2j+3l,\ r+j+2l)=(h,13h,8h).
```

Consequently the final tuple is $`(14h+b,14h,26h+b,8h+b)`$ on both sides with the indicated value of $b$. Different original widths can first be equalised by appending coordinates left fixed by $S$ and reset to zero by $P$. Every nonzero extra assignment fails both mutualities. For two inputs of the same colour this proves equality of any padding-invariant function of the tuple, even a nonlinear one. The reverse direction follows because each cycle is balanced. The normalisation uses the input tuple in choosing the multiplicities. This argument gives no efficient canonicalisation from the raw tables.

## 4. Printing arbitrary multiplicities at constant locality

Here is a direct construction, since an unbounded tag test would invalidate the comparison. Use a two-bit tag preserved by both maps. Tag zero selects the base and the other three values select distinct cycle types. In a cycle slot, use a payload consisting of the first bit $c$ and one or two index bits. Implement the chosen directed cycle on distinct payload values with the prescribed colours, using the permutation and its inverse. Give unused payloads self-loops.

For a slot needing $M$ cycles with $`0\le M\lt 2^\ell`$, append or reuse two $`\ell`$-bit words $`x,y`$ and one bit $w$. Use low-to-high digit order, starting at index zero. The successor leaves this whole block fixed. The predecessor leaves $x$ unchanged and applies the following simultaneous update $g$ to the block. All right-hand sides use the input, with $`y_{-1}=0`$ and $`M_i`$ the fixed digits of the selected multiplicity.

```math
y'_i=\begin{cases}
y_{i-1}&x_i=M_i,\\[0pt]
[\,x_i\lt M_i\,]&x_i\ne M_i,
\end{cases}
\qquad
w'=\begin{cases}
0& y_{\ell-1}=1,\\[0pt]
1-w& y_{\ell-1}=0.
\end{cases}
```

There is exactly one fixed assignment to $y$ for each $x$, by induction on $i$. Its bit $`y_i`$ compares the integers formed from the lowest $`i+1`$ digits of $x$ and $M$, recording strict inequality. Thus $w$ has exactly one fixed value, zero, when $`x\lt M`$, and none otherwise. Every update reads at most two block bits and two tag bits. The digit $`M_i`$ is encoded in that table. There is no global comparison wire.

On each tag the maps have product form $`S(u,z)=(s(u),z)`$ and $`P(u,z)=(p(u),g(z))`$ for payload $u$ and auxiliary block $z$. A mutual edge requires exactly a mutual payload edge and the same fixed $z$ at both ends. Bad assignments are isolated, even when one update sends them to a good assignment. Hence there are exactly $M$ active copies of the prescribed cycle and no additional crossing or endpoint.

**Exact tuple controls.** Take $`\ell=m`$ for a tuple coming from width $m$. Each multiplicity in Section 2 is at most $`h\lt 2^m`$. Use the payload $`(c,\text{marker})`$ on every tag, with the one-edge control on tag zero. On that tag let $g$ reset the entire auxiliary block to zero. These rules use $`n=2m+5`$ vertex bits. Each payload coordinate reads at most the two payload bits and both tags. Each other coordinate reads at most four bits, so $`L=4`$ suffices. The source is all zero and its only other endpoint has $`c=b`$. Declare both tags and both payload bits for the successor colour table even if redundant. Its all-zero row is $b$ for the entire family at every length.

**Normalising an arbitrary base.** Take $`\ell=m+2`$ and two payload index bits, so there are $`n=2m+10`$ coordinates. The largest requested multiplicity is at most $`6h\lt 2^\ell`$. On tag zero, use $c$ and the low $`m-1`$ bits of $x$ as the old vertex. Apply the old maps there. All other coordinates except the tags are auxiliary on this layer, copied by the successor and reset by the predecessor. Again the only mutual edges on this layer are the embedded base edges with zero extra bits. For the colour output the union of the dependencies has size at most $`K+5`$ from the old names, three payload bits and two tags. An old suffix position needs at most $`K+3`$ including its own input and the tags. The other outputs need at most five. This establishes $`L=K+5`$ independent of the chosen counts. The construction also allows arbitrary counts of the same three cycle types by increasing $`\ell`$ to fit the largest binary count.

**Size and access.** With either bound $L$, charge $2nL$ name slots of $`\lceil\log_2(n+1)\rceil`$ bits, $`2n2^L`$ table slots of one bit, $`2n\lceil\log_2(L+1)\rceil`$ arity bits and a length header. Total length is $`O_L(n\log(n+1))`$. Tag fan-out can be linear. Given counts in binary the tables can be printed by enumerating the at most $`2^L`$ entries per coordinate, using the indicated names and digits. To equalise printed lengths for the exact tuple comparison, add neutral coordinates to the original up to $`2m+5`$ and use common capacity $`\max(K,4)`$ with unused name and table slots padded. This comparison allows the stated increase of dimension and locality. It makes no claim of fitting every tuple in the original cube.

## 5. Which inference fails?

On the entire family of Section 2 a single fixed-position input wire per formatted length suffices with zero error. One uniform pass over the printed description also suffices, including header handling, with arbitrary output outside this family. There is no preprocessing of a hidden graph, advice or randomness. On the matched examples $R$ can grow exponentially in $m$ while the printed length grows only as $`O(m\log(m+1))`$. Thus even at matched printed length after the stated enlargement, the tuple alone cannot certify high cost for **every restricted family exhibiting it**. Any tuple function invariant under the alternating paddings of Section 3 reduces on promise to a function of the answer.

The distinction between a family and the entire promise matters. A machine required to be correct on every description might face constraints across many inputs that these controls never test. The argument leaves open bounds using such constraints, the cost of recovering the statistics themselves, restrictions at an exact smaller locality, and observables of the labelled graph. A useful next test would fix a family closed under these paddings and identify a relation between different descriptions that every correct completion must respect, beyond the individual tuples.

## 6. Evidence and attribution

Before comparisons I predicted that subtracting on common labels protects the rank against reciprocal pairs but can fail on longer cycles. The [control](../../../../../../CONTROL.md) at `42aa24a52fe90123a9fdf7eb7d71019900045588` already supplied the one-tag counts. The later range and matching predictions were recorded before the finite tests. The deductions here are the joint range, the short-cycle realizations with explicit wiring and the limits on invariants of this tuple. All arguments above are self-contained. Priority remains open.

* [Liao, Sotiraki and Zampetakis, v1, 8 December 2026, Definition 3.7 and Theorem 3.11](https://arxiv.org/pdf/2612.13413v1#page=10) give the exact endpoint convention and constant-locality completeness for search. The manuscript is [listed for ITCS 2027](https://itcs-conf.org/itcs27/itcs2027-accepted.html). The theorem does not impose agreement of endpoint colours. No hardness is imported.
* The component ranks are standard. After reciprocal cancellation the skew-adjacency matrix of the crossing graph has blocks $`0,H,-H^{\mathsf{T}},0`$ and twice our rank. Compare [Li and Yu, v1, 29 April 2014, Lemmas 2.1, 2.3 and 2.4](https://arxiv.org/pdf/1404.7230v1#page=4), including their references 9 and 14 for cycles. A consistently directed even cycle has positive orientation sign in their convention. See also the [2015 published version](https://doi.org/10.1360/012014-51). Numbering here follows the preprint. The claims about succinct descriptions and the joint tuple are separate.
* [Lee, Zenodo manuscript dated 16 December 2026, Lemma 3.4](https://zenodo.org/records/25293698/files/Main.pdf#page=10) uses local gate re-evaluation along reciprocal slots to force exact traces. I inspected the indexed primary text. Here one map keeps the auxiliary block fixed, so only a single triangular fixed-point test and a rejecting bit are needed. I did not audit the wider claims or verify later editions.

Searches on 29 December 2026 UTC covered the programs index, historical lexical and semantic matches, public text and metadata for cycle padding, reciprocal crossings, crossing rank, skew-rank and Exact-EOL, plus external title and keyword checks. The historical index flagged staleness. The local academic snapshot used arXiv 316 with changes to 25 December, S2AG CS of 10 November and Crossref-to-arXiv of July 2026. Reference and citation queries for both arXiv IDs, arXiv DOIs, the Li–Yu publication DOI and Lee's record and concept DOIs returned no usable citation neighbourhood. Unresolved provider identifiers, incomplete older citations and recent deposits limit the comparison.

### Replay and coverage

Run the [first checks](padding.md) as well as

```sh
dir=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-padding
python3 -B "$dir/realization.py"
(cd lean && ~/.elan/bin/lean "../$dir/Realization.lean")
(cd lean && ~/.elan/bin/lean "../$dir/Comparator.lean")
```

[Python](realization.py) uses exact rational elimination from [the padding tests](padding.py). It checked all 26,374 ordered pairs of partial matchings with difference zero or one on one through four labels per side. This is a superset test without source constraints. It also built local tables and compared them with direct proposals on every vertex in 102 exact controls and seven padded examples, checking the full signed endpoint list, tuple and applicable locality. One mixed example retained both colours. Its cut sum one does not force an answer.

[Realization.lean](Realization.lean) proves the product guard law, the inequalities from the stated component contributions, the nonnegative cycle multiplicities and the common target. [Comparator.lean](Comparator.lean) proves that fixed auxiliary assignments correspond bijectively to the integer labels below the selected limit. Pinned Lean 4.19.0 reports `propext` for `guard` and `propext`, `Classical.choice` and `Quot.sound` for `bounds`, `residual`, `copies`, `common`, `active` and `indexing`. The graph decomposition, matrix ranks, full table assembly and complexity implications remain hand arguments. No independent review is claimed.
