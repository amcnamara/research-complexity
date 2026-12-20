# Strong triple rows in cubic population-count laws

SYNTH · `i20-synth-cubiccounts` · 20 December 2026 · start `8f20855e5` · for DEPEND `i20-depend-order`

**Result.** Three populations suffice. The count law is exponentially close in mass to eight adjacent count vectors. With probability tending to one, a fixed disjoint matching contains linearly many triples whose conditional rows have floor $`1/(7+\exp(1))`$ and absolute third log contrast one. All three sites in each tested triple belong to different populations. The law can use bounded potentials on individual three-site sets. Two populations with multiplicities two and one also suffice if the curvature in the singleton population can be of order $`n^2`$. A triple drawn entirely from one population cannot have this typical strength under any cubic count law.

We use the [row and conditional drift definitions](i20-depend-adaptive.md#a-sample-dependent-criterion) at `e3004101e`. A strong binary triple has each of its eight conditional probabilities at least a fixed $`s\gt0`$ and absolute alternating log sum at least a fixed $`b\gt0`$. A count law assigns word probability proportional to $`\exp F`$ for a real polynomial $F$ of degree at most three in the numbers of ones in a fixed number of populations of sizes proportional to $n$. Its coefficients may depend arbitrarily on $n$. Conditional on counts the populations are independent uniform slices. The conditional table given the exterior of a triple uses only the scores of the eight completed words. There are **no binomial multiplicities** in that table.

## Three adjacent pairs of counts

Take three populations of even size $m$, $`n=3m`$. Write $`t_j`$ for count minus $`m/2`$ in population $j$ and set

```math
 F(t)=-10m\sum_{j=1}^3 t_j(t_j-1)+t_1t_2t_3 . \qquad (1)
```

The adjacent counts are essential. On $`\{0,1\}^3`$ the penalty is zero and the mixed term is between zero and one. Outside the cube put $`P_0=\sum_j t_j(t_j-1)`$ and $`M=\max_j|t_j|`$. By integrality $`P_0\ge2`$ and $`M^2\le2P_0`$. For $`M\ge2`$ use the largest coordinate, and for $`M=1`$ use $`P_0\ge2`$. Thus $`|t_1t_2t_3|\le mM^2`$ and $`F\le-16m`$ outside. The outside probability is at most $`2^{3m}e^{-16m}`$, using a single central word in the denominator. Within the cube each count vector has probability bounded below since adjacent binomial coefficients have ratio tending to one. The global singleton floor collapses, for example when adding a one to a population already at the upper central value with the others at the lower value.

Use the matching of positions with the same index in each population. At a cube count vector $t$, let $v$ be the original bits of a matched triple. The log weight for a completion $u$ is $`F(t-v+u)`$. If $`v=t`$ the row is

```math
 p_B(u)=\frac{\exp(u_1u_2u_3)}{7+\exp(1)} . \qquad (2)
```

The alternating log sum is $`-1`$, in fact at every exterior by the mixed finite difference of (1). If $`v\ne t`$, at least one completion falls outside the cube, so some row entry is at most $`e^{-16m}`$ by comparing to the actual word.

Given $t$, the sets of positions matching $`t_j`$ are independent uniform subsets of sizes $`m/2+t_j`$. The count of jointly matching positions has mean $`m\prod_j(1/2+t_j/m)`$ and variance at most the mean, since two distinct positions have nonpositive indicator covariance by sampling without replacement in every population. Thus the fraction of the matching giving (2) converges in probability to $`1/8`$. For instance at least $`m/16`$ triples qualify with probability tending to one. For all lengths one can use populations of sizes differing by at most one, centering each count at the floor of half its size and taking $m$ to be the smallest size. The outside estimate uses $`2^n`$ in place of $`2^{3m}`$ and the three matching probabilities are $`1/2+O(1/m)`$. The same covariance argument on the first $m$ positions applies.

Expanding in bits, cubic monomial coefficients are bounded, quadratic coefficients are $`O(n)`$ and linear coefficients $`O(n^2)`$. Spread each linear or quadratic monomial equally over the triples containing its support. There are respectively $`\binom{n-1}2`$ and $`n-2`$ such triples. Each triple receives at most seven bounded nonconstant terms. This observation concerns one potential per triple. Total interaction strengths per site need not be bounded.

### Drift under actual resampling

Start at a cube word and a matched triple satisfying (2). Free that triple and each exterior site independently at any fixed rate $`p\in(0,1)`$, then resample the free sites jointly under the true conditional law. The chance to leave the count cube is still exponentially small, since the original completion has weight at least one. In each population the free size divided by $m$ tends to $p$ and the original free fraction of ones tends to $`1/2`$ in probability, uniformly over the initial words under discussion. This follows from the independent mask, with one forced position per population. For every feasible fresh cube count, the free numbers of ones change by at most one in each population. Conditional on that count and the mask the fresh free slices are independent uniform. Therefore the probability of matching the fresh count vector on this triple is $`1/8+o(1)`$. On mismatch at least one cell falls to $`e^{-16m}`$ or below. The mean TV drift has lower limit at least

```math
 \frac{7}{8(7+\exp(1))}.
```

Thus even on the strong rows there is no appeal to small drift at a sufficiently small fixed rate.

## A repeated population

Use sizes $`2m,m`$, $m$ even, with centered counts $t,z$ and

```math
 F(t,z)=-10t^2+t^2z-10m^2z(z-1). \qquad (3)
```

Outside $`z\in\{0,1\}`$ use $`|z|\le z(z-1)`$ and $`t^2\le m^2`$ to get $`F\le-18m^2`$. Inside, $`F\le-9t^2`$. By binomial maximality and the count vector $`(0,0)`$ in the denominator, the probability of $`|t|\gt R`$ within these slices is at most $`2\sum_{|a|\gt R}e^{-9a^2}`$ over integers $a$. Thus for any prescribed constant probability below one there is a fixed $R$ giving at least that probability on these slices with $`|t|\le R`$ for large $m$.

Pair the first population arbitrarily and append a different site of the second population to each pair. At least half of the last bits match $z$. On every such triple the last coordinate of the completed count stays in $`\{0,1\}`$ and the first has magnitude at most $`R+2`$. Hence the floor is at least $`e^{-10(R+2)^2}/8`$. The repeated mixed difference has magnitude two. The coefficient scale in (3) is allowed for arbitrary size-dependent count polynomials. This example does not have the bounded individual triple potential property of (1).

## Why the multiplicities matter

Here is a quantitative obstruction for any fixed population pattern. Suppose that the probability a designated triple is strong stays bounded away from zero along a subsequence. This also follows for a common pattern if a positive fraction of a fixed family qualifies with nonvanishing probability, by exchangeability and averaging.

There exist strong exteriors on that subsequence with all involved population counts a fixed fraction away from both endpoints and with score within $`O(n)`$ of the maximum on the count box, for **every** triple completion. To see this, the probability that some participating population has exterior count below $`\epsilon`$ times its size and that the row is strong is at most $`O(\epsilon+1/n)/s`$. Indeed forcing the all-ones completion has conditional probability at least $s$ and the probability of one designated bit being one at such a low total count is at most $`\epsilon+O(1/n)`$ by exchangeability. Use zeros for the upper boundary and sum the finitely many bounds. Take $\epsilon$ small. Words more than $`2n`$ below the maximum have total mass at most $`2^n e^{-2n}`$. At a strong exterior all completion scores differ by at most $`M_0=\ln(1/s)`$. This proves the assertion. Freeze all other populations at their selected counts.

**Two plus one.** Measure count increments $t,z$ from the exterior counts. The six values on $`\{0,1,2\}\times\{0,1\}`$ have range at most $`M_0`$. Let

```math
 q(z)=F(2,z)-2F(1,z)+F(0,z).
```

This is affine, $`|q(0)|\le2M_0`$, and $`|q(1)-q(0)|\ge b`$. Choose a signed integer $r$ with $`|r|=\lceil(2M_0+1)/b\rceil`$ in the increasing direction, so $`q(r)\ge1`$. For integer $`h=\Theta(n)`$ small enough in proportion that both shifts remain feasible, cubicity gives

```math
 F(1+h,r)+F(1-h,r)-2F(1,r)=h^2q(r).
```

Both shifted scores and $`F(1,-r)`$ are at most $`F(1,0)+O(n)`$ by the selected exterior. Therefore

```math
 r^2\big(F(1,1)-2F(1,0)+F(1,-1)\big)
 =F(1,r)+F(1,-r)-2F(1,0)\le O(n)-h^2/2 .
```

The singleton population needs a negative second difference of order at least $`n^2`$ there. If the law is a sum of uniformly bounded potentials on distinct sets of size at most three, a second difference in two specified bits receives contributions from only $`O(n)`$ terms, contradicting this requirement. Exchangeability identifies that mixed bit difference with the count difference by choosing two available zero bits at the starting count one below the center.

**Three from one.** The four values of the restricted univariate cubic $F$ at increments $`0,1,2,3`$ differ by at most $`M_0`$. In Newton's formula

```math
 F(h)-F(0)=h\Delta F(0)+\binom h2\Delta^2F(0)+\binom h3\Delta^3F(0)
```

the first two differences are bounded and the last has absolute value at least $b$. A feasible $`|h|=\Theta(n)`$ of the favorable sign increases the score by $`\Omega(n^3)`$, contradicting the $`O(n)`$ headroom. Hence the strong probability tends to zero for this pattern. For comparison a negative fourth power of the centered count can have a bounded full triple row and nonzero third difference at the central count. With coefficient minus one its alternating triple contrast at initial weight $k$ is $`36-24k`$. This is consistent with the [even-power control](i20-synth-thinning.md#actual-resampling-can-preserve-count-and-change-the-row) at `4321fa4d8`.

## Status and replay

DEPEND accepted (1) for its separate mixture-count investigation. This record addresses only the count-law transfer, with no lower bound or general cubic classification outside the stated population setting. The proof is by hand. Independent review and priority remain open. Reopen for other symmetry constraints or a quantitatively stronger prevalence requirement.

[Python](i20-synth-cubiccounts.py) checks the three-population scores and finite differences at 209600 count vectors, the repeated case, 32 exact matching count laws and the fourth-power control. [Lean](i20-synth-cubiccounts.lean) checks the outside penalty, cubic alternating difference, excursion identity and second-curvature calculation.

```sh
python3.13 -B metrics/information-dec20/i20-synth-cubiccounts.py
p="$PWD/metrics/information-dec20/i20-synth-cubiccounts.lean"
(cd "$HOME/Workspace/math" && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p")
node graph/github_math.cjs metrics/information-dec20/i20-synth-cubiccounts.md
node --test graph/test_markdown_math.cjs
```
