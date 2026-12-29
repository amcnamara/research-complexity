# Independent copy choices force width on both promised sides

**WIDTH · structure · candidate.** A matching at locality two forces exponentially large representations of its labelled edge, tail, head and endpoint sets. This holds for **covers on unrelated trees** and for **approximating the uniform law** on any of those sets. A smooth decomposable circuit with nonnegative weights pays the same order even with arbitrary reuse and no fixed tree. Yet the common endpoint bit is a constant entry of one printed table. The lower bound cannot be charged to a separator on this family.

Use the [incidence graphs, notation, tree model and priced upper bounds](width.md). Here a different tree may be chosen for every term after seeing the entire description. The tree of a given term stays fixed as the labelled word varies. A selector below is a bit of that word, never an extra promised input to a separator.

## The printed maps

Fix a connected simple graph $G$ with $`n\ge2`$ vertices, $l$ edges, treewidth $k$, maximum degree $`\Delta`$ and an arbitrary orientation. Fix a rooted spanning tree with root $`\rho`$ and parent function $p$ fixing the root. Each edge $`e=(i,j)`$ gets a selector $`d_e`$, a copy $`z_e`$, and two auxiliary coordinates $`f_e,g_e`$. Each vertex $i$ gets an enable bit $`h_i`$ and a data bit $`a_i`$. Prepend colour $c$ and phase $t$. The length is $`m=2+2n+4l`$. Choose either promised colour $b$. In each column the right hand side uses the input word of that map.

| Coordinate | $S$ | $P$ |
|---|---|---|
| $c$ | $b$ | $`b\land h_\rho`$ |
| $t$ | $1$ | $0$ |
| $`h_i`$ | $`h_i`$ | $`h_{p(i)}`$ |
| $`a_i`$ | $`a_i`$ | $`h_i\land a_i`$ |
| $`d_e`$ | $`d_e`$ | $`h_i\land d_e`$ |
| $`z_e`$ | $`z_e`$ | $`f_e\lor g_e`$ |
| $`f_e`$ | $`\neg d_e\land a_i`$ | $0$ |
| $`g_e`$ | $`d_e\land a_j`$ | $0$ |

Use a constant table for $`P_c`$ when $`b=0`$. Every remaining named input is essential. Each table has at most four bits. Each $`h_i`$ occurs in at most $`2\Delta+4`$ input slots across both maps, each $`a_i`$ in at most $`\Delta+2`$, and each other coordinate in at most four. A traversal gives the parents. Printing tables and indices takes $`N=\Theta(m\log(m+1))`$ bits in the fixed-width convention, with polynomial construction time.

A tail $u$ is a fixed point of $`P\circ S`$. Its $`h_i`$ equal their parents, hence are all one value. The phase is zero and $`f=g=0`$. With the enables off, $`a=d=0`$ and the entire tail is zero. Its head has $`c=b,t=1`$ and every other coordinate zero. In particular $`P(0)=0`$, $`S(0)\ne0`$ and $`P(S(0))=0`$.

With the enables on, $`c=b`$, the $`a,d`$ are arbitrary, and the only remaining conditions are

```math
 z_e=\begin{cases} a_i & d_e=0,\\[0pt] a_j & d_e=1. \end{cases}
 \qquad (2)
```

Each such tail has exactly one head. It keeps $`c,h,a,d,z`$, changes phase to one, and sets $`f,g`$ by the table. Every head arises this way or from zero, by mutuality. Thus the graph is a matching of $`2^{n+l}+1`$ edges plus isolated strings. No inconsistent auxiliary label supplies another endpoint. All non-distinguished endpoints have colour $b$. Every enabled edge contributes **two** of them.

## The width is present after simplification

For each of $`H_A,H_O,H_I,J`$ the treewidth lies between $k$ and $`O(k+1)`$. To see the upper bound, put the enable and data coordinates of each vertex into the bags for that vertex of a decomposition of $G$, using both words for $`H_A`$. Keep colour and phase throughout. For each edge attach a bag at a bag containing its ends, including those ends' coordinates and the four edge coordinates, doubled if needed. Every factor scope before or after composition is present. The parent pairs are graph edges or the root alone. Attach a leaf for each factor with its scope. This gives a constant-factor expansion with linear additional bags. [The decomposition cost](width.md#a-priced-representation) applies directly to each incidence graph.

For the lower bound the following paths subdivide $G$. Use the names of the equality factors as intermediate nodes.

