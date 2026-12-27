# No persistent penalty through four supplier bits

**Candidate theorem.** In the [exact model](faces.md#from-a-supplier-partition-to-permitted-types), for every $p\le4$, $t,b\ge1$ and every sufficiently large alphabet size $h$, one has $Q=bK$. The threshold in [equation (2)](faces.md#the-finite-comparison) suffices for $M=16$. For $p\le3$ the [previous comparison](eight.md) gives equality at every size. The conclusion for four bits allows every residue and every supplier layout in the minimizations. It does not price every width-optimal layout equally, as the [switch example](faces.md#why-a-single-optimal-vertex-can-mislead) shows.

Two geometric ingredients below are sharp. Write $\lambda(t,M)$ for the optimum normalized width with $M$ labels in dimension $t$ from [the continuous formulation](faces.md#continuous-optimum-and-the-active-groups). Then

```math
\lambda(4,7)=3/4,\qquad \lambda(6,10)=9/11.
```

These values also price arbitrary partitions of a unit cube with measurable one-dimensional projections. For each coordinate use the masses of the membership types of its indices in those projections. Every tuple of positive-mass types is covered, by choosing representatives. Conversely realize masses by intervals, assigning endpoints to a single interval, and assign overlapping boxes in label order. These are statements about the projections onto individual axes.

## Two ways to make the residual price exact

**Small groups.** In any family of sides of size at most $k$, over a field of size $q=2^b$, suppose each column belongs to at most $q$ sides or is absent from at most $q$ sides. Then an array of $q^k$ rows suffices. In particular **at most $2q+1$ sides always suffice for this conclusion**.

Set aside all columns belonging to at most $q$ sides. On the $a$ remaining columns first construct a $k$-row matrix whose columns within each side are independent. If $a\le k$ use distinct unit vectors. Otherwise select $a-k$ missing columns per side from these $a$ columns. In a matrix of height $a-k$ make each selected set a basis. Assign columns successively, avoiding the spans of columns already assigned in each incident selected set. At most $q$ proper subspaces are forbidden. In dimension $d\ge1$ their union has at most $1+q(q^{d-1}-1)\lt q^d$ elements since they share zero. The kernel has dimension $k$ and projects onto each side, because the selected missing columns can correct any prescribed values. Use a basis of the kernel as the rows of the desired matrix.

Now add the set-aside columns by the same greedy independence rule, this time in dimension $k$ on the sides themselves. Take all row combinations. The case $k=0$ is immediate. The argument combines the usual finite-field choice outside forbidden spans with the complementary construction. Thus for every binding family whose groups have size at most $2q+1$, the base functions in [equation (3)](faces.md#the-finite-comparison) obey $Z_F=bW_F$. If this holds in every optimal profile, (4) proves eventual equality. One profile also suffices if it attains the minimum for width at the specified residue.

**Removing a group.** Consider a group of $c$ tight labels in one binding coordinate of a continuous optimum with $\lambda=\lambda(t,M)\lt1$. Choose optimal masses. All $c$ labels have the same side there, and some positive-mass type avoids all of them. Fix it. The other $M-c$ labels must cover the remaining coordinates at width at most $\lambda$. Hence

```math
\lambda(t-1,M-c)\le\lambda\qquad(t\ge2). \qquad (5)
```

There is also a sharpened version of the slice count. Fix one positive-mass type in each of the other $t-1$ coordinates. Among labels surviving those choices the whole group contributes at most one distinct side to cover the original coordinate. So at least $a_0=\lceil1/\lambda\rceil-1$ outside labels survive. Unfix the other coordinates one by one. At each step the expected number left after a fresh choice is at most $\lambda$ times the previous population. Integrality therefore gives

```math
a_{j+1}=\lceil a_j/\lambda\rceil,\qquad M-c\ge a_{t-1}. \qquad (6)
```

This uses the same counting as [Kopparty and Sha v1, Theorem 3.6](https://arxiv.org/pdf/2410.22040v1#page=8), with an initial credit of one for the whole group. It is stronger than deleting a single slice when $\lambda\lt1/2$.

## Projection lower bounds on seven and ten labels

By rationality of optimal vertices in (1), it suffices to prove lower bounds for finite equal alphabets of arbitrary size $h$. Enlarge all sides to the same size $h-r$ with $r\gt0$. In each coordinate a symbol omits the labels not containing it. Each label occurs in exactly $r$ omission sets counting multiplicity. Selecting one symbol per coordinate cannot omit all labels.

When all omission sets have size at most two, draw the omitted pairs as a loopless multigraph on the labels, one color per coordinate. Each color has maximum degree at most $r$ and at least $Mr-h$ edges by counting incidences. A rainbow matching of $M-t$ edges, meaning disjoint pairs on different coordinates, contradicts covering. Use their symbols and spend one unused coordinate on each remaining label. We use this observation below where $M-t\le t$. If some symbol omits at least three labels we may instead fix it and remove those labels and that coordinate.

### Seven labels in four dimensions

Assume $h\lt4r$. A triple omission would leave at most four labels to cover three coordinates, impossible at this width. Indeed with four labels in three dimensions even a pair omission permits excluding both remaining labels. Thus only single omissions or empty ones could occur, requiring $h\ge4r$.

Now each of four colors has more than $3r$ edges on seven vertices. Suppose there is no rainbow matching of size three. One color contains a wedge $wx,wy$ with distinct leaves, since a matching on seven vertices has size at most three and each pair has multiplicity at most $r$. In another color take an edge $ab$ disjoint from the wedge, possible since its three vertices meet at most $3r$ edges. After removing $a,b$, the three colors other than that of $ab$ have more than $r$ edges each and any two edges of different remaining colors intersect.

The two colors other than the wedge color must each contain $xy$, since every edge must contain $w$ or be $xy$, and no single vertex meets all their edges. They must then be confined to the triangle on $w,x,y$ since each must also meet $xy$ in the other color. Both use all three pairs by the degree bound. The wedge color is confined to that triangle as well.

The two leftover vertices in the five-vertex set therefore have neighbors only in $a,b$ in each of these three original colors. Neither can be isolated as six vertices support at most $3r$ edges. They cannot have just one neighbor between them, since removing that neighbor would leave only four possible nonisolated vertices, giving at most $r+2r$ edges. In each color select a matching from these two vertices to $a,b$. Two of the three matchings coincide. Take opposite edges from those two colors and a triangle edge of the third color. This is the forbidden matching.

### Ten labels in six dimensions

Assume $h\lt11r/2$. A triple omission would leave at most seven labels in five dimensions, which require $h\ge11r/2$ by the [two-extra-label bound](../sb-array/triangles.md#lower-bound-over-all-partitions). With pairs only, each of six colors on ten vertices has more than $9r/2$ edges. Take a rainbow matching of three edges greedily. Even four endpoints meet at most $4r$ edges. Suppose no rainbow matching of four exists.

The four outside vertices form an independent set in each of the three unused colors. In each such color match them to four distinct matched endpoints. Hall's condition holds. If $x$ outsiders had only $n\lt x$ neighbors, all edges either meet those neighbors or lie on the remaining $10-x-n$ vertices. This gives at most $nr+(10-x-n)r/2\le9r/2$ edges.

Consider the twelve selected crossing edges, four of each unused color. At any original matched pair, opposite endpoints cannot have edges in different unused colors to distinct outsiders, even using unselected edges. Such a replacement would augment the matching.

* If two colors each use both endpoints, the targets are the same two outsiders in exchanged order. The third color cannot cross at either endpoint. Call this a double pair.
* If one color uses both endpoints, each other color uses at most one selected edge there. If both do, they must use the same endpoint with the same target. Otherwise their targets, forced by the first color, would be distinct at opposite endpoints.
* If no color uses both endpoints, at most three selected crossings occur there.

Every pair therefore has at most four selected crossings. All three attain four. On each ordinary pair the two single colors use the same edge. Neither can have **any** crossing from the other endpoint. Indeed that target would have to equal both the target of the other single and the different target of the two-edge color at the first endpoint.

Let $D$ count doubles. For each color let $d$ count doubles where it is absent, and $e$ ordinary pairs where it uses both endpoints. Counting its four crossings gives $4=2(D-d)+(3-D)+e$.

1. If $D=2$ each color must be absent from at least one double, impossible. If $D=3$, each pair uses a two-element outside set disjoint from the other two such sets, because every two doubles share a color. Only four outsiders exist.
2. If $D=0$, name pairs by their distinct two-edge colors. Use pairs two and three, writing $x_j,y_j$ for their endpoints with the single crossings at $x_j$. In color one there is no crossing at either $y_j$. Hence $y_2y_3$ occurs in color one, or the other four matched endpoints would meet all its edges. Use this edge and the single crossings at $x_2,x_3$ in colors three and two respectively. Their targets are distinct since color one selected these same two crossings. This replaces two matched pairs by three.
3. If $D=1$, the absent color at the double uses both endpoints of both ordinary pairs. Again write $x_j,y_j$ for the ordinary pairs as above. In either single color $y_2y_3$ is forced by the same degree count. Use that edge, the selected crossing at $x_2$ in the two-edge color and that at $x_3$ in the other single color. The latter target equals that of the two-edge color at $y_3$, different from its target at $x_2$. Again this augments.

These contradictions prove the second lower bound.

## Covers and the four-bit conclusion

Take disjoint groups of symbols of the indicated sizes. For each group use one label per subset of $r$ symbols of that group. Omit precisely those symbols on that label, identically in every coordinate. For a group of size $n$, meeting all of its omitted subsets requires at least $n-r+1$ selected symbols. In each row the sum of these requirements is $t+1$. Thus the boxes cover, and the first two rows attain the two lower bounds.

| $t$ | Group sizes | $r$ | Labels used | Normalized width |
|---|---|---|---|---|
| 4 | 3, 3, 2 | 2 | 7 | $3/4$ |
| 6 | 3, 3, 3, 2 | 2 | 10 | $9/11$ |
| 7 | 4, 4, 4, 4 | 3 | 16 | $13/16$ |
| 8 | 4, 3, 3, 3 | 2 | 15 | $11/13$ |
| 9 | 3, 3, 3, 3, 3 | 2 | 15 | $13/15$ |
| 10 | 3, 3, 3, 3, 3, 2 | 2 | 16 | $15/17$ |

For $M=16$ it suffices to exclude groups of six tight labels on the entire optimal face whenever a direct construction does not already price all alphabets. The field size is at least two. Consider the dimensions in order.

* For $t=1,2$ use balanced blocks and the [parent square theorem](../sb-array/square.md), respectively.
* For $t=3$, $\lambda\le7/15$ by [Bogdanov, Grigoryan and Zhukovskii, Australasian Journal of Combinatorics 95 (2026), Theorem 3, p. 35](https://ajc.maths.uq.edu.au/pdf/95/ajc_v95_p033.pdf#page=3). The explicit cover uses fifteen cubes of cyclic side seven starting at $(i,2i,7i)$ modulo fifteen. See also [v2, Theorem 1 and Section 6](https://arxiv.org/pdf/2112.12202v2#page=10). In (6) start with at least two, then obtain at least five and eleven. Thus $c\le5$.
* For $t=4$ use two balanced blocks on each axis and the volume lower bound. For $t=5$ use the [ternary construction](eight.md#cover-and-report) with the five-vertex path, giving thirteen labels of width $\lceil 2h/3\rceil$ with one decoder by the same parity triples. A smaller width would require at least $2,4,7,11,17$ labels in the successive dimensions by the iterated slice bound.
* For $t=6$ take the product of two three-dimensional covers, each with four labels. Divide the indices into four balanced blocks and omit one distinct block per label in each of its three coordinates. This has width $\lceil 3h/4\rceil$. For each coordinate use a parity check on every consecutive group of four indices, colored by position as in the ternary construction, and report the leftover entries. Hence if $\lambda=3/4$ we have equality at every $h$. If $\lambda\lt3/4$, a three-dimensional slice needs at least five labels by iterated rounding. A four-dimensional one needs at least eight by the seven-label argument. Thus five dimensions need at least eleven by one more slice count. By (5) we have $c\le5$.
* For $t=7,8,9,10$, the last four rows above have widths strictly below the respective values $9/11,6/7,15/17,9/10$ of $\lambda(t-1,10)$. The first follows from the ten-label proof. The others follow from the [parent near-budget bounds](../sb-array/triangles.md#scope-comparison-and-checks) at $s=3,2,1$. Again (5) forces $c\le5$.
* For $11\le t\lt16$ each slice at width less than one needs at least $t$ labels to cover $t-1$ coordinates, by omitting distinct labels on distinct coordinates. Apply (5). For $t\ge16$ the whole table is necessary.

This proves the claim. The implication of the matching arguments is about **every** continuous optimum in the cases where they are needed. None assumes a limit on how a supplier can change its partition as $h$ varies.

## Overlap and verification

The lower bounds $3/4$ and $9/11$ improve the direct [Kopparty–Sha v1, Theorem 3.6](https://arxiv.org/pdf/2410.22040v1#page=8) tests $5/7$ and $4/5$, respectively. Both cases sit one coordinate below the corresponding linear range $t\ge2s-1$ in [the parent crossing lemma](../sb-array/crossings.md). The ten-label proof uses its two-edge augmentation test with an additional Hall matching and a three-edge augmentation. [Aharoni, Briggs, Kim and Kim, v2, Theorem 1.9](https://arxiv.org/pdf/2004.07590v2#page=3) give a rainbow matching of size $j\ge3$ from $3j-3$ matchings of size $j$. We have fewer colors, with a degree bound and an edge count specific to these small vertex sets. [Aharoni, Holzman and Jiang, v2, Theorem 1.5](https://arxiv.org/pdf/1805.09732v2#page=2) concern fractional rainbow selection. Our contradiction requires disjoint integral choices. The array argument combines established finite-field operations. Priority and independent verification remain open.

[Slice.lean](Slice.lean) verifies the Hall count from the incidence charge, the contradiction for opposite single crossings with forced targets, the exclusion of two doubles from the count equation, and the numerical three-dimensional slice estimate. `LabelSlice.singles` uses no axioms. `LabelSlice.exclude_six` uses `propext` and `Quot.sound`. `LabelSlice.hall_count` and `LabelSlice.doubles` also use `Classical.choice`. Use the [pinned command](eight.md#replay-and-scope). The actual graph and cover reductions, array construction and eventual conclusion are hand proofs.

Run `python3 -B slices.py`. The [replay](slices.py) checks every omission union for the six listed covers, the fifteen-cube orbit and the five-vertex path. In the ten-label contradiction it also enumerates all triples of injections of the four outsiders into six endpoints, up to normalizing the first injection by permuting pairs, their ends and outsiders. The first image meets pairs in sizes $2,2,0$ or $2,1,1$. Sixteen triples survive the immediate augmentation test, four with no double and twelve with one. In all sixteen the replay finds a color with two endpoints that cannot have any crossing and uses their forced internal edge in a larger matching. It assumes the existence of the injections, proved by Hall's condition above.
