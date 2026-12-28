# The joint cost of a family with unequal bin counts and residual caps

PRIOR · [Decision](../../../../../../OBLIGATIONS.md) · [Map property (9)](https://github.com/amcnamara/research-complexity/blob/df9a3a629d0599c210267f694bbf71a2f27dc686/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-collections/pairs.md#one-good-partition-among-a-fixed-family) · [Position accounting](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/positions.md#packing-a-sweep)

**Under the two proposed charges, varying the number of bins and tolerated failures separately for every map cannot improve the strict exponent ceiling** $`5\kappa\lt 2+3\sigma+\gamma`$. This holds even with unlimited preprocessing, unequal bin loads and a choice of good map that depends on the entire support. The quadratic charge here prices a particular residual sweep. It is not a lower bound for arbitrary reports or a new construction of the maps.

## A mixed family inequality

Let $D$ maps on $N$ labels use $`B_i\ge1`$ bins with integer caps $`0\le s_i\le d/8`$. Suppose $`16\le d\le N`$, $`4B_i\le N`$ and $`B_i\lt N-d`$ for every $i$. For every set of at most $d$ labels, at least one map must leave at most $`s_i`$ labels in bins containing a peer from that set. Write

```math
 \ell=\lceil\log_2(2D)\rceil,\qquad c_i=s_i+\ell,\qquad D\ge1 .
```

Then

```math
 d^5\le 65536\left(\sum_i B_i\right)
                 \left(\sum_i c_i^2\right)^2 . \qquad (1)
```

Two different choices of bad support give the two factors. Random sampling rules out many small alphabets simultaneously. Deliberately pairing fresh labels takes care of the remaining maps. Neither step assumes that the maps are independent.

## Sampling without replacement

Fix a map and abbreviate $`B=B_i`$, $`s=s_i`$. Draw $`w=\lfloor d/2\rfloor`$ distinct labels uniformly without replacement. Write $`L_t`$ for $t$ minus the number of bins occupied after $t$ draws. Then

```math
 \Pr(L_w\le s)\le 2^s\exp\!\left(-\frac{d^2}{512 B}\right). \qquad (2)
```

By [counting the contributions of single bins](occupancy.md#distinguish-three-kinds-of-collisions), this also upper bounds the probability that at most $s$ labels have a peer.

**Balancing increases the chance of small loss.** Move one label from a bin of load $A$ to another of load $C$ with $`A\ge C+2`$. Condition on the draws outside these two bins, and on the number $j$ selected from their fixed union. Those conditional choices inside are uniform subsets. For $`j\le1`$ the two bins contribute a fixed number of occupied bins. For $`j\ge2`$ they contribute either one or two. The probability of contributing just one is

```math
 \frac{\binom A j+\binom C j}{\binom {A+C}j}.
```

The numerator decreases weakly by $`\binom{A-1}{j-1}-\binom C{j-1}\ge0`$. The transfer therefore increases the occupied count in stochastic order. Iterating decreases the sum of squared loads until all loads are either $`\lfloor N/B\rfloor`$ or $`\lceil N/B\rceil`$. This argument applies to every threshold, without the extension overcount in [the injective subset bound](occupancy.md#a-finite-necessary-condition).

**Bound the tail for balanced loads.** If $`B\lt w-s`$, the event is impossible. Otherwise put $`p=d/(32B)\le1`$. For $`\lceil d/4\rceil\le t\lt w`$ and $`L_t\le s`$, at least $`t-s\ge t/2`$ bins are occupied. Those bins have at least

```math
 (t/2)\lfloor N/B\rfloor-t\ \ge\ tN/(8B)
```

unexposed labels since $`N/B\ge4`$. The next label repeats with conditional probability at least $`t/(8B)\ge p`$. Thus the conditional mean of $`2^{-L_{t+1}}\mathbf1_{\{L_{t+1}\le s\}}`$ is at most $`1-p/2`$ times the preceding value. The process stays zero once the cap is crossed. There are $`w-\lceil d/4\rceil\ge d/8`$ steps, starting with value at most one and finishing at least $`2^{-s}`$ on the event. This gives (2).

## One bad support for all maps if the product is small

Let $`J=\{i:1024 B_i c_i\ge d^2\}`$. By (2), for each map outside $J$ the probability of meeting its cap is at most $`2^{s_i}e^{-2c_i}\le 2^{-2\ell}`$. Since $`D2^{-2\ell}\lt1`$, fix a single $w$-set defeating all maps outside $J$. Adding labels cannot restore any of those maps.

Now for each $`i\in J`$ add $`\lfloor s_i/2\rfloor+1`$ disjoint fresh pairs, choosing the two members of each pair in the same bin of map $i$. At each step with fewer than $d$ labels used there are more than $`B_i`$ unused labels. If $`4\sum_{i\in J}c_i\le d`$, the additions cost at most $`2\sum_{i\in J} c_i\le d/2`$ labels in total, so all steps are possible and every cap is exceeded on the resulting set. This contradicts coverage.

Consequently $`\sum_{i\in J}c_i\gt d/4`$. Hölder gives

```math
 \left(\sum_{i\in J}c_i\right)^3
 \le\left(\sum_{i\in J}1/c_i\right)\left(\sum_{i\in J}c_i^2\right)^2
 \le\frac{1024}{d^2}\left(\sum_i B_i\right)\left(\sum_i c_i^2\right)^2 .
```

This proves (1).

## Consequences for the two charges

Take $`d=N^{\kappa+o(1)}`$ with $`(1+\sigma)/2\lt\kappa\lt1`$, $`0\lt\gamma\lt1/2`$ and $`1-2\gamma\lt\sigma\lt1-\gamma`$. Put $`P=\sum_i B_i`$ and $`Q=\sum_i(s_i+1)^2`$. Price the repeated bucket signatures at $`O(P(2E+1)\log N)`$ cells and the quadratic part of the residual sweeps at order $Q$. In the [common position model](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/positions.md) there are $`\Theta(N^{1+\sigma})`$ cells and $`E=\Theta(N^{1-\gamma})`$. Thus the two strict power budgets are

```math
 P\le N^{\sigma+\gamma-\delta},\qquad
 Q\le N^{1+\sigma-\delta}
 \quad\text{for some fixed }\delta\gt0. \qquad (3)
```

They imply the finite hypotheses eventually. Indeed $`D\le P=o(N)`$, $`\max B_i\le P`$ and $`\max s_i\le\sqrt Q=o(d)`$. Since $`\sum c_i^2\le\ell^2 Q`$, (1) forces $`5\kappa\lt2+3\sigma+\gamma`$ as claimed. Allowing subpower overhead and no strict slack gives the non-strict implication. For small individual caps the cost of ensuring enough distinct positions can exceed the quadratic part. Dropping this extra cost only relaxes the test.

For a common $`B=N^{b+o(1)}`$, cap $`s+1=N^{\kappa-r+o(1)}`$ and $`D=N^{u+o(1)}`$ with $`0\lt r\le\kappa`$, the preceding proof requires $`J\ne\varnothing`$ and $`4D(s+\ell)\gt d`$. In powers one needs

```math
 b\ge\kappa+r,\qquad r\le u,\qquad
 b+u\lt\sigma+\gamma,\qquad
 2r\gt u+2\kappa-1-\sigma . \qquad (4)
```

In particular **a loss exponent at most half the seed exponent cannot certify (3)**. The same latter obstruction applies even with a cheaper alphabet if the residual cap is charged for each seed.

At the requested $`u=r=a`$, $`b=\kappa+a`$, the interval is exactly

```math
 2\kappa-1-\sigma\lt a\lt(\sigma+\gamma-\kappa)/2 . \qquad (5)
```

It is nonempty precisely below the ceiling in (1). The ceiling exceeds $`(1+\sigma)/2`$ by $`(2\gamma+\sigma-1)/10`$. The [finite random existence argument (10)](https://github.com/amcnamara/research-complexity/blob/df9a3a629d0599c210267f694bbf71a2f27dc686/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-collections/pairs.md#one-good-partition-among-a-fixed-family) meets these powers up to logarithms. This asserts sharpness for the two prices and nonuniform maps only.

For that comparison, $`\kappa-a\gt2\kappa-\sigma-\gamma\gt1-\gamma\gt\sigma`$, so the common cap of order $`N^{\kappa-a}`$ up to logs dominates both $E$ and the table count $m$. In [sweep (6)](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/positions.md#packing-a-sweep) a prime of order $s$ with sufficiently large fixed multiplier gives more than $`2E`$ unmasked positions per designated label in a single sweep against $s$ competitors by the same fixed digit bound. A sweep uses $`O(s^2/m)`$ positions, and the sum over the maps is $`o(N)`$. The signature bits each use $`2E+1`$ distinct positions in a column, so they also fit by (3) with rounding. This prices the two ingredients under a common budget. [The original pair reports](https://github.com/amcnamara/research-complexity/blob/df9a3a629d0599c210267f694bbf71a2f27dc686/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-collections/pairs.md#two-sets-of-fixed-reports) used separate budgets.

## Verification

[Budget.lean](Budget.lean) checks the product inequality on $J$ from the individual product bounds and the lower bound on the sum of the $`c_i`$, using integer cross products and Cauchy–Schwarz. It also checks the alphabet comparison used for polynomial evaluation. Both declarations use only `propext`, `Classical.choice` and `Quot.sound` with the [pinned build](occupancy.md#reproduction-and-scope). The sampling, forcing and asymptotic arguments are hand proofs.

[prices.py](prices.py) counts subsets by size and number of occupied bins. It checks stochastic dominance for 1,367 individual transfers including empty bins and 640 balanced tail inequalities by exact integer and rational arithmetic. In 88 cases the tested geometric upper bound is below one. It also checks a strict interior point and two source exponents.

```sh
D=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-maps
python3 -B "$D/prices.py"
node graph/github_math.cjs "$D/budget.md"
(
  cd lean || exit
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 "../$D/Budget.lean"
)
```
