# Counting promised prints within a polynomial factor

The adverse list test needs a lower bound on the promised domain accurate on the scale $`m^\epsilon`$ for **every** fixed positive $`\epsilon`$. A loss $o(m)$ in the exponent can overwhelm that scale. Here a bounded number of guard coordinates suffices even after prescribing a nonzero first step.

Use the [fixed print measure](../bit-dense-control/density.md#measure) at `c0a9c8eb85f81d324927fd94c2f9cb32b14ff05e` and [endpoint convention](../../../../../../CONTROL.md) at `304bd44260cd0b5b8b900774e2473831ab061e1c`. The locality is three. Write $`W_k=256k^3-752k^2+500k+2`$ for the number of possible rows and $`A_k=W_k^{2k}`$ for the number of syntactic prints. Write $`B_m^b`$ for the number of promised prints of colour $b$. With binary entropy $`h_2`$, put

```math
\gamma=\max_{0\le x\le1}\big[h_2(x)+\log_2(1+(1-x)^3)-1\big].
```

**Claim.** For each colour, even if the lower count uses only graphs having just the edge out of zero,

```math
B_m^b=A_m4^{-m}2^{\gamma m+O(\log m)}. \qquad (1)
```

The [source count](../bit-dense-control/density.md#counting-the-first-and-second-steps) already gives the upper bound. The earlier [constant guard proof for a loop](../bit-free-names/copies.md#a-bounded-number-of-guards-suffices-for-a-planted-loop) at `88a47fda3ae5ff96bc0cbdfdeb6c65e1e5aced39` prescribes only one zero of each map. A nonzero step prescribes two zeros of the predecessor, changing the law of the second application. We estimate that law below.

## A diagonal sum with a random bias

Fix an entropy maximizer $`\tau`$ in the preceding formula. It lies in $`(0,1/2)`$ since the value at $1/4$ is positive, the value at zero is zero and the derivative is negative from $1/2$ to $1$ in the interior. Let $q$ be the nearest integer to $`\tau k`$. Fix any word $v$ of weight $q$, for large $k$. Draw a uniform syntactic base of dimension $k$ conditioned on

```math
S(0)=v,\qquad P(0)=P(v)=0 .
```

Write $`a_j=W_{k-j}/W_k`$. For a potential tail $u$ of weight $i$, the bits of $`D=S(u)\oplus v`$ are independent with bias $`p_i=(1-a_i)/2`$. A row avoids the support with probability $`a_i`$, and otherwise reads a fresh bit. Given $D$, write $`r=|v\oplus D|`$ and $`l=|D|`$. The entries of $`P(v\oplus D)`$ are independent with common bias

```math
R=\frac{1+a_q-a_r-a_l}{2(1+a_q)}\in[0,1/2]. \qquad (2)
```

Indeed for each printed row the probability of obtaining the prescribed two zeros and a one at the third address before conditioning is $`(1+a_q-a_r-a_l)/8`$. Check the three pairwise address coincidences, including when all three coincide. The two zeros alone have probability $`(1+a_q)/4`$. This is the three-address calculation of [the source count](../bit-dense-control/density.md#counting-the-first-and-second-steps).

The law of $D$ depends only on $i$. Each mutual tail satisfies $P(S(u))=u$. Summing over all words of each weight gives the expected number of mutual tails, including loops and the planted tail,

```math
\sum_{i=0}^k \mathbb E_D\left[{k\choose i}R^i(1-R)^{k-i}\right]. \qquad (3)
```

There is no independence assumption across potential tails.

## How far the bias moves

Put $`x=i/k`$, $`a=1-\tau`$, $`c=1-2\tau`$ and define

```math
b(x)=\frac{1-(1-x)^3}{2},\qquad
f(x)=\frac{1+a^3-(1-b(x))^3-(a-cb(x))^3}{2(1+a^3)} .
```

For $`d(u,w)=u^2+uw+w^2`$, the following continuous ratio satisfies $`f(x)=x g(x)`$ even at zero.

```math
g(x)=\frac{3-3x+x^2}{2}
\frac{d(1,1-b(x))+c\,d(a,a-cb(x))}{2(1+a^3)}.
```

On $[0,1]$ the first factor is positive and decreases by at least $`(y-x)/2`$ from $x$ to $`y\ge x`$. The second is nonincreasing and at least $1/4$, since $`0\le b(x)\le1/2`$ and the arguments of $d$ stay nonnegative. Thus $`g(x)-g(y)\ge(y-x)/8`$. Also $`g(0)\ge9/8`$ and $`g(1)\le1/2`$. There is exactly one $`\alpha\in(0,1)`$ with $`g(\alpha)=1`$. In particular,

```math
|f(x)-x|\ge x |x-\alpha|/8. \qquad (4)
```

[Drift.lean](Drift.lean) checks the factorization, decrease and endpoint bounds over the reals.

The independent counts $U,V$ of ones of $D$ inside and outside the support of $v$ have means $`qp_i,(k-q)p_i`$. Both are at most $`3i/2`$, by a union bound on the at most three sampled names. We have $`r=q-U+V`$ and $`l=U+V`$. Uniformly in $j$, $`a_j=(1-j/k)^3+O(1/k)`$ by the row polynomial. Thus $`p_i=b(x)+O(1/k)`$. At the means, $`1-r/k=a-cb(x)+O(1/k)`$ and $`1-l/k=1-b(x)+O(1/k)`$. Cubing is Lipschitz here and the denominator of (2) stays bounded away from zero. Consequently

```math
|R-f(x)|\le \frac{C}{k}(1+|U-\mathbb E U|+|V-\mathbb E V|).
```

For a binomial $Z$ of mean $`\mu`$ and $`t\gt0`$, the two-sided tail at deviation $t$ is at most $`2\exp(-t^2/(4(\mu+t)))`$. Indeed apply Markov with $`s=t/(2(\mu+t))`$ to both signed exponentials of the centered variable, using $`e^{\pm s}\le1\pm s+s^2`$. Therefore for $`z\gt0`$ and an absolute $`c_0\gt0`$,

```math
\Pr[|R-f(x)|\gt C/k+z]\le 4\exp\left(-c_0 k z^2/(x+z)\right). \qquad (5)
```

## Bounded expectation

The term at zero is one. The other terms in (3) have bounded sum.

* For $`0\lt x\le\alpha/2`$, the decrease bound gives $`f(x)\ge(1+\alpha/16)x`$. Apart from a bounded initial range of $i$, take $`z=\alpha x/64`$ in (5) and absorb $`C/k`$ into $z$. Except with probability $`O(e^{-\Omega(i)})`$, $`R\ge(1+\alpha/32)x`$. Then $i$ is a constant fraction below the binomial mean $kR$, so the point probability is itself $`O(e^{-\Omega(i)})`$ by the same tail bound.
* For $`\alpha/2\le x\le3/4`$, the binomial point probability is at most $`C' k^{-1/2}\exp(-2k(x-R)^2)`$. At bias $x$ use Stirling, then multiply by $`\exp(-kD(x\Vert R))`$ with natural logarithms. The divergence is at least $`2(x-R)^2`$ by its second derivative in $x$, with boundary cases by limits. Write $`w=|x-\alpha|`$. By (4) the gap is at least $`\alpha w/16`$. Take $`z=\alpha w/64`$ in (5) whenever $`z\ge C/k`$. On the good event $`|R-x|\ge\alpha w/32`$. On the exceptional event of probability at most $`4e^{-\Omega(k w^2)}`$ retain the full point prefactor. The resulting expectation is $`O(k^{-1/2})\exp(-\Omega(k w^2))`$, also valid by adjusting the constant for $`w=O(1/k)`$. Summing over distance bands of width $`\sqrt{k}`$ in $i$ costs a constant.
* For $`x\gt3/4`$, use $`R\le1/2`$ and the same divergence estimate with point prefactor at most one to obtain $`e^{-k/8}`$.

## Removing all other edges

Choose an absolute integer $h$ so at least half the conditioned prints have at most $h$ other mutual tails by Markov. Take $k=m-h$. For every other tail choose a set position $j$. Append one guard bit $z$ per test, filling unused slots with repeats or any coordinate tests. Leave the base rows independent of the guards. The guard successor is $`u_j\land\neg z`$ and its predecessor copies its own argument bit. The resulting tail equation is solvable precisely for $`u_j=0`$, uniquely with $z=0$. This removes all the other tails on every component. Zero still goes to $v$ with zero guard bits and is its predecessor. There is exactly one other endpoint, of colour the first bit of $v$.

The old rows can be read back exactly, including unused arguments. Different bases or planted words give different prints. Each prescribed $v$ has conditioning probability $`8^{-k}(1+a_q)^k`$. Among words of weight $q$ the fraction with either specified first bit is bounded below by a positive constant. Hence the count for each colour is at least a constant times

```math
A_k {k\choose q} 8^{-k}(1+a_q)^k
=A_k4^{-k}2^{\gamma k+O(\log k)}.
```

Rounding at the interior maximizer and replacing $`a_q`$ by $`(1-\tau)^3`$ cost $O(1)$ in the exponent, with the remaining logarithmic loss from the binomial estimate. Finally $`\log_2(A_m/A_k)=O(\log m)`$ since $h$ is constant. This proves (1).

[plant.py](plant.py) compares (3) with exact truth-vector counts through dimension three and all map pairs with print multiplicities through dimension two. With $k=2,q=1$ the expectation is $244/189$. Dropping $P(v)=0$ gives $164765/194481$, even below one. The larger numerical sums in the script are illustrations only.
