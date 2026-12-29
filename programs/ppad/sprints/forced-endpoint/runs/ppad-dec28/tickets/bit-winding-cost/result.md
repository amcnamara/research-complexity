# Odd winding terms need almost the whole degree budget

**Candidate for [mass and alternative](../../../../../../OBLIGATIONS.md).** Take the [one-third margin problem](https://github.com/amcnamara/research-complexity/blob/1ab55ae092d0b4caeb9e25a202a067f68f321ec9/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gap-intervals/result.md#grid-observations-and-promise) at positive cap $`n=3q`$ with $`q\ge4`$ a power of two. Supply one right negative face and read no seam colours. Among binary binomial expansions of total order at most $`3q`$, the minimum possible maximum count order $`i+j`$ on terms of odd winding order $l$ is

```math
 \boxed{3q-4}.
```

This rules out bounded interaction. The answer holds for a single expansion on all compatible count triples, and also as the worst case if the supplied address may select the expansion. In particular, both bounds apply at one common fixed address in the independent placement construction.

A second conclusion resolves the remaining [degree interval](https://github.com/amcnamara/research-complexity/blob/1ab55ae092d0b4caeb9e25a202a067f68f321ec9/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gap-intervals/result.md#exact-comparisons). For every power of two $`q\ge4`$ and $`2q\lt n\le4q`$, the worst exact binary degree in the labelled face indicators, with one arbitrary signed face supplied, is

```math
 b_n=\begin{cases}
 3q&2q\lt n\le3q,\\[0pt]
 4q&3q\lt n\le4q .
 \end{cases}
```

The same degree holds with no supply. The new ingredient is a [shifted negabinary formula](digits.md) valid even before any supply. The lower tests for this second statement can fix a left positive. The optimal odd interaction above concerns the specified right negative and the specified coordinates only.

## Model and cost

Use the fixed square of side $`9L`$, with $`8\mid L`$ and $`L\ge128n`$, the [parent boundary colours, orientation and vertical split](https://github.com/amcnamara/research-complexity/blob/f21bc0bcdb19fe811e8040e6a709c96f6edc8edd/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gap-degree/profiles.md#setting). A full face is a triangle with all three colours. Its sign is positive in counterclockwise cyclic order $`0,1,2`$ and negative for the reverse. Write

```math
 (A,B,E,F)=(R_+,L_-,L_+,R_-),\quad k=A+E,\quad D=A-F,\quad W=D-1+4q .
```

The signed boundary fixes $`B+F=k-1`$. The actual positive count $k$ ranges from one to the cap. One signed address is given before coefficients are chosen. A supplied right negative means $`F\ge1`$. Charge deterministic exact representation on **all** placements and populations with $`3|2D-1|\ge 2k-1`$. The required answer is $`[D\gt0]`$. Values on every other input are free. The margin permits cancelling pairs and disagreement among the votes. Literal common-half agreement would already give the answer from the supply.

Set $`C_i(x)=\binom xi\bmod2`$ using integer binomials. The costed terms are

```math
 C_i(B)C_j(F)C_l(W).
```

Add coefficients modulo two. Total order is the largest $`i+j+l`$ retained. The second cost is the largest $`i+j`$ retained with $l$ odd, zero if absent. There is no charge for the number of products. No intermediate count or bit is supplied. Costs are computed after returning to these three coordinates. An arbitrary change mixing winding and counts need not preserve the second cost.

## Lower bound

The [parity test](lower.md) uses only promised rows of both answers with $`F\ge1`$. A fixed first slot gives the same supplied right negative. On every row, use four further independent pools of $`2n`$ slots each to place $`(A,B,E,F-1)`$ remaining faces. The [pulse construction](https://github.com/amcnamara/research-complexity/blob/f21bc0bcdb19fe811e8040e6a709c96f6edc8edd/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gap-degree/profiles.md#independent-positions-for-the-lower-bound) realizes **any** subsets of these sizes with the designated signs. Its interior strips contribute no further full faces. Seam values can vary because none are read. Thus even a separate choice of coefficients for each supplied address must pass the entire test at this address.

When $`q\ge8`$ the test uses six populations. Summing the target over the rows gives one modulo two. Summing each column of total order at most $`3q`$ with either $l$ even or $`i+j\le3q-5`$ gives zero. At $`q=4`$ a separate 76-row parity test yields the same obstruction. No value on an omitted row enters either sum. This improves the [earlier obstruction](https://github.com/amcnamara/research-complexity/blob/1ab55ae092d0b4caeb9e25a202a067f68f321ec9/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gap-intervals/rounded.md#an-eight-row-obstruction-at-every-scale), which excluded using only even winding orders.

## Achieving the bound

Start with the [single polynomial](digits.md#the-polynomial) $P$ for all populations through $`3q`$. Write $`R=C_{q-1}(B)`$ and $`p=C_1(W)`$. Its only products that can exceed the desired interaction are exactly those in

```math
 M=pR\big(C_{2q}(B)+C_{2q}(F)\big).
```

Indeed in $`U=C_q(B+J(W+q))`$ the contribution from the place one alone is $`pR`$. Every other choice of digits that depends on winding parity also uses a place worth at least four, leaving order at most $`q-5`$ in $B$. All other winding factors in $P$ have even order. Besides $`C_{2q}(B)+C_{2q}(F)`$, the factors multiplying $U$ have count order at most $q$, and $`2q-1\le3q-4`$. Thus $`P+M`$ meets both order budgets.

On the supplied domain $`B+F\le3q-1`$ and $`F\ge1`$. The bit $R$ tests $`B\equiv-1\bmod q`$. Its product with $`C_{2q}(B)`$ would require $`B=3q-1`$, which is impossible. Its product with $`C_{2q}(F)`$ requires precisely $`(B,F)=(q-1,2q)`$. We must restore $p$ at this one pair of counts without leaving the budget.

### The correction

Set $`v=-D=4q-1-W`$. Use the alternating digit function $J$ from [the construction](digits.md#alternating-digits), and put

```math
 \begin{aligned}
 T&=C_{q-1}(F-1),& s&=C_q(F-1),\\[0pt]
 t&=C_1(v)=1+p,& a&=C_q(v)=1+C_q(W),\\[0pt]
 K&=2J\big(\lfloor(q-v)/2\rfloor\big),& V&=C_{q-1}(B+K).
 \end{aligned}
```

The equalities for the bits of $v$ follow by complementation modulo $`4q`$. The answer is $`P+M+Q`$ where

```math
 Q=T\big(s(R+t(R+V))+tVa\big).
```

**Order.** The shift by minus one in $F$ preserves order. For each power of four $h$, the bit at $`2h`$ in $K$ equals

```math
 C_{2h}\big(W+q+1+2(h-1)/3\big),\qquad 2h\lt q .
```

Indeed $`q-v=W+1-3q`$ may be shifted by $`4q`$ before dividing by two, by the congruence for $J$. The same coefficient extraction used for $U$ now gives total order at most $`q-1`$ for $V$. The empty choice contributes $R$. Since $K$ is even, every remaining choice in $`R+V`$ has $B$ order at most $`q-3`$. Consequently $Q$ has total order at most $`3q-1`$. The term $`TsR`$ has no winding. The odd interaction in $`Tst(R+V)`$ costs at most $`(2q-1)+(q-3)=3q-4`$, and in $`TtVa`$ at most $`2q-2`$.

**Values.** $T$ restricts attention to $`F=q,2q`$. In the first case $`s=0`$ and in the second $`s=1`$.

1. If $`F=q`$ we need $`tVa=0`$. Here $`-2q\le v\le q`$. If $`t=a=1`$ then $`-q\le v\lt0`$ and $`e=v+q`$ is positive and odd. With $`d=(e+1)/2`$, the shift $K$ is congruent to $`2J(-d)`$ modulo $q$, between $`e+1`$ and $`3e-1`$ for this representative. We have $`q-e-1\le B\le2q-3e-2`$ by feasibility and margin. Hence $`q\le B+2J(-d)\le2q-3`$, excluding the residue $`q-1`$. Thus $`V=0`$.
2. If $`F=2q`$ then $`0\le v\le2q`$ and $`0\le B\le q-1`$. We get $`Q=pR+tV(1+a)`$. The second term can matter only at odd $`v\lt q`$. Write $`d=q-v`$. The margin gives $`B\le q-3d+1`$ and $`0\le K=2J((d-1)/2)\le2d-2`$. Thus $`0\le B+K\le q-2`$ and again $`V=0`$.

This proves $`Q=M`$ everywhere required. The construction uses one common expansion, including on the rows used for the lower bound. [Boundary.lean](Boundary.lean) checks the shifted residue exclusions. [cost.py](cost.py) expands the correction in the original basis.

## What transfers

The [integral projection](https://github.com/amcnamara/research-complexity/blob/f21bc0bcdb19fe811e8040e6a709c96f6edc8edd/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gap-degree/profiles.md#extracting-counts-without-averaging) applied to the four independent pools sends a labelled polynomial to binomial products without increasing total order. It preserves row constants, even over the binary field. The residual counts are affine in $`B,F,W`$ and integer affine changes preserve total order. Conversely, the [indicator lift](digits.md#the-polynomial) represents any expansion by a labelled polynomial of no greater degree. This justifies the total-degree comparison. The specific interaction cost is charged to the resulting expansion. It is not a gate count, coefficient mass or invariant of every coordinate system.

The universal formula also works with a positive supply at every admissible address. The [all-position lower tests](https://github.com/amcnamara/research-complexity/blob/1ab55ae092d0b4caeb9e25a202a067f68f321ec9/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gap-intervals/result.md#why-the-lower-tests-apply-to-arbitrary-positions) under a fixed left positive use $`k=2q+1`$ or $`3q+1`$ respectively. Their use together with the new upper and the single bit $`C_{4q}(W)`$ gives the stated piecewise degree. The interaction costs can differ by sign. At $`q=4`$ a positive supply admits a formula using only **even** winding orders. The 37 triples in `positive_supply` in [cost.py](cost.py) specify the sum of binomial products for a left positive. All $`324`$ compatible count rows pass direct evaluation. For a right positive exchange $B$ and $F$, replace $W$ by $`31-W`$ and complement the output. The transformation complements each of the five low digits, so an even winding order expands into orders that are still even. This uses only the count constraints.

For side $`9L`$ and $`m=\lceil\log_2(9L+1)\rceil`$, the [slot construction](https://github.com/amcnamara/research-complexity/blob/f21bc0bcdb19fe811e8040e6a709c96f6edc8edd/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gap-degree/profiles.md#independent-positions-for-the-lower-bound) costs $`O((n+m)m)`$ bounded fan-in gates and $`O((n+m)m\log(n+m+1))`$ printed bits, plus $`O(m)`$ bits for the supply. At $`L=\Theta(n^2)`$ one can read the whole seam in polynomial time. At $`L=4\cdot2^a`$ and $`n=3q=\Theta(a)`$ the print can use $`O(a^2)`$ gates while the seam is exponentially long. In either regime a procedure reading the complete printed circuit may inspect or reuse internal gates. The order obstruction gives no necessary cost for that procedure, no total counting result off promise and no unrestricted decision or search lower bound. See [checks and next question](evidence.md).
