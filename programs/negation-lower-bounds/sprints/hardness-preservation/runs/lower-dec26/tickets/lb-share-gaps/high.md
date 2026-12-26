# Moving the errors at low numbers of zeros

Use missing edges and tree zeros in this calculation. The graph ballot in this direction is rejection of a $`k=\lceil w/2\rceil`$ clique. Write $`B_j=\binom Qj`$, $`b=\lfloor .99w\rfloor`$ and use [the log rates and entropy notation](low.md). There are two scales here. A loss exponential in $w$ is already important at the first graph rejections, even though it would disappear in a rate divided by $Q$.

## A lower-tail bound at fixed missing-edge count

On a uniform layer of $`s\le b`$ missing edges the probability of rejection is at most $`\exp(-.018w)`$ eventually. The probability increases with the number missing, so consider $`s=b`$. Use a random missing graph with independent edges of probability $`c/w`$, $`c=1.7`$. Expose vertices in order and greedily take a vertex if it has no missing edge to previously taken vertices. Such a set is a clique in the original graph.

With $i$ taken, the conditional success probability is $`p_i=(1-c/w)^i`$ at every new trial. The edges tested at that trial are fresh. Equivalently, continue with additional vertices if needed and use independent geometric waiting times on the positive integers, one for each $`0\le i\lt k`$. Rejection requires their sum to exceed $w$. For $`\theta=.24`$, their log moment generating functions are $`\theta+\ln p_i-\ln(1-\exp(\theta)(1-p_i))`$. The denominators stay bounded away from zero. Exponential Markov gives a negative log probability divided by $w$ of at least
```math
\theta-\int_0^{1/2}\big[\theta-ct-\ln(1-\exp(\theta)(1-\exp(-ct)))\big]\,dt-o(1).
```
Conditioning on exactly $b$ missing edges subtracts at most
```math
.99\ln(2\cdot.99/c)-.99+c/2+o(1)
```
by the binomial point probability and Stirling's formula. The remaining constant exceeds $.019$. In [margins.py](margins.py) the integrand is increasing, so 1,000 right endpoints give an upper bound on the integral. Exponentials on $`[0,1]`$ are rounded up by summing to order 20 and allowing $`2/21!`$ for the tail. The denominator uses an upper bound on both $`\exp(\theta)`$ and $`\exp(ct)`$ and is rounded down. The log estimates are as in [the lower-end calculation](low.md#strict-margins).

