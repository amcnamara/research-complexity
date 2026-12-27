# From orbit samples to a single traversal

This supplies the scores, dependence bounds and bit budget for [the random level construction](levels.md). Fix $`\ell\ge8`$, $`M=4^\ell`$, $`K=M^2`$, $`R=2^{18}\ell`$, $`h=64\ell`$ and $`\rho=2^{-h}=M^{-32}`$. The source table is fixed throughout. Write $`N=2^{u^2}`$, $`S=1-2\Delta`$, and use the orbit sign means of [the coupling proof](coupling.md).

## Two transitions

Use [the local and global steps](../logic-path-random/scales.md#moving-within-and-between-orbits) at `57ec46dd757477e73fbe2b4f2c3fa9a4d5b78a0d`. The local transition $P$ permutes the $u$ vertex names and preserves the current orbit. The global transition $W$ permutes the $N$ matrix indices and may change the orbit. The uniform distribution is stationary in each respective space. We use the following two inputs.

* On each orbit, $P$ has norm at most $`1/2`$ off constants in uniform $`L^2`$. On the entire set of graphs, $W$ has norm at most $`1/2`$ off global constants.
* One step consumes an absolutely bounded number of bits with exact probabilities. A local permutation or the image of one matrix index under a global permutation takes polynomial bit time in $u$.

These are the earlier [padded-list contraction estimate](../logic-path-fidelity/walk.md#starting-from-the-prior-comparisons) at `867341d17871d6552ca64d5765f11ceae3d906cc` and [indexed generators](../logic-path-density/generators.md) at `c19951696a22f903c88b2ed672190cfbea6974ee`, using the specified ingredients of [Kassabov's symmetric group expansion construction](https://arxiv.org/pdf/math/0505624#page=3). For each degree $`n=u,N`$, pad the $d$ letters with identities to $`A=2^c`$ letters where $c$ is the bit length of $d$. With $`B=n^3`$ below $`n_0=(2^{45}-1)^6`$ and $`B=2n_0^3`$ above or at it, use $`J=8dA^2 B^2`$ independent letters. This costs $cJ$ bits. The cited estimate gives $`(1-1/J)^J\le e^{-1}`$ after these letters. The constants are very large. Global moves require only one image, never a list of the $N$ points.

A gap of $h$ steps has operator error at most $\rho$ from the relevant uniform projection. The bound uses the invariance of constants and their orthogonal complement. Powers need not mix in total variation from an arbitrary starting graph.

## Concentration along one stationary orbit

For a stationary run of $n$ consecutive local observations with sign mean $\mu$ on the orbit, write $`\bar X`$ for the observed average. We use

```math
\Pr[|\bar X-\mu|\ge t]\le2\exp(-nt^2/272),\qquad 0\lt t\le1. \qquad (14)
```

Here is a finite calculation including the nonsymmetric case. Write $\Pi$ for projection to constants, $`H_0=(I+\Pi)/2`$, $f$ for the centered sign, and $D$ for multiplication by $`\exp(z f/2)`$ with $`|z|\le1/16`$. Decomposing into constants and their orthogonal complements gives

```math
|\langle x,P y\rangle|
 \le \sqrt{\langle x,H_0 x\rangle\langle y,H_0 y\rangle}
```

by Cauchy–Schwarz in two coordinates. Thus $`\|DPD\|\le\|D H_0 D\|`$. We have $`\|D H_0 D-H_0\|\le(e^{|z|}-1)(e^{|z|}+1)\le4|z|`$, and $`\|D1\|^2\le1+4z^2`$ since $`|f|\le2`$, $`\mathbb E f=0`$ and $`e^y\le1+y+y^2`$ for $`|y|\le1`$. On a unit vector with constant component of norm $a$ and orthogonal component of norm $b$ the quadratic form of $`D H_0 D`$ is at most

```math
(1+4z^2)a^2+8|z|ab+(1/2+4|z|)b^2
 \le 1+68z^2 ,
```

using $`8|z|ab\le64z^2 a^2+b^2/4`$. The moment generating function of the centered sum is $`\langle D1,(DPD)^{n-1}D1\rangle\le e^{68nz^2}`$. Taking $`z=\pm t/136`$ proves (14). Compare the more general [Paulin, corrected v5, Theorem 3.11](https://arxiv.org/pdf/1212.2015v5#page=17) on nonreversible chains. We use the calculation above for the explicit constants.

## Cluster scores

For the moment start each cluster at an independent uniform graph. All steps *within* it are already the local walk. Its starting orbit has mass $`|O|/N`$ and conditional on that orbit its start is uniform. At level $j$, use $`m=4^j`$ and $`m/a`$ clusters in each row $`a=1,4,\ldots,m`$. Use the same $`R,h`$ at every level.

1. On one cluster for scale $a$, observe successive pilot runs for $`s=1,4,\ldots,a`$ in order, of lengths $Rs$, with one local step between consecutive observations, including at pilot boundaries. A pilot hits if its absolute mean is at least $`1/\sqrt s`$. Let $I$ be the indicator that the *first* hit is at $a$.
2. After $h$ local steps take a run of length $Ra$ with signed mean $`U_1`$. After another $h$ local steps from its last point take a run of length $Ra$ with signed mean $`U_2`$. Within each run use a single local step between observations.
3. Set $`Z=I\min(9,\max(0,aU_1U_2))`$. Read every run even after an early pilot hit.

Fix the orbit, and let $`w_a`$ be the probability that the first pilot hit occurs at $a$. Pilots through any scale have identical prefix laws across all longer clusters. Thus the events defining $`w_a`$ can be counted on one hypothetical pilot trajectory through scale $M$, and $`\sum w_a\le1`$.

By (14), on a run of length $Rs$ the chance of missing $\mu$ by at least $`1/(4\sqrt s)`$ is at most $`2\exp(-R/4352)\le M^{-40}`$. Each run starts marginally uniform on the orbit. A union bound suffices, with no conditioning on previous votes. If all relevant runs are accurate and $`I=1`$, then

```math
3/4\le\sqrt a\,|\mu|\le5/2 .
```

For the upper bound use the miss at $`a/4`$ or $`|\mu|\le1`$ when $`a=1`$. Thus the two later means have the same sign and scaled absolute values at most $`11/4`$, so the score needs no clipping on this event. On any failure the clipping changes the unbounded formula by at most $`a+9`$.

In the expectation of $`I U_1 U_2`$, replace each of the two $`P^h`$ gaps by $\Pi$ on this orbit. The absolute change is at most $`2\rho`$. Indeed a transition weighted by any path functional of magnitude at most one is a contraction by pointwise comparison with the unrestricted transition on absolute values and Jensen's inequality. Replace one gap at a time. The projected value factors into $`w_a\mu^2`$. Therefore, uniformly in the orbit,

```math
|\mathbb E[Z\mid O]-a w_a\mu^2|
 \le 2a\rho+(a+9)(\ell+3)M^{-40}=O(M^{-30}).
```

If no pilot hits through $M$ and the last pilot is accurate, $`\mu^2\le25/(16M)`$. Summing $`\mathbb E[Z\mid O]/a`$ over scales and then averaging over orbits proves (10). The same scale has the same score law whenever it is used, as required by (13).

## The trigger and the score

Now use one uniform initial matrix for the entire computation. Read a pair of signs separated by $h$ local steps, take $h$ global steps and repeat the pair. The trigger $G$ is one when either pair disagrees. From the last point take $h$ global steps to start the first cluster. Between consecutive clusters use $h$ global steps, continuing from the end of the previous cluster. All step letters are fresh within the allocated block of ranks.

**Trigger probability.** Write the sign as its orbit mean plus a residual of squared norm $`1-S`$. The correlation of a pair differs from $S$ by at most $`\rho(1-S)`$ because $`P^h`$ fixes orbit constants and contracts the residual. Thus the disagreement probability $a$ of one pair satisfies $`|a-\Delta|\le\rho\Delta`$.

For any bounded functions of two parts of this walk separated by a global gap, their absolute covariance is at most $\rho$ times the product of their standard deviations. Condition the centered functions on the last point before the gap and the first point after it, respectively. These are centered functions with no larger norms. Apply the bound for $`W^h`$ and the Markov property. In particular the covariance of the two disagreement indicators is at most $`\rho a`$ in magnitude, so

```math
|\mathbb E G-A|\le 2|a-\Delta|+\rho a=O(\rho\Delta).
```

**Dependence between clusters.** First ignore the trigger and fix $j$. Consider any one of the payoffs $`U(T_m)`$, $`U_0`$ or $`U(T')`$ for a *fixed* choice of subsets in [the correction](levels.md#a-deterministic-bound-for-any-data). Each uses a predetermined subset of cluster scores and depends only on their sum. All scores are multiples of $`1/(R^2M)`$, since $`aU_1U_2`$ has denominator dividing $`R^2 a`$. There are fewer than $2M$ clusters. There are at most $`1+18R^2M^2`$ possible partial sums.

Replace one intercluster global gap at a time by the uniform projection onto all matrices. Marginals stay uniform in each intermediate process. At any such cut, for each possible partial sum $s$ let $`l_s(x)`$ be its conditional probability given the previous endpoint $x$. Let $`r_s(y)`$ be the expected final payoff given that sum and the following start $y$. Both functions have norm at most one. The change in expectation is the sum over $s$ of the inner products of $`l_s`$ with $`(W^h-\Pi_{\rm all})r_s`$. Its magnitude is at most $`(1+18R^2M^2)\rho`$. The entire replacement costs $`O(R^2M^3\rho)`$.

The resulting clusters are independent as in (10)–(13). Averaging over the subsets retains the same error bound, even though there could be exponentially many subsets. By linearity the correction coefficient costs at most another factor $`\sqrt M`$ up to a constant. Thus after also averaging over levels the mean of $H$ differs from $`u_\ell`$ by $`O(M^{-20})`$. This comparison uses the small range of a single sum. It asserts no joint approximation for all possible observations.

**Relative error at the trigger.** At each fixed level $`H=1/4`$ whenever all signs within each cluster agree. In that case only the first scale can be selected, all its scores are one, and the full, baseline and quarter-sample statistics are exactly one. The cluster signs can differ across clusters. Let $`d_O`$ be the orbit minority fraction. Each marginal observed sign in a cluster on that orbit differs from its majority convention with probability $`d_O`$. The average of $`d_O`$ is at most $\Delta$, since $`d_O\le2d_O(1-d_O)`$. A union bound gives

```math
\mathop{\mathrm{Var}}\nolimits(H\mid j)\le
 \mathbb E[(H-1/4)^2\mid j]\le C_j^{\rm calls}\,\Delta ,
```

where $`C_j^{\rm calls}=O(M\ell^2)`$ is the number of calls at level $j$. This uses the pointwise range of $H$ and stationarity, with no restriction on how small $\Delta$ is. Apply the same global-gap covariance inequality between the trigger and $H$ at each level. Since the trigger has variance $`O(\Delta)`$ and the level digit is independent of the trigger, we obtain

```math
|\mathbb E[G H]-(\mathbb E G)(\mathbb E H)|
 =O(\rho\sqrt M\,\ell\,\Delta).
```

The integer threshold for $H$ is independent of the entire walk. Its rounding changes acceptance by at most $`\mathbb E G/K`$. Hence on full blocks the path mean is $`A u_\ell+O(\Delta/M^2)`$, as required in [the error calculation](levels.md#a-single-level-per-traversal).

If $`\Delta=0`$ the trigger always fails. Otherwise $`a\ge(1-\rho)\Delta\gt0`$ and some ranks trigger. On each triggered walk at least one integer threshold accepts and at least one rejects since $`1/16\le H\le3/4`$. No asymptotic estimate is needed for the exact zero equivalence. Every accepting path gives an actual unequal pair among the first four calls.

## Rank and query accounting

Let $k$ be least with $`k!\ge N`$, $`v=k+3`$ and $`V=v!`$. For a level $j$ put $`m=4^j`$. The cluster count $`n_j`$ and total call count $`q_j`$ with the trigger included are

```math
n_j=\sum_{a\le m}m/a,\qquad
q_j=4+R\sum_{a\le m}\frac ma\frac{10a-1}{3}.
```

The pilots use $`R(4a-1)/3`$ calls per cluster, the later runs another $2Ra$. The number of local steps is $`L_j=2h+q_j-4-n_j+2n_j(h-1)`$ and the number of global steps is $`B_j=(n_j+1)h`$. Start with one step between successive observations in a cluster, then extend its two long gaps. Both counts are maximized at $\ell$.

Write $`w(n)=cJ`$ for the bit width of a step on $n$ letters. The auxiliary width is

```math
s_\ell=(\ell-8)+4\ell+w(u)L_\ell+w(N)B_\ell
       =\Theta(M\ell^2).
```

The nonadaptive expected count inside each full block is

```math
\bar q_\ell=2^{8-\ell}q_8+\sum_{j=9}^{\ell}2^{8-j}q_j
          =\Theta(\sqrt M\,\ell^2),
\qquad q_\ell=\Theta(M\ell^2). \qquad (15)
```

Indeed $`q_j=\Theta(4^j(j+1)\ell)`$, so a geometric sum bounds the weighted terms by a constant multiple of the last. With a user-specified polynomial-time computable integer cap $`q(u)\ge2`$, take the largest $`\ell\ge8`$ satisfying

```math
\bar q_\ell\le q(u),\qquad
s_\ell+2\ell\le \lfloor\log_2 V\rfloor-u^2 .
```

Omit the first test when no cap is specified. The counts and means increase with $\ell$ by the formulas or by splitting half the residual level mass to a new, more costly level while increasing $R$. Compare bit lengths before allocating any tape.

Rank the traversal among all $V$ permutations. Use consecutive complete blocks of $`N2^{s_\ell}`$ ranks. Within a block take successive remainders for the following independent choices.

* A level digit of $`\ell-8`$ bits. Zero selects level 8. A positive digit of bit length $d$ selects $`j=\ell+1-d`$, giving exactly the weights in (15).
* A threshold of $`4\ell`$ bits, uniform below $K$.
* An initial matrix of $`u^2`$ bits.
* The steps in order at the selected level. Ignore unused high bits, which repeat every used choice equally often at that level.

The last incomplete block rejects, spending no calls. Its mass is below $`1/M`$ by the fit test, and the full-block mean is $`O(\Delta)`$. This costs only $`O(\Delta/M)`$ in acceptance. Thus $`|D-\Delta|=O(\Delta/M)`$ with mean at most $`\bar q_\ell`$. At any cutoff $`t\ge1`$ the probability of exceeding $t$ calls is $`O(\min(1,\ell/\sqrt t))`$ by the geometric level weights and $`q_j\le C4^j\ell^2`$. Summing the tail gives $`\mathbb E\min(T,t)=O(\ell\sqrt t)`$. The same calculation gives $`\mathbb E\sqrt T=O(\ell^2)`$.

There are two modes. In the nonadaptive version compute every address and make every scheduled call on a complete block. In the adaptive version stop on a failed trigger. The resulting bit is identical for every table and rank. Since the probability of triggering is $`O(\Delta)`$ independently of the level, expected cost in the second version is at most $`4+O(\Delta\bar q_\ell)`$ and is at most four on invariant tables. The worst-case clock for either version remains polynomial. The improvement in the worst-table *exponent* over a hard cap already occurs without using any replies to schedule calls.

## Uniformity, fallback and rates

The fit space $`r=\lfloor\log_2 V\rfloor-u^2`$ is $`\Theta(\log u)`$ since $`N\le k!\lt kN`$ and $`u\lt k\le u^2+1`$. If both $`q=q(u)`$ and $r$ grow, then the chosen $`M=4^\ell`$ satisfies

```math
M=\Omega\left(\min\left\{\frac{q^2}{\log^4(2q)},\frac{r}{\log^2(2r)}\right\}\right). \qquad (16)
```

Indeed at the next level one of the tests fails. If the mean test fails then $`q=O(\sqrt M\ell^2)`$ and $`\ell=O(\log(2q))`$ from the current fit. If space fails then $`r=O(M\ell^2)`$ and $`\ell=O(\log(2r))`$. These constants include the absolute bounds on both step widths. The relative error is therefore

```math
O\left(\frac{\log^4(2q)}{q^2}+\frac{\log^2(2r)}r\right).
```

For $`q\to\infty`$ up to $`\sqrt{\log_2 u}`$ the first term suffices. This approaches the inverse-square obstruction for expected cost up to four logarithmic factors. If the space limit alone applies, (15) gives $`O(\sqrt r\log(2r))`$ expected calls with maximum $`O(r)`$.

When no level fits, use one index for each matrix and adjacent transposition, returning one on different replies. All other ranks reject. These $`N(u-1)`$ indices fit strictly inside $V$. Any disagreement on an orbit forces one along an adjacent transposition since these generate the group. There are both accepting and rejecting ranks in this case. Otherwise all reject. The fallback uses at most two calls. Its disagreement probability is at most $`4\Delta`$ by the orbit minority bound, giving a constant error bound even before the asymptotic regime.

**Path interface.** [levels.py](levels.py) implements `evaluate(v, arcs, source, budget=None, adaptive=False)`. The callback `source(u, g)` returns a bit on a row-major $u$ by $u$ matrix. The optional budget is a fixed unary function independent of the source. The program uses [path recognition and ranking](../logic-path-random/traversal.py) and [indexed steps](../logic-path-random/scales.py) at the revision above. Require exactly $`v-1`$ arcs with distinct tail vertices, one vertex missing from the heads and a traversal from there through all $v$ names once. A directed path has trivial automorphism group. Its full lexicographic traversal rank is uniform with no prefix conditioning. Reject invalid paths and unused sizes.

Use the unary map $`V_0(0)=0`$, $`V_0(1)=2`$ with no calls, and $`V_0(u)=k(u)+3`$ thereafter. Since $`k!\lt kN\lt2^{2u+1}N`$, the map strictly increases. Compute it by multiplying integers and invert by scanning through $v$. Both operations take polynomial bit time on unary inputs. With a fixed compiler, for every bound $n$ there is a source disagreement at some $`u\le n`$ iff there is a target disagreement through $`V_0(n)`$. Zero and one vertex cannot witness source failure. Each positive path supplies a pair with different replies and each noninvariant table gives both path bits. Complementing the existence test preserves the inclusive invariance question as well.

**Threshold cost.** Use the integer denominator $`R^2M`$ for each score. A pilot with sum $w$ of length $Rs$ hits iff $`\sqrt s\,|w|\ge Rs`$ with integer $`\sqrt s`$. For the final two signed sums $`x,y`$ store $`\min(9R^2 a,\max(0,xy))(M/a)`$. To compute $`K U(t)`$ use binary search for the largest integer $i$ with $`i(3+z)(1+\sqrt z)\le2K`$, where $`z=\min(t,2)`$. Test the sign of $`2K-i(3+z)`$ before squaring. Everything is integer or rational.

For one row count subsets by cardinality and integer sum, processing entries one at a time in descending cardinality. Retain the counts for exactly a quarter of the row, then convolve these sum counts across rows except the discarded one. Compute the average of the rounded payoff with these multiplicities. The sum index is at most $`18R^2M^2`$ and counts have $`O(M)`$ bits, since there are fewer than $2M$ entries. Thus the average and the final rational threshold take polynomial bit time in $M$ even on adversarial data. This calculation consumes no random bits. The fit test gives $`M=O(\log u)`$ and $`q_\ell=O(\log u)`$ at legal sizes. Compose the polynomial bit overhead and charged calls with any supplied monotone polynomial clock majorant for inputs of at most $`v^2`$ bits. No query choice inspects the source description or depends on the inclusive bound.

**Checks.** Run `python3 -B level_checks.py`. [The tests](level_checks.py) verify level counts and tight budget boundaries at $`\ell=8`$ through 18, all 6,561 length-eight rows on three values, a direct subset average, the radical comparison, and synthetic success, miss, clipping and opposite-sign cases. At the true scoring constants for $`\ell=9`$, a synthetic last row changes the threshold by the predicted nonzero correction. A reduced two-level test replaces the first level, repetition, gap, letter power and capacity to check actual query order against both stopping modes. The original constants only exercise the adjacent fallback at sizes through 64. At size two both modes agree on all 5,040 orders for a single flip. The main schedule at $`\ell=8`$ already costs over four trillion calls on a complete block and needs vastly more bits for the walk letters. The proof is asymptotic. There is no claim of a full-sized run at those constants.
