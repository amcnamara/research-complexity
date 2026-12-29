# Propagating independent relations without receiving their bases

**PRIOR · compare · candidate.** For the [short-path supplier](https://github.com/amcnamara/research-complexity/blob/487445313c539bb2e769e060594e1c6f533e2ac6/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-reference-unions/paths.md#a-supplier-on-the-fixed-host) one can charge a rank on each propagated interface, even if the number of deficient sites and the number of incident edges are linear. An additional rank counts the equations needed to match exterior labels. We give a positive implementation with a checkable sufficient condition for that additional rank. None of the changing subspaces, offsets or pivot positions is given to the circuit.

## Model and local tables

Use [the fixed installation](https://github.com/amcnamara/research-complexity/blob/487445313c539bb2e769e060594e1c6f533e2ac6/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-reference-unions/regions.md#fixed-installation). At length $`P=16v`$ keep the ordered split graph, labelled matching, split trees, requests, constants and charge one only at the first core vertex. Accept all supersets $U$ of a coherent edge-address row and reject all subsets $V$ of common two-entry edge tables meeting the prescribed local parities. Charge physical binary AND and OR and unary NOT once each including input complements and shared producers. Wires, raw ports, constants, fan-out and depth are free. Circuits are nonuniform and exact. Put $`\ell=\log_2P`$, $`L=\log_2\ell`$.

In the direct cube $Q$ take $w$ weights $`a,\ldots,T=a+w-1`$ with the fixed linear margins in [the supplier definition](https://github.com/amcnamara/research-complexity/blob/487445313c539bb2e769e060594e1c6f533e2ac6/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-reference-unions/paths.md#a-supplier-on-the-fixed-host). The positives of interest contain a binary logical row whose one-edges are vertex-disjoint paths of at most two edges. Take **every** extension reaching the band. The required failures include $`V\cap Q\cap Z`$ there for $`Z=\{F_-=0,F_+=1\}`$ of [the reviewed pair](https://github.com/amcnamara/research-complexity/blob/487445313c539bb2e769e060594e1c6f533e2ac6/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md).

Keep a fixed subset of the binary tuple positions at each socket, possibly all. Require all fixed ones of the direct installation. Take the binary affine hull of the enabled retained tuples at each socket. Group the sockets into arbitrary fixed cells of bounded size. Inside each cell impose equality on internal wires and project onto the external incidences. Write the resulting affine lists as $`A_i`$, one per cell. Require them all nonempty. All calculations are over the binary field. A compatible choice from these lists gives a global solution in local affine hulls. The odd coefficients then agree on both edge-label marginals. By the direct test this is a successful subword and excludes every physical negative. The implementation uses only an AND of the pins and positive tables of constant size per cell. In particular a membership bit is the OR over subsets of present tuples sufficient for that membership. Grouping is done after taking local hulls.

Write $`D_i`$ for the direction of $`A_i`$, $`d_i=\dim D_i`$ and $E$ for the edges between cells. For $`z\in\mathbb F_2^E`$ use its incident bits $`z_i`$. The map

```math
 B_S z=(z_i|_{D_i})_{i\in S}
```

takes dot products, so its values are linear functionals. Write $B$ for all cells. Choose any $`a_i\in A_i`$ to define $`c(z)=\sum_i z_i\cdot a_i`$. Incompatibility is equivalent to

```math
 B z=0,\qquad c(z)=1 .                                      \qquad (1)
```

Indeed apply a functional separating zero from the affine image of the product of the lists under edge disagreement. Conversely, on compatible choices all contributions cancel. Only on the kernel is the total independent of the representatives. See [the earlier dual test](https://github.com/amcnamara/research-complexity/blob/2a8449289b75210fed3c4bc043f78a4fbd3b31ed/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-unsound-joins/recovery.md#what-each-check-tries-to-refute).

## Charged dimensions

Fix a subspace $`H\le\mathbb F_2^E`$ and a rooted full binary tree of the cells, one leaf per cell. The subspace and tree can be different in different parallel branches. No layout of the enabled tuples is an input.

For a node with descendant cells $S$, let $`H[S]`$ consist of the words of $H$ supported on edges **both** of whose ends lie in $S$. Use the state map

```math
 \phi_S:H\longrightarrow H/(H[S]+H[\bar S]).
```

This is the ordinary cut state of the code of duplicated edge bits. Choose coordinates once and for all, with at most $`|E|`$ digits. Define

```math
 r_S=\dim \phi_S(H\cap\ker B_S),\quad
 r_*=\max_S r_S,\qquad
 s_*=\dim B(\mathbb F_2^E)-\dim B(H).                         \qquad (2)
```

The first parameter is the dimension of the **surviving** state after enforcing all homogeneous constraints inside the node. With $`H=\mathbb F_2^E`$, the states are just slopes on crossing edges. On a feasible input their space is the annihilator of the direction of the projected primal boundary relation. In fact any partial slope constant on each local list sums to a constant on that projection. In reverse, a linear function constant on it vanishes on all local variations satisfying internal edge agreement. It therefore factors on the product of local directions through the internal disagreement map, by extending from the image. Its coefficients on internal edges provide the missing slopes. Thus in this case $`r_S`$ counts independent simultaneous boundary restrictions.

The second parameter counts the independent **exterior** equations after arbitrary correction in $H$. The total parity costs at most one more bit. For a band test one needs an upper bound on $`s_*`$ on every incompatible input passing the preliminary checks. A bound on successful inputs alone would be insufficient.

### Positive circuit

Fix integer budgets $`0\le r\le\lfloor\ell\rfloor`$ and $`0\le s=O(\ell)`$. There is a zero-NOT circuit of size

```math
 O(P^6 2^{2r+s})                                             \qquad (3)
```

rejecting all physical negatives in the band and accepting compatible choices with pins and nonempty lists whenever $`r_*\le r`$ and the following sufficient conditions hold. Write $`p=\dim H`$ and $x$ for the actual raw input.

```math
 \ker B\cap H=0,\qquad
 |x|-\sum_i d_i\ge T-p-s .                                  \qquad (4)
```

The first condition will itself be tested conservatively. When $`H=\mathbb F_2^E`$, omit **both** conditions, set $s=0$ and improve the price to $`O(P^5 4^r)`$. More generally any positive guard implying $`s_*\le s`$ on incompatible guarded inputs suffices in place of (4), adding its gate cost. These bounds are independent of how many deficient lists occurred in propagation.

## Matching exterior labels

Fix $`O(P2^s)`$ shifts $b$ so that whenever (1) holds and $`s_*\le s`$, a witness occurs in some $`b+H`$. Indeed for the linear map $`J=(B,c)`$ one has

```math
 \dim J(\mathbb F_2^E)-\dim J(H)\le s_*+1 .
```

The inverse image of $`(0,1)+J(H)`$ then has uniform probability at least $`2^{-s-1}`$. Independent draws and a union bound over at most $`2^P`$ masks give the fixed list. With the whole space take only the zero shift. No input randomness remains.

For each shift test absence of an odd witness $`b+h`$ with $`h\in H`$. AND these decisions. The test below may err by rejecting a compatible word when the first bound of (2) is exceeded. It never misses a true witness. At $`r_*\le r`$ all shifts are decided exactly.

## Guard implementation

On nonempty cell lists, adding a single permission increases $`d_i`$ by at most one. Before intersection it adds at most one dimension to the product of local hulls. Intersecting nested direction spaces with the same homogeneous internal edge equations and then projecting cannot increase their dimension difference. Nonempty feasibility at the lower mask ensures this calculation gives the actual directions.

Thus within each cell its raw count minus $`d_i`$ has positive unary threshold tests on the nonempty domain. For each threshold OR the conjunctions of minimal sufficient nonempty masks. Any larger mask still meets the threshold. The count is nonnegative by the number of enabled tuples. Include all other raw positions once, then add by a unary table for $`O(P^2)`$ gates. This tests the second part of (4). The first part uses one more homogeneous pass of the same procedure below with zero shift and an activity flag. It rejects whenever a nonzero $`h\in H\cap\ker B`$ exists and is exact at $`r_*\le r`$. Hence on every guarded input in the interval

```math
 s_*\le\sum_i d_i-p\le s.
```

No dimensions are decoded on the input. In particular at bottom weight, $`\sum_i d_i-p\le s-w+1`$ suffices for the count test. All extra permissions within the band preserve the positive decision once attained.

## Computing the states

Work temporarily on the **absence** bits of tuple permissions. The internal test overestimates possible witnesses by positive gates in these bits. Taking its De Morgan dual gives the physical positive absence-of-witness decision on the original ports. This replaces each AND by OR, OR by AND and constants by their opposites. No physical gate complements an input or intermediate bit.

The exact message at $S$ is the set of attainable triples consisting of the state $`\phi_S(h)`$, the partial sum of constants modulo two, and an activity bit saying that $h$ is nonzero on some incidence in $S$. Attainable means that $`h\in H`$ and all equations at cells of $S$ hold for $`b+h`$. Only the activity bit is needed in the kernel test, which ignores the parity. For a given shift, the possible states are empty or a translate of the subspace of dimension $`r_S`$ in (2).

At a leaf enumerate the constant number of local incidence words of $H$. Its state is determined by these bits, since all differences invisible on the leaf lie in the shortening on the other side. A specified equation with a specified constant is legal when all violating membership bits are absent. For the kernel test use zero shift and allow either constant. The membership tables described above are dualized as needed.

### Exact merge

For children $A,C$ of $S$, legal state pairs are the image of $`h\mapsto(\phi_A h,\phi_C h)`$. The parent state is a fixed linear function of such a pair. To see this, a word with both child states zero splits as a sum of words supported entirely on $A$, entirely on $C$ and entirely outside $S$. First split at $A$, then at $C$, observing that the first inside part is invisible at $C$. Such a word has zero parent state.

If two attainable child records have a legal state pair, take a common representative in $H$. Its difference from each child's witness is a sum of two terms, one supported inside that child and one outside. Add just the two inside terms to the representative. This realizes both child witnesses on their respective incidences and retains the parent state. The constants therefore combine by XOR and activity by OR. Every true merge arises this way. All linear maps and tests for legal pairs refer only to the fixed code, independent of the input.

### Small tables even on large cuts

At each node use $`O(P)`$ linear maps of its state into $`r+3`$ bits. Use the same index set at every node, with different matrices allowed. They can be fixed so that on **each** mask with $`r_*\le r`$, at **each** merge, some common index is injective on both child state spaces of (2). Indeed a random matrix misses a specified nonzero difference with probability $`2^{-r-3}`$. The chance of any collision on that subspace is at most $`1/8`$. By a union bound the two child maps work with probability at least $`3/4`$. Independent indices and the union bound over nodes and masks suffice. Translation does not affect this property, so this one family serves every shift.

For every map at a node store a table addressed by its short value and the two flags. In each entry store a presence bit and, for every coordinate of the original long state, two possible-value bits. A table **contains** a record if its correct entry is present with every true value marked. At a leaf these tables are filled exactly.

For each desired parent map do the following for each common child index.

1. Enumerate pairs of present child entries. Test the fixed linear equations for legal pairs by computing possible bits of each parity and requiring its zero flag. Compute possible parent digits and their short values in the same way. Gate by both entries being present. Parity of a sequence uses the two-state OR of ANDs table. Multiple permissions for a digit can create false combinations.
2. OR these contributions into each appropriate parent entry, combining flags as in the exact merge. For a specified short value require that each of its digits is possible. One may first form a single signal per pair and possible destination, then gate the output coordinate flags by it.
3. Take the coordinatewise **AND over common child indices** of the resulting tables for that parent map. The circuit never tries to identify a good index.

Every true record is contained by each computation, inductively. In particular the AND cannot lose a true witness on any input. For exactness at small width use a stronger induction. Every table equals the entrywise union of the true records including at colliding indices. This holds at the leaves. At a common good child index, every present entry on either side has just one possible long state. The parity computations, the destination test and the merge are exact at that index. Its table at the desired parent map is precisely the required union. Intersecting with overestimates yields that union for **every** parent map. Thus the induction closes even if the parent map has collisions. The root has no state bits. A possible odd parity or, in the other pass, a possible active word is sufficient to reject.

### Cost of the destination tables

Include the distribution to every destination in step 2. The following estimates give (3) for $`2^r\le P`$. For one pair of indices, meaning a desired parent map and a common child index, there are $`O(4^r)`$ entry pairs. Compute all linear tests and all digits per pair in $`O(P^2)`$ binary gates using fixed matrices, including the short digits. For each entry pair use $`O(P2^r)`$ more gates for **all** destinations and their OR contributions. This is within $`O(P^2)`$ at this scale. All intersection gates also fit. With $`O(P^2)`$ index pairs and $`O(P)`$ nodes the total per shift is $`O(P^5 4^r)`$. The larger list of shifts gives (3).

For $`2^r\gt P`$ one can instead include the additional factor $`1+2^r/P`$ in this price. We use only $`r\le\lfloor\ell\rfloor`$. For example with $`2r+s\le 3\ell/2`$ the whole construction fits $`O(P^{15/2})`$, at any fixed band with the stated sufficient conditions. With the whole space one may even take $`r=\lfloor\ell\rfloor`$ at $`O(P^7)`$. Each tree and subspace is fixed nonuniformly. An OR over several such choices pays the sum of the sizes and the combining gates. Only the changing projected spaces inside each choice come without a separate input description.
