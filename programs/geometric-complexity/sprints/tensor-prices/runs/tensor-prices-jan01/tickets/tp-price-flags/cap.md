# A marked facet forces the dimension factor for the center test

**PRICE · [slack](../../../../../../OBLIGATIONS.md) · author limitation.** On an infinite sequence of sizes the factor of order $k$ in [the simultaneous domination (7)](centers.md#constructing-the-next-matrix-or-certifying-acceptance) is necessary even if the center can use **any** of the allowed near-negative functionals. Many individual masks whose centered quadratic reading is at most $`1/2`$ require count caps of order $`\sqrt k`$ on the surviving words. In fact for a particular fixed family **every member** requires such a cap. This is on a forbidden reading, not on a genuine mixture. The conclusion concerns a uniform improvement of the center step. It does not give a price lower bound, even for arbitrary variants of the center test.

## An actual marked ray

Take a large prime $p$, $`r=p^2`$, $`k=3r`$, $`s=\lfloor p/256\rfloor`$ and $`C=r^4`$. Use one anchor, $r$ data labels and $`f=2r-1`$ fillers. Write $`Y_1`$ for the pair array of the anchor and $`r-1`$ uniform fillers, $`Y_0`$ for that of $r$ uniform fillers and $`Y_D`$ for the single all-data mask. Consider

```math
              Y=C Y_1-s^2 Y_0+Y_D,\qquad \mu=C-s^2+1.
```

Here $`\mu`$ is its mass. The pair entries are nonnegative for large $r$, since the only possible subtraction is on filler pairs, of positive limiting frequency $`1/4`$ in both uniform arrays. Let $a$ be the anchor bit of a word, $j$ its data count and $l$ its filler count. Write $`u=(r-1)/f`$, $`v=(r-1)(r-2)/(f(f-1))`$, and $`u'=r/f`$, $`v'=r(r-1)/(f(f-1))`$. The unnormalized mode $01$ word loss is

```math
 \begin{aligned}
 F &= C\left[(1-a)\left(1-u l+v\binom l2\right)
                         + a v\binom l2\right]\\[0pt]
    &\quad -s^2\left(1-u'l+v'\binom l2\right)+g(j),
                  \qquad g(j)=(j-1)(j-2)/2 .                         \qquad (1)
 \end{aligned}
```

Every word with $`a=1`$, $`l=0`$, $`j=s`$ is a strict violation. After multiplying the array by $`f(f-1)`$ all entries are polynomial-sized integers. It is a marked facet normal on the specified flags body. Indeed the integer forms fixing all coordinate ratios to a chosen positive one are protected by $`H_0`$, also at zero coordinates. As in [the marked-list argument](multiplier.md#actual-lists-and-their-packed-readings) the normal cone of the exposed face is a ray, and every nonzero successful initial reading is proportional to this array. The words just described are therefore violations at every such reading, with at least the normalized grid gap there.

## Every allowed center has small count moments

Let $L$ be any normalized functional on reduced word polynomials positive on squares of base degree at most three, with $`L(F)\le0`$. This includes every center of [the full test](centers.md#one-fixed-family-of-tests) on this input, since the small allowance is less than the normalized gap and (1) just rescales the objective. Point evaluations at the displayed violations are available at every stage that preserves them. We use only moments through degree six.

For large $r$ the univariate quadratic

```math
                1-u l+v\binom l2-\frac1{100}\left(1+\binom l2\right)
```

is positive on the entire real line. Its limiting coefficients give $`0.99-0.62l+0.12l^2`$, of negative discriminant. Thus it is a sum of affine squares. After multiplication by $`1-a`$ this is still a sum of squares on bits. Also $`\binom l2`$ and $`a\binom l2`$ expand in pair and triple indicator squares. Using $`v\ge1/100`$ and $`C/100-s^2 v'\ge C/200`$ eventually, (1) gives

```math
              0\ge L(F)\ge
       \frac{C}{200}L\left(1-a+\binom l2\right)-s^2+L(g(j)).         \qquad (2)
```

Since $`g(j)\ge j^2/4-5/4`$ by an affine square, put $`\eta=200(s^2+2)/C`$ to obtain

```math
      L\left(1-a+\binom l2\right)\le\eta,\qquad
      L(j^2)\le4(s^2+2),\qquad L(l^2)\le3 .                           \qquad (3)
```

The last bound follows from $`L(l)^2\le L(l^2)\le L(l)+2\eta`$. We never assume that the functional comes from a probability distribution.

## One fixed family of directions

Index the data by pairs of residues modulo $p$. Take the $`p^2`$ lines $I$ given by the graphs of $`y=bx+c`$ with $`b,c`$ ranging over those residues. Each point is on $p$ lines and each pair is on at most one, by subtraction and primality. Complete each line to a mask $`A_I`$ by adjoining the anchor and the same $`r-p-1`$ fillers. Let $Q$ count the selected fillers from this fixed padding and $`j_I`$ the selected data from the line. The centered hit is $`a+Q-3/2+j_I`$. Use

```math
       (a+Q-3/2)^2=1/4+2(1-a)(1-Q)+2\binom Q2 .
```

Its $L$ value is at most $`1/4+2\eta`$ by (3), since $`(1-a)Q`$ and the difference of the two filler pair counts have nonnegative $L$ values. In particular $`L(Q^2)\le L(l^2)\le3`$. Averaging over lines gives

```math
 \begin{aligned}
 \mathbb E_I L(j_I^2)&\le L(j)/p+L(j^2)/p^2,\\[0pt]
 \mathbb E_I L\big(2(a+Q-3/2)j_I\big)&\le 2 L(Qj)/p .
 \end{aligned}
```

For the first bound expand ordered distinct pairs and use nonnegativity of all pair moments. For the second, $`(3/2-a)j_I`$ is nonnegative on average by the singleton and complemented pair squares. From (3) and Cauchy–Schwarz, $`L(j)\le3s`$, $`L(Qj)\le5s`$ for large $s$. Consequently

```math
       \mathbb E_I L((a+Q-3/2+j_I)^2)
       \le 1/4+2\eta+13s/p+4(s^2+2)/p^2\lt1/3 .                     \qquad (4)
```

At least a third of these masks have quadratic reading at most $`1/2`$. Yet **for each line** choose $s$ points on that line, the anchor and nothing else. This is one of the violations of (1). Thus for $`v_x=(1,x)^\top`$ and $`a_I=(-3/2,\mathbf1_{A_I})^\top`$, every common $B$ dominating $`v_xv_x^\top`$ at all surviving violations satisfies

```math
                        a_I^\top B a_I\ge(s-1/2)^2
                                \qquad\text{for every }I.            \qquad (5)
```

If $`B\preceq D(L(v_xv_x^\top)+3\alpha I)`$ with $`\alpha=1/(100(k+1))`$, test on a direction from (4) with reading at most $`1/2`$. The term inside parentheses reads at most $`1/2+3\alpha(r+9/4)\le1`$. Hence $`D\ge(s-1/2)^2=\Omega(k)`$. Even an arbitrary simultaneously valid count cap per mask needs value at least $`s+1`$ on this entire family.

The example separates two possible next steps. Improving (7) of the center proof uniformly over its inputs cannot by itself lower the exponent this way. On a genuine input there are no actual violating words. A test using that asymmetry or supplying different certificates on different parts of the surviving set remains possible. This argument requires neither a hardness hypothesis nor a restriction on other changes at the old slots.
