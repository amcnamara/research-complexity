# A single extension through the intermediate cap

Use the [fixed grid and margin](https://github.com/amcnamara/research-complexity/blob/1ab55ae092d0b4caeb9e25a202a067f68f321ec9/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gap-intervals/result.md#grid-observations-and-promise). For every power of two $q$ one binary polynomial of degree at most $`3q`$ works for **all** populations $`1\le k\le3q`$ and all placements. It requires neither a supplied face nor a seam read. Substituting a supplied face therefore gives the same upper bound for either sign, anywhere. This closes the interval $`11q/4\lt n\le3q`$ previously left open.

Write $`(A,B,E,F)=(R_+,L_-,L_+,R_-)`$, $`D=A-F`$, $`z=D-1`$ and $`W=z+4q`$. Thus $`B+F=k-1`$, $`E=B-z`$ and $`A=F+z+1`$. The constraints used are exactly

```math
 B,F\ge0,\qquad B+F\le 3q-1,\qquad -1-F\le z\le B,\qquad
 B+F\le3\max(z,-1-z)+1.
```

The last inequality is $`3|2D-1|\ge 2k-1`$. The answer is $`[z\ge0]`$. In particular we do not require agreement at smaller margins.

## Alternating digits

Let $`J(v)`$ be the contribution of the even positions in the negabinary expansion of $`-v`$, starting at position zero. It has only places $`1,4,16,\ldots`$. Equivalently,

```math
 J(0)=0,\qquad J(v)=4J\big(\lfloor(v+1)/4\rfloor\big)+(v\bmod 2).
```

Indeed $`v=4v'+2a-b`$ with $`a,b\in\{0,1\}`$, $`v'=\lfloor(v+1)/4\rfloor`$ and $`b=v\bmod2`$. Each nonzero input decreases in absolute value under this recurrence. We need three properties.

1. If $`v\ge0`$ then $`0\le J(v)\le 2v`$. If $`v=-d\lt0`$ then $`d\le J(v)\le3d-2`$. To see this write $`v=T-J`$ with $`T`$ supported on the other places $`2,8,32,\ldots`$. A positive value has top place $`2p`$ in $T$, giving $`3J\le4p-1\lt 2T`$. A negative value has top place $p$ in $J$, giving $`3T\le2p-2\le2J-2`$.
2. A change by a multiple of a power of two preserves $J$ modulo that power. In fact for $`p=4^a`$ the bit at $p$ in $`J(v)`$ is the bit at $p$ in $`v+(p-1)/3`$. The recurrence gives that bit by taking parity after $a$ successive divisions, with accumulated shift $`1+4+\cdots+4^{a-1}`$. Here and below bits of signed integers use residues.
3. Write $`C_i(v)=\binom vi\bmod2`$. The bit
```math
 U=C_q(B+J(W+q))
```
costs at most $q$ in the original binomial basis. To prove it multiply $`(1+X)^B`$ by one factor $`1+X^p C_p(W+q+(p-1)/3)`$ for each power of four $`p\le q`$, then take coefficient $`X^q`$. This works because $`(1+X)^p=1+X^p`$ in characteristic two. Each shifted factor expands in $`C_l(W)`$ with $`l\le p`$ by Vandermonde. On any one count the product of two binomial bits is the bit test for the union of the orders' binary digits, of order at most their sum. Thus coefficient extraction never exceeds the budget.

The numeration itself is classical. See [Schroeppel in HAKMEM, item 128](https://w3.pppl.gov/~hammett/work/2009/AIM-239-ocr.pdf#page=63) on the alternating shift. The growth inequalities connect it to this particular margin.

## The polynomial

Set $`(b,f,a)=(C_q(B),C_q(F),C_q(W))`$ and $`(x,y,w)=(C_{2q}(B),C_{2q}(F),C_{2q}(W))`$. In the two-element field put

```math
 \begin{aligned}
 L&= f+a+(b+f)a+x+y+w,\\[0pt]
 P&=1+x+w+a(x+y)+(1+U)L.
 \end{aligned}
```

Here $L$ costs at most $`2q`$ and $P$ at most $`3q`$. The [affine lift](https://github.com/amcnamara/research-complexity/blob/1ab55ae092d0b4caeb9e25a202a067f68f321ec9/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gap-intervals/cover.md#paying-for-the-observations) charges all count bits, including the signed winding, to the labelled indicators. Explicitly for an integer affine form $`c+\sum_i c_i I_i`$ on Boolean indicators take coefficient $`X^j`$ in

```math
 (1+X)^c\prod_i\big(1+I_i((1+X)^{c_i}-1)\big).
```

Use truncated formal series also for negative exponents. This represents the order-$j$ factor in degree at most $j$, since each chosen indicator costs at least one power of $X$. Neither digit conversion nor access to counts is a free operation in this proof.

## Why the bit is correct

Set $`i=\lfloor B/q\rfloor`$, $`j=\lfloor F/q\rfloor`$ and $`s=\lfloor z/q\rfloor`$. Then $`i+j\le2`$ and $`-j-1\le s\le i`$. If $`i=2`$ only $`z\ge0`$ is possible, since a negative answer requires $`B\le2F+1`$ and here $`F\lt q`$. Similarly $`j=2`$ forces $`z\lt0`$. The allowed rows and the necessary values of $U$ for the formula are as follows. A dash leaves $U$ free for the other listed quotients.

| $i$ | $j$ | Allowed $s$ | Required $U$ |
| --- | --- | --- | --- |
| $0$ | $0$ | $`-1,0`$ | — |
| $0$ | $1$ | $`-2,-1,0`$ | $1$ at $`s=0`$ |
| $0$ | $2$ | $`-3,-2,-1`$ | $0$ at $`s=-1`$ |
| $1$ | $0$ | $`-1,0,1`$ | $1$ at $`s=-1`$ |
| $1$ | $1$ | $`-2,-1,0,1`$ | $1$ at $`s=-1,0`$ |
| $2$ | $0$ | $`0,1,2`$ | $0$ at $`s=0`$ |

Substitution of the two low bits of $`i,j,s+4`$ in $P$ gives $`[s\ge0]`$ under the stated conditions. To check the four requirements, replace $`W+q=z+5q`$ inside $J$ by either $`z-q`$ or $`z+q`$, which agree modulo $`2q`$.

* For $`s=0`$ take $`d=q-z`$. We have $`B+J(-d)\ge z+d=q`$ and $`B+J(-d)\le3z+1-F+3d-2=3q-1-F`$. Thus $`j=1`$ gives $`U=1`$. For $`i=2`$ the lower bound improves to $`2q`$ and $`U=0`$.
* For $`s=-1`$ take $`d=-z`$. Now $`B\le3d-2-F\le2d-1`$. Thus $`B+J(q-d)\le2q-1`$ and $`i=1`$ gives $`U=1`$. When $`j=2`$ the same sum is at most $`3d-2-2q+2(q-d)=d-2\lt q`$, giving $`U=0`$.

## Consequences and checks

With one arbitrary signed face supplied and no seam reads, the worst exact binary degree for $`2q\lt n\le4q`$, $`q\ge4`$ dyadic, is $`3q`$ through cap $`3q`$ and $`4q`$ afterwards. The same statement holds with no supply. The [two all-position parity tests](https://github.com/amcnamara/research-complexity/blob/1ab55ae092d0b4caeb9e25a202a067f68f321ec9/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gap-intervals/result.md#why-the-lower-tests-apply-to-arbitrary-positions) use a fixed left positive at populations $`2q+1`$ and $`3q+1`$. The bit $`C_{4q}(W)`$ suffices on the full interval. Those lower bounds on the worst supply make no claim about a particular right negative.

[Digits.lean](Digits.lean) names $J$ as `H` and proves its signed bounds, congruence, the four decisive inequalities and the formula table, using $`t=s+3`$. The bit expansion and labelled lift are hand arguments. [digits.py](digits.py) checks the simultaneous formula and expands it as products of raw binomial bits. The odd-order optimization requires a further argument.
