# Statements for independent review

Treat the conclusions separately. The model is a finite acyclic graph of real affine operations and binary maxima with biases, arbitrary signed reuse, skips and fan-out. The graph computes one exact polytope support on all real prices. Count each physical maximum once. A comparison is the difference of its two slots in a fixed orientation. At a strict comparison use its winning slot. At a tie choose any convex combination of the slots, once for that physical label and shared across all uses. Influence of a label is the output coefficient of a unit perturbation injected just after that maximum in this formal linearization. A terminal below means a named label with negative influence, not necessarily the last label of the graph. Paths use structural dependencies and may include intermediate labels.

A wall of an edge is the relatively open set of prices exposing exactly that edge. A comparison reverses there in a specified neighborhood if it has opposite strict signs at two prices in that part of the wall. Different labels may use different price pairs.

## A. Correlation paths

Let $p(x)$ list the singles and distinct unordered pair products of $n$ bits, $`C_n`$ their convex hull, $`D_i=i(i+1)/2`$. Fix two distinct words. Permute and complement bits so they are $(1,0,a),(0,1,c)$, first XORing all other bits with the differing bit if they differ in only one position. Write the recoded bits as $(s,u,z)$. Take the price with score

```math
 -su-s\,d_H(z,a)-u\,d_H(z,c).
```

Here $`d_H`$ is Hamming distance. Pull prices back to the original coordinates, dropping constants. Let $W$ be the hyperplane of equal endpoint scores. For $`0\le j\lt n-2`$ and a prescribed assignment of the first $j$ base bits, fix a center by adding a sufficiently small positive multiple of the following score. On the base $s=u=0$ it is minus Hamming distance to that assignment on the fixed bits. Extend to the entire display by taking the same linear-affine expression in $z$ and adding multiples of $s,u$ making both endpoint scores zero. Thus exactly those base extensions and both endpoints tie at the center.

Let $`G\ge1`$ be the number of maxima and $`\ell=\lceil\log_2((n+1)(2G+1))\rceil`$. Suppose $`L\ge1`$ is integral and $`(3/2)^{n-2-j-L\ell}\gt2(G+1)`$. In every neighborhood of the center, is there a probe in $W$ uniquely exposing a base vertex extending that assignment such that, under **every** compatible resolution, some negative terminal is preceded on a path by at least $L$ distinct comparisons reversing on the specified edge wall in the neighborhood? Require the named labels including the terminal to tie at the center. Require the path conclusion throughout an open neighborhood of the probe on both sides of $W$. Paths and terminals may depend on the resolution.

## B. Correlation rank

For a formal comparison row write each earlier maximum as its second slot plus a new formal hinge symbol. Collect affine expressions in the raw prices and all earlier symbols, omit the constant and pad by zeros. Allow a proposed subspace $V$ of these rows. Use the same geometric setup as A. Let $`H\ge0,d\ge1`$ be integers, and set

```math
 N=n-2-j-H\ell,\quad t=d\ell+\lceil\log_{3/2}(2G+3)\rceil,\quad
 M(t)=256t\lceil\log_2(8t)\rceil.
```

Assume $`N\ge t`$ and $`\dim V\le D_N-N-16NM(t)`$. Does the path conclusion hold with $H+d$ named reversing ancestors, requiring the row of the $(H+1)$-st to lie outside $V$? The probe may depend on $V$. The bound on $L$ in A is replaced by these hypotheses.

## C. Reuse at minimum size

Assume polynomial-size exact signed graphs for ordinary matching support of complete graphs. Is there a family of integral polytope supports in $D$ real prices with polynomial bit length of coordinates, minimum size $`\Theta(D)`$ and the following property?

Fix a single edge and $`2^{\Theta(D)}`$ pairwise disjoint faces with different affine spans, each forming an exposed join with that edge. In every minimum graph, for each face choose a center exposing that join. In every neighborhood of the center there must be a probe uniquely exposing a vertex of the face where every compatible mask gives a negative terminal preceded on a path by $`h=\Theta(\sqrt{D/\log D})`$ distinct proper ancestors reversing on that same edge wall in the neighborhood. All named labels must tie at the center and all but at most two must tie at **every** chosen center. The probe can be taken on either side of the endpoint equality hyperplane. After any choice of one mask and one such ordered witness per probe, exponentially many faces must share the same ordered tuple of ancestors and terminal. The repeated tuple can depend on the choices.

## D. Separation at equality

For any nonempty polytope $P$ and full-dimensional $K$ in $r$ coordinates with minimum graph size exactly $r$, must every minimum graph for $`h_P(x)+h_K(y)`$ split into two independent minimum blocks after affine collection in the hinge coordinates of B? Require all cross comparison coefficients zero, all influences in the second block nonnegative, and the complete family of compatible first-block influences at fixed $x$ independent of $y$.
