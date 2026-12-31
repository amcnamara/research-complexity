# Three finite ingredients for mandatory coefficients

These are the inputs to [the construction](forced.md). In all three, constants may be large but do not depend on the matrix side $u$. The first concerns incidence over the reals and modulo two, the second exact integer representations, the third arbitrary real cancellations. We give the details because generic random lists would not be enough.

## A sparse incidence matrix with two distance properties

Fix $`d=1024`$. For large $n$ divisible by three there are $d$ partitions of $`[n]`$ into triples with the following properties. Take one column per triple in each partition. Thus the incidence matrix $H$ has $n$ rows, $`m=dn/3`$ columns, three ones per column and one per group per row.

1. Every sum of at least two distinct rows over the binary field has weight greater than $d$. In particular the rows are independent and the only binary row-space vectors of weight $d$ are the rows.
2. Some absolute $`\gamma\gt0`$ works so that every set of $`1\le k\le\gamma n`$ columns meets more than $`7k/4`$ rows.

Choose independent uniform partitions. For a fixed subset of $s$ rows, a triple containing two or three chosen rows costs two in the parity weight compared with the incidence count. Thus a parity weight at most $d$ requires $`l=d(s-1)/2`$ disjoint pairs of rows within triples, counting disjointness separately in each partition. For $`2\le s\le n/128`$, the probability is at most

```math
 \binom{d\binom{s}{2}}l (3/n)^l\le (6es/n)^{ds/4}.
```

Indeed for prescribed disjoint pairs expose the locations one pair at a time in slots partitioned into triples. The second location has at most two choices out of at least $`n-s`$. Multiplication by $`(en/s)^s`$ and summation give $`o(1)`$, for instance splitting at $`\sqrt n`$.

For $`s\ge n/128`$, a bad sum requires at least $`d/2`$ partitions of weight at most two. In a single partition sample each slot independently with probability $`x=s/n`$ and condition on exactly $s$ choices. This costs a factor at most $`n+1`$ since $s$ is a mode. Before conditioning the weight is binomial with mean at least $`s/4`$, since $`(1-(1-2x)^3)/2\ge3x/4`$. For large $n$ the probability of weight at most two is at most $`e^{-s/32}`$ by the binomial lower tail at half the mean. Hence the union bound at size $s$ is at most

```math
 (128e)^s 2^d (n+1)^{d/2}e^{-ds/64}.
```

This sums to $`o(1)`$ as $`d/64=16`$. For property 2 put $`l=\lfloor7k/4\rfloor`$. In each partition, the slots of a fixed collection of triples sample distinct rows without replacement. The probability bound for any failure at size $k$ is

```math
 \binom mk\binom nl (l/n)^{3k} \le [C_d(k/n)^{1/4}]^k .
```

Choose $`\gamma`$ sufficiently small and again split the sum at $`\sqrt n`$. This proves simultaneous existence.

**Robustness over the reals.** For $`U\subseteq[n]`$ with $`|U|\le\delta n`$, $`8\delta\lt\gamma`$, put $`Y=[n]\setminus U`$. There is a single set $E$ of at most $`4\delta n`$ columns containing the support of **every** real vector $c$ with $`H_Y c=0`$ and at most $`\gamma n`$ nonzeros. Indeed there is no row in $Y$ meeting that support exactly once. This property persists under unions. A union of size $`k\le\gamma n`$ therefore meets at most $`3k/2+\delta n`$ rows in total. By property 2 it has size at most $`4\delta n`$. Add one support at a time. The next union is always small enough to apply the same argument.

## Constant many carry positions

Fix $`0\lt\nu\le1`$ and set $`B=\lceil u^\nu\rceil`$, $`K=u^4`$. For any fixed failure allowance $`\delta'\gt0`$ there is a constant $k$ so that with probability at least $`1-\delta'`$ independent uniforms $`a_1,\ldots,a_k`$ in $`[0,K-1]\cap\mathbb Z`$ represent **all** integers of magnitude at most $K$ as $`\sum e_i a_i`$, with integer $`|e_i|\lt B`$.

This is SPAN's [carry argument](../slq-span/relative.md#a-constant-number-of-carry-anchors) at `fc17e630007d3b02b2ddd15f354a90dc2cc1dda2` with the exponent of the moment adjusted to the smaller range. For completeness let

```math
 F(\theta)=\left|B^{-1}\sum_{j=0}^{B-1}e^{2\pi\mathrm{i}j\theta}\right|^2,\qquad
 f(\theta)=\mathbb E_a F(a\theta)
```

on the unit circle. For fixed integer $`r\gt 4/\nu+2`$, with $`r\ge6`$,

```math
 \int f^r\le C_r/(BK),\qquad
 \sup_{\|\theta\|\ge1/(8K)} f(\theta)\le7/8 .                         \qquad (5)
```

