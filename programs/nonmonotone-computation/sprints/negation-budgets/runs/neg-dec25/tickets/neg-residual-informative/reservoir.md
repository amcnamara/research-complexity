# Keeping track of input hits on the possible additions

Here is a way around the [sharp list obstruction](cover.md). The loss in a direct sum over lists disappears if one keeps track of which **input** cells permit two pools to differ. We will use the actual addition budget of [the sampling lemma](pools.md) even on unions of many test inputs.

Let $Y$ be a monotone map with $`|Y(x)\setminus x|\le n`$ on **every** board. On a family of permutations of density at least $`n^{-C}`$ for fixed $C$, choose any witnessing permutations $`\sigma_\pi\subseteq Y(\pi)`$. Write $`D_\pi=\sigma_\pi\setminus\pi`$. Suppose the size $m$ of this set is fixed, $`1\le m\le n/1024`$. Write $`M=\ln n`$, $`\theta=m/n`$ and $`\chi=1/\theta`$. Constants in this note may depend on $C$. A polynomial loss means a factor at most $`n^{O_C(1)}`$ in inverse probability.

**Claim.** After a polynomial loss there are a set $E$ of $`O(n)`$ cells, a subset $R$ of $E$, and $`K=O(M/\ln M)`$ with the following properties on the remaining family.

* Every $`D_\pi`$ lies in $E$. Each hit set $`H=\pi\cap E`$ lies in $R$ and has at most $K$ cells.
* For each realized $H$, the union $`B_H`$ of all $`D_\pi`$ with these hits has size at most $n$.
* There are nonnegative row and column bounds $`u_i,v_j`$ on the degrees in **every** $`B_H`$, with

```math
\begin{aligned}
\sum_i u_i+\sum_j v_j&\le n M^{O(1)},\\[0pt]
\max_j\sum_{i:(i,j)\in R}u_i+\max_i\sum_{j:(i,j)\in R}v_j
&\le \chi M^{O(1)}.                                               \qquad (10)
\end{aligned}
```

No list size bound on the different $`B_H`$ is asserted. The [count using (10)](chains.md) pays for the hits and the choices of incident new edges together.

## Two samples

