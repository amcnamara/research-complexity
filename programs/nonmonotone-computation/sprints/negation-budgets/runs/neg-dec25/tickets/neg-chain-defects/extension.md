# One exact boundary test for an incomplete block

**Decision for matching.** The [complete-block test](https://github.com/amcnamara/research-complexity/blob/f1cff3cce5888ec6b73b1de1d82343913a0e4a7f/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-isolation/block.md#change-the-local-relations) of SYNTH needs a change even for one missing edge. Its contraction and the requirement to use a single boundary word survive. Here is a replacement positive support circuit of size $`2^{O(b)}(n+1)^{O(1)}`$ when each internal vertex misses at most $b$ neighbors on the opposite block shore. The exponent of $n$ is independent of $b$. The result includes every possible pattern of external attachments.

## Why counts alone fail

Take a block of side $`s\ge4`$ inside side $`n=2s`$. Give all but one vertex on each block shore a distinct private leaf outside, and join the two remaining outside vertices into a disjoint pair. The exterior has zero excess nullity. The leaves force all internal vertices except one row and one column to be matched outside. Delete just the edge between those two. A second graph deletes instead an edge between two vertices with private leaves. Both have the same internal nullity $`(s-1)^2-1`$, the same exterior, and one vertex per shore left over. Only the second has a perfect matching. The first would be accepted by the old equality of leftover counts, even with every exterior bit fixed correctly.

## The local relation and its supports

Let the marked left and right sets have sizes $`p,q`$ within the original $n$ labels per shore. On a boundary word of zeros and ones require at most one selected edge incident to each marked vertex. For each marked vertex with a selected edge, its outside partner has been chosen. Require a matching of the **actual internal graph** covering exactly the other marked vertices on both shores. This is one relation on all boundary positions. In particular every allowed word has boundary Hamming weight congruent to $`p+q`$ modulo two.

Given permission bits for both values of every boundary position, group positions by their marked endpoint. Each position belongs to exactly one group. For each group $v$ compute

* $`A_v`$ for attainability of exactly one selected edge in the group, meaning $v$ is used externally,
* $`B_v`$ for attainability of zero selected edges, meaning $v$ must be covered internally for this choice.

Both can be true. These are local permissions, not predictions about other checks. Start at the count pair $`(1,0)`$ for zero and one and combine disjoint lists by Boolean convolution truncated above one. For an unmarked label in the fixed universe set $`A_v=1,B_v=0`$. It contributes no internal vertex. Multiplexing with the two guarded membership signs implements this convention. For a marked group with no positions the empty list gives $`A_v=0,B_v=1`$.

It suffices to choose equal numbers $t$ of labels on the two shores for internal matching. Each chosen label needs $`B_v`$ and each unchosen label needs $`A_v`$. All chosen labels must be matched using present internal edges. The independence of the disjoint groups establishes exact equivalence for this **local** test. A witness in the entire graph must still use the very same exterior word at every other check.

## Large residual sets

For $`t\ge 2b`$ any two such sets match perfectly. If a nonempty left subset $S$ has size at most $`t-b`$, even one row has at least $`t-b`$ available neighbors. If $`|S|>t-b`$, then $`|S|>b`$, so every right label has a neighbor in $S$. Hall's condition holds, including the tight case $`t=2b`$. The empty matching handles $`t=0`$ separately.

Compute possible internal counts on each shore by a positive table. Appending a label $v$ replaces each entry $`F_j`$ by

```math
(A_v\land F_j)\lor (B_v\land F_{j-1}),
```

with missing entries zero and only entry zero initially true. AND corresponding entries and OR over the permitted counts. There are $`O(n^2)`$ gates. For $`b=1`$ the only remaining case is $`t=1`$, where one has to test the actual edge.

## Small residual sets

For $`1\le t<2b`$, $`t\le\min(p,q)`$, take a fixed list of pairs of colorings $`f,g:[n]\to[t]`$. Every pair of $t$-subsets, one per shore, must have distinct colors on both subsets under some pair in the list. As in [Alon, Yuster and Zwick, §4](https://csaws.cs.technion.ac.il/~hadas/Seminar/Winter1011_236801/Papers/Color_coding.pdf#page=7), the point of coloring is to enforce distinctness with few states. A direct nonuniform count suffices. A uniform independent pair works for prescribed sets with probability

```math
(t!/t^t)^2\ge \exp(-2t).
```

The inequality follows by bounding the sum of logarithms from below by its integral from one to $t$. A list of $`\lceil\exp(2t)(2t\log(n+1)+1)\rceil`$ independent pairs misses some sets with probability less than one by a union bound over at most $`n^{2t}`$ pairs, using natural logarithms. Fix a covering list once. No coloring depends on input edges, domains or witness choices.

For a fixed list entry form the following wires on the left and right respectively.

```math
U_x=B_x\land\!\!\!\bigwedge_{\substack{x'\ne x\\f(x')=f(x)}}\!\! A_{x'},
\qquad V_y=B_y\land\!\!\!\bigwedge_{\substack{y'\ne y\\g(y')=g(y)}}\!\! A_{y'}.
```

These conjuncts are important. An internal edge using a color must leave **every other label of that color** able to use an exterior edge. On the two sets of $t$ colors form the matrix

```math
M_{ij}=\bigvee_{f(x)=i,\ g(y)=j}\bigl(U_x\land X_{xy}\land V_y\bigr)
```

where $X$ is the input adjacency matrix. The $B$ factors restrict both endpoints to marked vertices. Compute perfect matching on $M$ by the positive subset recurrence with $`F(\varnothing)=1`$ and, for nonempty $`S\subseteq[t]`$,

```math
F(S)=\bigvee_{j\in S}\bigl(F(S\setminus\{j\})\land M_{|S|,j}\bigr).
```

Use $`F([t])`$. The recurrence matches the first $`|S|`$ row colors onto $S$ in $`O(t2^t)`$ binary gates.

If a permitted residual matching exists, some pair of colorings separates its endpoints on both shores. Its edges witness a matching in the color matrix, with every other label in every color external. Conversely, choose a witnessing term for each edge of a perfect matching on the colors. Different used edges have distinct row and column colors, so all chosen endpoints are distinct and all unchosen labels have their external permission. Each group can now realize its required count independently. Thus no enumeration of $`n^{2t}`$ label choices or of $`t!`$ permutations is needed in the circuit.

OR over list entries and sizes, including the large and empty cases. Each entry needs only $`O(n^2+t2^t)`$ binary gates even by direct conjunctions. To test support for a particular value at a particular boundary edge, clamp its other permission to zero, keep its own permission as a conjunct, and apply this same test. Repeating over all positions and both values adds a polynomial factor. For an inactive position the support update is neutral. The resulting check and all its supports have the claimed size.

## A lower comparison on the same premise

For $`s\ge2b+2`$, leave $b$ vertices free on each shore of a block of side $s$ in side $2s$ by the same private leaves. Pair the remaining $b$ exterior pairs off the block. Only the $b$ by $b$ free submatrix varies. Every other internal edge is present. Each internal vertex misses at most $b$ neighbors and the excess over actual internal nullity is always zero. The full decision is exactly unrestricted perfect matching on those $b$ by $b$ inputs. This is a positive projection even with block labels known.

Thus any bound for this promise has to pay at least the ordinary monotone matching complexity at side $b$. This comparison does not assert an exponential lower bound in $b$. The internal nullity varies in the projection, as it may in the premise. A guarantee at a single prescribed internal nullity would need a different comparison.
