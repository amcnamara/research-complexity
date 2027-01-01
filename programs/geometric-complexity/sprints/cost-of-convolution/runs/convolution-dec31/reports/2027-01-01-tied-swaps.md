# Large payment rank from winning sums alone

**Supervisor result · convolution-dec31 · 1 January 2027 · [faces and slack](../../../../../OBLIGATIONS.md).** Hand proof, independent verification incomplete. The [checked payment estimate](../tickets/cv-check-pay/review.md) `21fc73cb` gives mixed rank $`\Omega_p(n/\log n)`$ at a polynomial positive budget. Its comparison column can lose at the tested price. The [two-bank cut argument](2027-01-01-mixed-only.md) `d9187bb7` keeps a fixed translation which can also lose. Its large cut conclusion applies in a smaller budget range.

Here we change the facet family. We obtain **mixed rank $`\Omega_p(D/\log^2 n)`$ for every fixed polynomial budget**, already on swaps between two labels at which both target words win and both translated sums win at their respective prices. The payments may have signed errors depending on the certificate. There is no need to fix a translation through all the tests. Even a sparse subfamily gives a bound if we allow comparisons beyond adjacent labels. The same individual facet can be required to have the larger rank using affine dependencies.

This is a necessity, with a limitation. The restricted table of paired losses alone admits linear cost and mixed cut width one. The argument gives no extra cost for sharing the same inequalities across objectives after full redesign. The [unrestricted lower order](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) stays $`D\log D`$.

## 1. Scope and statement

Write $`C_n`$ for the binary singles and pairs hull in dimension $D=n(n+1)/2$. Take any one real identity $`R=C_n+Q`$ of compact polytope images at all signed objectives with all ties. Charge $a$ inequalities on a lift of $Q$ and $b$ on a lift of $R$, with equations free and possibly unbounded fibers. Everything can change on redesign. No cap on $a$ is needed.

Fix $`p\gt2`$ and a sufficiently large $n$, with $`b\le n^p`$. Prescribe any point $`z\in C_n`$ satisfying
```math
       (\mathrm{rank}\,M(z)-1)\log_2(n+1)\le n/2,                         \qquad (1)
```
where $M$ averages $`(1,x)(1,x)^\top`$ on the binary words of the point, using the singles on the diagonal. This includes all vertices and every point on an edge. The tests below are actual facets through $z$, hence their prices also expose facets of $R$ by addition. They have a common tight target vertex $`x_0`$. The family is fixed independently of both lifts.

There are $`\Theta(n)`$ payload and selector positions for a permutation test, with order array $`\pi`$ ranging over $`2^{\Theta(D\log D)}`$ choices. Independently let $m$ be a sufficiently large constant depending on $p$ times $`\log_2 n`$, rounded up to a multiple of three. Put $k=m/3$. In $`N=\Theta(n^2/m^2)`$ slots choose an array $A$ with one arbitrary $k$-subset $`A_l\subseteq[m]`$ per slot. At the facet $`f=(\pi,A)`$ scale the price $`u_f`$ so that at certain target vertices $`x_{l,S}`$ for $`S\subseteq[m]`$ its support deficit is
```math
      H_f(x_{l,S})=1-|A_l\cap S|+\binom{|A_l\cap S|}2.
                                                                         \qquad (2)
```
This equals one at a disjoint pair, zero at one or two hits. Section 2 gives the geometry.

Choose one arbitrary negative maximizing point $`q_f`$ at each facet, including nonvertices if desired. Fix one positive slack vector $`s_f(x)`$ at $`x+q_f`$ for $`x=x_0`$ and the words in (2) with **exactly one hit** at $f$. These are all maximizing sums at $`u_f`$. The choices can be different even for equal sums. Set $`d_f(x)=s_f(x)-s_f(x_0)`$.

Hold $`\pi`$ fixed. Compare two labels $f,g$ differing by one exchange in one slot, meaning one element leaves its $k$-subset and one enters. Use every column
```math
     D_{fgx}=d_f(x)-d_g(x),\qquad
     x=x_{l,S},\quad |A_l(f)\cap S|=|A_l(g)\cap S|=1.                    \qquad (3)
```
The exchanged slot may differ from $l$. Let $W$ span these columns on the $b$ positive slack coordinates. The table for the whole slice is fixed before measuring any support.

