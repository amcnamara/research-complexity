# Reading two labelled traversals from a perfect matching

**SYNTH · candidate for [symmetry](../../../../../../OBLIGATIONS.md).** A text here is a nonempty finite set with two directed successors of linear orders and a total choice of one letter per point from a finite alphabet. Only successors, letter tests and equality are available. For an alphabet of size $`q\ge1`$ fix

```math
r=\min\{s\ge1:s!\ge q\},\qquad k=r+3,\qquad l=r+1,\qquad K=k+l=2r+4.
```

There is an effective translation of every three-variable text sentence $`\theta`$ to a three-variable sentence $`\widehat\theta`$ with equality and just two binary relations. The input relation $E$ is arbitrary. The auxiliary relation $S$ must be the directed successor of a linear order on that very universe. No order predicate is used. The output is false unless $E$ is a simple undirected perfect matching, and the exact disagreement sizes are

```math
\big\{K n:\theta\text{ has a text model of size }n\big\}.
```

At each such size **every** perfect matching supports a true traversal, and exchanging ranks two and three of that traversal always makes it false on the same matching. The alphabet includes unused letters. The scale is one sufficient choice.

## Encoding by positions

Choose distinct permutations $`\pi_a`$ of $`\{1,\ldots,r\}`$ for the letters $a$. In $S$ put first one block of length $k$ per point, in the first text order. Then put one block of length $l$ per point in the second order. Both use offsets starting at zero. Give a point with letter $a$ exactly these undirected edges.

| First block offset | Partner |
|---|---|
| $0$ | Offset $1$ of this same first block |
| $2$ | Offset $0$ of the point's second block |
| $2+i$ for $`1\le i\le r`$ | Offset $`\pi_a(i)`$ of that same second block |

This pairs every position once. Call offset two the pivot. The only consecutive matched pairs are the markers at offsets zero and one. Indeed, an edge between the segments could join consecutive positions only at their common boundary. The last first-block position is a letter position since $`r\ge1`$. Its mate is never offset zero of a second block. In particular this argument works on a **one-point** text.

## A guard on arbitrary inputs

Read binary products from left to right. Write $I$ for equality, $`R^{-1}`$ for converse, and $`d(R),u(R)`$ for the diagonal relations on the domain and range of $R$. Diagonal relations double as unary tests. Products, intersection, difference, finite union, inclusion, emptiness and powers below are finite syntactic abbreviations. Define

```math
\begin{aligned}
A&=d(S\cap E), & J&=A S^2 E, & B&=u(J),\\[0pt]
A_i&=u(A S^i)\quad (0\le i\lt k),&
B_j&=u(B S^j)\quad (0\le j\lt l),&
Z&=\bigcup_{j=0}^{l-1}B_j .
\end{aligned}
```

Require all the following conditions.

1. $`E=E^{-1}`$, $`E\cap I=\varnothing`$, $`d(E)=I`$ and $`E^{-1}E\subseteq I`$. These express exactly an irreflexive undirected perfect matching. Reject if $A$ is empty.
2. $`A\subseteq d(S^{k-1})`$ and $`B\subseteq d(S^{l-1})`$. The entire list of $`A_i`$ and $`B_j`$ partitions $I$, by equality of its union with $I$ and pairwise disjointness.
3. $`ZS\subseteq SZ`$. Once in a second block, every later position must still belong to the second segment, by induction along the actual successor.
4. Require $`A=\bigcup_a C_a`$ for the following letter tests.

```math
C_a=d\left(J\cap\bigcap_{i=1}^r
       S^{2+i}E\big(S^{\pi_a(i)}\big)^{-1}\right).
```

The **same pair** of starts must satisfy every term in this intersection, including $J$. Checking only the separate domains would permit the different offsets of one letter to be sent to unrelated blocks.

The encoded structures satisfy all four conditions by the boundary observation and the edge table. On an arbitrary guarded input all the walks through a full block exist. The offset partition gives a unique kind and offset at each vertex. Its start is unique too, by injectivity of the corresponding power of $S$. Therefore the blocks are disjoint intervals covering the actual traversal. No interval can overrun the end or leave any gap. Forward closure of $Z$ makes the first blocks a prefix and the second blocks a suffix. An intervening interval of the other kind, a detached stretch and a circular arrangement are excluded. This uses the semantics of $S$ as one finite spanning successor. The argument would fail if $S$ were only a partial injection satisfying local degree conditions.

