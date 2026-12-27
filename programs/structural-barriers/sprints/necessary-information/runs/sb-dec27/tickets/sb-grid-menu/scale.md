# Where to put the two thresholds

Use the [frozen model](prediction.md). Write $`R=\sqrt\eta=3^{-L/2}`$ for the number of feedback bits per site before rounding. The menu index stays inside the acquisition procedure. The observer retains both lists of replies. The late reader has no access to that index or those replies.

Count a read at each site it touches. A pair costs two incidences and a corner read costs one. The claim is that, up to a bounded additive term, the optimum number of reads per site is **half** the following incident count $K$. All estimates are for sufficiently large $L$. Natural logs are denoted by $`\ln`$.

## Large deviation rates

Let $`S_k`$ sum $k$ independent signs, each $`+1`$ with probability $`3/4`$. Define

```math
\begin{aligned}
c&=\log_3(2/\sqrt3),\qquad
u=\tfrac12(1+x/k),\\[0pt]
F(k,x)&=k\{u\log_3(4u/3)+(1-u)\log_3(4(1-u))\}
\qquad (k\gt0,\ |x|\lt k).
\end{aligned}
```

Thus $`F(k,-x)=F(k,x)+x`$, $`F(k,0)=ck`$, and $F$ is homogeneous of degree one. At attainable integers whose ratio $`x/k`$ stays in a compact subinterval of $`(-1,1)`$,

```math
\Pr(S_k=x)\asymp (k+1)^{-1/2}3^{-F(k,x)} . \qquad (1)
```

This is Stirling's bound on the binomial mass. If the ratio is also bounded away from $`1/2`$ on the left, the same estimate holds for the entire lower tail. Indeed at $j$ successes the next lower mass divided by this mass is $`j/(3(k-j+1))`$, uniformly below one. Bounded shifts of the score to the correct parity affect only constants here.

Define $a$ as the solution on $`a\gt1`$ of

```math
F(a,1/2)=1/2,\qquad
\lambda=-F_x(a,1/2),\qquad d=F_k(a,1/2). \qquad (2)
```

The value on the left starts at zero at $`a=1`$ and tends to infinity. With $`s=1/(2a)`$ the derivative in the first argument is $`\tfrac12\log_3(4(1-s^2)/3)\gt0`$. Also $`\lambda=\tfrac12\log_3(3(1-s)/(1+s))`$ and $`ad=(1+\lambda)/2`$. Direct substitution gives

```math
5.57\lt a\lt5.58,\qquad
0.1309\lt c\lt0.1310,\qquad
2/3\lt ac\lt5/6 .
```

The last two strict inequalities on $ac$ will pay for overlapping stars and for large shortfalls of first reads, respectively. The [control](control.py) checks the brackets by integer comparisons.

## The paired tail probabilities

We want a positive score near $h$ to have mass of order $`R/\ln L`$, while a score near $`-h`$ should cost order $`\eta`$. The former allows about $`\ln L`$ feedback bits per request. The ratio of the two masses at opposite scores is exactly $`3^h`$ at an attainable score. Put

```math
\begin{aligned}
h&=L/2-\log_3\ln L,\\[0pt]
K&=aL-\frac{\log_3 L}{2d}
       +\frac{1-\lambda}{d}\log_3\ln L .
\end{aligned}
\qquad (3)
```

These are real reference values. At $`(aL,L/2)`$ the derivatives in (2) are unchanged, and the second derivatives in an $`O(\ln L)`$ neighborhood are $`O(1/L)`$. Hence

```math
F(K,h)=L/2-\tfrac12\log_3 L+\log_3\ln L+o(1),\qquad
F(K,h)+h=L-\tfrac12\log_3 L+o(1).
```

In particular, for any fixed $`C\ge0`$ and $`k=4\lceil(K+C)/4\rceil`$, there is an absolute $A$ such that for all sufficiently large $L$ depending on $C$,

```math
\Pr(S_k\le h)\le A\,3^{-dC} R/\ln L,\qquad
\Pr(S_k\le-h)\le A\,3^{-dC}\eta . \qquad (4)
```

Indeed, shifting the first argument by $`C+O(1)`$ adds $`dC+O(1)+o(1)`$ to both exponents, with the bounded rounding loss absolute. This proves (4) by (1). The logarithm of a logarithm in (3) will matter because many repair patterns can use the same list.

## A score for every shorter design

For each integer $`0\le k\lt K`$, write $`\Delta=K-k`$. Select a nonnegative attainable score $v$ nearest to $`kh/K`$. This changes the score by at most one, even when $k$ is odd. Write $`p_k=\Pr(|S_k|=v)`$. There is an absolute $`b\gt0`$ such that simultaneously for all these counts

```math
p_k\ge b\,\frac{R}{\ln L}\,3^{0.08\Delta},
\qquad
p_k3^{-v}\ge b\,\eta\,3^{0.17\Delta}. \qquad (5)
```

To see this, keep the mass at $`+v`$. For large $k$, (1) and homogeneity bound it below by a constant times

```math
(L+1)^{-1/2}\,3^{-(k/K)F(K,h)}.
```

The same bound for the weighted mass uses $`F(K,h)+h`$ in the exponent. A smaller absolute constant works for bounded $k$, including zero, by the positive mass of each attainable score. At $`k=K`$ these expressions have the target orders above. Per unit decrease in $k$ the two base-three exponent gains tend to $`1/(2a)\gt0.08`$ and $`1/a\gt0.17`$. This proves the uniform assertion. The score is proportional to the **actual** first count. A single common score would not test short lists.