At a tested facet $h$ in this slice take any positive-lift supporting multiplier $`\lambda`$ representing the support gap in the units of (2). Let $I$ be its strictly positive indices. On the columns (3) take the matrix of payments with row $`i\in I`$ given by $`\lambda_i D_{fgx,i}`$. Its rank equals $`\dim \pi_I W`$ where $`\pi_I`$ retains the indicated coordinates. We allow **any** replacement of these matrix entries with sum over active rows of maximum absolute error at most
```math
         \epsilon=\frac{1}{4b(b+1)kN}.                                  \qquad (4)
```
Errors of this kind on the original payments $`\lambda_i s_f(x)_i`$ of at most $`\epsilon/4`$ suffice by subtraction. There is no requirement on any entries outside the winning table.

In each slice remove at most a fraction $`2^{-\Omega_p(D/\log n)}`$ of the arrays $A$. For **every** remaining label, all supporting certificates and signed replacements as above, the rank is at least
```math
 \begin{cases}
    \Omega_p(D/\log^2 n) & b\le n^p,\\[0pt]
    \Omega_K(D/(\log n\,\log\log n)) & b\le K D\log D,\quad K\text{ fixed}.
 \end{cases}                                                           \qquad (5)
```
In the second case take the layout for $p=3$, which eventually covers this budget. The same proof works with any fixed larger choice of $p$, with constants allowed to depend on it.

The rank uses the rows active at $h$ across the **whole** slice's columns (3). A row active at both endpoints has zero change on that column. Keeping just the columns whose endpoints use all the measured rows would give zero, consistent with [the trimming obstruction](../tickets/cv-trim/result.md) `bd5bdce9`. No such trimming is used. We can delete many labels and repeat the test on the remaining incidence table as specified in Section 6.

## 2. Making all these tests genuine facets

