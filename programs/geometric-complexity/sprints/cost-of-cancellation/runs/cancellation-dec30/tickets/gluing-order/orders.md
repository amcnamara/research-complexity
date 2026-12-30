# Three disks and the cost of pricing their common rim

COARSE · [Boundary compression](../../../../../../OBLIGATIONS.md) · Author proof, independent review open

A single scalar can cost more than its input dimension even after changing every cut and sharing every gate. For three disks on each of $m$ rims, putting an independent price on each rim raises the exact minimum from $`3m`$ to $`5m`$ binary maxima. This includes a charge of $m$ **above** the new dimension. Exponential interface tables on both parenthesizations coexist with these linear costs.

## Statements

Use $`m\ge1`$ disjoint triangular cycles. Each of the three pieces contains the cone on every cycle, with fresh apices, so the three pieces share exactly the rims. Select triangles over the binary field. Require zero boundary away from the rims. In each disk every radial edge forces its two incident triangles to agree. Thus we have one bit per disk with arbitrary real score equal to the sum of its three triangle prices. Every triple of disk scores can be supplied independently, even using just one triangle per disk. The rim boundary has the same bit on its three edges, equal to the exclusive or of the three disk bits. No other request is feasible.

Write $`a,b,c`$ for one cycle's scores, $`u,v,w`$ for its bits and $`z=u\oplus v\oplus w`$. Let $`h_z(a,b,c)`$ maximize $`au+bv+cw`$ at that request. Negating prices and answers gives the corresponding minima. We vary **all** signed prices. The fixed unweighted triangle count in [the original question](../../../../../../FRONTIER.md#4-can-boundary-information-be-compressed-exactly) is a much smaller test.

For $`x=(x_1,\ldots,x_m)`$ with $`x_i=(a_i,b_i,c_i)`$, put

```math
H_z(x)=\sum_{i=1}^m h_{z_i}(x_i),\qquad
J(x,t)=\max_{z\in\{0,1\}^m}\left(H_z(x)+t\cdot z\right).
```

A deterministic acyclic graph has arbitrary real affine gates, including biases, and binary maxima with unrestricted signs on surrounding wires, reuse, bypasses and depth. Count physical maxima once, including preprocessing and readout. The graph may depend on the requested task and length. It must work on the whole real space. Even allowing a finite uniform absolute error per output at each length, the minima are as follows.

| Task fixed before the prices | Minimum |
|---|---|
| One prescribed request $z$ | $`3m`$ |
| One computation with affine readouts for a nonempty menu $S$ of requests, varying in $r$ coordinates | $`3m+r`$ |
| One scalar $J$ with the rim prices $t$ supplied as extra inputs | $`5m`$ |

Here a coordinate varies when two requests in $S$ differ there. Two complementary requests already cost as many maxima as all requests. The menu need not be enumerated to describe a summary. Each requested readout uses the same computed registers. A fresh graph per request has the first cost. Outputting an explicit array of all values has separate wiring and output costs.

## Both orders and all ties

Glue $A,B$ first. Their two intermediate values, indexed by $`u\oplus v`$, are

```math
p_0=\max(0,a+b),\qquad p_1=\max(a,b).
```

Now $`h_0=\max(p_0,p_1+c)`$ and $`h_1=\max(p_1,p_0+c)`$. For the other order use $`q_0=\max(0,b+c)`$, $`q_1=\max(b,c)`$, then $`h_0=\max(q_0,q_1+a)`$ and $`h_1=\max(q_1,q_0+a)`$. In both orders a triple has exactly one intermediate parity. Keeping both branches at equality therefore recovers precisely the same maximizing triples, with no duplicates. Independent cycles give Cartesian products. For $J$, add one final maximum $`\max(h_0,h_1+t_i)`$ per cycle. Ties there retain both boundary choices. Equality of support values on all directions determines the exposed faces. The gate model does not ask for a printed list of their vertices.

On the original cuts both intermediate tables index $`2^m`$ feasible words. Even for a fixed final request every intermediate word can be the unique winning one by putting price $1$ on each desired one and $-1$ on each desired zero in a compatible triple. For rectangular feasibility states across either cut one needs at least $`2^m`$ states. Different parities on the first side have disjoint nonempty sets of compatible completions, so a product contained in feasibility cannot serve two such parities. This counts states, equivalent to just $m$ bits of indexing.