Under the family law let $`q_e=\Pr[e\in\pi]`$. The [exponential moment](cover.md#upper-bound-by-sampling-without-pins) for hits on any $s$ fixed cells gives a mean of at most $`CM+e(e-1)s/n`$ by taking the exponent one and conditioning. In this expression $e$ is the base of natural logarithms. Consequently $`A=\{e:q_e\gt 8/n\}`$ has size $`O(nM)`$ and expected hit count $`O(M)`$, by comparing the lower bound $`8|A|/n`$ with this upper bound.

Take a first sample exactly as in the [unconditional cover](cover.md#upper-bound-by-sampling-without-pins). Its union $`E_1`$ of new cells has expected size $`O(n)`$. For an independent member of the family the expected number of missed new cells is $`O(M/\ln M)`$.

Independently take $`r=\lfloor n/32\rfloor`$ members and form $`E_2`$ from their new cells **outside** $A$. In the [leave-one-out argument](pools.md#pinning-and-sampling) the marginal bound here is $`8/n`$, so

```math
\mathbb E|E_2|\le n+(8r/n)\mathbb E|E_2|
\quad\Longrightarrow\quad \mathbb E|E_2|\le4n/3 .
```

The expected missed count outside $A$ is now at most $`\mathbb E|E_2|/r=O(1)`$. On $`W=E_1\cup E_2`$ the mean number of input hits is $`O(M/\ln M)`$ by the same moment estimate with exponent $`(\ln M)/2`$, averaging over the samples.

By Markov and a union bound, fix samples with $`|W|=O(n)`$ such that a constant fraction of the family satisfies all four bounds

```math
|\pi\cap W|=O(M/\ln M),\quad |D_\pi\setminus W|=O(M/\ln M),
\quad |D_\pi\setminus(W\cup A)|=O(1),\quad |\pi\cap A|=O(M).
```

Indeed one can first impose all five bounds with sufficiently large constants in the joint experiment and then average. Fix the constant-size third set by pigeonhole with polynomial loss. Every retained permutation avoids it. Choose a random half of $`A\setminus W`$ by independent fair bits. Require this half to contain all remaining new cells there and to avoid the permutation there. These demands are disjoint and cost $`2^{O(M)}`$ in inverse probability. Fix a choice by averaging.

Thus all new cells outside $W$ among the retained permutations are avoided by **every** retained permutation. Their union has size at most $n$ by applying the actual allowance at the union of the retained inputs. Adjoin those new cells to $W$ to get the initial set $`E_0`$ of size $`O(n)`$. All retained hit sets on $`E_0`$ have size at most $`K=O(M/\ln M)`$. The retained density is still inverse polynomial.

## Joining hit classes

For any cell set containing the new cells, group permutations by their exact hits on it. A class with hits $H$ has all its new cells off $H$. Hence their union has size at most $n$ as above. More generally for classes indexed by a list $`H_1,\ldots,H_b`$, the union of their new cells has size at most

```math
n+\sum_{a=1}^b |H_a| .                                             \qquad (11)
```

Only these hits could occur in the union of the inputs on the specified cells. This works also with subsets of classes and with subsets of the new cells.

There are at most $`\exp(O(M^2))`$ hit patterns on $`E_0`$. Select a reference class of unconditional density at least $`\exp(-O(M^2))`$. Write $B$ for its union of new cells and $`d_i,b_j`$ for its row and column degrees.

## What density forces in the reference class

Pad $B$ to $n$ positions with dummies. Sample $m$ positions uniformly. Reject unless these form a real matching $D$ with row and column sets $I,J$. Take a uniform permutation carrying $I$ to $J$, using independent uniform bijections on both parts. As in [the fixed-pool proof](exposure.md#sampling-a-possible-change-set-first), the probability of any event requiring some feasible $D$ in $B$ is bounded by its mass in this experiment, using the corresponding test on the sampled $D$. Indeed each such $D$ requires $`\pi(I)=J`$ of probability $`1/\binom nm`$, precisely the subset price. We allow the experiment to overcount.

For a uniform subset of $m$ positions, comparison with independent sampling at rate $`\theta`$ costs a factor at most $`n+1`$ for conditioning on a binomial mode. Missing all dummies has independent probability at most $`\exp(-\theta(n-|B|))`$. Selecting at most one of any $d$ positions has probability at most $`(n+1)\exp(-\theta(d-1))`$ under independent sampling for $`d\ge1`$. Apply this at each row and each column separately. Since success must have mass at least $`\exp(-O(M^2))`$, we obtain

```math
n-|B|=O(\chi M^2),\qquad \max_i d_i+\max_j b_j=O(\chi M^2).          \qquad (12)
```

We also need a bound on cells of large **degree product**. Group positive row degrees into intervals $`[a,2a)`$ with $a$ a power of two. Similarly use $`[b,2b)`$ for columns. For a row group $U$ and a column group $V$ put

```math
\lambda=\frac{ab|U||V|}{\chi n}.
```

If $`ab\ge\chi M^2`$, then $`\lambda\lt M^4`$ for large $n$. Suppose otherwise. Under uniform input the hit count on $`U\times V`$ is greater than $`\lambda/8`$ with probability $`\exp(-\Omega(\lambda))`$ at most, by the exponential moment at one since $`|U||V|/n\le\lambda/M^2`$.

In the sampling experiment the selected counts incident to $U$ and $V$ are at least $`\theta a|U|/2`$ and $`\theta b|V|/2`$ except with probability $`(n+1)\exp(-\Omega(\lambda))`$ up to a constant. Use the independent lower tail before conditioning on count, noting that both means are at least $`\lambda`$ by $`a|U|,b|V|\le n`$. For a valid matching these counts are numbers of distinct endpoints. Conditional on the chosen matching, the random bijection from $I$ to $J$ therefore produces at least $`\lambda/4`$ hits **in expectation**. Its chance of at most $`\lambda/8`$ hits is $`\exp(-\Omega(\lambda))`$. For clarity, for a sample of $l$ draws without replacement with success fraction $p$, the hit count $Z$ satisfies

```math
\mathbb E e^{-Z}=e^{-l}\mathbb E e^{l-Z}
\le e^{-l}(1+(e-1)(1-p))^l
\le e^{-(1-1/e)lp}.
```

Expand over failures using that specified draws all fail with probability at most the product of their marginal failure probabilities. Markov gives the stated half-mean bound, also valid for independent draws. Thus the two parts of the reference event, above and below the hit threshold, together have mass at most $`\exp(-\Omega(M^4))`$. This contradicts its density.

Call a cell of $B$ exceptional if $`d_i b_j\ge4\chi M^2`$. In any group pair meeting that threshold, $`ab\ge\chi M^2`$. Its cell count in $B$ is at most $`2\min(a|U|,b|V|)\le2M^2\sqrt{\chi n}`$. Summing over $`O(M^2)`$ pairs gives at most

```math
O(n M^4/\sqrt m)                                                   \qquad (13)
```

exceptional cells. This uses density for the single reference class. There is no union over all possible degree partitions.

## Removing hits without removing the chosen witness

When $`m\le M^{32}`$, delete each cell of $`E_0`$ independently with probability $`1/(2m)`$. For a retained input the chance of deleting all its hits while keeping its new cells is at least $`(2m)^{-K}/2`$, inverse polynomial. Fix such a thinning by averaging. On the surviving family there are no hits, so a single pool works. Take $R$ empty, with its required neighbor sums zero, and the actual pool degrees for the bounds in (10).

Suppose now $`m\gt M^{32}`$. We bound two counts before choosing a new thinning.

1. By (13) the exceptional set has size at most $`n m^{-1/4}`$ eventually. Its input hits exceed $`C'\ln n/\ln m`$ with probability at most $`n^{-C'/8}\exp(e)`$ by the exponential moment at $`(\ln m)/8`$. Choose $C'$ sufficiently large to remove at most half the retained family.
2. Each old class has at most $`n-|B|+2K=O(\chi M^2)`$ possible new cells outside $B$ by (11). Discard inputs with more than $`M^4`$ chosen new cells outside $B$. For one old class the same matching experiment using its own pool bounds the discarded mass by $`(n+1)\exp(-M^4+O(M^2))`$, using the moment at one under independent selection. Even summed over $`\exp(O(M^2))`$ classes this loses negligible mass.

Independently delete cells of $`E_0\setminus B`$ with probability $`M^{-5}`$ and exceptional cells of $B$ with probability $`1/(2m)`$. Leave all other cells. Require that no chosen new cell be deleted and that every input hit in the two deletion regions be deleted. For each surviving input from the preceding paragraph this has probability at least

```math
(1-M^{-5})^{M^4}(M^{-5})^K(1-1/(2m))^m
(2m)^{-C'\ln n/\ln m}\ge n^{-O(1)}.
```

Also require at most $`C'\ln n/\ln m+2\chi`$ deletions from $B$. Conditional on the success just specified for that input, the number of additional deletions from $B$ has expectation at most $`n/(2m)`$. Markov gives the extra condition with probability at least $`3/4`$. Thus fix a thinning with all requirements and inverse polynomial retained density. Write $E$ for the surviving cell set and $R$ for the nonexceptional cells of $B$. Now all input hits on $E$ lie in $R$.

## Degrees shared across classes

Use the new classes $`H=\pi\cap E`$ and pools $`B_H`$. The set $`B'=B\cap E`$ has deficit $`O(\chi M^2)`$ by construction and (12). It is activated by the original reference class whose inputs still have a common hit pattern on $E$ of size at most $K$. We can use (11) with that class even if those inputs did not survive the thinning.

For row $i$, write $`\Delta_i`$ for its maximum degree in $`B_H\setminus B`$ over all new classes. For every row with $`\Delta_i\gt K`$, choose a class attaining that maximum. Join these classes to the original reference class, counting $`B'`$ and the selected edges outside $B$ in their different rows. By (11),

```math
\sum_i(\Delta_i-K)_+\le n-|B'|+K=O(\chi M^2).
```

The column maxima $`\Delta'_j`$ satisfy the same estimate. Thus take $`u_i=d_i+K+(\Delta_i-K)_+`$ and $`v_j=b_j+K+(\Delta'_j-K)_+`$. Their sums satisfy (10). For any column $j$ of positive degree, its at most $`b_j`$ neighbors in $R$ each have $`d_i\le4\chi M^2/b_j`$. Therefore

```math
\sum_{i:(i,j)\in R}u_i\le4\chi M^2+K b_j+O(\chi M^2)=O(\chi M^3)
```

by (12). The other shore is identical. This proves (10), including inputs for which all additions vary adaptively. The next step is to pay for [the prescribed pairs in a single count](chains.md).
