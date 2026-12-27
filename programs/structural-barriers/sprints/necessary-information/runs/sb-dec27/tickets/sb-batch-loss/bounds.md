# A short interval for the rate

Use the notation of [the rate formula](proof.md). The [rational replay](rates.py) checks every strict numerical comparison below. The two labels given here suffice for the upper estimate. The lower estimate applies to every finite number of labels.

## Feasible laws

Take the following decimals as exact rationals.

```math
\begin{aligned}
(z_1,z_2)&=(0.006926267,0.454644150),\\[0pt]
P_1&=0.205419357,\qquad Q_1=0.875873324,\\[0pt]
P_2&=1-P_1,\qquad Q_2=1-Q_1.
\end{aligned}
```

They satisfy $`K(Q\Vert P)\lt3/2`$, $`\mathbb E_Q z\lt1/16`$ and $`\mathbb E_P r(z)\lt0.19789004`$. For scale, $`r(1/16)\gt0.66270`$.

## A supporting inequality

Set $`t=7.385632626432`$, $`\lambda=1.020856474330`$ and $`c_*=2^{-3/2}\exp(-t/16)`$. For any feasible pair of laws, compare $Q$ with the law proportional to $`P_c\exp(-t z_c)`$. Nonnegativity of their relative entropy in natural units gives

```math
0\le(\ln2)K(Q\Vert P)+t\mathbb E_Q z+\ln\mathbb E_P\exp(-tz),
\qquad \mathbb E_P\exp(-tz)\ge c_*.
```

It follows that $`\mathbb E_P r(z)\ge\lambda c_*+\min_{0\le z\le 1/2}g(z)`$ with $`g(z)=r(z)-\lambda\exp(-tz)`$. To locate the minimum, use

```math
g'(z)\ln2=\ln\frac{z}{1-z}+\lambda t(\ln2)\exp(-tz),
\qquad
g''(z)=\frac{1}{z(1-z)\ln 2}-\lambda t^2\exp(-tz).
```

The second derivative has at most two zeros since $`\ln(z(1-z))-tz`$ is strictly concave. Thus the first derivative has at most three zeros by Rolle's theorem. The following disjoint intervals each have negative first derivative at the left endpoint and positive first derivative at the right endpoint.

```math
[0.00692626750,0.00692626752],\qquad
[0.45464415028,0.45464415032].
```

There must also be one zero between them. These signs and the root count put every minimum in the two intervals, including the comparison with the domain endpoints. For either interval $`[l,u]`$, monotonicity gives the certified lower estimate

```math
\lambda c_*+g(z)\ge\lambda c_*+r(u)-\lambda\exp(-tl)\gt0.19789002
\quad(l\le z\le u).
```

This brackets the infimum without assuming that the minimizing law has two labels.

## Arithmetic

Run `python3 -B rates.py`. To bound $`\ln y`$ rescale by powers of two to $`1\le y\le2`$, put $`w=(y-1)/(y+1)`$ and use the first $24$ terms of $`2\sum_{i\ge0}w^{2i+1}/(2i+1)`$. The positive remainder is bounded by $`2w^{49}/(49(1-w^2))`$, including for $y=2$. For $`x\ge0`$, the degree $41$ and $42$ Taylor polynomials enclose $`\exp(-x)`$ from below and above by the sign of the remainder. Finally $`0.35355339059327376\lt 2^{-3/2}`$ by squaring. All comparisons use fractions.