* In $`H_O`$ the factor for $`z_e`$ in (2) joins $`a_i,a_j`$. Even on the enabled slice the constraint can be violated alone by flipping $`z_e`$.
* In $`H_A`$ pass from $`u_{a_i}`$ through the $S$ factor for $`f_e`$, then $`v_{f_e}`$, the $P$ factor for $`z_e`$, $`v_{g_e}`$ and the $S$ factor for $`g_e`$ to $`u_{a_j}`$.
* In $`H_I`$ use the factors for $`f_e,z_e,g_e`$ in that order, with intermediate variables $`f_e,g_e`$. The middle equation is $`z_e=f_e\lor g_e`$. Setting the enables to one and choosing $`d_e`$ appropriately witnesses essential dependence of the outer factors on $`a_i`$ and $`a_j`$, respectively. The graph $J$ contains $`H_O`$.

In each case the paths are internally disjoint. These minors alone would not rule out a better factorization. The support argument below does.

## A cut in each proposed tree

Let $X$ be the support of any one of $`A,O,I,F,F_*`$ from [the definitions](width.md#which-incidence-graph). The support of $D$ is the same as that of $F$. Write $`X_1`$ for the part where $`h_\rho=1`$ (on the tail word for $A$). In $`X_1`$ the uniform law has independent fair bits $`a,d`$, plus an independent fair phase if both phases are present. For $A$ take the designated $`a,z,d`$ from the tail. For a single word use its own. Set

```math
 r=\left\lceil 2(k+1)/3\right\rceil,\qquad
 \lambda=(3/4)^r,\qquad
 \eta=1-|X_1|/|X|\le (2^{n+l}+1)^{-1}.
 \qquad (3)
```

For each centre $i$, call the leaves consisting of $`a_i`$ and **all** adjacent $`z_e`$ its star. In every subcubic tree on the physical bits there is an edge splitting at least $r$ stars. As in [the one-input proof](width.md#every-single-endpoint-layout-pays), the minimal star subtrees form bags of a decomposition of $G$ by membership. If the maximum split count is $s$, an internal bag has size at most $`3s/2`$. A leaf bag has size at most two and $`s\ge2`$ by a copy leaf. So $`k+1\le3s/2`$.

Choose such a cut **before** fixing any selector. Mark one crossing incidence per split star, namely an edge $e$ whose $`z_e`$ is opposite $`a_i`$. For fixed $d$ let $`H(d)`$ count the marked incidences whose selectors choose the marked end. Each comes from a distinct centre. Each edge with one mark contributes a mean factor $`(1+1/2)/2=3/4`$ to $`2^{-H}`$. An edge with two marks always contributes $`1/2\le(3/4)^2`$. Different edges have independent selectors. Hence

```math
 \mathbb E_d\,2^{-H(d)}\le(3/4)^s\le\lambda .
 \qquad (4)
```

For each fixed selector and phase, the enabled words are obtained by copying each independent $`a_i`$ to a disjoint group of bits and fixing the rest. In heads each auxiliary is a copy or zero. In edge words the extra head copies use those same bits. At least $`H(d)`$ groups meet both sides. If the actual count is $h$, the support matrix has $`2^h`$ disjoint rectangular diagonal blocks indexed by the shared bits. Each has the same number of cells, since unsplit groups can be assigned freely. Additional cut variables either duplicate a bit or are pinned. No projection of an unknown amplitude is needed.

## What every sound cover costs

Allow any family of tensors on these physical bits over arbitrary fields. Each term uses its own tree of width $`W_j`$ and can vanish anywhere, but its support must be contained in $X$. The covered fraction of $`X_1`$ is at most

```math
 \lambda \sum_j W_j .
 \qquad (5)
```

Indeed, choose the cut separately for each term. Pin the enables at the root, phase and selectors. Each occupied diagonal block contributes at least one to matrix rank, since all entries outside the allowed blocks vanish. With rank at most $`W_j`$, at most $`W_j`$ blocks are occupied, so the covered fraction is at most $`W_j 2^{-H(d)}`$. Average by (4) and use the union bound. Overlap is unrestricted.

For a single tensor with exactly this support, arbitrary nonzero reweighting still costs at least $`1/\lambda`$. This also rules out a low-width refactorization into bounded-arity Boolean factors on the same labelled bits. Even auxiliary bits summed out over a field are allowed if the resulting tensor retains exactly the support. The bag construction in [width.md](width.md) and contraction of those bits keep the bond bound independent of the number of bags. An existential projection with no cancellation can use nonnegative integer counts. This argument charges bit variables of bounded domain and factor arity. It gives no such claim for hiding a whole word in a single uncharged index.

## Approximation on unrelated trees

Let $U$ be uniform on $X$. Let $Q$ be a convex mixture of finitely many normalized laws. For each component choose a possibly unrelated subcubic tree of width $`W_j`$ representing either the component probability tensor itself, with arbitrary internal signs, or a complex amplitude whose entrywise squared modulus is the law. Scale factors can be absorbed at one node. The mixture, coefficients, phases and layouts may depend on the printed instance. The approximation uses total variation on **whole labels**. With affinity $`\mathcal A(U,Q)=\sum_x\sqrt{U(x)Q(x)}`$,

```math
 (1-\mathrm{TV}(U,Q))^2 \le \mathcal A(U,Q)^2
 \le \eta+(1-\eta)\lambda\sum_j W_j .
 \qquad (6)
```

To verify the middle estimate it suffices first to consider one component conditional on $`h_\rho=1`$, then on a selector and phase. Discard conditionals of zero mass. Each conditioning fixes individual leaf values and rescales, so the corresponding matrix rank on the chosen cut is at most $`W_j`$.

* For an amplitude matrix $B$ of Frobenius norm one, the conditional target square-root matrix has operator norm $`2^{-h/2}`$. Its equal rectangular blocks each have rank one and squared Frobenius norm $`2^{-h}`$. In a singular value expansion of $B$, take absolute values on the two singular vectors of each term. The affinity is bounded by $`2^{-h/2}`$ times the sum of singular values, at most $`2^{-h/2}\sqrt{W_j}`$.
* For a probability matrix, read one copy on each shore for each split group. This merges rows and columns, leaving a matrix $R$ of rank at most $`W_j`$ against a uniform diagonal of order $`2^h`$. Affinity can only increase by Cauchy–Schwarz on each fibre. Write $`p_i`$ for row masses. Divide nonzero rows by their masses and leave zero rows at zero to get a substochastic matrix $T$. Its eigenvalues have modulus at most one by the maximum row sum, and at most $`\mathrm{rank}(T)`$ are nonzero with multiplicity by nullity. Thus
  $`(\sum_i\sqrt{R_{ii}})^2\le(\sum_i p_i)\mathrm{tr}(T)\le W_j`$.
  Multiplication by $`2^{-h}`$ gives the same squared affinity bound.

For target masses $`p_y`$, freely chosen component masses $`q_y`$ and conditional affinities $`A_y`$ across the pinned cases $y$, Cauchy–Schwarz gives
$`(\sum_y\sqrt{p_y q_y}A_y)^2\le\sum_y p_y A_y^2`$.
Take $`A_y=0`$ if the component omits a case. Thus (4) bounds squared affinity on the enabled event by $`\lambda W_j`$. Mixing there with the new conditional weights $`\alpha_j`$ costs at most $`\sum_j\sqrt{\alpha_j\lambda W_j}\le\sqrt{\lambda\sum_j W_j}`$ in affinity, by square-root subadditivity. Apply the same conditional inequality to the two values of $`h_\rho`$, bounding disabled affinity by one. This proves (6), including when the enabled event has zero candidate mass. The first inequality follows by summing pointwise minima.

## Sharing and the need for decomposability

The proofs of (5) and (6) only need one cut splitting at least $r$ stars for each term, with the stated rank there. This gives the following larger model. Use a smooth decomposable circuit on labelled bits with constant or one-bit leaves. At a sum or OR all children have the same declared scope. At a binary product or AND their scopes are disjoint and the node has their union. Require full root scope. Allow arbitrary fan-out. Charge every physical gate including leaves, and denote that count by $L$. Additional wire and coefficient costs cannot improve the bounds.

1. A Boolean circuit of this form accepting exactly $X$ needs $`L\ge1/\lambda`$.
2. A nonnegative arithmetic circuit of this form, normalized at the output, obeys (6) with $L$ replacing $`\sum_j W_j`$, **without a common tree**.

To prove both, expand a parse by choosing one child of every encountered sum or OR and both children of every product or AND, copying occurrences as needed. Ignore empty scopes and suppress unary nodes. Every parse then gives a binary tree on the labelled bits. An edge splitting at least $r$ stars corresponds to the scope of some occurrence. Order the children once. Stop at the first qualifying occurrence in preorder. Whether the occurrence is first is determined by the outside parse and its own gate name, independently of the choices strictly below it. Every subparse of that gate can therefore be substituted into each such context. The context uses only the complementary bits, by decomposability.

Group by **physical gate**. For Boolean acceptance this gives at most $L$ sound rectangles, one per gate with a chosen scope, by combining its satisfying assignments with the union of the successful outside assignments. For arithmetic, distributivity gives the gate polynomial times a sum of outside products including their scalar weights. No parse is lost or counted twice, since the first occurrence is unique. Nonnegative products of positive total mass normalize to product laws and their normalized masses mix them. These rectangles and laws have rank at most one on the respective scope cuts. This proves the claims without charging for the number of parses.

If real signs are allowed while the output $Q$ is a law, write the same decomposition as $`Q=\sum_g R_g`$, with products $`R_g`$ over possibly different cuts. Put $`\Gamma=\sum_g\|R_g\|_1`$. Applying (6) to the mixture $`\sum_g|R_g|/\Gamma`$ and using pointwise domination gives
$`(1-\mathrm{TV}(U,Q))^2\le\Gamma(\eta+(1-\eta)\lambda L)`$.
This is only a bound with a cancellation cost. Normalization by itself permits large cancelling pairs. Unrestricted circuits can also multiply two values depending on the same bit.

## Matching order of growth

For either of these smooth circuit classes the optimum gate count $L$ satisfies

```math
 \log_2 L=\Theta(\log_2 m+k).
 \qquad (7)
```

Here the Boolean task is exact, and the probability task allows any fixed total variation error below one. The full declared scope requires at least $m$ one-bit leaves. Equations (5) and (6) give the other lower bound since $`\eta`$ tends to zero. For the upper bound, use [the bag construction](width.md#a-priced-representation) with $`O(m)`$ bags and no negative entries on $`A,O,I`$. The matching phases are disjoint, so add $O$ and $I$ for $F$. For the source exclusion, partition the nonzero words by the first one, using at most $m$ copies with extra unary pins on the corresponding leaves. Retain the declared scopes even for constants on those leaves.

Root each tree, splitting one edge if necessary. For each index value toward the parent, sum over the indices toward the children, multiplying the child functions by each other and the local scalar. Sharing these functions gives a smooth decomposable circuit with at most $`O(m^2)2^{O(k+1)}`$ gates altogether. For Boolean support use OR and AND, since there is no cancellation. For the exact uniform law divide by the support size, known from the matching counts with $`O(m)`$ bits. Thus the approximation lower bound has the same logarithmic order as exact representation. This comparison counts gates. The topology, wires, integer entries and final normalizer still fit the bit bound in [width.md](width.md).

## Decision for the sprint

On the [bounded-degree graphs](width.md#how-large-can-the-gap-be), $`k=\Omega(m)`$. For any fixed error below one and all sufficiently large members, (6) costs $`2^{\Omega(N/\log N)}`$ in total width or nonnegative decomposable size. On a single exact tree the order of the exponent matches the incidence bound. At locality one the two-word incidence width is always bounded. At locality two even the separate tail, head and edge supports can force this exponential cost, with either common colour. The lower bounds concern labelled relations and distributions. The underlying string graph always has width one here.

A single fixed rule reading $`S_c(0)`$ returns the required colour for **both** images in this family at linear scanning cost in $N$. The same arbitrary output can be retained on mixed instances. This rule is only a control on the constructed family. Any proposed family-wise conversion from every cheap colour rule to a polynomial-cost faithful cover, or to a fixed-error approximation of the full uniform label law in these models, fails. Giving one legal word its full weight, or keeping only the source edge, evades the coverage and approximation hypotheses. A global implication from correctness on **all** promised descriptions remains open. It would need a reason why such broad coverage is forced despite arbitrary sharing and free answers off promise.

A separate stress test keeps the width argument intact on a pinned slice. Add a tag fixed by both maps. On tag zero use the construction and on tag one use either a flip of $c$ in both directions, or a single opposite-colour edge with all other words isolated. The flip adds only two-cycles. For the edge take $S$ constant at a word of colour $`1-b`$ and $P$ constant at a different word of colour $`1-b`$ inside that slice. Mutuality then retains exactly the edge from the latter to the former. This makes a mixed instance, where no colour conclusion follows. Tagging costs one bit and at most one extra input per output. Pinning tag zero preserves the exact support obstruction. With padding, any approximation bound needs the actual mass of the retained slice.

## Verification and source comparison

See [checks, primary comparisons and scope](checks.md) for exact replay commands, formal coverage, related arguments and limits. The bounds above are candidate derivations. No independent verification of these constructions or priority is claimed.
