# A sharp deficit from pair incidences

Let $`P=\Theta(k^2)`$, $`k\to\infty`$. As [in the pivotal estimate](https://github.com/amcnamara/research-complexity/blob/fb40f758acb09298cf37dca563a51f033cdb9dea/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-pivots/entropy.md), use fair independent bits, one fixed increasing Boolean vector of arity at most $k$ per output and mass $`c+2|x|`$ everywhere. Fix any one conjunction of its coordinates. Let $`\mathcal B`$ be the high words with at least $`P/8`$ pivotal present labels.

For distinct inputs $`i,l`$, let $`c_{il}`$ count the output positions using both essentially. One may first remove a fixed set of at most $`P/64`$ exceptional inputs from this count, retaining all pairs of the other inputs. On the remainder let

```math
\lambda_i=\max\left(1,\max_{l\ne i}c_{il}\right),\qquad
\Lambda=\frac1P\sum_i\lambda_i.
```

For any $`1\le A\le(\ln k)/2`$, at sufficiently large $k$ we will show the dichotomy

```math
\boxed{
\ln\frac{2^P}{|\mathcal B|}\ \ge\ \frac{AP}{64k}
\quad\text{or}\quad
\Lambda\ \ge\ c_1\frac{\sqrt k\,\exp(-A)}{\sqrt A\ln k}
} \qquad (3)
```

for an absolute $`c_1\gt0`$, taking infinite deficit for an empty event. Thus $`\Lambda\le k^{1/2-\varepsilon}`$ for any fixed $`0\lt\varepsilon\lt1/2`$ gives deficit $`\Omega_\varepsilon((P/k)\ln k)`$ by taking $`A=(\varepsilon/2)\ln k`$. This also indicates when an attempted improvement must confront large numbers of outputs sharing input pairs.

## Triple incompatibility under a common insertion

Consider any restriction of the vector. Write $U$ for the fair product measure on the remaining labels. For a free label $i$ and output $h$ let

```math
d_{ih}(x)=h(x_{i\gets1})-h(x_{i\gets0}),\qquad
p_{ih}=U[d_{ih}=1],\qquad \tau=k^{-5}.
```

All nonzero derivatives are indicators. For a fixed $i$ exactly two output positions change for each setting of the other bits, by full-cube conservation and monotonicity. Let $`r_i`$ count the outputs with $`p_{ih}\ge\tau`$. We claim

```math
r_i\le C_2\lambda_i\ln k. \qquad (4)
```

First fix any exceptional labels so the count only involves retained inputs. Further restrictions can only shrink the relevant supports.

To prove (4), take the $`r_i`$ events $`E_h=\{d_{ih}=1\}`$ on their respective input sets $`S_h`$ (the current essential inputs of $h$ apart from $i$). For any triple of distinct positions and any member $h$ of the triple, project $`E_h`$ onto the set $`B_h`$ of inputs of $`S_h`$ shared with at least one other member of that triple. The three projected events, as cylinders, have empty intersection. Otherwise the compatible shared values can be completed separately on the private inputs, giving three changes. Thus at least one of the projected events has uniform probability at most $`2/3`$.

Let $`Q_h`$ be the law of the bits of $`S_h`$ under $U$ conditioned on $`E_h`$. Its deficit (relative entropy from fair bits) is $`\ln(1/p_{ih})\le5\ln k`$. Its marginal on $`B_h`$ is supported on the projected event. Consequently each triple contributes at least $`\ln(3/2)`$ to the sum of the three marginal deficits.

For fixed $h$ and any $`l\in S_h`$, at most $`\lambda_i r_i`$ of these projections include $l$. Indeed choose another member using $`i,l`$, then choose the last member. The sum of marginal deficits for $h$ is at most this maximum repetition count times the full deficit. To see this, order the inputs of $`S_h`$. In the entropy chain rule the marginal deficit contribution at a coordinate is $`\ln2`$ minus its entropy conditioned on the earlier coordinates of the projection. This is at most its contribution with **all** earlier coordinates revealed. Sum and use nonnegativity. We obtain

```math
\binom{r_i}{3}\ln(3/2)\le 5\lambda_i r_i^2\ln k.
```

This proves (4), including the bounded cases by increasing $`C_2`$. The argument works with repeated outputs. Its events are defined for labelled positions, with each occurrence charged.

## Approximation on the significant inputs

Suppose the first alternative of (3) fails. Fix the exceptional inputs to a pattern maximizing the family density. This does not increase the deficit. Next [fix patterns of excess density](https://github.com/amcnamara/research-complexity/blob/fb40f758acb09298cf37dca563a51f033cdb9dea/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-pivots/entropy.md#step-1-fix-patterns-of-excess-density) until (1) of [the comparison test](spike.md) holds with parameter $A$ on the surviving cube. Fixing $b$ additional labels this way saves more than $`Ab/k`$ of deficit if any were fixed. Thus $`b\le P/64`$. Every surviving word has more than $`P/16`$ pivotal free labels.

Use the final restriction in (4). Write $Q$ for the uniform law on the surviving family. The ratio of its marginal probabilities to those of $U$ on any $a$ labels is at most $`\exp(Aa/k)`$. For each required output $h$ put

```math
T_h=\{i:p_{ih}\ge\tau\},\quad t_h=|T_h|,\quad q_h=U[h=0].
```

A gate may have many other inputs still essential. We cannot apply the small projection bound directly to the whole gate when $`t_h\ll k`$. Instead replace the remaining essential bits by independent fair bits, retaining the bits in $`T_h`$. Starting from $U$, the probability the value changes is bounded by the sum of the omitted influences. Resample the bits one by one and use the union bound. Every intermediate word has law $U$, so this probability is at most $`k\tau`$. Fixing the resampled values by averaging gives a Boolean function $`h'`$ of $`T_h`$ with $`U[h'\ne h]\le k\tau`$. This is just for estimating expectations and need not preserve the weight law.

On the surviving family $h$ is high, and the discrepancy event depends on at most $k$ bits. Therefore $`Q[h'=0]\le\exp(A) k\tau`$. Now $`Q[h'=1]\le\exp(A t_h/k)U[h'=1]`$. Combining the two bounds and $`1-\exp(-u)\le u`$ for $`u\ge0`$ yields

```math
q_h\le A t_h/k+(1+\exp(A)) k\tau . \qquad (5)
```

Use the sum of the centered independent signs on $`T_h`$. Its variance is $`t_h`$. Its covariance with $h$ equals half the sum of the corresponding influences, so by Cauchy

```math
\sum_{i\in T_h}p_{ih}
\le 2\sqrt{t_h q_h}
\le 2\sqrt{A/k}\,t_h+2k\sqrt{(1+\exp(A))\tau}.
```

The formula is also valid on empty sets. Each output has at most $`k\tau`$ additional total influence from omitted inputs. There are at most $`2P`$ nonconstant outputs and by (4) $`\sum_h t_h\le C_2P\Lambda\ln k`$. On the other hand each surviving word contributes at least $`P/16`$ derivatives of required positions, and each derivative depends on at most $k$ bits. Thus

```math
\frac{P}{16}\exp(-A)\ \le\ \sum_{h,i}p_{ih}
\ \le\ 2C_2P\Lambda\ln k\sqrt{A/k}
+2P\left(k\tau+2k\sqrt{(1+\exp(A))\tau}\right).
```

Since $`\exp(A)\le\sqrt k`$ the last term is $`o(P\exp(-A))`$ uniformly. This proves (3).

### Scope

Taking $`A=\sqrt{\ln k/\ln\ln k}`$ proves the requested deficit whenever $`\Lambda\le\sqrt k\exp(-2A)`$. In particular every uncovered instance of small deficit must retain substantial pair incidence after any allowed deletion. This criterion allows unrestricted sharing among outputs subject to the stated aggregate. It is not automatic. In [the disjoint sorted control](https://github.com/amcnamara/research-complexity/blob/fb40f758acb09298cf37dca563a51f033cdb9dea/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-pivots/checks.md#disjoint-sorted-blocks), pairs from the same block have $`2k`$ common occurrences, although that control itself has deficit of order $`(P/k)\ln k`$.

### Verification

[Deficit.lean](Deficit.lean) proves incompatibility after projection for arbitrary sets of input coordinates and arbitrary value types. It also proves the counting bound of two thirds. Run `python3 -B pairs.py` in this directory for the [finite checks](pairs.py). These enumerate all 92 conservative three-input maps after removing constants and ignoring output permutations. Every distinct nonempty family selected by a common positive derivative-probability threshold is used, for 651 cases and 2,496 triples in total. The script verifies the projection test, multiplicity counts and the marginal entropy inequality with integer arithmetic after exponentiation. It checks the resampling and covariance inequalities for every nonconstant monotone function of four bits and each subset of retained inputs, giving 2,656 pairs. The entropy argument, asymptotic bounds and placement application remain hand proofs.
