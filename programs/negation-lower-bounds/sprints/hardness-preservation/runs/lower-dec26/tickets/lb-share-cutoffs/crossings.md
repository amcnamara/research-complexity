# A positive nested cutoff circuit with the entire graph crossing sequence

**Candidate construction.** For every sufficiently large K3 length with $`r\ge1.99Q`$, a single positive circuit of size $`O(n^3)`$ on the original inputs has graph cutoffs nonincreasing in the tree support, and matches **every single graph-edge pivotal count at every remaining weight**. Its nonconstant graph sections occur on an antichain of tree words. There are infinitely many such lengths by the [fractional part argument](integers.md) using a limit just below one for the fractional part of $`\log_2 g(L)`$.

A second construction has an actual cutoff on **each** tree word and matches all these pivotal counts. It simultaneously matches the **complete** pin data, including the named tree coordinates, over both outer ranges of active total weights
```math
J\le H_+=\lfloor e+.001Q\rfloor,\qquad
r+Q-J\le H_-=\lfloor .501w\rfloor. \qquad (10)
```
Here a weight specifies the unpinned count and incidences at that weight, hence the corresponding two pin directions. This second circuit has polynomial ordinary size. The construction gives no ordering in the tree inputs. The ignored suffix stays ignored throughout, so the crossing identity extends to all padded weights and the corresponding outer ranges in (10) extend from the two ends of the padded cube.

A pivotal count is a **difference** of two pinned counts. The first construction fails the full data. Matching the crossing sequence does not suffice even if the same small circuit must realize the whole sequence at once.

## Allocate the crossings to individual tree words

Write $P_J$ for the pivotal count of one named edge with $J$ ones among the other $`N=r+Q-1`$ positions. This is independent of the chosen edge. Put $`B_i=\binom{Q-1}i`$. A tree word of weight $h$ assigned cutoff $`i+1`$ contributes exactly $`B_i`$ to $`P_{h+i}`$ and nothing to other crossing counts. Constant graph sections are free for this calculation. If $`J\gt N/2`$ work dually with zeros, so the index is $`N-J`$ and the dual cutoff $`i+1`$ translates to the original cutoff $`Q-i`$. Write $j'$ for the index in the chosen direction. In this proof tree weight $h$ also counts in the chosen direction.

We allocate separately for each $J$, with **at most**
```math
\exp(-\omega((\ln w)^2))\binom rh \qquad (11)
```
words at any participating tree weight, even after summing over the polynomially many requests there. All used ranks are at least $`w/3`$ from both ends. This strong slack will allow the choice of incomparable words.

### Rarity at every index

Uniformly in $J$ we have $`P_J/\binom NJ\le \exp(-\omega((\ln w)^2))`$. Let $`p=J/N`$ on the original one side. If $`p\le1-16/w`$, a crossing requires some clique with at least $`e-1`$ specified present edges among the remaining positions, where $`e=\binom{\lceil w/2\rceil}2`$. The union bound $`2^w p^{e-1}`$ is exponentially small. Sampling at a fixed weight only decreases the probability of containing a prescribed set compared with independent bits of the same density.

