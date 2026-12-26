# A polynomial criterion for every fixed degeneracy bound

[Model and signed stars](stars.md) · [Graph and sign checks](sparse.py)

The matching number controls a [worst case](matching.md). Here is a criterion on the individual graph that also distinguishes trees with growing maximum degree.

Let $G$ be the common graph of omitted pairs on $n$ holes, with $`m=2n`$ rows. Suppose the holes have an ordering in which every hole has at most $D$ **earlier** neighbors, for a fixed $`D\ge1`$. This is the bounded degeneracy assumption, allowing reversal of the usual peeling order. Write $`q_i`$ for the number of **later** neighbors of hole $i$, which can be arbitrarily large. Use natural logarithms and set

```math
\Phi(v)=\sum_i\log(1+q_i v),\qquad
L=\max_{0\le v\le1/2}(\Phi(v)-nv^2).
```

**Claim.** Uniformly over the graphs and such orders,

```math
\log T(G)=\Theta_D(\log n+L). \qquad (22)
```

Consequently, along a sequence of these graphs the exact criterion for polynomial real mass is

```math
\sum_i\log\left(1+q_i\sqrt{\frac{\log n}{n}}\right)=O(\log n). \qquad (23)
```

For a rooted forest one can use parents before children with $`D=1`$, so $`q_i`$ counts children. For a matching (23) reduces to the previous $`O(\sqrt{n\log n})`$ bound on its size. For equally large disjoint stars with centers first, it uses their leaf counts as well.

## Lower bound by extracting stars

Orient every edge forward. Color each edge by the rank of its tail in the list of earlier neighbors of its head. Each of the $D$ color classes has indegree at most one and is a forest, as the latest vertex of any undirected cycle would have two incoming edges. Split each forest by parity of the depth of the edge's tail from its root. In each part a vertex is a center or a leaf or isolated, and each leaf has only one center. This gives at most $`2D`$ forests of vertex-disjoint oriented stars.

Write $`q_{ij}`$ for the number of outgoing edges of $i$ in part $j$. For a maximizer $w$ of $L$ choose a part with

```math
\sum_i\log(1+q_{ij}w)\ge\Phi(w)/(2D).
```

Indeed $`\sum_j q_{ij}=q_i`$ and $`\prod_j(1+q_{ij}w)\ge1+q_i w`$. Discarding all other omitted edges gives a lower bound by source inclusion. This selects a single test independently of the identity.

Use (5) for the stars of this part with at least three leaves. For $`q\ge3`$ and $`0\le v\le1/2`$ their factors satisfy

```math
\frac{1+2qv}{(1+v)^2}\ge1+qv/2.
```

For stars of one or two leaves keep just one edge. On it use the [four-label table (8)](../ge-surplus-pairs/blocks.md) from the earlier matching proof. For completeness its zero-zero entry is one. Entries with exactly one zero or two equal positive labels are $`-1/2`$, and distinct positive labels have weight $`1/2`$. To verify calibration, for a singleton test in the first hole the entry at zero is $`-1/2`$ and the other four comprise one $`-1/2`$ and three $`1/2`$. For a test containing zero and $u$ other labels, the sum at zero is $`1-u/2`$, on each included label it is $`(u-3)/2`$ and on each excluded label $`(u-1)/2`$. For $`0\le u\le4`$ every existing coordinate has modulus at most one, as does the entry at zero plus all positive or all negative remaining entries. This handles every second test. Masses by distinct nonzero count are $`1,-6,6`$. Thus the ratio in (5) for this short star, relative to singletons, is $`1+2v/(1+v)^2\ge1+qv/3`$ for $`q=1,2`$.

Use ordinary singleton blocks on the other holes. The private labels number at most $`2n-2`$ if there is a large star. If every star is short and there is an edge, replace one pair by two always-empty holes with unit weight, saving four labels. This changes its ratio to $`(1-v)^2/(1+v)^2`$, losing at most a fixed factor on $`[0,1/2]`$. With no edges $`L=0`$ and uniform maps suffice. The joint injection and row deletion of (5) now work unchanged.

