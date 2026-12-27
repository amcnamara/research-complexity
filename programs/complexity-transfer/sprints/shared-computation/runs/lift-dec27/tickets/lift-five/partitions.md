# The exact boundary for eight ports

Use the ports, words and split condition of [the five-loss reduction](split.md). Call a set of ports a **support** if its OR accepts every positive word. Each port covers one eighth of the address cube. A support has at least eight ports. Equality means its address cylinders partition the cube, with no coincident pair even when different clauses have the same scope.

**Claim.** At five losses, an eight-port support can reject a given all-mixed column after editing exactly when some two clauses agree in falsifying sign on one common variable and disagree on another. Thus for this support size the simple split criterion is necessary even allowing arbitrary partitions and reuse. If it fails, **every** all-mixed column requires at least six losses on every eight-port support.

For any given partition maximize the number of original zeros by choosing labels independently for the eight cylinders. At four losses the exact test is a maximum of at least four. This includes using two different labels on the same scope in a single quarter. Even with only one label per scope, there are useful partitions beyond those having a common first coordinate.

Enumerating the entire family costs linear size on the stated degree bound. A partition's cylinders conflict pairwise. Given a first port, each of its neighbors must therefore be among at most $`3\cdot4\cdot8=96`$ ports sharing some variable with it. AND all the qualifying support ORs, at most $`L\cdot96^7`$ choices before filtering for partitions. Charge seven gates per OR and at most one more per support for the AND. Edit using the first successful support on the original word. The price includes testing every partition in the separator, with the choice of losses free as specified. No single support needs to work on every word.

## Shape of an eight-cylinder partition

Group terms by **unsigned** scope. For any nonempty set of variables $T$, multiply the identity that the eight indicators sum to one by $`(-1)^{\sum_{i\in T}a_i}`$ and average on the cube. A term from scope $U$ contributes zero unless $`T\subseteq U`$, when it gives the sign of the prescribed parity divided by eight. For $T=U$ this forces equal numbers of even and odd prescriptions on each scope. Thus at most four distinct scopes occur. This is the equal-star parity rule of [Filmus et al., Corollary 2.45](https://arxiv.org/pdf/2212.14685#page=23). Their [Theorem 2.54](https://arxiv.org/pdf/2212.14685#page=25) classifies tight irreducible partitions of codimension three. Here we need reducible cases too and track which prescribed tuples can be original zeros.

If a coordinate is common to all scopes, call it a root. On either half the four remaining cylinders of codimension two use at most two distinct pairs by the same parity rule. Two distinct pairs must intersect or the corresponding cylinders would meet. Thus there is a second split on that half, after which each quarter consists of opposite values of a single remaining variable. This also proves the common-coordinate property for any partition into four cylinders of codimension two.

Suppose now there is no root. Two scopes or fewer are impossible by pairwise intersection. Whenever a scope occurs twice, its prescriptions either differ in one bit or are complementary, by parity. Call the first case an edge and the second a diagonal. An edge reduces to an event fixing two bits. It has nonzero pair coefficient only on that pair. A diagonal has nonzero coefficients on each of its three pairs, so requires **three other scopes**, one containing each pair.

* With three scopes the multiplicities are $4,2,2$. The two edges must fix some $x$ oppositely to be disjoint. If the remaining scope omits $x$, the union of the edges must be independent of $x$. The same single-bit event must therefore occur on either half. Its variable belongs to the remaining scope too, giving a root.
* With four scopes every multiplicity is two. Four edges would reduce to a partition of codimension two, giving a root. Normalize one diagonal to $000,111$ on $x,y,z$ by coordinate flips. The other three scopes contain the respective pairs $xy,yz,zx$.
* If those three are edges, each must fix its designated pair to unequal bits. Disjointness forces the cyclic orientations $x=0,y=1$, $y=0,z=1$, $z=0,x=1$ up to reversal. The extra coordinates of the edges need not be distinct.
* If another is a diagonal, say on $x,y,w$, then the scopes using $yz,zx$ must cancel the coefficients on $yw,xw$ as well. Both must therefore be diagonals and contain $w$. This gives the four faces of a tetrahedron, with opposite prescribed parities on each common pair.

## Counting original zeros

For an all-mixed column flip coordinates by its common offset $z$, so the original zeros become the falsifying prescriptions. A split in the formula suffices by [the two-half circuit](split.md), using the opposite polarity guaranteed by minimality for the other half.

Conversely suppose there is no split. Any two selected original zeros must conflict by disjointness. They must then disagree on **every** common coordinate. No three can share a coordinate. This rules out three in a rooted partition. It rules out three on the tetrahedron as well, including repeats of a scope.

In the cyclic case, a selected diagonal zero and an edge zero agree on one of their two common coordinates and disagree on the other. Two zeros from a single edge also create a split. Three zeros would therefore require one on each edge and none on the diagonal. But any original label on the diagonal scope would have to prescribe unequal bits on **each** of $xy,yz,zx$ to avoid a split with the corresponding edge zero. This is impossible. The diagonal scope has a label because its ports were used. This proves the claim.

## Finite controls

[Replay](cube.py) enumerates perfect matchings of the four-cube, with each edge specifying three fixed bits. Of 272 partitions, 232 have a root, 32 have cyclic form and 8 are tetrahedral. Give each of the four available scopes one original zero. The complete comparison is

| Best with root | Best overall | Choices |
|---:|---:|---:|
| 1 | 1 | 16 |
| 2 | 2 | 976 |
| 3 | 3 | 2,592 |
| 3 | 4 | 512 |

For example use the masks $(0,4,3,2)$ in scope order, ignoring bit $i$ in mask $i$ with the least significant bit numbered zero. The gain from three to four matters for the four-loss test. The script also checks the six-variable cycle on all 64 rows and eight possible center signs. On the eight-clause tetrahedral partition as an input formula the split score at zero, one and at least two constant tables is respectively four, six and eight over all 256 tables. The four-label test has degree three and the full tetrahedral test degree six. These controls check the geometry only. Neither supplies a family for the degree-four question.
