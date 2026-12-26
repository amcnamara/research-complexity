# A separate control with exact support and a finite menu

MIX · cr-poisson · candidate hand proof

The [count menu](../cr-count-menu/result.md) at `ec5d93b9b542986256c01693700a60d6320afe0f` studies exact recovery of a $k$-subset $S$ of $`[2k]`$. It uses [the independent miss channel of Li et al., v2, (3)](https://arxiv.org/pdf/2601.11797v2#page=5), for which the count in row $A$ at occupancy $`s=|A\cap S|`$ has law $`\mathrm{Bin}(s,\theta)`$. Here take independent fresh $`\mathrm{Pois}(\theta s)`$ counts instead, with known fixed $`\theta\gt0`$. For matching means in the two channels take $`0\lt\theta\lt1`$.

Use any first list determined by shared coins, then any second list whose entire specification including length depends only on the coins and one string of at most $b$ bits. The decoder keeps both full records. Require exact support success at least two thirds on every support. Charge one per row. The following comparison works both for a single subset count and for **two complementary counts at the same row price**. This control has no oscillator, duration choice or partition disclosure.

## Transfer of the row and message tradeoff

The infimum of worst expected total rows has order

```math
 \Theta_\theta\big(k\log\log k+F(D)\log k\big),\qquad
 D=(2k-b)_+,\qquad F(D)=D/\log(2ek/D),\quad F(0)=0 . \qquad (9)
```

Here are the precise changes to [the menu proof (1)–(6)](../cr-count-menu/converse.md). In particular we cannot use a connection equating the two positive-count probabilities at the same mean.

**Restoration.** Draw a uniform support and a uniform negative site $i$. Equivalently draw a uniform $`N=k+1`$ set $B$ and remove a uniformly chosen member $i$. Compare true law $`P_S`$ with $`Q_B`$ restoring it on the **same policy**, with arbitrary decisions on null histories respecting the menu. The masks may differ on different histories. At a common prefix, only the pool containing $i$ changes, if any. At true occupancy $s$ in that pool the likelihood ratio and squared moment under restoration are

```math
 \ell(h)=e^\theta(s/(s+1))^h,\qquad
 \mathbb E_{Q_B}(\ell^2\mid\text{prefix})=\exp(\theta/(s+1)).
```

Use $`0^0=1`$. This follows from the Poisson generating function, also for a true empty pool. The likelihood direction is essential. At zero occupancy the reverse divergence is infinite. The conditional KL in the displayed direction is at most $`\log\mathbb E_{Q_B}\ell^2=\theta/(s+1)`$ by Jensen.

For proposed expected row bound $M$, abort before a list that would exceed $`m=\lceil6M\rceil`$ total, padding with null observations. Success averaged over uniform supports remains at least $`1/2`$. Let $`W_i`$ sum $`1/(1+s)`$ over pools containing $i$ in the realized lists. Null observations contribute zero. Multiplying the conditional identities at the finite horizon gives
$`\mathbb E_{Q_B}[(dP_S/dQ_B)^2 e^{-\theta W_i}]=1`$.
No truncation of counts occurs. For $`\tau=\log N/(3\theta)`$, Cauchy–Schwarz and the disjoint correct outputs over the $N$ possible deletions under one $`Q_B`$ give

```math
 \Pr(\text{correct},W_i\lt\tau)\le e^{\theta\tau/2}/\sqrt N=N^{-1/3}.
```

Thus with probability at least $`1/4`$ the output is correct and at most $`r=4kN^{-1/3}`$ negatives have low charge. Fix coins covering at least a quarter of supports by lists with this property. There are fewer than $`2^{b+1}`$ padded lists at fixed coins. The proof compares whole records before reducing to the list property.

**Counting and row floor.** Put $`c=1`$ or $2$ for the number of pools returned per row. The [occupancy and entropy argument](../cr-count-menu/converse.md#counting-supports-for-a-fixed-list) is deterministic in the list. It still gives

```math
 b\ge\log_2\binom{2k}k-3
 -2k\,h_2\!\left(\min\left\{\frac12,\frac{r+4cm/\tau}{k}\right\}\right).
```

Indeed for any distribution on qualifying supports let $`p_j`$ be the sequential conditional membership probabilities given preceding membership indicators. In a fixed pool write $u$ for their sum. Iterating conditional expectations gives $`\mathbb E e^{u/2-s}\le1`$ and hence $`\mathbb E[u/(1+s)]\le4`$. The expected sum of $`p_j`$ over negatives, equal to $`\sum_j\mathbb E p_j(1-p_j)`$, is at most $`r+4cm/\tau`$. Binary entropy concavity bounds the log cardinality under the uniform law on this family, giving the display after the union over lists. No stochastic independence between complementary occupancies is assumed.

Given $B$ and the first record including tape, we know the entire padded list. For each member of $B$ evaluate its removal charge in that list. They sum to at most $cm$ since each nonempty pool contributes one. The true removed index has charge at least $`\tau`$ with probability at least $`1/2-N^{-1/3}`$. Under the product of the conditional marginals the probability is at most $`cm/(N\tau)`$. As in [the menu row floor](../cr-count-menu/converse.md#the-row-floor-and-the-joint-lower-bound), information about the removed index in the first record given $B$ is at least $`\frac14\log(N\tau/(cm))-\log 2`$ for large $k$, and at most $`\theta cm/N`$ by the first-list KL comparison with restoration. Thus $`m=\Omega_\theta(k\log\log k)`$. With $`z=m/\log k`$ this absorbs $`r+\log k`$ into $`O_\theta(z)`$. For small $`z/k`$ the entropy display gives $`D\le C_\theta z\log(2ek/z)`$, hence $`z\gtrsim_\theta F(D)`$ by monotonicity and substitution of a small multiple of $`F(D)`$. Larger $`z/k`$ already suffices. This proves necessity in (9).

**Sufficiency.** At every occupancy the event of a positive Poisson count has probability $`1-e^{-\theta s}`$, exactly that for independent detections with probability $`1-e^{-\theta}`$ per positive. Therefore use [the positive-indicator construction](../cr-count-menu/construction.md#spend-bits-on-an-exclusion-set) at that parameter, with the same tape, menu and worst-case length bound. It probes singletons, uses the index of a large certified subset in a random menu, and tests the remaining support with sparse random masks. Only positivity enters its residual affinity test. Ignore the complement if available and simulate an empty query by a zero. This channel identity applies only to the retained bits. For example the Poisson singleton can exceed one.

In particular at the faster $`O(k\log\log k)`$ row budget the message cap must be at least $`2k-O_\theta(k(\log\log k)^2/\log k)`$, with constant allowed to depend on the row multiplier. Taking the **same Poisson count law** in the partition problem does not put a message limit on the adaptive policy or require exact support.

## The menu diagnostic within the oscillator problem

For two preset batches with early disclosure, suppose instead the only influence of batch one on batch two is choosing a list $A$ by at most $b$ feedback bits and free tape $R$. Let $`x_1,x_2`$ bound their respective worst expected durations. With [the assignments and signs](converse.md#fourteen-positions-per-hidden-orientation) and swaps fixed to the identity, set $`I=I(S;A\mid R,\sigma)`$ in nats. The Poisson counterpart of [the selection comparison (8)](../cr-count-menu/comparison.md) is

```math
 1\le C\left(\frac{x_1+x_2}{B_0}+\frac{x_2 I}{d B_0}\right),
 \qquad I\le\min\{C x_1/n,(b+1)\log2\}. \qquad (10)
```

Indeed the fixed first masks have expected squared scores at most $`C k_j`$, so their mean testing charge is at most $`C x_1/B_0`$. For the second record use the full first record in the affinity chain, then the arithmetic endpoint bound. The conditional distances can now be bounded by a function of the chosen list, assignments, signs and tape. For each pair charge two for an entire list whose pair charge exceeds $`K x_2/g`$, losing at most $`4/K`$ on average. Otherwise use [the posterior estimate](converse.md#selection-and-concentrated-spending-after-disclosure) conditioning on the selected list instead of the whole record. This costs at most $`C_K (x_2/B_0)(1+I/d)`$. When $`x_2=0`$ just use the first estimate. The testing contradiction gives (10). The two information ceilings follow from block replacement for batch one and the size of the string alphabet.

For example, when $`T=o(n)`$ and $`d\le T`$, two lists of total duration $`O(H)`$ would require $`b+1=\Omega(dn/T)`$. This is a necessary menu bound, without assuming the fully adaptive construction can be merged into two lists. The [shrinking-tolerance feedback study](../cr-feedback-bits/README.md) at `a6477fdb1e325224b6d0b3d6838f647fa3591364` also distinguishes information on a single test prior from worst-case sufficiency. Its upper and lower bounds there concern Bernoulli counts and a different tolerance.
