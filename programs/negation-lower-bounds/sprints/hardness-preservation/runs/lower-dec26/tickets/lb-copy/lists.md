# A comparison fed by many disjunctions

**Further case of the bound.** In the [width versus size theorem](tradeoff.md), allow additional multislices of width at most $`\delta m`$ with the following inputs. At each such gate there is a list of at most $`\delta m k`$ **distinct positive conjunctions** on the original $m$ variables of the seed. Every position reads an arbitrary disjunction from that list. Empty conjunctions and disjunctions are allowed. Charge at least one gate per distinct computed disjunction across the circuit, with raw variables and constants free. The list can be different at every gate. There is no charge for occurrences or for describing the conjunctions. Take $`\delta\gt0`$ sufficiently small and fixed.

The bound (12) holds with $d$ measuring width only among the other gates. In particular even arbitrary disjunctions of raw variables may feed the wide comparisons. For K3, a polynomial extraction by comparisons with these lists and a positive binary decoder again requires $`q\le j+O(1)`$. The decoder may share intermediate computations. The list condition is on the functions **actually fed** to the comparisons, including any preprocessing. The argument does not expand arbitrary positive circuits into short lists.

## Local estimate

Use the [notation of the gate proof](gates.md#approximation-rule) and [two lengths](tradeoff.md#two-different-lengths-of-witnesses). Combine each of the new gates with its listed disjunctions into one increasing bit $g$ on the raw variables for the approximation. This is a valid shortcut in the proof even if a disjunction is also used elsewhere. Other uses retain their own ordinary gate accounting. Assume size at most $`2^{v/8}`$. There are at most $`m+2+2^{v/8}`$ distinct input functions of the gate.

Suppose the local miss probability exceeds $`2^{-v/4}`$. As in (6), obtain a base $S$ and a law $`\mu`$ on missed positives $Y$ containing $S$. The closure test requires

```math
\Pr[g(N_2\cup S)=0]\gt 2^{-64v}
```

for $`N_2`$ of density $p$. We will use [the longer-term hitting estimate](sampling.md#longer-terms-with-only-partial-spread) also at density $`p/2`$. To check this variant, split into two masks of density $`p/4`$. The first forcing factor is at most $`(4/p)^L\le2^{2B}`$, still giving expected loss at most $`2^{-160B}`$. In the product argument for the second mask, take $`z=p/(2048B)`$, so $`Dz=32`$. The probability of losing more than $`2^{-u-1}`$ at size $`u\ge1`$ is at most $`2^{u+1}32^{-u}\le1/4`$. All other estimates, including the final failure bound $`2^{-128B}`$, follow unchanged.

Remove $S$ from every term. Let $`Z(Y)`$ be the sum of the sizes of all residual terms of size at least two contained in $`Y\setminus S`$, counting each original list entry only once. For size $h$ from two to $`512w`$, its expected contribution is at most $`h(2\tau)^h\le8\tau^2`$. Above this range it is at most $`k(2\tau)^{512w}\le8\tau^2`$ eventually, using a prescribed subset and $`|Y|\le k`$. Thus for small enough $`\delta`$,

```math
\mathbb E_\mu Z\le 8\delta m k\tau^2\le L/4096 .
\qquad (16)
```

Here $`k^2/m`$ is bounded and $`L=\Theta(k)`$. This estimate uses one common law after choosing the base. Terms may shrink to singletons and drop out of (16).

Treat each input position active on more than $`3/64`$ of $`\mu`$ as one in the baseline. Except on probability at most $`1/1024`$, we have $`Z\le L/4`$ by Markov. So each baseline function has a witness over $S$ of size at most $L$ on at least $`1/32`$ of $`\mu`$, using one of its true terms. By (5) it is one at $`N_2\cup S`$ except with probability $`2^{-128B}`$. All baseline functions hold simultaneously there except on an event of probability at most $`2^{-127B}`$ by the count of distinct inputs. Baseline positions need not all be active on $Y$.

Let $`I(X)`$ be the positions outside this baseline that are active on $X$. Subtract the baseline count from the lower weight endpoint and clip at zero to obtain $t$. Then $`|I(Y)|\ge t`$ on $`\mu`$, since replacing all baseline positions by ones preserves acceptance. On rejection at $`N_2\cup S`$ with all baseline functions active, $`|I(N_2\cup S)|\le t+\delta m`$.

## Paying for the singletons

Choose fixed $`\beta\gt0`$ so that $`2\beta k\le L/4096`$ eventually. In this proof take $`u=\lfloor\xi B\rfloor`$ for fixed $`\xi\gt0`$ sufficiently small and set $`M=uB`$. Thus $`u\le L/4`$ and $`M\le p\beta m/8`$. Decrease $`\delta`$ so that $`\delta m\le M/32`$ eventually. As in (15), for every fixed set $J$ of at most $M$ positions outside the baseline, we claim

```math
\Pr_\mu[|I(Y)\setminus J|\lt u]\le1/16 .
\qquad (17)
```

Draw independent masks $`P,Q`$ of density $`p/2`$. Their union is dominated by $`N_2`$. For each position in $J$ take the set of all its singleton residual variables. Form $U$ by uniting those sets that miss $P$. If $`|U|\gt\beta m`$, some subcollection of $J$ has a union of that size disjoint from $P$. Its probability, allowing all subcollections, is at most

```math
2^M(1-p/2)^{\beta m}\le 2^{-128B}
```

eventually. This union bound counts positions in the fixed $J$, independently of the number of occurrences of raw variables within the disjunctions.

Fix a remaining $P$. Now $`\mathbb E_\mu |U\cap(Y\setminus S)|\le2\beta k`$. Except on probability $`1/1024`$ this costs at most $`L/4`$. If (17) fails then on a fraction at least $`1/32`$ of $`\mu`$ we have this cost bound, $`Z\le L/4`$ and fewer than $u$ outside hits. Choose an extension inside $`Y\setminus S`$ as follows.

1. Include every element of the active residual terms counted by $Z$.
2. Include $`U\cap(Y\setminus S)`$. Within $J$, any other active singleton disjunction already hits $P$.
3. For each still uncovered active position outside $J$ and the baseline, include one of its active singletons.

The extension costs at most $L$. Together with $S$ and $P$ it satisfies **every** position of $`I(Y)`$. Conditional on this fixed $P$, the chosen extensions satisfy (5) by (6) and the fraction $`1/32`$. The fresh mask $Q$ contains one in full except with probability $`2^{-128B}`$. Thus $`S\cup P\cup Q`$ satisfies the nonbaseline positions of some accepted positive sample with this accuracy, plus the exceptional probability for $P$. Existence of such a sample is increasing, so it transfers to $`S\cup N_2`$. Add the probability of any baseline failure there. Since $`2\cdot 2^{-128B}+2^{-127B}\lt2^{-64v}`$, monotonicity contradicts the required rejection probability. This proves (17).

## Sampling and conclusion

For every fixed subset hitting $`I(Y)`$ on a quarter of $`\mu`$, a fraction at least $`1/32`$ has such a hit witnessed by a term of size at most $L$, using (16). Thus (11) holds for $`N_2`$ by (5). When $`t\le M/32`$, [the batched moment](tradeoff.md#miss-probabilities) works by (17), since $`t+\delta m\le M/16`$. For $`t\gt M/32`$ use [the second moment](gates.md#sampling-input-positions) with marginal at most $`3/64`$. Its bad probability is at most $`4(3/64)=3/16`$, while the probability of missing any prescribed at most $`2t`$ positions is at least $`1/4`$. In either case a good subset missing any prescribed at most $`t+\delta m`$ positions has probability at least $`2^{-B}`$.

Apply this on rejection with the baseline active. The joint probability of rejection and a good miss is at least $`(2^{-64v}-2^{-127B})2^{-B}`$, exceeding the upper bound $`2^{-128B}`$ from (11). This proves the local miss estimate. The first-added-term bound and final separation apply as before. In particular the result uses no independence of the disjunctions. The restriction on the size of the common list enters at (16).
