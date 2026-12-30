# Any finite fractional menu at fixed relative contrast

**Author counterexample.** Enlarge the [threshold control](thresholds.md) to a box of **constant** relative width. In the [test (1)](variation.md) let

```math
 1-\delta\le X_{aj}\le1+\delta,\qquad 0\lt\delta\le1/128 .
```

For **any finite collection** of these prices with arbitrary fractional assignments, one common summand with lift size

```math
 O\left(n^{(3+\log_2 7)/2}\log^2(2n)\right)                          \qquad (28)
```

suffices for the same bound on the width against **all** translated word columns. The designer can also cover a relative neighborhood of the collection inside the feasible price family. The constant is independent of the number of prices. This includes every price of any prescribed finite bit length simultaneously, and in particular every sign matrix and selector tuple in [the near-cubic lower bound](contrast.md) at fixed $\delta=1/128$. It includes cyclic whole-edge assignments, arbitrary ties, and assignments where the totals do not determine the edge splits. In terms of $D$, the exponent before logarithms is less than $1.452$.

Thus any near-cubic lower bound in this box must go beyond a fixed finite menu chosen before redesign. The lower bound (25) on residual versus cost and this ceiling concern **the same numerical tests** when restricted to the sign experiment. The adverse case is real. A low-cost representation necessarily gets around the small-residual hypothesis even after the allowed stripping. This does not settle a smaller diverging gain, or the minimum for the entire continuum.

## One fractional cut problem per selector

