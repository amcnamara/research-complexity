# A necessary matrix identity on an arbitrarily small open box

**SLACK · author theorem.** Take one split, $t$ selectors and two payload parts of sizes $p,q$. All weights on the complete bipartite graph vary independently in **any** nonempty open box of positive weights with bounded total. No other payload edges are needed. Even with an arbitrary negative summand and free auxiliary variables, every common width $r$ on all translated columns has to realize (3) below with $r$ coordinates. A change in one comparison per selector can impose a matrix constraint repeated across the entire opposite payload part. At width $O(D\log D)$ and balanced sizes, both the row span and the column span in factor space must have dimension $\Omega(D\log D)$, although the ordinary rank is only $O(D)$. This is a requirement on the **same** factors. It does not yet exceed the counting order.

## Rows, winners and columns

Use [the mixture scores](../paired-slack/mixtures.md) at `78a4dee43789f983ea8a8558456de85fb10e7b5c`. Write $n=t+p+q$, $D=n(n+1)/2$, $u$ for the selector count, $y$ for the selector bits, $x$ for the payload bits, $X$ for the $p$ by $q$ weight matrix and $P$ for a fixed penalty strictly larger than every allowed total. Use left labels $a$ and right labels $j$. Assign each edge's weight independently at each selector to its endpoints in arbitrary nonnegative parts. With $`b_{iv}`$ the total received at label $v$ from selector $i$, the row is the linear score on singles and pairs

```math
 w\cdot p(y,x)=P(1-(u-1)^2)+\sum_{a,j}X_{aj}x_a x_j
                         -\sum_{i,v}y_i b_{iv} x_v .                  \qquad (1)
```

Here $p(y,x)$ denotes the binary correlation vector, distinct from the size $p$. With one selector on, the loss is the total weight assigned to selected ends of cut edges. With any other selector count the score is strictly below $P$. Empty payload and one selector attain $P$. The paired table at these prices, for a fixed nonempty real polytope $Q$, uses entries

```math
 P-w\cdot p(y,x)+h_Q(w)-w\cdot z,\qquad z\in Q .                     \qquad (2)
```

One nonnegative factorization must hold on all rows against **all** these columns. One factor vector is fixed per column. Any real lift with $r$ inequalities of the actual sum gives such a factorization by optimal LP duality, using one feasible preimage for each sum, including in unbounded fibers. Equations are free. The same holds for an outer polyhedron containing the sum with exact tested supports. Neither implication needs a lift of $Q$. The all-column requirement allows two columns with the same word and different translations. A rank upper bound only for a prescribed list of one translation per word need not imply this requirement.

Use just those assignments given by a total order of all payload labels at each selector, assigning the whole weight to the later end. A prefix at selector $i$ with only $i$ active always wins. Record the binary data $`A^j_{ia}`$ equal to one if $a$ is earlier than $j$ in that order. Let $\mathcal A$ consist of all different arrays obtained this way. Fix one order tuple per array. Define the map

```math
 M_A:\mathbb R^{p\times q}\longrightarrow\mathbb R^{t\times q},
 \qquad (M_A X)_{ij}=\sum_a A^j_{ia}X_{aj}.
```

Thus the right endpoint totals equal $M_A X$. In particular **any** binary $t$ by $p$ matrix $A$ can be repeated at every $j$ by placing all right labels together at each selector, with the one-set of the corresponding row of $A$ before them. In that case the map is ordinary left multiplication by $A$.

## Subtract the same two columns before varying the weights

Put $d_1=pq$, $d_2=tq$, $d=d_1+d_2$. Identify matrix spaces with Euclidean spaces using any fixed ordering. There are real matrices $U_A$ of size $r$ by $d_1$ and $V_A$ of size $r$ by $d_2$ with

```math
 \begin{aligned}
 V_B^\top U_A&=M_A-M_B &&(A,B\in\mathcal A),\\[0pt]
 (U_A)_{\ell,*}&=0\quad\text{or}\quad(V_A)_{\ell,*}=0
                   &&(A\in\mathcal A,\ 1\le\ell\le r).
 \end{aligned}                                                     \qquad (3)
```

The matrices may have signed entries. Each of their columns lies in the corresponding original span in factor space.

To prove this, for each $A$ vary $X$ throughout the box. The price is affine in $X$. The sets where each vertex of $Q$ maximizes cover the box. Some vertex $z_A$ maximizes at $d_1+1$ affinely independent points $`X_A^0,\ldots,X_A^{d_1}`$, since a finite union of proper affine subspaces cannot cover an open set. No uniqueness is required. Choices for different $A$ need not be related.

