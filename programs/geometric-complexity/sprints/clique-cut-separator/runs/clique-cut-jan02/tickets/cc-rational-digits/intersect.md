# Reading intersecting masks from two digits

RATIONAL · [slack](../../../../../../OBLIGATIONS.md) · author candidate. There is a polynomial readout even for a growing number of masks in one digit. It permits intersections inside a digit, changes of grouping between consecutive digits and a full real span across digits. The hypotheses concern one explanation. At the end enforce a single nonnegative explanation by the [physical lift](merge.md#recovering-the-core-and-paying-for-the-lift) at `acdf992fc15ef8e7292ef86ee54790400d1dc09b`.

## Two settings and the criterion

Use one of the following matrices with $h$ index labels.

1. **Physical unsigned masks.** Use the observed differences themselves and fill the diagonal by the homogeneous singletons $`\sum_{j\ne i}Y_{ij}/(r-1)`$. Each column is a zero-one mask of size $r$. Use exact integers, allowing a common scaling tried by the generator. A nonintegral diagonal at the chosen scale fails this branch.
2. **Signed terms on the common cube.** Use the mixed array from [the visible projection](visible.md#recovery-in-the-presence-of-error) at `9b3905e630003640b6093fbf8519ea374a886c64` or any input array of those coefficients. The diagonal is missing. Columns are ternary directions as in [the carry test](carry.md#output-contract). Both orientations will be proposed. A mixed explanation must extend to one explanation of all coefficients using those proposals and the separately paid ones, such as the empty choice. The constant and linear coefficients cannot be ignored in the final test.

Suppose the matrix on its specified entries is
```math
                    \sum_{j=0}^{w'-1}2^j X_j X_j^\top .                \qquad (1)
```
Here $`X_j`$ contains the columns at level $j$. Empty levels are allowed. The cap $`w'`$ and scales must be paid, for example polynomially many fixed guesses of polynomial bit length and a polynomial cap. Repeated uses of a column can be carried to the next level. This integer representation is a sufficient condition. The final masses are arbitrary nonnegative reals.

At each nonempty level write $`X=X_j`$ and $`U,V`$ for the binary supports of the current and following columns, with $`k,l`$ columns respectively and $V$ empty after the last level. Use the following sufficient hypotheses over $`\mathbb F_2`$.

* $`[U,V]`$ has full column rank. In the signed case require this after deleting any at most $`2(k+l)+2`$ rows as well. The raw diagonal costs no such redundancy.
* Put $`W=\mathrm{span}(U,V)`$ and use pointwise products of columns. For the unsigned case require the $`\binom k2`$ products $`U_i U_j`$ of distinct current columns to be independent modulo $W$.
* For the signed case require that the elements of $W$ supported inside $`U_i`$ form just the line through $`U_i`$ for every $i$. Write $`E_i`$ for the binary indicator of negative signs in $`X_i`$. Put $`H=W+\sum_i U_i W`$. Require the triple products of distinct current columns to be independent modulo
```math
                  H+\mathrm{span}\{U_i E_j+U_j E_i:\ i\lt j\}.
```

Under these conditions a deterministic polynomial list contains every column of (1), up to simultaneous reversal of a signed column. The tests of products are sufficient for a visible dimension check below. On the full matrix input, the unsigned readout even allows other cases of the same check. All binary linear spaces in the argument concern digits. The actual feasibility equations use ordinary real addition.

## Recovering the missing residues

After subtracting all earlier outer products and dividing by the current power of two, denote the matrix by $M$. Its full residue modulo four, if we had the diagonal, would be
```math
                  M\equiv X X^\top+2 V V^\top \pmod 4 .               \qquad (2)
```
If the signed off-diagonal is even throughout, the current layer is empty under the hypotheses. Indeed a nonempty level has two disjoint row bases of $U$ by the deletion condition, and their cross matrix has rank $k$ modulo two. Empty levels simply divide by two.

To read the signed diagonal at index $i$, protect $i$ and repeatedly choose an off-diagonal pivot on two still unused, unprotected indices. Prefer an odd entry, then two modulo four. Eliminate its column from all remaining rows, including the protected row. At an odd pivot $a$ use multiplier $`x a`$ to eliminate $x$, since $`a^2=1`$ modulo four. At a pivot two use $`x/2`$ modulo two. Drop **both** pivot indices from use in either role. The operation updating any off-diagonal entry uses only off-diagonal entries. A surviving diagonal is its original unknown value plus computed changes.

For the proof write $`A=[X,V]`$ and consider all entries of the residual matrix $`A C A^\top`$ including the unused diagonal. Initially $`C=\mathrm{diag}(I_k,2I_l)`$. The available rows span modulo two and still span after deleting any one more row. If $C$ has an odd entry, take one row $a$ with $`aC\ne0`$ modulo two, then another row pairing nontrivially with $`aC`$. The same argument works on $`C/2`$ once $C$ is even.

For pivot rows $`a,b`$ and odd pivot $`p=a C b^\top`$ the new middle matrix is
```math
               C-C b^\top p^{-1} a C .
```
This is ordinary row and column elimination of the first entry after taking $`a,b`$ as the first vectors of invertible row and column bases over residues modulo four. In particular it lowers the rank modulo two by one and divides the cardinality of the image modulo four by four. To see the latter, subtract the other entries in the pivot column and row using the unit, obtaining a block diagonal matrix. The update displayed above zeros just the remaining pivot in those coordinates. Initially the image has size $`4^k2^l`$. After $k$ odd pivots $C$ is even with image size $`2^l`$. Thus $`C/2`$ modulo two has rank $l$. Each remaining pivot is ordinary binary elimination on that matrix and lowers its rank by one. At most $`2(k+l)`$ indices are used. This justifies the deletion budget and the pivot choices even for entries incident to the protected index. When the pivots stop the middle matrix vanishes, so the desired diagonal modulo four is the negative of the accumulated change. Repeat for every index. The unsigned setting skips this calculation entirely.

## A visible quotient

Now $`P=M\bmod 2=UU^\top`$. Its column space is exactly that of $U$. For a binary vector $`b\in\ker P`$, use its integer zero-one lift $`\widehat b`$ and compute $`M\widehat b/2`$ modulo two. The result is
```math
            U(X^\top\widehat b/2\bmod 2)+V V^\top b .
```
Indeed $`U^\top b=0`$. Thus $W$ can be recovered by adjoining the results for a kernel basis to $`\mathrm{im}(P)`$. Modulo that image these results are linear in $b$, and $`V^\top`$ on $`\ker U^\top`$ is surjective by the joint rank condition. The same argument works if all following columns instead lie in the current span and the diagonal is supplied. This weaker variation only requires current independence and the product tests in that setting.

Choose independent columns $`T=P_{:,I}`$ and put $`S=P_{I,I}`$. With $`R=U_{I,:}`$ one has $`T=U R^\top`$ and $`S=R R^\top`$ invertible. For binary coordinates $a$ put $`u=T a`$ and let $b$ be supported on $I$ with entries $a$. Define
```math
                 d(a)=(M\widehat b-\widehat u)/2\bmod 2 .
```
As a vector of multilinear functions in $a$ this has degree at most two. Its linear coefficients come from the high bits of the selected columns and its pair coefficients are the pointwise products of the corresponding columns of $T$. This follows by adding two binary lifts at a time, with carry the pointwise product.

Change coordinates for analysis to $`z=R^\top a`$. The binary lift of $`U z`$ in ordinary integers differs from $`\sum_i\widehat U_i z_i`$ by minus twice the sum of pair products modulo four. Using $`X_i=\widehat U_i-2\widehat E_i`$ in (2) yields
```math
           d(a)\equiv\sum_i E_i z_i+\sum_{i\lt j} U_i U_j z_i z_j
                    \quad\bmod W .                                    \qquad (3)
```
All carries in $`X^\top\widehat b`$ land in the current span. The following layer disappears only because we have computed $W$.

## Reading all directions without enumerating them

In the unsigned case use the equation $`d(a)=0`$ modulo $W$. Replace each square-free monomial of degree one or two by a separate unknown. A solution gives a symmetric matrix $D$ whose diagonal and off-diagonal are those unknowns respectively. Under (3) and pair independence, the resulting matrix space is precisely
```math
          D=B\Lambda B^\top,\qquad B=R^{-\top},\qquad \Lambda\ \text{diagonal}.
                                                                     \qquad (4)
```
Indeed in $z$ coordinates every pair unknown vanishes, while all degree-one unknowns are free. Changing binary coordinates sends $`aa^\top`$ to $`zz^\top`$ by congruence. The substitution on square-free monomials through any fixed degree is invertible since its inverse comes from the inverse change of variables. Boolean powers reduce using $`x^2=x`$.

In the signed case use the vector equation $`(\mathbf1+u)d(a)=0`$ modulo $H$, of degree at most three. Multiplication is coordinatewise. By (3) its left side in $z$ coordinates is
```math
 \sum_{i\lt j}(U_i E_j+U_j E_i) z_i z_j+
        \sum_{i\lt j\lt l} U_i U_j U_l z_i z_j z_l\quad\bmod H.
```
Here $`(\mathbf1+U_i)E_i=0`$ and each triple occurs three times. In addition use $`(1+a^\top S a)m(a)=0`$ for every monomial $m$ of degree one or two. The expression $`a^\top S a`$ is linear over binary inputs and equals $`\sum z_i`$. These constraints hold on every true unit direction. Linearize through degree three, then project onto the degree-one and degree-two unknowns. The triple independence hypothesis forces all triple unknowns in $z$ coordinates to vanish. For $`m=z_i z_j`$ the other constraints now force that pair unknown to vanish too, since the two repeated-index contributions cancel. This choice of $m$ is in the span of our tests. Every unit direction still works, yielding exactly (4).

Both constructions require only polynomially many evaluations. For instance on each subset of at most three coordinates evaluate on all its submasks and sum modulo two to extract the coefficient. In either test dimension $k$ of the projected space suffices under the rank assumptions, since it already contains the $k$ independent true outer products. For each basis element form $`D S=B\Lambda B^{-1}`$. Split the coordinate space successively into its zero and one eigenspaces, equivalently by applying the operator and its complement on each current space. These are commuting idempotents with the $k$ common lines given by the columns of $B$. Every two such lines are separated by some basis element since the full diagonal space occurs. Reject malformed or overlarge splits. Applying $T$ to the resulting binary line generators gives all current supports.

For a signed support $u$ solve $`d(a)+w=0`$ off that support for $`w\in W`$. By (3) the vector $`d(a)+w`$ can be the negative indicator. Any two solutions differ by zero or $u$ from the support hypothesis. These are the two reversals of the term, with the **same** signed pair products. Propose both. Subtract the recovered outer products on observed entries using ordinary integer arithmetic, divide by two and repeat. Induction proves coverage without a sequence of guessed reversals.

## Full real span with no private rows

Here are examples for unbounded $`k\ge5`$ and unbounded depth. Start with an alphabet consisting of the binary rows of length $k$ of weights $`0,2,3,4,5`$. All multilinear monomials through degree three including the constant are independent as functions on this alphabet. For a vanishing combination the empty row kills the constant. If the single coefficients are $`a_i`$, evaluation on pairs forces the pair coefficients to be $`a_i+a_j`$, then on triples forces the triple coefficients to be the sum of the three singles. Every four singles must sum to zero by the quadruple rows, so all singles agree. A five-set forces that common value to vanish.

Let the alphabet size be $L$ and the number of hits in any column be $c$. Add $L$ all-one rows and $`L+3c`$ zero rows, so each column has density $`1/3`$. Use three copies of the Cartesian square of the enlarged alphabet as labels. There are $`h=3r`$ labels, polynomially many in $k$. Define matrices $`A,B`$ by reading respectively the first and second coordinates. Alternate $`A,B`$ over levels, permitting an arbitrary single transposition of two rows in each $A$ level. No participating label is private to one term at its level.

Each consecutive pair retains a full Cartesian square of patterns since at most two labels change. Thus the joint independence and product conditions hold. Indeed fixing the other argument to zero reduces any relation on current products to the alphabet calculation. For the signed test, choose an arbitrary common row sign on each level, also allowing whole-column reversals. The cross terms of negative indicators then lie in $H$. The restriction where one current bit vanishes retains all other linear functions independently, by the rows of weights two and three avoiding that bit. The deletion margin follows since any nonzero linear combination varies with at least one argument. For each fixed value of the other argument there is at least one hit. Even after the transposition this gives at least three times the enlarged alphabet size minus two hits, exceeding $`4k+2`$. At the last level drop the unused argument.

For physical unsigned arrays start with $A$ unchanged. Choose the transpositions over the next $A$ levels along a spanning tree of the complete bipartite graph between hits and misses of its first column. The differences from that column give every tree edge difference. The union of real columns therefore spans the entire space, and $`2h+1`$ digit levels suffice, within the registered width for large sizes. Every level has $k$ terms. A layer can sum to more than two at an entry, so treating the ordinary word bits as separate nonnegative pair arrays would lose carries. Even with full real rank, consecutive layers never require a simultaneous real decomposition to *find* the masks.

## Cost and checks

At most $`2hw'`$ positions per scale suffice. Each level takes polynomial bit operations in $`h,w'`$ and the input bit length. There are at most $`O(h^3)`$ monomials, with binary elimination on polynomial-size matrices. For missing diagonals there are $h$ protected runs, each with at most $h$ pivots on $h$ rows. The ordinary signed remainder never needs more than input width plus $`O(\log(h+2))`$ bits after the initial scaling, since at most $h$ products of size one per entry are subtracted before halving. Cap every loop, test divisions, use defaults on failure and emit only legal masks. All these operations have deterministic polynomial-size bounded fan-in circuits constructible in polynomial time. In the signed case include the [cube and reserve costs](merge.md#recovering-the-core-and-paying-for-the-lift). If there are $`P_0`$ total positions, $`C_0`$ gates and $n$ physical labels, the physical cost remains $`O(N+C_0+P_0 n^2)`$ inequalities with $`O(w+\log n)`$ coefficient bits. Each putative scale or cube is just another source of positions.

The [earlier group test](../cc-rational-overlap/blocks.md#the-test) at `00e57a2600183aa64700843be5300e0a1589ceee` uses rational equations on the real span of the entire positive mixture. [Kueng and Tropp, Theorem II, pp. 550–551](https://tropp.caltech.edu/papers/KT21-Binary-Component-I.pdf#page=7) give uniqueness and recovery under Schur independence of binary components. Here independence is tested on digit spaces, with products taken modulo the next layer and carries of negative terms. The full-span construction cannot have global Schur independence of the displayed columns. No priority conclusion is intended.

Run `python3 -B intersect.py`. The three [computations](intersect.py) recover 105 overlapping unsigned masks in 15 levels with seven columns each, 55 signed terms in 11 levels with five columns each and 60 terms with independently varied signs. They check the exact outputs against the generating columns, giving the readout only the visible matrix at each stage. The first has no private row and reads its diagonal from the physical pairs. The two signed tests start each stage with a missing diagonal. [Intersect.lean](Intersect.lean) checks the binary carry, odd pivot inverse, triple and common-sign cancellations, and the repeated-index parity calculation at trust zero with only `propext`, `Classical.choice` and `Quot.sound`. Matrix and module arguments, the example family and the price are manual.
