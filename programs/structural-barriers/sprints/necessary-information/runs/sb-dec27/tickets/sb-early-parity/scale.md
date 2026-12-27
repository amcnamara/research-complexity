# Which uncertainty sets the price?

Use the [assigned experiment](prediction.md). Put $`L=\log_3(1/\eta)`$, $`B=\lceil1/\eta\rceil`$, $`R=\sqrt\eta`$ and $`p_0=R/\ln L`$. The independent crossover probability for the one early bit is $`\epsilon=3^{-\nu}/2`$ with $`\nu=\alpha L`$. We keep the estimates uniform for $`0\le\epsilon\le1/2`$, writing $`\nu=\infty`$ for a perfect bit. In particular they apply when reliability varies with slack. Take the number of ladders to infinity first.

## Two levels on the same scale

Let $`D_3`$ denote Bernoulli relative entropy to base three. For $`k\gt0`$ and $`|v|\lt k`$ use the [circular score function](https://github.com/amcnamara/research-complexity/blob/31c1472666f2d06408606a4431f8c928f026d211/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-circular-menu/scale.md#the-coefficient)

```math
\begin{aligned}
F(k,v)&=kD_3\left(\tfrac12+\tfrac{v}{2k}\,\middle\Vert\,\tfrac34\right),\quad
F(k,-v)=F(k,v)+v,\quad c=F(1,0)=\log_3(2/\sqrt3),\\[0pt]
d(k,v)&=F_k(k,v)=\tfrac12\log_3(4(1-v^2/k^2)/3),\\[0pt]
\lambda(k,v)&=-F_v(k,v)=\tfrac12\log_3(3(k-v)/(k+v)).
\end{aligned}
\qquad (1)
```

Define $`H=\tfrac32L-\log_3\ln L`$, $`A=\tfrac12L-\tfrac12\log_3 L+\log_3\ln L`$, $`D=L-\tfrac12\log_3 L`$. For $`0\le u\le L/4`$ let $`k(u)\gt2(H-u)`$ be the solution of

```math
F(k(u),H-u)=A.
```

Let $z$ solve $`F(k(z),z)=D`$. Set

```math
U=\min(\nu,z),\qquad h=H-U,\qquad K=k(U),\qquad
K_*=k(z),\qquad h_*=H-z. \qquad (2)
```

The first level $h$ controls how often one can request more observations. The level $z$ measures the contribution of a single weak crossing to the parity of a whole ladder. The proof gives the optimal cost per site as $`K/2+O(1)`$.

For large $L$, $`k(u)`$ exists uniquely since $F$ increases from zero to infinity with $k$ on this branch. Its derivative is $`-\lambda(k(u),H-u)/d(k(u),H-u)\lt0`$. Throughout this interval $`k(u)\gt 2u`$, so $`F(k(u),u)`$ also strictly decreases. To check the crossing and its location, let $`a(t)\gt2(3/2-t)`$ be defined by

```math
F(a(t),3/2-t)=1/2,\qquad 0\le t\le1/4. \qquad (3)
```

By homogeneity and (1), $`k(tL)/L\to a(t)`$ uniformly on this compact interval. The unique solution of $`F(a(y),y)=1`$ is the earlier [two-score root](https://github.com/amcnamara/research-complexity/blob/31c1472666f2d06408606a4431f8c928f026d211/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-circular-menu/scale.md#the-coefficient). It has $`0.1495\lt y\lt0.1496`$, $`a(y)\simeq8.199307549`$. Thus the two sides straddle $D$ for $u$ near the ends of the interval, and $`z/L\to y`$. In particular $`8.19L\le K_*\le K\le k(0)\le8.65L`$ eventually. The [rational tests](experiments.md) check the brackets.

## Answer for fixed reliability exponent

By (2)–(3) the leading coefficient of $`mL`$ is

```math
\frac{a(\min(\alpha,y))}{2},\qquad y\simeq0.149549613. \qquad (4)
```

Here $`a'(t)=-\lambda(a(t),3/2-t)/d(a(t),3/2-t)\lt0`$. This is strictly below the open coefficient exactly for $`\alpha\gt0`$. At $`\alpha=0`$ it is approximately $`4.318476509`$. For $`\alpha\ge y`$ it reaches $`4.099653774\ldots`$. The [converse](converse.md) and [construction](construction.md) prove that the two levels actually price the experiment.

## Where saturation occurs

For fixed $`\alpha\lt y`$ let $`d,\lambda`$ be evaluated at $`(a(\alpha),3/2-\alpha)`$. Expanding (2) gives

```math
K=a(\alpha)L-\frac{\log_3 L}{2d}
+\frac{1-\lambda}{d}\log_3\ln L+o(1). \qquad (5)
```

To resolve the boundary, let $`x=3/2-y`$ and use $`d_v=d(a(y),v)`$, $`\lambda_v=\lambda(a(y),v)`$ for $`v=x,y`$. Put $`J=d_x\lambda_y+d_y\lambda_x\gt0`$. Then

```math
\begin{aligned}
z&=yL+\frac{d_x-d_y}{2J}\log_3 L
       +\frac{d_y(1-\lambda_x)}{J}\log_3\ln L+o(1),\\[0pt]
K_*&=a(y)L-\frac{\lambda_x+\lambda_y}{2J}\log_3 L
       +\frac{\lambda_y(1-\lambda_x)}{J}\log_3\ln L+o(1).
\end{aligned}
\qquad (6)
```

Indeed for $`b=K_*-a(y)L`$, $`s=z-yL`$ the linear left sides are $`d_x b+\lambda_x s`$ and $`d_y b-\lambda_y s`$ with right sides $`-\tfrac12\log_3 L+(1-\lambda_x)\log_3\ln L`$ and $`-\tfrac12\log_3 L`$. In the scaled variables the derivative matrix at the limit is nonsingular, so both unscaled changes are $`O(\ln L)`$ by local inversion. The second derivatives of $F$ are $`O(1/L)`$ here. Thus the Taylor remainders are $`o(1)`$, also for (5).

Since $`d_x\lt d_y`$, already $`\alpha=y`$ gives $`U=z`$ for sufficiently large $L$. The two prices have bounded remainders, so the finite-slack transition can be located **to bounded error in log odds**. More precisely $`K-K_*`$ is comparable to $`(z-\nu)_+`$ and $`k(0)-K`$ to $U$, by the derivative of $`k(u)`$ bounded away from zero and infinity on the relevant interval. These statements concern the thresholds. For the actual cost per site allow the additive $`O(1)`$ in each comparison. This distinguishes a diverging saving of lower order from a strict drop in the leading coefficient.
