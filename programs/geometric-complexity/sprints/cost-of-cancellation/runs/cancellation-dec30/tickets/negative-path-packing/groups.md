# A common large face avoiding many low-dimensional spaces

**Author lemma, signed.** Write $`D_s=s(s+1)/2`$, $p(x)$ for the singles and distinct pair products of a binary word, $`C_s=\mathrm{conv}\{p(x)\}`$ and
```math
 Y_s=\mathrm{conv}\big(\{(1,0)\}\cup(\{0\}\times C_s)\big).
```
Call $(1,0)$ the apex. Fix $`0\lt\delta\lt1`$ and a constant $`a\ge1`$. Given at most $`s^a`$ real linear subspaces of the point space, each of dimension at most $`s^{2-\delta}`$, and **any** marked subset of the base words of density $`\mu`$, there is an exposed face $F$ with the following properties for sufficiently large $s$.

1. It contains the apex and is affinely isomorphic to $`Y_m`$ with $`m\ge c_{a,\delta}s`$. Each new base word has just one old extension on the face.
2. $`T_F=\mathrm{span}(F-F)`$ meets each listed space only at zero.
3. The fraction of marked base words on the face is at least $`\mu/2-\exp(-\Omega(s))`$.

This exchanges codimension for the number of retained bits in the [simultaneous grouping argument](../scalar-records/simultaneous.md) at `7ce332f5fdd2130bc2e51df230e785a7337a5921`. There one can treat spaces of dimension a positive fraction of $`D_s`$ with sublinear group count. Here polynomially smaller dimension allows linearly many groups plus a density guarantee conditional on word survival. Compare [matching subdivisions](../triangular-matching/individual.md) at `0ddc868bb229dcc91d7309475ca764770c74c2e1`. The two sets of repeated coordinates below apply to correlation.

## Zeroing rows and columns

Take disjoint coordinate sets $A,B$ of size $`N=\lfloor s/2\rfloor`$. First consider a polynomial list of spaces $V$ of real $A$ by $B$ matrices, each of dimension at most $`s^{2-\delta}`$. Use
```math
 h=\lceil s^{1-\delta/2}\rceil,\qquad q=\lceil s^{1-\delta/4}\rceil,\qquad
 b=\lceil 8(a+6)/\delta\rceil .
```
Randomly reserve $`\lfloor N/2\rfloor`$ columns, then as many rows independently, each set by sampling without replacement. Partition the remaining rows and columns independently in uniform random order into $`m=\lfloor\lceil N/2\rceil/b\rfloor`$ groups of size $b$ per side, leaving the remainder unused. With probability $1-o(1)$, **no** space on the list of size at most $`s^a`$ contains a nonzero matrix constant on each group rectangle and zero outside their union.

Here is the rank accounting. For one matrix space restrict it successively to zero on each reserved column. At each step call a column high if projection of the current space onto that column has rank at least $h$. These ranks only decrease. Choosing a high column reduces dimension by at least $h$. If at least $q$ high columns remain at the end, at each draw up to that time the conditional probability of a high column was at least $q/N$. For rigor, count every subsequent draw as a success once there are fewer than $q$ high columns. With $`l=\lfloor N/2\rfloor`$ and success count $X$,
```math
 \mathbb E[2^{-X}]\le (1-q/(2N))^l .
```
This follows by conditional expectation one draw at a time. On failure $`X\le s^{2-\delta}/h=o(q)`$. Hence the failure probability is at most $`2^{o(q)}\exp(-lq/(2N))=\exp(-\Omega(q))`$.

Condition on the reserved columns. For each space and each low remaining column take its projected vector space in $`\mathbb R^A`$ after imposing those zeros. Its dimension is less than $h$. Apply the same proof to the random reserved rows, with threshold one and starting dimension at most $h=o(q)$. With probability $1-o(1)$ every such space, restricted to vanish on reserved rows, is supported on fewer than $q$ row positions. The union bounds include at most $`s^a`$ matrix spaces in the first step and $`Ns^a`$ projected spaces in the second.

For each matrix space every column group contains a low column except with probability at most $`m(q/\lceil N/2\rceil)^b`$. For each low-column space every row group contains a position outside its remaining support with the same failure bound. Summing over the lists still gives $o(1)$ by the choice of $b$. In a putative block-constant matrix in $V$, each rectangle now contains a zero. Indeed its low column vanishes at the chosen row. Thus the entire matrix vanishes. This proves the assertion without assuming coordinate-aligned spaces.

## Conditional survival and the one lost direction

Assign one free bit per pair of groups, using it on both the corresponding row and column group. Set every unused bit to zero. Next apply a uniform independent flip on every original bit. These words are an exposed face in the base, by penalizing disagreement of copies and violations of fixed bits. Each penalty is quadratic or linear in the bits. Remove the constant from the score and give the apex the same price as the optimum. This exposes their join with the apex. Reading one representative per group after undoing flips, and its products with the other representatives, realizes the smaller pyramid. On the base the inverse map substitutes constants, variables and complements. All products reduce to degree at most two. In either direction a constant on the base is multiplied by one minus the apex coordinate and hence is affine on the pyramid.

Each original word $x$ survives with probability $`2^{m-s}`$ for **every** grouping. Given survival the grouping therefore has its original law. In the coordinates centered by XOR with $x$, all unused bits vanish and all copies within each pair of groups agree, since $x$ is one of the extensions. The centered display is an invertible affine change fixing the apex, so take its linear part on direction spaces.

For fixed $x$ apply the matrix assertion to the projections of its transformed list onto the $A$ by $B$ cross coordinates. These projections have the required dimension bounds and are fixed before the grouping. For any surviving face, its tangent projects to rectangle-constant matrices supported on the groups. Their values read **all** pair coefficients and also every single coefficient of a tangent to the smaller base, since the diagonal group rectangle reads the bit squared. The only kernel on the full tangent is the line through the apex and the centered zero base point. This follows also from the free single and pair coordinates on $`C_m`$ and the dimension $`1+D_m`$ of its pyramid. In the original coordinates the lost line is spanned by $(-1,p(x))$.

For each listed space $V$ there are at most $`\exp(o(s))`$ words with $`(-1,p(x))\in V`$. Indeed shattering $r$ bits among those words forces $`\dim V\ge1+D_r`$ by projection to their singles, products and the first coordinate. The constant and degree-one and degree-two squarefree monomials are independent by evaluation at weights zero, one and two. Thus the shattering dimension is $`O(s^{1-\delta/2})`$. The elementary shattering bound gives at most $`\sum_{i\le O(s^{1-\delta/2})}\binom si`$ words. To see the bound, split on the final bit. The union of the two traces retains the old dimension bound and their intersection loses one, since it can restore either last bit. Induct by Pascal's recurrence. Summing over the list still excludes just $`\exp(-\Omega(s))`$ of the cube.

For every other $x$, conditional on survival, the common avoidance property holds with probability at least $1/2$ for large $s$. Count marked surviving words on successful trials only and divide by $`2^m`$. The expectation is at least the claimed density. There is a successful trial even for an empty marked set, by applying the same estimate to all words. The resulting face is one choice for the **whole** list, with no resampling per label.
