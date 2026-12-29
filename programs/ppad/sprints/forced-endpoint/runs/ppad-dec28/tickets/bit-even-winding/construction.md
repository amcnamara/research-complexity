# Recovering the margin after rounding

Let $`q=mh`$ with $m$ and $h$ powers of two at least two. At cap $`3q`$, one binary expansion of total order at most $`3q+h`$ works even if **every** binomial order must be divisible by $h$. It works for all populations and placements before a face is supplied.

Use the [parent signed counts](https://github.com/amcnamara/research-complexity/blob/00a63139f0fc10ffa3b36468512807118cf7c0b0/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-winding-cost/result.md#model-and-cost). Write $`(A,B,E,F)=(R_+,L_-,L_+,R_-)`$, $`D=A-F`$, $`z=D-1`$, $`W=z+4q`$. There are $`k=A+E=B+F+1`$ positives. The known winding of the whole square implies $`E=B-z`$, $`A=F+z+1`$. We need $`[z\ge0]`$ whenever $`k\le3q`$ and $`3|2z+1|\ge2k-1`$. There is no restriction on values in the gap.

## What the three quotients preserve

Use $`b=\lfloor B/h\rfloor`$, $`f=\lfloor F/h\rfloor`$, $`w=\lfloor W/h\rfloor`$ and $`s=w-4m`$. In particular $`m\le w\lt7m`$ and the answer is $`[s\ge0]`$. We always have

```math
 b+f\lt3m,\qquad -1-f\le s\le b .
```

Two more inequalities hold on each side.

| Side | Margin after rounding | Side constraint |
| --- | --- | --- |
| $`s\ge0`$ | $`b+f\le3s+2`$ | $`f\le2b+1`$ |
| $`s=-d\lt0`$ | $`b+f\le3d-1`$ | $`b\le2f+1`$ |

For the proof take $`r=\max(z,-1-z)`$. Use $`(X,Y)=(B,F)`$ for an answer of one and $`(F,B)`$ otherwise. Then $`r\le X`$, $`X+Y\le3r+1`$ and $`Y\le2X+1`$. Divide by $h$ and round down. The sum of the two rounded counts is at most $`3\lfloor r/h\rfloor+2`$ because $`3r+1\lt3h(\lfloor r/h\rfloor+1)`$. Likewise $`Y\lt2h(\lfloor X/h\rfloor+1)`$. For the second side $`s=-1-\lfloor r/h\rfloor`$, also at a multiple of $h$. This is the [inclusive rounding lemma](https://github.com/amcnamara/research-complexity/blob/1ab55ae092d0b4caeb9e25a202a067f68f321ec9/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gap-intervals/rounded.md#including-the-endpoints).

**An adverse row.** Feeding the quotients into the [previous formula](https://github.com/amcnamara/research-complexity/blob/00a63139f0fc10ffa3b36468512807118cf7c0b0/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-winding-cost/digits.md#the-polynomial) fails. Take $`B=2q-h`$, $`F=q`$, $`z=q-1`$. This legal row has $`k=3q-h+1`$ and gives $`(b,f,s)=(2m-1,m,m-1)`$. Its rounded count sum reaches $`3s+2`$. The old carry at scale $m$ reads the $m$ bit of $`2m-1+J(-1)=2m`$, where $J$ is defined below. It gives zero instead of the required one. The additional unit in the rounded margin matters.

## Using the parity of the quotient

Define $`C_i(v)=\binom vi\bmod 2`$. Use the [alternating digits](https://github.com/amcnamara/research-complexity/blob/00a63139f0fc10ffa3b36468512807118cf7c0b0/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-winding-cost/digits.md#alternating-digits)

```math
 J(0)=0,\qquad J(v)=4J\big(\lfloor(v+1)/4\rfloor\big)+(v\bmod2)
```

on signed integers. The needed facts are

```math
 0\le J(u)\le2u\quad(u\ge0),\qquad
 u\le J(-u)\le3u-2\quad(u\ge1).
```

Also $J$ respects congruences modulo powers of two. Indeed the bit at $`p=4^a`$ is the bit at $p$ of $`v+(p-1)/3`$ by iterating the recurrence. All other places are zero. The signed bounds follow by writing $`v=T-J(v)`$ with $T$ supported at $`2,8,32,\ldots`$. For positive $v$, if the highest place is $`2p`$ in $T$ then $`3J(v)\le4p-1\lt2T`$. For negative $v$, if it is $p$ in $J$ then $`3T\le2p-2\le2J(v)-2`$.

For now suppose $w$ is even, so that $s$ is even. Replace the old carry with

```math
 U=C_m\!\left(b+2J\big(\lfloor(w+m)/2\rfloor\big)\right).
```

This is the only change needed in this branch. Put

```math
 \begin{aligned}
 (i,j,a)&=(C_m(b),C_m(f),C_m(w)),\\[0pt]
 (x,y,t)&=(C_{2m}(b),C_{2m}(f),C_{2m}(w)),\\[0pt]
 P(b,f,w)&=1+x+t+a(x+y)+(1+U)\big(j+a+(i+j)a+x+y+t\big).
 \end{aligned}
```

To apply the [previous truth table](https://github.com/amcnamara/research-complexity/blob/00a63139f0fc10ffa3b36468512807118cf7c0b0/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-winding-cost/digits.md#why-the-bit-is-correct), write $`I=\lfloor b/m\rfloor`$, $`K=\lfloor f/m\rfloor`$, $`N=\lfloor s/m\rfloor`$. These satisfy $`I+K\le2`$ and $`-K-1\le N\le I`$. If $`I=2`$ then $`s\ge0`$ by the side constraint for a negative answer. Likewise $`K=2`$ forces $`s\lt0`$. Substituting these possibilities into $P$ leaves just four requirements.

| Condition | Required $U$ |
| --- | --- |
| $`N=0,\ K=1`$ | $1$ |
| $`N=0,\ I=2`$ | $0$ |
| $`N=-1,\ I=1`$ | $1$ |
| $`N=-1,\ K=2`$ | $0$ |

For $`N=0`$ let $`d=m-s`$. This is **positive and even**, so we can use $`2J(-d/2)`$ inside the carry in place of $`2J((w+m)/2)`$. The arguments differ by $`3m`$, hence the doubled values agree modulo $`2m`$. We have

```math
 d\le2J(-d/2)\le3d-4,\qquad
 m\le b+2J(-d/2)\le3m-2-f.
```

The second bound uses $`b\ge s`$ and the relaxed margin $`b+f\le3s+2`$. Thus $`K=1`$ makes the sum less than $`2m`$. If $`I=2`$ it is at least $`2m`$ and less than $`3m`$. The improvement from $`3d-2`$ to $`3d-4`$ pays for rounding.

For $`N=-1`$ let $`d=-s`$, an even number in $`[1,m]`$. Now we may use $`2J((m-d)/2)`$, in $`[0,2(m-d)]`$. From $`b+f\le3d-1`$ and $`b\le2f+1`$ we obtain $`b\le2d-1`$. Thus the sum with $b$ is at most $`2m-1`$ and is at least $m$ for $`I=1`$. For $`K=2`$ the sum is at most $`3d-1-2m+2(m-d)=d-1\lt m`$.

For odd $w$ exchange the counts and reflect the quotient to $`8m-1-w`$. This exchanges the two rows of the margin table, complements the target and makes the last coordinate even. It is a substitution on numbers, so the grid need have no reflection symmetry. With $`e=C_1(w)`$ the **single** expansion is

```math
 (1+e)P(b,f,w)+e\big(1+P(f,b,8m-1-w)\big).
```

The selector uses the first **retained** winding bit, $`C_h(W)`$. There is no test of the discarded bits, the population, the answer or the validity of the margin.

## Pricing the expansion

At quotient scale the carry costs at most $m$. In fact, for each power of four $`p\le m/2`$ the place $`2p`$ of the doubled value is $`C_{2p}(w+m+2(p-1)/3)`$. This is the bit identity for $J$ after halving the argument. Extract the coefficient of $`X^m`$ in

```math
 (1+X)^b \prod_{p=1,4,16,\ldots\,;\ 2p\le m}
 \left(1+X^{2p} C_{2p}\big(w+m+2(p-1)/3\big)\right).
```

This gives $U$ since $`(1+X)^{2p}=1+X^{2p}`$ in the binary field. Each shift expands into orders at most $`2p`$ by Vandermonde. A product on one coordinate tests the union of the binary digits in its orders, with cost at most their sum. Each branch thus costs at most $`3m`$. For reflection, $`8m-1-w`$ complements the digits of $w$ below $`8m`$. A bit product becomes a sum over subsets of those digits. This cannot raise its order. The selector costs one more.

Finally, $`C_i(\lfloor v/h\rfloor)=C_{ih}(v)`$ for nonnegative $v$ by the binary digit criterion. Thus the total order in the original three coordinates is at most $`(3m+1)h=3q+h`$, with all three orders divisible by $h$. At $`h=2`$ this is $`3q+2`$.

[Even.lean](Even.lean) proves correctness of both answers from the original inequalities, including rounding, the carry comparisons and selection. [expand.py](expand.py) constructs the support after all substitutions and checks its orders and values. The symbolic cost calculation above is a hand argument.