Let $f_A(X)$ be the factor vector of a row and $g(c)$ that of a column. For label $B$, selector $i$ and right label $j$ take the columns $c^-,c^+$ with only $i$ active, payload the prefix just before $j$ and the prefix ending at $j$ respectively in the chosen order for $B$ at $i$. Both use $z_B$. Put $g(c^+)-g(c^-)$ in column $(i,j)$ of $V_B$. At every row $A,X$ this subtraction cancels the entire additional deficit, including when $z_B$ is far from optimal there. The change in target slack is

```math
 b_{ij} -\sum_{a:\,B^j_{ia}=1}X_{aj}=\big((M_A-M_B)X\big)_{ij}.
```

Define the linear map $U_A$ by sending each basis vector $X_A^h-X_A^0$ for $1\le h\le d_1$ to $f_A(X_A^h)-f_A(X_A^0)$. This proves the first line of (3), with no regularity assumption on the factors. For the second, the two original columns in every difference for $A$ have zero entries at **all** the chosen rows for $A$. Wherever any such row factor is positive, both original column factors vanish by nonnegativity. This proves the required separation even if some coordinates cancel in the differences.

## Consequences for sharing

For each $A$ let $I_A$ contain the nonzero rows of $U_A$ and avoid the nonzero rows of $V_A$. Even the union of supports of the original sampled row factors is allowed. Then

```math
 |I_A\setminus I_B|\ \ge\ \mathrm{rank}(M_A-M_B)
             =\sum_j\mathrm{rank}(A^j-B^j).                         \qquad (4)
```

Indeed only these coordinates can contribute to $V_B^\top U_A$. This bounds both directed differences. In the repeated case changing even one bit requires at least $q$ coordinates in **each** direction. For general tuples, fixing the left order and choosing each right insertion position independently gives $`|\mathcal A|\ge(p+1)^{tq}`$. Thus $r\ge tq\log_2(p+1)$ even without the numerical distances. The numerical condition depends on independent variation of the weights. When the weights are fixed one cannot take the basis differences in this proof.

Here is another consequence which distinguishes an arbitrary lift from a proposed small dictionary without redundant dimensions. Let $K$ be the span of all columns of all $U_A$ and $L$ the analogous span for $V_B$. Their pairing has rank exactly $d$. Indeed (3) factors through

```math
 X\mapsto (X,M_A X),\qquad Y\mapsto(-M_B^\top Y,Y)
```

and the two resulting families span the whole $d$-space separately. Use the zero array and the repeated arrays with one nonzero bit to see this. Thus there are well-defined surjections $\pi_K,\pi_L$ sending the columns of the original maps to these displayed images. Any dependence on one side maps to a vector orthogonal to the full other side. Their dot products are preserved across sides. Write $e=\dim K-d$, $f=\dim L-d$. Then

```math
 e+f+d\le r,\qquad
 |\mathcal A|\le\sum_{h=0}^{\min(r,e+d_2)}\binom rh,\qquad
 |\mathcal A|\le\sum_{h=0}^{\min(r,f+d_1)}\binom rh .                \qquad (5)
```

The first inequality follows from $\ker\pi_K=K\cap L^\perp$. For the second, restrict $K$ by setting the coordinates outside $I_A$ to zero. Its image under $\pi_K$ contains the graph of $M_A$ by construction. It is contained in that graph because it annihilates all columns of $V_A$ and hence is orthogonal after projection to every $(-M_A^\top Y,Y)$. The restricted space has dimension at least $d_1$, so a basis of at most $e+d_2$ coordinate equations on $K$ determines it and thereby identifies $A$. Count the possible sets of equations. The last inequality follows by interchanging sides and using the complementary coordinates.

For $p,q,t$ proportional to $n$, $`\log_2|\mathcal A|=\Omega(D\log D)`$. At $r=O(D\log D)$ both $e$ and $f$ must be $\Omega(D\log D)$, since subsets of size $o(r)$ have count $`2^{o(r)}`$ by the binomial estimate. More generally, at any polynomial width both excess dimensions cannot be discarded without rechecking (5). No charge for an unknown negative lift appears. The graph argument uses the *separation* in (3), which is more than the ordinary rank calculation.

These are author deductions from the fixed-column numerical test. The rank of the ordinary table in the linear algebra sense is at most $D+1$ by (2). A lift may have many more coordinates in both factor spans. A proof based only on injectivity of the supports or on their total number stops at the counting order.