Redesign by grouping the three disks of each rim first. Compute each pair of intermediate numbers once and share them. Across rims the remaining operation is addition. Even on the original cuts all intermediate table entries are sums of local entries. For generic prices the $`2^m`$ entries can be distinct, for instance by taking $`a_i=2^i`$, $`b_i=-2^{i+1}`$. Merging only identical full entries would miss the shared sums. The displayed circuits prove the upper bounds without a cut oracle.

## Charging a strict comparison only once

Here is a general lower bound used in all three cases. Let $`f_i:V_i\to W`$ be continuous positively homogeneous piecewise linear maps with finitely many pieces, on real finite-dimensional spaces with the **same output space**. Denote by $`\delta(f_i)`$ the minimum worst depth of a binary linear decision tree that returns the map by linear leaf readouts on open cells. Tests are homogeneous, with strict signs. Equality hyperplanes can be omitted for this lower bound. Tests vanishing identically on the current domain are skipped.

**Direct sum.** For every graph in the stated model computing $`\sum_i f_i(x_i)`$ on independent inputs, even within bounded error,

```math
G\ \ge\ \sum_i\delta(f_i).
```

First evaluate on a ray scaled by $`\lambda\to+\infty`$ and divide by $`\lambda`$. Induction through the graph drops all biases, preserves the bound on physical maxima and gives the exact homogeneous target. This step uses unbounded real prices.

Restrict this new graph to the first block with all others zero. Work in topological order on each open region. Prior resolutions make the next comparison linear. Skip a tie identical on the block region, follow a forced strict sign, or branch on the two strict outcomes. This forms a linear decision tree for $`f_1`$. Hence some first-block point $u$ has at least $`\delta(f_1)`$ **strict** physical comparisons. One comparison is tested at most once on a path. All unused hyperplanes may be avoided.

Take the one-sided directional derivative at $`(u,0,\ldots,0)`$ in directions $`(0,x_2,\ldots,x_m)`$. Every wire is affine in the step for sufficiently small positive steps along that direction. Linear gates pass derivatives through. Every strict maximum passes only its winning derivative. Each tied maximum takes the maximum of the two derivatives, even for an identity on the first block. The derivative graph uses at most $`G-\delta(f_1)`$ physical maxima, since derivatives are shared and strict comparisons disappear **on every residual input**. It computes exactly $`\sum_{i\ge2} f_i(x_i)`$. Iterate. No uniform step size, genericity of the designer or disjointness of the original subgraphs is assumed.

This gives a transfer test for a proposed scalar lower bound. It suffices to realize the additive target on the product of the price spaces by one linear substitution, also allowing a free linear output correction. Separate successful substitutions do not suffice. For example, identifying every block with the same triple of prices makes the sum for a repeated fixed request a multiple of one local answer, costing only three maxima.

## Local lower bounds

A full-dimensional polytope in dimension $d$ has pointed vertex normal cones. Each open leaf for its support lies in such a cone. Indeed a linear readout agreeing on an open set must give the coefficient vector of a uniquely exposed vertex somewhere there, hence the same vertex maximizes throughout the leaf. Its closure, cut by the path's weak inequalities, is still contained in that cone. Fewer than $d$ inequalities leave a line. At exactly $d$ inequalities the normals must be independent and the closed leaf is a linear image of an orthant.

**Fixed request.** The four even triples form a tetrahedron. The odd triples are their coordinatewise complements. Either needs depth at least three.

**Varying request.** On one block the output coordinates now include both supports. Subtracting the sum of prices from the odd support gives minus the minimum of the four even scores. There are $`4\cdot3=12`$ open ordered pairs of maximum and minimum. All occur because the three score differences relative to the zero vertex are independent. Each forces a different linear leaf readout. Depth three gives at most eight leaves. Thus this block costs at least four, even if other blocks also vary in those same output coordinates. Apply the direct sum with $`W=\mathbb R^S`$.

