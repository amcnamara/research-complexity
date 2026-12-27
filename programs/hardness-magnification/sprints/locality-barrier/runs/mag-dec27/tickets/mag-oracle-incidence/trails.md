# A lower bound for incidence observations with arbitrary shared answers

Use the [exact parameters](incidence.md). An incidence summary is the vector of vertex parities of a multigraph. An input bit labels an edge and is added at both endpoints over $`\mathbb F_2`$. Labels are distinct, parallel edges are allowed, and a loop contributes zero. Any binary matrix with at most two ones per column fits after appending a dummy vertex for one-entry columns and using loops for zero columns. Giving the additional vertex parity only helps the observer.

**Candidate obstruction.** Suppose on a restriction keeping at least $`\alpha N`$ raw positions for a constant $`\alpha\gt0`$ and fixing the rest to zero, the joint lists can be obtained from

* a fixed incidence summary on the remaining positions with $`v=o(N)`$ vertices, and
* the $Q$ true one-bit answers, of any arity and nesting.

Arbitrary further processing of these data is allowed. The graph can cross blocks and answers may be shared. Write $M$ for the number of remaining positions. For any $`D\to\infty`$ with $`D\le\min(M/v,B/t)`$, we show

```math
 Q=\Omega_\alpha(T\log D).
 \qquad (8)
```

In particular **no** such implementation has $`Q=O(T)`$. In [the construction](incidence.md) use the first incidence summaries before the second linear maps. There $`M=N`$ and there are $`L\lceil B/D\rceil`$ vertices, so applying (8) with $`D/2`$ gives the matching order. This tradeoff uses the number of vertices in the intermediate incidence summary. It need not be the width of the final observed list.

## From a large class to an answer count

Call an edge set capped if it has at most $t$ labels from each block. Write $`\partial A`$ for the vertex parity vector of $A$. Define

```math
 F=\max_z|\{A:A\text{ capped},\ \partial A=z\}|.
```

