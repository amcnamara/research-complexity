# Inclusive caps and the cost of ignoring winding digits

Write $B$ for the number of negative faces on the left and $F$ for those on the right. Write $A,E$ for the right and left positive counts. The right signed winding is $`D=A-F`$ and $`D-1=B-E`$. Thus $`B+F=k-1`$ at positive population $k$.

## Including the endpoints

In the [two polynomials](cover.md#evaluating-the-polynomials) replace $`(A,E)`$ by $`(B,F)`$, keeping $D$ unchanged. With the same dyadic scale $h$ this works for **all** $`k\le Nh`$, including equality. The degree is at most $`6h`$ for $`N=5`$ and $`7h`$ for $`N=6`$.

Indeed let $`r+1`$ be the positive one of $`D,1-D`$. Put $`(x,y)=(B,F)`$ when $`D\gt0`$, otherwise $`(x,y)=(F,B)`$. Then

```math
 r\le x,\qquad x+y=k-1\lt Nh,\qquad x+y\le3r+1 .
```

The side inequality uses $`r=B-E`$ or $`r=F-A`$. The last inequality is exactly the margin $`3|2D-1|\ge2k-1`$. Set $`(a,b,z)=(\lfloor x/h\rfloor,\lfloor y/h\rfloor,\lfloor r/h\rfloor)`$. We still have $`a+b\lt N`$, $`z\le a`$, $`a+b\le3z+2`$ and $`b\le2a+1`$. In particular $`y\le2x+1\le2(a+1)h-1`$. These are all the table requires. The previously strict population bound gains one because the two negative counts sum to one less than the positive counts.

## Which expansions are being compared

Suppose $`2q\lt n\le4q`$ with $q$ a power of two. Set $`W=D-1+4q`$. This is nonnegative on every input. Consider products

```math
 C_i(B) C_j(F) C_l(W),\qquad C_i(v)=\binom vi\bmod 2 .
```

Charge an expansion the largest total order $`i+j+l`$ it uses. Allow a separate expansion for each supplied address and sign. A **restriction at scale** $h$, a power of two dividing $q$, is $`h\mid l`$. There is no divisibility condition on $i,j$. These expansions ignore the lowest $`\log_2 h`$ winding bits because $`C_{th}(W)=C_t(\lfloor W/h\rfloor)`$. The restriction is on this particular coordinate system. Changing coordinates before imposing it can change the cost.

Every expansion yields a labelled polynomial of at most its charged degree by the [affine lift](cover.md#paying-for-the-observations). Conversely the [integral count projection](https://github.com/amcnamara/research-complexity/blob/f21bc0bcdb19fe811e8040e6a709c96f6edc8edd/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gap-degree/profiles.md#extracting-counts-without-averaging) gives the unrestricted order criterion at $`h=1`$ for the worst legal addresses. Indeed the four counts with any fixed list subtracted are integer affine functions of $`(B,F,W)`$ since $`A=D+F`$, $`E=B+1-D`$. Affine changes preserve the binomial order bound by coefficient extraction, and products of orders on one count combine by the size of the union of the selected subsets. Thus the unrestricted representation can be used to discuss necessary orders. For $`h\gt1`$ the projection alone imposes **no** such divisibility.

For $`h=q/2`$ the two upper polynomials are available under the restriction. Translating $W$ by an integer multiple of $h$ translates its quotient by an integer and preserves the scaled order bound by Vandermonde's identity, also with a negative shift by formal series. Here $`4q=8h`$. At $`n\le4q`$ the single unrestricted bit $`C_{4q}(W)`$ is the requested output and also meets the divisibility condition.

## An eight-row obstruction at every scale

Take $`q=mh`$ with $m,h$ powers of two, both at least two. At every cap $`n\ge3q-h+1`$ in this interval, the restricted expansion needs total order at least $`3q+h`$, even with one supplied face.

Use a common supplied **right negative**. Put $`B=bh`$, $`F=fh`$ and use the following pairs of windings. The last column gives the first quotient of $W$ by $h$. In each pair the second quotient is larger by $`2m`$.

| $b$ | $f$ | First $D$ | Second $D$ | First $`\lfloor W/h\rfloor`$ |
| --- | --- | --- | --- | --- |
| $0$ | $`3m-1`$ | $`h-3q`$ | $`1-q`$ | $m$ |
| $`m-1`$ | $m$ | $`-q`$ | $`q-h+1`$ | $`3m-1`$ |
| $m$ | $`m-1`$ | $`h-q`$ | $`q+1`$ | $`3m`$ |
| $`2m-1`$ | $m$ | $`-q`$ | $q$ | $`3m-1`$ |

All counts are legal. Set $`A=D+F`$ and $`E=B+1-D`$. In each row $`-F\le D\le B+1`$ and $`F\ge1`$. The first and fourth pairs use $`k=3q-h+1`$. Their least winning excess $r$ is $`q-1`$, enough since $`h\ge2`$. The inner pairs use $`k=2q-h+1`$ and have $`r\ge q-h`$, enough since $`q\ge2h`$. Thus $`k\le3r+2`$ throughout. Use the [same independent pools](https://github.com/amcnamara/research-complexity/blob/f21bc0bcdb19fe811e8040e6a709c96f6edc8edd/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gap-degree/profiles.md#independent-positions-for-the-lower-bound) for every row with the listed right negative fixed before choosing the others. Exactly three prescribed answers are one.

Now consider a column with $`i+j+l\lt3q+h`$ and $`h\mid l`$. Unless $i,j$ are also multiples of $h$ it vanishes on all rows, because $B,F$ are multiples of $h$. Otherwise divide the three orders by $h$ to get $`I,J,K`$ with $`I+J+K\le3m`$. It remains to sum $`C_I(b) C_J(f) C_K(z)`$ with $`z=\lfloor W/h\rfloor`$. For any power of two $p$ use

```math
 C_K(z+p)+C_K(z)=
 \begin{cases}
 0 & K\lt p,\\[0pt]
 C_{K-p}(z) & K\ge p .
 \end{cases}
```

This follows by multiplying by $`1+Z^p`$ in the binomial generating series. Within a pair take $`p=2m`$. Orders $`K\lt2m`$ disappear. For the rest we must sum a product of orders $`I,J,K-2m`$ of total at most $m$ on the four first triples.

* If $`I\lt m`$, compare first with third and second with fourth. The first coordinate changes by $m$ and the others by zero or $`2m`$ in absolute value. The displayed identity makes the summands equal in each comparison.
* If $`I=m`$, the other orders are zero. The first coordinates in each comparison differ by $m$, giving one for each pair and hence zero in total.

Every allowed column sums to zero. The target sums to one. [Rounded.lean](Rounded.lean) verifies the scaled cancellation and the inclusive rounding inequalities. [The integer replay](rounded.py) checks both windings, the common supply type and the raw unscaled orders on finite examples.

## Exact transition in the restricted expansion

For $`q\ge4`$ and $`h=q/2`$, the worst order with one supplied face is

```math
 \begin{cases}
 3q & 2q\lt n\le5q/2,\\[0pt]
 7q/2 & 5q/2\lt n\le3q,\\[0pt]
 4q & 3q\lt n\le4q .
 \end{cases}
```

The first and third lower bounds are the [unrestricted parity tests](https://github.com/amcnamara/research-complexity/blob/f21bc0bcdb19fe811e8040e6a709c96f6edc8edd/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gap-degree/binary.md#two-parity-tests). The new obstruction starts at $`3q-h+1=5q/2+1`$ and gives the middle lower bound. The upper bounds are the inclusive formulas and the winding bit above.

In particular the middle **upper** bound applies to the original problem. The matching restricted lower bound cannot be transferred without its order restriction. At $`n=3q`$, even $`h=2`$ forces order at least $`3q+2`$ under its restriction. Any simultaneous degree-$`3q`$ solution there must therefore retain some odd winding order in the projected $`(B,F,W)`$ expansion under a supplied right negative.
