# Comparing two small counts on an exponentially long seam

Use the [printed lists and geometry](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/maps.md#inputs-and-conventions). The new restriction is $`F\le P(N)`$, where $F$ counts **all actual full triangles in the entire board** and $P$ is a known polynomial in the printed bit length $N$. Neither the count nor the list is given. We allow either no further data or the address of any one full triangle. Correctness in the latter case is required for **every** choice of that address. All reductions below are uniform deterministic polynomial-time transformations of descriptions, with both promise sides preserved exactly. Nothing is required of a decision off promise.

We use an arbitrary fixed positive power $`N^c`$ as cap. The same comparisons work for any fixed polynomial eventually at least a positive power, by polynomial padding. A fixed numerical constant bound is a different parameter restriction. A binary bound chosen without a common polynomial bound would also change the question.

## Geometry and signs

Set $`S=36m`$, $`W=tS`$, $`m\ge1`$, $`t\ge2`$, $`0\le R\le t-1`$. Split the integer rectangle from $`(0,0)`$ through $`(2W,W)`$ at the literal seam $`x=W`$. Use unit cells with southwest to northeast diagonals. A face belongs to its cell, so the right half starts at cell column $W$. Vertex labels on the outer boundary are $2$ except for $`(W-1,0),(W,0)`$ with labels $0,1$ respectively. Two circuit bits $`(h,l)`$ give an interior label of $2$ when $h=1$ and otherwise $l$.

A triangle bearing all three labels has sign $+1$ for a cyclic rotation of $012$ in counterclockwise order and $-1$ otherwise. Its contribution is zero when it lacks a label. The charge of a region of cells is the sum of signs. This is also the number of $01$ edges minus the number of $10$ edges on the counterclockwise boundary. Indeed the edge difference equals the face sign on each triangle and internal edges cancel. Total charge is one. Write $d$ for the right charge, $`1-d`$ for the left. The required bit is $`[d\gt0]`$.

Partition the cells into aligned boxes of side $S$, with $`t\times t`$ boxes per half. In each half all nonzero box charges must have one sign. Each occupied box, meaning a box containing a full triangle, must have a nonzero box charge within Chebyshev distance $R$ in its own half, possibly at itself. Two consequences will matter.

* In either half the sum of absolute box charges equals the absolute half charge.
* A half has zero charge **if and only if** it is empty. The forward direction uses agreement to eliminate charged boxes and then coverage to eliminate occupied boxes. In particular if both halves have a full triangle then $`d\le-1`$ or $`d\ge2`$.

## Precise comparison

Take a circuit on $n$ bits with two output bits for activity and sign. An inactive word contributes zero. An active word contributes $+1$ or $-1$. Write $A,B$ for the respective numbers of positive and negative words. The promise is that $`A+B`$ is bounded by a fixed known polynomial of the printed circuit length. Test $`A\gt B`$. Equivalently compare two polynomially bounded counts of polynomial-time relations. Tag the witnesses to make the relations disjoint and require a unique zero padding for unused bits. This preserves multiplicities.

**Claim.** This promise comparison and the board decision with the global face cap reduce many-one to each other. The reduction to boards works already with $`t=2,R=0`$ and a fixed supplied triangle. It gives

```math
 F=6(A+B)+3,\qquad d=3(A-B)-1.
 \qquad (1)
```

The reverse reduction has at most $F$ active words. Thus a supplied triangle and no supplied triangle have the same power here. In fact a map that needs to append a face can re-encode a board through the comparison. It need not find any face of the input board.

### From a board

Give the circuit a proposed cell address and a bit choosing one of its two triangles. Use exactly one encoding per address, mask invalid addresses and test for a full triangle in the right half. Emit the corresponding signed contribution or zero. The gap is $d$. All active words are genuine right faces. In contrast, testing seam crossings could give far more active words than the promise allows.

Let $`\ell(v)`$ be binary length, with one bit for zero, $`p=\ell(2W)`$ and $`q=\ell(W)`$. In the [list format](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/maps.md#inputs-and-conventions) the circuit cost for $i$ inputs, $g$ two-input gates and $o$ outputs is

```math
 w=\lceil\log_2(i+g+2)\rceil,\qquad
 \mathcal B(i,g,o)=i+g+2+g(4+2w)+ow .
```

Here $i$ and $g$ are in unary with terminators. The two constant wires and unrestricted physical fan-out are allowed. The board length is $`H+\mathcal B(p+q,g,2)`$, with $`H=2(\ell(S)+\ell(t)+\ell(R))+3`$, plus $`p+q+1`$ bits in the supplied version. With $`p+q+1`$ inputs, four label evaluations, linear-size address increments and comparisons, the exterior override and a fixed truth table suffice. The reverse circuit has $`O(g+p+q)`$ gates. Retain all four copies even if some gates are unused, or pad to ensure the promised count is a polynomial of its own length.

### To a board

This uses the [previous signed slots](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/maps.md#a-restriction-on-the-count) for **arbitrary** integer gap, now keeping track of the unsigned cost. Set $`M=2^n`$, $`S=36M`$. Leave all interior vertices at label $2$ except the following disjoint slots at $`x=W`$. Slot $i$ uses heights $`4i+2,4i+3`$ in increasing order.

* For $`0\le i\lt3M`$, test the word $`i\bmod M`$. Skip an inactive slot. In an active one put $`z,1-z`$, where $`z=1`$ for positive.
* In slot $`3M`$ put $0,1$.

All slots are strictly below height $S$. The exterior bottom edge contributes one positive lower triangle of cell $`(W-1,0)`$. For a present slot starting at height $y$, the lower triangle in cell $`(W-1,y)`$ has word $`(2,z,1-z)`$ and the upper triangle in cell $`(W,y)`$ has word $`(z,2,1-z)`$. Thus the right sign is $`2z-1`$ and the left sign its negative. The listed edges exhaust adjacencies of labels zero and one, so there are no other full triangles. Each active input gives three pairs, the bias gives one pair and the bottom contributes one face. This proves (1). At a tie $`(d,1-d)=(-1,2)`$. For gap one it is $`(2,-1)`$. Larger and smaller gaps keep both halves nonzero. Each half has just its bottom seam box occupied, which gives both agreement and coverage at radius zero. The bottom face can always be supplied.

For a source circuit of $f$ gates, form $`i=\lfloor y/4\rfloor`$ by wiring. Copy the circuit once on its low $n$ bits to obtain activity $a$ and sign $z$. Form $`D=[i\lt3M]`$, $`T=[i\lt3M+1]`$ and $`E=[x=W]`$. With low bits $`y_0,y_1`$ print

```math
 h=\neg((E\land y_1)\land(T\land(\neg D\lor a))),\qquad
 l=(D\land z)\mathbin{\oplus} y_0.
```

Equality uses $p$ gates by folding bit agreement from true. Each comparison uses $`q-2`$ gates by folding low to high and overriding on the highest difference. The remaining six gates suffice with arbitrary binary truth tables. Thus $`g=f+p+2q+2`$ before padding, $`q=n+\ell(36t)`$. This is polynomial in the source print even with $`2^n`$ inputs to the underlying truth table. Append unused gates as needed for $`6(A+B)+3\le P(N)`$ using the known bound, without inspecting $A$ or $B$. The reduction naturally uses exponential side in the witness width. The binary side length is polynomial in the input length.

Within an integer affine rule $`d=u(A-B)+v`$ keeping both halves occupied on ties and gap one, the two inequalities $`v\le-1`$ and $`u+v\ge2`$ force $`u\ge3`$. This explains tripling for that rule. It gives no lower bound for other encodings.

## Relation to Few and FewP

Use total languages here. [Köbler, Schöning, Toda and Torán, Definitions 2.2 and 2.3](https://www.uni-ulm.de/fileadmin/website_uni_ulm/iui.inst.190/Mitarbeiter/toran/few.pdf#page=3) use polynomially bounded accepting path counts. FewP tests nonemptiness. Few allows a polynomial-time predicate of the input and the count. Polynomial-time relations with fixed-length witnesses implement the same counts by checking the choices on a path and requiring unique padding. Conversely the guessing machine makes one path per candidate.

* The total languages mapping many-one into the board promise are **exactly** those testing strict comparison of two such counts. Compose the reduction with the face predicates above. Conversely unroll each deterministic verifier with its input fixed into a polynomial-size gate list, for example with a time-by-tape array of local updates and frozen halted configurations. Tag and pad as above. Include enough unused gates to cover the source length. No assumption about the counts on invalid boards is involved.
* This includes FewP by comparing with zero and coFewP by comparing one with the count. It is closed under complement by testing $`B+1\gt A`$. It lies in Few. For a common bound $K$ count $`(K+1)A+B`$ with $`K+1`$ copies tagged by distinct integers and decode quotient and remainder. The bound holds on every input of the total language since the reduction always lands in the promise. This argument does not give a Few machine with a globally bounded count on arbitrary off-promise prints.
* **Every language in Few reduces by a polynomial list of nonadaptive, individually promised queries.** Given its count $b$ and polynomial bound $K$, ask $`b\gt j`$ for $`j=0,\ldots,K-1`$ by using $j$ dummy negative words. The sum of the bits is $b$. Apply the predicate. Adaptive binary search uses $`\lceil\log_2(K+1)\rceil`$ queries. In the other direction, for any uniform list of promised queries produced for each input of a total language, a single Few language on input and list index supplies their answers. Recompute the list and reject indices out of range, so that the polynomial bound holds everywhere. Thus the total languages using these nonadaptive queries are exactly the polynomial truth-table closure of Few. No closure of Few itself under arbitrarily many such queries is assumed.

This changes the [previous bounded-net result](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/maps.md#a-restriction-on-the-count). A polynomial bound on the absolute gap only controls the result of subtraction. Its SPP argument permits both unsigned counts to be exponential. Here each is small before subtraction.

## Two independent tests of the resource

A port is a perimeter edge carrying $01$ or $10$. Retain $`t=2,R=0`$. Start with only the exterior assignment and all interior labels $2$.

1. Put isolated diagonal pairs $0,1$ at $`(W-5,4j+3),(W-4,4j+4)`$ for $`0\le j\lt m`$. Both incident faces are full with opposite signs. There are $`2m+1`$ full faces in one charged left box, $d=0$, and still just the exterior port on the whole board. Ports and net charge can both stay bounded while $F$ is exponential in the binary scale.
2. Instead use a strip $`W-1\le x\le W+1`$, $`3\le y\le4m+2`$, all zero except for ones at $`(W,4j+4)`$, $`0\le j\lt m`$. Each new one has only zero neighbours. Again the bottom exterior triangle is unchanged. This gives $`2m`$ seam ports on each adjoining box, with only one full face in the entire board.

Both patterns have short prints by comparisons and low-bit tests. Both satisfy all box promises. This separates the resource bounds without a hardness assertion for a fixed port cap. The [separate port construction](https://github.com/amcnamara/research-complexity/blob/78e7d0e80f6f9f8f3359e1734cc2f79dc211f24b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-sparse-ports/geometry.md) concerns that other decision.

[faces.py](faces.py) enumerates all cells for every signed table on zero, one and two bits. It compares full addresses, orientations, boxes, perimeter counts and the vote from every supplied triangle. It also checks the two resource examples at five sizes. These checks use the labels specified by the gates. They do not verify gate serialization or asymptotic claims.
