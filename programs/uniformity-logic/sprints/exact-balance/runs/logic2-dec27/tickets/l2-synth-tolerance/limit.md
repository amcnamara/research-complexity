# Where a quarter becomes an obstruction

SYNTH · [Decision](../../../../../../OBLIGATIONS.md) · [Forward comparison](transfer.md) · [Inequalities](Limit.lean) · [Controls](limit.py)

## Finite claim

Consider $J$ fixed maps on Boolean strings of length $N$, each with $N$ output bits. In each map every row is a monotone function of at most $L$ distinct input positions, and each input occurs in at most $L$ rows. Here $`L\ge1`$ denotes an exposure bound, unrelated to a unary query length. A tree with at most $L$ fixed leaf permutations has both properties. The actual function may vary by row. Repeated arguments are merged before counting distinct positions.

Let $`q\ge32`$ be dyadic with $`q\mid N`$. Suppose

```math
 80JL^4\lt N.
 \qquad (1)
```

There are exactly balanced strings $`x,y`$ with

```math
 \Delta(x,y)=8/q,\qquad
 \max_F\Delta(F(x),F(y))\lt 1/2.
 \qquad (2)
```

Thus there is **one common collection of replies** with at most a quarter of the positions wrong separately for each map under either hypothesis. This holds for single reports and for the eight repetitions in the [full comparison](transfer.md#use-the-full-reports). With eight repetitions the error is strictly below a quarter for this finite instance, with no uniform positive margin asserted.

For the maps in [the finite construction](transfer.md#a-finite-map-calculation) take $`J\le2^{20b+O(\log^2(n+2))}`$, $`L=3^{200}\lceil\log_2(n+2)\rceil q^4`$, $`q=2^b`$, $`b=\lceil\tau n\rceil`$ and $`0\lt \tau\le1/128`$. Then $`JL^4\le2^{36b+O(\log^2(n+2))}=o(N)`$, so (1) holds eventually. This does not contradict success at any **fixed** smaller fraction. The input separation in (2) tends to zero and even the best map can have distance tending to half from below.

## Independent pairs first

Start with independent coordinate pairs $`(X_i,Y_i)`$ with both margins fair and disagreement probability $`8/q`$. Their sign correlation is $`\rho=1-16/q\ge1/2`$. For a row write $f$ for its sign output, with every bit $t$ encoded by $`1-2t`$ on both input and output. Write $`a=(\mathbb E f)^2`$.

For clarity here are the needed Fourier facts. Expand $f$ in the orthonormal products of the independent signs on the distinct input positions. Coupling the two evaluations by the pairs above leaves only equal subsets in expectation, with multiplier $`\rho`$ per matched sign. Also the influence $`I_i`$, the probability that flipping bit $i$ changes $f$, is the sum of squared coefficients on subsets containing $i$, by taking half the difference under a flip and squaring. For a monotone row, conditioning on the other bits gives $`\widehat f(\{i\})=I_i`$. Indeed the row is constant or copies that bit. Thus

```math
 \sum_i I_i=\sum_S |S|\widehat f(S)^2\ge1-a,\qquad
 \sum_i\widehat f(\{i\})^2\ge(1-a)^2/L.
```

Use zero padding and Cauchy–Schwarz, also valid for a constant row. Since every higher degree has nonnegative contribution,

```math
 \mathbb E[f(X)f(Y)]
 =\sum_S\rho^{|S|}\widehat f(S)^2
 \ge a+\frac{(1-a)^2}{2L}\ge\frac1{2L}.
 \qquad (3)
```

The last numerator after clearing the denominator is $`1+2(L-1)a+a^2`$. The mean disagreement $`c_i`$ in row $i$ is at most $`1/2-1/(4L)`$. This is a deliberately elementary iid bound. [Mossel and O'Donnell, Proposition 14](https://www.cs.cmu.edu/~odonnell/papers/monotone.pdf#page=15) already give a stronger asymptotic monotone correlation bound at fixed positive correlation. See also the [Fourier and influence treatment](https://www.cs.cmu.edu/~odonnell/papers/Analysis-of-Boolean-Functions-by-Ryan-ODonnell.pdf).

## Exact balance and simultaneous distances

Uniformly permute a population of $N$ pairs with $`4N/q`$ copies **each** of $`10,01`$ and $`N/2-4N/q`$ copies **each** of $`00,11`$. This gives exact balance and the stated input distance. The population proportions are precisely the independent-coordinate model's single-pair law.

In a fixed map let $`H_i`$ be the new disagreement indicator in row $i$, $`Z_F=N^{-1}\sum_i H_i`$ and $`c_F=N^{-1}\sum_i c_i`$. Center each indicator at **its own original iid mean**. Expand the square of the average.

* At most $`NL^2`$ ordered row pairs with a shared input can contribute up to one each. Each of the first row's at most $L$ positions occurs in at most $L$ rows.
* Two rows with disjoint supports have zero expected centered product in the independent model. For their at most $2L$ distinct inputs, couple sampling without replacement to sampling independent population indices. Keep the sample if all indices are distinct, and on a collision resample without replacement. The collision probability is at most $`2L^2/N`$. Since the centered product lies in $`[-1,1]`$, the absolute change in its expectation is at most $`4L^2/N`$. A repeated **value** is harmless. The coupling counts repeated population indices.

It follows that

```math
 \mathbb E (Z_F-c_F)^2\le5L^2/N,\qquad
 \mathbb E\sum_F (Z_F-c_F)^2\le 5JL^2/N\lt 1/(16L^2).
 \qquad (4)
```

Choose one permutation with the sum at most its expectation. Every deviation is strictly below $`1/(4L)`$ in absolute value. This proves (2) simultaneously. The same proof works with distance $`4/q`$ for $`q\ge16`$, halving the two off-diagonal counts.

## What is ambiguous

For a map at distance $`h/N`$ keep the common bits. At each differing row report four copies from either side, costing $`4h\lt 2N`$ out of $8N$ against each. For a single report split the differing positions as evenly as possible, costing at most $`\lceil h/2\rceil\le N/4`$ since $`4\mid N`$. This defeats **any** deterministic reconstruction given only these reports and maps. A Boolean answer within $`1/q`$ of both would violate the triangle inequality. Even a real vector with mean absolute error at most $`3/q`$ against both is impossible.

In the formal grid experiment take the two underlying fraction profiles to be these binary vectors. Every column is the corresponding vector, including the last one. The same common replies can be used at every column. The estimate obstruction therefore survives joint processing of the grid. Even allowing different lists at different columns works if (1) holds for their union, as it does after multiplying the stated family bound by $`q^6`$. This is a finite comparison of abstract inputs. No two literal sources, single uniform erroneous procedure, or indistinguishability of source descriptions have been constructed. The [easy schedules](transfer.md#consequences-and-controls) exemplify information outside this experiment.

**Above a quarter without monotonicity.** Use the same population and exposure bounds. For arbitrary Boolean rows all terms in the first sum in (3) remain nonnegative. Thus $`c_F\le1/2`$. If $`JL^2/N=o(1)`$, (4) gives one balanced pair with all distances at most $`1/2+o(1)`$. The halfway reports then suffice for every fixed error fraction strictly above a quarter, absorbing single-report rounding. The strict finite margin at a quarter used the monotone estimate. Both arguments need control of how many rows read each position and how many maps are compared.

## Checks

[Limit.lean](Limit.lean) checks Cauchy–Schwarz and the row margin from the Fourier hypotheses, the simultaneous strict deviation calculation, the repeated midpoint budget and the incompatibility of the two error bounds. The Fourier interpretation, counting, coupling and choice by averaging are hand arguments.

[limit.py](limit.py) checked all 197 monotone functions on one through four inputs and 591 direct noise comparisons. The initial test encoded output signs opposite to the input convention and failed the singleton identity. The recorded version uses $`1-2t`$ on both sides. It enumerated all 1,120 ordered balanced pairs at distance $`1/4`$ on eight positions, with 29 maps, 1,096 disjoint and 760 overlapping ordered row pairs. At this small size (1) fails and some moment bounds are vacuous. A separate example with $`N=2^{20}`$, $`q=64`$ and 20 maps satisfying (1), including repeated offsets, gives maximum midpoint error $`1/16`$. This example only tests the mechanics. Its particular maps have much weaker separation than the growing family.