**Priced rim.** The eight admissible quadruples are the even words of length four. Center and double them to obtain four opposite pairs of sign vectors. Representatives with first sign positive are mutually orthogonal. Up to an invertible linear input map, positive scaling and a linear readout correction the support is therefore $`\max_{1\le j\le4}|y_j|`$.

If depth four sufficed, all open leaves would have simplicial closures by pointedness. There are eight winning cones. In the cone for $`+y_1`$, the section $`y_1=1`$ is the cube $`[-1,1]^3`$. Each leaf there cuts out a tetrahedron since the section is positive on every nonzero ray of the cone. The closed sections must cover the cube by density and finiteness. A tetrahedron in the cube has six times its volume equal to the absolute determinant of its four vertices augmented by a column of ones. Each row has norm at most two, so Hadamard's inequality gives volume at most $`16/6`$. The cube has volume eight. Each winning cone thus needs at least three leaves. This requires at least $`24>16`$ leaves, a contradiction. The local depth is at least five. Apply the direct sum to this **single-output** problem.

## Accounting and scope

There are $`6m`$ vertices, $`12m`$ edges and $`9m`$ triangles. The independent score dimensions are $`3m`$ or $`4m`$. The construction and regrouping take linear many records in the given indexing. A local convex combination of the four or eight words per cycle gives ordinary lifts with $`4m`$ or $`8m`$ nonnegativities and as many auxiliary scalars, using free equations. No lift lower bound follows here.

The displayed graphs have maximum depth two for fixed or menu values and three for priced rims. They take $`O(m)`$ wires and affine gates for the local summary and any one readout, with balanced addition depth $`O(\log(m+1))`$. Printing every menu answer directly adds $`O(m|S|)`$ wires and additions. Reading $z$ as an index selecting wires is external to the affine readout convention. Sparse description length for one graph and one readout is $`O(m\log(m+1))`$ bits with bounded coefficients. Signed integer prices of $B$ bits give intermediate bit lengths $`B+O(\log(m+1))`$ and $`O(m(B+\log(m+1)))`$ bit work for one answer. No randomness or representation advice is needed for the upper bounds.

This establishes an exact linear cost on a tractable family. It leaves [compression](../../../../../../OBLIGATIONS.md) open for unrestricted complexes. The first missing implication is a simultaneous product restriction with sufficient local decision depths, or a proof that the required interface cannot be removed by a different reading. A large table, a large number of tied completions and many separate restrictions provide none of these on their own.

## Comparison and checks

* [Kashyap, arXiv:0711.1383v1, Corollary 3.5](https://arxiv.org/pdf/0711.1383v1#page=10) minimizes state and local constraint dimensions among linear realizations extending the specified tree decomposition. [Blaser, Brun, Salbu and Vågset, arXiv:2108.04563v2, Section 5, Lemma 5.8 and the join analysis](https://arxiv.org/pdf/2108.04563v2#page=25) price explicit table operations at a supplied decomposition. Either order here illustrates the cost distinction between a state alphabet and a scalar circuit after regrouping.
* [Yao and Rivest, 1980, Theorem 1 and corollary](https://people.csail.mit.edu/rivest/pubs/YR80.pdf#page=2) count faces for polyhedral membership by affine tests. Here the single-block test concerns homogeneous **value** readouts, and the proof uses the shape of the leaf sections. The [earlier derivative](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/projected.md) at `d89cc794046f4455e8069670c14ac220c6a9e71b` and [signed reuse argument](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/choices.md) at `2acd587993a19a7d62c8701be9da2260efed4273` already retain tied gates. The additional step here is choosing a worst strict path and deleting those gates before charging the remaining independent blocks. None of these results is an unproved premise of the calculation. Priority is open.
* Run `python3 -B orders.py` in this directory. [The check](orders.py) inspects 512 single-cycle chains, 250 fixed-request scores with 66 ties, 625 priced scores with 209 ties, all twelve strict winner pairs and 2,916 two-cycle inputs with their complete winner sets. It checks the four axes and all 70 corner tetrahedra. The determinant argument handles arbitrary real tetrahedra. Enumeration does not certify circuit minimality.
