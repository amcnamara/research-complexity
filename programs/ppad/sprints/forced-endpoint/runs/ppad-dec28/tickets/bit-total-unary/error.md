# Fixed-error stress test on the same block faces

The [exact prices](blocks.md) use pointwise equality. Here keep the same $`r,d\ge2`$ and allow any fixed $`0\lt\eta\lt1/2`$ pointwise absolute error on the entire face. Use an arbitrary real sum of literal products, with unbounded coefficient precision. Let $`L_\eta`$ denote minimum absolute mass and $`T_\eta`$ minimum support, optimized separately. For both paid and free offsets,

```math
 \log_2(1+L_\eta)=\Theta_\eta(d\sqrt r),\qquad
 \log_2(1+T_\eta)=\Theta_\eta(d\sqrt r).
```

Thus in the [polynomial-width regime](blocks.md#growth) even the approximate literal prices have logarithms of order $`(\log s)^{3/2}/\sqrt{\log\log s}`$. The parameter $s$ still measures **exact** parity support. The affine prices remain bounded by one.

## How much of a block can a term see?

Average uniformly over independent block words conditional on their parities $`y_1,\ldots,y_r`$. If a term specifies $`j\lt d`$ bits of a block then its conditional mean there is $`2^{-j}`$ for either parity. If it specifies the whole block then its mean there is $`2^{1-d}`$ times one parity literal. Consequently, a product fully specifying $k$ blocks has conditional mean a polynomial of degree at most $k$ in the parities, bounded by $`2^{-(d-1)k}`$.

Next average over parity strings with exactly $z$ failed blocks. The target becomes $`[z=0]`$. Each averaged product is a polynomial of degree at most $k$ in $z$. Indeed the probability of matching $a$ prescribed failures and $b$ prescribed successes is

```math
 \frac{(z)_a(r-z)_b}{(r)_{a+b}},
 \qquad (x)_j=x(x-1)\cdots(x-j+1).
```

The case $`j=0`$ has value one. Both averages preserve pointwise error. The same argument works for a product of parity equations with either required right-hand side.

## A short interpolation test

Use a rescaled square-node test in the spirit of [Špalek, v1, Definition 3 and Lemmas 4–5](https://arxiv.org/pdf/0803.4516v1#page=3). Choose an integer $`D\ge4`$ large enough that $`C=2+12/D`$ satisfies $`C\eta\lt1`$. Take $`t=\lfloor\sqrt{r/D}\rfloor`$ and $`A=\{1\}\cup\{Di^2:1\le i\le t\}`$. On functions of the number of failures use

```math
 \Lambda(g)=g(0)-\sum_{a\in A}\lambda_a g(a),\qquad
 \lambda_a=\prod_{b\in A\setminus\{a\}}\frac{b}{b-a}.
```

Lagrange interpolation makes this zero on degrees at most $t$. Its coefficient absolute sum is at most $C$. For the first node, $`\sum_{i\ge1}i^{-2}\le2`$ by integral comparison. Thus $`\prod_{i=1}^t(1-1/(Di^2))\ge1-2/D`$, giving $`|\lambda_1|\le1+4/D`$. For the others, factoring each difference of squares yields

```math
 |\lambda_{Di^2}|=
 \frac{1}{Di^2-1}\frac{2(t!)^2}{(t-i)!(t+i)!}
 \le\frac{4}{Di^2}.
```

The formula includes $t=0$ by taking just the first node. The target pairs to one. Any approximant after the two averages pairs to at least $`1-C\eta\gt0`$.

Only products fully specifying at least $`t+1`$ blocks can contribute. Each pairs in absolute value to at most $`C2^{-(d-1)(t+1)}`$. Thus, including when the offset is free,

```math
 L_\eta\ge (1/C-\eta)2^{(d-1)(t+1)}.
```

## Unbounded coefficients and support

Large coefficients can invalidate a mass-to-support inference. Use a separate restriction argument, related to [Liu, v1, Theorem 2.5 and Lemma 3.2](https://arxiv.org/pdf/2608.06256v1#page=6). For each block independently leave a uniform set of $`u=\lceil d/2\rceil`$ positions free and assign the other $`v=d-u`$ bits uniformly. The restricted target is still the conjunction of $r$ parity equations, possibly complemented. The preceding interpolation test now requires **some surviving product** covering all $u$ free positions in at least $`t+1`$ blocks, for every restriction.

Consider one term fixing $j$ bits in a particular block. Give it weight zero there if killed, one if it survives without covering all free bits, and $`B=1+2^v/6`$ if it survives and covers them all. For $j=0$ this weight is one. Otherwise survival has probability at most $`1-v/(2d)\le5/6`$ by testing one specified bit. For $`j\ge u`$, survival with full coverage has probability

```math
 \frac{\binom{j}{u}}{\binom{d}{u}}2^{-(j-u)}\le 2^{-v}.
```

Indeed the expression is nondecreasing up to $j=d$, since the ratio to the preceding value is $`j/(2(j-u))\ge1`$ for $`j\gt u`$. Below $u$ the probability is zero. Hence expected weight per block is at most $`5/6+(B-1)2^{-v}=1`$ when the term mentions the block.

The product weight has expectation at most one by independence. On every restriction the sum of weights of all terms is at least $`B^{t+1}`$ by the required survivor. A free constant cannot serve as this survivor. Therefore $`T_\eta\ge B^{t+1}`$, and $`\log_2 B=\Omega(d)`$ for $`d\ge2`$.

## Simultaneous upper bound

Use the Chebyshev approximation for the disjunction of failures, as in [Nisan and Szegedy, Example 3.11](https://web.vu.lt/mif/s.jukna/boolean/Nisan-Szegedy.pdf#page=11). Write $`z=r-\sum_j p(x_j)`$ and use

```math
 H=\frac{T_k((r+1-2z)/(r-1))}{T_k((r+1)/(r-1))},
 \qquad k=\left\lceil\frac{\sqrt r}{2}\ln(2/\eta)\right\rceil .
```

Here $`T_0=1,T_1(x)=x,T_{j+1}=2xT_j-T_{j-1}`$. For $`1\le z\le r`$ the numerator is bounded by one in absolute value because $`T_k(\cos a)=\cos(ka)`$. The denominator is at least $`1/\eta`$ since $`T_k(\cosh a)=\cosh(ka)`$ and

```math
 \ln\frac{\sqrt r+1}{\sqrt r-1}\ge\frac{2}{\sqrt r},\qquad
 \cosh\left(\ln\frac{\sqrt r+1}{\sqrt r-1}\right)=\frac{r+1}{r-1}.
```

The two polynomial identities follow from the recurrence. At zero failures $H=1$.

The argument of the numerator equals $`-1+2\sum_j p(x_j)/(r-1)`$. Summing odd singleton products within each block gives this argument mass at most $`A_0=1+4\cdot 2^{d-1}`$, with at most $`S_0=1+r2^{d-1}`$ terms. Products of cubes are cubes or zero, so the mass of a product is at most the product of the two masses. The recurrence gives numerator mass at most $`(2A_0+1)^k`$, and the denominator can only reduce this price.

For support, a direct recurrence with $`S_0`$ would still pay a log factor in $r$. Instead sparsify the bounded-mass representation on the finite domain. If its mass is $W$, sample a term with probability proportional to its absolute coefficient and return $W$ times its signed indicator. Its expectation is the represented value. Begin with error $`\eta/2`$. For $M$ independent samples the probability of error more than $`\eta/2`$ at a fixed input is at most $`2\exp(-M\eta^2/(8W^2))`$ by the bounded-variable tail bound. To see the estimate, the log moment generating function of one centered sample has second derivative equal to a variance under exponential reweighting. Its range lies in an interval of length $`2W`$, hence this variance is at most $`W^2`$ by comparing with the midpoint. The value and slope at zero vanish. Integrating twice gives the upper bound $`u^2W^2/2`$ at argument $u$. Apply the exponential Markov bound to both tails with $`|u|=\eta/(2W^2)`$.

Taking $`M=O_\eta((rd+1)W^2)`$ makes the union bound over all $`2^{rd}`$ inputs less than one. Fix one successful sample list. It has at most $M$ terms, absolute mass at most $W$, and no randomness at evaluation. Since $`\log(rd+1)=O(d\sqrt r)`$, this proves both upper bounds.
