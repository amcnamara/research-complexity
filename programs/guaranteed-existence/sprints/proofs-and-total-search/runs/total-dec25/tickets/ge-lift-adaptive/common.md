# A single law beating the uniform upper comparison

LIFT · candidate theorem · [notation and quantifiers](comparison.md)

For the unrestricted adaptive value, the same law works against all the scores in the following bound.

```math
 \limsup_{n\to\infty} b_n^2 A_n
 \le \frac{0.222}{4\sqrt{1+2(0.1884)}}
 \lt 0.047300\lt\frac{21}{442}. \qquad (19)
```

The fixed coefficient is $`7/150`$, about $0.046667$. Thus (19) leaves a gap. It rules out transferring the sharp uniform-control comparison to the full ball. This is an upper bound on the best adaptive certificate. An actual list of this size is not asserted.

## Construction of the law

Use cell order $`++,+-,-+,--`$ and measure each word height in units of $`h=H/m`$. A word in either of the first two cells has an even negative count $k$ in its first block. Set $`x=(n-2k)/\sqrt n`$. Write $E$ for the binomial count average conditional on even parity, with probability $`2^{1-n}\binom nk`$. Put $`W=\{|x|\le\log n\}`$. Choose the constants

```math
 c=0.222,\qquad \theta=0.1884,\qquad \lambda=0.0184,\qquad
 \sigma=(1+2\theta)^{-1/2},\qquad
 \beta=c\sigma,\qquad g(x)=0.9999\,e^{-\lambda x^2}.
```

Here and below decimal constants are exact rationals. For $`s=\lfloor n/2\rfloor`$ take an integer $r$ of parity $`s\bmod 2`$ nearest to $`n(1-\sqrt{1-\sigma^2})/2`$, choosing the smaller in a tie. The construction is for all sufficiently large $n$.

Choose a uniform shift of the first block with exactly $r$ negative signs. A word with first count $k$ lands in the central layer with probability $`P_k`$. Define

```math
 P_k=\frac{\binom r{(k+r-s)/2}\binom{n-r}{(k-r+s)/2}}{\binom nk},
 \qquad p_k=\frac{\beta P_k}{2b_n},\qquad g_k=g(x).
 \qquad (20)
```

Indeed one may equivalently fix the shift and sample the word uniformly at count $k$. Use zero for out-of-range choices. On $W$,

```math
 p_k=(1+o(1))p(x),\qquad p(x)=c e^{-\theta x^2} \qquad (21)
```

uniformly. To verify this, for $`a=\Theta(n)`$, $`u=O(\sqrt n\log n)`$ and integral $`a/2+u`$, Stirling gives

```math
 2^{-a}\binom a{a/2+u}
 =(1+o(1))\sqrt{\frac2{\pi a}}\exp(-2u^2/a).
```

The log error is $`O(1/a+u^2/a^2+u^4/a^3)`$. Both numerator displacements in (20) are $`-x\sqrt n/4+O(1)`$. With $`4r(n-r)/n^2=\sigma^2+O(1/n)`$, division gives the prefactor $`2b_n/\sigma`$ and exponent $`-x^2(\sigma^{-2}-1)/2+o(1)`$. This proves (21) for either parity of $n$. In particular $`p_k\le1/4`$ throughout $W$ eventually.

Define $`Q_z/h`$ as follows.

| Cell | Inside $W$ | Outside $W$ |
|---|---|---|
| $C$ | $`a_k`$ | $`4/9`$ |
| $`+-`$ | $`y_k=a_k-4/9-p_k g_k`$ | $0$ |
| $`-+`$ | $`1/3`$ | $`1/3`$ |
| $`--`$ | $`1/9`$ | $`1/9`$ |

The last two cells keep their original probabilities for every word. On $W$ choose the same interpolation fraction from the indicated lower endpoint to one at each count, so that

```math
 \max(g_k,7/9+p_k g_k)\le a_k\le1,\qquad
 E a_k=\frac{16/9+E[\mathbf1_W p_k g_k]}{2}.
 \qquad (22)
```

In the expectation use $`a_k=4/9`$ off $W$. The expectation constraint gives total mass exactly one, and $`y_k\ge1/3`$ on $W$. The law is defined entirely without a score.

### Feasibility and TV

The conditional count variable $x$ converges to a standard normal $Z$. Indeed sample $`n-1`$ independent signs and force the last to achieve even parity. Its contribution is bounded by $`1/\sqrt n`$. Thus $`\Pr(W^c)\to0`$, and bounded continuous profiles in (21)–(22) converge in expectation after restricting to $W$. In particular

```math
 E[\mathbf1_W p_k g_k]\to
 \frac{0.9999 c}{\sqrt{1+2(\theta+\lambda)}}\gt14/75.
 \qquad (23)
```

The mean required in (22) therefore tends to a number strictly between $`221/225`$ and one. The upper endpoint has limiting mean one. The lower endpoint is strictly cheaper, as follows.

On $`0\le t\le9`$ the function $`0.9999\,e^{-\lambda t}(1-ce^{-\theta t})`$ exceeds $`7/9`$. Its derivative has the sign of $`c(\theta+\lambda)e^{-\theta t}-\lambda`$, so the minimum is at an endpoint. Beyond nine the difference $`7/9+p(\sqrt t)g(\sqrt t)-g(\sqrt t)`$ has derivative at most $`\lambda`$. Consequently the limiting mean of the lower endpoint is bounded by

