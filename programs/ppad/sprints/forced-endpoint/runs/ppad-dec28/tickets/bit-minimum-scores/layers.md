# How many even layers can be repaired?

There is a further choice of the **same** polynomial-length advice in [the construction](boards.md#the-two-signs) with the following property. Hold the odd answers fixed. Allow arbitrary changes on even inputs, charging the coefficient norms of the new representatives on a linear restriction. Count an even layer as successful only if **every** input of that size is accepted.

Write $`k=\lfloor n^{11/40}\rfloor`$, $`\Lambda=n^{11/20}`$. On every interval of $`\Theta(n/k)`$ consecutive sizes with linearly many free ones and free zeros, at most

```math
 O\left(1+\frac{\ln h}{\ln n}\right)                           \qquad (1)
```

even layers can be successful, where $h$ bounds the coefficient norm of **either** unit-margin score. In particular log cost $`O(\Lambda)`$ permits at most $`O(\Lambda/\ln n)`$ such layers per interval. This order is attained in a central interval in [the example](boards.md#exceptional-even-sizes). Covering the interior by $`O(k)`$ intervals, then taking the fixed boundary fraction arbitrarily small, shows that only $o(n)$ even layers in total can be entirely correct at that price.

If all even layers are successful, each score has

```math
 \ln h=\Omega((n/k)\ln n)=\Omega(n^{29/40}\ln n).           \qquad (2)
```

These are conditional bounds on retaining odd signs. The [three rejecting patterns](boards.md#interior-layers) occur on odd inputs on each linear restriction. Any **fixed** truth table correct there and accepting anywhere must therefore accept exactly the $`(+,+)`$ pair. There is no choice of a different accepting entry. For AND, the proof for each individual score needs only its own odd signs. In the oracle model apply this on a common cube with frozen decoding. For polynomial inspections and setup and log caps below (2), the [joint failure bound](boards.md#geometry-and-verification) is $o(1)$, so such a cube exists. The result applies equally to reusing gates or replacing a physical realization while keeping the stated answers and observation costs.

## Finding many negative odd answers together

Put $`m=\lfloor c n/k\rfloor`$ and $`b=\lceil m\ln n\rceil`$, for a sufficiently small **absolute** constant $`c\gt0`$. Consider a restriction with fixed ones $B$, free set $F$, and an interval of free sizes $`a,\ldots,a+m`$ where $`a,|F|-a-m\ge\delta n`$ for a fixed $`\delta\gt0`$. Reserve $`q=\lfloor\delta n/2\rfloor`$ free coordinates in a set $V$. Take a uniform $a$-set in $`F\setminus V`$ and denote its union with $B$ by $X$.

For this law the [unmasked projection](precision.md#statement) gives

```math
 \Pr\{\sqrt b\le Z_X\le2\sqrt b\}\ge e^{-3b}.               \qquad (3)
```

Indeed integrate the smoothed density on $`[1.2\sqrt b,1.5\sqrt b]`$. The normal density is at least $`e^{-2b}`$ there for large $n$. Its relative polynomial factor tends to one and $`b=o(n)`$. Subtract the negligible tail for smoothing noise larger than $`0.2\sqrt b`$.

For fixed nonempty $`Y\subseteq V`$, $`|Y|\le m`$, put $`J_X=I_{X\cup Y}\setminus I_X`$ using the [tag sets](projection.md#preparing-the-sample). Define $`\eta_X=|J_X|/N_{X\cup Y}`$. The count estimates give

```math
 \eta_X=1-(1+O(n^{-8}))(1+\theta)^{-|Y|},
 \qquad k/(4n)\le\eta_X\le 2c .
```

The lower bound uses $`|Y|\ge1`$ and $`\theta\gt k/(2n)`$. The upper bound uses $`|Y|\theta\le c`$. Let $`D_X`$ be the sum over the new signs in $`J_X`$, divided by $`\sqrt{|J_X|}`$, and combined across the blocks with weights $`n^{-j}`$ as in [the precision construction](precision.md#statement). Then

```math
 Z_{X\cup Y}=\sqrt{1-\eta_X}\,Z_X+\sqrt{\eta_X}\,D_X.       \qquad (4)
```

We may require in addition at sign selection that for **all** such choices

```math
 \mathbb E_X D_X^{2b}\le(32b)^b .                           \qquad (5)
```

Here are the details extending the earlier moment range. For independent $`X,X'`$ the normalized overlap of the new sets is at most one. It is at most $`(4n/k)e^{-\Omega_\delta(k)}`$ outside an event of probability $`e^{-\Omega_\delta(n)}`$, by applying the overlap estimate to $`X\cup Y,X'\cup Y`$, which have the same symmetric distance as $`X,X'`$. In one block take the homogeneous part of degree $r$ of the new normalized sum raised to $`2b`$. Its second norm over independent signs is at most $`(4b)^b`$ by pairing. The absolute cross moment is at most $`(4b)^{2b}`$ times this normalized overlap to power $r$, by equal coefficients within that degree. Thus for $`1\le r\le2b`$ the averaged degree part has sign-space norm at $`p=2n^2`$ at most

```math
 (4b)^b(p-1)^{r/2}\exp(-\Omega_\delta(\min(kr,n))).
```

This uses the [same Boolean moment inequality](projection.md#high-sign-degrees). It is valid with the given independence by expansion through degree $`2bp`$. Now $`b=O((n/k)\ln n)`$ still satisfies $`b\ln n=o(n)`$, hence $`r\ln p=o(\min(kr,n))`$ uniformly. Markov after halving the exponential constant gives failure probability at most $`e^{-\Omega_\delta(pk)}`$ for each test. The total is $o(1)$ even for $`\exp(O(n^2))`$ tests, including all $Y$, all restrictions and all blocks. Sum over degrees, include the constant part at most $`(2b)^b`$, and use the triangle inequality over blocks as before. This proves (5), with the same slow diagonal choice of margins. No additional advice per restriction is used.

By (5) the chance that $`|\sqrt{\eta_X}D_X|\ge\sqrt b/4`$ is at most $`(1024c)^b`$. Choose $c$ so small that this is at most $`e^{-10b}`$ and $`\sqrt{1-2c}\gt3/4`$. There are at most $`(m+1)n^m\le e^{2b}`$ possible nonempty extensions. Comparing the union bound with (3) gives a single base $X$ with

```math
 Z_{X\cup Y}\ge\sqrt b/2\gt2U\quad
 \text{for every }Y\subseteq V,\ |Y|\le m,
 \qquad U=n^{23/80}.
```

Indeed $`b/U^2\to\infty`$. On every odd input here both original scores are negative by [the sign formula](boards.md#the-two-signs). This is compatible with positive means on the full linear layers. The new family of inputs uses only a short initial segment of a cube.

## Price from averaging on the reserved coordinates

Fix the other coordinates as just found. A score of norm at most $h$ restricts to $`\sum_S c_S[S\subseteq Y]`$ with $`\sum_S|c_S|\le h`$. As in the [layer test](https://github.com/amcnamara/research-complexity/blob/9a44d91305e806ec5456a282fb242d6babaf2faf/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-parallel-counts/layers.md#what-any-subexponential-exception-must-do), its average for $`|Y|=j`$ is

```math
 \sum_{t=0}^q\left(\sum_{|S|=t}c_S\right)
       \binom jt \Big/ \binom qt .
```

For integers $`0\le j\le m`$ the factor at $t$ is between zero and $`(m/q)^t`$. Drop the terms above

```math
 d_*=\left\lfloor\frac{\ln(2h)}{\ln(q/m)}\right\rfloor .
```

The omitted sum has magnitude at most $`h(m/q)^{d_*+1}\lt1/2`$. What remains is a polynomial in $j$ of degree at most $`d_*`$. It is strictly negative at every odd-total position and strictly positive at every fully successful even position by unit margin. Each such even position has a neighboring odd position in the interval. The corresponding open unit intervals are disjoint, so each success costs a distinct root. This proves (1) since $`\ln(q/m)=\Theta(\ln n)`$. A bounded number of windows suffices for any other fixed constant multiple of $`n/k`$, enlarging slightly inside the linear margins if needed. For full success all $m$ consecutive edges change sign. Thus $`\ln(2h)\ge m\ln(q/m)`$, proving (2).

## What an exact redesign must change

Here is a second test, using the original [precision lemma](precision.md#statement) without the extra advice condition (5). It gives probabilities on the **whole product cube**.

Suppose two real unit-margin scores of coefficient norm at most $h$, with $`\ln h=O(n^{3/5})`$, compute exact parity by AND, accepting on even total size. For **each** of the three rejecting patterns, under every allowed product law,

```math
 \Pr\{\text{odd total},\ |Z|\gt 2U,\ \text{that pattern}\}
   \ \ge\ \exp(-O(U^2+\ln h)).                              \qquad (6)
```

The sample can be fixed before seeing the scores. Above $`2U`$ in absolute value, the original odd signs are always $`(-,-)`$. Thus an exact pair at this cost would have to change each of the two answers on some of these odd inputs. Conversely, keeping those odd answers forces even failures in this region with at least the same order of probability for the AND table. This last estimate concerns the fraction of inputs. Equation (1) counts layers with no errors.

To prove the claims put $`r=\lceil C(U^2+\ln(2h))\rceil`$ with $C$ a large absolute constant. Use $L,M$ from [the board counts](boards.md#the-two-signs) and $`\theta`$ from [tag selection](projection.md#preparing-the-sample). Define the nonnegative weight

```math
 W=(L/M)^{2r}2^{-kr}(1+\theta)^{-r|X|}
   =(1+o(1))Z^{2r}.                                         \qquad (7)
```

The comparison is pointwise, since the relative count estimate is $`1+O(n^{-8})`$ before raising to power $r$. Let $`\chi=(-1)^{|X|}`$. For a membership monomial times $`(1+\theta)^{-r|X|}`$, the absolute expectation against $\chi$ is at most $`(1-\delta)^{\delta n}`$. Indeed set $`v=(1+\theta)^{-r}`$. On a free bit of bias $p$ the factors are $`-pv`$ on the support and $`1-p-pv`$ off it. Fixed ones cost at most one. The log coefficient norm of the other factors in (7) is at most $`O(kr)=o(n)`$ by the active count on the top set. Thus for any of $`F=1,f',g',f'g'`$ with $`f',g'`$ the proposed scores,

```math
 |\mathbb E\chi WF|\le e^{-\Omega_\delta(n)}.
```

This is an application of the [weighted parity test](https://github.com/amcnamara/research-complexity/blob/74efcdca84fdcdf132a32b2728d4c59a8626145c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layer-gap/tilts.md#why-a-square-of-exponents-costs-curvature) with the size factor charged directly in the product law.

As in (3) with $r$ in place of $b$, $`\mathbb E W\ge r^r e^{-4r}`$. By the moment bound at $`2r\le n^{2/3}`$, $`\mathbb E W^2\le2(64r)^{2r}`$. On $`|Z|\le2U`$ even $`h^2 W`$ is at most $`2h^2(4U^2)^r\le\mathbb E W/16`$ for sufficiently large $C$.

The even inputs carry at least one third of the weight by the test with one. In the exact case $`F\ge1`$ there for each of the three nonconstant tests. Hence $`\mathbb E[\mathbf 1_{\rm odd} W F]\ge\mathbb E W/4`$. Odd inputs above the cutoff with positive $F$ must therefore carry at least $`\mathbb E W/(8h^2)`$ in weight. Cauchy–Schwarz and the second-moment bound give (6), since positivity of each test on the odd inputs singles out its respective rejecting pattern. If instead the two odd signs are kept, take just the first score. Its odd signed contribution is at most $`\mathbb E W/16`$. Its even signed contribution is at least one third of the weight minus $`(h+1)`$ times the weight of negative even inputs. The parity test forces a weight of at least $`\mathbb E W/(8(h+1))`$ on negative even inputs above the cutoff, after also subtracting the low region. Apply the same second-moment bound.

The exact statement can be oriented to any decoder with one exceptional entry by negating scores and interchanging the two parity classes if necessary. The other nonconstant two-bit decoders select one input or XOR up to negations, already requiring exponential norm by the [single-sign parity test](https://github.com/amcnamara/research-complexity/blob/74efcdca84fdcdf132a32b2728d4c59a8626145c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layer-gap/tradeoff.md#normalizing-before-multiplying). Condition (6) leaves open the existence of cheap exact pairs with all three patterns in the indicated region.
