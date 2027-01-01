# The two-part test still stops at counting order with every negative column

**Supervisor adverse test · convolution-dec31 · 1 January 2027.** At [the previous comparison](2027-01-01-shift-loss.md), `9ab4c498e134e1b30bcca1d67d72a6f2de86e07f`, each label supplied a winning point and the numerical offset could be chosen separately from the other columns. There was a possible explanation for the low price. Perhaps the missing columns of the **same** added body were expensive. For the displayed two-part test this explanation fails. The bound below uses every point of the already published body, the true support deficit there and one set of nonnegative factors for the entire table.

This tests a necessary condition for [faces and slack](../../../../../OBLIGATIONS.md). A positive lift has to supply this table, but a factorization of its entries has no obligation to realize all other words, prices or exposed faces. The distinction is essential to the decision.

## What is priced

Fix one edge, one [two-part face](../tickets/cv-target-rows/rows.md#a-single-face-with-two-families-of-tests) and its entire word list $X$ at `ff430f95`. Use $`m=t=\lfloor n/16\rfloor`$ and $`k=3\lfloor n/12\rfloor`$, $`D=n(n+1)/2`$, for sufficiently large $n$. Labels $`f=(\pi,A)`$ use $t$ independent orders of $m$ letters and one subset of size $`k/3`$. At a price $`u_f`$ with the specified restriction let $`H_f`$ be its target support deficit on $X$, normalized to [the half-slacks](2027-01-01-witness-vertices.md#checking-the-condition-on-the-two-part-face) of `5d38de6a`. Use every label. Extensions with the same restriction give the same comparisons below.

For a nonempty polytope $Q$ consider
```math
     S_{f,(x,q)}=H_f(x)+h_Q(u_f)-u_f(q),
               \qquad x\in X,\quad q\in Q.                          \qquad (1)
```
Width $b$ means a sum of $b$ products of a nonnegative row function and a nonnegative column function, with no change to the functions between tests. Charge $`\mathrm{xc}(Q)+b`$. Real lifts allow free equations and arbitrary unbounded fibers. For any exact $`R=C_n+Q`$ working for all signed objectives with ties, a positive lift with $b$ inequalities supplies such a factorization by supporting multipliers and the slacks of a preimage over each sum. This necessity holds after every redesign.

**Decision.** For the [existing two sections](2027-01-01-common-payment.md#two-sections-of-a-common-addition) at `df2bda53`, either $`Q=Z_0`$ or $`Q=Z=\mathrm{conv}(Z_0\cup Z_1)`$ has
```math
       \mathrm{xc}(Q)+\mathrm{rank}_+(S)=O(D\log D) .                \qquad (2)
```
Use the ranges and scales below. For every $Q$ the width alone is at least $`t\log_2(m!)`$. In fact the indices of the positive row factors at $f$ determine which words $x$ have a zero for **some** $q$. These are exactly the target winners on $X$ because the second deficit is nonnegative and attains zero. For each mode, the winning sets of consecutive sizes recover every position of its order. There are at most $`2^b`$ possible sets of positive indices. Thus the order is sharp.

## Coefficients that do not come from labels

Recall the given [slot table](2027-01-01-witness-vertices.md#checking-the-condition-on-the-two-part-face). For slot $i$ let $`c_{fi}\in[a_i,b_i]`$ be its integer coefficient. In $`Z_0`$ each generating point is a sum of the listed parabola points with indices $`0\le j_i\lt 2^{p_i}`$, $`p_i=\lceil\log_2(b_i-a_i+2)\rceil`$. Write $`r_i=b_i-j_i`$. The [published square loss](2027-01-01-common-payment.md#two-sections-of-a-common-addition) at this point is exactly
```math
              h_{Z_0}(u_f)-u_f(q)=K\sum_i(c_{fi}-r_i)^2,\qquad K=M/2.
```
Index tuples need not be valid price labels. They need not even give vertices. Checking them all suffices by convex combination with the **same weights for every price**. At repeated points one representation suffices.

There are $`s=2k+\binom{k}{2}`$ slots for the subset part. Use their actual ranges $`[0,1]`$ or $`[-1,0]`$, so $`p_i=2`$ and $`|r_i|\le3`$ there. In the original section parameters take $`L\ge s`$ above the largest tested target loss, $U$ as required there and $`K\ge3s+1`$ with $`K\gt U`$. These scales may be integral, as in the finite checks, with the same inequality counts.

On a second-part word with bits $`x_1,x_2,v_1,\ldots,v_k`$, put $`h=x_2-x_1x_2`$. Write $`a_j^*=1_{j\in A}`$. In this paragraph use only the $s$ subset slots. The given formula is $`H_f=h+\sum_i c_{fi}\ell_i`$. The pairs $`(c_{fi},\ell_i)`$ are $`(a_j^*,x_1v_j)`$ and $`(-a_j^*,x_2v_j)`$ for each $j$, and $`(a_j^*a_l^*,v_jv_l)`$ for each $`j\lt l`$. All $`\ell_i`$ are bits depending only on the column. Set
```math
    P=h+\sum_i r_i\ell_i,\qquad
    D_i=K(c_{fi}-r_i)^2+(c_{fi}-r_i)\ell_i .
```
The required subtotal, omitting only the order-slot losses, is
```math
        H_f+K\sum_i(c_{fi}-r_i)^2=P+\sum_iD_i .                    \qquad (3)
```
Each $`D_i`$ is nonnegative and is at least $`K-1`$ when the two integers differ. The provisional value $P$ can be negative and is at least $`-3s`$.

The important point is that whenever $`P\lt 0`$, **one condition on at most three coordinates of the column fails**. The conditions are as follows.

* Each coordinate is in its specified two-value range.
* The two single entries for $j$ are negatives of each other.
* Each pair entry equals the product of the two positive-type single entries.

Indeed if all hold, write the positive-type entries as bits $`e_j`$. Then $`P=(T-1)(T-2)/2`$ for the integer $`T=x_1+1-x_2+\sum_j e_jv_j`$. This is nonnegative. There is no need to impose the global cardinality of $A$ on the provisional entries. That extra condition would not have been local.

For each column with $`P\lt 0`$ fix one failed condition, with coordinate set $I$. All actual row labels satisfy the condition, so at least one discrepancy in $I$ is nonzero **for every row**. Consequently
```math
               P+\sum_{i\in I}D_i\ge -3s+K-1\ge0 .                  \qquad (4)
```
A separate choice of failed condition depending on the row would not justify the next count.

## Price of all columns simultaneously

For the subset subtotal (3) the following bound includes all inconsistent tuples.

| Part of (3) | Bound on nonnegative rank | Reason |
|---|---|---|
| $P$ on columns with $`P\ge0`$ | $1$ | It is independent of the row. |
| Individual $`D_i`$ outside the selected condition, or all of them if none is selected | $`2s`$ | For each $i$ there are two row values of $`c_{fi}`$. Restricting its contribution to the stated columns depends only on the column. |
| (4) on columns assigned to one failed condition | $`8(s+k+\binom k2)`$ | There are at most eight row patterns on its coordinates. For each pattern the associated nonnegative value is a column function on that class, zero elsewhere. |

In each count the corresponding row functions are indicators of the stated patterns. Thus the subtotal costs at most $`18s+1`$. The omitted order-slot losses are ordinary support deficits on the corresponding product of polygons. Their width is at most the cost of that product lift.

On an ordinary prefix column the target term is $`\sum_{i\in B}\pi_a(i)-|B|(|B|+1)/2`$ for payload $B$ in mode $a$. This is a transposed permutahedron slack, using its valid minimum-sum inequality for $B$. It is tight at some permutation even at the empty and full subsets. The [Goemans inequality account and AKS size input](../tickets/cv-check-fan/review.md#order-ratios-and-heights) give width $`O(m\log m)`$ per ordinary mode. The auxiliary modes have a fixed target reading independent of the row, costing one term. Add the entire $`Z_0`$ loss on these first-part columns. Costs add across columns by extending column functions by zero. The [reflection account](2027-01-01-witness-vertices.md#a-sufficient-condition-on-a-finite-set-of-prices) uses at most $`2\sum_i p_i=O(D\log D)`$ inequalities for $`Z_0`$. This proves (2) for the first section.

For $`q\in Z_1`$ the loss relative to $Z$ is $`L+h_{Z_1}(u_f)-u_f(q)`$. By supporting multipliers the ordinary deficit here has width at most the published $`D+1+\sum_i(4p_i+2)`$ inequalities of the second section. On subset columns the remaining term is
```math
      H_f+L=h+\left(L-\sum_i\ell_i\right)+\sum_i(1+c_{fi})\ell_i .
```
Every summand is nonnegative because $`L\ge s`$ and $`c_{fi}\ge-1`$. On first-part columns add one constant to the previous target count. The two column classes from the two sections suffice on their convex hull by affinity in $q$. The whole negative body costs at most $`D+3+\sum_i(6p_i+2)`$ including both weight bounds. This proves (2) also for $Z$.

Column mixtures also cover the convex hull of the displayed words, since each $`H_f`$ is affine in the moment coordinates. Columns representing the same sum have identical entries in every row of (1), so one factor column can serve all of them. Nothing here prices support outside this list of directions.

## The large ranks can coexist with (2)

This is a supervisor deduction from the **argument** of [the review of noisy payments](../tickets/cv-check-pay/review.md), `21fc73cb`. The review itself concerns a supplied exact pair. It gave no verdict on the present comparison.

Take any nonnegative factorization of (1) with $`b\le C D\log D`$ for fixed $C$. Restrict to all negative vertices and all displayed words. Double each payment to restore the original units of the review. On each factor the row coefficient plays the role of a multiplier and the common nonnegative column profile plays the role of the slack. The total now has the reviewed form, with target deficit $`2H_f`$ and column offset $`2(h_Q(u_f)-u_f(q))`$. The latter is nonnegative and vanishes at every winning vertex for that price.

These are the inputs needed by the [selection and common-column steps](../tickets/cv-check-pay/review.md#active-rows-and-the-selected-payment). In detail, the total vanishes on the mixed four-corner differences $W$ and on their enlargement $G$ by target affine dependencies within a negative slice. Restoring the total after a perturbation and selecting a small positive dependence use just that vanishing and the nonnegative original payments. A common empty prefix and a winning vertex force every active factor to vanish at that cell. Thus the [comparison vertex](../tickets/cv-check-pay/review.md#a-comparison-column-fixed-before-the-price) for a selected support exists in this very table. It need not win. The six orders, common empty prefix, deficit-two singleton and disjointness rows used in the rest of the proof are unchanged. Neither the threshold count nor the two exclusions uses an additional price or a lift preimage beyond the fixed profiles.

Accordingly, after excluding at most $`2^{-\Omega_C(D\log D)}`$ of the order arrays and $`2^{-\Omega_C(n)}`$ of the subset labels **as fractions**, the active payment ranks on $G,W$ are respectively at least of orders $`D\log D`$ and $`n/\log n`$. This holds throughout the product of the remaining sets, even with arbitrary signed changes whose sum of per-factor sup errors in the doubled units is at most $`1/(1024b^2n^2)`$. In particular these two robust rank requirements do not force larger width for this numerical test.

## Scope, antecedents and checks

The [earlier paired-slack comparison](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/paired-slack/result.md) at `78a4dee4` already priced all columns for ordered centers and certain parity layouts. Here the table uses one specified joined face, with both families of labels in each row. The additional check is (4) for the two-level part and its compatibility with a fixed point of the given negative body across all rows, even when that point comes from inconsistent indices. The negative body may depend on the chosen layout. This does not test one body simultaneously on all changes of layout.

The permutation estimate uses [Goemans, Theorem 3](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4) and the [Ajtai–Komlós–Szemerédi size input](https://doi.org/10.1007/BF02579338) as recorded in the [edition audit](../tickets/cv-edge-control/checks.md). The latter remains an external premise here. The polygon count is the dyadic instance of [Bogomolov et al., v2, Lemma 1](https://arxiv.org/pdf/1401.8138v2#page=3) with the short reflection proof in the linked comparison. The [sprint search](../../../SEARCH.md) and these sources do not settle priority.

[CompleteColumns.lean](CompleteColumns.lean) checks six supporting arithmetic statements, including the integral mismatch estimate, the compensation on one condition and (3). [The finite checks](complete_columns.py) passed on 167,936 three-bit entries with 15,408 negative provisional values, covering failures on one, two and three coordinates. A separate four-position check gave 384 prefix comparisons and 120 ties. The geometric audit, factor counts and application of the payment argument are by hand. Independent verification is incomplete.

**Decision for the unrestricted question.** Retire the inference from the two-part numerical ranks even on the complete negative column list. This does not exhibit a lift of the full sum. A stronger argument must charge the compatibility with other exposed faces, with constraints on words outside the display, or with realizability by the same physical inequalities at every objective. The full problem still charges both real lifts, with free equations, arbitrary fibers, all signed objectives and ties and complete redesign.
