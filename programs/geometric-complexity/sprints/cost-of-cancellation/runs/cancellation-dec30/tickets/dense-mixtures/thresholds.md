# A subcubic ceiling on every finite test in a dense box

**Author counterexample.** In [the bipartite test](variation.md), allow every weight to vary independently in $[1,1+1/(8n)]$. Put $\omega_7=\log_2 7$. For **every finite set of rows**, of any cardinality, a single addition $Q$ and a single factorization against every word and **all** $z\in Q$ suffice with

```math
 O\left(n^{(3+\omega_7)/2}\log(2n)\right)                            \qquad (14)
```

inequalities for the negative lift and the same order of factors. The constant is independent of the number of rows. This is $`o(D^{3/2}/\log^c D)`$ for every fixed $c$. All fractional assignments are eligible. The designer sees the set before choosing $Q$. There is also **one** such construction for the following continuum.

Pick $\alpha\in[1/4,3/8]$ and $0\lt\epsilon\lt1/8$. Include every assignment at every weight in the box such that each total $`b_{iv}`$ has distance at least $\epsilon$ from $\mathbb Z+\alpha$. This includes **all** whole-edge assignments (cyclic orientations too), all the order variations in (3), and relative neighborhoods of these assignments in the feasible price domain. It includes simultaneous open sets of weights and amounts, since the bipartite incidence columns span the fixed-total directions after taking endpoint differences on a spanning tree. Interior assignments with the required margins exist arbitrarily close to any whole-edge assignment.

For the finite statement first choose $\alpha$ avoiding the finitely many shifted integers in the sample and then a sufficiently small $\epsilon$. One can include all whole-edge assignments in addition to any finite sample. More generally the construction allows the union of the indicated continuum with any finite supplement by slightly moving the grid and shrinking the margins. Choose the new offset within $\epsilon/3$ of the old one. The resource count is independent of precision. For polynomial-bit rational data a fixed rational offset and margin work for the whole-edge family. For a finite sample of polynomial-bit rational prices, there are also polynomial-bit choices avoiding the sample, for instance by a rational offset of larger reduced denominator than all totals, then the elementary denominator bound on nonzero differences.

## Recover one side of a most violated cut

Temporarily suppress the selector index and write $b_a,c_j$ for left and right totals. Require nonnegativity and the correct total. For payload sets $A,J$ define

```math
 F(A,J)=X(A,J)-b(A)-c(J),
 \qquad X(A,J)=\sum_{a\in A,j\in J}X_{aj}.
```

All $F\le0$ are precisely the needed one-selector inequalities by (1). They are also sufficient for fractional assignments by the greedy prefix support proof in [the uniform control](uniform.md), replacing edge counts by weights. Thus the construction only examines a tractable fractional allocation family.

For a left label use $H_a=\lceil b_a-\alpha\rceil$ and for a right label use $K_j=\lceil c_j-\alpha\rceil$. Bound each total by its incident weight. Then $H_a\in[0,q]$, $K_j\in[0,p]$. Take any maximizer $(A,J)$ of $F$.

* Removing an inside left vertex cannot improve, so its total is at most $`|J|+1/8`$. The corresponding bound on the right is $`|A|+1/8`$.
* There cannot be both an outside left vertex with $`b_a\le |J|+\alpha`$ and an outside right vertex with $`c_j\le |A|+\alpha`$. Adding both would increase $F$ by at least $1-2\alpha\gt0$.

Consequently either $`A=\{a:H_a\le |J|\}`$ or $`J=\{j:K_j\le |A|\}`$. This also holds if a side is full. It suffices to check all prefixes of the right labels sorted by $K$, optimizing the left subset freely, and then the symmetric test. Equal keys can be ordered by label. No uniqueness of any maximizing subset is used.

## Only two sums per pair of orders

Let $\rho(j)$ be the rank from one in the right order, $J_l$ its prefix of length $l$. Define

```math
 d_a=\sum_{\rho(j)\le H_a}X_{aj}-b_a,\qquad
 e_j=\sum_{H_a\lt\rho(j)}X_{aj}-c_j .                               \qquad (15)
```

Then for $0\le l\le q$,

```math
 \max_A F(A,J_l)
 =\sum_{\rho(j)\le l}e_j
  +\sum_{H_a\lt l}d_a+\sum_{H_a=l}(d_a)_+ .                         \qquad (16)
```

Indeed the optimal contribution before subtracting the right totals is the positive part of $`X(\{a\},J_l)-b_a`$ at each $a$. This difference is strictly negative for $l\lt H_a$ since $l+1/8\lt H_a-1+\alpha\lt b_a$. It is positive for $l\gt H_a$ since $b_a\le H_a+\alpha$. For $l=H_a$ it equals $d_a$. Once $l\gt H_a$, (15) pays the initial $d_a$ and the later right positions supply the remaining increments. Thus (16) includes exact zero ties. This proof of the cut test itself requires **no** grid margin.

## A short certificate for all selectors together

