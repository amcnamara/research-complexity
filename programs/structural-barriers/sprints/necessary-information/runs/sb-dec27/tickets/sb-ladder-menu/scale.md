# Two probabilities for a horizontal cut

Use the [ladder model](prediction.md). Put $`R=\sqrt\eta`$, $`L=\log_3(1/\eta)`$, and let $`S_k`$ be the sum of $k$ independent signs, each positive with probability $`3/4`$. A cut between successive columns has two horizontal edges. We count all reads across it. The target per cut will be $K$ up to bounded additive error on average.

## Setting the exponents

For $`k\gt0`$ and $`|x|\lt k`$ put

```math
\begin{aligned}
c&=\log_3(2/\sqrt3),\qquad u=\tfrac12(1+x/k),\\[0pt]
F(k,x)&=k\left(u\log_3(4u/3)+(1-u)\log_3(4(1-u))\right).
\end{aligned}
```

As in the [square calculation](https://github.com/amcnamara/research-complexity/blob/0257b263b3d20640402f86dcdaf5fa6d5c2a42c7/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-grid-menu/scale.md), $F$ is homogeneous of degree one, $`F(k,0)=ck`$ and $`F(k,-x)=F(k,x)+x`$. For an attainable score with $`x/k`$ in a compact subinterval of $`(-1,1)`$, Stirling's formula gives

```math
\Pr(S_k=x)\asymp (k+1)^{-1/2}3^{-F(k,x)}. \qquad (1)
```

On a compact subinterval of $`(-1,1/2)`$ this also bounds the entire lower tail up to constants. Indeed at $j$ successes, the ratio of the next lower mass to the current one is $`j/(3(k-j+1))`$, bounded away from one on the low side. Rounding to the appropriate parity costs a constant factor in these intervals.

The square paired a request of order $`R/\ln L`$ with error of order $`\eta`$. Here we will need error on the scale $`\eta^2`$. A typical late site lies beyond order $B$ cuts. The [converse](converse.md) proves the necessary aggregate statement without assuming a separate guarantee per cut. To set the scale, opposite scores of magnitude $h$ have probability ratio $`3^h`$. Set

```math
\begin{aligned}
F(a,3/2)&=1/2,\qquad a\gt3,\qquad s=3/(2a),\\[0pt]
\lambda&=-F_x(a,3/2)=\tfrac12\log_3(3(1-s)/(1+s)),\\[0pt]
d&=F_k(a,3/2)=\tfrac12\log_3(4(1-s^2)/3),\\[0pt]
h&=\tfrac32 L-\log_3\ln L,\qquad
K=aL-\frac{\log_3 L}{2d}+\frac{1-\lambda}{d}\log_3\ln L .
\end{aligned}
\qquad (2)
```

At $`a=3`$ the value of $`F(a,3/2)`$ is zero. It increases strictly to infinity by the derivative above. Direct substitution gives $`8.63\lt a\lt8.64`$, $`0.1309\lt c\lt0.1310`$, and in particular $`ac\gt1`$. At the solution, $`a/2\approx4.318476509`$. The decimal brackets can be checked by integer powers.

Taylor expansion at $`(aL,3L/2)`$ gives

```math
F(K,h)=L/2-\tfrac12\log_3 L+\log_3\ln L+o(1),\qquad
F(K,-h)=2L-\tfrac12\log_3 L+o(1).
```

The derivatives in (2) do not change on scaling both arguments together. In the relevant $`O(\ln L)`$ neighborhood the second derivatives are $`O(1/L)`$.

## Additional rung evidence

For any fixed $`C\ge0`$, put $`k=2\lceil(K+C)/2\rceil`$. For every integral $`j\ge0`$ and all sufficiently large $L$,

```math
\begin{aligned}
\Pr(S_{k+j}\le h)&\le A\rho^{C+j} R/\ln L,\\[0pt]
\Pr(S_{k+j}\le-h)&\le A\rho^{C+j}\eta^2,\qquad \rho=3^{-d/2}\lt1 .
\end{aligned}
\qquad (3)
```

Here $A$ is absolute. Indeed $`F_k(y,\pm h)`$ is increasing for $`y\ge K`$ and at least $`d/2`$ there for large $L$. The score ratios stay in a fixed compact subinterval of $`(-1,1/2)`$. Now apply (1) with the parity adjustment and use $`k+j\ge K+C+j`$. We will also use $`\Pr(S_r\le0)\le3^{-cr}`$ from $`\mathbb E3^{-S_r/2}=3^{-cr}`$.

## Shorter first lists

For an integer $`0\le k\lt K`$, put $`\Delta=K-k`$. Let $v$ be a nearest attainable nonnegative score to $`kh/K`$, within one even for odd counts. Write $`p_k=\Pr(|S_k|=v)`$. For an absolute $`b\gt0`$ we have uniformly

```math
p_k\ge b\,\frac{R}{\ln L}3^{0.05\Delta},
\qquad
p_k3^{-v}\ge b\,\eta^2 3^{0.22\Delta}. \qquad (4)
```

For growing $k$, the mass at $`+v`$ is at least a constant times $`(L+1)^{-1/2}3^{-(k/K)F(K,h)}`$, by homogeneity and (1). For the weighted mass use $`F(K,-h)`$ in place of $`F(K,h)`$. A smaller constant covers bounded $k$ including zero. The two expressions at $`k=K`$ have orders $`R/\ln L`$ and $`\eta^2`$. Per unit of shortfall the base-three exponent gains tend to $`1/(2a)\gt0.05`$ and $`2/a\gt0.22`$. This proves (4).
