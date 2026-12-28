# The six-step terms change the unrestricted middle coefficient

COUNT · candidate proof with two finite enumerations · [five-step algorithm](count.md) · [sparse supports](sparse.md)

On simple undirected graphs on $`[n]`$ of maximum degree three, mark each vertex in turn by $F$. Write $`L_i`$ for exact distance $i$ from the mark. Use the ordinary two-variable sentence

```math
 \theta =
 \exists x\,(F(x)\land\neg\exists y\,E(x,y))
 \quad\lor\quad
 \exists x\,(L_3(x)\land\forall y\,(E(x,y)\to L_2(y))).
```

The second disjunct is [LOCAL's test](https://github.com/amcnamara/research-complexity/blob/e4b1879bbde007689a3bbc96130587cb27b5ab5f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-four/hexagons.md). The first adds isolated marks. Starting with $F$, expand the closed ball by one adjacent step using the other name, retaining the old ball by disjunction. Subtract the preceding ball to obtain $`L_i`$ at rank $i$. Shadowing names inside these unary tests gives quantifier rank four for $`\theta`$.

Let $`b(G)`$ be the number of successful marks. Define $`P_n(z)=\sum_G z^{b(G)}`$, with one term per labelled graph. Define $`P_n^5`$ by the specific truncation below of its signed port expansion. Then

```math
 [z^{n/2}](P_n-P_n^5) \equiv -1 \pmod {11}
 \quad\text{for every } n=2\cdot 11^j+8,\quad j\ge 1. \qquad (18)
```

This sums over **all** supports, hosts and label multiplicities with no structural filter. Thus the entire discarded sum cannot cancel at the middle. The spectrum itself is elementary. On $2m$ labels with $`m\ge2`$, take $m$ isolates and express $m$ as a sum of twos and threes, using independent edges and triangles on the remaining labels. Exactly the isolates win. Neither graph on two labels is balanced and odd sizes cannot balance. The sprint rejects order zero by convention.

## Precise signed truncation

Use [the port expansion (16)](count.md#1-signed-tests-indexed-by-rooted-words) through length **six**. Tags are rooted directed cyclically reduced closed port words. If a length-one or length-two tag is selected in $L$, give weight zero. Otherwise use $z$ to the number of roots passing this test.

1. Accept isolated marks. At a live root $r$ try each nonbacktracking length-three word $P$ from $r$. Reject that candidate if $`PQ^{-1}`$ reports return for any word $Q$ of length at most two from $r$.
2. For each one-edge continuation $Pe$, require a length-two word $Q$ from $r$ with $`PeQ^{-1}`$ reporting return. If some candidate passes, accept the mark.

Use the port validity and free and cyclic reductions of [Section 1](count.md#1-signed-tests-indexed-by-rooted-words), reading only the resulting tag in $L$ when a nonempty cyclic test remains. At full selection this is [the exact distance test](aggregate.md#1-a-sparse-test-for-length-six), because equality of endpoints is tested by composing with a partial inverse. A neighbour of a point at distance three cannot be closer than two.

**Delete every summand with any length-six tag in the activated set $S$.** For each fixed pairing, the retained sum of (16) is the same inversion over $`\Omega_{\le5}`$, hence evaluates exactly at $`L=\Omega_{\le5}`$. Lengths one and two still reject all nonsimple pairings. On simple graphs denote the resulting vote count by $`b_5(G)`$. It is independent of port numbers, as shown next. Applying the usual orientation and port divisors gives $`P_n^5=\sum_G z^{b_5(G)}`$. This polynomial is computable by [the five-step algorithm](count.md#4-actual-summation-and-bit-complexity). Its only change is the bounded calculation at each root on the tree of walks, using false for a remaining length-six cyclic test and reading all shorter tags at the appropriate visited vertices. There is no need to decide whether an unselected six-step word actually closes.

## The retained rule

At a live root write $`A,B,C`$ for distance layers one, two and three. All shorter comparisons in step 1 are exact. Thus $`P=(r,a,v,x)`$ reaches $`x\in C`$. Step 2 cannot invent a return by suppressing tags. For a passing candidate, every neighbour $y$ of $x$ is in $B$. For any comparison giving an actual return, the closed walk is

```math
 (r,a,v,x,y,d,r),\qquad a,d\in A,\quad v,y\in B.
```

By the layer constraints an inverse pair occurs exactly if $`v=y`$ or $`a=d`$, including across the cut at $r$. The suppressed test accepts exactly such comparisons, since a cancellation leaves length at most four and a cyclically reduced length-six test always fails. When $`v=y`$ one can use $`d=a`$ as well. Consequently a live root wins under the retained rule exactly if

```math
 \exists x\in C\ \exists a\in A\qquad N(x)\subseteq B\cap N(a). \qquad (19)
```

For sufficiency use any $`v\in N(x)`$ in $P$. At full flags the condition is just $`N(x)\subseteq B`$ for some $`x\in C`$. Both vote counts are componentwise additive and $`b_5\le b`$. A changed vote requires a comparison with $`v\ne y`$ and $`a\ne d`$, hence a **simple** hexagon by the layer constraints. Still a graph can either gain or lose balance when six-step tags are restored.

## Exact finite comparison

Write $`D_n=[z^{n/2}](P_n-P_n^5)`$ for even $n$. Count gain and loss separately. In [difference.py](difference.py) start with one fixed hexagon on six named labels. Take every subset of extra edges in increasing order, skipping any edge exceeding the degree bound. At order six the 32 completions produce no change in balance. At order eight the 2,476 completions give these nonzero bins, indexed by the number $c$ of unoriented simple hexagons including the initial one.

| $c$ | Gain | Loss |
|---:|---:|---:|
| 1 | 93 | 24 |
| 2 | 102 | 72 |
| 4 | 102 | 16 |
| 7 | 42 | 0 |

The cycle recursion starts at the least label and accepts only the direction whose second label is smaller than its last. There are $`8!/(12\cdot 2!)=1680`$ choices of the initial hexagon, all with the same table. Each graph with $c$ hexagons occurs exactly $c$ times across these choices, and every changed graph occurs. Hence weight the row by $`1680/c`$. The resulting gains total 294,840 and losses 107,520, giving $`D_8=187320`$.

For a separate enumeration [direct.py](direct.py) grows **all** labelled graphs from the empty graph, adding the next label with each admissible set of neighbours. Merge isomorphic states by canonical labelling, carrying the entire label count of the parent once for each such choice from its representative. This is valid because choices transport bijectively under isomorphism and deletion of the largest label is unique. Ordered partition refinement uses multisets of neighbour cell indices. Individualize in a deterministically selected cell, take the minimum final adjacency encoding and skip branches only for exact twin transpositions within that cell. Isomorphic inputs thus have equal codes and equal codes display an isomorphism. This check uses actual walks and cyclic cancellations for the votes, comparing with (19) at every root.

At eight labels there are 424 classes and 5,651,384 graphs. The two methods agree on gains and losses. The direct count adds 951,230 balanced under both rules and 4,297,794 under neither. In particular the **full** middle is 1,246,070 and the **retained** middle is 1,058,750. Run `python3 -B difference.py` and `python3 -B direct.py` here. The finite counts are computational premises.

## Lifting the discrepancy

Use $2k$ disjoint blocks of eleven labels and eight fixed labels. Rotate each block independently by its own eleven-cycle. The group has order a power of eleven, so in either polynomial each orbit of size greater than one vanishes modulo eleven by relabelling invariance. In a fixed graph there are no edges from a block to any outside label. A single such edge under the rotation fixing the outside label would force eleven neighbours. Within a block every nonempty edge orbit gives a step cycle of length eleven, with five possible undirected steps. Degree at most three allows at most one orbit.

A block of isolates gives eleven successes, a cycle gives none under either rule, and the eight fixed labels are unrestricted. Indeed on the long cycle each point at distance three has a neighbour at distance four. For $`T=P`$ or $`P^5`$, additivity gives the coefficientwise congruence

```math
 T_{22k+8}(z)\equiv (z^{11}+5)^{2k}T_8(z)\pmod {11}.
```

Take $`k=11^{j-1}`$. Iterating the binomial identity in characteristic eleven makes the factor $`(z^{11^j}+5)^2`$. Since $`11^j\gt8`$, only its middle term can contribute to exponent $`11^j+4`$. Therefore $`D_{2\cdot11^j+8}\equiv 10D_8\equiv-1\pmod {11}`$, proving (18).

This refutes a specific global cancellation conjecture for an ordinary rank-four vote. It leaves open different signed extensions, a reorganization of the six-step sum, or algorithms using other data. In particular the congruence is no time lower bound.