Use the [exact gate and scale lemmas](../paired-slack/mixtures.md#a-linear-test-at-exact-evaluations-of-maxima) and [price cone](../paired-slack/cone.md) at `78a4dee43789f983ea8a8558456de85fb10e7b5c`. We describe signed homogeneous linear gates and binary maxima with linear validity conditions at exact gate values. Work at unit scale, reading the actual scale from the selector penalty as in [the histogram construction](histogram.md). Impose the bounds, fixed price pattern and total equations above, homogenize constants and require zero prices at zero scale by coordinate bounds. The following are operations on the **visible price alone**. No gate tests a hidden assignment.

1. Read the rounded integers by binary search on the integer range with $O(\log(2n))$ maxima per total. For example build the greatest integer $H$ with $H-1+\alpha\lt b$ from high bits down, starting at zero, testing the candidate obtained by adding the next power of two. Implement each test on a gap $x$ by clipping $(x+\epsilon)/(2\epsilon)$ to $[0,1]$. At intended prices the result is a bit. Require every such bit $u$ to satisfy $\min(u,1-u)=0$, and require the output to lie in range and $H-1+\alpha+\epsilon\le b\le H+\alpha-\epsilon$. These are linear conditions on gate outputs. This prevents false acceptances in the gaps.

2. All discrete records below are sorted by bounded integer keys, with position or label added lexicographically to make them distinct. A binary comparison and conditional exchange of constantly many bounded tags cost constantly many maxima by the [separated-key rule](../paired-slack/mixtures.md#one-common-sorting-order-for-all-the-selectors). Use sorting networks with $O(M\log(2M))$ comparators on $M$ records as in [the sorting bound](uniform.md). Compute $\rho$ by sorting the right labels and returning the ranks by label. For (15) merge the two kinds of labels in one order by $H_a$ and $\rho(j)$ with right labels first at equal values. Thus each label needs the sum of weights to **opposite labels before it** in this order.

3. Split the merged list of each selector into consecutive blocks of size $B$ with a possible shorter last block. For each block index $g$, form the binary matrix whose entry $(i,j)$ records that right label $j$ is before the start of block $g$ at selector $i$. Positions are available by sorting back to label order. Multiply this matrix by $X^\top$. The resulting $(i,a)$ entry is the earlier-block sum needed at left label $a$ if it occupies block $g$. Use the analogous multiplication with $X$ for right labels. Select the applicable block result by a bit and a bounded tag. These comparisons and selections cost $O(n^2\lceil n/B\rceil)$ maxima.

4. Each product just used has one binary matrix and one bounded real matrix. Zero-pad to a power of two at most $2n$. The [seven products of Strassen, pp. 354–355](https://deltadbu.github.io/UCAS_algorithm_course/Lectures/Lec5-Matrix-Multiplication-Strassen1969.pdf#page=1) give at most $`O(n^{\omega_7})`$ scalar products of signed integer linear forms in the first matrix and signed real linear forms in the second. Each input form has magnitude $O(n)$ by at most doubling at each level. Recover the integer in shifted binary by the same bit search at half-integer thresholds. Multiply its bits by the positive and negative parts of the bounded real form by clipping, then recombine linearly and undo the shift. Thus each scalar product costs $O(\log(2n))$ binary maxima, with arbitrary signed reuse. The total cost here is $`O(n^{\omega_7}\lceil n/B\rceil\log(2n))`$.

5. Within each block take every ordered pair of positions, masking out all but earlier opposite labels. This gives $O(n^2B)$ lookups into $X$ over all selectors, using labels on the sorted wires. They can all be carried out with $O(n^2B\log(2n))$ maxima. Sort the queries jointly with one source record for each matrix entry by its address, source first, with unique serial numbers. Dummy queries use a fixed valid address. Scan the list, overwriting a bounded value at each source by bit selection, keeping the value at a query. Return the records by serial number and use the masks. This charges repeated and irregular reads explicitly. Sum by positions and combine with step 3 to obtain (15).

6. Compute (16) by prefix sums. To collect the left terms sort the left labels by $H$ together with a marker at each $l$, placing the marker last at its key. Read prefix sums of $d$ and of $d_+$ at the markers. Consecutive differences give the contributions at equal keys. Charge $O(n^2\log(2n))$ additional maxima. Require all (16) to be nonpositive and run the symmetric test at the same order of cost.

Taking $`B=\lceil n^{(\omega_7-1)/2}\rceil`$ proves (14). Every physical maximum is binary and charged once. Linear combinations and equations are free. All listed tests use at most the same order of inequalities. At exact height every accepted row is valid for every word by (16), the maximizer argument and the selector penalty. Every intended row is accepted. The scale lemma therefore gives the claimed factorization with one common added polytope, and a fixed lift per sum column. No subdivision by the actual assignment or by a choice of ties is charged to a column. The bound concerns factors on the tested objectives and gives an outer lift there. It gives no upper bound for the unrestricted positive sum.

The blocking is adapted from [Matoušek's dominance product](https://doi.org/10.1016/0020-0190(91)90071-O), as presented in [Gold and Sharir v2, §4, Theorem 14](https://arxiv.org/pdf/1605.08107v2#page=9). Here the varying ranks share a matrix of real weights, the arithmetic at integer switches must be paid for by actual maxima, and the conclusion is a simultaneous statement about translated columns. Only the elementary seven-product exponent is used.

## Surviving obstruction

This rules out a near-cubic factor lower bound based on **any predetermined finite menu** in this box against a designer free to choose the summand. It also rules out such a bound from the simultaneous direction incidences (8) alone. A polynomial-bit grid with denominator fixed in advance may be added to the whole-edge family by moving the rounding thresholds. Width above counting but below (14) is still possible.

For the entire continuum a fixed margin excludes some prices. Fix a selector and an edge and send exactly $\alpha$ to its left endpoint and the remainder to its right, sending every other edge incident to that left endpoint to the right. This valid price fails step 1, even at unit weights. Finiteness of a witness against a **given** $Q$ does not justify choosing the finite witness first. As $\epsilon$ shrinks, the gate coefficients and scale of the added polytope can diverge. No common bounded normalization preserving the coefficient one of the original slack has been proved here.
