# Many edges of one exposed face must change many incident coordinates together

**Supervisor test · convolution-dec31 · 1 January 2027.** The [price-mixture test](2027-01-01-price-mixtures.md) at `5cb26f97436ee5a16be9c8e44627db583e8f5ff2` forced exponentially many projected vertices. A permutahedron on pairs met that count. The stronger requirement below excludes that control even together with the two [earlier sections](2027-01-01-complete-columns.md) and arbitrary additions with only additive readings on the labels. It uses convex combinations of one order array's prices.

The requirement concerns the changes along edges at a common price. For each bit, allow a separate list of low-dimensional spaces to describe the changes on its incident pair coordinates. At polynomial positive cost, **one negative winning face contains exponentially many edges, each outside the prescribed spaces at linearly many bits**. The lists can be exponential. At the end a different negative body with only $O(D)$ inequalities passes this particular requirement for all choices of signs in the fixed test. The [faces and slack questions](../../../../../OBLIGATIONS.md) remain open beyond counting order.

## Statement and order of choices

Use $`D=n(n+1)/2`$, $`r=\lfloor n/12\rfloor`$ and $`k=3r`$ as in [the two-part restriction](../tickets/cv-target-rows/rows.md#a-single-face-with-two-families-of-tests), `75ff62e0`. Fix one edge, layout and order array. Use the displayed bit coordinates after [edge normalization](../tickets/cv-target-rows/facets.md#extension-at-the-prescribed-edge), transporting directions by its linear part. The last $k$ bits are the subset labels. For each $r$-set $C$ of those labels take a price $u_C$ with the normalized target losses in [the previous test](2027-01-01-price-mixtures.md#one-table-and-one-order-array). Choose the extensions as specified below, before the negative body is given.

As before, the width $b$ is the number of common nonnegative column functions needed to factor
```math
     h_{C_n}(w)-w(x)+h_Q(w)-w(q),\qquad
     x\in X,\quad q\in Q,\quad w\in\mathrm{conv}\{u_C\}.              \qquad (1)
```
Here $X$ consists of the original displayed words in moment coordinates. A real lift of $`R=C_n+Q`$ with $b$ inequalities supplies such a factorization by taking one preimage for every column and applying supporting multipliers. The full problem charges the negative lift too. It allows arbitrary redesign, free equations and unbounded fibers, with compact images, all signed objectives and all ties. Our lower tests use only (1).

Use sufficiently large $n$ and the following conservative sizes,
```math
    t=\lfloor r/40000\rfloor,\qquad m=16t,\qquad
    H=\lfloor m/8192\rfloor,\qquad d=\lfloor H/512\rfloor .
```
Mark $m$ disjoint pairs of physical labels $`i^+,i^-`$. For either member $a$ of pair $j$ the **star** of a direction $e$ is the vector of its actual pair-coordinate changes $`e_{a,i^+},e_{a,i^-}`$ for $`i\ne j`$. At each member independently prescribe at most $`2^{H/8}`$ real linear spaces of dimension at most $d$ in this star space. Include zero in the union, using the zero space for an empty list. The lists may depend on $Q$ and its entire edge set.

**Claim.** There is one mixture $w$ such that the face $`F=Q^w`$ has a linear image with at least
```math
       L=\frac{2^t}{M_b(t)}\quad\hbox{vertices},\qquad
       M_b(t)=\sum_{\substack{0\le j\le t\\[0pt]3^j\le b\,2^j}}\binom tj.       \qquad (2)
```
Every edge of $F$ changing that image misses the prescribed union on at least one member of each of at least $H$ different pairs. Hence at least $`L-1`$ actual edges have this property. For $`b\le n^c`$ with fixed $c$ this gives $`2^{t-O_c(\log^2 n)}`$ edges. They need not be parallel to distinct lines. The face and image may depend on the lists. If no edge can have this property, one point suffices in that image and $`b\ge(3/2)^t`$.

## Padded prices

Reserve $r$ filler labels, always set to zero in the tested columns. Use the other $2r$ positions for the marked pairs, a pin always set to one and auxiliary labels. Set the mode to $`d_{\rm mode}=1`$ and $`x_1=0,x_2=1`$. For a set $S$ of at most $r$ nonfillers let $w_S$ average $u_C$ over uniform padding of $S$ to size $r$ by fillers. Its loss on this column with active labels $V$ is
```math
            g(|S\cap V|),\qquad g(j)=(j-1)(j-2)/2.
```
All prices have a common target winner, so target deficits mix linearly.

Use the given [single and pair coefficients](2027-01-01-witness-vertices.md#checking-the-condition-on-the-two-part-face) on the ambient coordinates. The terms depending on $C$ in the loss are
```math
        \sum_{i\in C}(x_1v_i-x_2v_i)+\sum_{i\lt j,\ i,j\in C} v_i v_j .
```
All other terms on the face have a fixed affine extension. These extensions can be made valid simultaneously by adding a sufficiently large common multiple of an exposing loss for the displayed face. There are finitely many outside vertices and all have strict exposing loss. This is an existence argument using supporting prices. We do not require the extended normals to define ambient facets.

Consequently for every direction $e$ the reading has the form
```math
            w_S(e)=c_0-\sum_{i\in S}l_i+\sum_{\{i,j\}\subseteq S} B_{ij}.      \qquad (3)
```
Indeed a particular filler has inclusion probability $`(r-|S|)/r`$ and two distinct fillers have joint probability $`(r-|S|)(r-|S|-1)/(r(r-1))`$. The singleton filler contribution is affine in the size. The mixed contribution for a selected nonfiller is affine in the size times its membership. Thus $`B_{ij}=-e_{ij}+a_i+a_j+a_0`$ for quantities independent of the other index. In particular alternating across the two signs of each of two positions cancels the padding. The proof also applies to any extensions giving (3) and this cancellation on the directions in question. An arbitrary list of unrelated ambient extensions need not do so.

## A fixed family of columns with sparse checks

We adapt [the binary fiber argument](../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-geometry/selection.md) at `fbddb384f005e8feefaa83611ad14cb7a2d0e64c`. We need the following two extra bounds to limit the number of labels and to handle signed readings with a nonzero right side.

There is a nonnegative integral $`t\times m`$ matrix $A$ of column sum eight with every $H$ columns independent and with row sums $D_s$ satisfying $`\sum_s D_s^2\le2064m`$. Indeed use the cited eight independent throws per column. A dependent set of $j$ columns with all dependency coefficients nonzero occupies at most $`4j`$ rows since one isolated occurrence is impossible. For $`1\le j\le H`$ the union bound is
```math
   \binom mj\binom t{4j}(4j/t)^{8j}
   \le \left[\mathrm e^5\,4^4(m/t)^4(j/m)^3\right]^j\le16^{-j}.
```
The expected sum of squared row sizes is at most $`8m(1+8m/t)=1032m`$. Markov's inequality and the sum of the failure probabilities give the simultaneous choice.

Keep words $`x\in\{0,1\}^m`$ of weight $6t$. There are at least $`2^{14t}/(16t+1)`$, by moving $2t$ steps from the central binomial coefficient, each retaining at least half. There are at most $`\prod_s(1+D_s)\le129^t`$ values of $Ax$. Hence one fiber $`Ax=f`$ shatters $t$ positions by Sauer–Shelah, since $`2^{14t}/((16t+1)129^t)\gt (16\mathrm e)^t`$ eventually. Put $`h=2f-A\mathbf1`$. Its entries sum to $`-2m`$ and its squared norm is at most $`2064m`$. Cauchy gives at least $`m/516`$ nonzero entries. Therefore
```math
 A\,\mathrm{diag}(\sigma)\,z=h\lambda,\qquad z\ne0,\quad
 \sigma\in\{-1,1\}^m
 \quad\Longrightarrow\quad |\mathrm{supp}(z)|\ge H.                \qquad (4)
```
For zero right side use independence. Otherwise each column affects at most eight rows, so the support is at least $`m/4128`$.

### Which masks are tight

Use physical plus and minus bits with complementary values. For sign $`\sigma_i=1`$ the plus bit equals $x_i$, and for the other sign it equals $`1-x_i`$. The position taking value $x_i$ will be called the original position. The signs will be chosen once, after the lists. The fiber and all label locations precede them.

In row $s$ regard the $D_s$ occurrences of bits as distinct, in a fixed order, even for repeated bits. For occurrence $o$ put a label for each $`1\le j\le f_s`$ whose value indicates that $o$ is the $j$-th one. This is just a choice of columns from the full displayed cube. The number of auxiliary labels is at most $`\sum_s D_s^2`$. Thus $`2m+1+2064m\le2r`$ nonfillers suffice. Set unused positions to zero.

Each of the following sets $T$ has exactly one active label.

* At one occurrence take its auxiliary labels and the complement of its original position.
* For one ordinal $j$ take its labels across all occurrences of that row.

Retain $T$, its union with the pin, and its union with any one physical member of the marked pairs. Also retain the pin alone and with any one other nonfiller, each complementary pair alone and with any one other nonfiller. Every retained mask has one or two hits, so has zero deficit on every selected column. All fit in $r$ places since $`D_s\le8m`$. There are only $`O(n^2)`$ different such masks even in the union over all signs. An occurrence set depends on one sign and an ordinal set on none.

## What a surviving edge must satisfy

Choose $w$ as a generic positive average of the retained $w_S$. For every edge direction $e$ of $Q$ orthogonal to $w$, (3) vanishes on **every** retained mask. Indeed, for any one direction that violates this conclusion, orthogonality cuts out a proper hyperplane of weights or has no solutions. Avoid the finitely many such sets. In particular the assertion applies to every edge of $F$. This step takes place entirely in the stated convex hull.

Set $`B_{ii}=l_i`$ and use symmetric entries. Write $p$ for the pin. The following are linear equalities on an edge. No sign or probability interpretation of its coefficients is assumed.

1. The pin and its pairs give $`l_p=c_0`$ and $`B_{ip}=l_i`$. For each physical pair $j$ its own mask and the one with the pin give $`l_{j^+}+l_{j^-}=c_0`$ and $`B_{j^+j^-}=0`$. Inserting any other $i$ gives $`B_{i,j^+}+B_{i,j^-}=l_i`$. This holds on the two members too by the diagonal convention.
2. Insert the pin in $T$ to get $`\sum_{i\in T}l_i=c_0`$. Inserting a member $a$ of pair $j$ outside $T$ gives $`\sum_{i\in T} B_{ia}=l_a`$. At least one member is outside. Subtract from the total to get the same conclusion for the other member, even if it was present.
3. For fixed $a$, the occurrence equality thus expresses the reading $`B_{i,a}`$ at an original position $i$ as the sum of the readings at its occurrence labels. Each ordinal sums to $l_a$. Summing across occurrences gives $`\sum_i A_{si} B_{\mathrm{orig}(i),a}=f_s l_a`$.

Let $`y_j=l_{j^+}-l_{j^-}`$ and put
```math
 Y_{ij}=B_{i^+,j^+}-B_{i^+,j^-}-B_{i^-,j^+}+B_{i^-,j^-}.
```
Then $`Y_{jj}=c_0`$. The off-diagonal entries are the negative of the same differences on the **physical** pair coordinates by (3). Subtracting the two column equations in step 3 and doubling gives
```math
              A\,\mathrm{diag}(\sigma)\,Y=h y^\top .               \qquad (5)
```
Indeed twice the difference read on the original member of pair $i$ is $`\sigma_iY_{ij}+y_j`$.

For every subset $J$ of the shattered positions let $S_J$ consist of their original members for $`i\in J`$. Map $F$ by the list of $w_{S_J}$, calling the map $P$. If an edge changes $P$, then $`Y\ne0`$. Otherwise $`c_0=0`$ and (5) gives $`y=0`$ since $`h\ne0`$. All physical $l_i$ then vanish. Every two-by-two block across different marked pairs has zero row sums, column sums and alternating difference, so vanishes. Equation (3) would vanish on every $S_J$. By (4) each nonzero column of $Y$ has at least $H$ nonzeros, and by symmetry there are at least $H$ such columns.

## One sign choice against all the lists

Suppose both stars at pair $j$ are covered. For a fixed choice of their two spaces, the off-diagonal entries of $`Y_{\cdot j}`$ belong to a space of dimension at most $2d$ by taking alternating differences. Allow its diagonal and $y_j$ freely. Thus $`(Y_{\cdot j},y_j)`$ lies in one of at most $`2^{H/4}`$ spaces of dimension $`s\le2d+2\le H/128`$. These spaces are fixed **before** $\sigma$.

Fix any such space of pairs $`(z,\lambda)`$. Under independent fair signs the probability of any solution of (4) in it with $`z\ne0`$ is at most
```math
   2^{-H}\left(\sum_{i\le s}\binom mi\right)
            \left(\sum_{i\le s}\binom{2H}i\right).                 \qquad (6)
```
Here the first sum bounds the number of supports of $z$. For any vector, a basis chosen among its vanishing coordinate forms, restricted to the given space, determines the whole zero set by span. Fix one possible support of size at least $H$ and take its first $H$ positions $I$. Reveal all signs off $I$. The columns of $A$ indexed by $I$ are independent. A left inverse of that submatrix applied to the remaining equation fixes
```math
          \sigma_i z_i=L_i(z,\lambda)\quad (i\in I)
```
for fixed linear forms $L_i$. Among the $2H$ forms $`L_i\pm z_i`$ exactly one for each $i$ must vanish at a solution, since $`z_i\ne0`$ on $I$. Its pattern determines every unrevealed sign. The same basis count proves the second factor in (6). This allows the real vector to depend arbitrarily on the signs.

The product of the two sums is at most $`2^{H/3}`$ for all large sizes. Indeed $`m/H\le2^{14}`$ and the usual binomial estimate $`(\mathrm e N/s)^s`$ for each sum, evaluated at $`s=H/128`$, gives log base two at most $`33H/128`$. The zero-dimensional case is empty. Thus $`m\,2^{H/4}2^{-2H/3}\lt 1`$ eventually. Fix signs avoiding all these events at once. At every nonzero column of $Y$ one or both of its two physical stars must escape. This proves the simultaneous assertion for all changing edges.

## Why there are many such edges

Choose one preimage in $F$ per vertex of $P(F)$. For each $J$ at least one of these points maximizes $w_{S_J}$ on $F$. That point wins on $Q$ at $`(1-\epsilon)w+\epsilon w_{S_J}`$ for every sufficiently small positive $\epsilon$, by finite gaps. The mixture needs no uniform gap independent of $Q$. On the selected words the target deficit at this price is
```math
                  \epsilon\, g(|J\cap X'|),
```
where $X'$ is the set of ones on the shattered positions. Take one word for each $X'$ and use it for all rows. The [one-point count](2027-01-01-price-mixtures.md#a-necessity-after-redesign) uses only this scaled identity. Each chosen negative point can serve at most $`M_b(t)`$ of the $`2^t`$ sets $J$. This proves (2). If all $J$ use a single point, the full trace gives $`3^t\le b\,2^t`$ by the same rectangle proof. Finally the edge graph of $F$ is connected. Delete the edges changing $P$. Each remaining component has constant image and there are at least as many components as projected vertices. Thus at least $`L-1`$ edges were deleted.

## Two costs that separate the implications

### The pair control and convex hulls

For the [pair permutahedron](2027-01-01-price-mixtures.md#two-controls-on-what-this-can-imply), there are only polynomially many possible edge lines. On an exposed face of a permutation hull the tied blocks permit exchanges, whose differences span the face directions. On an image edge at least one such exchange has nonzero image and gives its direction. One line per star reading therefore covers all edges with polynomial lists. The theorem forces $`b\ge(3/2)^t`$ on the mixed table for this body even though the previous vertex count passed.

The argument works simultaneously on any finite collection of components if the lists cover the relevant stars of all their edges. Choose one generic average for all components. Each exposed component then projects to a point. So does their sum. In their convex hull there can be at most as many projected vertices as components, say $N$. In this case
```math
                      N b\ge(3/2)^t .                              \qquad (7)
```
Indeed use the same $N$ points and all chosen word columns at each. Their $Nb$ rectangles cover every disjoint entry and avoid every single hit. A component on which differences have only additive readings on the masks has zero alternating differences and obeys the same point conclusion by (5). This does not require sparse physical stars on that component.

The [two earlier controls](2027-01-01-common-payment.md#two-sections-of-a-common-addition) $`Z_0,Z`$ can also be added. Include a single **unaveraged** mask consisting of the pin and $`r-1`$ fillers in the tight list. At this price both controls have a unique winner. Put the generic average sufficiently close to it to preserve those winners. All the preceding vanishing identities still hold because the other retained masks keep positive weights. Adding either control merely translates the exposed face. This is a lower bound on the positive width for these specified negative bodies. It does not make the additions free.

For comparison the [widening box](../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/edges.md#4-what-the-edge-test-can-miss) at `a679ed13` has $2D$ inequalities and exponentially many edge lines. It is the convex hull of two boxes with only coordinate edge lines. Thus (7) applies with $N=2$ even though counting its global edge directions fails.


### One negative body meets the face requirement cheaply

Fix the layout, order array, locations, padding and matrix above. Let # Many edges of one exposed face must change many incident coordinates together

**Supervisor test · convolution-dec31 · 1 January 2027.** The [price-mixture test](2027-01-01-price-mixtures.md) at `5cb26f97436ee5a16be9c8e44627db583e8f5ff2` forced exponentially many projected vertices. A permutahedron on pairs met that count. The stronger requirement below excludes that control even together with the two [earlier sections](2027-01-01-complete-columns.md) and arbitrary additions with only additive readings on the labels. It uses convex combinations of one order array's prices.

The requirement concerns the changes along edges at a common price. For each bit, allow a separate list of low-dimensional spaces to describe the changes on its incident pair coordinates. At polynomial positive cost, **one negative winning face contains exponentially many edges, each outside the prescribed spaces at linearly many bits**. The lists can be exponential. At the end a different negative body with only $O(D)$ inequalities passes this particular requirement for all choices of signs in the fixed test. The [faces and slack questions](../../../../../OBLIGATIONS.md) remain open beyond counting order.

## Statement and order of choices

Use $`D=n(n+1)/2`$, $`r=\lfloor n/12\rfloor`$ and $`k=3r`$ as in [the two-part restriction](../tickets/cv-target-rows/rows.md#a-single-face-with-two-families-of-tests), `75ff62e0`. Fix one edge, layout and order array. Use the displayed bit coordinates after [edge normalization](../tickets/cv-target-rows/facets.md#extension-at-the-prescribed-edge), transporting directions by its linear part. The last $k$ bits are the subset labels. For each $r$-set $C$ of those labels take a price $u_C$ with the normalized target losses in [the previous test](2027-01-01-price-mixtures.md#one-table-and-one-order-array). Choose the extensions as specified below, before the negative body is given.

As before, the width $b$ is the number of common nonnegative column functions needed to factor
```math
     h_{C_n}(w)-w(x)+h_Q(w)-w(q),\qquad
     x\in X,\quad q\in Q,\quad w\in\mathrm{conv}\{u_C\}.              \qquad (1)
```
Here $X$ consists of the original displayed words in moment coordinates. A real lift of $`R=C_n+Q`$ with $b$ inequalities supplies such a factorization by taking one preimage for every column and applying supporting multipliers. The full problem charges the negative lift too. It allows arbitrary redesign, free equations and unbounded fibers, with compact images, all signed objectives and all ties. Our lower tests use only (1).

Use sufficiently large $n$ and the following conservative sizes,
```math
    t=\lfloor r/40000\rfloor,\qquad m=16t,\qquad
    H=\lfloor m/8192\rfloor,\qquad d=\lfloor H/512\rfloor .
```
Mark $m$ disjoint pairs of physical labels $`i^+,i^-`$. For either member $a$ of pair $j$ the **star** of a direction $e$ is the vector of its actual pair-coordinate changes $`e_{a,i^+},e_{a,i^-}`$ for $`i\ne j`$. At each member independently prescribe at most $`2^{H/8}`$ real linear spaces of dimension at most $d$ in this star space. Include zero in the union, using the zero space for an empty list. The lists may depend on $Q$ and its entire edge set.

**Claim.** There is one mixture $w$ such that the face $`F=Q^w`$ has a linear image with at least
```math
       L=\frac{2^t}{M_b(t)}\quad\hbox{vertices},\qquad
       M_b(t)=\sum_{\substack{0\le j\le t\\[0pt]3^j\le b\,2^j}}\binom tj.       \qquad (2)
```
Every edge of $F$ changing that image misses the prescribed union on at least one member of each of at least $H$ different pairs. Hence at least $`L-1`$ actual edges have this property. For $`b\le n^c`$ with fixed $c$ this gives $`2^{t-O_c(\log^2 n)}`$ edges. They need not be parallel to distinct lines. The face and image may depend on the lists. If no edge can have this property, one point suffices in that image and $`b\ge(3/2)^t`$.

## Padded prices

Reserve $r$ filler labels, always set to zero in the tested columns. Use the other $2r$ positions for the marked pairs, a pin always set to one and auxiliary labels. Set the mode to $`d_{\rm mode}=1`$ and $`x_1=0,x_2=1`$. For a set $S$ of at most $r$ nonfillers let $w_S$ average $u_C$ over uniform padding of $S$ to size $r$ by fillers. Its loss on this column with active labels $V$ is
```math
            g(|S\cap V|),\qquad g(j)=(j-1)(j-2)/2.
```
All prices have a common target winner, so target deficits mix linearly.

Use the given [single and pair coefficients](2027-01-01-witness-vertices.md#checking-the-condition-on-the-two-part-face) on the ambient coordinates. The terms depending on $C$ in the loss are
```math
        \sum_{i\in C}(x_1v_i-x_2v_i)+\sum_{i\lt j,\ i,j\in C} v_i v_j .
```
All other terms on the face have a fixed affine extension. These extensions can be made valid simultaneously by adding a sufficiently large common multiple of an exposing loss for the displayed face. There are finitely many outside vertices and all have strict exposing loss. This is an existence argument using supporting prices. We do not require the extended normals to define ambient facets.

Consequently for every direction $e$ the reading has the form
```math
            w_S(e)=c_0-\sum_{i\in S}l_i+\sum_{\{i,j\}\subseteq S} B_{ij}.      \qquad (3)
```
Indeed a particular filler has inclusion probability $`(r-|S|)/r`$ and two distinct fillers have joint probability $`(r-|S|)(r-|S|-1)/(r(r-1))`$. The singleton filler contribution is affine in the size. The mixed contribution for a selected nonfiller is affine in the size times its membership. Thus $`B_{ij}=-e_{ij}+a_i+a_j+a_0`$ for quantities independent of the other index. In particular alternating across the two signs of each of two positions cancels the padding. The proof also applies to any extensions giving (3) and this cancellation on the directions in question. An arbitrary list of unrelated ambient extensions need not do so.

## A fixed family of columns with sparse checks

We adapt [the binary fiber argument](../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-geometry/selection.md) at `fbddb384f005e8feefaa83611ad14cb7a2d0e64c`. We need the following two extra bounds to limit the number of labels and to handle signed readings with a nonzero right side.

There is a nonnegative integral $`t\times m`$ matrix $A$ of column sum eight with every $H$ columns independent and with row sums $D_s$ satisfying $`\sum_s D_s^2\le2064m`$. Indeed use the cited eight independent throws per column. A dependent set of $j$ columns with all dependency coefficients nonzero occupies at most $`4j`$ rows since one isolated occurrence is impossible. For $`1\le j\le H`$ the union bound is
```math
   \binom mj\binom t{4j}(4j/t)^{8j}
   \le \left[\mathrm e^5\,4^4(m/t)^4(j/m)^3\right]^j\le16^{-j}.
```
The expected sum of squared row sizes is at most $`8m(1+8m/t)=1032m`$. Markov's inequality and the sum of the failure probabilities give the simultaneous choice.

Keep words $`x\in\{0,1\}^m`$ of weight $6t$. There are at least $`2^{14t}/(16t+1)`$, by moving $2t$ steps from the central binomial coefficient, each retaining at least half. There are at most $`\prod_s(1+D_s)\le129^t`$ values of $Ax$. Hence one fiber $`Ax=f`$ shatters $t$ positions by Sauer–Shelah, since $`2^{14t}/((16t+1)129^t)\gt (16\mathrm e)^t`$ eventually. Put $`h=2f-A\mathbf1`$. Its entries sum to $`-2m`$ and its squared norm is at most $`2064m`$. Cauchy gives at least $`m/516`$ nonzero entries. Therefore
```math
 A\,\mathrm{diag}(\sigma)\,z=h\lambda,\qquad z\ne0,\quad
 \sigma\in\{-1,1\}^m
 \quad\Longrightarrow\quad |\mathrm{supp}(z)|\ge H.                \qquad (4)
```
For zero right side use independence. Otherwise each column affects at most eight rows, so the support is at least $`m/4128`$.

### Which masks are tight

Use physical plus and minus bits with complementary values. For sign $`\sigma_i=1`$ the plus bit equals $x_i$, and for the other sign it equals $`1-x_i`$. The position taking value $x_i$ will be called the original position. The signs will be chosen once, after the lists. The fiber and all label locations precede them.

In row $s$ regard the $D_s$ occurrences of bits as distinct, in a fixed order, even for repeated bits. For occurrence $o$ put a label for each $`1\le j\le f_s`$ whose value indicates that $o$ is the $j$-th one. This is just a choice of columns from the full displayed cube. The number of auxiliary labels is at most $`\sum_s D_s^2`$. Thus $`2m+1+2064m\le2r`$ nonfillers suffice. Set unused positions to zero.

Each of the following sets $T$ has exactly one active label.

* At one occurrence take its auxiliary labels and the complement of its original position.
* For one ordinal $j$ take its labels across all occurrences of that row.

Retain $T$, its union with the pin, and its union with any one physical member of the marked pairs. Also retain the pin alone and with any one other nonfiller, each complementary pair alone and with any one other nonfiller. Every retained mask has one or two hits, so has zero deficit on every selected column. All fit in $r$ places since $`D_s\le8m`$. There are only $`O(n^2)`$ different such masks even in the union over all signs. An occurrence set depends on one sign and an ordinal set on none.

## What a surviving edge must satisfy

Choose $w$ as a generic positive average of the retained $w_S$. For every edge direction $e$ of $Q$ orthogonal to $w$, (3) vanishes on **every** retained mask. Indeed, for any one direction that violates this conclusion, orthogonality cuts out a proper hyperplane of weights or has no solutions. Avoid the finitely many such sets. In particular the assertion applies to every edge of $F$. This step takes place entirely in the stated convex hull.

Set $`B_{ii}=l_i`$ and use symmetric entries. Write $p$ for the pin. The following are linear equalities on an edge. No sign or probability interpretation of its coefficients is assumed.

1. The pin and its pairs give $`l_p=c_0`$ and $`B_{ip}=l_i`$. For each physical pair $j$ its own mask and the one with the pin give $`l_{j^+}+l_{j^-}=c_0`$ and $`B_{j^+j^-}=0`$. Inserting any other $i$ gives $`B_{i,j^+}+B_{i,j^-}=l_i`$. This holds on the two members too by the diagonal convention.
2. Insert the pin in $T$ to get $`\sum_{i\in T}l_i=c_0`$. Inserting a member $a$ of pair $j$ outside $T$ gives $`\sum_{i\in T} B_{ia}=l_a`$. At least one member is outside. Subtract from the total to get the same conclusion for the other member, even if it was present.
3. For fixed $a$, the occurrence equality thus expresses the reading $`B_{i,a}`$ at an original position $i$ as the sum of the readings at its occurrence labels. Each ordinal sums to $l_a$. Summing across occurrences gives $`\sum_i A_{si} B_{\mathrm{orig}(i),a}=f_s l_a`$.

Let $`y_j=l_{j^+}-l_{j^-}`$ and put
```math
 Y_{ij}=B_{i^+,j^+}-B_{i^+,j^-}-B_{i^-,j^+}+B_{i^-,j^-}.
```
Then $`Y_{jj}=c_0`$. The off-diagonal entries are the negative of the same differences on the **physical** pair coordinates by (3). Subtracting the two column equations in step 3 and doubling gives
```math
              A\,\mathrm{diag}(\sigma)\,Y=h y^\top .               \qquad (5)
```
Indeed twice the difference read on the original member of pair $i$ is $`\sigma_iY_{ij}+y_j`$.

For every subset $J$ of the shattered positions let $S_J$ consist of their original members for $`i\in J`$. Map $F$ by the list of $w_{S_J}$, calling the map $P$. If an edge changes $P$, then $`Y\ne0`$. Otherwise $`c_0=0`$ and (5) gives $`y=0`$ since $`h\ne0`$. All physical $l_i$ then vanish. Every two-by-two block across different marked pairs has zero row sums, column sums and alternating difference, so vanishes. Equation (3) would vanish on every $S_J$. By (4) each nonzero column of $Y$ has at least $H$ nonzeros, and by symmetry there are at least $H$ such columns.

## One sign choice against all the lists

Suppose both stars at pair $j$ are covered. For a fixed choice of their two spaces, the off-diagonal entries of $`Y_{\cdot j}`$ belong to a space of dimension at most $2d$ by taking alternating differences. Allow its diagonal and $y_j$ freely. Thus $`(Y_{\cdot j},y_j)`$ lies in one of at most $`2^{H/4}`$ spaces of dimension $`s\le2d+2\le H/128`$. These spaces are fixed **before** $\sigma$.

Fix any such space of pairs $`(z,\lambda)`$. Under independent fair signs the probability of any solution of (4) in it with $`z\ne0`$ is at most
```math
   2^{-H}\left(\sum_{i\le s}\binom mi\right)
            \left(\sum_{i\le s}\binom{2H}i\right).                 \qquad (6)
```
Here the first sum bounds the number of supports of $z$. For any vector, a basis chosen among its vanishing coordinate forms, restricted to the given space, determines the whole zero set by span. Fix one possible support of size at least $H$ and take its first $H$ positions $I$. Reveal all signs off $I$. The columns of $A$ indexed by $I$ are independent. A left inverse of that submatrix applied to the remaining equation fixes
```math
          \sigma_i z_i=L_i(z,\lambda)\quad (i\in I)
```
for fixed linear forms $L_i$. Among the $2H$ forms $`L_i\pm z_i`$ exactly one for each $i$ must vanish at a solution, since $`z_i\ne0`$ on $I$. Its pattern determines every unrevealed sign. The same basis count proves the second factor in (6). This allows the real vector to depend arbitrarily on the signs.

The product of the two sums is at most $`2^{H/3}`$ for all large sizes. Indeed $`m/H\le2^{14}`$ and the usual binomial estimate $`(\mathrm e N/s)^s`$ for each sum, evaluated at $`s=H/128`$, gives log base two at most $`33H/128`$. The zero-dimensional case is empty. Thus $`m\,2^{H/4}2^{-2H/3}\lt 1`$ eventually. Fix signs avoiding all these events at once. At every nonzero column of $Y$ one or both of its two physical stars must escape. This proves the simultaneous assertion for all changing edges.

## Why there are many such edges

Choose one preimage in $F$ per vertex of $P(F)$. For each $J$ at least one of these points maximizes $w_{S_J}$ on $F$. That point wins on $Q$ at $`(1-\epsilon)w+\epsilon w_{S_J}`$ for every sufficiently small positive $\epsilon$, by finite gaps. The mixture needs no uniform gap independent of $Q$. On the selected words the target deficit at this price is
```math
                  \epsilon\, g(|J\cap X'|),
```
where $X'$ is the set of ones on the shattered positions. Take one word for each $X'$ and use it for all rows. The [one-point count](2027-01-01-price-mixtures.md#a-necessity-after-redesign) uses only this scaled identity. Each chosen negative point can serve at most $`M_b(t)`$ of the $`2^t`$ sets $J$. This proves (2). If all $J$ use a single point, the full trace gives $`3^t\le b\,2^t`$ by the same rectangle proof. Finally the edge graph of $F$ is connected. Delete the edges changing $P$. Each remaining component has constant image and there are at least as many components as projected vertices. Thus at least $`L-1`$ edges were deleted.

## Two costs that separate the implications

### The pair control and convex hulls

For the [pair permutahedron](2027-01-01-price-mixtures.md#two-controls-on-what-this-can-imply), there are only polynomially many possible edge lines. On an exposed face of a permutation hull the tied blocks permit exchanges, whose differences span the face directions. On an image edge at least one such exchange has nonzero image and gives its direction. One line per star reading therefore covers all edges with polynomial lists. The theorem forces $`b\ge(3/2)^t`$ on the mixed table for this body even though the previous vertex count passed.

The argument works simultaneously on any finite collection of components if the lists cover the relevant stars of all their edges. Choose one generic average for all components. Each exposed component then projects to a point. So does their sum. In their convex hull there can be at most as many projected vertices as components, say $N$. In this case
```math
                      N b\ge(3/2)^t .                              \qquad (7)
```
Indeed use the same $N$ points and all chosen word columns at each. Their $Nb$ rectangles cover every disjoint entry and avoid every single hit. A component on which differences have only additive readings on the masks has zero alternating differences and obeys the same point conclusion by (5). This does not require sparse physical stars on that component.

The [two earlier controls](2027-01-01-common-payment.md#two-sections-of-a-common-addition) $`Z_0,Z`$ can also be added. Include a single **unaveraged** mask consisting of the pin and $`r-1`$ fillers in the tight list. At this price both controls have a unique winner. Put the generic average sufficiently close to it to preserve those winners. All the preceding vanishing identities still hold because the other retained masks keep positive weights. Adding either control merely translates the exposed face. This is a lower bound on the positive width for these specified negative bodies. It does not make the additions free.

For comparison the [widening box](../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/edges.md#4-what-the-edge-test-can-miss) at `a679ed13` has $2D$ inequalities and exponentially many edge lines. It is the convex hull of two boxes with only coordinate edge lines. Thus (7) applies with $N=2$ even though counting its global edge directions fails.


### One negative body meets the face requirement cheaply

Fix the layout, order array, locations, padding and matrix above. Let y_*`$ be the common target winner. In the unit box in normalized moment coordinates impose
```math
       w_S(q)\le w_S(y_*)
```
for **all** retained masks over all sign choices, including the optional unaveraged pin price with the same convention. Also impose
```math
       0\le w_{\{a\}}(y_*)-w_{\{a\}}(q)\le1
```
for each physical member $a$ of the marked pairs. Denote this negative control by $N_0$. The price is $2D$ box inequalities, $O(n^2)$ mask inequalities and $4m$ singleton inequalities. All right sides use given equalities. This comparison concerns a single layout, with the same body for every list and every sign.

Every coded word for every sign choice belongs to this body. Indeed the upper bounds are valid on the full target, and the singleton losses on these words are one minus the physical bit. For a given sign choice all its coded words attain every corresponding retained upper bound together. They therefore lie in the winning face at any positive average of those prices. On this face one minus the singleton losses for the original members at the shattered positions project onto the entire $t$-cube. The inequalities give the outer box and the words supply every corner. These readings are affine functions of $P$, so $P$ has at least $2^t$ image vertices on the face.

The sign argument and the generic average use only the edges of the negative body. They apply directly to $N_0$ without (1). Thus even the simultaneous escape assertion with at least $2^t-1$ edges is met at this cost. For a point target, using identical copies of this body gives an exact signed comparison at twice the stated price. Adding it to both images of any supplied pair by products likewise charges it twice. This example gives no upper estimate on the positive width in (1) for the correlation target.

## Comparison, verification and decision

The [disjoint direction argument](../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/directions.md#a-family-of-disjoint-direction-spaces) at `be060ebd` already obstructs polynomially many negative edge lines with the full price space. The [common quotient test](../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-110827-star-directions.md) at `2a54c447` and the binary fiber argument cited above concern spaces of whole directions. Here each member can have a different list and the same edges must escape many of them, on one face exposed within the prescribed mixtures. Compare also the [earlier outer control](../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/controls.md) at `aff852ab`. The shattering and rectangle estimates use the [earlier counts](../tickets/cv-translate/exits.md) and [checked Kaibel–Weltge argument](../tickets/cv-check-target/review.md).

[PairedStars.lean](PairedStars.lean) checks seven supporting identities for the mask, occurrence, sign and padding algebra with trust zero and standard axioms. [paired_stars.py](paired_stars.py) checks 262,080 tight entries and 4,608 column equations including 64 pure pair cases. The control tests cover 599 masks, 345,024 comparisons and 256 corners across all 64 sign choices. There are also 94 padding tests and 1,500 fixed nonzero sign tests. Run the Python file with Python 3 and the Lean file from the repository Lean environment. The geometry, probability bounds, asymptotics and costs are hand arguments. Independent verification and priority are open.

Both routes from the [third hour](2027-01-01-013431-hour-03.md) remain parked. The new exclusion concerns specific negative bodies. A stronger total bound would need to constrain how the matching positive rows can serve these faces after arbitrary redesign. The unrestricted lower order remains $`\Omega(D\log D)`$.
