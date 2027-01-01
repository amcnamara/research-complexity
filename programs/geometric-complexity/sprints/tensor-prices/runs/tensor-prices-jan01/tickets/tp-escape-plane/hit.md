# One cardinality cap certifies all hit losses

ESCAPE · [slack](../../../../../../OBLIGATIONS.md) · author proof for the [mask pair incidence](../tp-escape-residual/grid.md#statement). The sign issue already occurs on a single real count between one and two. A scalar concentrated at $`3/2`$ has zero variance and respects a cap of three, yet its loss is $`-1/8`$.

## Capped moment lemma

Use real Boolean variables $`X_1,\ldots,X_k`$ with $`X_i^2=X_i`$, reducing products to squarefree form. Write $`x_W=\sum_{i\in W}X_i`$, $`z=x_{[k]}`$ and $`g(x)=(x-1)(x-2)/2`$. Take an integer $`s\ge3`$, $`m=\max(8,\lceil4\sqrt s\rceil)`$, $`t=m+2`$. Suppose a real linear form $L$ on reduced polynomials through degree $`2t`$ satisfies

```math
 L(q^2)\ge0\quad(\deg q\le t),\qquad
 L((s-z)q^2)\ge0\quad(\deg q\le t-1).
```

Then **simultaneously for every** $`W\subseteq[k]`$ we have $`L(g(x_W))\ge0`$. There is no normalization requirement. Each nonnegative combination of evaluations on masks of size at most $s$ satisfies the hypotheses. Their two matrices use at most $`2\sum_{j\le t}\binom kj`$ total rows, independent of the number of tested subsets.

### A polynomial for the gap

For $`9/10\le\beta\le11/10`$, set $`a=\sin(\beta/m)`$ and for $`0\le x\le s`$ use

```math
 u=m\arcsin(a\sqrt{x}),\qquad
 P(x)=\frac{1-T_m(1-2a^2 x)}{2x}=\frac{\sin^2 u}{x},\qquad
 R(x)=xP(x)^2 .
```

Here $`T_m(\cos v)=\cos(mv)`$. Thus $P$ is a polynomial of degree at most $`m-1`$, using its removable value at zero. The phase is real since $`a\sqrt s\le 11/40`$.

Choose $`\beta`$ with $`R(1)=R(2)`$. To see existence, $`u(1)=\beta`$ and

```math
 \beta\sqrt{x}\le u(x)\le
 \frac{\beta\sqrt{x}}{\sqrt{1-(\beta\sqrt{x}/m)^2}}\qquad(1\le x\le3)
```

by convexity of arcsine and the upper bound by its final derivative times the argument. At $`\beta=9/10`$ the phase at two lies between $`9\sqrt2/10`$ and $`3/2`$. Thus

```math
 R(1)\lt (79/100)^4\lt (95/100)^4/2\lt R(2).
```

At $`\beta=11/10`$ we have $`R(1)\gt (88/100)^4\gt 1/2\ge R(2)`$. Continuity gives the choice with common value at least $`\sin^4(9/10)\gt (78/100)^4\gt 1/3`$. The sine comparisons follow from the alternating Taylor bounds through terms of orders seven and five on these arguments.

For $`3\le x\le s`$, $`R(x)\le1/x\le1/3`$. For $`0\lt x\le3`$ we have $`0\lt u\lt\pi`$ by the bounds above and monotonicity. In the increasing coordinate $u$ we have

```math
 \frac{d^2}{du^2}\log R
   =-\frac4{\sin^2 u}+\frac2{m^2\sin^2(u/m)}\lt0
```

because $`|\sin u|\le m\sin(u/m)`$ by iterating sine addition. The horizontal chord at the two equal values gives $`R(x)\ge R(1)`$ between one and two, and $`R(x)\le R(1)`$ outside, including zero. Put $`Q=P/P(1)`$. Consequently

```math
 p(x)=g(x)(1-xQ(x)^2)\ge0\quad(0\le x\le s),\qquad
 g(x)=p(x)+3\binom x3 Q(x)^2 .                                      \qquad (1)
```

The sign reversal inside the gap is essential. The second term in (1) can be negative there. It will be a sum of squares on Boolean inputs.

### Interval and Boolean squares

The degree of $p$ is at most $`2m+1`$. Write

```math
                p(x)=x\sum_j A_j(x)^2+(s-x)\sum_j B_j(x)^2
                \quad(\deg A_j,\deg B_j\le m).
```

Indeed $`(1+v^2)^{2m+1}p(sv^2/(1+v^2))`$ is a nonnegative even polynomial on the line, hence a sum of squares of real polynomials of degree at most $`2m+1`$ by pairing conjugate roots and halving even real multiplicities. Average with the expression at $`-v`$ to split into even squares and odd squares. Their bases have the forms $`b(v^2)`$ and $`v a(v^2)`$ of degree at most $m$ in the inner polynomial. Divide by the prefactor and substitute $`v^2=x/(s-x)`$. Each inner polynomial divided by $`(1+v^2)^m`$ becomes a polynomial of degree at most $m$ in $x$. The remaining multipliers are $`(s-x)/s`$ and $`x/s`$. This proves the identity, including the endpoints.

Set $`x=x_W`$. For each term, reducing in the Boolean ring gives

```math
 \begin{aligned}
 x A^2 &= \sum_{i\in W}(X_i A)^2,\\[0pt]
 (s-x)B^2 &=(s-z)B^2+\sum_{i\notin W}(X_i B)^2,\\[0pt]
 \binom x3 Q^2&=\sum_{\{i,j,l\}\subseteq W}(X_iX_jX_l Q)^2 .
 \end{aligned}
```

The last equality uses the expansion into unordered distinct triples. Even for an empty or singleton $W$ the identities hold. The largest square base degree is $`3+(m-1)=t`$, and every base next to the cap has degree at most $m$. This proves the lemma. Its trigonometric coefficients occur solely in the proof. The two matrix tests use only integer forms in the moments.

## Comparison

[Kurpisz, Potechin and Wirth, Theorem 1](https://arxiv.org/pdf/2107.04100#page=3) bound the sum of squares degree for consecutive roots on an entire Boolean cube. Here the roots are fixed at one and two. One localizing matrix for a cap on the **ambient** count allows degree $`O(\sqrt s)`$ even when $`|W|`$ and $k$ greatly exceed $s$. Applying a cube bound separately on each short support would keep the cost of listing supports. The intended use is a single pair of matrices for a whole optional set. This is a derivation with priority open, awaiting independent review.