Take $`\lambda=1/(12D)`$, and integrate (5) over $`[\lambda w,\lambda w+1/(4n)]`$, contained in $`[0,1/2]`$. The log of the product of star ratios is at least $`\lambda\Phi(w)/(6D)-O(1)`$ by concavity of the logarithm. The base factor contributes at least $`-2n\lambda^2 w^2-O(1)`$ in the log. Since $`\lambda/(6D)=2\lambda^2`$, the test gives $`\log T(G)\ge 2\lambda^2 L-O(1)`$. Independently $`T(G)\ge n^2`$ by uniform maps. This proves the lower side of (22).

## A count for legal repeated marks

For any row $u$ and a clique $S$ in the **omission** graph write $`X_{u,S}`$ for the indicator that the row contains every mark in $S$. Sum over all cliques with at least two vertices and least vertex $i$,

```math
K_{ui}=\sum_{S:\min S=i}(-1)^{|S|}X_{u,S},
\qquad K_i=\sum_{u=1}^m K_{ui}. \qquad (24)
```

The clique size is at most $`D+1`$. Given $i$, choose its later neighbor that is last in the clique and then a subset of that vertex's earlier neighbors. Thus the sum for $`K_{ui}`$ has at most $`2^D q_i`$ terms. On a row whose marked set is a clique, $`K_{ui}`$ indicates that $i$ is marked and there is a later mark. Indeed the alternating sum over nonempty subsets of the later marks is one whenever any exist. This counts a marked row of size $`a\ge1`$ exactly $`a-1`$ times, including triangles.

Let $`a_j`$ be the number of marks in hole $j$. The expression

```math
B=m-\sum_j a_j+\sum_i K_i
```

has a column expansion of price $`n^{O_D(1)}`$. To see this expand row by row into multilinear monomials after subtracting that row's empty indicator. On inputs whose marked set is a clique the difference vanishes. Hence every coefficient on a clique, including the empty clique, is zero by induction over its subsets. To keep the price polynomial one must also avoid expanding the empty indicator into all monomials. Instead retain that indicator as a source. Partition nonclique rows by the first mark that makes the marked prefix a nonclique, and the precise earlier marked set. There are at most $`n\sum_{j=0}^{D+1}\binom nj`$ such prefixes, each forcing an available within-row pair. Multiply by the original row contribution to $B$ of polynomial ordinary price. Together with the empty indicator these masks represent the row contribution on every input.

The same idea gives a polynomial column price for $`K_i(K_i-1)`$. Products in two distinct rows have the two marks at $i$ and are collision columns. In one row expand $`K_{ui}^2-K_{ui}`$ by (24) and merge equal multilinear terms. All terms supported on cliques vanish by the preceding subset argument since $`K_{ui}`$ is Boolean there. Each remaining term has a retained pair and the initial expansion has polynomial cost.

## Replacing a row sum by ordinary cubes

For a vector of signs $`\epsilon`$ on the rows let $`g_\epsilon(j)`$ indicate that all marks in hole $j$ occur at positive signs, minus the corresponding indicator for negative signs. Both conditions are negative literal cubes. The difference is zero for an empty hole and is the row sign for a singleton hole.

For a clique $S$ of size at least two take independent uniform sign vectors $`\epsilon_j`$ for $`j\in S\setminus\{i\}`$ where $`i=\min S`$. Give $i$ their pointwise product as its sign vector. Set

```math
U_S=\mathbb E\prod_{j\in S} g_{\epsilon_j}(j).
```

The ordinary charge is at most $`2^{|S|}`$. When each of these holes has at most one mark, this equals $`\sum_u X_{u,S}`$. Empty holes kill both sides, and otherwise independence gives the product of equality indicators for each other row label with that at $i$.

The difference has a polynomial collision expansion on the full board. For each of these holes the event of at least two marks partitions into at most $`\binom m2`$ cubes by the first two marked rows. Use one minus the product of the complements of these events for their union. Expanding this union costs at most $`(1+\binom m2)^{D+1}`$ with a collision in every surviving term. Multiplying the difference by this union changes nothing. The difference has ordinary cost at most $`2^{D+1}+m`$, so the resulting column price is polynomial for fixed $D$.

Let $`\widehat K_i`$ replace each $`\sum_u X_{u,S}`$ in $`K_i`$ by $`U_S`$. It follows that

* $`\widehat K_i`$ has ordinary cost at most $`C_D q_i`$,
* $`\widehat K_i-K_i`$ has polynomial collision cost.

In contrast, directly using $`K_i`$ inside every factor of a product would leave an unwanted factor $m$ in each ordinary cost estimate.

## An identity on every board

