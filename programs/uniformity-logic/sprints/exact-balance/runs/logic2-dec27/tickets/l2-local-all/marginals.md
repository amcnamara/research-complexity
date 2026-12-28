# The last missing joint count after all pairwise tests

LOCAL · [definitions](reduction.md#the-profile) · [two remaining profiles](charge.md) · [replay](marginals.py) · candidate

In the no-leaf class of girth at least seven, keep at least 47 live sites and a fixed isolate stratum. Set aside the exact counts of the profiles outside the twelve ordinary cases in [the reduction](reduction.md). Count separately the complete third-layer support and the complete fourth-layer support. Include the earlier [joint lateral and saturation bits](https://github.com/amcnamara/research-complexity/blob/ce3983378cf8201ba90939c1cb684571376d2a02/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-pair/pair.md). This still leaves the two unresolved profiles open. Adding **all pairwise** counts of the elementary letter tests and these bits determines `NP-GS` but can leave `PQ-GS` undetermined, even for exact half. This is an obstruction to that population statistic on a graph.

## What is missing

On the twelve cases let $L$ indicate a lateral edge, and let $N,P,Q,S$ stand for the uppercase letters occurring. The fourth support is $G$ or $GS$. Write $`[X]`$ for the number passing test $X$ and juxtapose tests for conjunction. Subtract the set-aside populations first. Then

```math
 \#\texttt{N-GS}=[S]-[LS],\qquad
 \#\texttt{NP-GS}=[LS]-[QS].
```

Among the $`[QS]`$ sites there are four possibilities for $N,P$. The $N$ and $P$ margins on this subset follow from $`[NS],[PS]`$ by subtracting the contributions from the two computed rows. This leaves one scalar in a two-by-two table. In fact

```math
 \#\texttt{NPQ-GS}=[NPS],\qquad
 \#\texttt{PQ-GS}=[PS]-\#\texttt{NP-GS}-[NPS].
```

The remaining cells follow by subtraction, then all rows without $S$ follow from the given third supports. The same calculation can be made within each degree. These are identities on a common graph. They supply no realization rule for the scalar.

## Controlled changes

Use the numbered cubic tree through depth three of [the packing proof](packing.md#finite-proof-of-the-local-step). Root zero has children one through three, with the other sites in breadth-first order, siblings successive. A cap adds one nine-cycle by one bridge to raise a degree by one. Use fresh vertices and successive indices. Each of the following pieces has a special vertex 22. After its specified caps add **one more** cap, at site 24 for the $S$ version or at 22 for the other. Site 24 is the second vertex of the first added nine-cycle and starts with degree two.

* In the first pair of pieces always insert $`(10,14)`$, optionally also $`(12,18)`$. Give 16 and 20 the common new neighbour 22. Cap each remaining leaf once, and if the optional edge was used give both its endpoints a cap too. The roots have third support `NP` and `NPQ` respectively, in pieces of order 104 each after the final cap.
* For the second test start with the lateral matching

```math
 (10,14),(11,16),(12,18),(13,20),(15,19),(17,21).
```

Omit $`(15,19)`$ to turn on $N$. Give 10 and 20 a new common neighbour 22. Use separate caps to bring sites 10 through 21 to degree three, leaving 11 at degree two to turn on $P$. In the order `Q`, `PQ`, `NQ`, `NPQ` the four final orders are 122, 113, 140 and 131.

In each piece shifting the last bridge changes the fourth support of zero between `GS` and `G`. It changes **no other profile**. This last statement is a finite incidence check, since a shared endpoint can affect more than one root in general. [The replay](marginals.py) checks every site. The bridge is off every short cycle. All short cycles agree even at the same vertex names. The degree histogram in each piece stays the same.

## Exact half under identical padding

In the first pair use the $S$ versions in just the indicated rows. Give both graphs 31 extra seven-cycles and one eleven-cycle. Vote for `NP-GS` or `p-`. In the second test use the four pieces and give both graphs 74 extra seven-cycles and one fourteen-cycle. Vote for `PQ-GS` or `p-`. These are fixed ordinary rank-five votes by the [support theorem](https://github.com/amcnamara/research-complexity/blob/d95a128cded307ea514d76882476d589064c1058/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-five/votes.md#last-quantification-inside-the-vote).

| Order | Roots with $S$ in the first graph | Roots with $S$ in the second graph | First count | Second count |
|---:|---|---|---:|---:|
| 436 | `NP` | `NPQ` | 218 | 217 |
| 1038 | `PQ` and `NQ` | `Q` and `NPQ` | 519 | 518 |

Both pairs agree on component orders. Away from the designated roots even the joint profile histogram by degree is equal. The roots are cubic and all have lateral contact and $G$. Thus each degree has the same complete third and fourth margins and the same joint lateral and saturation counts in both graphs of each pair. All ordinary singleton supports through rank four also agree by the layer description in [the reduction](reduction.md#the-profile). Every vertex in these padded graphs has the same rank-four record. In the second pair, $N$ and $P$ at the designated roots run over all four combinations. Switching the parity on which $S$ holds preserves every pair of individual letter and bit tests. The triple $`[NPS]`$ increases by one.

Run `python3 -B marginals.py` for the two controls. It tests simplicity, live degrees, girth, all short cycles through each vertex of the affected pieces, the claimed population equalities, the half test (complementing preserves the tie and reverses the other sign), and correspondence with full rank-five supports at 2,948 marks. Taking disjoint copies with the identical padding repeats the gaps at every positive multiple of the respective orders. In each example the first graph actually realizes exact half. Moreover `p-` itself has a strict majority on the seven-cycle. These examples do not obstruct a size decision or rule out different witnesses.