Use the [section at a point](../tickets/cv-translate/local.md#returning-the-tests-to-the-original-ambient-space) `632ba75c` and [common facet comparison](2027-01-01-common-facet.md#why-these-are-facets) `92a626ed`. For clarity, complement coordinates to make a supporting word of $z$ zero. On a basis of the resulting word span, of size $`\mathrm{rank}\,M(z)-1`$, choose a maximal set of bit columns with distinct subset sums. By counting these sums and (1) there are at most $n/2$ chosen bits. Each remaining bit on the span agrees with a signed sum of chosen bits, by maximality. Subtract the sum to get a residual $`L_i`$. The face minimizing $`\sum_i L_i(L_i-1)`$ at zero is valid by integrality, contains $z$, and maps to a moment hull on at least $n/2$ bits using residuals and their products. Setting the chosen bits to zero gives the full section. The point $z$ maps to zero.

In the residual hull reserve two blocks with one common bit $w$, each with a linear budget of bits. Forbid simultaneous private bits of different blocks by setting the corresponding products to zero. Unused bits are zero.

* Use the [sparse permutation face](../tickets/cv-target-rows/facets.md) `ae2c9246` in the first block. As at `92a626ed`, freeze one ordinary order, complement its selector, use the second payload bit of this order as $w$, and divide the order slack by two. Zero is tight, the singleton $`e_w`$ has slack one. There are $`(m_1!)^{t_1-1}`$ choices with $`m_1,t_1=\Theta(n)`$. We use the supplied facet argument. In brief, differences along tight prefixes fix each linear increment plus the sum of preceding pair coefficients. Alternating the six orders of any first triple cancels every mode coordinate in those increments and equates the two incident pair coefficients. All pair coefficients agree, leaving just one scale since consecutive prefix differences span the payload.
* In the second block take $`t=\Theta(n)`$ selector bits $`y_j`$ with $`y_1=w`$, two anchors $h,u$, and $`g=\Theta(n/m^2)`$ payload groups. Thus $N=gt$. Each group uses $m$ raw bits and one bit for each of their distinct pair products. For bits $v,v',r$ the nonnegative quadratic $vv'-2vr-2v'r+3r$ vanishes exactly at $r=vv'$. Require this at each product bit. Allow at most one nonempty group and at most one selector. Each anchor conflicts with every payload bit. Both anchors can coexist with every selector. These are all exposed restrictions, using sums of nonnegative penalties. Both zero and $`e_w`$ belong to each block. Thus a legal word belongs to one block, with the other block seeing just their common bit.

At slot $(i,j)$ in the second block, let $`L_{ij}`$ be the sum of the group $i$ bits in $`A_{ij}`$ minus the sum of the corresponding pair bits inside that set. The reading
```math
          hu+\sum_j y_j\left(1-h-u-\sum_i L_{ij}\right)                 \qquad (6)
```
is affine on moments. Without a selector it is $hu$. With a selector and no payload it is $(1-h)(1-u)$. With a payload and selector it gives (2). Take $`x_{l,S}`$ on this last display with the indicated group word $S$ and anchors zero, allowing empty $S$ as well. The empty word without a selector is the common anchor $`x_0`$, distinct from these words. Throughout we identify the section words with their target vertices.

Here is the facet check on this second face. It uses the [two anchors](../tickets/cv-translate/anchors.md) `616598ac`, with a quadratic local reading. For an affine moment function vanishing at all ties, the part with no selector is determined **as a function** by the no-selector words. It is zero except possibly on the two anchors together, hence equals $c hu$. This remains true when product bits create higher powers of raw bits, since dropping the selector always gives a legal word. The rest on selector $j$ is affine in the bits of the block. The three nonempty anchor states force its constant to be $c$ and both anchor coefficients to be $-c$.

At a single group without anchors, that restriction is quadratic in its raw bits and has constant $c$. It vanishes on hit levels one and two. With outside bits zero the singleton evaluations give counted linear coefficients $-c$ and doubletons give counted pair coefficients $c$. A coefficient of one outside bit, tested by switching it on, is affine on counted bits and vanishes on both levels, hence is identically zero. Switching on pairs of outside bits kills the remaining coefficients. Therefore the function is $c$ times (6) everywhere. Distinct arrays give distinct zero sets by testing singletons.

Add the two block slacks and subtract $w$ once. Each block slack vanishes at zero and equals one at $`e_w`$, so the restrictions are exactly the two desired slacks. Any affine reading on the union vanishing on the ties restricts to multiples on each part. The scales agree at $`e_w`$. This proves facetness in the joint face by codimension one. Extend to a facet of the residual hull, pull back to the exposed residual face and extend to a facet of $`C_n`$ that misses part of the section. These choices exist since a face is the intersection of its containing facets and the required intersections in the section are already maximal proper faces. The restricted slack is proportional by a positive factor to the joint slack. All extensions contain $z$ because its residual image is zero. The restrictions recover both labels. This accounts for all bits and needs no outside rank premise.

## 3. A single list for all certificates with the same small basis

For each column $`x=x_{l,S}`$ that has one hit somewhere, choose such a label $g(x)$ in the slice. Use $`r(x)=d_{g(x)}(x)`$ as reference. At every other label $f$ with one hit on this column form
```math
                   U(f,x)=d_f(x)-r(x).                                 \qquad (7)
```
Include zero comparisons. These are sums of at most $kN$ signed columns (3). In each other slot exchange the bits outside the desired set for the missing ones. In slot $l$ exchange the unique hit for the desired hit if needed, and exchange the remaining elements outside $S$ among themselves. This preserves one hit at every step. In particular $U$ has no translated sums besides the specified winners. If the matrix on (3) can be perturbed to rank at most $s$ at cost (4), taking the same path sums on that matrix gives rank at most $s$ on (7) with sum of row sup errors at most
```math
                    \eta=1/(4b(b+1)).
```

Write $`U_i`$ for the row of (7) at index $i$. Every certificate at $h$ gives
```math
     \sum_{i\in I}\lambda_i U_i=0,\qquad
     \sum_{i\in I}\lambda_i r_i(x)=H_h(x).                             \qquad (8)
```
Indeed differences above $x$ and $`x_0`$ at the same negative point read just the target deficiency because $`x_0`$ wins at every price. This is true even when the negative point loses at $h$. The slacks used in the difference were selected only at their **own** winning sums. At any one-hit $x$ for $h$, both sums at $h$ win there, so
```math
               U_i(h,x)=-r_i(x)\qquad(i\in I).                         \qquad (9)
```
The same relations suffice for the proof with signed weights supported on $I$ satisfying (8) and (9). The two zero-order identities use ordinary support certificates by linear programming duality. Free equations disappear on differences, and no boundedness of the fibers is needed.

Suppose rows $`Y_i=\lambda_i U_i`$ on $I$ admit approximating rows $`Z_i`$ of rank $`d\le s`$ and total sup error at most $`\eta`$. We will name at most $s$ **original indices** and use only a list of $b$ functions fixed by this name.

1. Choose a nonzero minor of maximum absolute determinant of order $d$ on $Z$ and take its row set $`B_0`$. For $d=0$ take the empty set. Every approximating row outside the basis is a combination of the basis with coefficients at most one in modulus by row replacement. Replacing the basis rows by the true rows thus puts every $`Y_i`$ within $`\eta`$ in sup norm of the span of the true $`Y_j`$ for $`j\in B_0`$. The error on the row itself and those on the basis are counted only once. This also holds for a basis row.
2. Choose $`B\subseteq B_0`$ giving an independent basis of the **true** rows there. It also spans the same unweighted $`U_j`$ there since the weights are nonzero. For this $B$ define a projection $`P_B`$ onto the span of the $`U_j`$ by interpolating on a maximum absolute determinant column minor of these unweighted rows. Break ties once for each $B$. The operator norm in sup norm is at most $`|B|`$, by column replacement. Use zero for the empty basis. Then
```math
       \|(1-P_B)Y_i\|_\infty\le(1+|B|)\eta\le 1/(4b).                \qquad (10)
```
3. Write $`P_BU_i=\sum_{j\in B}\alpha_{ij}U_j`$ for **all** original indices, and put
```math
              p_i(x)= r_i(x)-\sum_{j\in B}\alpha_{ij} r_j(x).
```
   These functions can have either sign. The first identity in (8) and independence give $`\sum_{i\in I}\lambda_i\alpha_{ij}=0`$. Hence $`\sum_{i\in I}\lambda_i p_i(x)=H_h(x)`$. On one-hit columns (9) holds also for the correcting indices $`B\subseteq I`$. Thus (10) bounds $`|\lambda_i p_i(x)|`$ by $1/(4b)$ there.

It follows that at every disjoint column with a reference some active index satisfies
```math
                         |\lambda_i|\, |p_i(x)|\gt 1/(2b),             \qquad (11)
```
while no one-hit column does. The functions in (11) depend on $B$ and the original table, with **no** dependence on which certificate or perturbation resulted in the name $B$. Only the thresholds can vary. In particular arbitrarily large changes of scale in the lift give no bound on the number of different thresholds. We count them together.

## 4. A nested test on disjoint pairs

Let the rows and columns be subsets $A,S$ of $[m]$. Consider a set of cells avoiding $`|A\cap S|=1`$ with nested column neighborhoods of the rows. This includes any threshold test of the form (11) with one fixed column function and row-dependent weights. We claim that the number of disjoint cells in the set is at most
```math
                    (m+1)3^m(2/3)^{m/8}.                              \qquad (12)
```

First take one rectangle $`E\times F`$ avoiding single hits. It contains at most $`2^m`$ disjoint pairs, the [Kaibel–Weltge count checked here](../tickets/cv-check-target/review.md) `495474b1`. To recall the induction, project the disjoint entries with last bits $00,10,01$ to classes $`D_0,D_1,D_2`$. The last two cannot overlap by crossing their lifts. Both $`D_0\cup D_1`$ and $`D_0\cup D_2`$ are disjoint entries of allowable rectangles on the shorter words, by fixing one last bit to zero and projecting. The sum of their sizes dominates the original count. Start with one cell on zero bits.

Now sample a uniform disjoint pair, independently choosing $00,10,01$ with probability $1/3$ per coordinate. Write $`\nu`$ for this law and $`\mu`$ for either marginal. We also have
```math
               \nu(E\times F)\le(\mu(E)\mu(F))^{4/7}.                  \qquad (13)
```
Here are details to avoid assuming a product estimate. On one bit, for any nonnegative functions $f,g$, the bilinear average is at most the product of the square roots of $`(\mathbb E f)^2+\mathrm{Var}(f)/2`$ and the corresponding quantity for $g$. Indeed the covariance is $-(f(0)-f(1))(g(0)-g(1))/9$ and the variance of $f$ is $`2(f(0)-f(1))^2/9`$. Apply Cauchy–Schwarz. For $q=7/4$ and $`a=\mathbb E f\gt0`$ the values are in $[0,3a]$. The second derivative of $`t^q`$ there for $`t\gt0`$ is at least $`q(q-1)(3a)^{q-2}`$. Expand at $a$, extend to zero by continuity, average and use the tangent of the power $2/q$ at $`a^q`$. This gives
```math
       (\mathbb E f^q)^{2/q}\ge a^2+(q-1)3^{q-2}\mathrm{Var}(f)
                             \ge a^2+\mathrm{Var}(f)/2 .
```
Zero mean is trivial. The resulting bilinear inequality with the two $q$-norms passes to products by first applying it on the remaining coordinates for each pair of first bits, then on the first bits to the two functions of conditional $q$-norms. Use indicator functions to get (13).

On an allowable rectangle combine one copy of the count bound $`\nu(E\times F)\le (2/3)^m`$ with seven copies of (13) and take eighth roots. This gives
```math
            \nu(E\times F)\le (2/3)^{m/8}\sqrt{\mu(E)\mu(F)} .
```
Thus a collection of rectangles with pairwise disjoint row sets **and** pairwise disjoint column sets costs at most $`(2/3)^{m/8}`$ in total probability by Cauchy–Schwarz.

Order the columns so that each row takes an initial segment. Index columns from zero and compare the index with the length of that row's segment, both in $m+1$ bits. At the first difference a selected index has zero and the length has one. For each fixed first differing position and common prefix this is a rectangle, and distinct prefixes at the same position are disjoint on both sides. Sum over the $m+1$ positions. This proves (12). A single-rectangle estimate without this step would be false.

## 5. Cost of naming the bases

Put $`B(b,s)=\sum_{j=0}^{\min(b,s)}\binom bj`$. In one slice consider all labels for which **some** certificate and approximation give a specified $B$ of size at most $s$. Project this set of labels onto any one slot. For each resulting subset $`A_l`$ choose one realizing label, certificate and approximation. At this slot (11) gives $b$ nested tests by setting an inactive multiplier to zero. For a column $S$ with no reference at all, no label in the slice has one hit there. Cover all such columns by one extra rectangle, setting the other tests to miss them. These $b+1$ tests avoid single hits and cover every disjoint pair on the projected family.

Every projected row has $`2^{m-k}`$ disjoint columns. Also $`\binom mk2^{m-k}\ge 3^m/(m+1)`$ since $k$ is a mode of the binomial distribution of parameters $m,1/3$. By (12) the fraction of possible rows appearing at that slot is at most
```math
                   \beta=(b+1)(m+1)^2(2/3)^{m/8}.
```
A family is contained in the product of its projections, even with dependencies among its choices. Taking a union over basis names bounds the fraction of bad arrays by
```math
                              B(b,s)\,\beta^N .                         \qquad (14)
```
The test on (7) is already uniform in signed readings satisfying (8) and (9), with the latter needed on their nonzero support only. In particular the choice of the small approximation can be made separately for every certificate.

Choose the constant in $m$ large enough that $`\beta\le 2^{-\delta m}`$ for some absolute $`\delta\gt0`$, for instance start with $`m\ge64(p+1)\log_2 n`$. Now $`Nm=\Theta_p(D/\log n)`$. Using $`B(b,s)\le (1+b)^s`$ gives the first rate in (5) by taking $s$ a sufficiently small constant times $`D/\log^2 n`$. For $`b\le K D\log D`$ increase the budget first to $`\lceil K D\log D\rceil`$ and use $`B(b,s)\le(\mathrm e b/s)^s`$ there. At $s$ a small constant times $`D/(\log n\log\log n)`$ the logarithm of the ratio in parentheses is $`O(\log\log n)`$. This proves the second rate. Integer parts do not affect the estimates. Both choices leave the asserted exponential saving. A union over $`2^{c_p D/\log n}`$ alternative tables, even on different redesigns, retains an exponential saving for sufficiently small $`c_p\gt0`$.

## 6. How few observations suffice

**Deleting labels.** Keep any subfamily $`\mathcal E`$ within a slice. Choose all witnesses anew if desired. At each slot and column use one reference label among those retained with one hit, whenever any exist. Compare it only to the other retained labels with one hit there, exactly as in (7). These labels can differ in more than one slot. Bound (14) still holds as a fraction of the **original** number of arrays, with error budget $`\eta`$ directly on these comparisons. In fact their graph at each word only needs to be connected. A path length bound $`L\ge1`$ to the reference permits error $`\eta/L`$ on its edges. The proof used the full slice only to supply short paths. The extra rectangle in Section 5 accounts for all newly missing columns. Thus even after thinning to a fraction at least $`2^{-c_p D/\log n}`$, almost all retained labels satisfy (5) for sufficiently small $`c_p`$. This statement uses the new comparison graph. Deleting arbitrary labels can destroy connectivity of the single-exchange graph.

**Additional rank on the same facet.** Keep the full family across the order arrays. For this comparison include, at each $f$, more tied target vertices spanning that facet affinely, with their positive preimages at the same $`q_f`$. These extra sums also win. No additions to (3) are required.

Let $L$ be the span of all observed $`d_f(x)`$, and $G$ its subspace of zero output. As before, zero slack change along a lift direction would give a line, of zero output by compactness. Thus output is a well-defined linear map on differences. The image of $L$ contains the directions of two distinct facets through $`x_0`$, so is the entire ambient space. Every column (3) lies in $G$.

Use [the positive circuit argument](../tickets/cv-target-rows/rows.md#proof-by-two-successive-restrictions) `ff430f95` on $G$. Decompose any certificate at $h$ into nonnegative vectors annihilating $G$ with minimal supports inside $I$. Indeed slice the nonnegative kernel by sum one and use its vertices. A vertex is unique up to normalization on its support $J$, and the rank of the coordinates in $J$ on $G$ is $`|J|-1`$. Otherwise a second dependence would give a nonzero perturbation preserving sum one in both signs. At most $b$ terms are needed, by removing a dependence between terms if there are more.

Each term reads on $L$ as a linear functional of the output. It vanishes on directions of the facet $h$ since the support lies in $I$ and we kept spanning ties there. It is therefore a scalar multiple of the normalized target deficit on differences from $`x_0`$. The scalars sum to one. Call a term paying when its scalar is positive. At least one pays with scalar at least $1/b$. Each paying support determines the facet, since its functional determines the hyperplane through $`x_0`$. Therefore at most $B(b,j)$ facets admit even one paying support of size at most $j$. The order arrays alone number $`2^{\Omega(D\log D)}`$ by the factorial count. The same two binomial bounds as above, with this larger exponent, show that except on a fraction $`2^{-\Omega_p(D\log D)}`$ every paying support has rank on $G$ at least
```math
   \Omega_p(D)\quad\text{at polynomial cost},\qquad
   \Omega_K(D\log D)\quad\text{at counting cost}.                       \qquad (15)
```
This exact count only uses the spanning ties. For an individual paying term divide its weights by its scalar. Equations (8) and (9) hold because (7) lies in $G$, the differences $r(x)$ are in $L$, and every index used is active. Thus the **same** exclusion in (14) covers all these normalized terms. Each of their supports has the mixed rank (5), including its stability after this normalization. For example a term paying at least $1/b$ transfers a perturbation of size $`\epsilon/b`$ on the full certificate to one of size at most $`\epsilon`$ there, by row scaling since the unnormalized term is dominated entrywise in its multipliers. This does not assert stability for (15).

Intersect the two good sets over the whole family. The bound (14) applied separately at every fixed order array leaves the same exceptional fraction over all labels. The facet count and the common point are unchanged. The earlier [three requirements](2027-01-01-common-facet.md) used another block for a negative rank estimate. We make no claim about that estimate for the present two-block family.

## 7. A restricted table with linear cost and width one

The following negative test prices only the displayed winning cells at a **fixed** layout and order array. It tests whether the large rank itself forces a large cut or additional cost in that numerical table. Compare the [binary mask and Hamming deficit](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/paired-slack/conflict.md) `b621d6fa` and the [pure price table](2027-01-01-complete-columns.md) `4da9a12d`.

Write $`v_f`$ for the binary list of all membership bits of all $`A_l`$ and their within-slot pair products, of length $d=Nm(m+1)/2=O(D)$. At column $`x_{l,S}`$ use $t(x)$ zero elsewhere, with negative membership bits of $S$ and positive pair products on its slot. Put $`t(x_0)=0`$. On cells where $g$ wins we have $`H_f(x)=(v_f-v_g)\cdot t(x)`$ by subtracting the zero value at $g$. Use the Hamming offset $`T_f(g)=\|v_f-v_g\|_1`$. This is a genuine support gap on the unit cube at price $`2v_f-\mathbf1`$ and vertex $`v_g`$, with $2d$ inequalities. Coordinate by coordinate the paired table has the identity
```math
 H_f(x)+T_f(g)=
 \sum_j \left[
 v_{fj}(1-v_{gj})(1+t_j(x))+
 (1-v_{fj})v_{gj}(1-t_j(x))
 \right].                                                              \qquad (16)
```
Thus $2d$ nonnegative column factors suffice, with total numerical cost at most $4d$. The weights depend only on $f$. For a column indexed by $g$ with one hit, the terms active in row $g$ have zero column entries. These columns include **only** the anchor and the specified one-hit contacts. The comparison supplies neither a positive affine lift of the target sum nor the full signed price family.

On subtracting the anchor in (16) the two factor entries at position $j$ become $`(1-v_{gj})t_j(x)`$ and $`-v_{gj}t_j(x)`$. On taking differences between two one-hit labels these changes agree in the two entries. The pair positions give zero since no two elements of $S$ belong to the local subset. On the single positions we get just the difference of two unit vectors in the tested slot. Every such difference occurs by taking $S$ to be that pair of positions and exchanging them with the other $k-1$ elements fixed outside $S$. Consequently the mixed space is a direct sum of duplicated zero-sum spaces, one per slot. Its rank on the active indices of **any** row is $N(m-1)$, since one of each duplicate pair is active. If only coordinates varying on the mixed space are used in the basis count, their number is $2Nm$. In that case (14) even forces order $Nm$ rank for the exact table, by choosing the true basis on the varying coordinates and taking $s$ a sufficiently small multiple of $Nm$ in the binomial bound. The threshold list still counts every factor.

In the cut convention of [the mixed test](2027-01-01-mixed-only.md#1-test-and-quantitative-statement), keep duplicates together, and each slot together. A cut within a slot separating whole pairs has at most the one sum relation across it. A cut splitting duplicates can be made a singleton cut and hence costs at most one. Between slots the charge is zero. A nonzero duplicate pair forces charge one on a singleton cut. Thus this numerical table has width exactly one. At a single facet the row payments must have high rank in the stated observations, yet neither this rank nor the number of tests justifies adding their prices. The unresolved question is which motions can be shared by a single feasible pair across **all** objectives.

## 8. Evidence boundary

The [independent slot count](../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/menus.md) `171280db` charges a **common negative point** using projections onto slots. Here a common set of original row indices replaces the point. The [payment review](../tickets/cv-check-pay/review.md) and [facet review](../tickets/cv-check-target/review.md) do not certify this change. The new proof needs the double choice of bases in Section 3 and the estimate for nested neighborhoods in Section 4. The product estimate is proved here directly. We do not invoke a general external approximation result or the odd-component premise. Priority is open.

[TiedSwaps.lean](TiedSwaps.lean) checks eight supporting facts on the corrected sum, tied evaluation, perturbations of bounded combinations, projection residual, two-point bilinear estimate, probability interpolation, local coefficients and the product-bit penalty. Lean 4.19.0 at trust zero with warnings as errors reported standard axioms only. [Finite replay](tied_swaps.py) imports the adjacent [integer rank helper](hidden_cuts.py). It checks a face with 57 words, homogenized rank 45 and 16 distinct facets, every pair of events on three bits, every order of the eight columns with maximal allowable prefixes, 9,600 tied table entries, 1,080 exchanges and 3,969 interpolation cases. Of 40,320 orders, 39,060 exceed the single-rectangle count. The six-bit example gives mixed rank five as predicted. The general geometry, basis selection, probability argument, rank bounds, width and cost implications are hand proofs.