Use $`0\le x\le1`$, $`v=1-x`$ and local functions

```math
p_j=1-v\mathbf1_{a_j=0},\qquad
g_i=1-v\widehat K_i .
```

Their ordinary prices are at most $`1+v`$ and $`1+C_Dq_i v`$. Their derivatives with respect to $x$ satisfy

```math
\begin{aligned}
x p_j'-(1-a_j)p_j&=(a_j-1)_+,\\[0pt]
x g_i'-K_i g_i
 &= (1+v(K_i-1))(\widehat K_i-K_i)+vK_i(K_i-1).
\end{aligned}\qquad (25)
```

The first defect counts marks after the first in the same hole by collision columns. The second has polynomial column cost by (24) and the two correction bounds above. Multiplication by $`K_i`$ in this one defect uses its direct polynomial ordinary price.

Differentiate $`x^n\prod_j p_j\prod_i g_i`$ and integrate from zero to one as in [the paired identity (3)](../ge-surplus-pairs/upper.md). The endpoints are zero and one on every board. After taking out $`x^{n-1}`$ the derivative gives $B$ times the full product of local functions, plus each defect (25) times the product omitting that local function. Indeed $`n+\sum_j(1-a_j)+\sum_i K_i=B`$. This gives an exact identity using only the stated columns.

All averages are finite. Products of ordinary cubes with columns either vanish or preserve their sources. Integrating each coefficient and using the individual charge bounds gives

```math
T(G)\le n^{O_D(1)}
 \int_0^1(1+v)(1-v^2)^{n-1}\prod_i(1+C_Dq_i v)\,dv . \qquad (26)
```

The masks have degree at most $`2n^2`$. Each sign average uses $`O_D(n)`$ fair bits, so taking at most $n$ such factors gives $`2^{O_D(n^2)}`$ unmerged terms. Expansion and integration of the degree-$`O(n)`$ polynomials take $`2^{O_D(n^2)}`$ bit operations with a common denominator dividing a power of two of $`O_D(n^2)`$ bits times $`(3n)!`$. Individual absolute coefficients are at most the right side of (26) and have $`O_D(n^2)`$ bits even after merging. A suitable order can be found by repeatedly taking a vertex of degree at most $D$ last, since every induced subgraph inherits such an order.

Increase $`C_D`$ to at least one. By concavity $`\sum_i\log(1+C_D q_i v)\le C_D\Phi(v)`$. With $`\alpha=1/(2C_D)`$ and $`0\le v\le1`$,

```math
L\ge\Phi(\alpha v)-n\alpha^2 v^2
 \ge\alpha\Phi(v)-n\alpha^2 v^2 .
```

Hence $`C_D\Phi(v)-nv^2/2\le2C_D^2 L`$. Since $`n-1\ge n/2`$ for $`n\ge2`$, (26) proves the upper side of (22).

Finally let $`\tau=\sqrt{\log n/n}`$, eventually at most $`1/2`$. If $`L=O(\log n)`$ then $`\Phi(\tau)\le L+\log n`$. Conversely if $`\Phi(\tau)\le A\log n`$, monotonicity bounds $`\Phi`$ up to $`\tau`$, and concavity gives $`\Phi(v)\le(v/\tau)A\log n`$ beyond it. Subtract $`nv^2=(v/\tau)^2\log n`$ and maximize the resulting quadratic. This proves (23). The constants in (22) may depend on $D$, so this is not a uniform sufficiency criterion when the degeneracy grows.

## Finite verification

For [the integrated check](sparse.py) one can sum the sign masks without enumerating the whole sign space. Let $`A_j`$ be the marked rows in hole $j$ and $`b=|\bigcap_{j\in S}A_j|`$. Expanding the two sign tests in $`g_\epsilon(j)`$ leaves only the odd subsets of $`A_j`$, with coefficient $`2^{1-|A_j|}`$ per sign monomial. In the expectation for $`U_S`$ every participating hole must select the same subset as the least hole, by independence. Thus $`U_S=0`$ for $`b=0`$, and otherwise

```math
U_S=2^{b-1}\prod_{j\in S}2^{1-|A_j|}.
```

This also exhibits a failure of using $`U_S`$ as the exact count on arbitrary inputs. For two holes with marked row sets $`\{1,2\}`$ and $`\{1\}`$ the proxy is $`1/2`$ and the actual coincidence count is one. The first hole supplies the collision.
