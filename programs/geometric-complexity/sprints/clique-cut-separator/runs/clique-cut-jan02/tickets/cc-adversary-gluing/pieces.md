# Adaptive covers for arbitrary common observations

ADVERSARY · [transfer](../../../../../../OBLIGATIONS.md) · author candidate. At optimized shift **a bounded number of arbitrary pieces can be treated separately**, provided their signed obstructions use the same row observations. The pieces can overlap, change from column to column and be chosen after the observations. Their descriptions need not be computable. In the other direction there is a strengthened version of [the simultaneous test](shared.md) at `01af462d706a2cd1c5bfd2878d1ef47f34e1580b`. It requires a signed failure surviving **every** coloring of its support with a prescribed number of colors. An example on the real grid shows the distinction from counting disjoint copies.

## Statement

On the [registered signed lists](../../../../MODEL.md#the-registered-test), or any disjoint binary lists of length $N$, fix arbitrary common observations $`f:X\to\mathbb R_+^s`$. Say that $`C\subseteq X`$ is safe at $y$ if there are **no** signed coefficients with
```math
        \sum_{x\in C}\lambda_x=1,\qquad
        \sum_{x\in C}\lambda_x x=y,\qquad
        \sum_{x\in C}\lambda_x f(x)\ge0 .                              \qquad (10)
```
There is no norm bound. Define
```math
 U=\binom{s+h}{h}-1,\qquad V=\binom{N+s+h-1}{h-1},\qquad
           J=U+4NV\qquad(h\ge1).
```
The following statements hold simultaneously.

1. There is a single list of at most $J$ nonnegative observations preventing (10) with that new list on the **union** of any $h$ original safe pieces at any $y$. The list is chosen before the covers. In particular this defeats assemblies of signed copies and signed neighbors whenever **all genuine rows used in their expansions** have such a cover. The identity of the pieces need not follow the grouping of the copies. An arbitrary feasible projected point need not have the required expansion.
2. For any $y$ designate any union of at most $h$ safe pieces. A single list of at most $`J+2N`$ nonnegative products equals $H-e$ on all designated pairs at **one common positive decrease**. Outside these pairs the payment is only asserted nonnegative. If the covered sets equal $X$ at every column this bounds the actual optimized price. Conversely if that price is at most $s$, take the left factors of a full payment for $f$. Then $X$ itself is safe at every column.

Consequently the full polynomial-price decision is unchanged by allowing, for each forbidden word, **any fixed constant number** of safe classes for the genuine words, including arbitrary hidden assignment of rows to classes. The upper estimate at $h=2$ is quadratic in $s+N$. A polylogarithmic number at polynomial $s$ would give a quasipolynomial upper bound. The result does not preserve a prescribed shift or supply a uniform generator.

## The local alternative

For a nonempty piece safety is equivalent to existence of a real vector $d$ and a vector $`w\ge0`$ such that
```math
       D(x)=d\cdot(x-y)=1+w\cdot f(x)=A(x)
                           \quad\text{on that piece}.                 \qquad (11)
```
Indeed in (10) write the observation sum as a free nonnegative vector and subtract it to get a zero right side. The other equations use the constant one and $x-y$. In the infeasibility alternative the multipliers on unrestricted row coefficients give zero, those on the subtracted vector are nonpositive, and the coefficient of the constant normalizes to $-1$. This yields (11) by Farkas. Conversely summing (11) with the proposed coefficients forces the same sum to be zero and at least one. The empty piece can use $`D=0,A=1`$.

Fix the local alternatives for one column. On the entire word list put
```math
        P=\prod_{j=1}^h A_j,\qquad T=\prod_{j=1}^h(A_j-D_j).
```
Thus $T$ vanishes on the covered union. Crucially $P-1$ expands with nonnegative coefficients on at most $U$ nonconstant monomials in the observations. On the other hand
```math
 P-T=\sum_{j=1}^h D_j
             \prod_{k\lt j}(A_k-D_k)\prod_{k\gt j}A_k .                \qquad (12)
```
Each $`D_j`$ is a sum of signed multiples of the actual bit mismatches for this column. Collect all the terms on each directed mismatch. What remains there is a polynomial in the row variables $(x,f(x))$ of degree at most $h-1$. Thus it uses at most $V$ common monomials per directed bit. Every coefficient may vary with $y$ and its chosen alternatives. The count does not require separate products for the $h$ summands after collection.

## The two payments

For the first claim take the $U$ observation monomials. Also take every one of the $V$ row monomials, normalized into $[0,1]$ by a fixed positive bound, and its complement, each multiplied by each of the $2N$ raw literals. These are $4NV$ more observations. In (10) at the new list, the two parts of a wrong literal sum to zero under the signed coefficients since the projection reaches $y$. They are both nonnegative after summation, hence both zero. By (12) the weighted sum of $P-T$ is zero. On the support $T=0$ and the monomials of $P-1$ give a weighted sum of $P$ at least one. This proves the desired contradiction.

For an explicit product list subtract $`e(P-T)`$ from $H$ and add $`e(P-1)`$. The second term uses $U$ nonnegative products. On a mismatch rectangle the first operation has at most $V$ signed products $uv$ to subtract, where $u$ and $v$ are functions of the row and column. Take absolute bounds $a,b$ for each such term. On that rectangle use one constant $`1-e\sum ab`$ and the two products per term in
```math
               \frac e2\big((a+u)(b-v)+(a-u)(b+v)\big).
```
Keep both rectangle restrictions on each product. This is nonnegative and exact for sufficiently small $e$, for example the reciprocal of one plus the maximum sum of bounds over rectangles. There are finitely many columns and one may fix one finite alternative per safe piece. The total price is at most $`2N(1+2V)+U`$. The resulting matrix is $`H-e+eT`$. The same positive threshold can cover all choices if one first fixes alternatives for the finitely many possible pieces and uses the worst bound. No bit-length estimate on an arbitrary real input list or these alternatives is implied.

This uses the signed mismatch principle of [the checked decrease transfer](../../../../../tensor-prices/runs/tensor-prices-jan01/tickets/tp-check-shrink/review.md) at `3ae94155c3936688a54d10b43900d888ae42519d`. [The earlier interpolation](../cc-adversary-canonical/compression.md) at `41d171f161f20824375237347f888f193fcb121d` handles ordinary affine levels with extra aggregate constraints. Here the local alternatives can use arbitrary nonlinear common observations. Their nonnegative part is paid in addition to the signed mismatch terms. A large positive constant inserted in each local alternative cannot be discarded in this argument.

## Simultaneous witnesses that survive coloring

In [(8) of the simultaneous construction](shared.md#the-common-word-test) with $b$ disjoint moving groups, keep the optimized price and apply the first claim to each exterior's concatenation of three lists. Put $`J'=J(N,3s,h)`$ using the formula above. At each exterior first form the stronger observations on the source rows. They depend only on the exterior and the common observations on all genuine physical words. Then use the designated support of at most $`3(N+J'+1)`$ rows from (33) of [the signed criterion](../cc-adversary-canonical/criterion.md) at `698b34f3469531f467ef6c76fd45b7273eb7938b`. This order is important. The augmented observations can involve several of the three variants jointly.

Outside a set of source columns costing at most
```math
       \left\lceil\frac{2b(N+1)}{\delta}\right\rceil
                     (40J'+41N+42)                                    \qquad (13)
```
at optimized shift, the following is true with probability greater than $`1-\delta`$ in the same common-column experiment.

* In **each** group one signed test on that small set succeeds against the stronger list with Euclidean coefficient norm at most one.
* For **every** partition of its nonzero support into at most $h$ arbitrary classes, even chosen after seeing the coefficients, one class admits a signed test reaching that same column with the **original** concatenated observations. Coefficients on this class can change and need not have bounded norm. They work simultaneously for the three variants. One can use them in (9) of the simultaneous construction.

For the first assertion repeat the proof of (8), using the new fixed list for each exterior. The density comparison and covering argument use no relation between the different exterior lists. For the second, if every color were safe then the first claim would preclude the stronger witness on their union.

For example, each such support contains at least $`\lceil h/2\rceil`$ pairwise disjoint original witnesses. Greedily remove an inclusion-minimal witness until the rest is safe. Each removed set has at least two words and is a union of two proper, hence safe, subsets. If fewer than $`\lceil h/2\rceil`$ had been removed, these pieces and the final remainder would give a safe coloring with at most $h$ colors. Each minimal witness may also be taken to have at most $N+3s+1$ rows by eliminating linear dependence in the vectors of constant, bits and original observations, preserving all sums. Multiplicity alone is a weaker condition than the coloring conclusion.

The implication of (13) depends on **actual** source price. It is not a proof that the exceptional set is proper. The converse from an arbitrary short payment in the earlier comparison still applies even to one of the asserted color classes.

## Sharp degree control on the physical grid

Here is a test of this distinction where the coloring number is exact. In [the two-marker section](../cc-adversary-canonical/core.md#one-physical-section-with-adjacent-signs) at `edf6e69deee3b55a9dbfcca089e247574a18b299` let $Z$ be the sum of the tight masks, $U_0$ a tight mask consisting of a marker and $r-1$ fillers, and $p$ one of its filler edges. Choose $`t=\lfloor w/4\rfloor`$ and use canonical first fields for
```math
         2^{2t}Z+U_0-E_p+\left(\sum_{i=0}^{t-1}2^i u_i\right)E_p ,
                   \qquad u\in\{0,1\}^t .
```
The low $t$ bits of edge $p$ are exactly $u$. The zero word of this subcube is forbidden. Every nonzero word is genuine. Indeed, writing the displayed integer in parentheses as $j$, each transversal reads $`(j-1)/\binom r2`$. For $j\ge1$ use that weight on a mask of fillers giving constant one. The discrepancy is in the tight kernel, so with the cited minor bound the center absorbs its coefficients of size at most $`\binom{3r}2!\,O(2^t)`$. The positive entries fit and all other cuts stay positive. In particular $j=1$ is a one-bit tie and $j=2$ a one-bit strict neighbor.

Assume the given coordinates of $f$ on these nonzero rows have polynomial extensions in $u$ of degree at most $`k\ge1`$, nonnegative also at the missing word. Any cover by safe pieces requires $hk\ge t$. Indeed (11) makes $T$ a polynomial of degree at most $hk$ vanishing on the punctured cube, with value at the origin at least one. Its alternating sum over all corners is nonzero. Every monomial missing a variable cancels in that sum. This is the [Alon–Füredi punctured-cube argument](https://web.math.princeton.edu/~nalon/PDFS/Publications/Covering%20the%20cube%20by%20affine%20hyperplanes.pdf#page=1).

The bound is attained over such lists. Partition the digits into $`\lceil t/k\rceil`$ blocks of size at most $k$. For each block $I$ use the globally nonnegative reading
```math
             \sum_{i\in I}u_i-1+\prod_{i\in I}(1-u_i).
```
On the piece having at least one hit in $I$ the sum of those bits equals one plus the reading, proving safety there. Together they cover. With no added readings the same construction for singleton blocks works and $h=t$ is necessary. With arbitrary observations the entire punctured cube is safe using just the bit sum minus one on these rows, extended by nonnegative values on all other genuine rows. Its affine formula has negative value at the missing word. The nonnegativity of the polynomial extensions there is therefore material. This control does not bound the unrestricted price.

## Scope and checks

No implication changes the status of unsigned, signed or cancelling names, zero, arbitrary mixtures, or the free gap. The coloring is on actual genuine words. All winners and all signed losses, including ties and strict losses, remain those of the registered instance. The size statements charge real physical inequalities through the usual additional $2N$ cube bounds when converting a complete payment to a lift. Partial payments alone do not supply a separator.

[Pieces.lean](Pieces.lean) checks contradiction from a local alternative, the zero factor and product telescope, absorption and the signed contradiction. Strict checks use only `propext`, `Classical.choice` and `Quot.sound`. [pieces.py](pieces.py) checks 8,149 covered rows, 785 alternating cancellations, 1,296 signed product tests and 6,132 finite digit and loss calculations. The Farkas direction, counts, construction of the physical punctured cube, coloring and simultaneous quantifiers are by hand. Use [the pinned commands](../cc-adversary-canonical/parity.md#provenance-and-checks) with the filenames here.

I searched the program and cumulative indexes for signed covers, affine levels and support colorings. I checked the original punctured-cube statement, and reference and citation leads under DOI `10.1006/eujc.1993.1011`, `2010.00315` and DOI `10.1016/j.disc.2021.112490`. The [snapshot limitations](../cc-adversary-canonical/parity.md#provenance-and-checks) apply, with an empty original reference list and stale local history. The polynomial method is classical. The observation-dependent positive products, signed criterion and simultaneous application are the proposed steps. No priority or independent review claim.
