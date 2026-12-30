# How much mass must change under one common perturbation?

**Quantitative bound.** Use [the table and four columns (1)–(3)](budgets.md). Fix the representation first. For $r=p$ and $`p,q,t=\Theta(n)`$, at width below a small constant times $`qp^2`$ there are two refinements sharing a negative optimizer such that a positive fraction of the tested columns have normalized payment distance at least

```math
 \Omega\!\left(\delta\min\{1,\sqrt{q/b}\}\right).                    \qquad (5)
```

Here $`\delta`$ is the relative weight step. We can take it arbitrarily small within the common optimizer patch. There is no representation-independent radius. The distance is total variation between the distributions over physical factors paying for the **same** mixed difference. No smoothness of the factors is needed. The [interval comparison](intervals.md) attains this order on these tests, with an explicit additive cost on any supplied pair.

## One ordinary length for each tag

Use $`p\ge8`$, increasing the number of long-chain lengths to at least $2p$ if needed, or taking $p$ smaller by a constant factor. Set $`\mu_{lj}=l`$ in every cell. Use all tests

```math
 T=(h,l,j),\quad 1\le h\le\lfloor p/4\rfloor,\quad
 \lceil 3p/4\rceil\le l\le p,\quad j\in[q].
```

Their number $N$ is at least $`qp^2/32`$. Use all other items zero at the common prefix $h$. At every price only $`z_{l1}`$ in (2) loses. Its normalized slack is the interval sum

```math
 A_T(X)=\sum_{h\lt a\le l}X_{aj}.                                  \qquad (6)
```

All three other columns tie, including both words at $`d_h`$.

Choose the final step in the actual ambient price small enough throughout a neighborhood of unit weights. Take $X$ with $`|X_{aj}-1|\lt 1/(1000p)`$ inside an open box on which the entire negative winning face is fixed. This is possible because the scores depend affinely on the weights and the negative term has finitely many vertices. Avoid the comparison hyperplanes that are not identities. Take **one** maximizing translate for all tests and perturbations in this box. One can take a trace representative by first tilting toward the edge and then perturbing generically in the wall, as in [the parent grid](../common-zero-columns/grid.md#a-rectangular-grid-of-winners). All these choices can be made simultaneously for any finite list of grids by avoiding a finite union of proper hyperplanes. Each grid has its own translate.

Consider directions $d$ with the following analysis probabilities.

* With probability $`1/4`$ use $`d_{aj}=a/p`$ and with probability $`1/4`$ use $`d_{aj}=(a/p)^2`$.
* Otherwise assign distinct binary strings of length $`\lceil\log_2 q\rceil`$ to items. Use a uniform binary vector of that length and set $`d_{aj}`$ equal to the dot product modulo two with the string of $j$. Any two distinct items disagree with conditional probability $`1/2`$ by toggling a differing bit.

Take $`X^d_{aj}=X_{aj}(1+\delta d_{aj})`$ with $`0\lt\delta\le1/4`$ small enough that every direction stays in the box. These are finitely many exact rows. The ratio $`r_T^d=A_T(X^d)/A_T(X)`$ equals $`1+\delta m_T^d`$, where $`m_T^d`$ is the weighted mean of $d$ in that interval and item.

## Counting slots by ratios

Use the same row functions throughout, denoted by $f$ at the base and $`g^d`$ at the perturbation, normalized by the common final step. Write $`u_T`$ for (2). Let

```math
 \pi_s(T)=\frac{f_s|u_{T,s}|}{A_T(X)},\qquad
 E_d(T)=\frac{\sum_s |g^d_s-r_T^d f_s|\,|u_{T,s}|}{A_T(X)}.          \qquad (7)
```

By the three ties, $`\pi(T)`$ is a probability vector and $`E_d(T)`$ is exactly $`2r_T^d`$ times the total variation distance to the analogous vector at $`X^d`$. These are the actual positive payments on $`z_{l1}`$. The signed residual sums to zero. All slots erased at the boundary give zero. Even if some slots enter only at the perturbed price,

```math
 E_d(T)\ \ge\ \delta\sum_{s:f_s\gt0}\pi_s(T)|y_s^d-m_T^d|,
 \qquad y_s^d=(g^d_s/f_s-1)/\delta .
```

Each $`y_s`$ is one fixed list over directions, independent of $T$. It need not be a linear functional of $d$.

For $`0\lt\tau\le1/8`$ we claim

```math
 \max_d \Pr_T[E_d(T)\ge\delta\tau/32]
 \ \ge\ \frac1{32}\left(1-\frac{b(3+80p\tau)^2}{N}\right),          \qquad (8)
```

using uniform tests. In fact the maximum may be replaced by the direction average.

Call $T$ close to slot $s$ if $`f_s\gt0`$ and $`\Pr_d[|y_s^d-m_T^d|\gt\tau]\lt1/16`$. Two tests close to the same slot cannot have different items. The item directions separate distinct items by one with probability $`1/4`$, while the combined exception probability is below $`1/8`$. On each of the two moment directions their means differ by at most $`2\tau`$, since neither direction can be exceptional.

For values between zero and one, replacing the weights by ones changes the interval mean by at most $`2/(1000p)`$, by subtracting the unweighted mean in the numerator. Thus the unweighted first and second moments of two such tests differ by at most $`e=2\tau+4/(1000p)`$ each. For $L=l-h$ the mean and variance of the positions $`a/p`$ are

```math
 \frac{l+h+1}{2p},\qquad\frac{L^2-1}{12p^2}.
```

The variances differ by at most $3e$. Both intervals have length at least $`p/2`$, so their lengths differ by at most $36pe$. Their endpoint sums differ by at most $2pe$, hence each endpoint differs by at most $`19pe\le40p\tau+1`$. Centering at any one close test yields at most $`(3+80p\tau)^2`$ close tests per slot.

For a test close to no slot the expected baseline mass of slots with error above $`\tau`$ is at least $`1/16`$. This mass lies in $`[0,1]`$, hence is at least $`1/32`$ with probability at least $`1/32`$. Apply (7) and count the uncovered tests. This proves (8). The proof works under any simultaneous choice of nonnegative factors. Splitting one slot into many pays for the increased width. Equal column functions up to positive scale can also be merged first, in which case (8) still applies with the resulting width and payments.

Take $`b\le qp^2/4096`$ and $`\tau=\min\{1,\sqrt{q/b}\}/2048`$. Then $`b(3+80p\tau)^2\le18b+12800qp^2/2048^2\le N/2`$. Since $`1\le r_T^d\le5/4`$, this proves (5) on at least a $`1/64`$ fraction for one direction. For a distribution on a finite list of selectors and traces the direction average in (8) also gives one direction with this conclusion in the joint distribution. Each comparison is still between two refinements of the **same** grid.

## Exact gap for the counting question

At $`b=O(D\log D)`$ the lower bound in (5) is $`\Omega(\delta/\sqrt{n\log n})`$. To exclude counting, it would suffice to prove that **whenever** a counting-size pair exists, some comparable-cost redesign and one simultaneous choice of columns and nonnegative rows make the mean distance over these tests $`o(\delta/\sqrt{n\log n})`$ for every direction in the list on even one such grid and admissible step. Existence of one stable comparison chosen after the prices does not give this. No upper bound this small is established. [The interval control](intervals.md) illustrates the price of attaining the scale in (5) without any premise of cheapness for the residual problem.
