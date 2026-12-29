# Two binary polynomials that work across populations

Let $h$ be any power of two, including one. Suppose $k$ full faces have positive sign and $`k-1`$ have negative sign. Write $A$ and $E$ for the right and left positive counts, and $D$ for the right signed sum. Use the [signed indicators of the one-third margin problem](https://github.com/amcnamara/research-complexity/blob/f21bc0bcdb19fe811e8040e6a709c96f6edc8edd/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gap-degree/profiles.md#setting). The output is $`[D\gt0]`$ on $`3|2D-1|\ge2k-1`$ and free elsewhere.

**Claim.** One polynomial over $`\mathbb F_2`$ works for every population $`1\le k\lt5h`$ in degree at most $`6h`$. A second works for every $`1\le k\lt6h`$ in degree at most $`7h`$. These bounds include arbitrary permitted positions and cancellations. They require no supplied information, so substituting any supplied signed face preserves the bounds.

The argument uses a small table because dividing **three counts** into blocks of size $h$ preserves enough information. We implement the table by binomial polynomials. Neither division nor the reading of bits is given for free.

## Choosing the table

Of the two signed sums $`D,1-D`$ exactly one is positive. Call its side the winning side and write its sum as $`r+1`$. Let $x$ count positives on the winning side and $y$ on the other. Then

```math
 0\le r\lt x,\qquad k=x+y,\qquad k\le3r+2.
```

The first inequality holds since a signed sum cannot exceed the positive count on that side. The last is exactly the margin. If the winning side is right then $`(A,E,D)=(x,y,r+1)`$. Otherwise $`(A,E,D)=(y,x,-r)`$.

Use $`N=5`$ or $`6`$ with $`k\lt Nh`$. Set $`a=\lfloor x/h\rfloor`$, $`b=\lfloor y/h\rfloor`$ and $`z=\lfloor r/h\rfloor`$. These nonnegative integers satisfy

```math
 a+b\lt N,\qquad z\le a,\qquad a+b\le3z+2,\qquad b\le2a+1. \qquad (1)
```

Indeed $`(a+b)h\le k\le3r+2\lt3(z+1)h`$. Also $`y\le2x-1\lt2(a+1)h`$. Losing the last inequality would include extra rows. For example, $`(a,b,z)=(0,2,0)`$ satisfies the other three.

The two coordinates $`A,E`$ will be displaced by $`uh,vh`$, and $`D-1`$ by $`sh`$. The shifts are

| $N$ | $u$ | $v$ | $s$ | Maximum total order before scaling |
| --- | --- | --- | --- | --- |
| $5$ | $6$ | $6$ | $5$ | $6$ |
| $6$ | $0$ | $4$ | $7$ | $7$ |

Since $`s\ge N`$, all shifted counts are nonnegative. Their quotients on division by $h$, rounded down, are respectively

```math
 (u+a,v+b,s+z)\quad\text{and}\quad (u+b,v+a,s-1-z).
```

The second triple uses $`\lfloor(sh-1-r)/h\rfloor=s-1-z`$, including when $h$ divides $r$. The winning side is used only to prove the constraints. The polynomial receives the counts in the same right and left order on every input.

## Evaluating the polynomials

Write $`C_j(w)=\binom{w}{j}\bmod2`$ with integer binomials. Define

```math
 X_i=C_{ih}(A+uh),\qquad Y_j=C_{jh}(E+vh),\qquad W_l=C_{lh}(D-1+sh).
```

Use the following sums over the two-element field, each with its own shifts.

```math
 \begin{aligned}
 P_5={}&W_6+Y_1(W_3+W_5)+Y_2(W_3+W_4)+Y_4(1+W_1)\\[0pt]
       &+X_2\big(W_3+(Y_1+Y_2)W_1\big)+X_4 W_1,\\[0pt]
 P_6={}&W_6+Y_2(W_2+W_3+W_4+W_5)+Y_4(1+W_1)\\[0pt]
       &+X_1Y_2(W_2+W_3)+X_2(W_1+W_5+Y_1 W_3)+X_4 W_1 .
 \end{aligned}
```

For $`w=mh+t`$ with $`0\le t\lt h`$, expand $`(1+Z)^w=(1+Z^h)^m(1+Z)^t`$ in characteristic two. Taking coefficient $`ih`$ gives $`C_{ih}(w)=C_i(m)`$. Thus it suffices to verify the two table evaluations at scale one. The entire finite check is as follows.

1. For each $`0\le a\lt N`$, take $`0\le b\le\min(N-1-a,2a+1)`$. Take $`\lfloor(a+b)/3\rfloor\le z\le a`$. These are precisely (1).
2. For each triple evaluate the displayed polynomial using $`(X_i,Y_j,W_l)=(C_i(u+a),C_j(v+b),C_l(s+z))`$. Evaluate again using $`(C_i(u+b),C_j(v+a),C_l(s-1-z))`$.
3. The resulting pairs are $`(1,0)`$ in all 25 cases for $`N=5`$ and all 39 for $`N=6`$. The [Lean check](Cover.lean) proves these finite statements by reduction and derives both evaluations at every scale from (1). The [Python check](cover.py) writes the factored expressions directly and recomputes the binomials.

## Paying for the observations

For each factor of order $j$ in an affine count $`c+\sum_i v_i I_i`$ of labelled Boolean indicators $`I_i`$, take the coefficient of $`Z^j`$ in

```math
 (1+Z)^c\prod_i\big(1+I_i((1+Z)^{v_i}-1)\big).
```

Negative powers use their formal series at zero, truncated after $j$. Every selected indicator costs at least one power of $Z$, so the coefficient has multilinear degree at most $j$. On Boolean inputs the series has exactly the required exponent. This is the [signed binomial lift](https://github.com/amcnamara/research-complexity/blob/f21bc0bcdb19fe811e8040e6a709c96f6edc8edd/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gap-degree/profiles.md#formula). Products add the order budgets, even with shared indicators after multilinearization. Expanding $`P_5`$ gives eleven terms with maximum total order $`6h`$. The thirteen terms in $`P_6`$ have maximum total order $`7h`$. These are counts of products of binomial factors before expanding into labelled indicators. There is no claim of bounded support or coefficient mass after expansion.

[Cover.lean](Cover.lean) verifies the unscaled order bounds, the binomial scaling, rounding, and the values of the **same** formula across all populations in the range. The affine indicator lift and the correspondence to the grid are hand arguments.