Use the notation and cut function $F$ from [the small-contrast calculation](thresholds.md#recover-one-side-of-a-most-violated-cut). Take any maximizer $(A,J)$ of $F$, not assumed to have value zero. Require only nonnegative totals within incident capacities for now. Let $S$ be the union of these two sets. For any vertex $v$ let $Q_v$ be the opposite part intersected with $S$, put $`r_v=|Q_v|`$, and write $b_v$ for its total, including right totals in this notation. Use unordered weights across the two parts. Then

```math
 g_v=b_v-X(v,Q_v),\qquad d_v=|g_v|,\qquad
 g_v\le0\ (v\in S),\quad g_v\ge0\ (v\notin S).
```

These are the one-vertex removal and addition conditions. More strongly, if $I$ consists of left labels and $T$ of right labels, with **all** of them inside $S$ or **all** outside, then

```math
 \sum_{a\in I} d_a+\sum_{j\in T}d_j\ \ge\ X(I,T)
        \ \ge\ (1-\delta)|I||T| .                                    \qquad (29)
```

Indeed remove both subsets in the first case or add both in the second. The gain is their mutual edge weight minus the two sums of gaps. A positive gain contradicts maximality. In particular, on at least one part every outside gap is at least $(1-\delta)/2$.

## Correct a list of estimated counts

Choose $\eta=1/(1024n)$. Write $[x]$ for rounding down on a fixed translated grid of spacing $\eta$. Start with $z_v=[b_v]$. A simultaneous update uses only the old estimates.

1. Let $k_v$ be a nearest integer to $z_v$, clipped to the interval from zero to the size of the opposite part. Use a fixed tie rule. Order each part by increasing $z$, breaking ties by label.
2. Let $M_v$ be the first $k_v$ opposite labels in their order. Replace the estimate by

```math
 z'_v=\left[b_v-\sum_{u\in M_v}(X_{vu}-1)\right].                    \qquad (30)
```

The guesses for the two ends of an edge need not be compatible. The point is to get close enough at **one maximizing cut**. The estimates need not recover a hidden assignment or converge to integer totals.

Define

```math
 e_v=\left(|z_v-(r_v+g_v)|-d_v/4\right)_+,\qquad E=\sum_v e_v .
```

We claim $E'\le E/8+(p+q)\eta$.

For the left updates, let $\ell$ be the number of right labels in $J$ omitted by the first $`|J|`$ places of the right order, hence also the number of intruders. Pair the omissions with the intruders. An omitted label $j$ is no earlier than its paired intruder $j'$. Comparing estimates to $`|A|-d_j`$ and $`|A|+d_{j'}`$ gives

```math
 \tfrac34(d_j+d_{j'})\le e_j+e_{j'}.
```

For each left label $a$ the guess differs from $J$ in at most $`2\ell+|k_a-r_a|`$ elements, by comparing two prefixes first. Since $r_a$ is an available integer,

```math
 |k_a-r_a|\le 2|z_a-r_a|\le 2e_a+\tfrac52d_a .
```

The exact center $r_a+g_a$ equals $`b_a-\sum_{j\in J}(X_{aj}-1)`$. Thus

```math
 e'_a\le\eta+2\delta e_a+
       \big(2\delta\ell-(1/4-5\delta/2)d_a\big)_+ .                   \qquad (31)
```

The last term can be positive only for $d_a\lt\ell/4$. If $\ell\gt0$ take the set of such left labels inside $S$ and apply (29) with all $\ell$ omitted right labels. Their number times $\ell$ is at most twice the sum of omitted right gaps since $1-\delta-1/4\ge1/2$. Do the same for the outside labels with the intruders. Combining both sides,

```math
 \ell\,\#\{a:d_a\lt\ell/4\}\le
  2\sum_{j\ \mathrm{omitted\ or\ intruding}}d_j
  \le\tfrac83\sum_{j\ \mathrm{right}} e_j .
```

This also holds at zero omissions. Summing (31) over the left, the cost of misordering is at most $`(16\delta/3)\sum_{j\ \mathrm{right}}e_j`$. The symmetric argument proves the claim since $(2+16/3)\delta\lt1/8$. This is where using simultaneous changes of **two sets** in (29) matters. Charging every misordered label at every opposite vertex would lose a factor of order $n$.

## A final exact comparison

Initially $E\le(p+q)(\delta n+\eta)$. After $2\lceil\log_2(2n)\rceil+3$ updates we have $E\lt1/16$ by the geometric series. On the part with all outside gaps at least $(1-\delta)/2$, each outside estimate is at least $r_v+3(1-\delta)/8-1/16$ and each inside estimate at most $r_v+1/16$. Thus that part's maximizing subset is a prefix of the final order. On the other part the nearest clipped integers satisfy $k_v\le r_v$ inside and $k_v\ge r_v$ outside.

Suppose the right side recovered $J$ as a prefix. For every right prefix of length $l$ evaluate the right side of [formula (16)](thresholds.md#only-two-sums-per-pair-of-orders) with $H_a=k_a$ and this final right order. **Here it is a restricted maximum.** Include all left labels with $k_a\lt l$, exclude all with $k_a\gt l$, and optimize freely on equality. Expanding by (15) gives exactly the indicated expression regardless of how the ranks were chosen. Thus every value is a genuine cut value and at $`l=|J|`$ the choice $A$ is allowed. Evaluate both ways round. The largest value is precisely the maximum violation, including at ties. Requiring all these values nonpositive and the correct total therefore certifies the original assignment conditions.

## Cost and quantifiers

Use the exact gate and price cone conversion as in [the threshold construction](thresholds.md#a-short-certificate-for-all-selectors-together). All choices are made from the price alone. The only new operations are the estimates and the repeated use of (15).

* In the bounded range $[-2n,3n]$, the fine grid has $O(n^2)$ positions, read by $O(\log(2n))$ binary maxima per value with a fixed margin at its boundaries. After a common shift and integer rescaling, comparing two rounded values or determining the nearest integer and clipping costs at most $O(\log(2n))$ more maxima. In particular a nearest-integer tie on the grid is resolved by a comparison of **integer** indices with a fixed threshold, with equality allowed on the specified side. Recover orders and ranks by sorting distinct index and label keys.
* For the left updates only the first type of sum in (15) is needed, using the right order and $H_a=k_a$ and the matrix $X-1$ entrywise. For the right updates repeat with roles reversed and their own integers. The blocking, batched lookups and seven-product identities apply to bounded signed weights by handling their two signs. Every update costs $`O(n^{(3+\log_2 7)/2}\log(2n))`$ maxima for **all** selectors together. The final sums use $X$. Charge one physical binary maximum per occurrence, regardless of fan-out. There are $O(\log(2n))$ rounds. The linear validity conditions and inequalities enforcing exact gate height give (28).
* For a finite menu choose one grid translation keeping every possible raw estimate $`b_v-\sum_{u\in M}(X_{vu}-1)`$ for every tested price, selector, label and subset $M$, including empty, off the **boundaries** of the grid. Only finitely many shifts modulo $\eta$ are forbidden. Take a common positive safety margin less than half the minimum distance. Require every rounded estimate to be in range and its raw input to lie between the appropriate consecutive grid points with that margin, verifying the integer search decisions as in step 1 of the threshold construction. This also works in relative neighborhoods of the menu by continuity of all these finitely many linear forms. At exact gate height no other accepted price can bypass the cut comparison. Homogenize by the penalty scale as before. At zero scale impose zero prices. Use the scale lemma once for the whole family.
* One need not list the subsets in the certificate. For rational price coordinates of bit length at most $B$, the raw estimates have denominators at most $`2^{O(n(B+1))}`$ by multiplication of denominators. Take a dyadic shift smaller than half the smallest possible **nonzero** separation of a raw estimate from an unshifted grid point and a margin less than half the shift. The separation before shifting is at least one divided by the product of that denominator bound and $1024n$. This gives polynomial-bit constants for polynomial-bit $B$ and a polynomial-bit penalty and box. Counts are independent of $B$.

The cut argument works for arbitrary reals. The lift construction additionally needs a separated grid. A continuous total can be placed exactly on a grid boundary, so the finite result gives no common ceiling (28) over the full continuum. In particular the scale in the support conversion may grow as margins shrink. A witness chosen **after** the summand is also a different quantifier.

All claims here are about the elementary, tractable fractional allocation family. The unrestricted correlation support remains outside this certificate.