The relation $J$ is a total injection on $A$ into $B$ in the sense of a map with domain $A$ and image $B$. Indeed each pivot exists, and $S^2$ and matching partners are both injective. Thus it is a bijection between the starts. The number of vertices is $`K|A|`$. For a given first start $x$, the second start $J(x)$ is fixed. The tests $`C_a`$ prescribe all letter partners at offsets of this **particular** block. Two distinct permutations would give distinct partners for some position and violate functionality. Consequently the recovered letter is unique. All edges are now accounted for by the table.

## Translation and the second traversal

On domain $A$ interpret the two directed successors by

```math
P=A S^k A,\qquad Q=J S^l J^{-1}.
```

The prefix consists of consecutive whole blocks of length $k$. Hence $P$ links precisely successive first starts. The analogous successor in the suffix is transported back by the bijection $J$ to give $Q$. Both traversals cover the **same** points. This proves that every guarded input is an encoding, including when both interpreted successors are empty on a singleton.

Relativize all text quantifiers to $A$, preserve equality and Boolean operations, and replace successor and letter atoms by the displayed terms. Conjoin the guard **outside** this translation, including for a negated source. For distinct free names $x,y$ a product $RT$ expands to $`\exists z\,(R(x,z)\land T(z,y))`$. Inside each operand the third name can be rebound locally. Converse exchanges the arguments. A domain test on $x$ binds another name only inside that test. Relation inclusion closes two distinct names. A repeated-argument source successor atom is false on a guarded text, so translate it by $`x\ne x`$. These rules need only three names even inside a context using all three. There are no new predicate symbols or quantified relations. Induction on formulas under assignments in $A$ now gives the truth equivalence.

In a guarded structure the first rank must start a first block. Its first two vertices are partners. Keep $E$ unchanged and exchange the second and third vertices in $S$ order. The new first pair is unmatched, so the guard fails. There are at least six vertices. Any disagreement conversely has a true endpoint and thus decodes to a model. The empty graph, odd sizes, missing partners, loops, asymmetric edges and vertices with two partners cannot yield a true endpoint.

## Counting check and adverse examples

Normalize text models by numbering points in the first traversal. Let $a_n$ count these labelled second traversals satisfying $`\theta`$. On $Kn$ ranks each gives one distinct perfect matching, with uniqueness following from decoding. For a fixed perfect matching on $Kn=2e$ actual vertices, every rank matching has $`2^e e!`$ realizing traversals, by assigning its pairs bijectively and choosing the two orientations independently. Thus the exact number of true auxiliary successors is $`a_n 2^e e!`$ for $`n\ge1`$. The count concerns orders on one fixed graph, with no change of graph between the two evaluations.

* With $q=1$ and two points, take rank blocks $`[0,3],[4,7]`$ then $`[8,9],[10,11]`$. For the identity second traversal the pivot edges are $`(2,8),(6,10)`$ and letter edges $`(3,9),(7,11)`$. Swap only the latter partners. All ranks still have one mate and the offsets still agree separately. The intersection with $J$ fails. Swapping **both** kinds of partners instead realizes the other genuine second traversal. Its truth is decided by the interpreted formula.
* Remove condition 3 and alternate a first block with its own second block twice. With $q=1$ all markers, offsets, pivots and letter matches pass. Both displayed successor relations then miss the join between the two points. This is a separate failure from swapping partners. Full coverage by local blocks alone does not suffice.
* Swapping the first two ranks of a good traversal cannot serve as a rejection test here. It just exchanges endpoints of one undirected marker. The old path construction could use the first two ranks because the first vertex of the directed path was distinguished.

**Receiving scope.** [SYMMETRY's two-traversal argument](../logic-symmetry-next/text.md) at `93a3e4caaf028dc692115a05aff0268228e1bf0f` supplies the source interface, finite compositions, relativization and the idea of forcing two genuine traversals. Its powers of the input path, start recognition and endpoint test cannot be used verbatim. Here $`E^2=I`$ on every perfect matching. The pivot and the two contiguous parts of $S$ replace those uses of the directed path. The text itself retains arbitrary relative order of its two traversals.
