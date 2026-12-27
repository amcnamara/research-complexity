# A second-moment budget on each source

Use the [fixed-table model](endpoint.md). Let the cap $`q(u)\ge2`$ be an integer computable in polynomial bit time on unary input, growing to infinity with $`q=O(\log u)`$. The two versions of [moments.py](moments.py) have identical outputs for every rank and table. One uses a list chosen before seeing any reply. The other can abandon that list after two calls.

There is a rank issue even with the [earlier level schedule](../logic-path-adaptive/sampling.md#rank-and-query-accounting) at `b5f12be903c6d2586144eb46bf44a5dc012ab2ef`. Its top level with resolution $`1/M`$ uses $`\Theta(M\log^2 M)`$ auxiliary bits. The second moment permits $M$ of order $`(q/\log^2 q)^{4/3}`$. At $q$ of order $`\log u`$, the earlier demand can exceed **all** spare bits. The new schedule uses $`O(\log^2 M)`$ auxiliary bits. This also extends the mean comparison to that full range of $q$.

## Payoff and ideal samples

Write $`S=1-2\Delta`$ and $`p_*=(1-\sqrt S)/2`$. Then $`2p_*(1-p_*)=\Delta`$. Use one pair of calls to obtain a disagreement indicator $G$. The target after a hit is

```math
F(t)=\frac1{1+\sqrt{\min(t,2)}},\qquad \Delta F(S)=p_* .
```

Fix $`\ell\ge8`$ and put

```math
M=4^\ell,\qquad K=M^2,\qquad R=2^{18}\ell,\qquad h=64\ell,\qquad \rho=2^{-h}=M^{-32}.
```

Use the [single-comparison payoff](../logic-path-adaptive/invariant.md#one-pair-is-enough-to-trigger-the-expensive-computation) and [quarter averages](../logic-path-adaptive/levels.md#a-deterministic-bound-for-any-data) at the same revision. Here are the statistical inputs and the precise quantities that must survive recycling.

1. Level $j$ has $`m=4^j`$. Each scale $`a=1,4,\ldots,m`$ has $`m/a`$ clusters. In the ideal model each cluster starts with its own independent uniform graph. Within its orbit all sampled signs are obtained by evaluating the table sign on independent uniform members of that orbit.
2. For $`s=1,4,\ldots,a`$ a pilot uses $Rs$ signs and hits if the absolute average is at least $`1/\sqrt s`$. Use the indicator $I$ that the **first** hit was at $a$. Take two more averages $`U_1,U_2`$ on fresh sets of $Ra$ signs each. The cluster score is $`Z=I\min(9,\max(0,aU_1 U_2))`$. All runs are read. Write $`Y_m=\sum Z/m`$, where each cluster supplies one summand, and $`U_K(t)=\lfloor KF(t)\rfloor/K`$.
3. The baseline $`H_0`$ applies $`U_K`$ to the statistic for level eight formed from the corresponding initial entries in the array. For $`j\gt8`$, drop the last row and retain a uniform quarter of each earlier row, independently between rows. Let $`Y'`$ use these rows with divisor $`m/4`$. Compute the **average over all such subsets** without sampling any. Put

```math
C_j=U_K(Y_m)-\mathbb E_{\rm sub} U_K(Y'),\qquad
\pi_j=2^{8-j},\qquad H=H_0+\frac{\min(0,C_j)}{\pi_j}.
```

Use probability $`\pi_j`$ at each $`j\gt8`$ and residual probability $`2^{8-\ell}`$ at eight, where $`H=H_0`$. The conditional threshold is $`\lfloor KH\rfloor`$ out of $K$.

**Array bound.** Before rounding, the correction is nonpositive by convexity and monotonic decrease of $F$, since $`v=\mathbb E_{\rm sub}Y'\le Y_m`$. Rounding permits a positive excess at most $`1/K`$. In the quarter average, negative covariances between distinct inclusion indicators in a row give $`\mathop{\mathrm{Var}}\nolimits_{\rm sub}Y'\le36v/m`$ using $`Z^2\le9Z`$. Thus $`\mathbb E_{\rm sub}|\sqrt{Y'}-\sqrt v|\le6/\sqrt m`$, also at $`v=0`$. The last row moves the square root by at most $`3/\sqrt m`$. Since $F$ is 1-Lipschitz in the square root, $`|C_j|\le10/2^j`$. Consequently $`1/3\le H\le1`$ on every array. The clamp costs at most $`(\ell-8)/K`$ in the mean over levels for **any** laws of the arrays, by cancelling the level probability.

**Ideal accuracy.** In the ideal model the unclamped mean telescopes to $`\mathbb E U_K(Y_M)`$ since each retained subarray has the preceding level's law. For completeness, a pilot or either final average of length $Rs$ differs from its orbit mean $\mu$ by at least $`1/(4\sqrt s)`$ with probability at most $`2\exp(-R/32)`$ by the bounded independent sign estimate. This is at most $`M^{-40}`$. On simultaneous accuracy, a first hit gives $`3/4\le\sqrt a|\mu|\le5/2`$ by the preceding miss or $`a=1`$. No clipping is needed then. The mean before clipping, given the orbit, is $`a\Pr(I=1\mid O)\mu^2`$. Clipping changes it by at most $`(a+9)(\ell+3)M^{-40}`$. The first-hit probabilities are those of one common sequence of pilots. When the last pilot is accurate, no hit through $M$ requires $`\mu^2\le25/(16M)`$. Summing over scales with weights $`1/a`$ gives

```math
|\mathbb E Y_M-S|=O(1/M),\qquad
\mathop{\mathrm{Var}}\nolimits Y_M\le 9\mathbb E Y_M/M.
```

Hence

```math
\left|\mathbb E U_K(Y_M)-F(S)\right|=
O\left(\frac1{M\max(\sqrt S,1/\sqrt M)}\right).\qquad (6)
```

Indeed for $`S\ge1/M`$ the mean squared error of $`\sqrt{Y_M}`$ is at most $`\mathbb E(Y_M-S)^2/S=O(1/M)`$. Twice $`\sqrt S`$ times its signed mean error is the bias of $`Y_M`$ minus this mean squared error. Expand $`1/(1+y)`$ at $`y=\sqrt S`$, with a quadratic remainder also after clipping since $`\sqrt 2-1`$ separates the expansion points from the cutoff. For $`S\lt1/M`$ use $`\mathbb E\sqrt{Y_M}\le\sqrt{\mathbb E Y_M}`$ directly. This is the [previous final-level calculation](../logic-path-adaptive/levels.md#estimation-at-the-final-level) with independent observations in the ideal clusters.

## Actual observations on one rank

Use [the two permutation transitions](../logic-path-adaptive/sampling.md#two-transitions). A local step $P$ permutes vertex names. A global step $Q$ permutes the $N$ graph indices. One uses $`w(u)`$ bits, the other $`w(N)`$ bits, with $w$ absolutely bounded and polynomial bit time in $u$ for each action on one graph. Each contracts centered functions by a factor at most $`1/2`$ in uniform $`L^2`$ on the relevant orbit or the entire space respectively. These inputs come from the [padded list norm bound](../logic-path-fidelity/walk.md#starting-from-the-prior-comparisons) at `867341d17871d6552ca64d5765f11ceae3d906cc` and [indexed implementation](../logic-path-density/generators.md#source-and-what-is-being-imported) at `c19951696a22f903c88b2ed672190cfbea6974ee`. They use the specified estimates from [Kassabov, 2007](https://doi.org/10.1007/s00222-007-0065-y), [v1, Corollary 2.2 and Theorems 2.3 and 3.1](https://arxiv.org/pdf/math/0505624v1#page=12), an external published input. We inherit the uniform indexing and constants from those arguments.

**Two fresh gaps.** Start from one uniform graph. Read it, move $h$ local steps with fresh letters and read again. Let $G$ mark disagreement. Move $h$ global steps with fresh letters to the first score observation. The two gaps and start are independent of the level, threshold and seed used for all later transitions. In the stopping version skip everything after an agreeing pair.

**Score sequence.** Each subsequent score observation uses $h$ steps. Move globally to start another cluster and locally within a cluster. This includes a long gap between every two consecutive pilot signs. For $`t_j`$ total calls on the complete list and $`n_j`$ score observations,

```math
n_j=R\sum_{a=1,4,\ldots,4^j}\frac{4^j}a\frac{10a-1}{3},
\qquad t_j=2+n_j .\qquad (7)
```

Indeed each pilot sequence costs $`R(4a-1)/3`$ calls plus $2Ra$ later calls. Use [the binary seed recursion](recycling.md) with $`d=\lceil\log_2 n_\ell\rceil`$, leaf width $`s_0=h\max(w(u),w(N))`$ and the same $h$ as above. Read the first score at the fresh start, ignoring its first leaf. Subsequent leaves prescribe one entire gap each. Ignore unused high bits and unused leaves. The move for any fixed letter is always a permutation of graph indices. No oracle call is needed between observations.

**Why the averaging calculation fits the memory bound.** The actual program may store the whole array. To estimate the change of its mean, first remove the clamp on the correction. Analyze the baseline, the full payoff and each **fixed subset** payoff separately. Each is bounded by one and can be computed by streaming, since the chosen indices are predetermined for this comparison. Each score is an integer multiple of $`1/(R^2 M)`$. Store one accumulated sum, one flag for a pilot hit before the last scale, and at most two signed sums in $`[-RM,RM]`$. At the final pilot convert the flag to the selection bit. Positions and the subset specify all other choices. The integer sum is at most $`18R^2M^2`$ since there are fewer than $2M$ clusters. Thus the number of memory values needed at any cut is at most

```math
W=(1+18R^2M^2)\,2(1+2RM)^2\le M^{13},
\qquad n_\ell\le M^4.
```

These loose bounds follow from $`R\le M^2`$, $`\ell\ge8`$ and (7). With the first score graph marginally uniform and independent of the score seed, (5) compares any one of these payoffs to independent gap letters at cost at most $`2n_\ell W\rho`$.

Next replace each independent gap by its uniform projection, on its orbit or globally. The error is at most $`W\rho`$ per gap. Indeed for each memory state use the conditional probability of this state given the point before the gap, and the expected continuation given that state and point after the gap. Their inner product across the transition changes by at most $\rho$. All intermediate point laws are uniform and the memory is unchanged during the gap. Summing gives the claim. This produces exactly the ideal cluster law.

Average the estimates over the subsets by linearity. The coefficient $`1/\pi_j\le\sqrt M`$ still leaves error $`O(M^{-14})`$ in the mean of the unclamped score. Restore the clamp at cost at most $`(\ell-8)/K`$ in the level average. In particular these estimates require neither a small memory bound for the complete subset histogram nor a comparison after conditioning on a rare trigger.

## Protecting the smallest positive probabilities

Evaluate the whole score even on a miss in the analysis. The orbit-constant part of the table sign has squared norm $S$. Its residual has squared norm $`1-S`$. The first local gap fixes the former and contracts the latter by $\rho$, so the pair correlation differs from $S$ by at most $`\rho(1-S)`$. Hence

```math
a_*=\mathbb E G,\qquad |a_*-\Delta|\le\rho\Delta .
```

Conditional only on $j$, all observation points remain marginally uniform. For fixed letters they are permutations of the initial point. If every cluster is internally constant then only scale one scores, those scores are one and $`H=1/2`$. The within-orbit minority fraction $`b_O`$ is at most $`2b_O(1-b_O)`$, whose graph-weighted average is $\Delta$. With majority ties fixed once per orbit, the chance that any score observation differs from its orbit majority is at most $`n_j\Delta`$. Thus $`\mathop{\mathrm{Var}}\nolimits(H\mid j)\le n_j\Delta`$.

Condition the centered indicator on the point before the fresh global gap and the centered score on the point after it. The gap has centered norm at most $\rho$ and the future seed is independent, so Cauchy–Schwarz and contraction of conditional expectation give

```math
|\mathop{\mathrm{Cov}}\nolimits(G,H\mid j)|
 \le \rho\sqrt{a_* n_j\Delta}=O(\rho M^2\Delta).
```

The trigger law is the same at every level. Thus the independence needed in multiplying the two means is recovered to relative precision even at a single defect. Threshold rounding costs at most $`a_*/K`$ in acceptance probability. Together with (6), the path mean on full blocks satisfies

```math
|p_{\rm full}-p_*|
 =O\left(\frac{\Delta}{M\max(\sqrt S,1/\sqrt M)}\right),
\qquad p_{\rm full}=O(\Delta).
```

For a table equal to one at just one matrix in an orbit of size $`v_0\gt1`$, $`\Delta=2(1-1/v_0)/N`$. An additive $`M^{-14}`$ error on the entire output would swamp this signal. Here that error only affects the **mean score**, multiplied by $`a_*`$. The separate covariance estimate is proportional to $\Delta$.

## Rank budget and second moments

Let $k$ be least with $`k!\ge N`$. There are $`V=(k+3)!`$ traversal ranks. Put $`r_{\rm spare}=\lfloor\log_2 V\rfloor-u^2`$. Then $`r_{\rm spare}=\Theta(\log u)`$ by $`N\le k!\lt kN`$ and $`u\lt k\le u^2+1`$. The auxiliary width and complete-list second moment within a block are

```math
\begin{aligned}
B_\ell&=(\ell-8)+4\ell+h(w(u)+w(N))+s_d=O(\ell^2),\\[0pt]
J_\ell&=2^{8-\ell}t_8^2+\sum_{j=9}^\ell 2^{8-j}t_j^2
        =\Theta(M^{3/2}\ell^4).
\end{aligned}\qquad (8)
```

Here $`s_d`$ is the root width from (5), with $`d=O(\ell)`$. For the second line, $`t_j=\Theta(\ell(j+1)4^j)`$, and the geometric sum is within a constant of its last term. The residual slot at eight is included. Take the largest $`\ell\ge8`$ satisfying

```math
B_\ell+2\ell\le r_{\rm spare},\qquad J_\ell\le q(u)^2 .
```

Both tests are monotone. The seed dimensions increase by their recursion. Raising $\ell$ increases every existing count and moves half the residual mass to a more expensive level. Compare the integer widths and costs before generating a tape. The number of levels inspected is $`O(\log(2q))`$.

Use full consecutive blocks of $`N2^{B_\ell}`$ ranks. Read by successive remainders from the low bits of a rank within a block.

* A digit of $`\ell-8`$ bits chooses eight at zero. A positive digit of bit length $i$ selects $`j=\ell+1-i`$. This gives the stated exact probabilities.
* A threshold of $`4\ell`$ bits is uniform below $K$.
* The next $`u^2`$ bits give the start. Then come the two fresh gaps and the $`s_d`$ root bits.

Each block gives an exact product of these choices. Reject without calls outside the complete blocks. Their occupied fraction $\beta$ satisfies $`1-\beta\lt1/M`$. On **each fixed table** the two second moments over all ranks are exactly

```math
\mathbb E_r T_{\rm list}^2=\beta J_\ell,\qquad
\mathbb E_r T_{\rm stop}^2=\beta\big(4+a_*(J_\ell-4)\big)\le q(u)^2 .\qquad (9)
```

The level digit is independent of the first comparison. In particular when $S$ is near zero, the expensive branches still run on a fraction close to half of each level in stopping mode. No savings from easy tables enter the budget.

The partial block changes the mean by $`O(\Delta/M)`$. Write $`p=\beta p_{\rm full}`$. The identity

```math
D-\Delta=2\sqrt S(p-p_*)-2(p-p_*)^2
```

now gives $`|D-\Delta|=O(\Delta/M)`$ uniformly. At $`\Delta=0`$ the first pair always agrees. At $`\Delta\gt0`$ the hit probability is strictly between zero and one. Each hit has a positive number of accepting thresholds by $`H\ge1/3`$, and a miss rejects. This proves exact zero equivalence at any fitted level.

When $`q\to\infty`$ and $`q=O(\log u)`$, the rank test eventually passes even at the next level beyond any fitting $\ell$. Indeed $`\ell=O(\log(2q))`$ and $`(\log\log u)^2=o(\log u)`$. The next failed test must therefore be the moment test. By (8),

```math
q^2\lt J_{\ell+1}=O(M^{3/2}\ell^4),\qquad
\epsilon=O\left(\frac{\log^{8/3}(2q)}{q^{4/3}}\right).\qquad (10)
```

The maximum count is $`t_\ell=O(M\ell^2)`$, polynomial even in $q$. For a cap on the **mean** instead, replacing $`J_\ell`$ by the first-power sum gives $`\Theta(\sqrt M\,\ell^2)`$ calls in expectation. The same rank argument then gives error $`O(\log^4(2q)/q^2)`$ throughout $`q=O(\log u)`$. More generally the level sum of $`t_j^p`$ for fixed $`1\le p\le2`$ has order $`M^{p-1/2}\ell^{2p}`$. This explains the exponents in the [lower bound](endpoint.md#four-nodes-suffice-for-all-sign-choices). The supplied implementation selects by the second moment.

## Path interface and clock

[The program](moments.py) uses `locate` in [traversal.py](../logic-path-random/traversal.py) at `57ec46dd757477e73fbe2b4f2c3fa9a4d5b78a0d`. Require a spanning directed path with exactly one start and traversal through all names without repetition. Its full lexicographic rank is uniform since no nonidentity permutation preserves that path. There is no fixed prefix. Return zero off paths and at unused sizes. Set $`V_0(0)=0`$, $`V_0(1)=2`$ with no calls, and $`V_0(u)=k(u)+3`$ for $`u\ge2`$. The map is strictly increasing since $`k!\lt kN\lt 2^{2u+1}N`$. It and its inverse on the image can be computed by scanning and multiplying integers in polynomial bit time on unary inputs.

If no level fits, allocate a distinct rank to each graph and adjacent transposition. Return one on disagreement there and zero on all remaining ranks. These $`N(u-1)`$ pairs fit strictly inside $V$. The transpositions generate the group, so some rank accepts exactly when the table has a differing pair in an orbit. The fallback has maximum two calls. The uniform graph average for any one transposition is at most twice the mean orbit minority fraction, hence at most $`2\Delta`$. The worst relative error therefore stays bounded before the asymptotic regime.

At any positive size a hit explicitly supplies one graph and a relabelling with differing replies. The zero equivalence in the converse direction makes existence of a witness through unary bound $n$ equivalent to existence through $`V_0(n)`$, including the two trivial source sizes. Taking complements gives both directions of the invariance question. The compiler needs no upper bound in its description.

For the schedule, sum (7) as $`t_j=2+R((30j+26)4^j+1)/9`$. Use integer arithmetic for (8) with the common digit denominator. Traversal ranking, production of integer widths, field arithmetic and each indexed permutation take polynomial bit time. At any fitted level $M$ is polynomial in $q$ by (8). Use [the existing score routines](../logic-path-adaptive/levels.py) at `b5f12be903c6d2586144eb46bf44a5dc012ab2ef`. A pilot can compare integer quantities since $`\sqrt s`$ is integer. To test if $`i\le KF(t)`$ for $`0\le i\le K`$, compare $`(K-i)^2`$ to $`i^2\min(t,2)`$, allowing binary search. Count quarter subsets by retained count and sum within each row, then convolve the row sum counts. The largest sum is at most $`18R^2M^2`$ and multiplicities need $`O(M)`$ bits because there are fewer than $2M$ clusters. This computes the exact average of the rounded payoff and subsequent rational threshold in polynomial bit time. No random tape is needed for this computation. Compose with the clock of the supplied source for each charged call at size $u$.

## Reproducible tests

Run `python3 -B checks.py` in this directory. [The tests](checks.py) recompute (7) from the pilot lengths and (8) from the actual digit law for levels eight through twenty, including 39 width and budget boundaries. Two forms of evidence address the very large constants.

* **Actual accounting at a symbolic size.** Take $`q=2^{2048}`$ and $`u=2^q`$. Then $`3q\le r_{\rm spare}\le8q+4`$ from the factorial bounds above. Using the [degree ceiling](../logic-path-density/generators.py) and the [step formula](../logic-path-adaptive/sampling.md#two-transitions), $`w(n)\lt 2^{1800}`$ uniformly. At $`\ell=1335`$ exact integer comparison gives $`J_\ell\le q^2\lt J_{\ell+1}`$. Even with both step widths increased to $`2^{1800}`$, the tape plus reserve fits in fewer than $`2^{1818}`$ bits. Giving just one fresh bit to each of the $`n_\ell-1`$ score moves would exceed $`8q+4`$. The check computes widths and costs without materializing $u$ or the full tape. At the same depth of 2,711 with unit step widths it also generates five leaves from a seed with zero translation indices, using an explicit stack.
* **Execution at small sizes.** At the actual constants sizes two through 64 fall back in the test. All 5,040 orders at size two give 2, 12 and 0 accepting ranks respectively for one defect, the comparison table and invariant parity, in each mode. The comparison table is exactly balanced on each two-element orbit. Singleton orbits cannot balance. At general sizes its squared bias is bounded as in [the lower proof](endpoint.md#charge-one-order-first).

To exercise the main branch, reduce the first level, repetitions, gap, permutation powers and block capacity. In this test the most expensive branch uses 4,155 calls with conditional-on-block probability $`1/16`$ for a fixed list. The exact pair hit probabilities on the three tables are $`1/16`$, $`3/8`$ and zero. Enumerating the trigger choices and level digits gives full-block second moment $1170865$ in list mode and respectively $`1170925/16`$, $`3512615/8`$ and $4$ in stopping mode. The implementation is checked on representatives of the hit and miss classes where possible. A separate changing score moves a threshold from 2,287 to 2,276 out of 4,096. Both modes agree at the two integers straddling the new cutoff. These reduced parameters test routing and accounting only. The full asymptotic accuracy remains a hand proof.
