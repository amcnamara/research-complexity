# A small output alphabet at uniform error one third

In [model (1)](elimination.md) one can use **nonnegative** coefficients, $`O(n^5\log\log n)`$ support, $`O(n^3)`$ absolute mass, $`O(n^6)`$ charged gates and

```math
g\le \log_2\log_2\log_2 n+O(1) \qquad (5)
```

Boolean outputs. The upper bound on mass is optimal up to a constant by the private inputs. Only the preprocessing, with its choice of a single scale for all terms, uses the graph promise. The construction is deterministic nonuniform. Sampling below proves existence of the static list and DAG for each $n$.

## Start with an unnormalized sum

Use the **unthinned** probes from [the earlier reciprocal-loss construction, (10)–(11)](https://github.com/amcnamara/research-complexity/blob/4285daa839b75a816df7bb203cc578007ad0137e/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-failures/weights.md). In one table row include every winning star and one test for each oriented triangle. For each triangle independently choose a uniform cyclic rotation $`u\to v\to w\to u`$, require the three edges and run two fresh probes of $v$ and one of $u$. A probe of $v$ takes a uniform permutation of the labels and requires that $v$ beat every label preceding it. It passes with probability $`1/(d_v+1)`$ where $`d_v`$ counts losses. All tests after fixing the row are raw conjunctions.

Let $b$ count winners, $`H_n`$ be the harmonic sum, $`N_v`$ the vertices beating $v$ and $`c(v,u)`$ the number of paths $`v\to w\to u`$. The expected count per row on any fixed input obeys

```math
\mu=b+\frac13\sum_v\frac{1}{(d_v+1)^2}
                \sum_{u\in N_v}\frac{c(v,u)}{d_u+1},
\qquad
\frac1{216}\le\mu\le 1+\frac23 H_n. \qquad (6)
```

For clarity, the inner sum $`S_v`$ is at most $`d_v`$. If sorted by losses, $`d_i\ge(i-1)/2`$ by counting losses among the first $i$ labels. This proves the upper bound. For the lower bound assume no winner. At position $i$, for $`d=d_i`$ let $`e_u`$ count losses of $u$ inside $`N_v`$. Then $`c(v,u)=d_u-e_u`$. At most $`i-1`$ members have $`d_u\lt d`$. On the rest sum $`1-(e_u+1)/(d_u+1)`$, obtaining

```math
S_v\ge d-(i-1)-\frac{\binom d2+d}{d+1}=d/2-(i-1).
```

At the first $j$ with $`d_j\le4j`$, if $`j=1`$ the first term before the factor $`1/3`$ is at least $`1/20`$ since $`1\le d_1\le4`$. Otherwise every $`i\lt j`$ has $`4i\lt d_i\le4j`$, giving $`S_v/(d_i+1)^2\ge 1/(8(4j+1))`$. The first $`j-1`$ terms sum to at least $`1/72`$.

## Fix one table for all tournaments

Take $`D=1728(n^2+1)`$ independent rows. On each fixed input the total $Z$ is a sum of independent indicators including constants, with mean $`z=D\mu`$. Independence holds even for overlapping labels because every permutation and rotation for different tests is sampled independently. The inequalities $`\mathbb E 2^{-Z}\le\exp(-z/2)`$ and $`\mathbb E 2^Z\le\exp(z)`$ follow by multiplying the individual expectations and using $`1+t\le\exp(t)`$. Thus

```math
\Pr[Z\lt z/2\ \text{or}\ Z\gt 2z]\le
\exp(-(1-\ln 2)z/2)+\exp(-(2\ln 2-1)z)\le 2\exp(-z/8).
```

Now $`z/8\ge n^2+1`$. A union bound over $`2^{\binom n2}`$ inputs leaves a single table with $`z/2\le Z\le 2z`$ everywhere. Fix it before seeing the input. No sampling or real arithmetic occurs at evaluation time.

## The only exposed information is a scale

Let $`a=D/432`$, $`A_j=a2^j`$ and $`J=\lfloor\log_2(864(1+2H_n/3))\rfloor`$. We have $`a\le Z\le 2D(1+2H_n/3)`$. Output the binary encoding of the largest $`j\in\{0,\ldots,J\}`$ with $`A_j\le Z`$, using $`\lceil\log_2(J+1)\rceil`$ bits. This gives (5).

For each scale and each original conjunction, take that conjunction together with its scale code, with coefficient $`2/(3A_j)`$. On the graph the sum is

```math
\frac{2Z}{3A_j}\in[2/3,4/3). \qquad (7)
```

For $`Q=n+2\binom n3`$ possible violations, there are at most $`DQ(J+1)`$ columns. Total absolute mass over **all** scales is less than $`4DQ/(3a)=576Q`$. Coefficients are rationals with $`O(\log n)`$ bits before merging. The same holds after merging by using the common denominator $`3a2^J`$.

Each of the $`DQ`$ conjunctions needs $`O(n)`$ binary gates and complemented inputs. Computing their count by binary addition and comparing it to the hardwired thresholds takes $`O((DQ+J+1)\log(DQ+1))`$ gates, using ordinary constant-size full adders per bit. A suffix test and ORs encode the answer within this budget. Even paying for every probe and processing each gate once gives $`O(n^6)`$ total size. All other internal results remain hidden. In particular no column tests the count itself.

This uses a sum of many correct witness terms. The event that precisely one raw flag fires on a random trial plays no role. Changing the error to any fixed $`0\lt \epsilon\lt 1`$ only changes constants. Replace the ratio two between adjacent levels by a fixed rational $r$ strictly between one and $`(1+\epsilon)/(1-\epsilon)`$, and the numerator $`2/3`$ in the scale factor by a rational in $`[1-\epsilon,(1+\epsilon)/r]`$. Compare integers after clearing denominators. At zero error this interval argument disappears.
