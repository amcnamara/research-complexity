# One dictionary on mixtures of low incidence rank

**KERNEL · [slack](../../../../../../OBLIGATIONS.md) · author result on a proper family.** Use exactly the same $L$, [direct rows](../../../../MODEL.md), notation and external premise as in [the price comparison](radial.md). A pure mask has incidence vector $`X\in\{0,1\}^k`$. Fix $b$. Use every mixture in which the incidence vectors of the positive-weight masks span a space of real dimension at most $b$. Also include every segment from the common uniform row to such a mixture.

For $`b=O(\sqrt{\log n})`$, there is one positive $`\gamma`$ with
```math
       \mathrm{rank}_+ [G_x(w)+\gamma T_l(w)]_{w,(x,l)}
             \le 2^{O(b^2)} n^{O(1)}(1+\mathrm{xc}(L)).                \qquad (6)
```
The same bound holds for $A_M$ at one common $M$ by [projection](radial.md#equality-of-orders). The union is over **all** choices of the masks. There can be up to $2^b$ distinct masks. There is no common support, separation of scales, or chamber restriction. All columns including the true losing deficits are retained. No joint table is assumed.

## Finite rows and shared subtractions

There are finitely many possible supports. For each one, intersect its mixture simplex with each closed winning cell of $L$ and retain all vertices of the intersection. On this finite row list one common factorization suffices. Indeed on each intersection the entire table is affine, so convex interpolation gives row factors. The uniform row adds at most one factor and interpolation along its segments is exact by centering. We may restrict to rows with their actual positive supports after taking vertices.

Write $`a=\mathrm{xc}(L)`$. For a rectangle $R$ of the finite rows and the vertices $l$, say that we can subtract $R$ at cost $p$ when for some $`K\ge0`$ the matrix
```math
                 K T-\mathbf1_R
```
has nonnegative rank at most $p$. All copies on columns $`(x,l)`$ are free repetitions. This is an exact identity on the **whole** table.

* We can also subtract a nonnegative product $uv$ supported there at cost $p+2$. If $`u\le U\mathbf1_X`$ and $`v\le V\mathbf1_Y`$ for $`R=X\times Y`$, scale the old identity by $UV$ and add
```math
        (U\mathbf1_X-u)V\mathbf1_Y+u(V\mathbf1_Y-v).
```
  Thus signed products supported on any one such rectangle cost at most $`2p+6`$ after adding a multiple of $T$. Split both signs. Different terms are added, including their multiples of $T$. Positive products always cost one. A restriction of a factorization to a rectangle with zeros outside costs nothing extra. A plain copy of $T$ costs at most $a$.
* Suppose $`f_l`$ is a linear reading nonnegative on the whole normal cone $N_l$ for each of a set of columns. By the same cone alternative as in [the centered proof](../om-kernel-boundary/center.md#inheritance-and-the-common-bill), $`f_l=\sum_j\beta_{lj}(T_j-T_l)`$ with fixed nonnegative coefficients. For a common $`K\ge\max_l\sum_j\beta_{lj}`$, the columns $`K T_l+f_l`$ use the $a$ functions paying $T$. This also holds if $`f_l=0`$ elsewhere. In particular, on a rectangle of strict reversals of **one fixed** reading $f$, with $`f_l=f`$ there and $`f(w)\lt0`$, we can subtract the rectangle at cost at most $3a+1$. Restrict the displayed columns to the rectangle, add $`-f(w)-\epsilon`$ there for a common $`0\lt\epsilon\le\min(-f)`$ on those finite rows, then pay $KT$ on at most two complementary rectangles and divide by $`\epsilon`$. Empty rectangles need no subtraction.

In using signs we need only [the given comparison property](../om-check-inherit/review.md#the-word-rays-and-their-signs). A centered integral reading of pair coefficient norm at most $H_0$ from that proof has a fixed weak sign on the whole cone $N_l$. Here norm means the sum of absolute values. Indeed deleting the least-coordinate slot does not increase it, and the argument there applies to either orientation. No new objective or new copy of the comparison body is used.

## The cost of changing label representatives

Here and below the column data are just choices of finite labels for factorization identities. We use no procedure to select a normalized word. For a binary row quantity and a binary column quantity, the two directions of disagreement are rectangles. We will bound the cost of subtracting each, including for quantities defined in terms of earlier ones.

For a polynomial list of such pairs $`x_i(w),y_i(l)`$, disagreement of **any fixed predicate of their counts** costs at most a polynomial times one plus the maximum earlier cost. Restrict to rectangles of fixed different counts $`s,t`$. On each such rectangle use
```math
  1=\frac{\sum_i x_i(1-y_i)-\sum_i(1-x_i)y_i}{s-t}.                 \qquad (7)
```
Every term restricts a previously priced disagreement. Sum over the polynomially many count pairs giving the requested direction. This also treats conjunctions. We will use a constant number of successive applications.

Represent a row by its probability weights on masks and put $`p_i=\mathbb E X_i`$. Its label types are the distinct binary rows $`(X_i(A))_A`$ across its positive support. For an edge $`e=ij`$ of distinct labels put
```math
 D_e=p_i+p_j-2w_{ij}=\mathbb E (X_i-X_j)^2.
```
Then $D_e=0$ exactly for equal types. At column $l$ fix a weak increasing order of the $D_e$ valid throughout $N_l$. Indeed the centered comparisons $`(r-1)(D_e-D_f)`$ have norm at most $`16(r-1)`$, and the order at an interior point works. Break any identical ties consistently.

Split the row list according to the number $m$ of equal-type edges. There are at most $d+1$ choices. Let $`x_e=\mathbf1_{\{D_e=0\}}`$, and let $y_e$ indicate the first $m$ positions of the column order. For each $e$, both disagreements can be subtracted at cost polynomial in $n$ times $1+a$. This needs care since equal edges can be ordered differently on neighboring chambers.

On $`x_e=0,y_e=1`$ write $`z_f(l)`$ for the indicator that $f$ strictly precedes $e$ in the chosen total order. The denominator in (7) is $`m-\sum_f z_f\ge1`$, depending only on the column. Apply (7) to $`x_f,z_f`$. Each **positive** numerator term has $`x_f=1,z_f=0`$ with $`f\ne e`$. This is a strict reversal since $`D_f(w)=0\lt D_e(w)`$ and $`D_f\ge D_e`$ on the column cone. Subtract these products at the fixed-reading cost, with the column denominator included. Negative numerator terms are added as ordinary nonnegative products. This pays the desired subtraction. For the other direction use the reverse order, the complementary bits and $d-m$ in place of $m$. Edges crossing the cutoff always have strictly different actual readings.

Put $x_{ii}=y_{ii}=1$. Mark a label $j$ if no smaller index is of its type, by testing $`\sum_{i\lt j} x_{ij}=0`$. Use the same expression on column bits. For any $p$ the indicator of being the $p$th marked label is the conjunction of its mark and a prefix count condition. Equation (7) thus pays each disagreement of these indicators at cost $`n^{O(1)}(1+a)`$. A column can have fewer marks than required, in which case the missing indicator is identically zero across label indices.

## A small incidence minor

Work at actual incidence rank $`1\le t\le b`$. A support has at most $2^t$ different types and at most $2^t$ different masks by projection onto independent columns or rows, respectively. For sufficiently large $n$ we have $`2^b\lt k`$, so two distinct labels $c,d'$ have the same type. Use one such pair. Choose $t$ independent label rows among the marked labels and $t$ support masks giving an invertible binary submatrix $B$ on these rows. Split into further row classes by

* $t$, the duplicate pair and the ordered positions of the $t$ chosen marks among at most $2^t$ marks,
* the entries of $B$.

This costs $`2^{O(b^2)} n^{O(1)}`$ classes. In particular, **the actual indices of the chosen marks need not be fixed**. Write $`P_{aj}(w)`$ for the indicator that $j$ is chosen at position $a$ of this minor, and $`Q_{aj}(l)`$ for its column counterpart from the previous section. Each row of either array contains at most one unit entry.

Let $`\Delta=|\det B|`$ and $`d_u=\Delta u B^{-1}`$ for a binary row $`u\in\{0,1\}^t`$. These are integral, with $`\Delta`$ and each absolute entry of $d_u$ at most $`t^{t/2}`$ by row replacement and the determinant bound. Each label $i$ has a type description $`u_i(w)`$ given by its bits on the $t$ chosen masks. On every positive support mask,
```math
                     \Delta X_i=d_{u_i} P X .                         \qquad (8)
```
Indeed the chosen label rows span, and restriction to the invertible minor fixes the coefficients.

For a fixed array $Z$ of the form $P$ or $Q$, consider the following quadratic readings of actual mixtures,
```math
 \begin{aligned}
 F_{i,u,Z}(w)&=\mathbb E(\Delta X_i-d_u Z X)^2,\\[0pt]
 H_{i,u,Z}(w)&=F_{i,u,Z}(w)
         -\frac{F_{i,u,Z}(o)}{D_{cd'}(o)}D_{cd'}(w).
 \end{aligned}                                                        \qquad (9)
```
On our row class the centering term is zero, and at $`Z=P(w)`$ the unique zero among these squares is the actual type description $u_i$. Every different description makes a strictly positive contribution on at least one of the chosen masks.

For fixed $Z$, the differences of (9) have fixed weak signs on every $N_l$. In detail, $`(r-1)F`$ has integer pair coefficients $v$ of norm at most $`(k-1)(t+1)^2 t^t`$, using $`X_i^2=X_i`$ and the incident pair sums. Since $`D_{cd'}(o)=2(k-r)h/(r-1)`$, the integral form
```math
    2(k-r)(r-1)H=2(k-r)v^\top w-(v^\top e)(r-1)D_{cd'}
```
has norm at most $`(2(k-r)+8(r-1))\|v\|_1`$. Twice this bound is $`n^{2+o(1)}`$ for the stated $b$, hence below the supplied $`H_0\ge2n^8`$. Small exceptional sizes are finite and can use the pure rows for $G$ and the original lift for $T$.

For each column and label $i$, some $`v_i(l)\in\{0,1\}^t`$ satisfies
```math
             H_{i,u,Q(l)}-H_{i,v_i(l),Q(l)}\ge0
                     \quad\text{on }N_l\text{ for every }u.           \qquad (10)
```
This follows by the simultaneous weak ordering at an interior point. These are labels for relations among incidence rows. Even an inconsistent $Q$ poses no problem for (10).

### Replacing both indices in a pair

Fix $i$ and distinct descriptions $u,v$. Restrict to the rectangle $`u_i(w)=u,\ v_i(l)=v`$. Equation (10) pays $KT$ plus the left side of (10) on this rectangle, as above. We want to replace $`Q(l)`$ by $`P(w)`$ in that expression. The replacement is a sum of polynomially many signed products, each supported on an already priced disagreement. To see this directly, on the row class the centering terms vanish for **every** $Z$. Expand the square in $F$. Its coefficients are constants times $p_i$ or pair entries, allowing repeated indices with $`w_{ii}=p_i`$. Its dependence on the array entries has degree at most two. For any two slots use
```math
        P_1 P_2-Q_1 Q_2=(P_1-Q_1)P_2+Q_1(P_2-Q_2).
```
Split each single difference into its two directions. Thus after adding a common multiple of $T$ the replacement has cost at most $`n^{O(1)}(1+a)`$. All terms may be restricted to this rectangle.

The resulting row term $`H_{i,u,P(w)}(w)-H_{i,v,P(w)}(w)`$ is strictly negative by (8) and (9), independent of the column. As in the fixed-reading argument, add its excess magnitude over a common positive minimum, fill the complement with plain deficits and rescale. We can therefore subtract **each** rectangle of wrong descriptions at cost $`n^{O(1)}(1+a)`$. This use of finiteness precedes interpolation. It assumes no uniform lower bound for a component weight in the actual continuum.

## All words and losing columns

Group the positive masks of each row by $`z=P(w)X\in\{0,1\}^t`$, giving row weights $`\alpha_z`$. For each group use the binary function
```math
             b_z(u)=\mathbf1_{\{d_u z=\Delta\}}.
```
On that group $`X_i=b_z(u_i(w))`$ by (8). For a word with first two bits $s,t'$ and label bits $`\xi_i`$ put
```math
      j=\sum_i \xi_i b_z(u_i(w)), \qquad
      j'=\sum_i \xi_i b_z(v_i(l)),\qquad \lambda=s-t'.
```
The column integer $j'$ need not encode an actual mask. No price at it is used. For $`f(j)=(\lambda+j)(\lambda+j-1)/2`$,
```math
 \alpha_z f(j)=\alpha_z f(j')+
           \frac{\alpha_z}{2}(j-j')(2\lambda+j+j'-1).                \qquad (11)
```
The first term is one nonnegative product since $j'$ is integral. Each term of $j-j'$ is a signed sum over at most $4^t$ wrong-description rectangles, with the word bit on the column side. The other parenthesis has ordinary product expansion of length $O(k)$ from the two sums. Thus the correction is a sum of $`O(k^2 4^t)`$ signed products of the already treated kind. Adding their multiples of $T$ pays for (11). Summing over all $z$ gives the exact original loss and a multiple of the **same** deficit for every $x,l$. Zero words and changing winning labels are included.

Within each row class sum all multiples, then take a common positive maximum over classes, filling any difference with the same $a$ deficit factors. Stack the row classes. The number of classes, products and individual costs give (6) by interpolation. No coefficient bound or continuity of the factors is required.

## Where chamber interpolation stops

Take the uniform mixture $`w^*`$ omitting one label. It is word-tight since a pair incident to that label has zero frequency. Suppose an actual row $v$ shares **any** winning vertex with $`w^*`$. Its incidence rank must be at least $k-1$.

Indeed the high edges of $`w^*`$ are the pairs on the remaining $k-1$ labels and all other edges are low. For every high edge $i$, low edge $j$ and two high edges $p,q$, the centered forms
```math
                 (w_i-w_j)\ \pm\ k^3(w_p-w_q)
```
are strictly positive at $`w^*`$. Their integer norm is at most $`2+2k^3\le H_0`$. Thus both are nonnegative at $v$. Its high entries have mean $`H\ge h`$ since they dominate the low ones, and are within $`1/k^3`$ of $H$.

On the remaining labels the matrix $`\mathbb E XX^\top`$ has these high off-diagonals and diagonal entries at least $`(k-2)(H-1/k^3)/(r-1)`$ by incident sums. Subtract the matrix with all entries $H$. Each diagonal entry of the difference exceeds the sum of the absolute off-diagonal entries in its row by at least
```math
        \frac{k-1-r}{r-1}h
          -\frac{(k-2)/(r-1)+k-2}{k^3}\gt 0 ,
```
since $`h\ge1/12`$ and $`k\ge9`$. The difference is positive definite, and the subtracted matrix is positive semidefinite. Hence the principal second moment has rank $k-1$, proving the claim for every representation by actual masks.

Only the center of the added segments in (6) can share such a winner when $`b\lt k-1`$. Any other point has the same winners as its low-rank endpoint. In particular no convex combination of the rows in (6) producing $`w^*`$ can interpolate all the deficits exactly. Equality of the support at the average would force every positively weighted point to share a winner there. This obstruction concerns that interpolation argument only.

## Checks and comparison

[Comparisons.lean](Comparisons.lean) verifies the supported-product identity, (7) before division, changing both slots, the margin normalization and twice (11) with nonnegative integer proxy. Lean 4.19.0 with trust zero and warnings as errors reports only `propext`, `Classical.choice` and `Quot.sound`. [checks.py](checks.py) checks 8,308 wrong cutoff positions through five entries, 648 residuals including 567 strict errors at a three-mask minor of determinant magnitude two, and 61,440 integer corrections at $r=3$. The smallest weight ratio in the residual check is $`10^{-100}`$. The checks include repeated slots and missing marks. They do not instantiate the external lift. The geometry, interpolation, factor counts and high-rank obstruction are by hand.

The [earlier union argument (3)](../om-kernel/polygons.md#the-joint-dictionary-on-the-restricted-union) uses prescribed negative choices to correct integer losses on special blocks. Here the negative body is fixed in advance and changes of label representatives are paid through (7)–(10). The [centered basis](../om-kernel-boundary/center.md) and [its review](../om-check-inherit/review.md) provide the only comparison geometry, as in [the precise premise](radial.md#domain-and-premises). The [support subtraction rule](../../reports/2027-01-01-residual.md#2-a-sufficient-condition-using-supports-alone) applies when an appropriate product is available. We give the products for the incidences above. A related count difference occurs in [the earlier threshold comparison](../../../../../../../algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-threshold/comparison.md) and the [Hamming comparison (9)](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/hamming-prior/comparison.md#one-required-rectangle-versus-all-signed-slots). [Hrubeš, Theorems 2.3, 2.5 and Proposition 3.13](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=6) treats subtractions for Hamming cuts and strict rank. Those results do not supply a priced disagreement on the actual centered body's columns just from positivity.

For both notes I compared published records by lexical and semantic queries on signed corrections, positive shifts, common nonnegative factors and Hamming subtractions. I sampled references and citations for arXiv 1204.0957 and 1307.3543 and the publication identifiers 10.1287/moor.2014.0694, 10.1007/s00454-014-9655-9 and 10.1007/s00037-020-00196-6. I used the linked primary statements in [the bounds](radial.md#zero-and-bounded-shifts) and above. The local graph includes arXiv metadata through 29 December 2026, S2AG CS through 10 November with citing years from 2020, Crossref links through July and selected 30 December citation updates. Some reference lists are empty and edition coverage is incomplete. This is an author proof. Independent review and priority are open.
