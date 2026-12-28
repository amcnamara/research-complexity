# Balancing two signed thresholds after seeing the law

**SUPPORT · circuit · candidate hand upper bound.** In [the law-dependent experiment](cover.md) let $`n=\lceil q/2\rceil`$. For every integer $`1\le s\le n`$ and every law there exists a balanced bipartition with one test per part, costing $`O(s)`$ gates **in total**, each with advantage

```math
 \Omega\left(\frac{g\sqrt s}{P}\right). \qquad (1)
```

The constants are uniform for sufficiently large orders. Like the two-literal bound this uses only complementation and the prescribed weight. Both tests can entirely ignore their own positive-only parts.

## Find a path of balanced cuts

Represent each coordinate by the sign $`1-2x_i`$ with sum $g$ on positives. For odd $q$ adjoin one permanent zero **sign**, unchanged under complementation and omitted from any gate computation. Pair the $`2n`$ positions arbitrarily. Orient each pair by an independent fair coin. Take one member of every pair in the first half and the other in the second, according to orientation. Successively swap pairs in order, ending at the opposite division.

Fix a positive word. Let $`Z_i`$ be half the difference of the two signs in pair $i$ in their initial order. They are independent, mean zero and bounded in absolute value by one. Put $`S_j=\sum_{i\le j}Z_i`$. At step $j$ the two half sums are

```math
 g/2\ \pm\ (S_n-2S_j).
```

With probability at least $`15/16`$, every $`|S_j|\le4\sqrt n`$. Indeed on the event that step $j$ first crosses this bound, the conditional expectation of $`S_n^2`$ given the prefix is at least $`S_j^2`$. Sum the disjoint events and use $`\mathbb E S_n^2\le n`$. This is the elementary maximal inequality for independent centered increments. Since $`g/2\le\sqrt n`$ eventually, averaging over the law fixes **one path** on which at least $`15/16`$ of positive mass has both half sums bounded in absolute value by $`13\sqrt n`$ at **every** step.

## A common lower bound along the path

Put $`L=\lceil20\sqrt s\rceil`$ and $`f(z)=\max(-L,\min(z,L))`$. For half $A$ write $`F(A)`$ for the expectation of $f$ of the sign sum on a uniform $s$-subset of $A$, also averaging the positive word. For the partner half $B$,

```math
 F(A)+F(B)\ge\frac{15gs}{32n}. \qquad (2)
```

To see this, hold the word fixed and sort the signs of $A$ and the **negated** signs of $B$ separately, in the same increasing order. Denote the resulting arrays by $u$ and $v$. The sum difference is $g$. We have $`u_i\ge v_i`$ throughout. In fact, if the counts of nonzero entries are $`a_0,b_0`$, the excess number of plus signs in $u$ is $`(g+a_0-b_0)/2`$, and the excess number of minus signs in $v$ is $`(g-a_0+b_0)/2`$. Both are nonnegative since $`|a_0-b_0|\le1`$.

Sample the same uniform $s$ indices for both arrays. Oddness of $f$ expresses the desired sum as an expected difference. It is nonnegative word by word. On a word good for this path, **conditional on including any specified index**, each sampled sum has absolute mean at most

```math
 1+\frac{s-1}{n-1}(13\sqrt n+1)\le15\sqrt s
```

and variance at most $s$. Indeed the remaining draws without replacement each have variance at most one and their pairwise covariance is nonpositive, by the zero variance of the full population sum in a random order. By Chebyshev and a union bound both sums lie in the linear interval with conditional probability at least $`1-2/25\ge1/2`$. On that event the clipped difference equals the sum of the sampled gaps $`u_i-v_i`$. Thus each nonnegative gap contributes in expectation at least $`s/(2n)`$ times its value. Summing and retaining the good mass gives (2). The sorted matching in this proof may depend on the word because both sampled marginals are uniform. No test receives this matching.

## Extract the two tests

A swap changes $`F(A)`$ by at most $`2s/n`$ by coupling the same sampled pair indices and using the Lipschitz bound one. The same holds for $`F(B)`$. The difference starts and ends at opposite values. Some step therefore has absolute difference at most $`2s/n`$, by choosing the nearer endpoint of a crossing. Together with (2) this gives both expectations at least $`(15g/64-1)s/n=\Omega(gs/n)`$ eventually.

For integer $z$ use the identity

```math
 f(z)=\sum_{j=1}^L\left({\bf1}_{z\ge j}-{\bf1}_{-z\ge j}\right).
```

In each half some **fixed** sampled subset and threshold have paired advantage at least that half's expectation divided by $L$. Use the test on $A$ for the block $B$ and vice versa. Remove the optional zero sign to obtain the balanced partition on the original positions. A threshold of this kind just counts the zeros on the specified positions. All sampling, orientation and averaging were design choices made before the input.

Pay for each input complement, then keep both rails for every bit of a binary sum. Pad the number of leaves to the next power of two with constant zeros. At level $j$ there are $`O(s/2^j)`$ additions of $j$-bit integers. A ripple adder takes $`O(j)`$ gates by implementing each fixed full-adder truth table and its complementary outputs by AND and OR on the two rails. A comparison with the fixed threshold costs $`O(\lg(s+1))`$ more gates. Summing gives $`O(s)`$ for both tests including their NOTs. Thus (1) holds without a logarithmic loss.
