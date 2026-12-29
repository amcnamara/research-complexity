# A necessary concentration of mixed moments

The [matched laws](moments.md) put very little probability on their largest magnitudes. Here we prove that concentration of this kind is necessary on the **actual common cube**, with no assumption of symmetry. This also gives a conditional improvement in the power of the exponent.

## Statement

Use a [good restriction](tradeoff.md#from-observations-to-a-fixed-cube) of dimension $b$ and a common upper bound $H\ge 2$ on the two coefficient norms and magnitudes. A constant decoder fails. A projection or XOR up to negations gives a signed parity polynomial of norm at most $`H^2`$, so $`H^2\ge 3^b`$. Every other table has one exceptional entry. Orient the scores $f,g$ so the exceptional entry is $(+,+)$. Thus $D(f,g)$, positive exactly there, is parity up to a fixed sign. Absolute values lie in $[1,H]$.

Give the free bits **any** independent probabilities $`p_i\in(0,1)`$ and denote this law by $\pi$. Define

```math
 \tau=\max_i\max(p_i,|1-2p_i|),\qquad L=\ln H,\qquad
 K=\left\lfloor\frac{b\ln(1/\tau)}{8 L}\right\rfloor .
```

For uniform bits $`\tau=1/2`$ and at bias $`1/3`$ we have $`\tau=1/3`$. Take $`\tau^{b/2}\le 1/9`$ and set

```math
 h=\left\lceil\sqrt{61440 L/K}\right\rceil,\qquad
 m=\lfloor K/(4h)\rfloor,\qquad T=m^2/960 .
```

Use these parameters when $`K\ge 1`$ and $`K\ge4h`$. There are positive integers $a,c$ with $`K/8\le a\le K/2`$ and $`c\le a`$ such that, with norms under $\pi$,

```math
 Y=|f|^a |g|^c,\qquad
 \boxed{\ \ln(\|Y\|_4/\|Y\|_1)\ge T\ }.                       \qquad (1)
```

One may interchange the two scores. The test depends on the law and the restriction. The same scores have to meet the conclusion for **every** such choice.

In particular the set $`Y\gt e^T\mathbb E Y`$ has probability at most $`e^{-T}`$ and carries at least $`1-e^{-T}`$ of the fourth moment. Indeed on its complement $`Y^4\le e^{3T}(\mathbb E Y)^3Y`$. Since $`4a,4c`$ are even, the fourth-moment weight in each answer class is at least $4/9$ by (2) below. For large $T$ the same rare set must carry substantial weight in **both** classes.

For biases bounded away from zero and one and $`L=o(b^{3/4})`$, the size requirements hold eventually and

```math
 T=\Omega\!\left(\min\{K^2,K^3/L\}\right)
   =\Omega\!\left(\min\{b^2/L^2,b^3/L^4\}\right).
```

Thus near $`L=\Theta(\sqrt b)`$ some test needs probability $`\exp(-\Omega(b))`$ to support almost all its fourth moment. If all the ratios in (1) are at most $`H^{O(1)}`$ on even **one** good cube and one such product law, then $`L=\Omega(b^{3/5})`$. The same conditional conclusion holds if each attained magnitude pair has probability at least $`H^{-O(1)}`$, since the maximum then controls the first moment within that factor. For $`b=\Theta(n)`$ and polynomial face budgets in outer length $N$ this cuts the conditional ambiguity range to $`n=O((\log N)^{5/3})`$. Neither extra condition is automatic.

## Why a square of exponents costs curvature

Put $`W_x=|f|^{x_1}|g|^{x_2}`$ at a real vector $x$, $`F(x)=\ln\mathbb E_\pi W_x`$, and write $`\nu_x`$ for the law with density $`W_x/\mathbb E_\pi W_x`$ relative to $\pi$. The finite log moment function is smooth and convex. Its directional derivative is the tilted mean of the corresponding linear combination of the two log magnitudes. Its second derivative is the tilted variance.

For integers $`0\le x_1,x_2\le 2K`$, the signed expectation obeys

```math
 \left|\mathbb E_\pi D(f,g)f^{x_1}g^{x_2}\right|
 \le \tau^b H^{x_1+x_2}\le \tau^{b/2}\le 1/9.               \qquad (2)
```

The absolute value of the expectation of parity times any ordinary unit monomial is at most $`\tau^b`$ by independence, with factors $`-p_i`$ on the support and $`1-2p_i`$ off it. Use submultiplicativity. Since $`\mathbb E W_x\ge1`$, (2) forces a particular sign cell to have probability between $4/9$ and $5/9$ under $`\nu_x`$. It is the cell

```math
 ((-1)^{x_2},(-1)^{x_1}).
```

Indeed $`D(s,t)s^{x_1}t^{x_2}`$ on the four signs is constant except there.

Take two nonnegative integer directions $u,v$ with entries at most $h$ and odd determinant. On $`x=iu+jv`$ for $`0\le i,j\le 2m`$ all coordinates are at most $K$. The four corners of each unit square in the index grid prescribe **four different** cells since the directions are independent modulo two. At least one edge has total variation distance at least $1/6$ between its endpoint laws. Otherwise at one corner the total mass of the four prescribed cells would exceed $`4(4/9)-4/6\gt1`$ by paths of lengths zero, one, one and two.

On such an edge from $x$ to $`x+w`$, where $w=u$ or $v$, the likelihood ratio under $`\nu_x`$ is $`W_w/\mathbb E_{\nu_x}W_w`$. Cauchy–Schwarz gives

```math
 4\,\mathrm{TV}(\nu_x,\nu_{x+w})^2
 \le e^{F(x+2w)-2F(x+w)+F(x)}-1.
```

Consequently the indicated second difference is at least $`\ln(10/9)\ge1/10`$. We only use edges of squares inside $`[0,m]^2`$, so their forward second differences are within $`[0,2m]^2`$.

## Accumulating the loss

Let $G(i,j)$ be any affine function of the indices minus $`F(iu+jv)`$ that is nonnegative on $`[0,2m]^2`$. This is concave. We claim

```math
 G(m,m)\ge m^2/480.                                        \qquad (3)
```

For a row $`0\le j\le m`$ write $`g_i=G(i,j)`$. Its nonnegative curvatures satisfy

```math
 \sum_{i=0}^{m-1}(i+1)(2g_{i+1}-g_i-g_{i+2})
   =g_m-g_0-m(g_{m+1}-g_m)\le2g_m\le4G(m,m).
```

The forward slope at $m$ is at least $`-g_m/m`$ by concavity out to $2m$. Reflecting $(m,j)$ across the center gives the last bound. Sum over rows and columns. For each of the $`m^2`$ squares indexed by $`0\le i,j\lt m`$, choose a witnessing edge. Its weighted contribution is at least $`(\min(i,j)+1)/10`$. Each edge can be used at most twice. Counting squares with both indices at least each threshold gives

```math
 \frac{m(m+1)(2m+1)}{60}=\frac1{10}\sum_{k=1}^m k^2
 \le16(m+1)G(m,m).
```

This proves (3).

## Separating changes of direction from changes of power

Curvature in different directions could come entirely from switching which score dominates. To control this, take all consecutive reduced fractions $`p/q\lt p'/q'`$ in $[0,1]$ of denominators at most $h$. Put $`u=(q,p), v=(q',p')`$. Then $`qp'-q'p=1`$ and $`q+q'\gt h`$. These [Farey properties](https://mathweb.ucsd.edu/~jmckerna/Teaching/17-18/Spring/104C/l_15.pdf) follow by starting at $0/1,1/1$. Between neighbors of determinant one any intermediate reduced vector is a positive integer combination of the two by the inverse matrix. At the next denominator insert exactly the sums that become eligible. Both new determinants are again one.

There are at least $`h^2/8`$ such intervals. Among positive pairs of entries at most $h$, at most $`h^2\sum_{k\ge2}k^{-2}\le3h^2/4`$ are noncoprime, using the first term and an integral. At least half the coprime pairs are on or below the diagonal, and $0/1$ gives the extra endpoint.

Set $`P=4mh`$ and $`\psi(t)=F(P,Pt)/P`$. Its derivative is nondecreasing in $[0,L]$. Some interval $`[t_0,t_1]=[p/q,p'/q']`$ has derivative increase at most $`8L/h^2`$. For this pair use

```math
 G(i,j)=i q\psi(t_0)+j q'\psi(t_1)-F(iu+jv).
```

It is nonnegative on the required box. The point $`iu+jv`$ is a convex combination of $`(P,Pt_0),(P,Pt_1)`$ and the origin with the first two weights $`iq/P,jq'/P`$, and $F(0)=0$.

Write $`z=m(u+v)=(a,c)`$, $`\theta=q/(q+q')`$ and $`t=\theta t_0+(1-\theta)t_1=c/a`$. Split $`G(m,m)`$ into

```math
 a[\theta\psi(t_0)+(1-\theta)\psi(t_1)-\psi(t)]
   +\left[\frac{a}{P}F((P/a)z)-F(z)\right].
```

By the two endpoint tangents the first summand is at most

```math
 a\theta(1-\theta)(t_1-t_0)(\psi'(t_1)-\psi'(t_0))
 \le\frac{m}{q+q'}\,\frac{8L}{h^2}
 \le\frac{8mL}{h^3}\le\frac{m^2}{960}.
```

Here $`m\ge K/(8h)`$ and $`h^2\ge61440 L/K`$. By (3) the second summand is at least $T$. Finally $`P/4\lt a\le P/2`$, so convexity on the ray from zero gives

```math
 T\le F(4z)/4-F(z)=\ln(\|Y\|_4/\|Y\|_1).
```

This proves (1). The estimate uses the biased parity functional on the same actual restriction at every exponent. It gives a necessary tail condition. A small count of face units alone has yet to give the required upper bound on these moment ratios.
