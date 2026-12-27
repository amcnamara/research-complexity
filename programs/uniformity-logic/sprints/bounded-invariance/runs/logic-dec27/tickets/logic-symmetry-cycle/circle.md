# A definable cut in one undirected cycle

A **text** has a nonempty finite set of points, two directed successors $`P,Q`$ of linear orders on it and one letter from an alphabet of size $`q\ge1`$ on each point. The orders themselves are hidden. A **cycle** here is the symmetric irreflexive adjacency of a cyclic list of all vertices, of length at least three.

**Transfer.** For every three-name first-order text sentence $`\theta`$, construct a three-name first-order sentence $`\psi(E,S)`$ over equality and two binary symbols. On arbitrary $E$ and a genuine cycle $S$, truth forces $E$ to be exactly a simple undirected perfect matching. Set

```math
r=\min\{j\ge2:j!-(j-1)!\ge q\},\qquad
m=r+1,\qquad k=m+2,\qquad K=k+m=2r+4 .
```

Disagreement sizes for $`\psi`$ on **one and the same matching** are precisely $Kn$ for positive text model sizes $n$ of $`\theta`$. At each such size every perfect matching works. No endpoint, direction, cut, label, counting quantifier or additional symbol is supplied.

## From a text to a circle

Use the [directed matching code](https://github.com/amcnamara/research-complexity/blob/911a1e1ff0c9640f8239acb429b5418b8a3f4843/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-matching/matching.md) with a more selective list of permutations. For each letter $a$ choose a distinct permutation $`p_a`$ of $`0,\ldots,m-1`$ fixing zero and **moving the last offset**. Of the $`r!`$ permutations fixing zero, exactly $`(r-1)!`$ also fix the last offset. Thus there is enough room. Compared with the unrestricted permutation table this increases $r$ by at most one, since $`(j+1)!-j!=j\cdot j!\ge j!`$ for $`j\ge1`$.

Put a first block of length $k$ per point in $P$ order, then a second block of length $m$ per point in $Q$ order. Close the list into a circle. Write the blocks for point $u$ as

```math
(L_u,R_u,A_{u,0},\ldots,A_{u,m-1}),\qquad
(B_{u,0},\ldots,B_{u,m-1}).
```

Match $`L_u`$ with $`R_u`$ and each $`A_{u,i}`$ with $`B_{u,p_a(i)}`$ for its letter $a$. These are all edges of $E$, in both directions. The only matches adjacent on the circle are the marker pairs $`L_u,R_u`$. At the first-to-second boundary the last data position cannot match position zero, and at the closing boundary the left marker has its own partner. This includes a one-point text.

## Recover the two directions at a marker

Read binary products from left to right. Put $I$ for equality and $`J_0`$ for the full relation. Use $`d(W)=I\cap WJ_0`$ and $`b(W)=d(W^{-1})`$ for domain and range diagonals. Define $`M=E\cap S`$. For the undirected cycle let $`\Delta_i`$ mean exact graph distance $i$. The finite terms $`C_0=I`$, $`C_{i+1}=I\cup C_iS`$ give $`\Delta_0=I`$ and $`\Delta_i=C_i\setminus C_{i-1}`$ for positive $i$. Only distances through $`m+1`$ are needed.

For an endpoint $x$ of any marker, the following relations choose positions outward from $x$, away from its marker mate, and then their matching partners.

```math
\begin{aligned}
U_i &= (d(M)\Delta_{i+1})\cap (M\Delta_{i+2})
       &&(0\le i\lt m),\\[0pt]
Y &= \left(\bigcup_{i=0}^{m-1}U_i\right)E,\qquad
Y_0=U_0 E,\qquad X=d\big(Y\cap Y_0\Delta_{m-1}\big).
\end{aligned}
```

The distance to the mate must exceed the distance to $x$ by one. On an encoded circle of length $`N\ge2m+2`$, number the mate zero and $x$ one in the outward reading. Then $`U_i`$ reaches exactly rank $`i+2`$. In fact both distances there have their prescribed values. The point at the same positive distance from $x$ on the other side goes towards the mate and is too close to it. The bound includes the case of an antipode at the last test.

Here is the direction test on an encoding, proved with offset arithmetic in [Marker.lean](Marker.lean). The partners in $`Y(x)`$ always constitute one contiguous interval of $m$ vertices. As $`N\ge2m+2`$, distance inside it is ordinary offset difference in absolute value. The diagonal $X$ accepts precisely when the first partner is an endpoint of that interval.

* At $`R_u`$ the outward list is the first data run of $u$. Its first partner is $`B_{u,0}`$, an endpoint.
* At any $`L_u`$ except the first, the outward list is the preceding first data run in reverse. Its first partner is at offset $`p_a(m-1)`$ in that point's second block. This is strictly interior.
* At the very first $`L_u`$ the outward list is the **last second block in reverse**. Its first partner has offset $`p_a^{-1}(m-1)`$ in the corresponding first data run. This too is strictly interior, regardless of the relative text orders.

Hence $X$ selects exactly the right marker vertices. A code fixing both ends can pass the distance test in both directions even on one point.

## Assemble the arrows, then check them

From the diagonal $X$ form two lists of binary terms

```math
\begin{aligned}
\mathcal A&=(XM,X,XU_0,\ldots,XU_{m-1}),\\[0pt]
\mathcal B&=(V_0,\ldots,V_{m-1}),\qquad V_j=X(Y\cap Y_0\Delta_j).
\end{aligned}
```

For each accepted marker on an encoding these enumerate its two blocks in their forward orders. In the second block the distances from its first vertex sort the partners independently of the letter. For a term list $`\mathcal W`$ let $`f(\mathcal W)`$ be the union of $`W_i^{-1}W_{i+1}`$ over consecutive entries. Put

```math
\begin{aligned}
F &= f(\mathcal A)\cup f(\mathcal B),\\[0pt]
D &= F\cup (I\setminus d(F))S(I\setminus b(F)),\\[0pt]
H &= b(V_{m-1})D b(XM),\qquad T=D\setminus H .
\end{aligned}
```

On encodings $F$ consists of the internal arrows of all blocks. The added arrows run only from block ends to block starts. Both block lengths are at least three, so no such join is an internal edge. They are exactly the remaining edges in the forward reading. There is one $H$ arrow from the final second block to the first marker. Thus $T$ recovers the original linear successor.

**On arbitrary inputs** impose all of the following before evaluating any source formula.

1. Require $`E=E^{-1}`$, $`E\cap I=\varnothing`$, $`d(E)=I`$ and $`E^{-1}E\subseteq I`$.
2. Require $`S=D\cup D^{-1}`$, $`D\cap D^{-1}=\varnothing`$, $`d(D)=b(D)=I`$, $`D^{-1}D\subseteq I`$ and $`DD^{-1}\subseteq I`$.
3. Require $`d(H)`$ nonempty and $`d(H)J_0d(H)\subseteq I`$.

These tests are satisfied on every encoding. Conversely $H$ now has exactly one edge by functionality. Starting at its target, follow the underlying undirected circle away from its source until reaching the source. The first forward edge must be in $D$ since the first vertex already has its predecessor via $H$. Induction uses the same fact at each later vertex. Functionality excludes any other arrow. Removing $H$ therefore leaves precisely the successor of this one spanning list. [Cut.lean](Cut.lean) checks this deduction given the traversal at the cut. This part uses no assumption that the candidate blocks were well formed. A permutation with the same local degrees on several circular components would be insufficient.

## Verify the entire linear encoding after the cut

Substitute this $T$ throughout the directed guard and the text interpretation. The following gives the clauses to identify the exact interface. Define

```math
A=d(T\cap E),\qquad J=AT^2 E,\qquad B=b(J).
```

Require $A$ nonempty, $`A\subseteq d(T^{k-1})`$ and $`B\subseteq d(T^{m-1})`$. Require all the diagonals $`b(AT^i)`$ for $`0\le i\lt k`$ and $`b(BT^j)`$ for $`0\le j\lt m`$ together to partition $I$. For the union $Z$ of the second family require $`ZT\subseteq TZ`$. Set

```math
C_a'=d\left(J\cap\bigcap_{i=1}^{m-1}T^{2+i} E(T^{p_a(i)})^{-1}\right),
\qquad A=\bigcup_a C_a' .
```

Impose the displayed equality. Each offset must address the **same** second block as the pivot. On $A$ read the letters by $`C_a'`$ and the two successors by

```math
P=AT^k A,\qquad Q=JT^m J^{-1}.
```

Indeed injectivity of the powers of $T$ makes the full intervals unique and disjoint by the partition. Closure of $Z$ makes those of the second kind a suffix. The matching makes $J$ a bijection from $A$ to $B$. At each first start the partner block is fixed by $J$, and two different permutations cannot prescribe the same partner at every offset. Thus exactly one letter holds, all graph edges have been prescribed, and the two jumps give immediate successors on the very same points. This proves that each passing structure is the circular closure of the indicated linear encoding. Conversely every encoded text passes. Relativize the source formula to $A$ and conjoin **all** guards outside that translation, including for a negated sentence.

Each product with two distinct argument names binds the remaining name locally. A diagonal or a repeated argument at $x$ can be evaluated at $`(x,y)`$ under a local existential $`y=x`$. Converse exchanges arguments. Emptiness, equality and inclusion close two names. No other free names are needed in a replacement. These rules justify substitution under shadowing and give ordinary three-variable first-order syntax upon expansion. [cycle.py](cycle.py) implements the terms. The earlier [syntax lemma](https://github.com/amcnamara/research-complexity/blob/911a1e1ff0c9640f8239acb429b5418b8a3f4843/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-matching/Compile.lean) covers the linear part. None of the ranks used in the proof are parameters.

## Symmetries, counts and a rejecting exchange

Every true pair $`(E,S)`$ has exactly one list starting immediately after the recovered cut and following $D$. Its definition uses only the relations. Rotating or reversing the input list leaves $S$ and this recovered list unchanged. In particular no nonidentity simultaneous automorphism preserves an accepted pair, since it would fix the recovered list pointwise.

Normalize each text by numbering points in $P$ order. Let $`a_n`$ count normalized texts of size $n$ satisfying $`\theta`$, with all letter choices included. Fix **one** matching on $`N=Kn=2e`$ named vertices. Each such text prescribes a matching of ranks in its canonical list. Assign its $e$ pairs bijectively to the fixed pairs and choose their orientations independently. This gives $`2^e e!`$ canonical lists per text. They yield different cycles even between texts, since the cut recovers a unique list and that list recovers the normalized text. Conversely every true cycle arises this way. The counts on the fixed matching are therefore

```math
\#\text{true cycles}=a_n2^e e!,\qquad
\#\text{true lists}=2N a_n2^e e!.
```

The second factor $2N$ comes from rotations and reflections on distinct vertices, with $`N\ge3`$. Exchanging the labels at the two ends of a matched pair also preserves truth by an automorphism of the matching. That exchange can change the cycle itself.

For a rejecting exchange start with the recovered list and swap ranks two and three, starting at one. The beginning $`L,R,A_0,A_1`$ becomes $`L,A_0,R,A_1`$. The common marker edge disappears. Neither new edge can be matched because $`L,R`$ are partners of one another. The number of common edges drops from $n$ to $`n-1`$. **Any** passing circle of this size has exactly $n$ common edges by the full linear decoding and the closing-boundary check. No new cut, rotation or reflection can rescue this exchange. The matching has not changed. This proves the exact disagreement assertion, including for a singleton text.
