# Predicting many pivotal labels on the cyclic family

Use [the cyclic rank construction](ranks.md) with $`b=4s^2`$, $`P=2b^2`$, $`k=2b`$, $`r_j=b/2-3s+j`$. Allow **any** restriction fixing $`o(P)`$ bits. There is no bound on the imbalance of a block here. We verify the last variant of [the total score test](aggregate.md#all-pivotal-words-at-the-placement-scale).

Put

```math
a=\lceil\sqrt s\rceil,\qquad t=\frac1{32a},\qquad
w=\sqrt{bt}=\Theta(s^{3/4}),\qquad h=\lceil s^{1/3}\rceil .
```

Use score cutoff $`r=b/64`$, so $`tr\to\infty`$. A higher cutoff is not needed. Index each side so that viewed from that side the partner at rank index $j$ of block $p$ has index $`p+j`$ on the other side. For the view from the right use negatives of both original indices.

## Tests specified before the word

Use labels only in blocks with at least $`b/64`$ free labels. A test for label $i$ in block $p$ and index $j$ has one member, the required OR on that pair. Make the following tests.

* For each $`s-h\le j\lt s`$, take $h$ copies of an always passing test. All copies are charged.
* For every $`0\le j\lt s`$ and $`1\le\Delta\le256`$, if the block $`p+\Delta`$ on the **same** side also has at least $`b/64`$ free labels, test two observed counts. In each of $`p,p+\Delta`$ separately, use its own number $n$ of free bits and number $z$ of fixed ones. Require the noisy total count, including fixed ones, to be within $`3w`$ of

```math
(1-t)r_j+t(z+n/2).
```

The test needs at most $`2b=k`$ queries. Its single OR uses at most $k$ inputs. We can assume $`b\gt256`$. Under fair observations each count has probability $`O(w/\sqrt b)`$ of lying in its indicated interval by the maximum binomial mass. The two counts are independent. Thus the average number passing per label is at most

```math
B=h^2+O(s w^2/b)=O(s^{2/3}).
```

Consequently $`B\sqrt k/(r\sqrt t)=O(s^{-1/12})`$. This meets [condition (6)](aggregate.md#model-and-scope) even for $`F=\ln k`$ with, for instance, $`\gamma=1/40`$.

## Why enough tests pass

Take any high word with at least $`P/32`$ distinct free present pivots. One side contributes at least $`b^2/32`$. On that side call a block active if at least $`b/64`$ free labels in it are pivotal. There are at least $`b/64`$ active blocks, since all others together contribute at most $`b^2/64`$. In an active block $p$ the total count equals $`r_{j_p}`$ for a unique index $`j_p`$. Its partner at that index has count strictly below $`r_{j_p}`$. Thus every present free label there breaks this single position. In particular it has at least $r$ present pivots.

If at least $`b/h`$ active blocks have $`j_p\ge s-h`$, the first tests give at least $`(b/h)(b/64)h=b^2/64`$ always passing occurrences covering these positions. Assume fewer do.

### A forced decrease

Go around the active blocks in cyclic order. For consecutive active blocks $p$ and $`p+\Delta`$ use the positive gap $\Delta$, so all gaps sum to $b$. Let $`j=j_p`$, $`j'=j_{p+\Delta}`$. Then

```math
\Delta+j'\lt s \quad\Longrightarrow\quad j\ge\Delta+j'. \qquad (9)
```

Indeed the second block's deficient partner has index $`p+\Delta+j'`$. Its count is below $`r_{j'}`$, hence below $`r_{\Delta+j'}`$. The first block must satisfy the OR at this latter rank by itself. This gives (9) also across the cyclic break.

Every strict increase in the indices therefore has either $`\Delta\gt h`$ or $`j'\ge s-h`$. There are at most $`2b/h`$ such steps by the sum of gaps and the assumption on the top ranks. The sum of increases is at most $`2bs/h`$. The sum of decreases is the same by telescoping. Hence all but $`O(bs/(hw))=o(b)`$ steps have $`|j-j'|\le w`$. At most $`b/256`$ gaps exceed 256. There remain at least $`b/128`$ steps with both $`\Delta\le256`$ and $`|j-j'|\le w`$, for large $s$.

### Charge the successful occurrences

For each remaining step and each present free label in its first block, use the second test with that $\Delta$ and $`j=j_p`$. The first count has exactly the predicted mean. For the second count its actual mean differs by at most $`(1-t)|j-j'|\le w`$. Both variances are at most $`bt/2=w^2/2`$. Chebyshev at distance $`2w`$ from each true mean and a union bound give passing probability at least $`3/4`$. Thus at least $`(b/128)(b/64)`$ occurrences meet the constant success condition. No prediction of the rank of an isolated pivotal block is needed.

In both cases [the live pivot estimate](aggregate.md#model-and-scope) supplies the required expected score $`\Omega(P)`$. The total score test therefore yields log deficit $`\Omega((P/k)\ln k)`$, agreeing with [direct counting](ranks.md#the-true-simultaneous-deficit) on the original cube. This proves the two prediction criteria differ even under the same restriction quantifier. The ordering in (9) is specific to the construction. We have not derived it or the total score test from conservation alone.

## Verification

[Score.lean](Score.lean) proves the finite score bound from the residual masses, the shifted-rank implication, a pointwise charge for increases and the total variation bound on a closed cycle. The latter is $`h\sum |j'-j|\le4sb`$ given total gap $b$ and at most $`b/h`$ top occurrences. The probabilistic estimates and iteration are by hand.

Run `python3 -B neighbors.py` in this directory. [The finite tests](neighbors.py) enumerate all opposite count categories and every nonempty subset at binding ranks for 4, 5 and 6 blocks per side with 2, 3 and 4 consecutive ranks. After deduplication there are 2,277 active lists, 8,624 cyclic steps and 8,667 variation bounds. The neighboring noisy count test uses [integer flip coefficients](ranks.py) for 1,129 combinations of live dimensions, fixed counts and nearby ranks at four sizes, checking both the probability guarantee and the number of accepted counts.