Otherwise a crossing needs at least one zero seed. In a seed the cyclic shifts of the identity witness contain $`\lfloor m/l\rfloor`$ disjoint intervals of length $l$, the number of evaluation points in the [fixed seed](https://github.com/amcnamara/research-complexity/blob/aa2631550f77590a8dc46c66d5c4146574b889cf/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host/family.md#the-fixed-output). Each must contain a zero. Choosing one such position from each bounds the probability of a zero seed by $`(16l/w)^{\lfloor m/l\rfloor}`$. Here $`m/l=\Theta(\sqrt m)=\omega(\ln w)`$. Even the sum over all seeds has the required bound.

### Interior allocation

On the one side use this rule for $`j'\ge .38Q`$ and on the zero side for $`j'\ge .757w`$. Choose a maximizing pair $`h+i=j'`$ for $`\binom rh B_i`$. This maximum is at least $`\binom N{j'}/(N+1)`$ by convolution. The ratio of neighboring terms gives a mode at
```math
h=\left\lfloor\frac{(j'+1)(r+1)}{N+2}\right\rfloor .
```
Consequently $`h=rj'/N+O(1)`$. This is greater than $`H_+`$ on the one side, and greater than $`H_-`$ on the zero side since $`.757(1.99/2.99)\gt .501`$.

Take $`\lfloor P_J/B_i\rfloor`$ words there. By rarity this respects (11). Represent the remainder greedily using indices $`i-1,\ldots,0`$. Each step takes at most $`Q-1`$ words by the ratio of successive binomials, even when the denominations initially increase. Index zero has value one. Tree weights increase up to $`j'\le N/2`$, still leaving at least $`(r-Q)/2`$ bits in the opposite direction. Thus no such allocation enters either of the two tree ranges $`h\le H_+`$ in ones or $`h\le H_-`$ in zeros. All remainder allocations satisfy (11).

### Outer allocation

For smaller $j'$ use only index zero, taking $`P_J`$ words of tree weight $j'$. We give the estimates since the all-weights construction would fail if even one of these requests exceeded the supply. In the bounds below $H$ denotes binary entropy with natural logarithms.

**One side.** At a crossing the winner has $`a=j'+1`$ ones. No crossing occurs below $e$. Up to $`a\le .38Q+1`$ the total number of inputs having the required clique is at most
```math
2^w\binom{r+Q-e}{a-e}\le\exp((.55+o(1))Q).
```
Indeed $`a-e\le .131Q`$ eventually and $`3H(.131/3)\lt .55`$. In contrast $`\ln\binom r{j'}\ge (.74-o(1))Q`$ by $`1.99H(.249/1.99)\gt.74`$.

**Zero side.** The losing endpoint has $`a=j'+1\le .758w`$ zeros. Let $b$ be the number of missing edges. These edges need a vertex cover of size at least $`w-\lceil w/2\rceil+1\ge w/2`$, or the remaining vertices give a clique. Thus $`b\ge w/2`$. Write $`y=b/w`$. Before this cover constraint the log ratio to the available supply at tree rank $j'$ is bounded by
```math
\ln\frac{\binom Qb\binom r{a-b}}{\binom r{a-1}}
\le w\left(.758H(y/.758)-y\ln(1.99)\right)+o(w). \qquad (12)
```
To see this, one may replace each falling factorial by the corresponding power at log cost $`O(w^2/Q)=O(1)`$, and use $`\binom ra`$ in the denominator at log cost $`O(\ln w)`$. This leaves $`\binom ab(Q/r)^b`$ up to subexponential factors.

Greedily remove pairs of incident missing edges until a matching remains. Each pair saves one vertex in a cover, so at most $`b-w/2`$ pairs were removed. There must be a matching of size at least $`w-b`$. For a uniformly ordered list of $b$ distinct missing edges, the probability of this is at most
```math
\binom b{w-b}\prod_{i=0}^{w-b-1}\frac{\binom{w-2i}2}{Q-i}.
```
Choose the positions of a matching, then expose them first. The log of this upper bound divided by $w$ is
```math
yH((1-y)/y)-2(1-y)-(2y-1)\ln(2y-1)+o(1),
```
by the factorial formula for the product, with $`0\ln0=0`$. The bound increases on the first two intervals below. Indeed the matching requirement weakens, and the entropy term increases up to $`y=.60`$ by differentiation. The expression in (12) decreases throughout. The following upper bounds use opposite endpoints for the two columns, dropping the matching test on the last interval.

| Range of $y$ | From (12) | Matching correction |
|---|---:|---:|
| $`[.50,.56]`$ | .143 | −.33 |
| $`[.56,.60]`$ | .051 | −.095 |
| $`[.60,.758]`$ | −.024 | 0 |

Thus the number of inputs in this range with the required clique failure, summed over $b$, is at most $`\exp(-.02w)\binom r{a-1}`$ eventually. This proves (11) and the stronger estimates on both tails that will be used below.

## One positive realization of the entire crossing sequence

Return to the original tree ones convention. Use $`2b`$ actual tree positions as tags, $`b=\lceil\log_2(r+1)\rceil`$, in pairs. Give each tree rank with a request a distinct code of weight $b$, choosing one position from each pair. The fraction of that tree layer with its designated tag pattern is at least $`\exp(-O((\ln w)^2))`$, by the distance from both ends. This exceeds the required fraction (11). On the remaining $`r-2b`$ tree bits of weight $`h-b`$, assign disjoint intervals of binary codes in the requested quantities by cutoff, placing unused codes at constant rejection. Sort the cutoffs from largest to smallest, so for any given edge count the winners are a final segment.

Use these positive rules.

* More than $b$ tag ones wins immediately. With at most $b$ tag ones, a conjunction of the $b$ prescribed positions selects exactly the given tag when present, and at most one code can be selected.
* Given a selected code, more than $`h-b`$ ones on the remaining tree bits wins and fewer rejects. At exactly that remaining weight apply the prescribed graph rule.

The nonconstant tree words form an antichain by the equal tag weights and the fixed remaining weight within a code. This realizes all required $P_J$ by construction. Every input position is one of the original labels. The graph threshold tests, all tag and remaining weight tests take $`O(n^2)`$ shared positive gates by prefix counting. For each of $`O(n)`$ tags and $`Q+1`$ graph counts, condition on at least that graph count and a final segment on the remaining tree layer. A fixed binary-code lower bound takes $`O(n)`$ positive gates by reading from the least significant required one and combining successively with AND for a required one and OR for zero. Summing with the weight guards proves the $`O(n^3)`$ claim with all gates counted.

The shortcut accepting more than $b$ tag ones already wins at a weight smaller than any K3 positive for large lengths. Indeed a winning tree branch needs at least $j$ winning seeds, each with at least $`l/2`$ ones. The full pins fail. The obstruction to making the nonconstant words an antichain is more general than this particular shortcut.

## Checks

[Quotas.lean](Quotas.lean) proves the binomial ratio bound and the greedy remainder existence with support on indices below the principal one. [bounds.py](bounds.py) bounds the displayed constants using rational intervals for logarithms and checks 49,146 small binomial allocations. No arbitrary-precision claim relies on sampled data. The layer counts, selector implementation, sampling and estimates are hand arguments. The [second realization](tails.md) uses the same crossing allocation.
