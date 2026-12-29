# A common formula up to the last block

**Upper bound.** Let $`q=mh`$ with $m$ and $h$ powers of two at least two. On the [same family](https://github.com/amcnamara/research-complexity/blob/3db3894696e917ac8a36424295c1ebb2057256f4/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-even-winding/result.md#model), one binary expansion of total order at most $`3q`$ suffices at every population $`k\le 3q-h`$. All three orders in each product are multiples of $h$. The expansion is independent of the supplied face. In particular at $`h=2`$ it uses only even winding orders and works through $`3q-2`$.

## The rounded problem

Use $`(A,B,E,F)=(R_+,L_-,L_+,R_-)`$, $`D=A-F`$, $`z=D-1`$ and $`W=z+4q`$. Then $`A=F+z+1`$, $`E=B-z`$ and $`k=A+E=B+F+1`$. The answer is $`[z\ge0]`$ under $`3|2z+1|\ge2k-1`$. Set

```math
 b=\lfloor B/h\rfloor,\qquad f=\lfloor F/h\rfloor,\qquad
 w=\lfloor W/h\rfloor,\qquad s=w-4m .
```

We have $`m\le w\lt7m`$ and the answer is $`[s\ge0]`$. Use the inequalities

```math
 \begin{aligned}
 b+f&\le3m-2,\qquad -1-f\le s\le b,\\[0pt]
 s\ge0&\ \Longrightarrow\ b+f\le3s+2,\quad f\le2b+1,\\[0pt]
 s\lt0&\ \Longrightarrow\ b+f\le-3s-1,\quad b\le2f+1 .
 \end{aligned}
```

Indeed $`B+F\lt(3m-1)h`$ gives the first bound. For the others, write $`r=\max(z,-1-z)`$ and take $`(X,Y)=(B,F)`$ on a one and $`(F,B)`$ on a zero. The original inequalities give $`r\le X`$, $`X+Y\le3r+1`$ and hence $`Y\le2X+1`$. Divide by $h$ and round down as in the [inclusive lemma](https://github.com/amcnamara/research-complexity/blob/1ab55ae092d0b4caeb9e25a202a067f68f321ec9/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gap-intervals/rounded.md#including-the-endpoints). The rounded excess is $s$ on a one and $`-1-s`$ on a zero.

The first bound saves one unit over the [full cap construction](https://github.com/amcnamara/research-complexity/blob/3db3894696e917ac8a36424295c1ebb2057256f4/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-even-winding/construction.md). It does not recover the ordinary unrounded margin. For instance at $`m=8,h=2`$ take $`(B,F,W)=(24,16,77)`$. Here $`k=41`$, $`z=13`$ and the margin holds with equality. At $`(b,f,w)=(12,8,38)`$ the [older carry](https://github.com/amcnamara/research-complexity/blob/00a63139f0fc10ffa3b36468512807118cf7c0b0/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-winding-cost/digits.md#the-polynomial) gives the wrong answer. It uses the bit of weight eight of $`12+J(-2)=16`$ where it needs one.

## Replacing the carry

Write $`C_i(v)=\binom vi\bmod 2`$. The [alternating digit function](https://github.com/amcnamara/research-complexity/blob/00a63139f0fc10ffa3b36468512807118cf7c0b0/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-winding-cost/digits.md#alternating-digits) on signed integers is

```math
 J(0)=0,\qquad J(v)=4J(\lfloor(v+1)/4\rfloor)+(v\bmod2).
```

We use three facts from that calculation. On positive integers $`0\le J(v)\lt2v`$. For $`d\ge1`$ we have $`d\le J(-d)\le3d-2`$. For each power of four $r$, the bit of weight $r$ of $`J(v)`$ is that of $`v+(r-1)/3`$ and all other places are zero. In particular $J$ respects congruences modulo powers of two.

We need the sharper bound for **odd** $`d\ge3`$,

```math
 J(-d)\le3d-4.
```

To see this put $`u=\lceil(d-1)/4\rceil\ge1`$. Then $`4u\le d+1`$ and $`J(-d)=4J(-u)+1\le12u-7\le3d-4`$. At $`d=1`$ the value is one.

For $`p=1,2,4,\ldots,m/2`$ define

```math
 T_p=C_p(w)\,C_{m-p}\!\left(b+pJ(\lfloor w/p\rfloor)\right),\qquad
 U=1+C_m(b)+C_m(w)+\sum_{p\lt m}T_p .
```

Here and below the sum is over these powers of two and the arithmetic in the formula is binary. A choice of $p$ costs $p$ for the first bit and at most $`m-p`$ for the second factor. The coefficient calculation is given below. We add all the tests. No branch advice is used.

With $`(i,j,a)=(C_m(b),C_m(f),C_m(w))`$ and $`(x,y,t)=(C_{2m}(b),C_{2m}(f),C_{2m}(w))`$, use the polynomial

```math
 P=1+x+t+a(x+y)+(1+U)\big(j+a+(i+j)a+x+y+t\big).
```

This uses the [previous truth table](https://github.com/amcnamara/research-complexity/blob/00a63139f0fc10ffa3b36468512807118cf7c0b0/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-winding-cost/digits.md#why-the-bit-is-correct). To check its hypotheses let $`I=\lfloor b/m\rfloor`$, $`K=\lfloor f/m\rfloor`$ and $`N=\lfloor s/m\rfloor`$. Then $`I+K\le2`$, $`-1-K\le N\le I`$, $`I=2`$ forces a one and $`K=2`$ forces a zero by the side inequalities. Substituting in $P$ leaves four requirements.

| Quotients | Needed $U$ |
| --- | --- |
| $`N=0,\ K=1`$ | $1$ |
| $`N=0,\ I=2`$ | $0$ |
| $`N=-1,\ I=1`$ | $1$ |
| $`N=-1,\ K=2`$ | $0$ |

## Counting the contributing powers

By the binary digit test, $`T_p=1`$ exactly when $`\lfloor w/p\rfloor`$ is odd and

```math
 \lfloor b/p\rfloor+J(\lfloor w/p\rfloor)+1\equiv0\pmod{m/p}.
```

Indeed $`m-p`$ selects all the bits from $p$ to $`m/2`$. Write $`H_m(b,w)`$ for the **integer** number of contributing powers. Both arguments can be translated by multiples of $m$ without changing the count, also for signed arguments with division rounded down. This follows from the congruence property of $J$. Equivalently start with $`H_1=0`$ and use

```math
 H_m(u,v)=[v\text{ odd}]\,[m\mid u+J(v)+1]
      +H_{m/2}(\lfloor u/2\rfloor,\lfloor v/2\rfloor).
```

The following three rules suffice.

| Conditions | $`H_m(u,v)`$ |
| --- | --- |
| $`u,v\ge0,\ u+2v\lt m`$ | $0$ |
| $`v=-d,\ d\ge1,\ u\lt m,\ u+d\ge m,\ u+3d\le2m+2`$ | $0$ |
| $`v=-d,\ d\ge1,\ 0\le u\le m-2,\ u+3d\le m+2`$ | $1$ |

Prove them by induction. At $`m=1`$ the last case is empty. For larger $m$ use the recursion.

* In the first row an odd $v$ gives $`0\lt u+J(v)+1\le u+2v\lt m`$. The row persists after halving.
* In the second row, for odd $`d\ge3`$ the quantity $`u+J(-d)+1`$ is strictly between $m$ and $`2m`$. At $`d=1`$ it is $`m+1`$. Halving preserves the row since $`\lfloor u/2\rfloor+\lceil d/2\rceil\ge m/2`$ and $`\lfloor u/2\rfloor+3\lceil d/2\rceil\le m+2`$.
* In the last row, odd $`d\ge3`$ gives $`0\lt u+J(-d)+1\le m-1`$. Thus the first test contributes exactly when $`u=m-2`$, which forces $`d=1`$. In that case halving moves to the second row. Otherwise halving preserves the last row. In particular $`\lfloor u/2\rfloor+3\lceil d/2\rceil\le m/2+2`$. The unique power is the leading power of two in $`m-1-u`$, since this number rounds down by half at each step until it is one.

For $`N=-1`$ set $`v=w-3m=m+s\ge0`$. When $`I=1`$ put $`u=b-m`$. The two negative-side bounds give $`b\le-2s-1`$, so $`u+2v\lt m`$. When $`K=2`$ take $`u=b`$ and use $`b\le-3s-1-2m`$ to get the same conclusion. Thus $`H_m=0`$ and $`U=C_m(b)`$ as required.

For $`N=0`$ put $`d=5m-w=m-s\ge1`$. We have $`b\ge m-d`$ and $`b+f+3d\le3m+2`$. When $`K=1`$ and $`b\lt m`$, the second row applies at $`u=b`$ and $`U=1`$. When $`K=1`$ and $`b\ge m`$, use $`u=b-m`$. When $`I=2`$ use $`u=b-2m`$. In both latter cases the population bound gives $`0\le u\le m-2`$ and the margin gives $`u+3d\le m+2`$. The last row makes $`U=C_m(b)`$. This finishes the table. The cap matters precisely where it keeps $u$ away from $`m-1`$.

## Order in the original coordinates

In the binary field, $`C_{m-p}(b+pJ(\lfloor w/p\rfloor))`$ is the coefficient of $`X^{m-p}`$ in

```math
 (1+X)^b
 \prod_{\substack{r=1,4,16,\ldots\\ pr\le m-p}}
 \left(1+X^{pr}\,C_r\big(\lfloor w/p\rfloor+(r-1)/3\big)\right).
```

This follows from the digit identity for $J$ and $`(1+X)^{pr}=1+X^{pr}`$. By Vandermonde, each shifted bit expands into orders $`j\le r`$ on $`\lfloor w/p\rfloor`$, hence into $`C_{pj}(w)`$. On one coordinate the product of two binomial bits tests the union of their one digits. Its order is at most the sum. Each selected power of $X$ therefore pays for its full order. After multiplying by $`C_p(w)`$, every summand in $U$ has order at most $m$. The other factor multiplying $`1+U`$ costs at most $`2m`$, so $P$ costs at most $`3m`$.

Finally $`C_i(\lfloor V/h\rfloor)=C_{ih}(V)`$ for each raw count $V$. This gives the claimed total order $`3mh=3q`$, with even the two count orders divisible by $h$.

[Transition.lean](Transition.lean) checks the three regions and periodicity. [Extension.lean](Extension.lean) proves the common result for both answers from the raw inequalities. The order calculation is by hand. [products.py](products.py) expands the formula into actual binomial products and checks the costs and values.
