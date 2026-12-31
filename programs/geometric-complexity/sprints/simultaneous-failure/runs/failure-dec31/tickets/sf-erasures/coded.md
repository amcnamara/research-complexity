# Erasing physical rows while keeping all control histories

**REPLACE · structural lower bound · hand proof.** There is one face on which every control suffix and every zero-to-unit payload test of the [prefix report](../../reports/2026-12-31-100034-prefix-rank.md) survives. On this same face, erasing $s$ arbitrary positions across the two lifts can hide only changes of visible matrix rank at most $`40s\log_2(n+1)/N`$, where $`N=\lfloor(n-1)/5\rfloor`$. In particular, for every complete mask array a whole product of two large spaces of signed readings survives simultaneously. This is a lower bound on the cost of **hiding output changes**. Counting the hidden changes separately as physical costs would be invalid.

## Face and quantifiers

Use the [sprint model](../../../../SPRINT.md) and the [supervisor's coded face, section 1](../../reports/2026-12-31-103034-coded.md) at `30b7d940e4fe8671704bf25182d850ebc7869a84`. Fix any two real lifts of $Q$ and $`R=C_n+Q`$, with $`a+b\le n^3`$ inequalities, before selecting a face. Equations are free, affine outputs arbitrary, and fibers can be unbounded. Take $n$ sufficiently large. In addition one may specify at most $`2^{N-1}`$ nonzero ambient directions to test.

Use $N$ one-hot selectors $u$, **all** $N$ free binary controls $x$ and $`N+1`$ one-hot payload anchors $`\bar y`$. The first payload anchor represents $`y=0`$ and the others $`y=e_k`$, where $y$ omits that first coordinate. Give the selector and payload banks each $N$ spare bits. Within each of these two banks assign each spare the sum on a subset of the anchors of its own bank, independently by fair coins. This uses $`5N+1`$ bits. Set all remaining bits to zero. As in the supervisor's argument, the sum of squared errors is affine on the binary display and exposes the required face $F$. After a generic exposing choice, the simultaneous faces are $K$ on $Q$ and $`F+K`$ on $R$, with all direction spaces contained in
```math
                       V=\mathrm{span}(F-F).
```
Indeed finitely many tie hyperplanes for differences outside $V$ can be avoided in the relatively open set of strict exposures inside $`V^\perp`$.

For either coded bank $B$ the **anchor matrix** $`X_B`$ has its anchor bits as rows. Its columns are the singles, the products with the other bank's anchors and the products with controls. These are displayed entries, extended linearly to directions. Let $`Y_B`$ be the same block for the spare bits in place of those row anchors, and $`Z_B`$ the binary subset matrix. Every direction in $V$ satisfies
```math
                            Y_B=Z_B X_B.                              \qquad (1)
```
Products inside a coded bank are linear in its anchors. Cross products with another spare follow by linearity. Each control single equals the sum of its products with selectors. Thus if both anchor matrices vanish, only control-control pair products can change. These are invisible to the mismatch, calibrated prices and signed payload readings. A fixed nonzero anchor column enforces $N$ independent subset-sum tests, each with success probability at most one half. With probability at least one half, every specified direction in $V$ therefore vanishes on both anchor matrices. In particular any preselected common additions whose edge directions are on this list are constant **on those observations** after generic exposure. An exposed face has its directions spanned by its edges. No bound on the number of directions of an arbitrary cheap pair is assumed.

## Joint physical statement

Let the two slack vectors have affine differences indexed together by $`a+b`$ positions. On their equation directions, output differences are fixed linear functions of slack differences. Indeed a zero slack direction gives a line through a feasible point, with constant image by boundedness. Extend the functions linearly to all slack coordinates before drawing any subsets. Denote by $P$ the resulting map from joint slack differences to the **positive output difference minus the negative output difference**. Zeroing one input also tests either side alone.

**Claim.** There is a choice of the above face, with the prescribed avoidance, such that for every vector $w$ supported on any $s$ joint positions and satisfying $`Pw\in V`$,
```math
             \mathrm{rank}\, X_B(Pw)\le r(s)
             =\left\lfloor\frac{40s\log_2(n+1)}{N}\right\rfloor
             \quad\text{for both banks}.                             \qquad (2)
```
In particular this holds for all real linear combinations of slack changes on the exposed lifts, counting support **after** cancellation. The claim applies to the given pair itself. One can first apply ordinary padding at cost at most $`a+2b`$ or replace both presentations and select the face afresh. The budget hypothesis holds eventually in each application to a subcubic sequence. No cost of an extra copy per price occurs.

### Counting proof

Fix one bank with $p$ anchors, a prescribed output space $W$ of dimension $d$ and a desired rank $`1\le k\le p`$. For a vector in that space, entries of $`X_B,Y_B`$ are linear forms in $d$ real parameters. Suppose a particular $k$ by $k$ minor of $`X_B`$, in rows $I$ and columns $J$, is invertible. Condition on all columns of $`Z_B`$ outside $I$. Equation (1) implies
```math
 Z_B[:,I]=
 \left(Y_B[:,J]-Z_B[:,I^c] X_B[I^c,J]\right) X_B[I,J]^{-1}.          \qquad (3)
```
The remaining $`Nk`$ independent bits must be values of rational functions with common denominator $`D_0`$ and numerators $`P_l`$ of degrees at most $k$ by the adjugate formula. Only points with $`D_0\ne0`$ matter.

For each attained binary string multiply $`P_l`$ on its ones and $`D_0-P_l`$ on its zeros. At one chosen parameter per attained string the evaluation matrix is diagonal, with nonzero diagonal entries $`D_0^{Nk}`$. These polynomials are linearly independent and have degree at most $`Nk^2`$. Thus for that minor the conditional probability is at most
```math
                    2^{-Nk}\binom{d+Nk^2}{d}.                       \qquad (4)
```
This is the binary interpolation argument of [Rónyai, Babai and Ganapathy, Theorem 1.1 and section 3](https://people.cs.uchicago.edu/~laci/papers/zero.pdf#page=2), applied after clearing the denominator. Compare the [mixed-faces use for coupled directions](../../../../../mixed-faces/runs/mixed-faces-dec30/reports/2026-12-30-215151-coupled.md) at `9f61593325b5f53a6be56c7f2e41a632cf913b88`. Here the rank minor forces $`Nk`$ bits at once in every prescribed span of physical output columns.

Put $`d_k=\lfloor Nk/(40\log_2(n+1))\rfloor`$. Include all spaces spanned by at most $`d_k`$ columns of $P$. Allowing a dummy position for padding gives at most $`(n^3+1)^{d_k}`$ choices. There are at most $`(n+1)^{2k}`$ minors per bank, and for $`d\le d_k`$ the binomial in (4) is at most $`(n+1)^{3d_k}`$. Consequently the failure probability for either bank and any such support at rank at least $k$ is at most
```math
             2(n+1)^{2k+6d_k}2^{-Nk}.
```
The sum over $`1\le k\le N+1`$ tends to zero. Together with the avoidance probability this gives one simultaneous choice. Rank $k$ then requires $`s\gt d_k`$, so $`40s\log_2(n+1)/N\gt k`$, proving (2).

## What an observer can still read

Fix any deletion set $I$ of size $s$ after the face is chosen. In the payload anchor matrix retain the selector and control columns and call this block $X$. On target words $`X=\bar y[u^\top\ x^\top]`$. The matrices
```math
             \mathcal E=\{X(Pw):w\ \mathrm{supported\ on}\ I,\ Pw\in V\}
```
form a **linear space** of rank bounded by $`r(s)`$. Pick one of maximum rank $l$ and change bases to give it an identity block and zeros elsewhere. Every other member vanishes on the complementary lower right block. Indeed add a variable times that member to the first matrix. In each bordered minor of size $`l+1`$ the linear coefficient is the new corner entry. All the minors vanish identically over the reals. This also handles rank zero directly.

Consequently there are subspaces $`U\subseteq\mathbb R^{N+1}`$ and $`T\subseteq\mathbb R^{2N}`$, each of codimension at most $`r(s)`$, such that **all** the bilinear readings
```math
                     u_0^\top X(Pw)t_0,\qquad u_0\in U,\quad t_0\in T
```
on $`P^{-1}(V)`$ factor through the undeleted slack coordinates. Indeed the kernel of restriction to those coordinates vanishes on this entire block. Choosing bases gives a single linear map on the surviving coordinates, extended from the image if necessary. The same map works for both sides separately with the indicated sign and for joint changes. Its coefficients can have either sign.

For every binary $N$ by $N$ array $`\sigma`$, intersect $U$ with the vectors having baseline coordinate zero and $T$ with
```math
                            \{(-\sigma v,v):v\in\mathbb R^N\}.
```
Each intersection has dimension at least $`N-r(s)`$. All products of vectors from these two spaces read signed combinations of the $`N^2`$ quantities
```math
                x_h y_k-\sum_j\sigma_{jh}u_j y_k.                    \qquad (5)
```
The map is fixed **before** the choice of mask. In particular after any deletion of $`o(N^2/\log n)`$ positions, on every history there remain two spaces of dimension $`N-o(N)`$ whose entire product survives. The surviving readings are independent on target directions since alternating the four words varying $`x_h`$ and $`y=0,e_k`$ isolates their coefficient at $`(h,k)`$. This independence is asserted on the initial face, without assuming that all controls stay free in a smaller child.

A direct test of (2) allows arbitrary physical columns. Choose one difference of payload $`e_k`$ versus baseline at each $`(j,k)`$, with any fixed controls for the two endpoints. Translate each endpoint independently, subtracting the corresponding negative columns. With the same translation at both endpoints one can simply use positive changes. For any real coefficient matrix $A$ on these differences the selector columns of the nonbaseline payload rows give exactly $`A^\top`$ when $A$ is indexed by $`(j,k)`$. The resulting signed combination must change at least $`N\,\mathrm{rank}(A)/(40\log_2(n+1))`$ physical entries, on the two sides together or on the positive side alone in the latter case. This is uniform over the preimages, including coincident outputs, and over all choices of $A$ after seeing the table.

## Relation to the full branching test

The point of coding only two banks is that the [prefix proof, sections 1–3](../../reports/2026-12-31-100034-prefix-rank.md) at `39d8537d8d6a9158e7d3f7506e22ab493a554678` and [PARTITION's residual inequality](../sf-residual/proof.md) at `f06d6b72acf956fde53a312a6ce743da235c142e` now apply on the same face as (2). Here is the transfer. Each mismatch exposure still leaves all suffixes and the entire payload list $`0,e_1,\ldots,e_N`$. Generic choices on successive target subfaces again put negative directions in their spans. Thus (5) vanishes on target and negative child directions at step $h$. As in the pinned proofs the newly tight physical rows determine those $N$ readings on parent directions. At a single terminal translation, all matching suffixes give zero slacks on those rows. An opposite word with any suffix gives the signed identity on changing the payload from zero through the unit list. This supplies exactly the zero, pivot and triangular minor hypotheses, and the label and history distribution is unchanged. In the notation of the residual argument its conclusion is still
```math
           N^3\le N r_{\rm res}+\sum_i\min\{N,25d_i+12\log_2 L_i\},
```
where $`r_{\rm res}`$ is its residual rank bound, unrelated to $`r(s)`$. There is no requirement of a full binary payload cube in those steps.

The [single-product obstruction](erasures.md) at `702acb6e8d440820c25cbbf248e3b0bd88aec5ad` uses a swap between two display slots. On the present face the corresponding prescribed edge directions can all be avoided in the observed blocks. Their common addition contributes no moving winners for the calibrated prices. The [crossing marks](../../reports/2026-12-31-101534-crossing.md) at `a6e611f9e54ef014a7421d09a2ccfb329e09bb63` still exist with the same anchor values and the [original mask charge](../../../../../mixed-faces/runs/mixed-faces-dec30/tickets/mf-payment/cells.md) at `daeb33e9c9659cc222ef1cebf4632d3bac7391f1` applies at any common optimizer. General negative winners can still move.

**First gap.** The signed readings after deletion can use rows that are strictly slack at the child. They need not be nonnegative dual payments at any price. Conversely the original actual nonnegative payments for a child can be supported on newly tight rows without the entire corresponding output change being supported there. Thus (2) cannot presently be charged separately at each time of a flag. It proves neither a bound on the residual rank nor the unrestricted cubic inequality.
