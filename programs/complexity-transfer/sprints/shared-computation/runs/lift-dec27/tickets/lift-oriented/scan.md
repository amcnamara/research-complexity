# Complemented products admit an optimal disjoint scan

Let $`P_n`$ have $`N=n(n+1)/2`$ sites in rows of lengths $`1,\ldots,n`$, and $`J=N-n`$ internal sites. Children of position $i$ have positions $`i,i+1`$ in the next row. The false bit $w$ must be one at the apex, every internal one needs at least one child one and bottom bits must be zero. Any single violated condition may be returned. There are $`N+1`$ labels, including two distinct kinds at the apex.

Alice and Bob have unrestricted private bits $`a_v,b_v`$ at each site, and $`z_v=a_v b_v`$. Count terms $`u(a)v(b)`$ over any field, of any magnitude, summing pointwise to one with one valid label throughout each nonzero rectangle. A binary covering DAG has the whole product at the source and two rectangles covering each internal rectangle as children. Containment in the parent and disjointness are unnecessary. Count every distinct node once, including sinks.

**Candidate counts** for $`n\ge1`$ are as follows. The intervals below give lower and upper bounds, respectively. The positive product term interval is just the preliminary local comparison.

| False bit | Minimum terms | Minimum sinks | Minimum total DAG nodes |
|---|---|---|---|
| $`1-z`$ | $`2N+1`$ | $`2N+1`$ | $`4N+1`$ |
| $z$ | $`[2+4J+n,3^{2n-1}]`$ | $`2+4J+n`$ | $`[2(2+4J+n)-1,4+10J+n]`$ |

## A disjoint scan for the complemented product

Read the sites in order of decreasing depth, in any fixed order within a row. Stop at the first missing product. If one occurs at $v$, all its children have product one and so $v$ is a legal answer, also at the bottom. If no product is missing, report the apex condition. For each read test Alice's bit first and Bob's only if hers was one. Thus there are two separate exit rectangles per read and one final success rectangle. This is a tree with $`2N`$ internal nodes.

Writing $`P_i`$ for the product of the $z$ bits before read $i$, and indexing by the scan order, the field identity is

```math
1=\prod_{i=1}^N z_i+\sum_{i=1}^N \big(P_i(1-a_i)+P_i a_i(1-b_i)\big).
```

All displayed terms separate on the two sides. Even the intermediate products of arbitrarily many earlier requirements have rank one. This is the one-sided expansion associated to the usual bottom-up pebbling proof. Compare [de Rezende, Lauria, Nordström and Sokolov, CCC 2021, page 18 around Lemma 31](https://drops.dagstuhl.de/storage/00lipics/lipics-vol200-ccc2021/LIPIcs.CCC.2021.40/LIPIcs.CCC.2021.40.pdf#page=18) on the short Nullstellensatz proof before their NOR substitution. The explicit disjoint exits and matching lower bounds here concern communication on the unchanged clauses.

## Sharp forced local charges

For the apex condition alone take every false bit zero. For a desired generation or bottom label $v$, take the false bits to be the vertices on any single path from the apex through $v$, stopping at $v$. In both cases this yields **exactly one** permitted answer. Outside the positions to be varied, realize each product as equal private bits giving the required value.

* With $`w=1-z`$ the apex condition needs one rectangle. At every other label vary the two realizations $`(0,1),(1,0)`$ of the zero product at $v$. Both force that label. One of the mixed pairs has product one there and the label is then forbidden.
* With $`w=z`$ vary these two realizations at the apex for the apex condition. For an internal generation label vary them independently at both children. For any two of the four pairs a differing coordinate gives a mixed pair with product one at that child, excluding the label. Each bottom label needs one rectangle.

Every forced input is covered by a sink, since the root covers it and descent terminates. It is also covered by a nonzero term in any exact identity. Two incompatible forced pairs cannot be covered by the same rectangle, regardless of weights or overlaps. This proves the displayed sink lower bounds and the local term charges. A binary DAG with $I$ internal nodes and $L$ reachable sinks satisfies $`2I\ge I+L-1`$ by counting incoming edges away from the source. This proves the node lower bounds and all the optimality assertions for $`1-z`$.

## A small exact covering DAG for the positive product

At the source test the product at the apex using two internal nodes, with two exit sinks for zero. On success go to the common entry for that site. Each common entry requires only the two local bits one. At a bottom entry give its label. At each internal entry read the left child. Transfer a success to the common left entry. On each of the two kinds of failure read the right child. A success transfers to its common entry. On double failure there are four sinks, each guaranteeing both children have zero product. This uses $`2+2\cdot 2=6`$ internal nodes and four sinks per internal site. Enlarging a success to the whole shared entry is legal. The total is $`4+10J+n`$, including every sink. Without sharing, at most $`2n-1`$ reads with three outcomes apiece give the stated disjoint tree bound.

## Strongest single rectangle for either polarity

At a prescribed one product the two private bits are fixed. At a prescribed zero product either Alice is identically zero on the rectangle in that position or Bob is. Otherwise the cross of a row and column giving ones contradicts legality. These conditions give all maximal rectangles by making independent choices at the constrained sites and leaving the other coordinates free. Their counts by label are exactly those in the forced-pair argument.

For any test depending only on $z$, with arbitrary finite matrix coefficients over $K$, write $`Q(z)=\sum_S C_S z_S`$. Its full matrix rank is $`\sum_S\mathrm{rank}_K C_S`$. Indeed the row and column monomial evaluation matrices on the two private cubes are invertible by triangularity in subset order, and removing them leaves the block diagonal of the coefficients. For one label, substitute its prescribed product values first and use the same formula on the remaining bits. This gives the exact maximum on a legal rectangle for that label. No dimension is lost on a maximal one, since the test ignores fixed products and every other input remains free.

On $`1-z`$ **even a test depending on both private inputs separately** has global rank at most $`2N+1`$ times its largest legal rectangle rank. Decompose it by the disjoint scan. If the test is zero on all apex and internal violations, only the $`2n`$ bottom rectangles contribute. For a decoded test one can see the latter factor directly from coefficients. A test vanishing on all apex and internal violations vanishes whenever all bottom $z$ bits are one. For each coefficient, if its index already omits a bottom site then the identical coefficient occurs on setting that site's product to zero. For indices including all bottom sites, substitution of ones instead gives a cancellation. Thus one can always charge at most **twice** the total rank at indices missing some bottom site, by summing separately over the internal indices. This last accounting alone gives $`2n`$.

## Checks

[Scan.lean](Scan.lean) proves the field identity for lists in reverse scan order and the local disjunction and incompatibility facts. [The replay](scan.py) checks the disjoint scan through side three, the positive covering graph and all forced input pairs through side seven. The global DAG and rank counts are hand proofs. All results here are candidates.
