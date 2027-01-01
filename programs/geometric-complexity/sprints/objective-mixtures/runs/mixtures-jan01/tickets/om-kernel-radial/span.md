# A polynomial price up to logarithmic incidence rank

**KERNEL · [slack](../../../../../../OBLIGATIONS.md) · author theorem.** Use the [actual mixtures, known zero winner and given centered addition](radial.md#domain-and-premises), with the same V4 premise on its supplied zero-function comparisons. Write $`X_A\in\{0,1\}^k`$ for the label indicators of an actual mask. Keep all laws for which
```math
                    \dim\mathrm{span}\{X_A:w_A\gt0\}\le b
```
where $w_A$ are the mask probabilities. Include all segments from uniform to such laws. This is a union over arbitrary supports and arbitrary weight ratios. There is a **single positive dilation** of the given $L$ with
```math
       \mathrm{rank}_+[G_x(w)+\gamma T_l(w)]_{w,(x,l)}
                   \le 2^{O(b)} k^{O(1)} .                            \qquad (69)
```
In particular the joint and freely shifted radial widths are polynomial for $`b=O(\log k)`$. This improves [the previous incidence bound (6)](incidence.md) which has a quadratic exponent in $b$. No joint table is given. Neither boundary interpolation nor a bound on the number of individual masks alone gives this estimate on the union.

We will use [the sum at separate scales (68)](prefixsum.md). For $`4b\ge k`$ use the pure rows for the losses and the original lift for the deficits, so suppose $`4b\lt k`$. There are finitely many possible supports. Thus the specified row family before adjoining the segments is a finite union of polytopes.

## 1. An unobserved matrix of small rank

Let $`M(y)`$ be the symmetric label matrix with off-diagonal entries the pair coordinates $y$ and diagonal entries $`\sum_{j\ne i}y_{ij}/(r-1)`$. Thus
```math
      M(w)=\sum_A w_A X_A X_A^\top,\qquad
      B=M(e)=\mathbf1\mathbf1^\top+\left(\frac{k-1}{r-1}-1\right)I .
```
In particular $B$ is positive definite. At length $h$ of a comparison copy in chart $j$ put
```math
           A_i=M(Ev_i)B^{-1}\quad(1\le i\le h).
```
Here $E$ drops the padding and inserts the omitted zero as in [the comparison digits (50)](cap.md#1-the-contact-test-and-the-digits). These matrices are fixed linear functions of the digit bits. We claim that at every clean live termination on a required true row there are scalars $`\tau_i`$ such that the horizontal matrix
```math
       Z=[Z_1\ \cdots\ Z_h],\qquad Z_i=A_i+\tau_i I                   \qquad (70)
```
has rank at most $2b$ and its column span contains every $X_A$ of positive mass. Only the $A_i$ are supplied to the lift.

### Short relations

Pick at most $b$ independent positive mask vectors spanning all of them. For each $`u\in\{0,\ldots,k\}^k`$ form its inner products with these vectors. There are at most $`(k^2+1)^b`$ distinct lists, fewer than $`(k+1)^k`$. Two equal lists give an integer relation $c$ of maximum norm at most $k$, orthogonal to every positive mask. Fix one nonzero such $c$ just for the proof. Set
```math
      f(y)=(r-1)c^\top M(y)c,\qquad \tau_i=-f(Ev_i)/f(e).
```
We have $`f(e)\gt0`$ and $f(w)=0$. For **every** such relation $c'$ and each coordinate unit $e_l$ let $`g(y)=(r-1)(c')^\top M(y)e_l`$. The centered integral form
```math
                       f(e)g-g(e)f                                  \qquad (71)
```
annihilates $w$. Its coefficient one-norm is at most $`2n^8`$. Indeed the sum of all coefficient norms of the entries of $`(r-1)M`$ is $`k(k-1)r`$, and in one column is $`(k-1)r`$. Thus $`\|f\|_1\le k^5`$, $`\|g\|_1\le k^3`$. The claim follows from these bounds and $k\le n$.

Equation (71) vanishes at each $Ev_i$. To see this, at a first nonzero digit pairing the residual recurrence would give a current pairing of absolute value at least $a_i$ by integrality. Its actual magnitude is at most $`2n^8 a_{i+1}\lt a_i`$ by contraction. This uses exactly the existing bound [in the centered basis proof](../om-kernel-boundary/center.md#a-basis-on-this-chamber). Centering kills $w_j e$ at the start. Therefore $`(c')^\top Z=0`$ for **all** the short relations, with the same correction in (70). Also $`w=\sum_i (a_i/P_i)Ev_i+w_j e`$ gives $`\sum_i(a_i/P_i)\tau_i=w_j`$ by applying $f$, so
```math
                  M(w)B^{-1}=\sum_i(a_i/P_i)Z_i .
```
The column span on the left is exactly the positive mask span, by the positive weights and invertibility of $B$.

### Counting once more

Let $d'$ rows of $Z$ be independent. Vectors $u$ as above supported on these row indices have $`(k+1)^{d'}`$ distinct values of $`u^\top Z`$. Equal inner-product lists imply equal such values by the short relations. Hence
```math
              (k+1)^{d'}\le(k^2+1)^b\le(k+1)^{2b}.                   \qquad (72)
```
This proves the rank claim. It avoids a determinant bound for relations on an arbitrary binary basis. There is no assumption that the corrected digits are positive semidefinite or are actual mixtures.

## 2. Disjoint row and column labels

Index the columns of $Z$ by pairs $`(i,l)`$ with label $l$ and digit $i$. A minor is called disjoint here if the row labels and column labels are disjoint. Column labels may repeat at different digits. Use a largest nonsingular disjoint minor, of order $`d_0\le2b`$, including order zero. Take $z$ outside both label sets, possible since $`4b\lt k`$. We need a partition $S,T$ of all the remaining labels with the row labels in $S$ and the column labels in $T$.

Use a single list of $`2^{4b}k^{O(1)}`$ triples $`(z,S,T)`$ covering every such requirement. For each $z$ use independent fair sides. The probability of meeting one requirement is at least $`2^{-4b}`$. There are at most $`3^k`$ assignments of required sides or no requirement, so $`\lceil 2^{4b}(2k+1)\rceil`$ draws suffice by the union bound. The lists are fixed before the rows.

For one list member write
```math
  U=Z_{S,[h]\times T},\qquad v=Z_{z,[h]\times T},\qquad
                 d_i=Z_{S,(i,z)} .
```
All three are given by the corresponding entries of the known $A_i$. For the member respecting the largest minor we have $`\mathrm{rank}(U)=d_0`$. Adjoining row $z$ alone or column $`(i,z)`$ alone cannot raise the rank since each enlarged matrix is still disjoint. Thus $v$ is in the row space and each $d_i$ is in the column space of $U$.

We also need the corner value. The two simultaneous additions share label $z$, so **maximality among disjoint minors alone does not determine that corner**. For each $i$ define
```math
                  \Delta_i=Z_i(z,z)-\lambda^\top d_i,
                   \qquad \lambda^\top U=v .                        \qquad (73)
```
This is independent of the choice of $\lambda$. We choose the spare label $z$ so that all these differences vanish, by the following argument.

Fix the initial minor with row and column indices $I,J$ and form the residual
```math
            Z-Z_{*,J}(Z_{I,J})^{-1}Z_{I,*} .                         \qquad (74)
```
At order zero the product is zero. The residual has rank $`\mathrm{rank}(Z)-d_0\le2b-d_0`$ by eliminating the nonsingular block. Restrict both row and column labels to the unused labels. Every entry with different labels vanishes, since otherwise the corresponding disjoint minor one larger is nonsingular. Each remaining row has its own set of column positions, disjoint from the other rows. Hence at most $`2b-d_0`$ unused labels have a nonzero row in this restriction. There are at least $`k-2d_0\gt2b-d_0`$ unused labels. Choose any spare label $z$ giving a zero row there.

In (73) use the coefficients supported on $I$ given by row $z$ in (74). They give the required row identity on every column of $U$, again by disjoint enlargement. The zero row on unused labels gives all corner identities with this same choice. This proves $`\Delta_i=0`$ for a member of the fixed list.

## 3. A space specified by linear equations

The following systems use only the supplied digits. In particular they never multiply two unknown entries of the correction. For each list member define a subspace $V$ of vectors $x$ by the existence of real variables $`t_i\in\mathbb R^k`$ and $`m_{il}\in\mathbb R^S`$ satisfying
```math
 \begin{aligned}
       m_{il}^\top U&=t_i(l)v &&(i\le h,\ l\le k),\\[0pt]
       x_l&=\sum_{i=1}^h
        \big((A_it_i)_l +m_{il}^\top d_i-t_i(l)A_i(z,z)\big)
                           &&(l\le k).
 \end{aligned}                                                       \qquad (75)
```
All coefficients are affine in the given bits. For the good member above the first line always has a solution $`m_{il}=t_i(l)\lambda`$. Since $d_i$ lies in the column space, all such solutions have
```math
                   m_{il}^\top d_i=t_i(l) Z_i(z,z).
```
Thus the second line says exactly $`x=\sum_i Z_i t_i`$. This particular space $V$ contains the entire positive mask span and has dimension at most $2b$. We make no dimension or accuracy assertion for the other members.

## 4. A cone on the actual mask coordinates

For each space in (75), use the following coordinate projections. All the finitely many alternatives below have polynomial cost per prescribed binary pattern. They concern label subspaces only. The sign of a word does not occur in these tests.

Mark position $l$ when $V$ contains a vector zero on the preceding positions and one at $l$. This is feasibility of (75) with extra equations. The marks index independent coordinate functionals on $V$ spanning its dual. Indeed a new functional is independent of the previous ones exactly when it is nonzero on their common kernel. Thus coordinates on the marks distinguish **every** vector in $V$.

Give each binary pattern of length $2b$ a slot. When there are at most $2b$ marks, prescribe that pattern in order on the marks, ignoring unused bits. With more marks one may prescribe zero after the first $2b$. For each $l$, put bit one in the slot at $l$ precisely when (75) with the pattern on the marks and $x_l=1$ is feasible. Allow weight in that slot only if the resulting string has exactly $r$ ones. These are simply bits of linear-system alternatives followed by a count. If $V$ has dimension at most $2b$, every actual mask vector in $V$ occurs, since the corresponding pattern fixes that vector uniquely. Inconsistent patterns, as well as all the other list members, can add only actual masks when they receive weight.

For clarity on the lifted interpretation, at fixed binary inputs each feasibility indication has a primal witness or a linear alternative certifying inconsistency. For equations $`Dz=c`$ the latter has $`D^\top m=0`$, $`c^\top m=1`$. Keep bounded witnesses on the finite set of inputs, with the bounds chosen **after** taking the alternative. Use two nonnegative branch weights summing to one. Impose each system at its branch weight by scaling both the right side and the bounds, and multiply bounded variables by input bits using the [endpoint product inequalities](cap.md#4-one-homogeneous-lift-across-scales). At binary inputs exactly the true branch can have positive weight. Thus the bit is forced. Ordered marks use prefix counts, with their equalities expressible by ordinary binary conjunctions and sums of polynomial size. Pattern equations can be written with zero coefficients at unmarked positions. These systems remain of polynomial size per slot. No bit need be forced on general fractional inputs.

The cone $K_h$ in (68) is now the sum over all list members and slots of the rays of their allowed masks in **pair** coordinates. Take products of two label bits by conjunction, then of each pair bit by the bounded slot weight, using the local bounds of (68). There are at most $`2^{6b} k^{O(1)}`$ slots and total cost at most the same order. At every clean live prefix all generators are genuine masks, whether or not the data were from a row of small incidence rank. At every clean live termination on a required row, one list member includes all masks of its law. This proves both hypotheses on the cones. [Equation (68)](prefixsum.md#one-sum-for-each-possible-termination) and the common dilation argument prove (69).

The proof does not assume the low-rank condition at every contact of the lifted cone. It uses it only for inclusion of actual rows. The [high-rank chamber example](incidence.md#where-chamber-interpolation-stops) still prevents an extension to every row by interpolating these particular rows with the original deficits.

## 5. Checks and comparison

[Span.lean](Span.lean) verifies the common scalar correction, rank count (72) from injectivity of the signature map, spare-label count, existence and product independence in (75) and final sign addition for (68). All six declarations passed Lean 4.19.0 at trust zero with warnings as errors. Only `propext`, `Classical.choice` and `Quot.sound` or subsets occur in the axiom reports.

[span.py](span.py) checks two prescribed laws exactly.

* Take the twelve lines of the affine plane of order three, with six labels per point. Each mask has 18 labels. Give each line weight $`10^{90}+1`$ and one line one further unit before normalization. All pairs are positive. The displayed two digit arrays in the code have respective missing corrections $1$ and $-1$, and their positive scales differ by a factor above $`10^{80}`$. One label per point on each side gives an invertible disjoint block at the first digit. The check covers all 1,431 pairs, 5,832 corrected matrix entries and 72 spare-label identities. These prescribed digits check the algebra, without evaluating the external comparisons.
* For $r=5$ take three equally weighted masks with the same four-label core and three distinct single additions. A disjoint minor has order at most two. Indeed rank three requires at least two of the three variable labels on each side. For columns this follows because the restrictions of a core or absent label after right multiplication by $`B^{-1}`$ are proportional to the singleton vector. Take core row 0 and variable row 4 against core column 1 and variable column 5 in zero-based indices. This attains order two. After clearing a positive scalar, spare labels 2 and 6 give residuals zero and seven respectively. Thus taking **any** spare label on that very mixture would have been incorrect.

The representation of the centered digits, disjoint-minor argument, binary projections, coverage and cone transfer are hand proofs. Compare [GLUE's bounded moment rank argument](../om-glue/patterns.md) at `b101f2eb6` and [the earlier centered argument](incidence.md) at `ef3556d95`. Both enumerate binary minor data with a quadratic exponent. Here the projection space may strictly contain the actual incidence span. Its dimension is controlled by short relations and the two counts, and (75) uses only one good spare label. A related disjoint-block condition appears in factor analysis in [Cox v2, page 15](https://arxiv.org/pdf/2211.00329v2#page=15) discussing the Anderson–Rubin row deletion condition for two factors. That condition asks for full rank on each side after any deletion. Here the disjoint rank may drop and the block matrices share the same label positions across digits.

I compared the moment rank and disjoint minor arguments against the program index by lexical and semantic queries. Local reference and citation checks for `arxiv:2211.00329` and [the published identifier](https://doi.org/10.1162/rest_a_01441) found no S2AG CS match. The arXiv snapshot goes through 29 December 2026, S2AG CS through 10 November with citing years from 2020, and the Crossref links through July with selected later updates. Coverage outside CS and edition matching remain incomplete. The factor analysis comparison is for context only. Independent review and priority are open.