For the related sharp deviations of the random greedy independent set on the independent-edge model see [Kolesnik, Theorem 1](https://arxiv.org/pdf/2011.04613#page=1), [journal record](https://doi.org/10.1002/rsa.21064). The elementary bound above suffices for the fixed-size layers here.

## From cell errors to input for interpolation

Suppose at $`j\lt b`$ total zeros the errors are each bounded by a polynomial times the sum, over $`h+s=j`$ or $`h+s=j+1`$, of
```math
B_s\min\{1,\ \binom rh\exp(-.018w)\}.
```
Assume they vanish below $`w/2-1`$. Then for all large lengths each error is at most
```math
B_j\exp(-.016 w). \qquad (6)
```
Indeed for $`h\ge .017w/\ln w`$ the ratio $`B_s/B_j`$ is at most a polynomial times $`(O(1/w))^h`$, by adjacent ratios. For smaller $h$, multiplying this bound by $`\binom rh\le (\exp(1) r/h)^h`$ for $`h\gt0`$ gives at most $`\exp(o(w))`$, since $`h\ln(O(w)/h)=o(w)`$. Use the second bound also at $`h=0`$.

## Constant-row costs

Apply [the interpolation lemma (1)](transport.md) on reversed indices with $Q$ nodes
```math
b,\ b+2,\ \ldots,\ b+2(Q-1).
```
Write $h$ for the tree zero count in this orientation. For **any** input satisfying (6) and the vanishing condition above, the absolute quotient coefficient at $h$ is at most $`\binom rh\exp(-\Omega(w))`$. Nonzero coefficients are supported between $`w/2-1`$ and $`Q+b-2`$.

* For $`h\le2.4w`$, the inverse bound in (2) gives at most
```math
\exp(-.016w)\sum_{j\le h}\binom Qj\binom{Q+h-j-1}{h-j}
\le\exp(-.016w)\binom{2Q+h}h.
```
The last step enlarges the top of the second binomial and uses convolution. Dividing by $`\binom rh`$ costs at most $`\exp(2.4w\ln(2/1.99)+O(1))`$. The coefficient of $w$ is below $.013$.

* For $`2.4w\le h\le .25Q`$, retain the summation only over $`j\lt b`$. Each summand relative to tree supply is decreasing, starting at $`\lfloor2.4w\rfloor`$. The step factor is
```math
\frac{Q+h-j}{h+1-j}\frac{h+1}{r-h}.
```
Until $`.05Q`$ it is at most $`(1.05/1.94)(2.4/1.41)+o(1)\lt1`$. Above that it is at most $`1.25/1.74+o(1)\lt1`$.

* For higher ranks use the product bound in (2). It is at most $`2^Q\binom{Q+b}{b}`$ by factoring out two from each distance and increasing the initial offset to $b$. The entire input has magnitude $`\exp(o(Q))`$. The tree rate is at least $`F(1.99,.25)-o(1)\gt .75`$ against $`\ln 2`$.

All quotient coefficients before $b$ are integral. Rounding later coefficients independently therefore leaves every smaller index unchanged.

## Size of the remainder

At a node $`v=b+2k`$, $`0\le k\lt Q`$, write $`a=\lceil(b-j)/2\rceil`$ for a source $`j\lt b`$. By the explicit Lagrange formula the absolute weight of this source is at most
```math
\mathrm{poly}(Q)\binom{Q+a}a\binom Qk. \qquad (7)
```
Indeed the normalized factors in the numerator are at most $`a+i`$ for $`0\le i\lt Q`$ with $i=k$ omitted. The denominator is $`k!(Q-1-k)!`$.

For $`b\le v\le.10Q`$ this gives remainder at most
```math
\mathrm{poly}(Q) B_v\exp(2.8v^2/Q). \qquad (8)
```
To check it, $`v-j`$ is $`2(a+k)`$ or one less. Divide $`B_j`$ by $`B_v`$ using the factor $`v/(.9Q)`$ per step. In (7) bound the product by $`(1.1 Q)^{a+k}/(a!k!)`$ for all large lengths. Summing these upper bounds gives (8) by the exponential series since $`2(1.1)/.9^2\lt2.8`$. Non-node indices have no initial remainder. Rounding costs at most polynomial times $`B_v`$ on this range since all shifted indices are at most $v$.

For $`.10Q\le v\le b+2(Q-1)`$ put $`x=v/Q`$. The unrounded remainder has rate at most $`F(1,\min(x/2,1))`$ by (7). The rounding error is at most a polynomial times $`\binom Q{\min(v,\lfloor Q/2\rfloor)}`$. Both rates are strictly below $`F(2.74,x)`$ with a uniform positive margin for $`.10\le x\le2+o(1)`$. For the first use $`2F(1,x/2)=F(2,x)`$ up to $x=2$ and continuity near two. For the second use strict increase in the first argument for $`x\le .5`$ and the minimum of $`F(2.74,x)`$ at an endpoint on $`[.5,2]`$.

## The first adjustable graph columns

Let $U$ be the minimum missing-edge count for rejection, and $T$ the number of such graphs. The [extremal calculation](https://github.com/amcnamara/research-complexity/blob/1ecfc70aa47636039f0c2403cbb6a1db28584135/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-symmetry/ends.md#two-counts-forced-by-the-global-pins) gives
```math
U=w/2+O(1),\qquad T=B_U\exp(-w+o(w)).
```
Let $`\rho_s`$ be the increase in rejection fraction from $`s-1`$ to $s$ missing edges. For $`s=U,U+1,U+2`$ we have $`B_s\rho_s\ge T/\mathrm{poly}(w)`$. In an extremal graph keep one missing pair in one part marked, then delete zero, one or two additional cross edges incident to a single vertex in another part. Adding the marked edge gives a clique of size $k$ by choosing both marked vertices and one vertex from each other part, avoiding the endpoint common to the added deletions. Every part has at least two vertices. Recovering the original graph has at most polynomial ambiguity. Undoing a uniform missing edge witnesses the claimed increase with at least inverse polynomial probability on these graphs.

For $`b\le v\le .10Q`$ the available weighted scale at columns $U$ and $`U+1`$ is therefore
```math
S_v=\binom r{v-U}T. \qquad (9)
```
Relative to $`B_b`$, its log at $b$ divided by $w$ is $`F(.99,.5)+(.99-.5)\ln(1.99)-1+o(1)`$ or larger, exceeding $.023$ eventually. Use the falling factorials with relative log error $`O(w^2/Q)=O(1)`$. At each subsequent step the ratio $`S_v/B_v`$ increases by a factor at least $1.99$, directly by adjacent binomial ratios. Thus (8) fits with a factor $`\exp(-\Omega(w))`$ to spare. For $`v\le2w`$ its extra exponent is bounded. Beyond that, $`2.8v^2/Q\le .28v`$ and $`(v-b)\ln(1.99)\gt.34v`$. These comparisons also absorb polynomial factors and sums of the bounds at smaller indices.
