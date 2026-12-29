# A fixed number of balanced cuts still costs exponential rank

**WIDTH · structure · candidate.** On the [selector matchings](https://github.com/amcnamara/research-complexity/blob/04106c903d0859e1dc4d8dc566244ee858b9d841/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-width/selectors.md#the-printed-maps), let $k$ be the treewidth of the graph of centres. Represent the exact normalized endpoint indicator as a sum of real matrices, each on its own balanced partition of the labelled bits. For every fixed positive number $q$ of permitted cuts, the least total rank is

```math
 2^{\Theta_q(k)} .
```

All cuts and coefficients may depend on the full description. Their values stay fixed across the label cube. We allow arbitrary cancellation. In fact the **lower** bound only needs the correct zero pattern on the enabled tails, over any field. The upper bound is for the requested normalized indicator. The common colour still costs one printed table entry.

## Precise balance and bounds

Use [the marked balance convention](https://github.com/amcnamara/research-complexity/blob/89929e3465a9dc421de464e6f0382fac2fc35cc6/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-signed-width/proof.md#which-variables-to-balance). The connected simple graph $G$ has $`n\ge2`$ vertices and $l$ edges. Mark a set $W$ of at least two centre data bits $`a_i`$ before seeing any representation. A balanced cut has between one third and two thirds of these marks on either side. For a cut let $A$ be the set of vertices with data on the first side and let $`s(A)`$ be the maximum size of a matching of graph edges across $A$. Copied bits, selector bits, flags and auxiliaries may lie anywhere.

The parent chooses $W$ so that every balanced cut has $`s(A)\ge\lceil(k+1)/4\rceil`$. Indeed, its crossing vertex cover number is exactly this matching parameter by bipartiteness. To recall the equality, start at unmatched left vertices of a maximum matching and follow alternating paths, taking unmatched edges to the right and matched edges back. No unmatched right vertex is reached. The unreached left vertices and reached right vertices cover all edges, exactly one vertex per matching edge and no unmatched vertices.

Here is the existence argument for the marks. Maximize over $W$ the minimum crossing cover size under balance, obtaining $s_0\ge 1$ by the adjacent-pair test. Recursively decompose an induced vertex set with boundary $D$ of size at most $`3s_0`$. A root bag must contain the boundary. Up to $`3s_0+1`$ vertices take one bag. Otherwise mark $`3s_0+1`$ vertices including $D$ and restrict a global balanced partition with crossing cover of size at most $`s_0`$ to this subproblem. Call its restricted cover $C$. Use root bag $`D\cup C`$. For each side $P$ recurse on $`P\cup C`$ with boundary $`(P\cap D)\cup C`$. Each side has at most $`2s_0`$ marks, so the child omits a mark and its boundary fits. Every edge lies in a child, and intersections with the root or between the children are in the respective child roots. Starting with empty boundary gives bags of size at most $`4s_0`$. This proves the claim.

Take $`q\ge1`$ cuts, write $`s_j=s(A_j)`$ and $`s=\min_j s_j`$. In fact the proof below only assumes $`s\ge1`$. The input to the representation is a word of length $`m=2+2n+4l`$. Take $X$ to consist of all endpoints, or all except the distinguished source. Require

```math
 \sum_{j=1}^q M_j(w)=\mathbf{1}_X(w)/|X|
 \quad\text{for every word }w,\qquad
 R=\sum_{j=1}^q r_j,\quad r_j=\mathrm{rank}_{A_j}(M_j).
```

The subscript here denotes the **full** physical cut with centre set $`A_j`$. Combine terms on the same unordered cut before charging rank. The following bounds hold uniformly over the cuts.

* One cut gives $`R\ge 2^s`$. Two give $`R\ge 2^{\lfloor s/2\rfloor}`$.
* For arbitrary $q$, put $`D=(\sum_j 1/s_j)^{-1}\ge s/q`$. Then

```math
 \log_2 R \ \ge\ D-\frac{q-1}{2}.
 \qquad (2)
```

The two-cut proof is elementary. For the fractional step used in (2) we invoke Ball's symmetric plank theorem. An elementary alternative gives $`D/q`$ in place of $D$, sufficient for all fixed $q$. A separate result below gives a larger range of $q$ for another valid choice of marks.

## Why paths matter

For disjoint paths with start and end sets $Y,Z$, define the signed imbalance

```math
 b_j=|A_j\cap Y|-|A_j\cap Z|.
```

By [the common matrix lemma](routing.md), $`1\le\sum_j r_j 2^{-|b_j|}`$. Alternating pins on copies along each path force the decoded bits to be nondecreasing. Equal ends have a unique completion. The resulting triangular matrix has full rank. The **same** pins, sums and matrix test every summand. It remains to find paths making all $`|b_j|`$ large. A maximum matching across the first cut already does this for one cut. Different cuts may have disjoint matchings, or may prefer opposite orientations on part of the same matching.

## Fractional paths with simultaneous bias

Make a network with a common root $o$. For each vertex $v$ add

```math
 o\to v^-,\qquad v^-\to v^+,\qquad v^+\to o .
```

For each undirected graph edge add $`u^+\to v^-`$ and $`v^+\to u^-`$. All arc values are in $`[0,1]`$ with equal inflow and outflow everywhere. Define the linear form

```math
 b_j(x)=\sum_{v\in A_j}\bigl(x_{o v^-}-x_{v^+o}\bigr).
```

An integral circulation gives disjoint directed paths after deleting the root and dropping cycles and singletons. The middle arc allows at most one unit through a vertex. The discarded components have zero imbalance, and the linear forms then give precisely the path counts above.

For each cut $j$, orient a maximum crossing matching from its first side to the other. This is a family of one-edge paths with circulation $`x^j`$ and $`b_j(x^j)=s_j`$. Reversing the paths negates **all** imbalances. Therefore every linear combination of these imbalance vectors with coefficient absolute sum at most one is feasible by mixing the oriented circulations, using the zero circulation for slack. All entries of the real matrix

```math
 H_{ij}=b_i(x^j)/s_i
```

are in $`[-1,1]`$, since the edges crossing cut $i$ in any one matching are themselves a matching. The diagonal entries are one.

**Two cuts.** Write the off-diagonal entries as $a,b$. If both have the same weak sign, take the half-sum or half-difference of the columns so both absolute coordinates are at least one half. Otherwise switch the signs of the corresponding row and column together and exchange the cuts as needed to have $`a\ge 0`$, $`b=-c`$ with $`0\le c\le a`$. These operations simply relabel the choices and possibly reverse orientations. Mix the first column with weight $`t=1/(2(1+c))`$ and the second with weight $`1-t`$. The second coordinate is $`1-(1+c)t=1/2`$ and the first is $`a+(1-a)t\ge1/2`$, since $`a-c+2ac\ge0`$. This works for nested as well as crossing cuts, even if a matching for one cut contributes no bias to the other.

**Any number of cuts.** Use [Ball, Theorem 2′, p. 4](https://arxiv.org/pdf/math/9201218#page=4) with zero offsets. For any real square matrix with diagonal one and nonnegative weights of sum at most one, there is a vector of absolute sum at most one whose image has each coordinate at least its prescribed weight in absolute value. Apply this to $H$ with weights $`D/s_i`$. The resulting feasible circulation has $`|b_i|\ge D`$ for every $i$. The two-cut calculation above gives the threshold $`s/2`$ directly, sufficient for the two-cut claim.

**Elementary substitute.** Take $`B_{ij}=b_i(x^j)/s_j`$, again with diagonal one. On the grid $`v_j\in\{-q,-q+2,\ldots,q\}`$, the condition $`|(Bv)_i|\lt1`$ rules out at most one choice of $`v_i`$ for each setting of the other coordinates. Thus at most $`q(q+1)^{q-1}\lt(q+1)^q`$ points fail somewhere. Choose a surviving point. The coefficients $`\lambda_j=Dv_j/(qs_j)`$ have absolute sum at most one and give $`|b_i|=(D/q)|(Bv)_i|\ge D/q`$ for all $i$. This proves the fixed-cut result without any theorem about planks. [Bias.lean](Bias.lean) verifies the finite grid argument and the two-cut fractional calculation.

## Rounding costs at most half a bit per additional cut

Suppose a fractional circulation reaches threshold $`T\gt0`$ in every absolute imbalance. Fix its signs $`\epsilon_j\in\{-1,1\}`$. Over all circulations and scalars $`z\ge0`$, maximize $z$ subject to

```math
 \epsilon_j b_j(x)\ge z\qquad(1\le j\le q).
```

Take a vertex attaining the maximum. The polytope is bounded since $`q\ge1`$ and the imbalances are bounded. The optimum is at least $T$, so $`z\ge0`$ is slack.

Keep only arcs strictly between zero and one. Let $h$ be the dimension of real circulation directions supported on these arcs, permitting either sign. Then $`h\le q-1`$. Otherwise perturbations of the fractional arcs together with the scalar have dimension at least $`q+1`$. Requiring all $q$ differences $`\epsilon_j b_j(x)-z`$ to remain fixed leaves a nonzero perturbation feasible for small steps in both directions. This contradicts extremality.

If fractional arcs remain, every vertex incident to them has fractional degree at least two by conservation, since a lone fractional arc could not balance integer values. Take a simple cycle in the underlying undirected fractional graph. Traverse it, adding a common increment on forward arcs and subtracting it on backward arcs. Move to the nearer of the two endpoints of the feasible interval. The interval has length at most one by any participating arc, so the step has magnitude at most one half. An arc becomes integral. The dimension drops by at least one because the cycle direction is no longer supported. Never change an integral arc again.

Each step changes **every** $`b_j`$ by at most the step magnitude. A cycle missing the root changes none. A cycle through it changes two signed root incidences by opposite amounts, of which a cut may count zero, one or both. Thus at most $`q-1`$ steps give integral paths with

```math
 \min_j |b_j|\ge T-(q-1)/2 .
 \qquad (3)
```

Using $`T=D`$ proves (2). For two cuts use $`T=s/2`$ and integrality, so the minimum is at least $`\lceil(s-1)/2\rceil=\lfloor s/2\rfloor`$. The common matrix argument is valid even for zero paths or a vacuous numerical bound.

**A refinement for growing families.** Alternatively, at each cycle choose the two endpoints randomly with probabilities giving conditional mean step zero. For each signed bias the conditional change has mean zero in an interval of length at most one. Pad to $`q-1`$ steps with zeros. Its conditional exponential moment at $u$ is at most $`\exp(u^2/8)`$. Indeed, the second derivative of the log moment generating function is the variance under exponential reweighting, at most $`1/4`$ by measuring squared distance to the interval midpoint. The value and first derivative vanish at zero. Iterating the moment bound and using Markov's inequality with $`u=-4t/(q-1)`$ bounds the chance of a loss at least $t$ on any fixed cut by $`\exp(-2t^2/(q-1))`$. For $`q\ge2`$, summing these probabilities at $`t=\sqrt{(q-1)\ln(2q)/2}`$ leaves a successful rounding. Consequently

```math
 \log_2 R\ge D-\min\left\{\frac{q-1}{2},\sqrt{\frac{q-1}{2}\ln(2q)}\right\}.
 \qquad (4)
```

This still gives $`\Omega(k/q)`$ in the exponent when $`q^3\ln(2q)=o(k^2)`$ for the original marks. The randomness only proves existence of a comparison matrix after the cuts are given.

## One balanced cut suffices for the upper bound

Take a decomposition of $G$ of width $k$. Choose a bag $C$ whose removal leaves components with at most half the marks. To see this, assign each mark to a containing bag and move toward any side of the decomposition tree with more than half the assigned marks until none exists. A connected component missing the final bag occurs entirely on one side.

Use those components and the individual vertices of $C$ as pieces. Each has at most half the marks, since there are at least two marks. Take a piece with at least one third of the marks if one exists. Otherwise accumulate pieces until reaching one third. This gives a balanced partition of centres with every crossing edge meeting $C$.

Put each vertex's data and enable together. Put the four bits of an internal edge on its side. Put the four bits of a crossing edge on the side opposite a chosen endpoint in $C$. Put colour and phase anywhere. Conditional on the data on $C$ and on the enabled phase, every constraint on an enabled word is now local to one side. In particular a crossing copy and its head auxiliaries use just that side's bits and the fixed data from the other side. Hence for each of the two phases and each setting on $C$ there is one rectangle, possibly empty. Use pins for the disabled endpoints and scale by the global normalizer. The rank on this **one** cut is at most

```math
 2^{|C|+1}+2\le 2^{k+2}+2 .
 \qquad (5)
```

This is a representation bound. The lower bound already lets the representation designer see the graph for free. A priced uniform upper bound on circuit construction is discussed below.

## Physical gates and reused contexts

Use the [parent signed circuit model](https://github.com/amcnamara/research-complexity/blob/89929e3465a9dc421de464e6f0382fac2fc35cc6/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-signed-width/proof.md#one-charge-per-physical-gate). The circuit is acyclic, has constant or one-bit leaves, smooth real weighted sums, binary products on disjoint scopes and full root scope. Count the $L$ physical gates including leaves. The lower bound permits free wires, real parameters and unlimited fan-out.

Starting at the root, follow every child of a sum. At a product follow a child with more marks, breaking ties consistently, carrying the sibling function as an outside multiplier. Stop at the first scope with at most two thirds of the marks. It contains more than one third. The outside multiplier depends only on complementary bits. Sum **all** incoming contexts for the same physical stop before multiplying by its function. By distributivity this gives the output as at most $L$ products, one per physical stop. Use the global normalization if the circuit computes the indicator. Assume these stops use at most $q$ distinct unordered partitions. Combining all products with the same partition gives $`R\le L`$. No path count or absolute mass enters.

For every fixed $q$, exact representation under this restriction therefore has optimal $`\log_2 L=\Theta_q(\log m+k)`$. Full scope forces at least $m$ leaves in addition to the rank obstruction. For the upper bound use the [parent common tree compilation](https://github.com/amcnamara/research-complexity/blob/04106c903d0859e1dc4d8dc566244ee858b9d841/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-width/selectors.md#matching-order-of-growth) on a single binary layout. All products at a layout node use the same child scopes, with scalars absorbed into weights. All sums there involve only that layout, including the phase, source and unary pins. Use one common tie order by child layout. Thus the descent stops at one common partition despite the many bond indices. The compilation costs $`O(m^2)2^{O(k+1)}`$ gates and [includes finding bags, entries, wire indices and their bit costs](https://github.com/amcnamara/research-complexity/blob/04106c903d0859e1dc4d8dc566244ee858b9d841/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-width/width.md#a-priced-representation) within $`2^{O(k+1)}\mathrm{poly}(N)`$, where $`N=\Theta(m\log(m+1))`$ is the printed length. Only this uniform construction uses the parent's decomposition algorithm.

On the [bounded-degree linear-width examples](https://github.com/amcnamara/research-complexity/blob/04106c903d0859e1dc4d8dc566244ee858b9d841/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-width/width.md#how-large-can-the-gap-be) we have $`k=\Omega(m)`$. For fixed $q$, both total rank and gate count are at least $`2^{\Omega_q(N/\log N)}`$. More generally the minimum total rank exceeds every polynomial in $N$ when $`k=\omega(\log N)`$. If $`k=O(\log N)`$ it can be polynomial by (5), even as $k$ increases.

## A choice of marks that works for many cuts

We may choose a particularly useful $W$ from $G$ before seeing the cuts. For these marks there is an absolute constant $`c_0\gt0`$ such that, for all sufficiently large $k$ and **all** $`q\ge1`$,

```math
 \log_2 R\ge c_0 k/q .
 \qquad (6)
```

In particular a polynomial-size circuit at $`k=\omega(\log N)`$ must expose $`\Omega(k/\log N)`$ different cuts under the given descent with these marks. This assertion concerns a specified measurement of the circuit. The original marks need only have the crossing cover property and are already covered by (2)–(4).

**Choice of terminals.** By the [Seymour–Thomas duality theorem](https://doi.org/10.1006/jctb.1993.1027) in the [bramble formulation, Theorem 12.4.3](https://www.math.uni-hamburg.de/home/diestel/books/graph.theory/preview/Ch12.pdf#page=11), take a family of pairwise touching connected vertex sets whose smallest hitting set $H$ has size $`k+1`$. Touching allows an edge as well as an intersection. Any two disjoint equally sized subsets of $H$ can be connected to each other by that many mutually vertex-disjoint paths, with the pairing unspecified. For otherwise the vertex form of Menger's theorem gives a separating set $C$ smaller than either subset, allowing deletion of terminals. All bramble members avoiding $C$ lie in one component $P$ of $`G-C`$ by touching, and some such member exists by the size of $C$. At least one entire terminal subset is outside $P$. Now $`C\cup(H\cap P)`$ hits the bramble with fewer vertices, a contradiction.

Mark any $`w=2\lfloor(k+1)/2\rfloor`$ vertices of $H$. This meets the earlier balance guarantee. Every balanced cut splits off at least $`\lceil w/3\rceil`$ marks per side. Link that many across the cut and take one crossing edge from each path. They form a matching, and $`\lceil w/3\rceil\ge\lceil(k+1)/4\rceil`$.

**Unbalancing.** Use [Alon, Kumar and Volk, Theorem 1.3](https://arxiv.org/pdf/1708.02037v3#page=4). For some absolute $`c\gt0`$, on a sufficiently large even universe of size $w$, a family of sets of sizes between $`2\tau`$ and $`w-2\tau`$ which comes within strictly less than $`\tau`$ of halving some set on every equipartition needs at least $`cw/\tau`$ sets. Here $`\tau`$ is a positive integer. Decrease $c$ to at most $`1/3`$.

For $`q\le cw/2`$ let $`\tau=\lfloor cw/(2q)\rfloor`$. Apply the contrapositive to the sets $`W\cap A_j`$, identifying marks with vertices. Indeed $`2\tau\le w/3`$ and $`q\lt cw/\tau`$. There is a partition of $W$ into equal halves $Y,Z$ with

```math
 \bigl|\,|Y\cap A_j|-|W\cap A_j|/2\,\bigr|\ge\tau
 \quad\text{for all }j.
```

Route the two halves by disjoint paths. We have $`|b_j|\ge2\tau\ge cw/(2q)`$ on every cut. Apply (1). For larger $q$ use $`R\ge2`$, since total rank one would be a single nonzero term contradicted by the one-cut case. This proves (6).

**Limit of a single test.** On a complete graph with $`w=2qh`$ marked vertices and no others, use $q$ half-circle intervals of consecutive vertices starting at positions $`0,h,\ldots,(q-1)h`$ in cyclic order. Every crossing matching number is $`w/2`$. Assign each vertex value $+1$ at a start, $-1$ at an end and zero otherwise. Interval sums change by at most $`2h`$ per shift by $h$. After $q$ shifts the sum is the negative of the first. Somewhere a sampled sum has magnitude at most $h$, since a sign change between larger magnitudes would require a jump above $`2h`$. The last sample just repeats the absolute value of the first. This applies to every partial family of routed paths. So the best common **minimum imbalance** in (1) cannot generally exceed $`w/(2q)`$. This example gives no decomposition achieving that rank.

## A separate consequence when wires are charged

For a real smooth decomposable circuit, the same terminal argument gives a weaker size bound even if the cut count is unrestricted. Charge gates **and** sum input wires, including weights. This distinction matters for sums of unbounded fan-in.

For each nonterminal physical bit introduce two scalar parameters. Sum it out with these weights, and keep the terminal table on $W$. For every equipartition of $W$, its flattening determinant is a polynomial in the parameters. The path restriction above gives a specialization with nonzero determinant. All terminals are ends of paths, so no terminal needs fixing or summing, and complementary relabellings just permute rows or columns. Each of these finitely many polynomials is nonzero. Their product is nonzero, hence some **single** parameter choice over the reals makes every equipartition full rank.

At a leaf on a bit being summed, take its weighted sum. Replace a terminal leaf with entries $`u,v`$ by the linear polynomial $`u+vX_i`$. Smoothness and decomposability give by induction the multilinear generating polynomial whose coefficients are exactly the remaining table. Binary expansion of weighted sums and constant-size leaf replacements yield a syntactically multilinear arithmetic circuit with at most a constant times the charged size. The partial derivative matrices in [Alon, Kumar and Volk, Theorem 4.1](https://arxiv.org/pdf/1708.02037v3#page=18) are these coefficient flattenings. Their result gives $`\Omega(w^2/\log^2 w)`$ gates after conversion, hence the same order for the charged size. This is an existence argument for the parameters, with no construction or precision requirement. It gives a gate bound as stated for bounded fan-in. For arbitrary fan-in, (2)–(6) still apply to physical gates alone under the indicated cut accounting.

## What balance and exactness buy

* **Unmarked cuts.** Start with a clique of order $`k+1`$ whose word length is $`m_0=2+2(k+1)^2`$. Attach a path of $`2m_0`$ new vertices. Treewidth stays $k$. Put the last $`m_0`$ vertices with their incoming path edge bundles on one side and the rest on the other, orienting the path away from the clique. This side gets $`6m_0`$ out of $`13m_0`$ bits and between one third and two thirds of all centres. Only one graph edge crosses. Conditioning on its outside data bit in the proof of (5) gives rank at most six. Balance by all bits or by all centres alone is thus insufficient on general graphs.
* **Large cancellation.** Nothing in (1) bounds individual entries. Any off-support values of one term must cancel in the final tensor. After the common restriction, zeros below the diagonal and a unique nonzero extension on each diagonal are properties of that final tensor. Rank is charged to the summands through an explicit factorization valid even if their representative values are unbounded.
* **Approximation.** This argument needs exact zeros and nonzero diagonal completions. A law can discard the selected tails at modest total variation cost if their mass is small. The [earlier signed result](https://github.com/amcnamara/research-complexity/blob/89929e3465a9dc421de464e6f0382fac2fc35cc6/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-signed-width/proof.md#size-versus-cancellation) trades that exactness for a cost on illegal labels. Fixed-error approximation with unrestricted cancellation is left open.
* **The decision.** Both colours occur on the family. The rule reading $`S_c(0)`$ returns the forced colour within one scan of the description. Even one legal label can be kept cheaply. A conversion from every cheap rule **on this family** to polynomial total rank on a bounded number of balanced cuts fails on the linear-width examples. The missing implication for the whole promise would force a separator to preserve the labelled support at controlled rank and with sufficiently few cuts. Neither this implication nor an unrestricted lower bound on the forced bit follows.

[Verification, comparisons and remaining tests](checks.md) give the replay and attribution details.
