# How many high-frequency labels must a word keep?

**KERNEL · [slack](../../../../../../OBLIGATIONS.md) · full reduction and two proper upper bounds.** Fix $`0\lt c\lt1/3`$, let $`t=\lceil3/c\rceil`$ and use [the direct mixtures](../../../../MODEL.md), $`p_i=\Pr(i\in A)`$, $`k=3r`$ and exactly the same [centered addition and comparison premise](radial.md#domain-and-premises). A label is called high here if $`p_i\ge c`$.

## A full test with fewer columns

Fix any integer $`0\le q\le(r-kc)/(1-c)`$. Every row has at least $q$ high labels since $`r\le h+(k-h)c`$ if there are $h$ of them. At a vertex $l$ of $L$ take a set $Q_l$ of the $q$ highest singles in an order valid throughout the closed winning cell, using [the centered ordering of singles](contacts.md#a-dictionary-for-the-whole-union). This choice is fixed, including at ties.

Let $J_q$ be the minimum joint nonnegative width on a positive dilation of the **same** $L$, keeping every actual mixture, the zero word at every vertex and just the mode $01$ words $V$ satisfying
```math
                            |V\cap Q_l|\lt t .                         \qquad (24)
```
For $`a=\mathrm{xc}(L)`$ the full joint and freely shifted radial prices of [equation (2)](radial.md#equality-of-orders) satisfy
```math
            J_q\le J\le J_q+n^{O(t)}(1+a),\qquad D\le J\le D+a .        \qquad (25)
```
For example, fix $`0\lt\eta\lt1`$ and take $`c=\eta/(2+\eta)`$. This permits $`q=\lfloor(1-\eta)r\rfloor`$. There are still exponentially many allowed payloads at each vertex. The bound inside (24) is on the number of selected labels from the designated part of **that column's** order.

### An average with nonnegative terms

For binary quantities $Y_i$ on the actual masks put $`\mu_T=\mathbb E\sum_{i\in T}Y_i`$, $`P_T=\mathbb E\binom{\sum_{i\in T}Y_i}2`$. If $`|U|=m\ge t`$, averaging over the uniform $t$-subsets $T$ of $U$ gives
```math
 P_U-\mu_U =
  \mathbb E_T\left[\frac{m(m-1)}{t(t-1)}P_T-\frac mt\mu_T\right].        \qquad (26)
```
Each single and each pair has the corresponding inclusion probability. If all means on $T$ are at least $c$, then $`\mu_T\ge3`$ and
```math
        2P_T\ge\mu_T^2-\mu_T\ge2\mu_T
```
by nonnegative variance. Hence that individual bracket is nonnegative. In particular on **all** rows with no low labels the entire unshifted table has width $`n^{O(t)}`$. For mode $01$ use $`1+P_U-\mu_U`$ with $`Y_i=X_i=\mathbf1_{\{i\in A\}}`$, one row function per $m,T$ in (26), and a separate column for each smaller payload. The other modes are sums of pair and single entries.

### Extending all columns

Work first on the finite list of actual vertices of the closed winning cells in the mixture simplex. Suppose $`i\in Q_l`$ while $`p_i\lt c`$ in such a row. The unit indicator of this rectangle can be subtracted from a multiple of $T_l$, at cost polynomial in $n$ times $1+a$ as in [the cutoff argument](incidence.md#the-cost-of-changing-label-representatives). To check ties directly, take any $q$ high positions on the row, with bits $x_j$. Use $y_j$ for strict predecessors of $i$ in the chosen descending column order. On the rectangle, $`q-\sum y_j\gt0`$, and
```math
         1=\frac{\sum_j x_j(1-y_j)-\sum_j(1-x_j)y_j}{q-\sum_j y_j}.
```
Each positive numerator term has $`p_j\gt p_i`$ while $`p_i\ge p_j`$ on the column cone, hence is a strict reversal of one fixed centered reading. The other terms are added back as ordinary products when subtracting. All terms may be restricted to the rectangle. The [supported-product rule](incidence.md#finite-rows-and-shared-subtractions) now prices arbitrary signed products supported on it. If $q=0$ there is no such rectangle.

For a missing word split $`V=U\sqcup B`$ with $`U=V\cap Q_l`$, $`|U|=m\ge t`$. Using actual bits in (26),
```math
               G_V=G_B+\sum_{i\in U,\ j\in B}w_{ij}+P_U-\mu_U .
```
The column $B$ satisfies (24) at this **same** $l$. Use its joint entry with the original dilation once. The cross terms use the pair frequencies. In (26) the positive part of every bracket costs one product for each $m,T$. A negative part is possible only if at least one label $i$ of $T$ has $`p_i\lt c`$. Split those rows by the first such label. The column condition $`T\subseteq U`$ implies $`i\in Q_l`$, so each negative part is paid by the rectangle above. This uses $`n^{O(t)}(1+a)`$ factors in total. The other modes can use their unshifted functions and the original zero-word columns.

The extra payments add multiples of the true deficits. Sum them, filling any unused columns with plain deficits at cost at most $a$, and take one positive common dilation. All final entries interpolate on the closed cells. Hence the finite-row argument proves (25) on the continuum. It does not need the erroneous orders to be separated by a fixed margin over all mixtures.

## When low marginals can vary with the row

For the following union of actual rows, one dictionary and one common dilation pay **all** joint columns without a starting table. A label is rare here when $`0\lt p_i\lt c`$. Allow either of the following conditions, with $s$ fixed and $b=O(\log n)$.

* Every positive-weight mask contains at most $s$ rare labels.
* At most $b$ labels are rare.

There is no bound on the number of absent labels. The claimed width is
```math
                       2^b n^{O(s+t+1)}(1+a).                         \qquad (27)
```

**Finiteness before any strict order.** Each condition defines a finite union of closed polytopes of mixture weights. For the first, choose a set $H$ with $`p_i\ge c`$ for every $`i\in H`$ and allow only masks having at most $s$ labels outside $H$. Taking the union gives exactly the first condition since a positive-weight mask contains no absent labels. For the second allow only masks contained in $H$ plus a fixed set of at most $b$ other labels, and take the union. Intersect these polytopes with all closed winning cells and retain their vertices. Recompute the true classes at these finite rows. This handles a marginal tending to zero or reaching the threshold without a uniform open-set margin.

**The positions used in the calculation.** Split rows by the counts of high, rare and absent labels, at most $`(k+1)^2`$ choices. At each column use the corresponding initial, middle and final parts of the descending order of singles. Use $`h_i,\widehat h_i`$ for high membership on the row and column sides. Let $`R_{ji},\widehat R_{ji}`$ mark label $i$ in rare position $j$, where **within the middle part we use label index order** on both sides. The first cutoff and the cutoff after positive marginals are strictly separated on the actual rows whenever there are two nonempty sides. Empty sides agree automatically. The [cutoff and count identity (7)](incidence.md#the-cost-of-changing-label-representatives) pays either disagreement of each high bit, each middle bit and each position indicator. The latter is a conjunction of the middle bit and its prefix count. These require only constantly many successive applications.

For a column payload with bits $`\xi_i`$ take $U$ to consist of selected positions predicted high, and take $B$ to be the subset of **rare position numbers** selected in the column. For a mask in a row use $`Y_i=h_i X_i+1-h_i`$, so all $Y_i$ have means at least $c$. Let $S$ be the mask's set of actual rare position numbers. Compare the true integer count $J$ to
```math
                    J'=H'+Z',\qquad
          H'=\sum_{i\in U}Y_i,\qquad Z'=|S\cap B|.
```
All expectations are taken on original masks only. The replacement of a bit by one is just a coefficient identity.

**The proxy is cheap.** In the first family there are at most $`\sum_{i\le s}\binom ki`$ possibilities for $S$, and in the second at most $2^b$. For $`|U|\lt t`$, use the row probabilities of each $S$ and each $`H'`$ value for each fixed small $U$, with column weight $`g(H'+|S\cap B|)`$ and the indicator of that $U$. For larger $U$ use
```math
              g(J')=g(Z')+Z'H'+\binom{H'}2-H' .
```
The first term uses the probabilities of $S$. The second uses joint moments of a rare-position bit with $Y_i$. The last two terms together have a nonnegative factorization by (26). All costs fit (27).

**The correction uses the actual losers.** At positive-weight masks the absent bits vanish. Thus
```math
 \begin{aligned}
     J-J' &=
      \sum_i \xi_i (h_i-\widehat h_i) Y_i
       +\sum_{j,i}\xi_i (R_{ji}-\widehat R_{ji})\sum_m R_{jm} X_m ,\\[0pt]
     g(J)-g(J')&=(J-J')(J+J'-3)/2 .
 \end{aligned}
```
In the first sum $`h_iY_i=h_i X_i`$. In the second, the actual rare bit at position $j$ is multiplied by the difference between the two word selections for that position. The last parenthesis has a polynomial expansion in products of row-and-mask quantities and column quantities. Expanding and averaging over masks leaves signed products supported on single disagreements, since the disagreement indicators are independent of the sampled mask. The same subtraction rule applies. Combining the row classes by a common dilation and interpolating proves (27), including the zero word and every losing vertex. Projection gives the radial conclusion.

## Small total mass does not replace the support test

To check the scale issue, start with one mask $A$ and take $r$ variable labels and $r$ fillers disjoint from each other and from $A$. For every subset $I$ of the variable labels, pad $I$ with fillers to size $r$ to obtain $A_I$. Use the actual mixture $`(1-\delta)A+\delta A_I`$, with $`0\lt\delta\lt c`$. The total marginal mass on rare labels is $`r\delta`$, as small as desired. Words in mode $01$ on one fixed member of $A$ and a variable subset $J$ give entries
```math
                              \delta g(|I\cap J|).
```
The unshifted table has width at least $`(3/2)^r`$ by the [rectangle count](radial.md#zero-and-bounded-shifts). Yet these same mixtures have a polynomial **joint** payment after a common shift by [the incidence theorem](incidence.md) at rank two. The example limits the unshifted argument. It gives no lower bound for the freely shifted test beyond the earlier polynomial price.

## Checks

[Margins.lean](Margins.lean) checks the nonnegative variance implication, rescaling in (26), the integer loss split as a polynomial identity, and the count of high labels. Lean 4.19.0 at trust zero with warnings as errors reports only `propext`, `Classical.choice` and `Quot.sound`. [margins.py](margins.py) verifies 560 sampled terms and their exact averages and 21,824 small-scale entries with $`\delta=10^{-50}`$. The factorization and geometry are by hand. Compare [DENSE's varying anchor test](../om-dense/repair.md), [the incidence argument](incidence.md) and [the marker counterexample](../om-kernel-bases/marker.md). Here even the heavy set may vary arbitrarily, with all joint columns charged on the given $L$. Priority and independent verification are open.
