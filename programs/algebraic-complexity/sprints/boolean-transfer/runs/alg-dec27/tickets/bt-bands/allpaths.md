# A circuit that passes every separated path test

**GRID · formal · candidate.** Work in [model (1)](gap.md). Fix an integer $`a\ge1`$. The following two results use horizontal bands of span one, binary fields throughout, $`Q^{O(1)}`$ binary gates including all work within factors, $`R\le Q^{O(1)}`$, and output degree $`O_a(d)`$ even before cancellation.

1. There is a circuit computing the actual grid parity on **every input of total weight at most $ad$**, with no separate cap per table. This allows large tables at a few vertices.
2. For each $`2\le k\le r`$ one can in addition pass the **summed** matrix test (2) for every placement of vertex-disjoint simple paths of length at least two, with all $Q$ terminal labels, using the same circuit for all placements. This includes every separated placement for either band direction. Nevertheless, if $`a+1`$ is a power of two and $`a+1\le k`$, the constructed circuit errs on an input of weight exactly $`a+1`$ at every vertex.

Here passing the test means that applying the positive sparse filters to the entire path restriction gives the correct identity matrix. It does not require correct values on all sparse settings of the internal path tables. The test retains every equal-label tuple on the two path edges at an internal vertex and fixes all unused edges to a common default, called zero. In particular no labels are permuted between the two path edges. Thresholds and all circuits below are nonuniform.

## Total weight by differences of local caps