Here $`\|\cdot\|`$ is distance to the nearest integer. Expanding the square and summing the progression in $a$ gives

```math
 f(\theta)\le1/B+(2/B)\sum_{j=1}^{B-1}\min(1,1/(2K\|j\theta\|))
```

with value one in the minimum at a pole. If $`f\ge\alpha\ge16/B`$, at least $`B\alpha/4`$ indices have $`\|j\theta\|\le4/(K\alpha)`$. Otherwise each remaining term is at most $`\alpha/8`$ and the bound is less than $`\alpha`$. Two good indices differ by some $`l\le8/\alpha`$. Thus $`|\theta-b/l|\le8/(l K\alpha)`$ for some integer $b$. For every good $j$ we have $`\|jb/l\|\le4/(K\alpha)+8B/(lK\alpha)\lt1/l`$ for large $u$, so it is zero. Also $`j|\theta-b/l|\lt1/2`$. The largest good index gives $`|\theta-b/l|\le16/(BK\alpha^2)`$. There are $`O(\alpha^{-2})`$ possible rationals. Integrating the resulting level-set estimate $`O(1/(BK\alpha^4))`$ against $`r\alpha^{r-1}`$, and using $`(16/B)^r=O(1/(BK))`$ for the low levels, proves the first bound.

For the second, if $`\|\theta\|\ge1/(8K)`$ choose $`1\le j\le K/2`$ with $`\|j\theta\|\ge1/32`$ by taking one or rounding $`1/(32\|\theta\|)`$ up. Among two grid values at distance $j$, one has phase at distance at least $`1/64`$ from an integer. Counting pairs gives at least a quarter of all values, on which $`F\le(32/B)^2\le1/2`$ eventually. This proves (5).

Given the anchors, take each $`e_i`$ as an independent difference of two uniforms on $`\{0,\ldots,B-1\}`$. The probability of sum $t$ is the integral of $`\cos(2\pi t\theta)\prod_i F(a_i\theta)`$ by orthogonality. For $`|t|\le K`$ it is nonnegative on $`\|\theta\|\le1/(8K)`$ and the part within $`1/(100kBK)`$ contributes at least $`c/(kBK)`$, since the factors there are $`1-O(1/k^2)`$. Outside the larger interval the expected integral of the product is at most $`C_r(7/8)^{k-r}/(BK)`$. Take $k$ sufficiently large and apply Markov to this one error bound for all $t$.

## Repeating the cost without adding response directions

Let $`u\le N\le u^2`$, and let a family have at most $`u^3`$ options. There are $N$ fixed maps to two bins such that for any real coefficients with nonzero sum and with $`2\le l\le c_* N`$ nonzeros, **both** bin sums are nonzero for at least $`c_* N`$ maps. Here $`c_*\gt0`$ is an absolute constant. A single option uses exactly one bin per map. This is a statement about all real coefficients at once.

Use independent fair bits for every option and map. For any fixed vector with $l$ nonzeros, a map failing to use both bins has probability at most

```math
 p_l=\min(3/4,\; 4/\sqrt l).
```

Indeed the first bin sum must be zero or the total. Conditioning on all but two nonzero coefficients, the four subset sums include at least three distinct values. For the second estimate complement the choices of negative coefficients to make all weights positive up to translation. Subsets giving any fixed sum form an antichain. Counting maximal chains bounds their number by $`\binom l{\lfloor l/2\rfloor}\le 2^{l+1}/\sqrt l`$.

To handle the continuum, fix the support. Each failed map supplies one row of bits or its complement annihilating the coefficient vector. A basis of these rows uses at most $`l-1`$ maps. Fix their indices, their choices of complements, and expose them. If possible choose a fixed vector in their common kernel with all $l$ entries nonzero and nonzero total. If they spanned the failed rows this vector too fails on those maps. All unexposed maps are independent before testing that condition. Thus the probability that **some** vector has fewer than $`c_* N`$ successes is bounded at this size by

```math
 (u^3)^l (l+1)(2N)^l
 \left(\sum_{j\le c_* N}\binom Nj\right) p_l^{N-l-c_* N}.             \qquad (6)
```

The sum pays for the possible successes outside the basis. For $`2\le l\le\sqrt N`$ the first factors have logarithm $`o(N)`$ and the binomial sum has logarithm at most $`c_*N\log(e/c_*)+O(\log N)`$. Take $`c_*`$ small. For $`\sqrt N\lt l\le c_* N`$ use $`p_l\le 4N^{-1/4}`$, and the support and basis factors cost at most $`6c_*N\log N+O(\log N)`$. For example $`c_*=10^{-4}`$ works in both ranges for large $u$. Summing proves the claim. The application will store the two bin readings separately and force their coefficients to be exactly these sums.
