# A limit of the moment argument at cubic size

Keep the [parameters of the union estimate](union.md#setting), take $`B=n^3`$ and write $h$ for the number of hits. We first allow arbitrary laws on the set of hit branches. There are two laws $`P_+,P_-`$ with

```math
P_+(h>0)\le4/19,\qquad P_-(h>0)=1
```

that agree on **every** specified intersection through order $n$. Their discrepancy on any higher intersection is at most $`(16/n)^{n+1}`$. This is much smaller than the available bias bound. We will even realize the phenomenon with actual affine tests on two auxiliary input laws close on every parity. Neither law has the required uniform reference geometry.

## Construction

Rescale the squares in [Špalek, A Dual Polynomial for OR, Section 3](https://arxiv.org/pdf/0803.4516#page=3) and use interpolation weights. Put $`J=\{0,1\}\cup\{16i^2:1\le i\le n\}`$ and

```math
w_x=\frac{\prod_{y\in J\setminus\{0\}}(-y)}
           {\prod_{y\in J\setminus\{x\}}(x-y)} .
```

We have $`w_0=1`$, $`w_1\lt0`$ and $`\sum_{x\in J}w_x q(x)=0`$ for every polynomial of degree at most $n$, by the leading coefficient of its interpolation in degree at most $`n+1`$. At $`x=16i^2`$,

```math
|w_x|=\frac{2(n!)^2}{(n-i)!(n+i)!(16i^2-1)}
\le \frac{2}{15i^2}.
```

Indeed the product of $`|i^2-j^2|`$ for $`1\le j\le n`$ other than $i$ equals $`(n-i)!(n+i)!/(2i^2)`$ by factoring the differences. Each sign part has the same total magnitude $Z$ by the constant polynomial, with $`1\le Z\le1+4/15`$ since $`\sum_{i=1}^n i^{-2}\le2`$. Under $`P_\pm`$ choose $h$ from the corresponding normalized sign part, then choose a uniform $h$-subset of the $B$ labels. This gives the asserted union probabilities.

With $`(x)_j=x(x-1)\cdots(x-j+1)`$, the probability of hitting $j$ specified distinct branches is $`\mathbb E[(h)_j]/(B)_j`$. This proves agreement through order $n$. Beyond that each probability is at most $`(16n^2/B)^j`$, which proves the discrepancy bound. Repetitions do not matter. This also bounds the differences of **all** powers of $`h/B`$ by averaging.

Consequently any polynomial in branch indicators that approximates the union everywhere to error at most $`1/6`$ must have coefficient absolute sum at least

```math
(15/19-1/3)(n/16)^{n+1}.
```

Take its two expectations and subtract. The same conclusion holds for polynomials in $`h/B`$, since each power expands with nonnegative coefficients summing to one. Thus changing the approximating polynomial alone cannot make the absolute coefficient estimate with $`\delta`$ work at cubic size.

## Even relative parity discrepancy can be tiny

Use $B$ blocks of $`p=\log_2 n`$ binary coordinates each. Given the chosen hit set, put zero in the hit blocks and independent uniform **nonzero** vectors elsewhere. The branches are the affine events that their respective blocks equal zero. These laws can also be embedded on independent binary coordinates of $`V_t`$, with remaining coordinates independent uniform. There is room since $`m\ge2H`$.

For a parity nonzero on $s$ blocks the conditional sign mean is a product of $s$ factors equal to one on hits and $`-1/(n-1)`$ on misses. At $`s\le n`$ it has equal expectation by the matching intersection probabilities. At $`s>n`$ bound the absolute product by replacing each factor by the hit indicator plus $`1/(n-1)`$. Expanding with positive coefficients gives an expectation at most $`(16/n+1/(n-1))^s`$ under either law. Thus every parity, and by averaging every affine test, has discrepancy at most $`2(18/n)^{n+1}`$ between the two laws. The union still separates them. In particular a universal approximation to this Boolean function by signed parities within $`1/6`$ everywhere would require absolute coefficient sum at least $`(15/19-1/3)(n/18)^{n+1}/2`$.

This controls what follows from a **difference** of biases in the absence of other information. Individual bias relative to uniform is a different condition. For example the individual block hit probability is at most $`16/n`$, but the expected count under either law is only $`O(\sqrt n)`$ as also follows from the binomial ratios below. A uniform binary block hits with probability $`1/n`$.

## A rank inconsistency already at order four

For actual affine branches under uniform $Q$, the common solution of equations of binary rank $r$ on $`V_t`$ has probability zero if inconsistent and otherwise $`2^{-r}`$. Each nonzero conditional ratio obtained by appending a branch is itself an inverse power of two. Neither abstract law can be that reference, even allowing different equations.

For $`j=2,3,4`$ let $`u_j`$ be the common probability of any specified $j$ hits. If $T$ is a centered binomial variable with $`2n`$ fair trials then

```math
u_j=\frac{2^{2n}}{2 Z\binom{2n}n}\frac{b_j}{(B)_j},
\qquad
b_j=\mathbb E\left[16T^2\prod_{a=2}^{j-1}(16T^2-a)\right].
```

To see this, sum the absolute weights times $`(x)_j`$ and divide by $`2Z`$ since the sign parts match. The nodes zero and one vanish, the factor $`x-1`$ cancels the denominator and the factor two accounts for the two binomial tails. For the first moment, the same absolute weights times $x$ are bounded by a constant times $`\binom{2n}{n+i}/\binom{2n}n`$ on the square nodes, giving the preceding $`O(\sqrt n)`$ estimate by the central binomial bound.

Expanding the even moments of half a sum of $`2n`$ independent fair signs gives $`\mathbb E T^2=n/2`$, $`\mathbb E T^4=(3n^2-n)/4`$ and $`\mathbb E T^6=(15n^3-15n^2+4n)/8`$. Hence

```math
b_2=8n,\quad b_3=192n^2-80n,\quad b_4=7680n^3-8640n^2+2416n.
```

It follows that

```math
1\lt \frac{u_4u_2}{u_3^2}
=\frac{B-2}{B-3}\frac{b_4b_2}{b_3^2}\lt2 .
```

Indeed the ratio is between $`(5/3)(1-9/(8n))`$ and $`(5/3)(1-5/(12n))^{-2}(B-2)/(B-3)`$ for $`n\ge64`$. A ratio of these nonzero rank probabilities would have to be an integral power of two. The discrepancy in this test is bounded away from the allowed values even as $n$ grows. Each $`u_j`$ here is inverse polynomial, so exponentially small perturbations do not repair it.

This rules out the proposed moment witness as a realization with the uniform reference. It does not exclude another witness exploiting asymmetric ranks. It also gives no schedule law covering the transformed donors. The input laws in the example have no such support requirement.
