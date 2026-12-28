# A uniform obstruction for any feasible number of squares

Keep the [same sentence and schedule](https://github.com/amcnamara/research-complexity/blob/c91c16f417267f047e6d7379c0cd4babaa4092a0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-extra/pair.md) and the [same counter and full product alphabet](https://github.com/amcnamara/research-complexity/blob/589d3badbb4d5987639004314620ca7bb60839bd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-scale/block.md). At canonical binary order $2N$ ask for **one** simple undirected graph of maximum degree three on those vertices. With $b$ successful singleton markings on those same edges, require $`|2b-2N|\le2D`$. Use the fixed constants

```math
N=cM+h,\quad 0\le h\lt c,\quad c=2B+1,\quad D=c-1+x,\quad B\lt x\lt c,\quad p=c-h .
```

Write $`L=J^2+\eta`$ with $`J=2^{k/2+1}`$ and $`\eta=2k+1`$ for the even counter width $k$. The [compiled budget](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/result.md#why-there-is-room-for-the-required-number-of-squares) gives $`L\gt4c`$, $`c\ge110683`$ and $`B\ge1000(s_0+\eta+1)`$ where $`s_0=2000d\,4^d`$ for the clock exponent $`d\ge2`$. Set

```math
F(z)=(1+L(z^d+2z-1))^2,\quad f_0=F(0),\quad g=\gcd_{z\in\mathbb Z}(F(z)-f_0),\quad K_j=F(j+2) .
```

All scheduled areas, including rejections, have residue $`f_0`$ modulo $g$ and one modulo $L$. The [common divisor calculation](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/supply.md#small-primes-and-the-common-divisor) gives $`L\mid g\mid9L`$, with $`g\mid3L`$ if $`L\not\equiv1\pmod3`$. Finite differences give $g$ from the values for $`0\le z\le2d`$.

**Theorem.** Put

```math
A=\lceil\sqrt{6c\eta}\rceil,\qquad W=6A+10\eta,\qquad Y=s_0+W+2 .
```

For $`B+Y\le x\lt c`$, every sufficiently large $M$ with

```math
M\equiv t f_0\pmod g,\qquad t\equiv n\pmod L,\qquad 0\le n\lt5c \qquad (1)
```

passes at **every** remainder $h$. Here $t$ can be any integer. In particular this holds for every $`1\le t\le4c`$ in $`M=K_j+(t-1)R`$ with the [actual accepted area](https://github.com/amcnamara/research-complexity/blob/c91c16f417267f047e6d7379c0cd4babaa4092a0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-extra/pair.md#the-order-and-its-genuine-extra-area) $`R=K_{2095800}`$. It also holds when all auxiliary scheduled areas vary with the input. The padding, acceptance bits and actual sizes of individual summands play no role. This is a nonempty final part of the layer. Indeed $`c\le3B`$ gives $`A\le B\sqrt{18/1000}+1`$, whence $`Y\lt B`$. For fixed compiler data the bound on $M$ can be taken uniform since only finitely many residues and budgets occur.

## Which graph witnesses this rules out as encodings

In the [ledger](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/ledger.md) and [piece criterion](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/geometry.md), write $m$ for cells, $q$ for corners and $f$ for lost eligible votes. At these large orders a witness has $`b\le N`$. It leaves $`T=2(N-cm)+q\ge1`$ vertices. Given the pieces the minimum deficit is

```math
N-b=N-cm+q+f-1+[T=2] . \qquad (2)
```

One leftover vertex votes. Exactly two have to be isolates and neither votes. With three or more take one voting isolate and a disjoint path on the rest. It has no hub. There are $`q\le2D+1\le4c-3`$ corners and $`|N-cm|\le D`$. Thus $`m=M+i`$ with $`-1\le i\le2`$. At most one cell can be silent, in which case $`|N-cm|\le x`$ forces $`i\in\{0,1\}`$.

* Honest assembly with $t$ accepted squares at $m=M$ costs $`h+t-1+[2h+t=2]`$. Its budget is exactly $`t\le x+p`$ since the exception has $`h=0,t=2`$ and fits. In particular every feasible honest assembly lies well inside (1).
* Even for a nominal count $`t\gt4c`$, suppose $`M\equiv tf_0\pmod g`$ and some witness uses only genuine squares at **any** of the four possible cell counts. Then $`n=q-i\equiv t\pmod L`$ works in (1). For $`i\gt0`$ the spare vertex bound forces $`q\ge2(ci-h)+1`$. For a witness with a single damaged orbit missing a cut family, all $q$ corners are genuine and the extra area $H$ satisfies $`1\le H\le63180`$. Take $`n=q+H-i`$, again in range. Thus even one such witness fixes a class on which all sufficiently large indices pass.
* Outside (1) a nominal sum has too many summands for honest assembly. Any success must then involve a damaged rectangle. The [large mixed-sums test](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/orders.md#two-finite-tests) settles residues with an admissible count $`s\ge s_0`$ in favor of eventual acceptance. In the absence of such a count, a success requires a damaged rectangle with fewer than $`s_0`$ genuine squares. This argument alone does not decide that possibility.

## Two ways to choose the count

Take $i=0$ if $`h+s_0+W\le x`$ and $i=1$ otherwise. The following inclusive intervals have width at least $W$.

| Cell count | Start $Z$ | End |
|---|---|---|
| $M$ when $i=0$ | $`s_0`$ | $x-h$ |
| $M+1$ when $i=1$ | $`\max\{s_0,2p+2\}`$ | $x+p$ |

Only the chosen row is asserted. In the second row $`x+p\ge s_0+W`$, and $`(x-h)+(x-p)=2x-c\ge2Y-1`$ implies $`x-p\ge W+2`$ when the first row fails. For either row $`Z,n+i\le5c`$.

For a prescribed $`r\in\{0,1\}`$ we can find $`u\ge0`$ congruent to $r$ modulo three and $`Z\le s\le Z+W`$ with either

```math
s=n+i-u^2\qquad\text{or}\qquad s=n+i+\eta u^2 . \qquad (3)
```

If $`Z+r^2\le n+i`$ take the largest such $u$ keeping the first expression at least $Z$. The overshoot is less than $`6u+9`$ with $`u\le A`$. Otherwise take the least such $u$ bringing the second expression to $Z$ or higher. If $u=r$ the overshoot is at most $`1+\eta`$. For $`u\ge r+3`$ we have $`\eta(u-3)^2\lt Z`$, so $`\eta(u-3)\le A`$ and the overshoot is less than $`6A+9\eta`$. This proves (3). [Cover.lean](Cover.lean) verifies both the spacing and the choice of row, including three spare vertices.

### The full residue, including three

The required damaged square satisfies

```math
w^2\equiv (t-s)f_0+i\pmod g . \qquad (4)
```

Modulo $L$ use $w=u$ in the first case of (3) and $w=Ju$ in the second. Adjust the representative as follows.

* For $`L\equiv1\pmod3`$, take $r=0$. The right side is $i$ modulo nine since $`9\mid f_0`$. Impose $`w\equiv i\pmod9`$ by coprimality.
* For $`L\equiv2\pmod3`$, we have $`f_0\equiv\eta\equiv1\pmod3`$. Put $`\delta=t-n`$. The right side modulo three is either $`\delta+u^2`$ or $`\delta-u^2`$. Use $r=0$ unless $`\delta\equiv2\pmod3`$, when $r=1$ gives zero or one in either case. Impose the corresponding root modulo three by coprimality.
* For $`3\mid L`$, take $r=1$. The proposed root $w$ is a unit modulo three. Changing it by $zL$ changes its square by $`2wzL`$ modulo $3L$, allowing every lift.

The [mixed-sums lemma](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/supply.md) now supplies exactly $s$ genuine accepted areas and one arbitrarily large square totaling $M+i$ for each sufficiently large $M$ in (1). This is the analytic premise of the obstruction. Use the [corner failure construction](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/geometry.md#realizing-the-large-shapes) on that square. The pieces have $`q=s+1`$ and $`f=c-1`$, hence use $`2c(M+i)-(s+1)`$ vertices. At least three remain in either row. Complete the graph as in (2), with exactly $`c(M+i)-(s+1)-(c-1)+1`$ successful markings. Its shortfall is $`c-1+h-ci+s\le D`$. This proves the theorem.

The [two previous counts](https://github.com/amcnamara/research-complexity/blob/c91c16f417267f047e6d7379c0cd4babaa4092a0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-extra/shifts.md) used a grid increasing from a bounded origin. When $t$ grows with the compiler, the origin can be above the whole interval. The descending square grid in (3) handles precisely this case. Coverage concerns the stated order classes. It leaves the [arbitrary even orders](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/orders.md#consequences) separate.
