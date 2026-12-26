# Projecting the same residual list

LIFT · necessary tests for [integral equality](integral.md)

Suppose $`b_n^2 K\to7/150`$, with the three residual groups and $U$ from (5)–(6). Partition the whole cube into subcubes $B$. The partition can be chosen after seeing the whole list. For example it may record the transcripts of any deterministic adaptive coordinate-query tree. Let $`s_B,t_B`$ be the numbers of free signs of each block in $B$. Define

```math
 c(\mathcal P)=\sum_{B\in\mathcal P}
 \frac{|B|}{4^n} b_{s_B} b_{t_B},\qquad r=\sum_i r_i .
```

The same argument works for pieces parametrized bijectively by independent signs on which every original sign is a signed copy of one parameter or a constant, provided the two block products reduce to signed products on disjoint groups of $`s_B,t_B`$ parameters. Additional unused parameters are allowed. The substitution preserves degree two. For the size comparison with a uniform cell below, require both products nonconstant on every piece.

## Matching of the individual labels

For all such partitions, on group $i$,

```math
 \sum_{j\text{ in group }i}\sum_{B\in\mathcal P}
 \big|u_j(C\cap B)-u_j(C_i\cap B)\big|
 \le 8H r_i c(\mathcal P)+o(1).
 \qquad (7)
```

Indeed bound the positive part of each difference by (1) on the free signs at cap $h$, adding back the two other light cells and the heavy overshoot on the piece. The price on a piece is $`h|B|b_{s_B}b_{t_B}`$, since unused parameters can be fixed first. If a product is constant the same estimate follows by ignoring the empty block when the requested cell is feasible, and is immediate otherwise. The additional masses sum to $o(1)$ by the decomposition. Twice the positive part minus the signed difference gives the absolute value. The sum of signed differences tends to zero. All error terms are uniform in the partition. One may even use **different partitions per label** by replacing $`r_i c(\mathcal P)`$ with the sum of their costs.

Thus $`r c(\mathcal P)=o(1)`$ suffices for matching up to vanishing sum error. This includes leaving any fixed positive fraction in each block and also leaving $`s,t`$ free per block whenever $`r=o(\sqrt{st})`$. In particular the first and second groups have the same projected heavy and partner probabilities, to vanishing total error, even after observing nearly all signs provided sufficiently many remain free.

## Detecting the occupied set

Write $`m_B=|C\cap B|=|B|/4`$ on pieces with both products nonconstant. Each partner has the same number of words on this piece. Because the residual groups carry at least the target mass on each partner up to total deficit $o(1)$, (7) implies

```math
 \sum_B\left(\sum_i (P_i/m)m_B-\sum_i F_i(C\cap B)\right)_+
 \le 8H r c(\mathcal P)+o(1).
```

The main family already supplies $`h\mathbf1_U`$ on the heavy cell up to sum error $o(1)$, and its total overshoot together with all other labels is $o(1)$. Since $`1-\sum_i P_i/H=2/9`$, this gives

```math
 \frac1m\sum_B\left(|U\cap B|-\frac29 m_B\right)_+
 \le 8r c(\mathcal P)+o(1).
 \qquad (8)
```

For example, if some union of leaves approximated $U$ on $C$ with $o(m)$ errors, the left side would be at least $`(7/9)(14/75)-o(1)`$. Thus no such low-cost partition can recognize the integral occupied set, even though the same set is recognized on $C$ by thresholding the sum of the $o(n)$ residual labels with small error. More precisely $`\sum_i F_i`$ vanishes in mass on $U$, while off $U$ in $C$ the total shortfall below $h$ is $`\epsilon+o(1)`$. A threshold $`\gamma_n h`$ tending slowly to zero in units of $h$ makes at most $`(4/225+o(1))m`$ errors. This follows by Markov on $U$ and charging at least $`(1-\gamma_n)h`$ for each false positive. No claim of coordinate-query access to these residual labels is needed.

## What the integrality step adds

Keep only the elementary requirements of incidence size, first moment, negligible excess over one and a positive fraction of holes. For $n$ large take disjoint sets of exactly $N$ words inside $C$ and $`k=\lfloor(14/75)T\rfloor`$. Unit multiplicities on $k$ sets give support fraction tending to $`14/75`$. Multiplicity one half on $2k$ such sets gives the **same** total cost and mean coverage, zero excess, enough untouched words, but twice the limiting support fraction. This drops integer incidence and isolates exactly the identity used in (5). It does not purport to satisfy the earlier exact partition condition or to use quadratic supports.
