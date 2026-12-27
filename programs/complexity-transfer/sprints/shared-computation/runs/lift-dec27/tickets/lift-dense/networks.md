# A matrix condition that suffices to avoid the girth factor

Use the [full zero-error model](subspace.md) with arbitrary affine differences. All vector spaces below are binary. Consider a simple subcubic bipartite graph with $m$ edges and girth at least $g$, $`g\ge 3`$. Write $A$ for its biadjacency matrix and $`\nu`$ for its maximum matching size. Put

```math
b=\nu-\mathrm{rank}_2 A.
```

This number is nonnegative by the determinant expansion of an invertible submatrix. A family with $`b=\omega(m/g)`$ would give **counterexamples** to a uniform physical lower bound $`N=\Omega_\rho(ng)`$, even on expanding sources and for every fixed $`M\ge 3`$. More precisely, for every instance with $`b\gt0`$, every simple connected cubic source with $n$ edges has a reduction to a simple cubic host of girth at least $g$ with

```math
N=O_M\left(m\left(1+\frac{n+2^g}{b}\right)\right).
\qquad (1)
```

One can choose $n$ arbitrarily large compared with $m$ and $`2^g`$. The conclusion would follow using, for example, the [expanding cubic sources at bc2b95e71](https://github.com/amcnamara/research-complexity/blob/bc2b95e7119189ad007626894671eda163fd2f95/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-literal/sharp.md#sources-meeting-all-the-graph-hypotheses). Hence proving the proposed unrestricted lower bound would in particular prove

```math
\nu-\mathrm{rank}_2 A=O(m/g)
\qquad (2)
```

for **every** such graph. We give an equivalence with a network condition, followed by the implication (1) for reductions. Neither the existence of the required matrix family nor a converse from arbitrary Index reductions is assumed.

## Conserved products

On each edge $h$ of a simple graph of maximum degree three, place a tensor $`p_h\otimes q_h`$ in a common pair of vector spaces. Require its incident sum to be zero at every vertex. A set of marked edges qualifies if both the $p$ vectors on it and the $q$ vectors on it are separately linearly independent. Their coordinates need not be tied to vertices. This is a system of linear identities after one factor is fixed. It has no order of execution.

**Matrix to network.** There is a subgraph carrying such an assignment with at least $b$ marked edges. Start by restricting to the rows and columns of a maximum matching, ordering them to put that matching on the diagonal. This square restriction has deficiency at least $b$ since rank cannot increase. We prove by induction that a square matrix $D$ of order $s$ with ones on the diagonal and rank $r$ yields $`s-r`$ marks. The empty case is immediate.

Label row $i$ by $`p_i`$, the functional of reading position $i$ on $`\ker D^{\mathsf T}`$, and column $j$ by $`q_j`$, the analogous functional on $`\ker D`$. The tensors $`p_i\otimes q_j`$ on entries equal to one have zero incident sum on each side by the two kernel equations. If some $`s-r`$ indices are independent in both lists, mark these diagonal edges and we are done.

Otherwise the [matroid intersection theorem, Theorem 6.1](https://math.mit.edu/~goemans/18453S17/matroid-intersect-notes.pdf#page=4) applied to the two vector matroids on diagonal positions gives a partition into nonempty $S,T$ with

```math
\dim\langle p_i:i\in S\rangle+\dim\langle q_j:j\in T\rangle\lt s-r.
```

The first dimension equals $`|S|+\mathrm{rank}_2 D_{T,*}-r`$ by subtracting the dimension of left-kernel vectors supported on $T$. The second is $`|T|+\mathrm{rank}_2 D_{*,S}-r`$. Hence

```math
\mathrm{rank}_2 D_{S,S}+\mathrm{rank}_2 D_{T,T}
\le \mathrm{rank}_2 D_{*,S}+\mathrm{rank}_2 D_{T,*}\lt r.
```

Delete the off-diagonal blocks and apply induction to both diagonal blocks. Use direct sums on both factors so the marks across blocks are still independent. Their total even exceeds $`s-r`$. This splitting is necessary in the argument since independent coordinates for one kernel need not be independent for the other.

**Network to matrix.** A conserving assignment with $b$ qualifying marks on a subcubic graph of girth at least $g$ and $m$ edges gives a subcubic bipartite graph of girth at least $g$ with at most $`2m`$ edges and matching size minus rank at least $b$.

Discard edges with zero tensor and isolated vertices. At every surviving vertex all incident first factors are equal or all incident second factors are equal. Indeed a degree-two vertex has equal nonzero tensors, with unique factors over the binary field. For three, if two first factors are independent then their second factors must coincide or the tensor sum of the pair would have rank two. The third then has that same second factor. Choose either valid type where both apply. Subdivide each edge with ends of like type once by a vertex of the opposite type, copying the tensor along both halves. For an original mark retain just one marked half. This yields a bipartite graph without shortening any cycle. Marks form a matching, since two at a vertex would share a factor.

Let $A$ be the new biadjacency matrix with first-factor vertices as rows. The common first factors give left-kernel vectors coordinate by coordinate, and the common second factors give right-kernel vectors. Indeed each incident sum factors with one common nonzero factor. Independence on the marked edges means that the left kernel projects onto the full marked row space and the right kernel onto the full marked column space. In particular each marked row is a linear combination of unmarked rows, and similarly for columns. Deleting all marked rows and columns preserves rank, as the row combinations also hold after restricting columns. In the remaining matrix take a matching of size at least the rank, using a nonsingular minor. Adjoin the $b$ marked pairs in the original matrix to obtain the claim.

As a consequence (2) is equivalent up to constants to the corresponding bound on the maximum number of independent marks in **any** subcubic network of conserved products. The rank in (2) is that of the rectangular biadjacency matrix, half the rank of the full symmetric adjacency matrix.

## Opening the marked edges

By separate linear maps on the two factors we may prescribe any pair of functions $`f_i(x),a_i(Y)`$ at each mark $i$, where the first is binary and the second is affine. Extend the prescription linearly from the independent lists to the entire spaces, taking zero on extra basis vectors. Evaluate their tensor product by ordinary multiplication on each input pair. Every edge bit is now a product of a row flag and an affine Bob function. This is a legal host edge with slots zero and that function. At each vertex the sum is identically zero. Removing a marked edge leaves one missing contribution $`f_i(x)a_i(Y)`$ at each of its two endpoints.

Use the [cubic tuple router at bc2b95e71](https://github.com/amcnamara/research-complexity/blob/bc2b95e7119189ad007626894671eda163fd2f95/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-literal/sharp.md#a-cubic-router-for-any-source), before subdivision and completion. It has $`R=O_M(n)`$ edges, each carrying exactly such a product. For clarity, a public charge adjustment and one splitting vertex move the sole source charge to a degree-two vertex. Each vertex has a copy for each tuple of its incident addresses. A tree for each incidence and address groups the tuples selecting that address, with one link between paired roots. The two selected paths and link carry the addressed cell with a fixed public flip. A further tree distributes the one charge to the chosen tuple of the splitting vertex. Its edge values are flags times one. All other values are zero. Only chosen original tuples can fail and they give precisely the original defects. The cited construction supplies simplicity, cubicity and the decoder. We use the individual edge products, since a sum of products need not fit on one binary edge.

Take the disjoint union of the isolated router vertices and

```math
\left\lceil (R+12\cdot 2^g)/b\right\rceil
```

copies of the conserving subgraph obtained above. Before assigning the router products, remove network edges with zero tensor and isolated network vertices. No marks are lost. Each remaining network vertex has degree at least two by conservation. For a router edge $uv$ pick a still intact mark $ac$ whose endpoints are outside both current balls of radius $g$ around $u$ and $v$. These balls contain fewer than $`6\cdot2^g`$ vertices together by maximum degree three, and marks are disjoint. Remove $ac$ and add $ua,vc$. Restore the missing product on both new edges, taking the product of the router edge. The choices of all products can be made at the end. Unused marks are prescribed zero and stay in place.

Initially the girth is at least $g$. A short new cycle using one new edge contradicts the ball test. One using both would require old paths joining $a$ to $c$ and $u$ to $v$, or $a$ to $v$ and $c$ to $u$. After deletion every remaining $a$ to $c$ path has length at least $`g-1`$ because the mark was intact until this step. The crossed pairing is long by the ball test. This proves the induction and simplicity. All router vertices finish with their original incident products and charges. Every network vertex has zero charge and even incident sum. It may receive any decoder label.

## Cubic completion

Discard components without router vertices. The remainder is connected. To see this, prescribe one used mark the product one and every other mark zero in the original disjoint network. The selected edges are an even subgraph. Hence the chosen mark lies on a cycle avoiding every other mark. Its endpoints remain connected in the network with all used marks removed. This holds for each used mark and the router is connected.

All vertices have degree two or three. Subdivide one edge by $`24\cdot2^g`$ or $`24\cdot2^g+1`$ new vertices so the degree-two count is even. Copy its selector and both slots through the entire path. All new vertices carry charge zero and their two path values are equal.

Complete by a zero matching among these degree-two vertices using the [switching step at bc2b95e71](https://github.com/amcnamara/research-complexity/blob/bc2b95e7119189ad007626894671eda163fd2f95/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-literal/sharp.md#completion-at-a-prescribed-girth). Join available pairs at distance at least $g$ until none qualify. If $u,v$ remain, all unmatched vertices lie in the radius-$`g-1`$ ball about $u$. More than $`6\cdot2^g`$ matching edges have been added, so one has both endpoints outside the two such balls around $u,v$. Delete it and reconnect to $u,v$, one endpoint each. The same two-path argument preserves girth. This step only changes zero edges and increases the number matched. The graph remains connected since the matching is auxiliary. The resulting simple cubic host has the required odd sum of public charges. Any other prescribed odd vector on this connected graph is obtained by fixed flips of both slots along paths pairing the charge differences.

Completion costs $`O(2^g)`$ plus a constant times the pre-completion size. Since $`m\ge b`$ this proves (1). Even when the actual girth exceeds $g$, a family beating the cost relative to $g$ beats it relative to actual girth as well.

## Consequence for regular graphs

In fact (2) would imply that for **every** finite simple $d$-regular graph $G$ with $`d\ge2`$ and girth $g$,

```math
\dim_{\mathbb F_2}\ker \mathrm{Adj}(G)=O(d|V(G)|/g). \qquad (3)
```

Take the bipartite double cover. Its biadjacency is $`\mathrm{Adj}(G)`$, and regularity gives a perfect matching by Hall's theorem. A simple cycle projects to a closed nonbacktracking walk and hence has length at least $g$.

One may split an arbitrary row with $l$ ones into $l$ copies holding one original entry each, inserting $`l-1`$ new columns joining consecutive copies in a path. This adds exactly $`l-1`$ to rank. The new columns span the even subspace of the copies and the quotient restores the old row. The matching extends by matching all copies except the one using the original matched edge along the path to the new columns. Apply the transposed step to each original column. Degree is now at most three and the number of edges is at most five times the original count. All cycles still have length at least $g$, since contracting disjoint trees sends each cycle to a nonempty closed trail of distinct original edges. The square matching deficit is unchanged, proving the implication.

Thus an unrestricted physical bound would answer the characteristic-two case of [Mészáros, thesis, Question 1.3](https://www.etd.ceu.edu/2021/meszaros_andras.pdf#page=11) with an explicit rate. The converse assumption of convergence alone allows a normalized kernel dimension much larger than $`1/g`$. [Yoshida, Theorem 1.1 and Section 10](https://hexagonmath.org/pdf/2611.01037v1#page=14) separates normalized binary ranks at equal local limits on subcubic bipartite graphs. That construction leaves the regular-tree limit open. Its elementary degree reduction in Section 1.1 is related to the splitting above.

## Comparison and checks

The idea of using local orthogonality and deleting independent edges has a close precedent in [Braverman and He, nondeterministic construction and equation (1)](https://arxiv.org/pdf/2610.10108#page=7). They use quartic evaluations over $`\mathbb F_9`$ on a finite projective incidence graph of degree ten. There the same space can supply both lists. Our trivalent binary setting permits different spaces at the two ends. The matching deficit argument gives a way of extracting the two independent lists, possibly after deleting blocks. The transfer uses exact separate functions of the original inputs, with no guessed symbols.

A one-use scalar binary linear communication network also supplies conserved products after adjoining demand edges. In a fixed acyclic schedule use as first factor the linear form sent on each wire, and as second factor the vector of contributions to all outputs obtained by propagating the wire backwards through the computation in the transposed system. At each vertex substituting the local linear map gives the same sum of products on the incoming and outgoing sides. Use an input port with a unit first factor and an output port with a unit second factor per session. Exact delivery of the identity makes the other factors the corresponding unit vectors too. Joining these ports closes the identities. To invoke the network condition directly one needs both degree at most three and large girth **including** these added edges.

The [binary specialization of the scalar tensor construction, Lemma VI.1 and Proposition VI.2](https://arxiv.org/pdf/2610.09367#page=12) gives a distance advantage. Its attachment graph protects own-pair distances, but inner copies retain all their edges, including cycles. Repeated tensoring from a fixed cyclic seed retains a seed cycle. The later uniform subdivision in Theorem VII.2 increases physical length per session by the same factor as girth. Thus that construction by itself does not supply $`m=o(bg)`$. We use no conjecture equating coding and routing rates.

[networks.py](networks.py) tests every subcubic diagonal-one square binary matrix through order five. The 69,329 inputs give 2,124 recursive splits and 71,453 direct cases counting subproblems. It also wires all six edges of a four-vertex complete graph through copies of the Fano incidence graph of girth six, using up to two distinct marks of the same copy. It checks incidence identities on the full tensor coordinates and checks cubicity and girth on 102 vertices including unused copies. This exercises the attachment independently of any particular source functions. Neither finite check gives an asymptotic example. The derivations in this file are hand proofs.

```sh
python3 -B programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-dense/networks.py
```
