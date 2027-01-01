# Exact contacts and translation cones along every short flag

**OUTER · [faces](../../../../../../OBLIGATIONS.md) · author argument.** Take $`k=3r`$, $`d=\binom k2`$, $`r\ge3`$, the [direct reading conventions](incidence.md#1-which-supports-are-charged) and $`W=\mathrm{cone}\{w_A:|A|=r\}`$. Complete the pair array to a symmetric matrix $`M(w)`$ by the singleton readings on its diagonal. Put

```math
 S_s=\{w\in W:\mathrm{rank}\,M(w)\le s\},\qquad 1\le s\le k .
```

There is **one pair** of full-dimensional polytopes $`Q\subseteq P`$ at total lift cost $`d\,2^{O(s^2)}`$, with $`Q-a_x\subseteq P`$ for every direct word, and

```math
                \{w:h_P(w)=h_Q(w)\}=S_s .                              \qquad (1)
```

One can instead prescribe exactly the union of mixtures supported on at most $s$ masks, including their nonnegative multiples, at the same order. This strengthens the [GLUE control](../om-glue/patterns.md) in a specific direction. It excludes **all** unintended contacts. It gives no decrease in the price of the unrestricted family.

For nested faces $`G\subseteq F`$ write $`K(F,G)=\{b:\exists t\gt0,\ G-tb\subseteq F\}`$. For $`u\in S_s`$ put $`F=P^u`$, $`G=Q^u`$, $`U=\mathrm{im}\,M(u)`$ and $`W_U=\mathrm{cone}\{w_A:\mathbf1_A\in U\}`$. Use nonnegative dual cones. For (1),

```math
 K(F,G)=
 \begin{cases}
      W^*\cap u^\perp & \dim U\lt s,\\[0pt]
      W_U^*\cap u^\perp & \dim U=s .
 \end{cases}                                                         \qquad (2)
```

This holds also at successive restrictions to faces along any flag of actual prices of combined rank at most $s$, using their positively weighted sum with successively small coefficients as $u$. At the threshold the cone needs at most $`2^s`$ inequalities. Below it, even a **strict descending flag** can have $`2^{\Omega(r)}`$ cost at every step, through a growing number of steps at total pair cost $`O(D\log D)`$. Addition of any common polytope preserves (1) and (2). A variant keeps the first line of (2) with **open sets** of mixture contacts approaching every point of $`S_s`$.

## 1. The fixed list of label tests

Here are the precise properties used from [GLUE, quantitative projection and label tests](../om-glue/patterns.md#quantitative-projection-of-the-label-readings), at `3f3376a4f86bde944fa91a25a657cf7ba607685d`. On a nonzero row of rank $`p\le s`$ in $W$, take $p$ independent mask incidence vectors of positive weight. These span the image of the moment matrix by the positive sum of squares formula. Let $`b_i\in\{0,1\}^p`$ be the bits at label $i$ on these masks. Suppose independent codes on labels $`i_1,\ldots,i_p`$ form the rows of a matrix $B$. Put $`\beta_b=bB^{-1}`$ for every binary row $b$ of length $p$. Its entries have absolute value at most $`s!`$, with common denominator at most $`s!`$ by minors. For the true code $`b_i`$,

```math
          a_i=\beta_{b_i}(a_{i_1},\ldots,a_{i_p})^\top
```

on every mask incidence vector $a$ of positive weight. For $`v_{ib}=e_i-\sum_l\beta_{b,l}e_{i_l}`$ one has $`\|v_{ib}\|_1\le C=1+s\,s!`$.

The list of $`2^{O(s^2)}`$ tests depends on the size and rank bound only. A test specifies $p,B$ and homogeneous piecewise linear penalties $`P_{ib}\ge0`$ using $`k\,2^{O(s)}`$ alternatives in successive finite maxima and linear combinations. At least one test at the above row has actual basis labels as above, and satisfies for some uniform $`\xi\gt0`$

```math
             P_{i b_i}=0,\qquad
             P_{ib}\ge \xi\|M(w)v_{ib}\|_\infty
                          \quad\text{for every }i,b .                 \qquad (3)
```

For clarity, the labels themselves are never guessed. Scalar projections of the columns of $M$ are used. Each group of $p$ generic projections is jointly injective on each of the finitely many possible images, with a positive uniform norm bound. On a given row the discrepancies in (3), also for partial independent code lists and binary vectors in their span, number at most $`(s+1)2^{s(s+2)}`$ by the codes. Each can fail the norm bound on fewer than $p$ projections. Thus one of $`1+(s-1)(s+1)2^{s(s+2)}`$ projections works throughout. Starting from an empty list of basis readings, take the largest over labels of the least absolute discrepancy from a binary code in the current span. This value is positive until the basis is complete, by the sum of squares formula and the projection choice. One attaining label supplies the next independent code. Its reading is a predicted reading plus or minus that value. All choices of codes and signs are in the list. At the last step the absolute discrepancies are the penalties above. This is the argument for (3) in the linked proof. We will add conditions even for tests with no promise of success.

## 2. A common law enforces genuine contacts

Fix one test. Put $`\mathcal A=\{0,1\}^p`$ as a set of columns and write $`L_b(c)=\beta_b c`$ for $`c\in\mathcal A`$. Define $`R=C^2(s!)^2/\xi`$. Impose the following conditions with **one** list of nonnegative weights $`\lambda_c`$.

```math
 \begin{aligned}
      \sum_c\lambda_c&=m,\qquad \min_b P_{ib}=0 &&(\text{every }i),\\[0pt]
      \sum_{c:L_b(c)\notin\{0,1\}}\lambda_c&\le R P_{ib}
                                                   &&(\text{every }i,b),\\[0pt]
 \left|M_{ij}-\sum_c\lambda_c L_b(c)L_{b'}(c)\right|
           &\le R(P_{ib}+P_{jb'}) &&(\text{every }i,j,b,b') .
 \end{aligned}                                                         \qquad (4)
```

Include the diagonal in the last line. All left coefficients of the weights are fixed. The minima are additional homogeneous readings. The number of inequalities, equations and weights is $`d\,2^{O(s)}`$ per test.

**Completeness.** In the successful test take the actual law of the representative bits $`c=(a_{i_l})_l`$ with the actual total mass. The mass where $`L_b(c)`$ is nonbinary is bounded by $`(s!)^2`$ times the unnormalized mean square of $`a_i-L_b(c)`$, by the denominator bound. This square average is $`v_{ib}^\top Mv_{ib}\le C P_{ib}/\xi`$. In the last line first replace $`e_i`$ by $`e_i-v_{ib}`$ in $`e_i^\top M e_j`$, then $`e_j`$ by $`e_j-v_{jb'}`$. The absolute error is at most $`(P_{ib}+C P_{jb'})/\xi`$ by (3) and symmetry. This proves (4), including for all wrong codes. Zero passes with zero weights.

**Soundness.** For any test passing (4), choose a zero-penalty code $`b(i)`$ per label. On every positive column $c$ the vector $`a(c)=(L_{b(i)}(c))_i`$ is binary by the second line. The last line forces $`M=\sum_c\lambda_c a(c)a(c)^\top`$. All these columns lie in one subspace of dimension at most $p$, via the matrix of rows $`\beta_{b(i)}`$. By the direct reading identities, $`\mathrm{tr}\,M=rm`$ and $`\sum_{ij}M_{ij}=r^2m`$. Thus

```math
                    \sum_c\lambda_c(\mathbf1^\top a(c)-r)^2=0 .
```

Every positive column is an actual $r$-mask. The case of zero mass forces the zero matrix. This argument covers coincident readings, nonunique zero codes and tests unrelated to actual basis labels.

For the alternative support restriction, duplicate each test over the subsets of $`\mathcal A`$ of size at most $s$, restricting the weights to the chosen subset. This adds a factor at most $`(1+2^s)^s`$. In completeness use the support of the representative law for a mixture with at most $s$ masks. In soundness there can be at most $s$ positive masks.

## 3. One lift for the union

For test $j$ let $`f_j(w)`$ list its mass, matrix, penalties and minima. The permitted vectors of such readings in (4), treated as **independent formal coordinates** before substitution, form a polyhedral cone $`C_j`$. Take

```math
 R_j=\{y:y^\top f\le0\ \text{for all }f\in C_j,\ \|y\|_\infty\le1\}.
```

Each $`R_j`$ has a lift of size $`d\,2^{O(s)}`$ by duality on (4), with free multipliers for equations and the additional box. Its support $`g_j=h_{R_j}(f_j(w))`$ is nonnegative and vanishes exactly on a passing test, by separation and scaling. We realize the minimum over tests in a single pair with cost linear in the sum of the sizes.

Write all the intermediate maxima in order as $`W_i=\max_h(\phi_{ih}(w)+\sum_{l\lt i}b_{ihl}W_l)`$ with linear $`\phi_{ih}`$, including minima by negation. For variables $`y_j\in R_j`$ write

```math
      \sum_j y_j^\top f_j(w)=w^\top L y+\sum_i q_i(y) W_i
```

with linear $`L,q_i`$. Take the [triangular lift](edges.md#3-confining-complete-incident-cones) with totals

```math
     z_{ih}\ge0,\qquad
     \sum_h z_{ih}=B_i+q_i(y)+\sum_{l\gt i,h}b_{lhi}z_{lh} .
```

Choose $`B_i`$ backwards so totals always lie between one and $`2B_i-1`$. In the formula in the linked proof add $`\max_y|q_i(y)|`$ to $`B_i`$ on the product of the bounded $`R_j`$. Project to $`L y`$ plus the sum of the coefficient vectors of $`\phi_{ih}`$ with weights $`z_{ih}`$. At fixed $y$ the support is exactly

```math
                  \sum_i B_i W_i+\sum_j y_j^\top f_j(w) ,
```

by subtracting the weighted branch gaps, attained by maximizing choices with the prescribed totals. Thus the larger support adds $`\sum_j g_j`$ to the common first term.

For the smaller lift use $`\theta_j\ge0`$, $`\sum_j\theta_j=1`$ and $`y_j\in(1-\theta_j)R_j`$ by homogenization. At weight zero only zero projects, even with unbounded fibers. These conditions imply the former ones since $`0\in R_j`$. The support now adds $`\sum_j g_j-\min_j g_j`$ to the first term. The difference vanishes exactly on the union. This proves (1), at cost $`d\,2^{O(s^2)}`$.

Add a common full-dimensional cube if needed. Every nonzero contact is in $W$, so each word slope pairs nonnegatively there. At every other facet normal of $P$ the gap is strictly positive. By finiteness a common dilation gives all the asserted translations. At every contact this pays the entire joint table by the [same slack argument](translations.md#4-what-is-being-charged), using all words and vertices. No approximation, bounded-bit or uniqueness promise enters.

## 4. Exact cones on nested faces

For any two nested polytopes write $`E(F,G)=\{v:h_F(v)=h_G(v)\}`$. Then $`K(F,G)=E(F,G)^*`$. Necessity follows by taking supports. For sufficiency, use all affine hull equations of $F$ in both signs, and a relative facet description. At zero gap the assumed sign suffices. Every other inequality has strictly positive minimum slack on $G$, so one positive step works.

At the pair exposed by $u$ the new contact set consists precisely of directions $v$ for which $`u+\epsilon v`$ belongs to the old contact set for all sufficiently small $`\epsilon\gt0`$. Indeed off-face vertices have strict gaps, and the initial supports at $u$ agree. In particular it is contained in $`W+\mathbb R u`$ and contains $`\mathbb R u`$. If $`\dim U\lt s`$, it also contains every pure ray, by adding one rank-one term to the moment matrix. Taking duals proves the first line of (2). This argument only uses the two inclusions $`S_s\subseteq E(P,Q)\subseteq W`$. For the support variant, the same line holds whenever $u$ is supported on fewer than $s$ masks.

If $`\dim U=s`$ and $`u+\epsilon v\in S_s`$ for all sufficiently small positive $`\epsilon`$, each such price is in one of finitely many cones $`W_{U'}`$ for subspaces of dimension at most $s$ spanned by mask vectors. One of these closed cones occurs along a sequence tending to $u$, so it contains $u$. Thus $`U\subseteq U'`$, forcing equality. It follows that $`v\in W_U+\mathbb R u`$. Conversely every such $v$ keeps $`u+\epsilon v`$ in $`W_U`$ for all sufficiently small positive $`\epsilon`$. This proves the second line. Projection onto $s$ suitably chosen coordinates is injective on $U$, so the binary vectors there number at most $`2^s`$.

Successive face restrictions by actual prices give the same faces as their sum with successively small positive weights, by the strict gaps just used, simultaneously on both polytopes. The image of the summed matrix is the sum of the individual images by positivity. This proves the flag assertion. Common Minkowski summands leave the ambient contact set unchanged and hence all these cone statements intact.

**A strict flag.** For $`s\le r`$ take a common core of $`r-1`$ labels with a pin, and adjoin one distinct new label per mask, reserving another $r$ labels as test labels. Each successive mask adds one independent vector. With the common cube each restriction is proper in both bodies. The pair coordinate between the pin and the new label was free in the previous cube face and now has a strict endpoint. Thus the new functional is nonconstant on the previous face of each sum.

Through step $`s-1`$, (2) contains all mode $01$ slopes selecting the pin and an arbitrary subset of the test labels, since each prior mask hits once. At every such step, take all pure price rows on subsets of the test labels, padded to size $r$ outside them and the pin. Their evaluations on these slopes give exactly the rectangle table in [translations, section 3](translations.md#3-lift-cost-and-robustness). Since the cone lies in $`W^*`$, the same $`(3/2)^r-1`$ lift lower bound applies. It even applies to the actual set of translations of $G$ into $F$ with the indicated sign, using one common positive scaling of these finitely many slopes. In fact any fixed bounded part of each cone can be included in that set by a single larger dilation, by checking the finitely many face pairs and taking worst-case bounded changes at their facets.

For $s$ a sufficiently small positive constant times $`\sqrt{\log\log k}`$, rounded down, the total pair cost is $`O(D\log D)`$. The distinction between the two cases of (2) then persists on unbounded flag lengths. This is compatible with also forcing [exponentially many marked ridges](incidence.md#2-forcing-many-marked-ridges-with-one-zonotope) by a common summand.

## 5. Open sets approaching all the contacts

Assume $`k\gt2^s`$. Use (1) with gap $`g=h_P-h_Q`$, and let $`\mu`$ be the uniform mixture. Define

```math
 t(w)=\min_{i\lt j}\frac{p_i(w)+p_j(w)-2w_{ij}}
                        {p_i(\mu)+p_j(\mu)-2\mu_{ij}} .
```

Every denominator is positive. On $`S_s`$, $t$ vanishes. Indeed two labels have the same code on the independent masks and hence agree on all positive masks. The numerators count unnormalized disagreements. Also $`t(w+a\mu)=t(w)+a`$ for every real $a$. For sufficiently small $`\eta\gt0`$ use the gap

```math
                \max\big(0,g(w-t(w)\mu)-\eta t(w)\big) .              \qquad (5)
```

Its contacts are in $W$. To see this, the nonnegative homogeneous piecewise linear $g$ controls the distance to its zero set by $`\mathrm{dist}(v,S_s)\le C_0 g(v)`$ for some finite $`C_0`$. On each of finitely many cones of linearity take a finite conic generating list, using both signs for lines. The sum of terms on generators with zero reading lies in the zero set there. Bound the remaining norm by the maximum ratio of generator norm to positive reading, times the total reading. This proves the estimate. The uniform $`\mu`$ is interior in $W$ by spanning and positive weights. Choose $`C_0\eta`$ smaller than an interior ball radius there. At a zero of (5) we have $`t\ge0`$ and $`w-t\mu`$ within $`C_0\eta t`$ of $`S_s`$, which proves membership in $W$ by addition. Conversely all of $`S_s`$ stays in contact. For $`u\in S_s`$ and $`a\gt0`$ the expression inside the maximum is strictly negative at $`u+a\mu`$. These are full-dimensional contact neighborhoods after normalization to mass one.

**Realization.** Write $`t(w)=\min_{q\in L}w^\top q`$ on the convex hull of the $d$ displayed linear forms. For $X$ equal to $P$ or $Q$ and $`c_X`$ sufficiently large, take the body

```math
       \widehat X=\{x-(\mu^\top x+c_X)q:x\in X,\ q\in L\} .
```

It has a lift of size $`\mathrm{xc}(X)+d`$ by using nonnegative weights on the forms summing to $`\mu^\top x+c_X\ge0`$. Its support is $`h_X(w-t(w)\mu)-c_X t(w)`$. Set $`c_P-c_Q=\eta`$ and take the convex hull of the two images as the outer body, keeping $`\widehat Q`$ as inner. Homogenizing the two lifts gives the same cost order. This realizes (5). Common additions and dilation work as before, so every direct column is paid on these neighborhoods. Every exposed vertex of the new outer there belongs to the inner by strictness, including ties. The [indicator comparison](incidence.md#1-which-supports-are-charged) therefore covers all such vertices and all marks at the same order plus the cost of the chosen outer lift. The first line of (2) persists.

**Limit.** The open version can still miss actual prices. With $`k\gt2^s`$ and $`s\lt k-2`$, take the uniform law on masks avoiding two fixed labels. It has two identical labels and moment rank $`k-2`$ by exchanges. Thus (5) is positive there. The missing implication is a charge for the *whole* set of contacts in the same projection. The exponential cost of the intrinsic translation sets at many consecutive faces alone cannot give it. These are restricted controls at the same [one-way transfer and fixed-order scope](incidence.md#scope-and-comparison). The argument is by hand, without a comparison-body premise, independent verdict or priority claim.
