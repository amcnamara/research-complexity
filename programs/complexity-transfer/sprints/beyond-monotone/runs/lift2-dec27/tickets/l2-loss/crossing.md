# A girth cost for nonlinear tables in both small gadgets

**Candidate obstruction for the gadget obligation.** Take a connected simple cubic source $G$ of edge expansion at least $`\rho\gt0`$ on $n$ edges. Write $t=2n/3$. Use any simple host $H$ of girth at least the integer $`g\ge3`$. Each graph has its own public odd-total charge. The source has full Index tables with $`M\ge3`$ addresses. The host uses either two addresses or inner product on two bits **per party**. On both sides the task is to return any vertex of wrong incident parity.

Allow arbitrary deterministic separate input maps with no communication. Alice may inspect every address. At host edge $h$, Bob's pair of bits can be **any** function of the entire tables on a set $`S_h`$ of source edges. A fixed list $`D_w`$ of at most $`\lambda`$ source vertices at each host vertex $w$ must contain a defective source vertex whenever $w$ is defective, on every pair. The usual fixed decoder has $`\lambda=1`$.

Set

```math
\ell=\min(g,\lfloor\log_2(n+1)\rfloor),\quad
K=\sum_h |S_h|,\quad
C_w=D_w\ \cup\ \bigcup_{h\ni w}\{\text{endpoints of edges in }S_h\},\quad
A=\left|\bigcup_w C_w\times C_w\right|.
```

For fixed $`\lambda`$ and sufficiently large $n$,

```math
K\log_2(2+\ell+A/n)=\Omega_\rho(n\ell). \qquad (1)
```

In particular take host degree at most $`\Delta`$, $N$ host vertices and at most $k$ source tables per Bob pair, for fixed $k$. If $`N\lt n\ell`$ then $`K,A=O_{k,\lambda}(N)`$ with constants also depending on host degree. Hence

```math
N=\Omega_{\rho,k,\lambda,\Delta}\left(\frac{n\ell}{\log_2(2+\ell)}\right). \qquad (2)
```

Even constant **average** table count and $A/n$ polynomial in $`\ell`$ suffice for this conclusion. At fixed alphabet a linear exponent imported by such a map would require $`n=\Omega(N)`$. Thus growing girth rules that out. Logarithmic girth limits this particular imported exponent to $`O(N\log\log N/\log N)`$, by splitting at $`n=\sqrt N`$. This gives no upper bound on the host DAG.

## Two flat words and a crossed table

Write $`B_e=\{h:e\in S_h\}`$. Assume for now $`|B_e|\lt\ell`$ for each source edge being varied. Then $`B_e`$ is a forest. Fix a row $x$ and a source word $z$ with sole defect $r$. Such words exist by solving on a spanning tree from the leaves to the root $r$. Start Bob with all tables flat at $z$. Edit any unselected cells of one table $e$, keeping its selected bit. If no endpoint $w$ of $`B_e`$ has $`r\in D_w`$, the **entire host edge word stays unchanged**. Indeed changed edges lie in the forest and have even incidence everywhere, since both pairs pass every incident vertex. A nonempty change set would have a leaf. This repeats for any sequence of such edits, as the source word stays fixed.

Fix a second flat word $z'$ with sole defect $s$. At $h$ let $`J_h`$ be the members of $`S_h`$ where these two words differ. Suppose each $`e\in J_h`$ meets the preceding forest and endpoint conditions for both defects. Call a row switching if the selected host bit at $h$ changes between the two flat inputs. If two switching rows differ at every coordinate of $`J_h`$, they must have **different host readers** at $h$.

Indeed, on $`J_h`$ fill one table per edge to give the first row its bit of $z$ and the second row its bit of $z'$. Outside $`J_h`$ keep the respective flat inputs. The two resulting tables restricted to $`S_h`$ coincide. For the first row the host read is unchanged from $z$, and for the second unchanged from $z'$, by the preceding edit argument. Equal readers contradict switching. No condition is imposed on other addresses or on the algebraic degree of the table functions.

Identify the two Index readers with the two unit vectors for inner product. Among four binary vectors at most two distinguish a fixed pair of Bob words, since they must have inner product one with the difference. Consequently among rows **constant on $`J_h`$** at most two different constant letters admit switching, even allowing a different arbitrary completion per letter. For $`J_h=\varnothing`$ no row switches. This replaces affine coefficient comparison.

## Separating the times in a walk

