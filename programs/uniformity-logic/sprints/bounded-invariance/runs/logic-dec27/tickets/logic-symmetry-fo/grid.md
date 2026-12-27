# A three-variable grid with a single path

Fix $`b\ge 4`$ and $`K=3b+3`$. Use equality, one binary digraph relation $E$ and an auxiliary strict linear order $`\lt`$. There are no constants. For any finite nonempty rectangle with $`b-4`$ freely specified bits per cell, there is an ordered path encoding it. Conversely every model of the following sentence is such an encoding, including on arbitrary finite digraphs. The size is exactly $K$ times the area. Interchanging the two least elements in the order makes the sentence false on the same digraph.

## Three names suffice

Use binary relations as abbreviations. Products $PQ$ follow $P$ first. Write $I$ for equality, $U$ for the full relation, $`P^{-1}`$ for converse and $`d(P)=I\cap PU`$ for the domain diagonal. A test on a vertex is a subrelation of $I$. Thus $DP$ selects sources in $D$, $PD$ selects targets, and $`d(PD)`$ tests for a $P$-successor in $D$. The range diagonal is $`d(P^{-1})`$.

[grid.py](grid.py) expands every inclusion by requiring the difference to be empty. Test nonemptiness by existentially binding both endpoints. For a singleton diagonal $D$ require nonemptiness and $`DUD\subseteq I`$. Unions, intersections and differences use ordinary Boolean connectives. Converse interchanges the two endpoint names. For distinct names $`i,j`$ in $`\{x,y,z\}`$ and remaining name $k$ expand

```math
(PQ)(i,j) \quad\longmapsto\quad \exists k\,(P(i,k)\land Q(k,j)).
```

The first subterm may locally rebind $j$ and the second may locally rebind $i$. Their quantifiers have disjoint scopes. Coincident endpoint **values** cause no problem. [Form.lean](Form.lean) proves the term translation and its existential closure by induction for arbitrary relations and valuations. This proof covers the expansion scheme. The grid argument below is by hand.

## Reading the blocks

The comparison is a strict linear order by the semantics of inspection. The sentence also checks irreflexivity, comparability of every distinct pair and transitivity directly, so it rejects a malformed comparison table. Each is a relation inclusion, using the square of the comparison relation for transitivity.

Put $`S={\lt}\setminus({\lt}\,{\lt})`$, the immediate successor of the auxiliary order. Powers here mean repeated composition a fixed number of times, with $`S^0=I`$. Require $`E^{-1}E,EE^{-1}\subseteq I`$, so $E$ is a partial injection. Define the anchor diagonal $`A=d(E\cap S)`$. Require

- every anchor to have a successor at distance $`K-1`$,
- every vertex to be at offset $0$ through $`K-1`$ from an anchor,
- no anchor to have an anchor at offset $1$ through $`K-1`$.

These are domain, range and emptiness tests on fixed powers. They partition the order into disjoint, complete blocks. In particular the minimum must be an anchor when the order is nonempty.

On an anchor the bit at index $j$ is $`A\cap d((S^p E)\cap S^{p+2})`$, where $`p=3(j+1)`$ and $`0\le j\lt b`$. Require $E$ to visit the block in this sequence of offsets.

1. Start at $`0,1`$.
2. Take the triples in decreasing order of $j$. For bit zero visit $`(p+2,p+1,p)`$. For bit one visit $`(p,p+2,p+1)`$.
3. End at $2$.

To require a link from offset $u$ to $v$ for anchors meeting diagonal test $D$, impose $`(S^u)^{-1}DS^v\subseteq E`$. At the join of two triples take the intersection of their bit conditions. This also handles all steps except the first, already forced by $A$. Every offset is visited once. By the partial injection conditions only edges from tails at offset $2$ to anchors can remain. The code also explicitly restricts tail targets.

Conversely these walks recover their intended bits. Only the first edge in each walk increases the order rank by one. In particular the jump out of offset $1$ reaches at least $3$, and a link from a tail to any anchor cannot be an increment. The definitions recover exactly the indicated anchors and words.

## Local equations force one rectangle

Let $`L,R,T,B`$ be the first four bit diagonals, in that order. They mark left, right, top and bottom. Form

```math
N=AS^2EA,\qquad H=(A\setminus R)N,\qquad
V=(A\setminus B)S^K A,\qquad W=RN.
```

All three maps are partial injections. Impose the exact domains and ranges below.

| Map | Domain | Range |
| --- | --- | --- |
| $H$ | $`A\setminus R`$ | $`A\setminus L`$ |
| $V$ | $`A\setminus B`$ | $`A\setminus T`$ |
| $W$ | $`R\setminus B`$ | $`L\setminus T`$ |

Require $`H\subseteq{\lt}`$ and $`L\cap T`$ a singleton. Require $H$ to preserve top and bottom in both directions, e.g. $`TH=HT`$, and $V$ to preserve left and right in both directions. Finally impose

```math
HV=VH,\qquad WV=VW.
```

Since $H$ increases a finite linear order it splits the anchors into chains from left to right, possibly singletons. Since $V$ also increases, its restriction to the left border consists of chains with starts exactly $`L\cap T`$. Preservation in both directions matters for the predecessor assertion. There is just one such chain. It visits all row starts. Index them by $`0,\ldots,t`$.

Top and bottom are constant within rows, so they occur precisely in rows $0$ and $t$. For consecutive rows, $V$ takes the first cell to the next first cell. At each nonlast column the corresponding cells both have horizontal successors by right-border preservation. Commutation forces these successors to correspond. At the last column both rows end. This proves equal lengths and alignment, with no uncovered anchors since every horizontal chain has a left end. Each column occupies consecutive blocks because $V$ moves exactly one block. Increasing $H$ then orders these columns from left to right.

## Why the final equation matters

A right end in row $`i\lt t`$ links by $W$ to the left end in row $`w(i)`$ with $`1\le w(i)\le t`$. For $`i+1\lt t`$, following $V$ then $W$ is defined. The other product must agree, so $`w(i+1)=w(i)+1`$. The bounds at the two ends force $`w(0)=1`$ when $`t\gt 0`$. Thus $`w(i)=i+1`$ throughout. For $`t=0`$ there are no links. [Wrap.lean](Wrap.lean) proves this numerical implication as `RowLinks.next_row`.

Without $`WV=VW`$, three rows admit $`w(0)=2`$ and $`w(1)=1`$. Row one forms a detached directed cycle. This example satisfies even the specified ranges, degree bounds and unique northwest corner.

With the equation, $N$ is one path in row order from the northwest corner. Expanding each block gives one spanning directed path with no other edges. Conversely order the blocks by column then row, take the prescribed walks and link them in row order. All equations hold, including for a single cell. The singleton test excludes the empty carrier.

In this model the minimum vertex is offset $0$ in the northwest cell. Exchange just the first two ranks, leaving $E$ fixed. The new minimum, formerly offset $1$, points to a triple. Its new immediate successor is at old offset $0$. Thus the new minimum cannot be an anchor. Coverage fails. No formula here talks about two orders simultaneously.

## Checks

Run `python3 -B geometry.py` from this directory. It checks the walk pattern on 1,022 bit strings, every permutation of the row links on the 15 rectangles of heights one through five and widths one through three (102 tests), every single edge toggle on one minimal block (225 tests), and extra vertices, truncation, a cycle, malformed comparisons and the rank exchange. It compares reranking the edge list with changing only the comparison table on the original vertices. The only failed rule on each nonidentity permutation is the final commutation equation. The syntax test parses the fully expanded four-bit sentence (276,462 characters) against the term tree and checks the bound names. These finite tests complement the proof.