```math
 \frac{0.9999}{\sqrt{1+2\lambda}}+\lambda\,\mathbb E[(Z^2-9)_+]
 \le\frac{0.9999}{\sqrt{1+2\lambda}}+\frac{4\lambda}{3}\varphi(3)
 \lt\frac{221}{225}.
```

Here $`\varphi`$ is the standard normal density. Integrate $`\Pr[Z^2\gt t]\le 2\varphi(\sqrt t)/\sqrt t`$ from nine to infinity, bounding the denominator by three from below. It suffices to use $`\varphi(3)\lt1/200`$. [Exact constant checks](common.py) verify the strict margins. Hence interpolation works eventually. The TV distance, counting lost mass, is exactly $`H(1-Ea_k+\Pr(W^c)/3)`$, eventually less than $`1/100`$ by (23).

## Simultaneous score bound

Let $`U_k(t)`$ and $`V_k(t)`$ be sums of the word scores at height $`ht`$ over the first and second cells, respectively, at count $k$. Use $`A_2(t),A_3(t)`$ for the two other cell sums at that same height. In this proof $`0\le t\le1`$. All inequalities are applied to a score of unit one-sided label price.

**Main labels.** Use the first shift of (20) and an independent uniform second shift of parity $`(-1)^s`$. Impose central counts in both shifted blocks by diverging squared penalties. On this support assign height $`h g_k`$ using the additional quadratic $`-\lambda x^2`$. This is an allowed weighted limit. Its weight is at most $`hN\le1`$ for large $n$. Every supported word belongs to $C$. The second inclusion probability is $`2b_n`$. Multiplying the expected price by $`\beta T`$ gives

```math
 \sum_k p_k U_k(g_k)\le\beta T . \qquad (24)
```

**Pair payments.** A first count of $k$ and the entire second cube are one quadratic support, so $`U_k(t)+V_k(t)\le1`$. The weight is at most $`(9/4)b_n\le1`$. The [unequal-height comparison (12)](https://github.com/amcnamara/research-complexity/blob/fc7e769ce2aab2a6a17b744871884ecd9065b868/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift-mixtures/profiles.md#comparing-heights-without-continuity), putting the larger height first, yields for $`y\gt0`$

```math
 U_k(t)+(t/y)V_k(y)\le1+t/y.
 \qquad (25)
```

The comparison needs only boundedness above on the interval, supplied by weighted points. The zero case is immediate. Also the two shifted parity-line tests in [the model comparison](comparison.md) give

```math
 \sum_k U_k(1/9)+A_2(1/9)\le\frac1{2b_n},\qquad
 \sum_k U_k(1/9)+A_3(1/9)\le\frac1{2b_{2n}}.
 \qquad (26)
```

**Splitting inside the window.** Fix $k$ in $W$ and abbreviate $`p=p_k,g=g_k,a=a_k,y=y_k`$. Split a height $a$ in either of two ways. With probability $p$ take one part $g$ and a remainder $`a-g`$. Otherwise take an integer $j$ of parts of size $`1/9`$ and a remainder $`a-j/9`$. Assign the branches for $g$, four pieces and six pieces the unconditional probabilities $p$, $`1-3p`$ and $`2p`$, respectively. Since $`p\le1/4`$ and $`a\ge7/9`$, this uses at most six pieces of size $`1/9`$ and leaves a nonnegative remainder. The unconditional expected number of those pieces is four. The remainder $t$ has mean $y$. Average subadditivity and (25) over this finite choice, obtaining

```math
 U_k(a_k)+V_k(y_k)\le
 p_k U_k(g_k)+4U_k(1/9)+2 . \qquad (27)
```

The [Lean calculation](Split.lean) checks this combination and the tail inequality below. These are convex combinations of valid scalar inequalities. No seed or hidden bit is supplied to the receiving model.

**Tails and negative charges.** Outside the window use $`U_k(4/9)\le4U_k(1/9)`$. Omitting the tail terms in (24) without a bound would be invalid for signed scores. It suffices to consider $`F(Q)\ge0`$. Uniformly over all $k$ and $t$ each $`U_k(t),V_k(t)`$ is bounded above by $`1/(2b_n)`$. Indeed fix count $k$ in the first block and impose a uniformly shifted central count with prescribed parity on the second. The weight is at most $`(9/4)b_n^2`$. Similarly each $`A_i(t)\le T`$ by the single-cell test. The sum at $Q$ is nonnegative, so at every tail count $`U_k(4/9)\ge-O(n^{3/2})`$ by bounding all other terms from above.

Eventually $`g_k\lt2/9`$ throughout the tail. Split $`4/9`$ into $`\lfloor(4/9)/g_k\rfloor`$ copies of $`g_k`$ and a remainder. The same upper bound applies to that remainder. Hence $`U_k(g_k)\ge-O(n^{3/2}g_k)`$. Since $`p_k=O(\sqrt n)`$ everywhere and the tail has $`g_k\le \exp(-\lambda\log^2 n)`$, its total negative contribution in (24) is $o(1)$ uniformly over the scores.

Finally sum (27), use the tail comparison, (24), three copies of the first test in (26), one of the second, and $`A_2(1/3)\le3A_2(1/9)`$. There are $`O(\sqrt n\log n)`$ counts in the window, giving

```math
 F(Q)\le\beta T+O(\sqrt n\log n)+o(1).
```

This proves (19) for arbitrary real word scores satisfying the original assumptions. Correlating the first orientations and varying the main height both matter. The construction need not saturate the charge of the fixed score.
