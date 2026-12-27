# Two first-list score levels

The [model and original prediction](prediction.md) use $`L=\log_3(1/\eta)`$, $`B=\lceil1/\eta\rceil`$, $`m=2nB`$. Set $`R=\sqrt\eta`$. Count a crossing as the two horizontal edges between consecutive columns, including the last to first. The target first budget is $K$ per crossing, up to bounded error on average. The [open control](https://github.com/amcnamara/research-complexity/blob/a9d740bec439c4fb971e64123040d2c3f85c67df/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-ladder-menu/scale.md) had one relevant score magnitude. Here one level pays for choosing a list and a second level tests what a row parity can disclose **before** the list is chosen.

## The coefficient

Write $`S_k`$ for the sum of $k$ independent signs positive with probability $`3/4`$. Define

```math
\begin{aligned}
u&=\tfrac12(1+x/k),\qquad
F(k,x)=k[u\log_3(4u/3)+(1-u)\log_3(4(1-u))],\\[0pt]
c&=\log_3(2/\sqrt3),\quad
F(k,0)=ck,\quad F(k,-x)=F(k,x)+x,\\[0pt]
F_k(k,x)&=\tfrac12\log_3(4(1-(x/k)^2)/3),\qquad
-F_x(k,x)=\tfrac12\log_3(3(k-x)/(k+x)).
\end{aligned}
\qquad (1)
```

Here $`k\gt0`$ and $`|x|\lt k`$. This homogeneous function is convex by the perspective formula for binary relative entropy, or by differentiating twice. For $`a\gt 1/c`$ let $x$ and $y$ denote the unique roots in $`(0,a/2)`$ of the first two equations below. Choose $a$ by the last equation.

```math
F(a,x)=1/2,\qquad F(a,y)=1,\qquad x+y=3/2. \qquad (2)
```

Both roots increase strictly with $a$ by (1). At $`a=8.199`$ the sum is less than $`1.5`$ and at $`8.200`$ it is greater. More precisely the trial splits $`(1.35044,0.14956)`$ and $`(1.35055,0.14945)`$ give both values of $F$ below target in the first test and above target in the second. The inequalities can be checked by integer powers. Thus the solution is unique. Numerically

```math
a/2\simeq4.099653774,\qquad x\simeq1.350450387,\qquad y\simeq0.149549613 .
```

In particular $`ac\gt1.07`$. Put $`d_v=F_k(a,v)`$ and $`\lambda_v=-F_x(a,v)`$ for $`v=x,y`$. Then $`d_v\gt0`$ and $`0\lt\lambda_x\lt\lambda_y\lt1/2`$. Define $`K=aL+b`$, $`h=xL+e`$, $`z=yL+f`$ by the nonsingular linear system

```math
\begin{aligned}
d_x b-\lambda_x e&=-\tfrac12\log_3 L+\log_3\ln L,\\[0pt]
d_y b-\lambda_y f&=-\tfrac12\log_3 L,\\[0pt]
e+f&=-\log_3\ln L .
\end{aligned}
\qquad (3)
```

In particular, with $`D=d_x\lambda_y+d_y\lambda_x`$,

```math
K=aL-\frac{\lambda_x+\lambda_y}{2D}\log_3 L
   +\frac{\lambda_y(1-\lambda_x)}{D}\log_3\ln L .
```

## Upper tails needed for purchases and errors

Use the shorthand $`p_h=R/\ln L`$, $`p_z=\eta`$. Three features of the scale are

```math
L^{-1/2}3^{-F(K,h)}\asymp p_h,\qquad
L^{-1/2}3^{-F(K,z)}\asymp p_z,\qquad
B^2 p_h p_z 3^{-h-z}\asymp\eta . \qquad (4)
```

The first two follow by Taylor expansion with remainder $`O((\ln L)^2/L)`$ from (1)–(3), and the third follows from the exact sum of the thresholds. For integer $`k\ge K`$, $`0\le u\le h+z`$, and either $`(w,\lambda)=(h,\lambda_x)`$ or $`(z,\lambda_y)`$ we will use

```math
\begin{aligned}
\Pr(S_k\le u)&\le A\rho^{k-K}p_w3^{\lambda(u-w)},\\[0pt]
\Pr(S_k\le -u)&\le A\rho^{k-K}p_w3^{-w-(1-\lambda)(u-w)} .
\end{aligned}
\qquad (5)
```

Here and below constants are absolute for all sufficiently large $L$, and $`0\lt\rho\lt1`$. Indeed Stirling gives mass comparable to $`k^{-1/2}3^{-F(k,v)}`$ at each attainable $v$ in a compact interior range of $`v/k`$. For $`v/k`$ uniformly below $`1/2`$, the ratio of successive masses downward from $j$ positive signs is $`j/(3(k-j+1))`$, bounded away from one. Thus the same bound holds on the lower tail with rounding. Apply the supporting plane of $F$ at $`(aL,xL)`$ or $`(aL,yL)`$ and use (3). The linear slope in $k$ is positive. The negative threshold follows by (1). The bounds also hold with a bounded rounding of $u$ in this range.

## Short first counts

For an integer $`0\le k\lt K`$, write $`\Delta=K-k`$. Let $v$ and $w$ be the nearest nonnegative attainable scores to $`kh/K`$ and $`kz/K`$, respectively, with fixed tie breaking. The probabilities $`p=\Pr(|S_k|=v)`$ and $`q=\Pr(|S_k|=w)`$ satisfy for an absolute $`b_0\gt0`$

```math
p\ge b_0 p_h3^{0.06\Delta},\qquad
p3^{-v}\ge b_0 p_h3^{-h}3^{0.22\Delta},\qquad
q\ge b_0 p_z3^{0.10\Delta},\qquad w\le z+1. \qquad (6)
```

Use the mass at positive sign of the indicated magnitude, homogeneity and the bound $`(k+1)^{-1/2}\gtrsim L^{-1/2}`$. For the middle estimate use the mass at the negative score via (1). Rounding costs a bounded factor for growing $k$. Decreasing the constant includes every bounded $k$ and zero. The gains in base-three exponent per missing first read tend to $`1/(2a)\gt0.06`$, $`(1/2+x)/a\gt0.22`$, and $`1/a\gt0.10`$, respectively.

For a second batch of $j$ replies we also use

```math
\Pr\big(\big||S_j|-j/10\big|\le1\big)\gtrsim
(1+j)^{-1/2}3^{-0.09j}. \qquad (7)
```

This is the same mass bound at a nearest attainable score, since $`F(1,1/10)\lt0.09`$.