The proof uses the [pruning and stationary walk](https://github.com/amcnamara/research-complexity/blob/170abf95fa77b2c3801b32300815177af42f5ed6/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-affine/walk.md) with a different relation and a different test along the walk. First $`K=\Omega_\rho(n)`$. Remove all source edges with nonempty $`B_e`$. For any remaining component one can move a sole defect anywhere inside by flipping along paths of unused edges. The host input stays identical. Any one of its defective vertices must therefore list that whole component. For $`t\gt2\lambda`$ sum expansion over the components to get at least $`\rho t/2`$ removed edges. This settles bounded $`\ell`$ and also $`\log_2(2+\ell+A/n)\ge\ell/4`$.

Now take $`\ell`$ large and put $`F=2+\ell+A/n\lt 2^{\ell/4}`$. Delete every edge with $`|B_e|\ge\ell`$. If there are $`\rho t/16`$ or more, (1) holds. Otherwise prune to a subgraph $U$ of order $`u\gt t/2`$ and expansion $`\rho/4`$. Repeatedly discard a violating shore of size at most half the current order. At a first crossing of $t/2$ discarded vertices, their union has size at most $3t/4$ and original boundary below $`\rho t/16+3\rho t/16`$, impossible. Only edges retained in $U$ will vary. Sole-defect words can still be chosen on all of $G$.

On $U$ relate identical vertices and the pairs counted in $A$. In a stationary walk $`(v_0,\ldots,v_T)`$ move along each incident edge with probability $1/6$ and hold otherwise. The cited median and Laplacian argument bounds each transition probability after $j$ steps by $`1/u+\theta^j`$ with $`\theta=1-\rho^2/576`$. Set

```math
L=\ell,\qquad d=\left\lceil 12\log F/(-\log\theta)\right\rceil,
\qquad T=(2L+2)d .
```

The probability of any related pair at times at distance at least $d$ is at most

```math
(T+1)^2 (1+A/u)(1/u+\theta^d)=o(1).
```

Indeed the first time is uniform, $`u\gt n/3`$, $`n\ge 2^\ell-1`$, $`T=O_\rho(\ell^2)`$ and $`\theta^d\le F^{-12}`$. Take the union $P$ of the $`B_e`$ for the distinct edges traversed, ignoring holds. Its edge count $m$ is at most $`\ell T`$ and has expectation at most $TK/(3u)$ since either orientation counts. Choose a walk with the separation property and $`m\le 2TK/(3u)`$. In particular $`v_0,v_T`$ are distinct and cannot appear on the same list.

## Every ternary word yields a path

Choose $z$ with sole defect $`v_0`$ and flip the traversal parities to obtain $z'$ with sole defect $`v_T`$. Repeated steps cancel modulo two. For each $`h\in P`$ let $i(h)$ be the first departure time on any traversed member of $`S_h`$. Give $h$ index

```math
a(h)=\min(2L+1,1+\lfloor i(h)/d\rfloor).
```

All departure times contributing there or at an adjacent edge differ pairwise by less than $d$, since their vertices occur together in $`C_w`$. Thus adjacent indices differ by at most one. An edge incident to a vertex listing $`v_0`$ has index one, and one incident to a vertex listing $`v_T`$ has index $2L+1$, by the same separation test against the endpoint times.

At index $2j$ all contributing times lie in $[(2j-1)d,(2j+1)d)$, at distance at least $d$ from both endpoint times. Thus for every $`e\in J_h`$ no vertex incident to $`B_e`$ can list either endpoint. The crossing test supplies a fixed list of at most two admissible letters among any three source letters.

For any word of $L$ ternary letters give each traversed edge the word's letter at position $j$ if its **first** departure falls in that interval for $j$, and fill everything else arbitrarily. At each index $2j$ all of $`J_h`$ receives the common letter at position $j$ of the word, because even the first departure of each such source edge contributes there. Compare the host words on the two flat inputs at this row. Their difference lies in $P$. Its odd vertices consist of an odd number listing $`v_0`$ and an odd number listing $`v_T`$, since host charge is odd and the two sets are disjoint. Some component joins opposite types. A simple path in it starts at index one, ends at $2L+1$, and satisfies every list test on its even indices. Each endpoint set has at most $2m$ choices after ignoring vertices outside $P$.

## Counting the physical edges

Here is the required variant of the [fixed-label graph lemma](https://github.com/amcnamara/research-complexity/blob/bc2b95e7119189ad007626894671eda163fd2f95/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-literal/proof.md#counting-paths-with-fixed-labels), whose earlier singleton version was [reviewed separately](https://github.com/amcnamara/research-complexity/blob/66f2f8c303aca28d2ff5b0a79136794f5d4f0d15/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-literal/review.md). Keep girth at least $`\ell`$, allow arbitrary degrees, test only even positions with ternary lists of size at most two, and use the paths just specified. If $`L\ge16`$, $`s=\lfloor\sqrt L\rfloor`$ and each endpoint set has size at most $`B\le 2^s`$, then

```math
2^{37}m\ge\ell(L+s).
```

Induct on $L$. A fixed path covers at most $`(2/3)^L`$ of the words. In a forest there are at most $`B^2`$ paths. For $`L\ge16`$ their fractions sum to less than one. Thus $`m\ge\ell`$, settling $`s\lt2^{18}`$. Also clear is the case $`m\ge\ell L`$.

In the remaining case peel to the 2-core. The earlier ball packing still gives at most $12L$ parts, each a tree of depth at most $2r$ for $`r=\lfloor(\ell-3)/10\rfloor`$, with at most one link between any two parts. Indeed take a maximal set of centers mutually farther than $2r$ in the core. Their disjoint balls of radius $r$ each have at least $`r+1\ge\ell/12`$ vertices, by minimum degree two and girth. Nearest-center assignment with one fixed tie order gives the trees, and a further edge within a tree or a repeated link would close a cycle of length at most $`8r+2\lt\ell`$. Hence core edges minus vertices is at most $`\binom{12L}{2}`$. At junctions of degree $`b\ge3`$, use $`b\le3(b-2)`$. Summing bounds the number of directed chains between junctions through degree-two vertices by $`6\binom{12L}{2}\le1000L^2`$.

A path missing junctions is in a tree or unicyclic component after their removal. There are at most $`2B^2`$ such paths. For paths meeting junctions there are at most $2B$ possible prefixes up to the first junction, since the approach to the core is forced and then at most two directions are possible. Likewise for reversed suffixes. Put $k=8s$. Choose the first $k$ letters ruling out the paths missing junctions and the prefixes reaching index $2k$. This is possible since $`(2B^2+2B)(2/3)^k\lt1`$. Choose the last $k$ similarly to exclude suffixes reaching index $2(L-k+1)$. The blocks are disjoint. Throughout the remaining indices the path follows complete directed chains, since a peeled tree cannot join two core vertices.

Pack $s$ disjoint intervals of $b=s-17$ test positions each into the middle $L-2k$ tests, leaving one intervening unused test between intervals. This fits since $`s(b+1)=s^2-16s`$. For an interval of tests $`a,\ldots,a+b-1`$ keep the full index range from $p=2a-1$ through $q=2(a+b)-1$. These ranges are disjoint by the gaps. Every shorter word extends with the fixed ends. Stop at the first $q$ and begin at the last preceding $p$, including both edges. The offsets are determined by the directed chains and the chosen range. The stop is the chain's first $q$. The start is its chain's last $p$ before its first $q$, or its last $p$ if it has no $q$. Unit steps keep the segment in range and shifting by $p-1$ preserves test parity.

Each new endpoint set thus has at most $`1000L^2\le2^u`$ members, where $`u=\lfloor\sqrt b\rfloor\ge256`$. Indeed $`s+1\le(2u)^2`$ and $`2^{18}u^8\le2^u`$ for $`u\ge256`$. The cheapest range uses at most $m/s$ physical edges. Induction there suffices since $`L+s\le s(s+3)\le s(b+u)`$. This proves the lemma.

Apply it at $`L=\ell`$, where $`2m\le 2\ell T\le 2^{\lfloor\sqrt L\rfloor}`$ for sufficiently large $`\ell`$. Combining $`\ell^2\le2^{37}m`$ with $`m\le2TK/(3u)`$ gives (1). One host edge has just one index even if it reads many tables.

## What the bound prices

At full product, a binary rectangle DAG has a full root, arbitrary child rectangles covering their parent and one answer valid throughout each sink. Taking preimages of both sides preserves every cover, overlap, enlargement and merge. For singleton lists relabel sinks at no cost. For longer lists reveal the at most $`3\lambda`$ incident addresses and the corresponding bits at each sink, by a binary transcript tree. It has at most $`2^{1+3\lambda(\lceil\log_2 M\rceil+1)}`$ nodes per original sink. Return any actual defect in the list. No shared descendant has to be charged per incoming path. The source minimum is at most $`2M^nt`$ by disclosing Alice's row then Bob's answer. Input lengths are $`n\lceil\log_2 M\rceil,nM`$ on the source, and $`|E(H)|,2|E(H)|`$ or $`2|E(H)|,2|E(H)|`$ on the host.

The bound is unconditional for this map class. A certificate using a much larger source exponent through these maps would need sufficiently many incidences or co-occurrences. Neither arbitrary search DAGs nor arbitrary separate encodings face a girth bound from (1) alone. In particular the argument does not handle an adaptive decoder with no bounded list.

[Cross.lean](Cross.lean) checks the leaf argument given a forest and equal incident sums, the Index restriction, and the two-reader contradiction given the three crossed reads. Lean 4.19.0 with the pinned Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero, prints only `propext`, `Classical.choice` and `Quot.sound`. The edits realizing those reads, walk and path arguments are hand proofs. Priority and independent review remain open.
