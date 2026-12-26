# Column counts force many terms at minimum degree

**Candidate theorem.** Let $`2\le a\le b`$, $h=a-2$ and $`D_0=2b+h`$. One fixed finite signed real list sums to one on all Boolean $a$ by $b$ matrices of independent cells. A term fixes an all-one row, a zero column or either alternating rectangle on two rows and two columns, with arbitrary further literals of either polarity. Merge equal consistent products across labels, delete zero coefficients and charge degree by distinct fixed cells. Write $`\mathcal R`$ for the remaining products fixing at least one all-one row.

At maximum degree at most $`D_0`$, the following holds for **each** weak composition $u$ of $h$ into $b$ parts. Among the products in $`\mathcal R`$ fixing exactly $`2+u_j`$ cells of column $j$ for every $j$, the sum of absolute coefficients is at least one. Thus at degree **exactly** $`D_0`$ the row terms alone have
```math
\text{support}\ \ge N,\qquad
\text{mass}\ \ge N,\qquad
N=\binom{b+a-3}{a-2}.
\qquad (1)
```
This also rules out smaller maximum degree. Neither signs nor large coefficients can beat the support conclusion. The tests need equality only on matrices with nested row neighborhoods and at least one full row.

The [positive partition, (3)–(4)](../ge-order-joint/proof.md#degree-and-count) at `c1507a07aa1b869743f6d0d11779198f17f96f99` attains this degree with
```math
M=\left(\frac{2ab}{a+b}-1\right)\binom{a+b}{a}+2
\le 2a\binom{a+b}{a}
\le \frac{16b^2}{a-1}N
\qquad (2)
```
disjoint unit terms, counting **all** outputs. Indeed the ratio of the two binomial coefficients is $(a+b)(a+b-1)(a+b-2)/(a(a-1)b)$. Hence the four minima of real and integer support and mass are determined to a uniform polynomial factor at minimum degree, simultaneously achieved up to that factor without signs.

In particular for $`b=a^2`$ and $`a\ge3`$, $`N\ge\binom{b}{a-2}\ge a^{a-2}`$. The answer to the proposed uniform $`2^{O(a)}`$ times a fixed polynomial in $b$ bound is **no**. On squares (1) gives $`\binom{2a-3}{a-2}`$ at this cap. The distinction between the degree cap and arbitrary degree matters.

## The functional on a deleted row's complement

Fix $`u_1,\ldots,u_b\ge0`$ integral with sum $h$. Delete a designated row $i$, leaving $m=a-1=h+1$ rows. For any set $E$ of residual cells let $`\Gamma_E(U)`$ be the rows incident in $E$ to a column of $U$, and write $`u(U)=\sum_{j\in U}u_j`$. Set
```math
H_u(E)=1
\quad\Longleftrightarrow\quad
|\Gamma_E(U)|\ge u(U)+1
\quad\text{for every nonempty column set }U .
\qquad (3)
```
Otherwise set $`H_u(E)=0`$. In particular every column must be touched, even when $`u_j=0`$, and the set of all columns must touch every residual row. The complete graph passes.

This is [Postnikov's draconian sequence condition, Definition 9.2](https://arxiv.org/pdf/math/0507163#page=24), applied to the column neighborhoods, with empty neighborhoods expressly excluded. The functional below uses this condition in place of perfect matching in [the earlier test (13)–(15)](../ge-order-rectangles/matching.md#a-functional-on-all-cell-products) at `5a2aeca486130796e2b1f137203e01d8fac027d5`. The following proof of (1) uses only (3).

On the basis of squarefree positive monomials on the residual Boolean cube define a linear functional by $`T_i(x_E)=H_u(E)`$. For a product of positive cells $P$ and negative cells $Q$ its value is
```math
T_i(x_P\bar x_Q)=\sum_{B\subseteq Q}(-1)^{|B|}H_u(P\cup B),
\qquad \bar x_Q=\prod_{e\in Q}(1-x_e).
\qquad (4)
```
This handles mixed refinements, including products fixing the full input.

### Cancellation of alternating rectangles

Suppose $A$ contains $(p,c)$ and $(q,d)$, with $`p\ne q`$ and $`c\ne d`$. The other two corners are $e=(p,d)$ and $f=(q,c)$. Write $A+e$ for adjoining an edge. We claim
```math
H_u(A)-H_u(A+e)-H_u(A+f)+H_u(A+e+f)=0 .
\qquad (5)
```
By monotonicity it suffices to consider $A$ failing and $A+e+f$ passing.

* Both single additions cannot pass. Any deficient set in $A$ would have to contain both columns to gain a neighbor from either addition independently. It already sees both rows.
* Both single additions cannot fail. Otherwise let $U$ fail in $A+e$ and $V$ in $A+f$. To repair $U$, the edge $f$ must add a neighbor, so $`c\in U`$ and $`d\notin U`$. Likewise $`d\in V`$ and $`c\notin V`$. The union sees no new neighbor when both edges are added, because both old corners are present. The intersection sees no new neighbor either. In $A$ the union therefore satisfies the strict inequality of (3), and the intersection has at least its demand even when empty. But
```math
\begin{aligned}
u(U)+u(V)
&\ge |\Gamma_A(U)|+|\Gamma_A(V)| \\[0pt]
&\ge |\Gamma_A(U\cup V)|+|\Gamma_A(U\cap V)| \\[0pt]
&\gt u(U\cup V)+u(U\cap V)=u(U)+u(V).
\end{aligned}
```
The middle bound uses the submodularity of neighborhood size. This proves (5). Grouping by all other optional edges in (4) shows that every alternating rectangle refinement vanishes. In particular the signed weights $`T_i(1_{\{Y\}})`$ on residual atoms $Y$ are supported on nested matrices, since two incomparable rows give an alternating rectangle.

## A common weight on the original inputs

Write $`R_i`$ for the event that row $i$ is all one, identified with its indicator. For a matrix $X$ with such a row define
```math
\lambda_u(X)=T_i(1_{\{X_{-i}\}}),
\qquad X_{-i}=\text{the matrix with row }i\text{ removed}.
\qquad (6)
```
Give all other matrices weight zero. The definition is independent of the choice of winning row. If $i$ and $k$ both win, swapping their labels identifies the two residual matrices, and (3) is invariant under every row bijection. Inserting an all-one row preserves nesting. This is a single signed measure for the entire list. In particular no symmetrization or multiplication of support is needed.

For any nonempty set of rows $I$, use any $`i\in I`$ in (6) throughout the event that all those rows win. Its weight is $`T_i`$ of the product fixing the other $`|I|-1`$ full rows. Condition (3) on all columns forces every residual row to be touched, so the weight is zero unless $I$ is the set of all rows, in which case it is one. Inclusion-exclusion gives
```math
\lambda_u(1)=\lambda_u\left(1-\prod_{i=1}^a(1-R_i)\right)=(-1)^{a+1}.
\qquad (7)
```
All terms outside $`\mathcal R`$ have weight zero. For each $`W\in\mathcal R`$ choose a row $i$ it fixes full. Its weight is exactly (4) on the remaining literals, since its entire event lies within $`R_i`$. The choice may be fixed before varying $u$.

## Reading the column counts

A nonzero summand of (4) requires at least $`1+u_j`$ residual cells in column $j$, by (3) on that singleton. Together with the designated row this requires at least $`2+u_j`$ fixed cells there. They sum to $`D_0`$. With the cap there is no room to omit any cell of $Q$ in (4), and the weight of $W$ is either zero or $`(-1)^{|Q|}`$. Its column counts recover **the whole vector** $u$, regardless of the chosen full row. By (7) the contributing terms have signed total of magnitude one. The disjoint count classes for the $`\binom{b+h-1}{h}`$ weak compositions prove (1).

When $a=2$ the sole composition is zero and the test forces all $2b$ cells in some row product. For any $a$, at the cap a responding residual graph is a spanning tree. Every nonempty collection of columns has at most its number of incident rows plus its own size minus one edges by (3) and the exact column degrees. Applied to the columns of any cycle this excludes a cycle, since the cycle uses equally many rows and columns and each further incident edge can add at most one new row. There are $m+b-1$ edges. Conversely the forest inequality on each collection of columns shows that a spanning tree with those degrees passes (3).

## Additional degree and support

Allow maximum degree $`D_0+s`$ for integral $`s\ge0`$. A term meeting any test has column counts $`2+v_j`$ with all $`v_j\ge0`$ and $`\sum v_j\le h+s`$. It can meet only vectors $`u\le v`$ coordinatewise. Regard $`v_j`$ as the length of a separate list of objects. Taking the first $`u_j`$ objects in each list injects those vectors into the choices of $h$ objects out of at most $h+s$. Consequently
```math
|\mathcal R|\ \ge\ \frac{N}{\binom{h+s}{h}} .
\qquad (8)
```
For $`h\ge1`$ this is at least $`(b/(e(h+s)))^h`$ by the product formula for $N$ and the usual binomial bound. In particular at $`b=a^2`$ even $s=o(b)$ excludes $`2^{O(a)}`$ times any fixed polynomial in $b$ for arbitrary real support and for integer mass. The proof of (8) does not bound arbitrary real coefficients by their support.
