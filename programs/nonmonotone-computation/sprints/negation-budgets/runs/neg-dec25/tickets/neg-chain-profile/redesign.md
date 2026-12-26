# Sharpness for one observed fall

For any fixed $`0\lt a\le1/3`$, take the same $`N,m,f=H_m,\gamma,d`$ as in [the example](profile.md). Use the **whole** acceptance profile

```math
P_a(x)=\begin{cases}
 d & |x|\lt m,\\[0pt]
 1 & |x|=m,\\[0pt]
 1-a & |x|\gt m .
\end{cases}\qquad (8)
```

This has signed advantage exactly $`\gamma`$ since $`a\le d`$. A natural law draws constant one with mass $d$, draws $`f\land\neg H_{m+1}`$ with mass $a$ and otherwise draws $f$. Its mean guard $`a H_{m+1}`$ has exact mass of order $`2^N/\sqrt N`$ by the parity test, and so does its approximate mass at error $`o(1/\sqrt N)`$. All gates are charged.

There is another one-NOT law for **exactly (8)** with polynomial cost per draw and mean guard of exact signed mass at most

```math
\begin{cases}
 N^{O(1)}\big(2\cos(\pi/3-\pi a)\big)^N & 0\lt a\lt1/3,\\[0pt]
 O(2^N/N) & a=1/3 .
\end{cases}\qquad (9)
```

For $`a\lt1/3`$ the exponential rate in (9) is strictly below one. For $`a\lt1/12`$ it is even below one half, so these particular profiles pass a bound of $`2^{(1/2-\delta)N}`$ for some fixed $`\delta\gt0`$. At $`a=1/3`$ the ratio of (9) to the central binomial coefficient tends to zero, while [(7)](drop.md#equality-at-one-third) still forces exponential rate one at the requested accuracy. The cutoff $`1/3`$ concerns **the full exponent**. This does not locate the optimal exponent below that point.

## Which means can realize a prescribed profile?

For any prescribed pair $`P,G`$ of functions into $`[0,1]`$ the following conditions are necessary and sufficient with unbounded gate size,

```math
G\ \text{and}\ Q=G+P\ \text{are increasing}.
```

Necessity was used in [(1)](profile.md#what-every-redesign-must-preserve). For sufficiency choose a common uniform $`t\in(0,1]`$ and evaluate the positive cuts

```math
g=[G\ge t],\qquad B=[Q\ge t],\qquad A=[Q\ge 1+t].
```

Then $`A\le g\le B`$ and the answer $`A\lor(B\land\neg g)`$ equals $`A+B-g`$ as a number. The mean of $g$ is $G$ and the mean of $`A+B`$ is $Q$, as required. The use of a continuous parameter is shorthand for a **finite** law. Partition $`(0,1]`$ at the finitely many relevant cut changes and use each right endpoint with its interval length as probability. The draw includes the indicated NOT even if the result could be simplified further. General increasing cuts have positive circuits by a disjunction of minterms. When both means depend only on the weight, each cut is a constant or a single threshold. There are at most $`3(N+1)+1`$ intervals, and the threshold computation in [the example](profile.md#three-draws) plus three gates suffices per draw. Real probabilities are allowed, with no charge for the external choice.

In particular a profile alone is feasible at unrestricted size precisely when its sum of drops on every maximal chain is at most one. For sufficiency take $`G(x)`$ to be the maximum sum of drops on any saturated chain from zero to $x$. Concatenating an edge gives both required inequalities and extending to the top bounds $G$ by one. This statement gives no gate guarantee for nonsymmetric profiles.

## Distributing the rise across neighboring levels

Put $`q=3(N+1)`$, $`L=\lceil aq\rceil\le q/3`$ and $`\zeta=\exp(2\pi i/q)`$. Set

```math
h_j=\frac{1}{qL}\left|\sum_{b=0}^{L-1}\zeta^{bj}\right|^2,\qquad
G(w)=\sum_{j=0}^{w-1}h_{j-m},\qquad w=|x|.
```

The $`h_j`$ are nonnegative and sum to one over any period, by the geometric sum identity. Thus $G$ is increasing from zero and bounded by one. Its increase at $m$ is $`h_0=L/q\ge a`$. This compensates the only decrease in (8), so the finite-law construction applies. The following calculation prices this mean in signed subcubes. The complex expansion is used only to bound the mass. No circuit in the law has a complex gate.

## Expanding one frequency

Let $`z=\exp(i\theta)`$ with $`|\theta|\le2\pi/3`$, and set $`c=\cos(\theta/2)`$ and $`s=|\sin(\theta/2)|`$. Write $`v=\exp(i\theta/2)(c-s/\sqrt3)`$. On one bit expand

```math
z^x=v+(1-v)[x=0]+(z-v)[x=1].
```

After rotating by $`-\theta/2`$ the two endpoints lie at $`c\pm i s`$ and the common point at $`c-s/\sqrt3\ge0`$. Thus the sum of coefficient magnitudes is

```math
b(\theta)=c+\sqrt3\,s=2\cos(\pi/3-|\theta|/2).
```

Taking products on the $N$ bits gives a subcube expansion of $`z^w`$ of mass at most $`b(\theta)^N`$. After adding all frequencies take real parts of coefficients, which never increases the bound.

## Adding the frequencies

Expanding the square gives

```math
G(w)=\frac wq+
 \sum_{0\lt|\ell|\lt L}\frac{L-|\ell|}{qL}\,
 \zeta^{-\ell m}\frac{1-\zeta^{\ell w}}{1-\zeta^\ell}.
```

The first term costs $`N/q`$ by using the individual bits. All frequencies have $`|\theta|=2\pi|\ell|/q\lt2\pi a`$. Each nonzero denominator has modulus at least $`4/q`$ since $`\sin t\ge 2t/\pi`$ on the first quadrant. The coefficients $`(L-|\ell|)/(qL)`$ sum to at most one. This proves the first line of (9).

For $`a=1/3`$ we have $`L=q/3`$. Terms with $`|\ell|\le L/2`$ cost at most a polynomial times $`(\sqrt3)^N`$. For the remaining terms the denominator has modulus at least one. Put $`r=L-|\ell|`$. Then $`b(\theta)=2\cos(\pi r/q)`$, so their total cost is at most

```math
O(1)+\frac{2^{N+1}}{qL}\sum_{1\le r\le L/2} r
  \exp\left(-N\pi^2r^2/(2q^2)\right)
=O(2^N/N).
```

Here $`\cos t\le\exp(-t^2/2)`$ on the relevant interval, by integrating $`\tan t\ge t`$. The sum is $`O(N)`$ by grouping the indices in blocks of $`\lceil\sqrt N\rceil`$ and using $`q=3(N+1)`$. This proves (9).
