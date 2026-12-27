# Which wide signed sums can be grouped?

COUNT · [global cancellation test](middle.md) · [network structure](quotient.md) · [pentagon computation](aggregate.py) · [six-cycle test](six.py)

The [earlier reduction](https://github.com/amcnamara/research-complexity/blob/89212843e0a9841a2b66a3abf2ad777ecc45bd9f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count/supports.md#4-summing-completions-of-a-decorated-support) sums over labelled short-cycle supports $A$, their selected subsets $L$ and simple subcubic completions $G$. A coefficient is taken **after** counting votes in each $G$ with the same selection for every singleton. For an actual graph take $`L=E(G)`$. On incomplete flags one must specify the extension used for the signed transform. The two examples here are ordinary two-name rank-four sentences, with different such extensions. The only size input is unary.

## 1. A sparse test for length six

Existence of a closed six-step walk at the marked vertex by itself just tests positive degree, by backtracking. Consider instead the [LOCAL saturation test and hexagons](https://github.com/amcnamara/research-complexity/blob/e4b1879bbde007689a3bbc96130587cb27b5ab5f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-four/hexagons.md). With $`L_i`$ denoting exact distance $i$ from the mark, test

```math
 \exists x\,(L_3(x)\land\forall y\,(E(x,y)\to L_2(y))).
```

Use the valid walk tree with both incidence numbers on each step, and the selected-cycle return flags of [COUNT, Section 2](https://github.com/amcnamara/research-complexity/blob/89212843e0a9841a2b66a3abf2ad777ecc45bd9f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count/supports.md#2-representing-closed-walks). Try every nonbacktracking word $P$ of length three from the root. Reject that word if $`PQ^{-1}`$ is flagged for any word $Q$ of length at most two. For **every** one-step extension $`P e`$, require that $`P e Q^{-1}`$ be flagged for some word $Q$ of length two. A vertex wins if some word passes. At complete flags the first condition asserts exact distance three, by equality of endpoints. Each neighbour is then at least two away, so the extension condition asserts exact distance two. The test uses depth at most six.

Suppose the **support** $A$ has girth at least six and $`L\subseteq A`$. Even if the host $G$ has additional short cycles, the flags through length six are precisely free reductions to the empty walk and simple six-cycles wholly in $L$. This follows by induction from the splice rule, since the only possible selected simple cycles have length six. Here a free reduction deletes consecutive inverse steps. Thus $P$ always passes the shorter-word test. Its reverse last step has the required witness. For any other extension, the nonbacktracking four-step word cannot reduce against just two steps. A witness must be a selected hexagon through that very three-step path, continued at its far endpoint by that extension.

Consequently the surviving supports satisfy a sparse condition. An edge on no possible test of this kind is inert under toggling in $L$. In particular, when the host has minimum degree at least two and no two six-cycles of $A$ share an opposite pair, the successes are exactly roots opposite **host degree-two** vertices on selected hexagons. A degree-three endpoint would need two different hexagons sharing that path. In this case every edge of a nonzero $A$ must lie on a hexagon with a degree-two vertex. No assertion about girth of all possible supports is needed. The restriction still allows unbounded width.

## 2. The entire completion sum on one family of such supports

Use all simple cubic site graphs $H$ on $h$ sites, allowing disconnected graphs, with $h$ a positive multiple of six. Give the three incident links at each site one of the two cyclic orders. In the LOCAL notation make the three junction hexagons in that order, with indices modulo three,

```math
 (o,s_i,a_i,b_i,c_i,s_{i+1}).
```

The two corresponding link sides $`a_i b_i`$ and $`a'_j b'_j`$ are connected by the hexagon $`(a_i,b_i,z,a'_j,b'_j,w)`$ with two fresh vertices. Use $`k=2h/3`$ additional disjoint six-cycles. This defines the spanning support $A$ of size $`n=16h+6k=20h`$. One copy suffices because the extension on incomplete records is specified here.

By the [LOCAL construction](https://github.com/amcnamara/research-complexity/blob/e4b1879bbde007689a3bbc96130587cb27b5ab5f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-four/hexagons.md#overlapping-events-of-unbounded-width), applied componentwise, these are all its cycles through length six. A cycle crossing three or more links needs at least nine steps. Two crossings use the same link and force its designated sides at this length. Inside a junction the short cycles use two spokes and a four-step arc. Each degree-two vertex is on exactly one hexagon. Its opposite root is distinct for each such vertex. These pairs are $`c_i`$ opposite $`s_i`$, the two connector vertices opposite one another and the pairs on padding cycles. Each hexagon has at least one pair. The number of degree-two vertices is $`3h+3h+6k=10h`$.

Any additional edge of a simple completion consumes two degree-two vertices. Thus, with $e$ added edges, the number of successful marks at every $`L\subseteq A`$ is at most $`10h-2e`$ by Section 1. **Every strict completion contributes zero to this support's middle coefficient**, including those creating new shorter cycles. When $`G=A`$ any proper selection breaks at least one hexagon, losing a unique opposite root. Only $`L=A`$ contributes, with sign $`+1`$. This is a statement about this support in (2) of [the global test](middle.md), using the saturation sentence in place of the odd walk. It does not say that the true vote of a completed graph can only decrease.

For multiplicities, recover the centres as the vertices in three hexagons. Each junction face has a unique degree-two vertex $`c_i`$ and therefore a direction from $`s_i`$ to $`s_{i+1}`$ determined by which tip is adjacent to $`c_i`$. This recovers the cyclic order and names $`a_i,b_i`$. The connector hexagons then recover the neighbours in $H$ and have no remaining internal choice once the sites and their incident links are fixed. Conversely every isomorphism preserving the cyclic orders lifts uniquely on this part. Padding components may be permuted and each has 12 automorphisms. Writing $`C_h`$ for the number of simple cubic graphs on $`[h]`$, the aggregate contribution to this middle coefficient, over all labelled supports of the indicated form and **all** hosts and selections, is exactly

```math
 \frac{(20h)!\,2^h C_h}{h!\,12^k k!}. \qquad (12)
```

Indeed the sum of reciprocal automorphism orders of the ordered site graphs is $`2^h C_h/h!`$ by labelling the sites. Any additional port numberings are averaged as in COUNT. The power of two counts actual cyclic orders. Section 3 also computes $`C_h`$. Formula (12) includes the support only once even if multiple label permutations give the same edges. This is a subfamily sum, with cancellations outside the family left open.

## 3. Costed regrouping of the odd-walk terms

Return to the closed five-walk of [the global test](middle.md). Take **all** simple cubic site graphs $H$ on $t$ sites with the paired triple pentagons of [the quotient lemma](quotient.md). The sites can be disconnected, with no width or prime condition. The resulting support on $7t$ vertices is already cubic. Its polynomial (6) depends on the network and is independent of the arm bijections. Assign to each site three distinct slots. A bit on a slot means omission of that site's face on the corresponding link. For a bit vector of weight $j$ use the site factor $`(-1)^j z^{4-R(j)}`$, where $`R(j)=\binom j2+\mathbf1_{j=3}`$. A matched pair of slots with bits $`a,b`$ contributes $`z^{2-2ab}`$. These products mark the covered sites' centres, arms and seam vertices exactly once.

Here is a polynomial algorithm to sum over all the simple site graphs with these factors. Fix labelled sites and add them one at a time. Sum over their eight bit vectors. At each site choose one of the following decorations.

* Keep three single objects.
* Mark a specified pair as a loop. Multiply by minus its pair factor and keep only the remaining single object.
* Put a specified pair in one bundle and keep the remaining single, or put all three in a bundle.

An object type lists its bits in sorted order. Lengths one, two and three give $`2+3+4=9`$ types. Track their populations and accumulated degree in $z$. Objects remain distinguishable. To pair two objects, require equal length $j$ and sum over **all** bijections, including permutations of repeated bits. Each bijection has the product of its pair factors with multiplier $`1,-1,2`$ at lengths one, two, three respectively. Single objects may be paired even at the same site. A site has at most one bundle.

For a fixed port matching every optional loop mark cancels that loop. Two parallel edges have factor $`1-1`$ and three have factor $`1-3+2`$. No two different defects compete at a site of degree three. The pair factors do not depend on the marks. Hence exactly the simple matchings survive with weight one. For type populations $m$ take one fixed object of any type $i$ present. Sum over mate types $j$ with positive availability, multiplying by $`m_j-\mathbf1_{i=j}`$ and the pair weight polynomial, then recurse on $`m-e_i-e_j`$. The empty population contributes one. This is the [COUNT pairing calculation](https://github.com/amcnamara/research-complexity/blob/89212843e0a9841a2b66a3abf2ad777ecc45bd9f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count/supports.md#4-summing-completions-of-a-decorated-support) with the seam powers retained.

Let $`B_t`$ be this raw result divided by $`6^t`$ for the port bijections at the labelled sites. Its constant coefficient is $`C_t`$, since only omission of every face leaves zero coverage and $3t$ is even for a cubic graph. The entire labelled support polynomial is

```math
 A_t(z)=\frac{(7t)!\,2^{3t/2}}{t!}B_t(z) \qquad (t\text{ even}). \qquad (13)
```

Use zero for odd $t$ and one for $`t=0`$. The arm bijections are independent and the decorated site graph is recovered canonically. Thus (13) follows again by labelling. If connected polynomials are needed, subtract choices with a proper first component. For $`a\lt t`$ sites in that component, multiply its connected value by $`\binom{7t-1}{7a-1}A_{t-a}(z)`$ to choose the labels containing the least one. This gives a triangular recursion. To use such a component in a larger support it multiplies the remaining graph polynomial on the other labels because no free edge touches it.

For sites through $t$, each population is at most $3t$, all exponents at most $7t$ for a completed term, and there are a constant number of transitions per population. At most $`O((t+1)^{11})`$ integer operations suffice, including the site index and a degree index. One can combine the two polynomials for each last population by naive quadratic convolution within this bound. Connected extraction has lower degree. The absolute sum is bounded by constant choices per site times matchings of at most $3t$ distinguishable objects, constant factors per pair, and at most $`(7t)!`$ graph labellings. Connected extraction can also be bounded by expanding over ordered component partitions with the same factorial scale. All entries and intermediate factorials have $`O((t+1)\log(t+2))`$ bits. Schoolbook arithmetic gives polynomial unary bit cost, for instance $`O((t+1)^{13}\log^2(t+2))`$. Formula (12) has the same cost bound with $h$ in place of $t$.

These algorithms sum the unrestricted network families, including wide members. They do not impose a separate treewidth filter within the families. In particular (13) does not compute the error in (1) of [the global test](middle.md) over arbitrary supports.

## Finite controls

Run `python3 -B aggregate.py` and `python3 -B six.py` here. The second checks the exact source digests of the referenced COUNT and LOCAL scripts before reuse.

* On two, four and six sites the nine-population calculation agreed coefficientwise with direct face-subset enumeration. At four sites there is one complete site graph. At six the complements are two triangles or a six-cycle, giving 10 complete bipartite graphs and 60 triangular prisms. The resulting middle coefficients of $`B_t`$ are respectively zero, 36 and $`-173880`$. After labelling, (13) reached 188 bits at six sites. This tests the coefficient including its sign.
* On the six-site complete bipartite example of (12), the script recovered the site orders from 31 hexagons and tested complete and partial port flags in the original graph and two strict completions. One completion includes a new triangle. Three complete and nine partial comparisons passed. The summed mass in (12) has 645 bits in this case. The unbounded calculations are hand proofs.
