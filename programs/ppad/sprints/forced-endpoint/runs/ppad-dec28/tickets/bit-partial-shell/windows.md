# Fixed observations on the rim

**Scope.** Use [the original routing and rim](https://github.com/amcnamara/research-complexity/blob/1b692fc0d399da093e67762aa7c2e760bf65702c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simplex/geometry.md#the-directed-grid) and [the truthful data convention](https://github.com/amcnamara/research-complexity/blob/1b692fc0d399da093e67762aa7c2e760bf65702c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-trusted-face/window.md#exact-data-and-cost-convention). The graph may be *any* valid-source input, even with cycles, isolated vertices or mixed endpoint colours. The signed placement is fixed. No claim here requires deciding the colour of a description.

For vertex length $m$ put $`N=2^{m-1}`$, $`A=48N`$ and use the triangle of side $`128N`$. The square corner is $`(X,Y)`$, each field has $`m+6`$ bits, the first bit is the horizontal half and the final selector $o$ chooses the lower or upper triangle. The three vertices relative to this corner are $`(o,o),(1-o,o),(o,1-o)`$. The question is whether this triangle has all three labels. An accepting state can also report the sign.

Choose a **single** radius $`2\le t\le9`$ and a subset of the $`16t`$ bits of the maximum-norm shell around the corner. It is the same subset at every address, on both selectors and independently of the input description. Order sites from $`(-t,-t)`$ around the square counterclockwise, visiting each once. Each site has ordinary bits of values one and two, in that order. Thus label zero gives neither bit, labels one and two each give the corresponding bit and outside gives both. No centre bit, location metadata about the candidate or sign is included. Absolute coordinates are considered separately. Every supplied bit is correct. Only legal addresses with these true bits require a correct answer.

A mask $S$ gives word length $`d=2(m+6)+1+|S|`$. Charge the public radius and a $`16t`$-bit selection table in the description, with no charge-free variable positions. Copying that fixed table into every word costs another $`16t+O(1)`$ positions and changes none of the raw bounds. Missing bits are omitted. Fix a deterministic sequence of physical bit names before seeing the word, allowing arbitrary transitions per step, width $w$ and $D$ distinct names read more than once. All slots may also be scanned once and ignored. There is no randomness or error. The [label circuit](https://github.com/amcnamara/research-complexity/blob/1b692fc0d399da093e67762aa7c2e760bf65702c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simplex/geometry.md#cost-and-consequences) and fixed-locality $K$ proposals print in $`O_K(m\log(m+1))`$ bits with $`O_K(m)`$ gates, including the constant number of shifted label evaluations. A scan with $F$ total extra reads has explicit cost $`O((d+F)(\log(d+1)+w\log(w+1)))`$ bits for an order and transitions.

## A test on the positions alone

Within a tile with southwest corner $`(A+16i,1+16j)`$ only the following offsets and selectors can be full.

| Type | $`(a,b,o)`$ | Required single side | Sign |
|---|---|---|---|
| $B$ | $`(7,0,0)`$ | Bottom entry | $+1$ |
| $R$ | $`(15,7,1)`$ | Right exit | $-1$ |
| $T$ | $`(7,15,1)`$ | Top entry | $+1$ |
| $L$ | $`(0,7,0)`$ | Left exit | $-1$ |

A full triangle requires $`i=j=v\ne0`$ in the tile array. These facts follow from the [rim filling](https://github.com/amcnamara/research-complexity/blob/1b692fc0d399da093e67762aa7c2e760bf65702c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simplex/geometry.md#filling-a-tile). The only nonzero rim marks occur at increasing Cartesian offsets seven and eight of an active side. In counterclockwise order an entry gives one then two and an exit the reverse. One active side gives interior zero, while every balanced word uses the capped maximum-norm height extension. The latter has no full triangle.

Fix one type and stand in a diagonal tile. Use a three by three array with local indices $`I=\{-1,0,1\}`$. All observations are in these tiles, taking the tile above or to the right at a seam. The following calculation is independent of $m$.

1. For each of the three rows choose no route, a destination in $I$ distinct from the row, or a destination below or above the interval. A local destination cannot repeat. In every unmatched column choose no predecessor, a predecessor below, or one above. Write $-2$ and $2$ for external ends, understood as separate remote vertices when necessary. Ignore loops. There are $`3^6+6\cdot3^4+9\cdot3^2+2=1298`$ patterns. The four terms choose zero, one, two or three local edges in a bipartite six-cycle.
2. Use horizontal-then-vertical routing. An absent row or column uses its own index as dummy destination or predecessor. For $`c(u,v,k)=[u\le k\lt v]-[v\le k\lt u]`$, row destination $d_j$ and column predecessor $p_i$, the port word in bottom, right, top, left order is

```math
(c(p_i,i,j-1),-c(j,d_j,i),-c(p_i,i,j),c(j,d_j,i-1)).
```

3. Compute the full shell word of this pattern using the fixed tile table. Its answer is yes just when the middle tile has the specified side alone. Compare each yes word with each no word **of the same type** and keep the set of differing bits. Remove duplicates and any proper superset of another difference. For a single mask across types take the union of the four lists and minimize again. Denote the resulting list by $`\mathcal D_t`$.

The criterion is

```math
\forall E\in\mathcal D_t,\qquad E\cap S\ne\varnothing .
\qquad (1)
```

This is exactly the condition for local separation with the type known. If it holds, the observed bits index a well-defined answer table. If it fails, opposite answers agree at all selected positions. In isolation this last statement only concerns the table. A scan also sees the complete address and the graph is fixed before the order is chosen. A scan lower bound needs a realization argument.

## One pass in raw names

First read the selector and the low four bits of each coordinate. There is at most one possible type. Require $`X=A+16v+a`$ with $`0\le v\lt2N`$, and $`Y=16v+1+b`$. This test can be done in a single sequence for every type. The high three horizontal bits must be 011 or 100, and the first bit selects the half of $v$. Its remaining $`m-1`$ bits are copied in the quotient. Compare the two quotients low to high with the one possible carry from $`b=15`$, also checking the high vertical bits. Store a constant number of high positions if read early. Track equality to zero, one and $`2N-1`$ at the same time. Reject zero. For one and the last tile precompute the answer from the description for each type. This covers small dimensions as well.

Every other surviving proposal has the ordinary three by three array, with no source exception or board exterior. Read $S$ once and use (1). Thus exact membership including all wrong offsets, off-diagonal cases and false orientations has **constant width and zero repeats**, uniformly over the graphs. A sign and the horizontal half can be retained. The large finite table is constant in $m$. Even without (1), [direct mutuality testing](https://github.com/amcnamara/research-complexity/blob/1b692fc0d399da093e67762aa7c2e760bf65702c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-trusted-face/universal.md#a-fixed-bare-scan-for-arbitrary-local-proposals) in a predetermined sequence costs $`O_K(m)`$ extra reads and constant width for fixed $K$.

## Minimum local observations

Here “sites” means selecting both bits at each chosen site. Such a choice costs twice the site count. In the site version replace each difference by its projection to positions, then minimize by inclusion. The two choice columns count optimal masks in the respective models.

| Radius | Differences after union | Bits | Choices | Sites | Choices |
|---:|---:|---:|---:|---:|---:|
| 2 | 12 | 6 | 4 | 4 | 3 |
| 3 | 16 | 9 | 64 | 8 | 16 |
| 4 | 16 | 14 | 14,400 | 10 | 144 |
| 5 | 16 | 9 | 196 | 7 | 36 |
| 6 | 14 | 10 | 1,764 | 8 | 576 |
| 7 | 14 | 8 | 16 | 8 | 256 |
| 8 | 20 | 10 | 1,936 | 8 | 256 |
| 9 | 22 | 14 | 15,488 | 12 | 16,384 |

[views.py](views.py) implements the finite calculation. Run it with a radius argument for individual differences, opposite patterns, a minimum mask and a disjoint list. It branches on a member of the first unhit difference, removes all hit sets and deduplicates the minimum unions. Every optimum takes some such member and has a minimum residual choice for that branch. The replay also finds particularly simple witnesses for **all 150** inclusion-minimal differences before combining types. In 130 cases the two patterns have a union that is still a partial matching after distinguishing remote vertices. In 20 cases one local end moves to a remote position with the other end unchanged. Each side of the interval needs at most two distinct external indices in the compatible union or in the initial pattern of a move.

[Packing.lean](Packing.lean) numbers bits and sites from zero. It checks the sixteen upper and lower certificates directly. A collection of pairwise disjoint differences needs one distinct chosen position per member. In each case the specified mask attains this bound and meets every row. Python verifies the Lean data against the computed tables, including the disjoint sublists. The Lean proof does not enumerate the geometries or count the number of optimum choices.
