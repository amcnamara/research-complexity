# Mixed readings with both orientations and a missing diagonal

RATIONAL · [slack](../../../../../../OBLIGATIONS.md) · author candidate. Use the ternary cone of [the box calculation](../cc-rational-ordered/boxes.md#an-exact-description-of-the-genuine-arrays) at `802ba9eeb8677bb4ef37a0ca9f6816acdd7336cf`. We see **only the signed coefficient name** of a quadratic $P$ on $h$ axes. A list must cover one positive representation when claimed, with the same weights on every reading. It may include arbitrary extra terms. The first bound permits arbitrary cancellation at small rank. A second test gives short lists at unbounded rank. Its last specialization has a coefficient-only verification including both orientation weights.

## Readings

Write $`y_i=2x_i-1`$ and $`t\in\{-1,0,1\}^h`$. For $`k=\|t\|_1`$ put $`j=(k+t^\top y)/2`$ and $`P_t=g(j)`$, $`g(j)=(j-1)(j-2)/2`$. Thus
```math
 8P_t=k^2-5k+8+2(k-3)t^\top y+2\sum_{i\lt j}t_i t_j y_i y_j .       \qquad (1)
```
Use $`C,L,2M`$ for the constant, linear and mixed coefficients of $`8P`$ in this basis. The off-diagonal $M$ equals the mixed array of $P$ in ordinary bits. A genuine representation $`P=\sum_t p_tP_t`$ with $`p_t\ge0`$ implies a positive semidefinite completion
```math
                G=\sum_t p_t t t^\top,\qquad G_{ij}=M_{ij}\quad(i\ne j).
```
Its image is spanned by the positive directions. The diagonal is **hidden**. We will need only one representation with the stated rank property. At no stage do we pick a random direction from it.

## Disjoint pivots

Start with two empty ordered sets $`I,J`$. Repeatedly append distinct unused $`i,j`$ respectively when this leaves $`M_{I,J}`$ invertible, breaking ties lexicographically. Write $`p=|I|`$, $R$ for the remaining axes. For a target rank bound $s$, skip this branch if $`p\gt s`$. Suppose one representation has rank at most $s$. The rectangular elimination in rows $`I,R`$ and columns $`J,R`$ gives
```math
        G_{R,R}=M_{R,J} M_{I,J}^{-1} M_{I,R}+\mathrm{diag}(\delta),
        \qquad |\mathrm{supp}(\delta)|\le s-p.                  \qquad (2)
```
Indeed each off-diagonal remainder would extend the minor. Its rank after pivot elimination is at most $`s-p`$. For $`p=0`$ the first product is zero. Enumerate every exceptional set $`E\subseteq R`$ of size at most $`s-p`$. For the right choice all restricted positive directions on $`F=R\setminus E`$ lie in the column space of $`M_{F,J}`$ by applying (2) to $`G_{F,F}`$. Enumerate ternary assignments on at most $p$ independent rows, extend linearly and keep ternary results. Fill $`I,J,E`$ arbitrarily. The proposal count is at most
```math
            \sum_{a=0}^{\min(|R|,s-p)} \binom{|R|}a\,3^{3p+a}.
```
Include the zero direction in all branches. This costs polynomial size at fixed rank, also for $`s=O(\log h)`$ with bounded deficit, and quasipolynomial size at polylogarithmic rank. The bound concerns the rank of the **whole** represented array of directions. Small terms in the same mixture can increase it. The visible minor gives a lower bound on that rank, never an automatic upper bound.

## A third set and a cubic test

Optionally omit $e$ axes first, enumerating all choices up to a fixed cap, or using any one visibly specified set such as the isolated rows of $M$. We will fill them independently in the list. All ranks, indices and subspaces below refer to the retained axes. Do not restrict the desired polynomial or change its coefficients for final matching.

Use the same pivots. Require $`p\gt 0`$ and find $p$ independent rows $K$ of $`M_{R,J}`$. The completeness premise now is that **some representation has rank $p$ on the retained axes**. In the hidden Gram factor, $`I,J,K`$ are three disjoint row bases. In particular $`M_{I,K}`$ is invertible. For $`j\in J`$ fill the missing entries of columns $J$ by
```math
             G_{jj}=M_{j,K}M_{I,K}^{-1}M_{I,j}.
```
This is the row expansion at $j$ in basis $I$, determined by inner products on $K$, then evaluated on $j$. Hence $`U=G_{:,J} M_{I,J}^{-1}`$ is visible, its rows at $I$ are the coordinate forms and every retained true direction is $`Ua`$ with ternary $a$.

Write $`u_i`$ for the rows. Find by linear equations all symmetric trilinear forms $T$ on the coordinate space for which
```math
             T(u_i,u_i,u_i)=u_i c\quad\text{for every }i
                                                         \qquad (3)
```
for some $c$. Its entries are forced by $`c_j=T_{jjj}`$. For each solution basis element contract one slot against each coordinate vector, obtaining symmetric matrices $X$. As in [the binary calculation](blocks.md#the-test) at `00e57a2600183aa64700843be5300e0a1589ceee`, take the common linear equations $`DX=XD^\top`$ and split into joint eigenspaces of an integral basis of their solutions.

For every ternary $`Ua`$, (3) contains $`a^{\otimes 3}`$ with $`c=a`$ since $`t_i^3=t_i`$. For $`a\ne0`$ a contraction is $`\pm aa^\top`$. Consequently every such $a$ is an eigenvector of each $D$. On the rank premise these vectors span the coordinate space, so the simultaneous splitting exists. Eigenvalues are integral with the same absolute row-sum bound as in the binary proof by evaluating at a pivot equal to $`1`$ or $`-1`$. The zero direction needs a separate proposal. There are at most $p$ nonzero spaces. If each has dimension at most $l$, enumerate its ternary intersection after applying $U$ by pivot rows. For a specified omitted set the total list has size at most
```math
                      3^e(1+p\,3^l).
```
If trying every set, sum this over the choices. In particular fixed $e$ and logarithmic $l$ suffice for polynomial cost regardless of $p$. All parts of this procedure run on coefficients. The rank promise is used for completeness only. On a failed check emit empty positions. A wrong guess cannot enable a negative reading.

## A condition entirely on the coefficients

Take no omissions and suppose the cubic test returns $p$ lines with a nonzero ternary point on each. Choose one orientation $`t_j`$ per line, and put these columns in $Z$. Verify $`Z_I,Z_J`$ invertible. Form
```math
     W=Z_I^{-1}M_{I,J}Z_J^{-\top},\qquad u=Z_I^{-1} L_I .
```
Require $W$ diagonal. Write $`w_j=W_{jj}`$ and $`k_j=\|t_j\|_1`$. Use $`v_j=u_j/(2(k_j-3))`$ when $`k_j\ne3`$, and require $`u_j=0`$ and put $`v_j=0`$ otherwise. Test both masses $`(w_j\pm v_j)/2`$ for nonnegativity. Use the remaining constant divided by eight as the mass of the empty term, again checking its sign. Check **every** coefficient by (1). Passing supplies a representation without any promise on unseen ranks. Conversely, whenever the two spanning tests, rank premise and line test hold, each direction of that representation is zero or one of these signed points. The formulas recover its total and orientation difference on every line, up to the irrelevant split at length three. So this additional test passes.

Here is an unbounded family passing this test. Let $`d\ge3`$. Use all rows on $d$ columns supported on two or three distinct positions, with all choices of signs on the support. Repeat each row $`2d+1`$ times, in any order. Put positive total mass on every column, divided arbitrarily between its two orientations. The columns supply long terms, each axis occurs in at least two and none is private. Equal totals on the first two columns make the mixed reading of the two patterns $`(1,1)`$ and $`(1,-1)`$ on these columns **exactly zero**. Allowing both orientations within each column does not alter that cancellation.

The rows span $d$ dimensions by taking differences. At every pivot step with $`p\lt d`$, the remaining rows still contain two disjoint bases. Thus the pivot elimination has nonzero residual between some two distinct unused rows. Indeed on those two bases the original cross matrix has rank $d$ and the subtracted product has rank at most $p$. At $`p=d`$ the third set is available.

To check (3), use coordinates in the displayed column basis. This change is legitimate since the space of eligible cubics is transported by substitution, all one-slot contractions by congruence and the $D$ equations by conjugacy. On a triple, averaging against the product of its three signs gives $`6T_{ijk}=0`$ for distinct indices. On a pair the coefficient of sign $i$ gives $`T_{iii}+3T_{ijj}=c_i`$. On a triple it gives $`T_{iii}+3T_{ijj}+3T_{ikk}=c_i`$. Thus all mixed entries vanish. All diagonal cubics work. Their contractions span the diagonal matrices, whose equations force exactly the diagonal operators. This proves the line test. The order, orientation, hidden weights and row patterns were used to prove coverage. They are absent from the readout.

## Two answers with a common tie

In one small test use a shared negative literal, one independent orientation $`\pm1`$, two common positive literals and three choices between disjoint pairs of positive literals. For each choice take both literals in the chosen pair. Use weight one per sign and word, restricting the three choices to even parity in one law and odd in the other. Every axis occurs at least four times in either law. Every term has length ten on sixteen axes. The two laws agree on first and second moments of the signed columns by the pair marginals and independent sign, so (1) agrees. The mixed entries of the independent axis all vanish despite its presence in every term.

At the all-zero bit word every term has one or two hits. Subtracting a single unit from the constant gives a negative reading with **identical mixed data**. This is also a physical box perturbation by the constant four-edge trade in [the embedding](slice.md#if-physical-boxes-are-used) at `9e3983e47149ebcb1f23c48878231af3604f2ef2`. The data determining the list may be identical on the two sides. The joint coefficient constraints reject the perturbed point.

## Price, checks and prior work

Use [the price for proposed terms](slice.md#lift-price) with the actual signed width in place of the forward width and $h$ axes. All extra equations are on common coefficients. For ordinary bit fields of width $w$, converting to (1) uses $`O(w+\log(h+2))`$ bits per value. Pivot and cubic work is polynomial in $`h,w`$ before listing, by minor bounds on the constantly many successive linear systems of polynomial size, then [integer spectral splitting](blocks.md#exact-price). Recompute minors from the original matrices if necessary. Bound the splitting work on arbitrary inputs by the same dimension, depth and bit caps and check ranks before using the answers. Each enumerated assignment or exception guess costs polynomial bit work. Thus with $A$ the stated upper bound on all attempts including guesses and rejected assignments, list generation has a bounded fan-in Boolean implementation of size $`(1+A)\mathrm{poly}(h,w)`$, constructible in polynomial time in that bound. Include a constant number of inequalities per gate, the input cube, two mass inequalities per position and $`O(h^2\log(h+2))`$ bit products per position at four inequalities each. Generator gates use constant-bit rows, the other rows $`O(w+\log(h+2))`$ bits. Lists on physical boxes add the priced base and correction in the cited embedding. Coverage is conditional as stated. No rank assumption licenses omitting the final equations. Zero can always use zero weights.

Compare [Anderson and Rubin, Theorem 5.1, p. 118](https://www.scribd.com/document/401057426/Anderson-Rubin) on disjoint spanning sets for uniqueness of a low-rank contribution with missing diagonal information. The third-set formula above uses just that principle. The bounded residual enumeration, contraction test for ternary proposals and pricing address further issues specific to these masks. See also the [binary comparison](blocks.md). Priority is unresolved.

Run `python3 -B signed.py`. The [script](signed.py) gets 12,223,143 positions counting repeats by the Cartesian products in (2), checked without materializing every free assignment. Omitting the single visible isolated row gives 43 retained proposals and 129 after restoration, covering both laws. It checks all 65,536 common readings. It recovers both signs and weights on the repeated families of ranks three through five, up to 1,320 rows and 870,540 mixed readings. [Signed.lean](Signed.lean) verifies (1) in scalar form, the odd and repeated-index coefficient implications and removal of a signed contraction factor. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. Rank arguments, completeness, costs and arbitrary-size predictions are author proofs awaiting review.