Every pattern of at most $t$ ones in a block is a live projection. Indeed split the suffix into at most five chunks of at most $`\lfloor\log n\rfloor`$ variables. In each chunk all value indicators cost at most $`4n`$ gates by sharing negations and successive conjunctions. For each marked suffix conjoin the appropriate indicators and disjoin the terms. The total cost is at most $`20n+5t+1\le n^2`$ eventually, including a possible empty word. Ignore the prefix to repeat that pattern. See also [SYNTH's use of the same product](../mag-synth-switch/oracle.md#keep-the-decision-on-all-inputs) at `0cb90ec227992e1216126c6cfc5903a43d3a5377`.

Consequently the joint lists identify **every** capped input, even when its full table is rejected. The projection indices recover the local patterns separately. Within a class of size $F$, two identical answer strings would give identical lists. Thus $`Q\ge\log F`$. This counts each physical answer once and needs no independence. We prove the bound on $F$ next.

## Remove dense edge sets or use them directly

Set $`r=\lfloor D^{1/3}\rfloor`$. Keep a collection of disjoint batches of edges. Starting empty, choose any nonempty capped set $A$ of remaining edges with

```math
 |A|\ge r\,|V(A)|,
 \qquad (9)
```

where $`V(A)`$ consists of its incident vertices. Add it to the collection and remove its edges from consideration. Whenever the collection holds at least $`rt`$ edges of a block, remove the remaining edges of that block from consideration too. Stop upon collecting at least $`\alpha rT/4`$ edges, or when no batch exists.

If the threshold is reached, the collection has size $`P\in[\alpha rT/4,\alpha rT/4+T]`$. It touches at most $`P/r`$ vertices by (9). In each block with $`p_i`$ collected edges choose $`a_i=\lfloor p_i/(2r)\rfloor`$ of them. Since $`p_i\le (r+1)t`$, this respects the cap. There are at least $`(2r)^{a_i}`$ choices in that block by the elementary binomial bound, also when $`a_i=0`$. The union of these choices has at most $`2^{P/r}`$ possible parities. Therefore

```math
 \log F\ge (P/(2r)-L)\log(2r)-P/r
 =\Omega_\alpha(T\log D).
 \qquad (10)
```

Otherwise at most $`\alpha L/4`$ blocks have been excluded and fewer than $`\alpha rT/4=o(M)`$ edges collected, since $`r t/B=o(1)`$. At least $`3M/4-o(M)`$ edges remain. Now **every nonempty capped subset** of the remaining edges meets more than its size divided by $r$ vertices. This property passes to all subsets of any one capped set.

## Many tours on the remaining graph

Make all degrees even by deleting at most $v$ edges. In each component a spanning tree suffices for the deletions, working from leaves to the root and deleting a parent edge exactly when the current degree is odd. The root is even by the parity of total degree. Put

```math
 b=\lfloor t/(4n)\rfloor,\qquad p=\lceil 8B/t\rceil .
```

Discard components with fewer than $b$ edges, including isolated vertices. Each nonempty discarded component is capped, so together these cost at most $`rv=o(M)`$ edges. Write $E$ for the number left. Then $`E\ge M/2`$ eventually.

In each component orient along one Euler circuit and fix a root. This gives a strongly connected balanced orientation, including any loops. At each vertex $x$ of positive degree let $`k_x`$ be its outdegree and also its indegree. Write $`w_x=\max(D,k_x)`$. Let $Z$ count tuples of directed Euler tours on these fixed orientations, one per component starting at the specified root, as ordered lists of labeled edges.

The last-exit count of the [BEST theorem, Grinberg, Lecture 16, Theorem 1.3.1](https://darijgrinberg.gitlab.io/t/22s/lec16.pdf#page=9) gives at least $`\prod_x(k_x-1)!`$ such tuples. Here is the lower bound directly. Prescribe the last outgoing edge at each nonroot along a tree directed to the root. Order the other outgoing edges arbitrarily, and order all exits at the root. Following these orders until stuck must end at the root by balance. Unused edges would be balanced as well. Any vertex with an unused exit still has its last exit, so unused exits would propagate to the root, impossible. Distinct orders are visible in the tours.

Using $`\log((k-1)!)\ge k\log k-O(k)`$ for $`k\ge1`$ and $`k\log(D/k)=O(D)`$ for $`1\le k\le D`$, we get

```math
 \log Z\ \ge\ \sum_x k_x\log w_x-O(E+Dv)
 =\sum_x k_x\log w_x-O(M).
 \qquad (11)
```

Using $`w_x`$ avoids any regularity assumption on the graph.

## A capped grouping of every tour tuple

Cut each tour into successive pieces of $b$ edges and a possible shorter final piece. The piece positions and lengths are fixed, and their total number $j$ is at most $`2E/b`$ since every component has at least $b$ edges. For **each tuple separately**, there exists a coloring of its pieces with $p$ colors such that the edge set of each color is capped.

Indeed give pieces independent uniform colors. Fix one color and one block. If piece $i$ has $`b_i`$ edges of that block, then $`0\le b_i\le b`$ and $`\sum_i b_i\le B`$. Let $X$ be the number of that block's edges receiving this color. Since $`2^u\le 1+u`$ on the unit interval,

```math
 \mathbb E\,2^{X/b}
 =\prod_i\left(1+\frac{2^{b_i/b}-1}{p}\right)
 \le\exp(B/(bp))\le\exp(t/(8b)).
```

Thus $`\Pr[X\gt t]\le\exp(-(\ln 2-1/8)t/b)\le e^{-2n}`$. There are $`Lp=O(N/t)`$ events. The union bound proves existence. Fix one successful coloring per tuple.

Record the color, start vertex and end vertex of each piece. This costs at most $`j\log(pv^2)=O(M)`$ bits since $`b=\Theta(n)`$. Internal visits of a trail cancel modulo two, so this record specifies the parity vector of every color class, including pieces with repeated vertices or equal endpoints. For each color its unordered edge set now has at most $F$ possibilities. Listing all these sets costs at most $`p\log F`$ in the logarithm of the count. Piece colors are part of the record even though we chose them after seeing a tour.

## The order still lost inside a color

For a fixed record and fixed color sets, let $`a_{xc}^+,a_{xc}^-`$ count outgoing and incoming edges of color $c$ at $x$. Put $`d_{xc}=a_{xc}^++a_{xc}^-`$, counting a loop twice. Ordering the outgoing edges separately at every vertex and color suffices to reconstruct a tuple. Follow the pieces in order using their recorded starts, colors and lengths, taking the next unused exit of that color. Invalid orders cause no problem for this upper bound. Reconstructing backwards from the recorded ends gives the analogous incoming bound. Thus the number of tuples per record and sets is at most

```math
 \left(\prod_{x,c} a_{xc}^+!\,a_{xc}^-!\right)^{1/2}
 \le \prod_c\prod_{e=(x,y)\text{ of color }c}
      (a_{xc}^+a_{yc}^-)^{1/2}.
 \qquad (12)
```

To bound (12), designate one endpoint $`u(e)`$ of each edge, independently of its tour direction. Within each color every nonempty subgraph on its incident vertices has average degree below $`2r`$ by the failure of (9). Repeatedly remove a vertex of degree at most $`2r`$ and designate it for all its still present edges. Each vertex is designated at most $`2r`$ times in that color. In particular

```math
 \sum_c\sum_{e\text{ of color }c} d_{u(e)c}
 \le 2r\sum_{x,c}d_{xc}=4rE .
 \qquad (13)
```

For each directed edge compare its factor on the right of (12) with $`(w_x w_y)^{1/2}`$. At the undesignated end its degree count is at most the corresponding $w$. At the designated end it is at most $`d_{u(e)c}`$ and the corresponding $w$ is at least $D$. The same comparison works for a loop by distinguishing its two incidences. Multiplying and using the arithmetic-geometric mean inequality in (13), the multiplicity is at most

```math
 \left(\prod_x w_x^{k_x}\right)(4r/D)^{E/2}.
 \qquad (14)
```

This step is important when two different orders of many visits to a high-degree vertex have the same underlying support. Counting ordered walks as distinct supports would bypass this loss.

Combining the records, color sets and (14) with (11) yields

```math
 p\log F\ge \frac E2\log\frac{D}{4r}-O(M).
 \qquad (15)
```

Since $`E\ge M/2`$, $`r=\lfloor D^{1/3}\rfloor`$, $`p=O(B/t)`$ and $`M\ge\alpha N`$, (15) gives $`\log F=\Omega_\alpha(T\log D)`$. Together with (10) this proves (8).

## What the incidence premise allows

A graph per block with total vertex count $`o(N)`$ is a special case. Any further processing of its parities, such as the second map in (6), is covered. Even $`o(N)`$ additional fixed taps inside the ordinary endpoint XOR trees can be allowed when the trees together have at most two leaf occurrences per raw bit. Include all their roots and the taps. Within each tree XOR every observed value with its nearest observed descendants, meaning all observed descendants with no observed node strictly between. This invertible triangular change leaves parities of disjoint sets of leaf occurrences. Thus each raw column still has at most two incidences. Additional raw taps can be fixed at zero, omitting those rows. For $`o(N)`$ further arbitrary binary gates reading the trees or raw wires, include their at most $`o(N)`$ input taps in the same accounting. Oracle gates can read the whole computation because their actual answers were already granted.

The proof relies on that fixed incidence factorization, or on a restriction supplying it. A bound on the total number of binary gates alone does not specify such a factorization. The proof gives no query lower bound for an arbitrary exact decider without the projection requirement.
