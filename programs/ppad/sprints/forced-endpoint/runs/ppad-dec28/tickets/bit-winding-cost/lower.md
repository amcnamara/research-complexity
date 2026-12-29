# A parity test for the interaction bound

Take a power of two $`q\ge4`$ and put $`S=B+F=k-1`$, $`z=W-4q=D-1`$. We use only rows satisfying

```math
 B\ge0,\quad F=S-B\ge1,\quad S\lt3q,\quad
 -1-F\le z\le B,\quad S\le3\max(z,-1-z)+1.
```

All admit a common supplied right negative in the [independent pools](https://github.com/amcnamara/research-complexity/blob/f21bc0bcdb19fe811e8040e6a709c96f6edc8edd/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gap-degree/profiles.md#independent-positions-for-the-lower-bound). We exhibit a set of rows on which $`[z\ge0]`$ sums to one modulo two. The sum of every binomial column $`C_i(B) C_j(F) C_l(W)`$ with

```math
 i+j+l\le3q,\qquad l\text{ even or }i+j\le3q-5
```

is zero. Thus order $`3q-4`$ in the two counts really is necessary on terms of odd winding order. This test allows *all* even winding orders within the total budget.

## The support

For $`q=4`$ use `small` in [Bands.lean](Bands.lean), listing $`(B,F,W)`$ directly. There are 76 valid rows and 37 ones. One may sum each of the 394 specified columns by testing binary inclusion of the digits of each order. The statements `smallValid` and `smallTest` check this finite case.

For $`q\ge8`$ use the 60 entries of `bands` in [the same file](Bands.lean). An entry $`(a,b,c,d,e,f,g,h)`$ denotes a group of rows given by

```math
 B_0=aq+b-3,\quad S=cq+d-6,\quad W=eq+f-2,\quad m=gq+h-5.
```

Keep $`S,W`$ constant, and for $`0\le r\le m`$ include $`B=B_0+r`$ with multiplicity $`\binom mr\bmod 2`$. Combine the groups by parity. As a check, the first entry has $`B_0=2`$, $`S=2q-2`$, $`z=-q-2`$ and $`m=q-5`$. The populations used over the whole list are

```math
 2q-1,\quad 2q,\quad 3q-5,\quad 3q-4,\quad 3q-1,\quad 3q .
```

The row conditions hold throughout each range. It suffices to use $`B_0`$ for the two lower bounds on $B$ and $`B_0+m`$ for the two upper bounds. The resulting inequalities, the side of the answer and the margin on that side are affine inequalities in $q$. Check nonnegative slack at eight and nonnegative coefficient of $q$ in every slack, writing strict inequalities with a unit gap. This is `check` and `constraints` in the Lean file. For example $`F\ge1`$ becomes $`8a+b+8g+h-5+4\le8c+d`$ and $`a+g\le c`$. The only values of $m$ are $`0,q-5,q-4`$. Positive values give an even number of rows by the binomial sum. Exactly five singleton entries have positive answer. This proves the target pairing.

## One symbolic calculation for all larger scales

Work over the two-element field. Write $`X=1+x`$, $`Y=1+y`$ and $`T=1+t`$. Form the polynomial $M$ summing $`X^B Y^S T^W`$ over all rows with their multiplicities. The coefficient of $`x^i y^j t^l`$ is the moment for $`C_i(B) C_j(S) C_l(W)`$. This change of coordinates preserves the budget in both directions. For example expand $`(1+y)^F=(1+y)^S(1+y)^{-B}`$ as a formal series with the latter factor expanded in $`((1+y)^{-1}-1)`$. A term of order $j$ uses products of binomial bits in $`B,S`$ of total order at most $j$. Multiplying two bits in $B$ cannot increase their summed orders. This leaves $l$ unchanged.

A group contributes $`x^m X^{B_0}Y^S T^W`$ since $`(1+X)^m=x^m`$. For the single polynomial

```math
 G=x^5 X^3 Y^6 T^2 M
```

substitute $`u=x^q`$, $`v=y^q`$, $`w=t^q`$. Before substitution we may work with six independent variables. Each entry contributes exactly

```math
 u^g x^h (1+u)^a(1+v)^c(1+w)^e (1+x)^b(1+y)^d(1+t)^f .
```

This follows from $`X^q=1+u`$ and the corresponding identities for $Y,T$. The following finite identity is the whole cancellation calculation. In the sum of the sixty expressions, terms of degree below three in $`u,v,w`$ vanish. At degree three keep only terms of degree at most five in $`x,y,t`$. What remains is

```math
 u^2v(yt^3+xt+x^2t+x^2yt)+u^3(yt+yt^3).
```

To reproduce it, start an empty parity set. For each entry take all six indices whose binary digits occur in $`a,c,e,b,d,f`$ respectively. Add $g$ to the first and $h$ to the fourth, and toggle that tuple. Of the 1,224 surviving tuples, 48 have first three indices summing to three, none have smaller sum, and exactly the six displayed terms pass the second cutoff. [moments.py](moments.py) implements this rule and also tests raw $`(B,F,W)`$ moments independently.

The Lean check `moments` uses bit positions $`i+8j+48l+192A+768B'+3072C`$ for $`x^i y^j t^l u^A v^{B'} w^C`$. Multiplying by a binomial with constant term one amounts to XOR with a shift. The bounds `sizes` guarantee that exponents fit the respective radices $`8,6,4,4,4,8`$ at every step, and `mask` retains exactly the two ranges just described. The hand argument interprets the packed calculation and the substitution.

After substitution, terms of high degree four or more cost at least $`4q\gt3q+5`$. Consequently **every** term of $G$ through total degree $`3q+5`$ has odd $t$ order and $`x,y`$ order at least $`3q+1`$. Divide by $`x^5`$ and multiply by the inverse of $`X^3Y^6T^2`$ at the origin. No inverse factor lowers an order, and $`T^{-2}=(1+t^2)^{-1}`$ preserves parity of the winding order. All terms of $M$ through degree $`3q`$ therefore have odd $t$ order and $`x,y`$ order at least $`3q-4`$, as required. The support of the test never touches a row with a free answer.
