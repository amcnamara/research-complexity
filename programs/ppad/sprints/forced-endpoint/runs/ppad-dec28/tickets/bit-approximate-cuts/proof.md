# Two balanced cuts still cost exponential rank at fixed total variation error

**WIDTH · structure · candidate.** Yes. On the locality-two selector matchings, take any two balanced partitions of the labelled bits. Even if their two real matrices cancel without limit, approximating the uniform endpoint law to total variation $`1/10`$ requires total rank

```math
 R\ge \frac{629}{800}\,(4-2\sqrt{2})^{\lceil(k+1)/4\rceil},
 \qquad
 \log_2 R\ge (k+1)/16-O(\sqrt{k}).
```

Here $k$ is the treewidth of the graph of centres. The estimates hold simultaneously. The second comes from looking only at typical selector counts. The minimum total rank over choices of up to two cuts is $`2^{\Theta(k)}`$ by the one-cut upper bound. Only the **sum** has to be a probability law.

## Exact observation and cost

Use [the printed construction](https://github.com/amcnamara/research-complexity/blob/04106c903d0859e1dc4d8dc566244ee858b9d841/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-width/selectors.md#the-printed-maps) on a connected simple graph $G$ with $`n\ge2`$ vertices and $l$ edges. Each printed output bit has at most two inputs. We recall what matters about its labels. The genuine graph is a matching plus isolated words. In addition to the disabled source edge, there are $`2^{n+l}`$ enabled edges. An enabled endpoint has all enables one, printed colour $b$, a phase bit $t$, independent data bits $`a_i`$ and selectors $`d_e`$, and one copy per oriented graph edge $`e=(i,j)`$,

```math
 z_e=\begin{cases}
 a_i & d_e=0,\\[0pt]
 a_j & d_e=1.
 \end{cases}
```

On a tail both auxiliary bits of each edge are zero. On a head the selected auxiliary is the copied bit and the other is zero. Both phases have one label per data and selector assignment. The two disabled labels are the all-zero source and its successor with $`c=b,t=1`$ and other bits zero. The target $U$ is uniform on all endpoints, optionally excluding the source. It has enabled mass $`\alpha`$ and remaining mass $`\eta`$ satisfying

```math
 \alpha=1-\eta,\qquad
 \eta\le(2^{n+l}+1)^{-1}\le 1/9 .
```

Use [the parent marks](https://github.com/amcnamara/research-complexity/blob/d36b88dc56c9ab85332ce5bc8b879b16b914b8dc/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-limited-cuts/cuts.md#precise-balance-and-bounds), chosen from the data bits using $G$ alone. A balanced cut puts between one third and two thirds of the marks on either side. Each such split separates the ends of a matching of at least $`\lceil(k+1)/4\rceil`$ graph edges, counting the placements of their data bits. In brief, maximizing the minimum crossing cover size over marking sets gives a parameter $v$ with $`k+1\le4v`$ by recursive decomposition with a boundary of size $`3v`$. The crossing graph is bipartite, so its minimum cover and maximum matching have the same size. The proof below works for **any** two physical cuts admitting crossing matchings of size $s$. We can always take $`s=\lceil(k+1)/4\rceil`$ with the stated marks.

The two cuts and arbitrary real functions $`M_1,M_2`$ may be chosen after the whole printed description is known. Each cut stays fixed as the word varies. Write $`r_j`$ for the ordinary real matrix rank of $`M_j`$ on its **own** cut and $`R=r_1+r_2`$. Allow a zero term, and combine products on the same unordered split before measuring its rank. Wires and coefficient precision can be free. Require $`Q=M_1+M_2\ge0`$ on the whole cube with $`\sum_x Q(x)=1`$ and $`\mathrm{TV}(U,Q)=\frac12\|U-Q\|_1\le\delta`$. There is no bound on the summand norms. There is no shared random choice of representation at evaluation time. All probabilities used to choose tests below describe the target or an average in the argument.

## A common diagonal in every enabled stratum

Partition the cube by first taking the event that all enables are one and the colour is $b$. Split that event by $`y=(t,d)`$, and use one exceptional bin for everything else. Write $`p_y`$ and $`m_y`$ for the target and output masses. On each enabled stratum $`p_y=\alpha/2^{l+1}`$. Importantly, these probabilities never condition on correct copies, correct auxiliary values or a particular setting of the data.

In a stratum, the legal values of the remaining bits form groups, one for each free data bit, with all copies of that bit in its group and other bits pinned. The group values are independent fair bits under the conditional target. Write $`h_j=h_j(y)`$ for the number of groups that split across cut $j$.

Fix one crossing graph matching of size $s$ per cut, **before** exposing the selectors. Each of its edges has its copy $`z_e`$ on one side of that cut. If $`d_e`$ chooses the data bit on the opposite side, that group splits. The matching makes these centres distinct and the $s$ selectors are independent under the target. So there are counts

```math
 h_j(y)\ge H_j(y),\qquad
 H_j\ \sim\ \mathrm{Binomial}(s,1/2)
 \quad\text{under the enabled target}.
 \qquad (4)
```

The two counts can be dependent, even complementary.

**Pair choice.** Within a group split only on one cut take a pair of bits across it. A group split on both cuts has a pair across both. To see this, label each bit by its two sides, a two-bit mask. Take a reference bit and witnesses differing from it on the respective sides. If neither witness has the opposite mask from the reference, the witnesses have opposite masks from each other. Every pair selected in this way carries the same fair bit twice under the target.

Let $`a,b'`$ count groups split only by the first or second cut. Among the doubly split groups let $c$ count chosen pairs whose two endpoints have masks $`00,11`$ and $e$ those with masks $`01,10`$. Reverse the names of the sides of the second cut if necessary so $`c\ge e`$. Thus $`h_1=a+c+e`$ and $`h_2=b'+c+e`$.

Keep all singles and the $c$ agreeing pairs. In each pair put one bit on the row side and the other on the column side of a **new** matrix. Orient each single towards the first side of the cut it crosses and each agreeing pair towards the first side of both cuts, meaning that the row bit lies there. The imbalance $`D_j`$ counts row bits minus column bits on the first side of cut $j$. Both are nonnegative. Dropping all $e$ opposing pairs gives

```math
 D_1=a+c\ge\lceil h_1/2\rceil,\qquad
 D_2=b'+c\ge\lceil h_2/2\rceil .
 \qquad (5)
```

**Asymmetric version.** For any integers $`i,j\ge0`$ with $`i+j\le\min(h_1,h_2)`$ one can instead achieve $`D_1\ge i,D_2\ge j`$. Keep $`x=\max(0,i-a-c)`$ opposing pairs oriented for the first cut and $`z=\max(0,j-b'-c)`$ oriented for the second. At most one of $`x,z`$ is positive, since $`i+j\le a+b'+2c`$. Each is at most $e$. The resulting imbalances are $`a+c+x-z`$ and $`b'+c+z-x`$, meeting both budgets.

**Loss within this pair choice.** The factor of two in (5) can be tight even on a complete graph. Use $`4v`$ vertices with $v$ data bits of each mask and mark them all. Orient a spanning cycle cyclically and orient the other edges arbitrarily. In the all-zero selector tail stratum put each cycle copy at the mask opposite its first endpoint and every other copy at the mask of its first endpoint. Both cuts are balanced. Every group splits on both, with half the groups permitting only agreeing crossings and half only opposing ones. For any orientation of at most one pair per group, the two absolute imbalances have the form $`|x+y|,|x-y|`$, with $`|x|,|y|\le 2v`$ signed counts from the two classes. The smaller is at most $`2v`$, with equality attainable by keeping just one class. This limits the argument in a single stratum. It gives no low-rank construction for the whole law.

## Why arbitrarily large cancellation is harmless here

In each stratum let $p$ be the number of retained pairs. Sum out **every other bit** after the pins defining the stratum. No consistency test is applied to the candidate law. The target matrix in corresponding pair order is exactly $`u_y I`$ of order $`2^p`$, where $`u_y=p_y2^{-p}`$. Let $`B_y`$ be the matrix of the final output. It is nonnegative with total mass $`m_y`$. It can be zero.

Every pin and every sum over a single bit preserves products across each original cut. Factor each $`M_j`$ as a sum of $`r_j`$ products. In one such product, suppose the first factor sees $f$ column bits and the second sees $g$ row bits of the new matrix. Then $`f+g=p-D_j`$. For fixed values of those $`f+g`$ bits, multiplying by the corresponding row and column pins gives an outer product. Summing over their settings recovers the product. Hence, by subadditivity on **one** matrix,

```math
 \mathrm{rank}(B_y)\le r_1 2^{p-D_1}+r_2 2^{p-D_2}.
 \qquad (6)
```

This is the [parent product factorization](https://github.com/amcnamara/research-complexity/blob/d36b88dc56c9ab85332ce5bc8b879b16b914b8dc/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-limited-cuts/routing.md#the-competing-terms). The rank calculation survives approximation. The new restriction keeps the entire stratum mass.

Let $`T_y`$ denote overlap after the projection, the sum of $`\min(u_y,(B_y)_{ii})`$ on the diagonal. Merging cells cannot decrease overlap, since summing pointwise minima is bounded by the minimum of the sums. By [the diagonal overlap estimate](overlap.md#estimate), equations (1) and (6),

```math
 T_y^2\le m_y p_y \min\{1,r_1 2^{-D_1}+r_2 2^{-D_2}\}.
 \qquad (7)
```

The cap by one follows also from $`T_y\le\min(p_y,m_y)`$. In the exceptional bin the overlap is at most $`\sqrt{\eta m_y}`$. Apply (3) to all bins with $`\sum_y m_y=1`$, using $`1-\delta\le\sum_w\min(U(w),Q(w))`$. This gives the master bound

```math
 (1-\delta)^2\le
 \eta+\alpha\,\mathbb E_y
 \min\{1,r_1 2^{-D_1(y)}+r_2 2^{-D_2(y)}\},
 \qquad (8)
```

where the expectation is over uniform enabled selector and phase patterns. The comparison may use different pairs and orientations in each stratum. The original two ranks on the right are unchanged. This is why even a vanishing output mass on some patterns creates no normalization problem.

## Two consequences of averaging

Take $`0\le\delta\le 1`$ and define

```math
 \gamma=\frac{(1-\delta)^2-\eta}{\alpha},\qquad
 z=1/\sqrt{2},\qquad \beta=(1+z)/2 .
```

At $`\delta=1/10`$, the worst allowed $`\eta`$ gives $`\gamma\ge629/800`$. For a count $H$ as in (4),

```math
 \psi_s=\mathbb E\,2^{-\lceil H/2\rceil}
       =\beta^{s+1}+(1-\beta)^{s+1}\le \beta^s .
```

Indeed, $`2^{-\lceil H/2\rceil}=\beta z^H+(1-\beta)(-z)^H`$ by parity. Average the powers using the independent selectors on this matching. By (5), the two terms in (8) can be averaged **separately**, giving

```math
 \gamma\le R\psi_s,\qquad
 \mathrm{TV}(U,Q)\ge 1-\sqrt{\eta+\alpha\min\{1,R\psi_s\}} .
 \qquad (9)
```

This proves the first estimate since $`1/\beta=4-2\sqrt{2}`$. Different matching sizes $`s_1,s_2`$ also work with $`r_1\psi_{s_1}+r_2\psi_{s_2}`$ in place of $`R\psi_s`$. For $`k\to\infty`$, the exceptional mass vanishes. Thus every sequence with $`\log_2 R=o(k)`$ has error tending to one.

**Typical patterns give a stronger exponent.** Take the largest integer $`0\le g\le s`$ with

```math
 \pi=\Pr[\min(H_1,H_2)\lt g]\ \le
 2^{1-s}\sum_{h=0}^{g-1}\binom{s}{h}\ \le\ 1/4 .
```

The first inequality is a union bound. For each cut the mean is $`s/2`$ and the variance $`s/4`$. A deviation greater than $`\sqrt{2s}`$ has probability at most $`1/8`$ by the second moment. Hence $`g\ge\max(0,\lceil s/2-\sqrt{2s}\rceil)`$.

For any nonnegative bound $C$ on the sum inside the minimum in (8) on good patterns, $`\gamma\le\pi+(1-\pi)C`$. At the requested error this implies $`C\ge2/3`$ since $`\gamma\ge3/4`$. Apply (5) on these patterns, then apply the asymmetric construction afresh for each budget. We obtain

```math
 R\ge(2/3)2^{\lceil g/2\rceil},\qquad
 r_1 2^{-i}+r_2 2^{-(g-i)}\ge 2/3
 \quad (0\le i\le g,\ i\text{ integral}).
 \qquad (10)
```

The first inequality proves the second estimate at the start. If one rank is zero the other costs at least $`(2/3)2^g`$. If both are positive then

```math
 r_1 r_2\ge (8/81)2^g .
```

Indeed, take $i$ closest to $`(g+\log_2(r_1/r_2))/2`$. If the latter lies outside the interval, the larger rank is already greater than $`2^g`$ by integrality of the smaller one. Otherwise the sum on the left in (10) is at most $`(\sqrt2+1/\sqrt2)\sqrt{r_1r_2/2^g}`$, proving the claim.

## Attempts to evade the test

**Erase an exact witness.** Take the [old triangular restriction](https://github.com/amcnamara/research-complexity/blob/d36b88dc56c9ab85332ce5bc8b879b16b914b8dc/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-limited-cuts/routing.md#the-common-matrix) on $p$ disjoint one-edge paths in an enabled tail. It pins $`z_e=0`$ there, $`d_e=0`$ on the other edges and all data outside the paths to zero. The event has target mass

```math
 (\alpha/2)\,2^{-p}\,2^{-(l-p)}\,2^{-(n-2p)}
   = \alpha\,2^{-1-l-(n-2p)} .
```

The selected copies are independent fair bits by disjointness. For example, on four vertices use first sides $`\{0,1\}`$ and $`\{0,2\}`$ on the data, marking all four. The single edge from 0 to 3 in a four-cycle in cyclic order gives imbalance one on both cuts. Here $`l=4`$ and the mass is $`\alpha/128`$. Conditioning away the event costs exactly its mass in total variation and makes that whole matrix zero. So an exact proof by itself gives little error tolerance.

**Discard atypical selectors.** On the complete graph on 16 centres mark all data, put eight on each side of both cuts and choose one perfect matching across the halves. Put the matching copies on opposite sides in the two cuts. Now $`s=8`$ and $`H_1+H_2=8`$. Deleting enabled patterns with $`\min H_j\le1`$ discards $`\alpha\cdot18/256`$ of the target. The conditional law on the rest passes the error requirement, even with zero output in every discarded stratum. One elementary realization charges one product on a single cut per remaining label. The same example scales to any even number of centres with $`s`$ equal to half their number. Deleting the tails $`\min H_j\lt \lceil s/2-\sqrt{5s}\rceil`$ costs at most $`1/10`$ by the same variance argument. Whatever representation is used, (10) still charges its ranks. The bound already allows the entire exceptional bin and all bad patterns their maximum contribution.

**Cancel on every illegal hybrid.** In the [previous capped estimate](https://github.com/amcnamara/research-complexity/blob/89929e3465a9dc421de464e6f0382fac2fc35cc6/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-signed-width/proof.md#charge-for-an-illegal-word), let $u$ be a target atom, $T$ the overlap on enabled labels and $B$ the charge that counts $`u\min\{1,|M_j(w)/u|^2\}`$ for each off-diagonal hybrid $w$ of cut $j$. Its coarse implication using (4) is

```math
 T^2\le\alpha(3/4)^s R(T+2B).
```

It applies with many cuts as well. But on two distinct cuts take $`M_1=U+C`$ and $`M_2=-C`$ where $`C\ge u`$ is constant on the whole cube. This costs at most two extra ranks beyond representing $U$ on the first cut. Every hybrid now pays the cap. A stratum on cut $j$ has $`2^{n+h_j}`$ possible hybrids including its $`2^n`$ legal words, since each split group has two independent halves. Thus even the first cut alone contributes

```math
 \alpha\,\mathbb E_y (2^{h_1(y)}-1)\ge\alpha((3/2)^s-1).
```

All legal credit goes to that cut, so restricting the charge to credited rows and columns does not cure this example. Write $`J=2^{h_1}`$. With $`T=\alpha`$, the first cut alone makes the right side of the earlier, sharper moment bound at least $`\alpha^2 r_1(\mathbb E J^{-1})(2\mathbb E J-1)\ge\alpha^2 r_1`$ by Cauchy–Schwarz. Rank one would already pass this numerical test. In (7) the same two constants have cancelled **before** measuring any mass, and the rank bound still charges each on its own partition.

## Representation costs and scope

The [parent one-cut construction](https://github.com/amcnamara/research-complexity/blob/d36b88dc56c9ab85332ce5bc8b879b16b914b8dc/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-limited-cuts/cuts.md#one-balanced-cut-suffices-for-the-upper-bound) is exact. A bag of at most $`k+1`$ centres balances the marks after splitting the remaining components and individual bag vertices into two sides. Put each crossing edge's bits opposite an incident bag vertex. Fixing the bag data and the phase now makes the enabled label constraints separate. Together with at most two disabled atoms this costs at most $`2^{k+2}+2`$ rank.

In the same [signed circuit model](https://github.com/amcnamara/research-complexity/blob/89929e3465a9dc421de464e6f0382fac2fc35cc6/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-signed-width/proof.md#one-charge-per-physical-gate), count the $L$ physical gates in a full-scope smooth decomposable circuit with one-bit or constant leaves, real sums and binary products. At sums follow all inputs, at products a consistently chosen child with most marks, stopping when at most two thirds remain. Each stop still has more than one third. Accumulate incoming multipliers at a reused stop on its complementary bits. The [result](https://github.com/amcnamara/research-complexity/blob/d36b88dc56c9ab85332ce5bc8b879b16b914b8dc/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-limited-cuts/cuts.md#physical-gates-and-reused-contexts) is one product per physical stop. If these stops induce at most two distinct unordered partitions then $`R\le L`$. Conversely [one common layout](https://github.com/amcnamara/research-complexity/blob/04106c903d0859e1dc4d8dc566244ee858b9d841/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-width/selectors.md#matching-order-of-growth) suffices for the exact law with $`O(m^2)2^{O(k+1)}`$ gates, including full-scope pins, and construction cost $`2^{O(k+1)}\mathrm{poly}(N)`$. Here $`m=2+2n+4l`$ and $`N=\Theta(m\log(m+1))`$ counts printed bits. Full scope needs at least $m$ leaves, so the optimal $`\log_2 L`$ is $`\Theta(k+\log m)`$ even allowing this error.

On [linear-width bounded-degree examples](https://github.com/amcnamara/research-complexity/blob/04106c903d0859e1dc4d8dc566244ee858b9d841/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-width/width.md#how-large-can-the-gap-be) both costs are at least $`2^{\Omega(N/\log N)}`$. For $`k=O(\log N)`$ the upper costs can be polynomial. The simultaneous opposite-mask argument here uses at most two fixed physical cuts. It gives no unrestricted lower bound on smooth decomposable circuits or on separators. In this family $`S_c(0)=b`$ reveals the forced colour by one table entry, accessible even by a linear scan. A colour computation need never produce the label law.

See [checks and comparison](checks.md) for formal coverage, finite tests and priority limits.