For a table $x$ of weight $w$, order its entries and use the [binary position selector](https://github.com/amcnamara/research-complexity/blob/69dc3e1d7a4e89b7a26b022c3b3c84d6483cbd70/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-sparse/barrier.md#interface-and-claim) of cap $j$ and position $`0\le u\lt j`$,

```math
 D_{j,u}(x)_i=x_i\sum_{\ell=u}^{j-1}\binom{\ell}{u}
                e_\ell(x_1,\ldots,x_{i-1}) .
 \qquad (10)
```

Here $`e_\ell`$ is elementary symmetric. For $`w\le j`$ the vector selects the entry in position $u$ among the ones, starting from zero, or is blank. Indeed for $`x_i=1`$ with $b$ earlier ones the coefficient sum counts nested subsets of those $b$ ones, the smaller of size $u$. The count is zero for $`b\lt u`$ and $`\binom{b}{u}2^{b-u}`$ otherwise. The degree is at most $j$. Successive prefix updates $`e_\ell\gets e_\ell+x_i e_{\ell-1}`$ using the old values and fixed linear combinations cost $`O(j^2Q^4)`$ gates for all positions in one table.

For a vector of caps $`j=(j_v)`$, let $`G_j`$ be zero if any cap is zero. Otherwise sum over one position per vertex. For each position choice write $`Y_v=D_{j_v,u_v}(X_v)`$. Multiply the following factors, with $`i_e`$ the coordinate of tuple $i$ at edge $e$.

```math
 \sigma_v=\sum_i Y_{v,i},\qquad
 B_{vw}=\sum_{\ell\in[Q]}
    \left(\sum_{i:i_e=\ell}Y_{v,i}\right)
    \left(\sum_{i:i_e=\ell}Y_{w,i}\right),
 \quad e=vw .
```

Use one $`\sigma_v`$ at every vertex and one $`B_{vw}`$ at every edge. They check the existence and agreement of the chosen entries on the respective slice. Each product has degree at most $`5\sum_v j_v`$. Edges lie in at most two adjacent rows. The vertex factors are important even for choices away from the promise.

For input weights $`w=(w_v)`$ we have $`G_w=Z`$. More strongly $`G_j=G_{j-\mathbf e_v}`$ at this input whenever $`j_v\gt w_v`$, **irrespective of all the other caps**. The common positions at $v$ give identical vectors and the extra position is blank. Here $`\mathbf e_v`$ is the unit vector. Take the sum of mixed differences

```math
 F=\sum_{\substack{t_v\ge1\ \forall v\\[0pt] \sum_v t_v\le ad}}
       \ \sum_{S\subseteq V(G)} G_{t-\mathbf 1_S} .
 \qquad (11)
```

Any summand indexed by $t$ with $`t_v\gt w_v`$ cancels in pairs in the inner sum. When $`\sum_v w_v\le ad`$ the remaining box $`1\le t_v\le w_v`$ telescopes to $`G_w`$ in characteristic two. A zero weight anywhere gives zero. This proves the first result.

The degree is at most $5ad$. Even counting every position choice separately gives at most $`(2(ad)^2)^d`$ products. For each product the prefix work and marginals cost $`O(d(ad)^2Q^4)`$ binary gates. Thus (11) has polynomial dimension and gate cost at $`\log_2 q\ge d^3`$. It is part of the construction for the second result.

## Computing the discrepancy on a whole path test

For a path layout $`\mathcal P`$ let $p$ count its internal vertices and write $`\mathcal L_{\mathcal P}`$ for the product of $`J+H`$ on the internal tables and $J$ on the remaining bits, evaluated as in (2). For this notation use the product definition, without any truncation of its expansion until a degree bound is given. If

```math
 p(k-1)\le(a-1)d,
 \qquad (12)
```

then every evaluation needed by this product lies in the domain of (11). Indeed $`J+H`$ integrates only squarefree weights one through $k$ and hence can use the subset formula with at most $k$ bits enabled. Consequently $`\mathcal L_{\mathcal P}(F)=\mathrm{Id}`$.

For any other layout we will add a correction for the discrepancy $`\mathrm{Id}+\mathcal L_{\mathcal P}(F)`$. This matrix is a sum of at most $`1+(2(ad)^2)^d`$ products of individual path matrices of side $Q$, times scalars. To see this, consider one fixed cap and position term. On a nonpath edge every original tuple with a nonzero bit has the default edge label. Formula (10) has the explicit factor $`x_i`$, so the edge factor reduces to $`\sigma_v\sigma_w`$ on **all** settings of the retained bits. The product now separates over the paths and unused vertices. The filters act independently at each vertex, giving one matrix per path with its two endpoint labels as indices. Unused vertices give scalars. The identity itself is a product of path identities.

We may hardwire these binary matrices. Even arbitrary such matrices cost at most $`O(Q^2)`$ constants and operations per use in a linear or bilinear map. There is no assumption that finding the constants by enumerating the sparse filters takes polynomial time.

## Realizing an arbitrary product of path matrices

Use a separate group of products for each layout violating (12). Treat a path as undirected and fix its endpoint order by row and then column. A layout is counted only once, without choices of ordering or reversal. Take arbitrary binary matrices $`C_i`$ for its paths. We will produce their product on this test and zero on every other path test, while vanishing on all inputs of weight at most $ad$.

### Endpoints and geometry

For a vertex $v$ let $`X_{v,0}`$ be its default tuple bit. If $P$ is an unordered pair of incident edges, write $`X_{v,P,u}`$ for the tuple with common label $`u\ne0`$ on the pair and default elsewhere. Set

```math
 U_v=X_{v,0}+\sum_{P}X_{v,P,1}.
 \qquad (13)
```

Use $`U_v`$ at every unused vertex. At an endpoint use a vector of length $Q$ whose default entry is $`U_v`$ and whose other entries are the tuple bits for that endpoint's one path edge with nondefault label. On the intended test the endpoint vector is its pin times its on/off bit, and unused vertices give their on/off bits. Every endpoint or unused vertex will occur linearly and only once per expanded term.

Internal vertices use only nondefault pair bits on their prescribed pair. For a path with endpoints in the same or consecutive rows, use the bilinear form with matrix $`C_i`$ directly on its endpoint vectors. For a taller path transmit an index from the upper endpoint to the lower through each strictly intermediate row. The actual path supplies at least one internal vertex there. Fix one such vertex per path per row. Routing follows increasing row number even if the original path doubles back.

In each row group the passing paths arbitrarily into sets of at most $k$, filling all but possibly the last group. Use just one of the group's designated internal vertices as its shared table. They are distinct by disjointness. For $s$ shared tables in all rows we have

```math
 s\le p/k+r,\qquad ks\le p+kr\le2d .
 \qquad (14)
```

### Shared tables and adjacent-row factors

Use $`n=\lfloor(Q-1)/k\rfloor`$. Partition the $Q$ possible transmitted indices into at most $`\lceil Q/n\rceil`$ classes of size at most $n$. Sum over a class choice for each tall path. Within its class give every index a distinct code from $1$ through $n$, used unchanged along this path. If $`z,w`$ are its endpoint vectors, the upper endpoint supplies $`\sum_\ell z_\ell C_i(\ell,u)`$ and the lower supplies $`w_u`$ for transmitted index $u$. Thus the sum over $u$ gives the required matrix.

At a shared table carrying $`t\le k`$ paths, allocate disjoint local pools of $n$ nondefault labels per path and $`k-t`$ further nondefault labels for padding. These fit since $`tn+k-t\le kn\le Q-1`$. As in [the selector calculation (6)](selectors.md), the product of one pair bit per code and all padding bits has weight $k$. Supply it once to the preceding row transition and once to the succeeding transition. The filter $`J+H`$ gives one on the product precisely when the two code vectors coincide. Equal vectors use $k$ distinct bits and unequal vectors use more. Thus the test enforces equality of the transmitted indices, even as groups change between rows.

Concretely, a transition multiplies its padding bits by one dot product per path crossing the two consecutive rows. Each dot product sums over that path's index class and uses the corresponding endpoint or pool entries on each side. This is one band function. Before applying the filters it can be computed by summing **separately per path**. After filtering the resulting index expansion contracts to the product of the $`C_i`$ entries. This also counts the case of a single strictly intermediate row.

### Vanishing on low total weight and on other layouts

Mark all $s$ shared tables, then further internal vertices arbitrarily up to a total of

```math
 M=\max\left\{s,\left\lfloor\frac{(a-1)d}{k-1}\right\rfloor+1\right\}.
```

Such vertices exist since (12) fails. Each newly marked vertex uses a monomial on $k$ distinct nondefault pair bits. Every remaining internal vertex uses one nondefault pair bit. These fillers give one under $`J+H`$. Any nonzero expanded product needs at least one enabled bit at every vertex and at least $k$ at each marked vertex. Its total exceeds $ad$. This proves vanishing on the required domain of the first result, without assumptions on the local weight distribution there.

On the test for a different layout, any internal vertex missing from the test or having a different incident pair kills the term, since the construction needs nondefault pair bits. Conversely if there is an extra internal vertex in the test, our expression at this vertex is unused or an endpoint. Single-edge nondefault bits vanish there, and (13) restricts to $`x_0+x_1`$, which gives zero under $`J+H`$. Linearity in that table suffices. Finally the internal vertices with their incident pairs determine the layout, since every path has length at least two and each of its edges is incident to an internal vertex. Thus no different test receives a contribution. This use of (13) allows default labels at either terminal.

### Accounting

Add the products for the discrepancy matrices to $F$. On each intended test the discrepancy cancels its error. Every correction has degree at most

```math
 d+(2k-1)s+(k-1)(M-s)=d+ks+(k-1)M=O_a(d)
```

by (14). There are at most $`2^{2d}`$ layouts by edge subsets, at most $`1+(2(ad)^2)^d`$ matrix products per discrepancy and at most $`\lceil Q/n\rceil^d\le(4k)^d`$ joint class choices per product for sufficiently large $Q$. Every summand costs $`O(dQ^2+dk)`$ gates, including routing, endpoint maps, filler bits and the outer products. Thus all corrections together still cost $`Q^{O(1)}`$ binary gates and total dimension. These are explicit all-input band expressions even though their correctness claims concern only the stated domains and tests.

## Direct failure on the grid

Take $`w=a+1`$ a power of two with $`w\le k`$. At every vertex enable its default tuple and $`w-1`$ tuples differing only on one fixed incident edge of that vertex. Give the extra tuples nonzero labels from disjoint sets on the black and white checkerboard classes. Every extra tuple conflicts with its neighbor, so the true grid value is one.

Each correction vanishes since no nondefault pair bit is enabled. In each term of (11) some cap $`j_v`$ is strictly less than $w$. A zero cap gives zero immediately. For a positive such cap the sum of (10) over entries vanishes for every position, since

```math
 \sigma_v=\sum_{\ell=u}^{j_v-1}
 \binom{\ell}{u}\sum_{b=0}^{w-1}\binom b\ell
 =\sum_{\ell=u}^{j_v-1}\binom{\ell}{u}\binom{w}{\ell+1}=0
 \quad\text{in }\mathbb F_2 .
```

Indeed $`1\le\ell+1\lt w`$ and $`(1+z)^w=1+z^w`$ in this field. The circuit therefore gives zero. The obstruction demonstrated here concerns imposing the summed path identities, even together with bounded average weight. Correctness at all sparse settings of every test would be a stronger requirement. Whether (1) permits evaluation on the full per-vertex promise for some unbounded $`k=O(r)`$ at linear excess remains unresolved.
