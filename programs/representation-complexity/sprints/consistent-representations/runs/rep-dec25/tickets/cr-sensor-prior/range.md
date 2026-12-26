# A stationary jot over a whole brightness interval

SYNTH · cr-sensor-prior · candidate for partition

Use the one-jot specialization of [Elgendy and Chan (3)–(4)](https://arxiv.org/pdf/1704.03886v2#page=3) and exactly the [MIX loss and controls](../cr-fixed-sensor/stationary.md) at `601ed49db6e15160d7b17e94aabb261c13238d3d`. For $`A\to\infty`$, choose **one deterministic integer** $`b\ge1`$ before observation. Each fresh unit exposure at the same unknown $`u\in[0,A]`$ returns only $`1\{X\ge b\}`$ for $`X\sim\mathrm{Pois}(u)`$. There is no offset, time control, oversampling gain, read noise or second channel. At each $u$ require absolute error at most $`1/A`$ with probability at least $`2/3`$. Let $`M_b`$ be the infimum over estimators of the supremum over $u$ of the expected number of exposures. Randomization, bias and arbitrary stopping are allowed. Each exposure costs one read and one unit of integration.

## The endpoints determine the cost

Uniformly for $`1\le b\le A/10`$,

```math
\begin{aligned}
 M_b &\asymp \max\{D_b,B_b\},\\[0pt]
 D_b &= b!(A/2)^b,\qquad
 B_b = A^2 e^A (b-1)!/A^{b-1}. \qquad (1)
\end{aligned}
```

For all larger thresholds $`M_b\gtrsim D_b`$. All constants are absolute and the upper bounds use deterministic lengths. The 2 inside $`D_b`$ matters when $b$ grows. It comes from **twice** the error radius.

### A testing characterization

Write $`a=2/A`$. Let $`f(x)=\Pr\{\mathrm{Pois}(x)\ge b\}`$, $`q=1-f`$ and $`g=\arcsin\sqrt f`$. For every $b$,

```math
 \Delta=\min_{0\le x\le A-a}\{g(x+a)-g(x)\},
 \qquad M_b\asymp\Delta^{-2}. \qquad (2)
```

Indeed, for any finite worst expected cost $M$, truncate at $`m=\lfloor12M\rfloor`$, assigning an arbitrary estimate upon timeout. Markov loses at most $`1/12`$ in success probability. The resulting estimate tests each pair $`x,y`$ separated by **more** than $a$ with total variation at least $`1/6`$ between output laws. A full list of length $m$ and independent tape suffice to generate it. The inner product of the square roots of the two bit laws is $`\cos(g(y)-g(x))`$. By Cauchy–Schwarz on the difference of squares of square roots, squared total variation of the lists is at most

```math
 1-\cos^{2m}(g(y)-g(x))\le m(g(y)-g(x))^2 .
```

Approach a minimizing pair of length $a$ by strictly longer pairs in the domain. This is possible even at either endpoint for $`A\gt a`$. Continuity gives the lower bound.

Conversely, take the empirical bit frequency $`\hat p`$ after $m$ independent reads and $`\hat g=\arcsin\sqrt{\hat p}`$. At $`p=f(u)`$ the squared Euclidean distance between the two vectors of square roots has expectation at most $`1/m`$. Use $`(\sqrt{\hat p}-\sqrt p)^2\le(\hat p-p)^2/p`$ on positive coordinates and zero error on zero coordinates. The absolute angular error is at most $`\pi/2`$ times that distance before squaring. Hence $`m=\lceil C\Delta^{-2}\rceil`$ ensures $`|\hat g-g(u)|\le\Delta/3`$ with probability at least $`2/3`$. Return the midpoint in brightness of the closed set with angular discrepancy at most $`\Delta/3`$, or zero if empty. Its diameter when nonempty is less than $a$ by monotonicity. This proves (2) with no regularity assumption on the estimator.

### Controlling all intervals

The first increment is $`g(a)\asymp\sqrt{a^b/b!}`$ for every $b$, by the single mass at $b$ and the factorial moment bound. This gives the universal dark lower bound. For $`1\le b\le A/10`$ put

```math
 w(x)=f'(x)=e^{-x}x^{b-1}/(b-1)!,\qquad
 g'(x)=w(x)/(2\sqrt{f(x)q(x)}) \quad (x\gt 0).
```

At $`x\ge 2b`$ the ratios of successive terms going down the lower tail give $`w(x)\le q(x)\le 2w(x)`$ and the Poisson lower tail bound gives $`f(x)\gtrsim 1`$. Thus $`g'(x)\asymp\sqrt{w(x)}`$. On $`[A-a,A]`$ this is comparable to $`\sqrt{w(A)}`$ by the log derivative. The last increment is comparable to $`a\sqrt{w(A)}`$, giving the bright lower bound.

For the upper bound we need to exclude a smaller interior increment.

* If $`0\le x\le1`$ and $`b\ge2`$, on $`0\lt v\le x+a`$ the factorial moment bound gives $`g'(v)\ge e^{-2}(b/2)v^{b/2-1}/\sqrt{b!}`$. Integrating from $x$ to $`x+a`$ gives at least $`e^{-2}a^{b/2}/\sqrt{b!}`$. For $`b=1`$ use $`g'(v)\ge w(v)\ge e^{-2}`$, sufficient for the bright bound.
* On $`[1,2b]`$, $`g'\ge w\ge\min(w(1),w(2b))`$ by unimodality. For $`b\ge2`$,
  $`w(1)\sqrt{b!}/a^{b/2-1}\ge e^{-1}(ab)^{1-b/2}\ge e^{-1}`$ using $`b!\le b^b`$. For $`b=1`$, $`w(1)=e^{-1}`$. Also $`w(2b)\ge e^{-2b}\ge e^{-A/5}`$, while $`w(A)\le q(A)\le e^{-A/2}`$ by Chernoff.
* On $`[2b,A]`$, $`w`$ decreases, so $`g'\gtrsim\sqrt{w(A)}`$.

Consequently on all of $`[1,A]`$ the derivative is bounded below by a constant times the smaller endpoint increment divided by $a$. This also covers intervals straddling $`2b`$. Equation (2) proves (1).

## Choosing the hardware

Let $r$ solve $`r\log(A^2/2)+\log r=A+3\log A`$. Indeed

```math
  B_b/D_b=(A^3 e^A/b)(2/A^2)^b .
```

In (1) the dark cost increases and the bright cost decreases. Thus evaluate that maximum at both $`\lfloor r\rfloor,\lceil r\rceil`$ and take the cheaper one. This achieves the optimum within an absolute factor for large $A$ since $`r=A/(2\log A-\log 2)+O(1)`$ and all $`b\gt A/10`$ already lose by the dark bound. With an integer cap $`H\ge1`$ clip both candidates at $H$. In particular a fixed cap gives order $`A^{3-H}e^A(H-1)!`$.

Writing $`L=\log A`$, Stirling gives, without a cap,

```math
 \log\inf_b M_b
 = A-\frac{A}{2L}\big(\log(2L)+1\big)
   +O\left(\frac{A\log L}{L^2}\right). \qquad (3)
```

To see the precision, replacing either adjacent integer in the log costs by $r$ changes them by $`O(L)`$. At the crossing the dark log cost is $`r(\log r+L-\log 2-1)+O(L)=A-r(\log(A/r)+1)+O(L)`$. This refines the leading exponent in [MIX (10)](../cr-fixed-sensor/stationary.md). Choosing $`b=1`$ already gives that exponent, but its cost exceeds the order-optimal cost by a factor growing faster than any polynomial. These are ideal statistical costs. No finite threshold register or limited integration time is assumed in the uncapped statement.

## Finite adverse check

Run `python3 -B range.py` here. The first four small ranges would put the crossing above the theorem's $`A/10`$ cutoff, so the check deliberately extends the grid to $`A/5`$. It sums the smaller Poisson tail directly to avoid subtracting rounded ones. For $`A=40,80,120,200,400`$, over 168 threshold choices and 2,111 starting positions per choice including both ends, no grid increment beat the smaller endpoint increment beyond relative tolerance $`10^{-9}`$. The ratio of inverse squared minimum grid increment to the maximum in (1) ranged from 0.97526 to 1.14623 rounded. The minimizing threshold on each grid was respectively 7, 11, 15, 21, 36, always one of the two crossing integers. This floating-point check estimates (2)'s proxy. It neither computes an optimal stopping policy nor certifies continuum bounds.
