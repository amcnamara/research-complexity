# Two finite thresholds for the upper layer

Read [the fixed graph accounts and constants](cover.md) and [the new isolation lemma](frames.md). The tolerances are $`D=c-1+x`$, $`x=B+y`$, $`1\le y\le B`$ where $`c=2B+1`$. Each order is $`2N=2(cM+h)`$ with $`0\le h\lt c`$. The nominal sum $M$ consists of the input area and $t-1$ accepted areas. The [previous offset](https://github.com/amcnamara/research-complexity/blob/c91c16f417267f047e6d7379c0cd4babaa4092a0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-extra/pair.md) uses copies of $`R=K_{2095800}`$. We allow the auxiliary indices to depend effectively on the input.

Use **honest counts** $`1\le t\le x+p`$ with $p=c-h$. This is exactly the range in which the designated $t$ genuine squares at $M$ cells fit the order and vote budget upon acceptance. A detecting choice reads every sufficiently padded framed bit, including rejections, using an input-independent $t,h$. The positive constructions use the original orders at $`t\le2`$, and [spaced auxiliary numerals](frames.md) for larger counts. All negative tests apply to **every** choice of genuine auxiliaries in the stated range, including repetitions and input-dependent choices.

## The finite data

Let $`Q_a(w)=w(w+a)`$. Compute $`f_0,g,s_0`$ as in [the obstruction](cover.md), and record the values of all three $`Q_a`$ modulo $g$. For each $`2\le v\le c`$ compute two integers.

* $`l_v`$ is the least $`0\le j\lt c`$ for which the following lower test holds, or $c$ if none does.

```math
\exists a\in\{0,1,2\},\ w\bmod g,\qquad [a=2]\le j,\qquad Q_a(w)\equiv (v+j)f_0\pmod g . \qquad (1)
```

* $`U_v`$ is the **largest** $`0\le u\le c`$ with **no** upper hit. A hit at width $u$ means

```math
\exists 0\le j\lt u,\ a\in\{0,1,2\},\ w\bmod g,\quad [a=2]+[j+2=u]\le j,\quad Q_a(w)\equiv1+(v-c+j)f_0\pmod g . \qquad (2)
```

Width zero is clear. We use (2) also for signed widths, with no hit at negative widths. Form the constants

```math
H=\max_{2\le v\le c} U_v,\qquad T_*=\max_{2\le v\le c}(l_v+U_v) .
```

The computation in [criterion.py](criterion.py) takes only the fixed parameters. It is a finite test, with no efficiency claim in the size of the compiler.

| Range | Conclusion |
|---|---|
| $`2y\le H`$ | There is a detecting choice with $`h\ge x`$. |
| $`2y\gt H`$ | Every honest choice with $`h\ge x`$ passes all sufficiently large inputs. |
| $`2y\le T_*`$ | There is a detecting choice allowing all remainders. This condition is exact for excluding every positive-count mixed sum by the residue and budget tests. |
| $`2y\ge T_*+s_0`$ | Every honest choice at every remainder passes all sufficiently large inputs. |

Between the last two bounds there may be a compatible **small** lower sum. The bounds leave at most $`\lceil(s_0-1)/2\rceil`$ integer values of $y$ undecided by this comparison. The [independent upper bound on the range](cover.md) already rules out every honest choice for $`y\ge Y`$, with no arithmetic assumption on the compiler. In particular $`T_*\lt2Y`$ by the two theorems, since rejecting framed inputs exist with arbitrarily long padding.

## The graph at an individual choice

Use $`\rho=x-h`$, $`v=t-\rho`$, $`u=2y-\rho=x-p+1`$. Thus $`x+p=c+\rho`$. Write $m$ for checked cells, $q$ for corners, $f$ for lost eligible votes, and $T$ for leftover vertices. By the [one-silent-cell criterion](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/geometry.md) and its [ledger](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/ledger.md), the best deficit for specified pieces is

```math
E=N-cm+q+f-1+[T=2],\qquad T=2(N-cm)+q\ge1 .
```

This counts singleton markings on one fixed simple subcubic graph of order $2N$. With one leftover use one voting isolate, with two use two nonvoting isolates, and otherwise one voting isolate and a disjoint path on $T-1$ vertices. No path vertex supplies a hub. The pieces satisfy the same guards, and no excess of votes can qualify by another route.

On acceptance use $`m=M,q=t,f=0`$. The cells use $`2cM-t`$ vertices. Adding the $`2h+t`$ leftovers gives exactly $2N$ with deficit $`h+t-1+[2h+t=2]`$. The exceptional case $`t=2,h=0`$ fits easily. Replacing just the target by the [same-side headless square](https://github.com/amcnamara/research-complexity/blob/589d3badbb4d5987639004314620ca7bb60839bd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-scale/result.md#a-projected-walk-at-every-required-length) costs $c-1$ further votes, thus passes for **all** inputs when $`h+t\le x+1`$. Again the two-leftover case fits since $`x\ge3`$. This removes $`v\le1`$. Now $`2\le v\le c`$.

### All cells passing and the bounded orbit

For $`t\ge3`$ take [the spaced construction](frames.md). By the full ledger, $`q\le2D+1\lt L`$ and $`m=M+i`$ for $`i\in\{-1,0,1,2\}`$. If all cells pass we have a sum of $q$ genuine squares. Thus $`q\equiv t+i\pmod L`$, forcing equality since $`1\le t\le x+p\lt2c`$.

* For $i=-1$ the deficit is at least $`h+c+t-2\gt D`$ by $`v\ge2`$.
* For $i=2$ there are $`t+2-2(c+p)\lt1`$ leftover vertices.
* For $i=0$ the sum has $t$ terms. For $i=1$ it has $t+1$ terms and must leave $`t+1-2p\ge1`$ vertices. The two cases of [isolation](frames.md#why-the-first-cut-forces-the-target) force the genuine index $j_1$ of the input in either sum.

With one silent cell, $`|N-cm|\le x`$ forces $`i\in\{0,1\}`$. If the damaged orbit lacks a cut family it has no corner, $f=c$, and area $`1\le H'\le63180`$. The genuine squares supply $`q\le x+p`$ corners by the vote bound. Since $`q+H'\equiv t+i\pmod L`$ and both sides lie below $L$, equality holds. In particular $`q\le t`$. The sum of these $q$ genuine areas is $`M+i-H'`$. The bounded-error case of isolation again forces the target. [Ledger.lean](Ledger.lean) checks these counts.

For $`t\in\{1,2\}`$ the same alternatives are handled by the [single-area proof](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/result.md#exact-alternatives-at-a-shifted-order) and [fixed-pair proof](https://github.com/amcnamara/research-complexity/blob/c91c16f417267f047e6d7379c0cd4babaa4092a0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-extra/shifts.md#why-the-test-is-exact-on-the-two-families). In this range $`v\ge2`$ forces $`h\ge x`$, strictly for $t=1$. The pair proof allows a clean upper count only at $p=1$, already covered by a large upper hit below. Use the [pair padding](https://github.com/amcnamara/research-complexity/blob/c91c16f417267f047e6d7379c0cd4babaa4092a0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-extra/collision.md) in that case.

### One damaged rectangle

Write $s$ for the number of genuine areas. Here $`q=s+1`$ and the minimum loss for shape $`Q_a`$ is at least $`c-1+[a=2]`$, attained for all large sides by the [actual rectangle constructions](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/geometry.md#realizing-the-large-shapes). The lower bound is necessary even for small pieces.

**At $m=M$.** A bare rectangle is excluded by the [two chosen payloads](frames.md#excluding-a-bare-damaged-rectangle) when $`t\ge3`$. For the pair only $h=x$ can afford it, and the [gap between consecutive shapes](https://github.com/amcnamara/research-complexity/blob/c91c16f417267f047e6d7379c0cd4babaa4092a0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-extra/pair.md#the-order-and-its-genuine-extra-area) excludes it. With one scheduled area, $`h\gt x`$ already excludes the lower count.

For $`s\ge1`$ the required inequalities and residue are

```math
s+[a=2]+[2h+s+1=2]\le\rho,\qquad Q_a(w)\equiv(t-s)f_0\pmod g .
```

If exactly two vertices remain then $h=0,s=1$ and even both surcharges fit as $`\rho=x\ge3`$. Set $`j=\rho-s`$. The test becomes (1) for $`0\le j\lt\rho`$. Thus no compatible positive count exists if $`\rho\le l_v`$. The largest compatible count otherwise is $`\rho-l_v`$.

**At $m=M+1$.** There are $`T=s+1-2p`$ leftover vertices. The tests are

```math
2p\le s,\qquad s+[a=2]+[s=2p+1]\le x+p,\qquad Q_a(w)\equiv1+(t-s)f_0\pmod g .
```

Set $`j=x+p-s`$. Then $`T=u-j`$, so these are exactly (2). The last two vertices cost a vote precisely at $`j=u-2`$. A hit with $`s\ge s_0`$ in either row gives eventual success on every input by the [mixed-sums lemma](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/supply.md). Use its $s$ immediately accepting areas and large rectangle, obtaining deficit $`c-1+h-ci+s+[a=2]+[T=2]`$ at the specified order. The analytic lemma is needed for this inference, and never for excluding a representation.

Every upper hit either already has the required count or has a large replacement. If $`2p\lt s_0`$, use [the two grids](cover.md#two-ways-to-choose-the-count) with $n=t$, $i=1$, $`Z=\max(s_0,2p+2)\le s_0+1`$. They supply a compatible square and $`Z\le s\le Z+W\lt B\le x+p`$, avoiding the two-vertex exception. The bounds $`t+1\le5c`$ and $`Y\lt B`$ hold for this compiler. This also covers the clean upper possibility for the pair.

Consequently, at **every** individual choice with $`v\ge2`$ the following alternatives hold.

1. An upper hit or $`\rho\ge l_v+s_0`$ implies eventual success for all inputs even with arbitrary genuine auxiliary areas.
2. No upper hit and $`\rho\le l_v`$ give an exact detecting construction with the stated offsets. In particular this is a dichotomy for $`h\ge x`$.
3. With no upper hit and $`l_v\lt\rho\lt l_v+s_0`$, the remaining possible false positive in the spaced construction is precisely an actual lower rectangle and a sum of $`1\le s\le\rho-l_v`$ accepted areas satisfying the displayed budget with the **actual** loss. For small rectangles use the finite [piece tests](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/geometry.md#criterion). The residue alone is only necessary in this case.

## Optimizing over all remainders

The two widths sum to $`\rho+u=2y`$. If the upper test misses, then $`u\le U_v`$ since actual positive widths are at most $x$. When $`h\ge x`$ this requires $`2y\le U_v`$. With arbitrary $h$ and no lower compatible positive count we get $`2y\le l_v+U_v`$. If there is no lower compatible count as large as $`s_0`$, then $`2y\le l_v+U_v+s_0-1`$. These prove the negative implications.

Conversely choose a maximizing $v$, using $l=0$ in the first test and $`l=l_v`$ in the second. Suppose $`2y\le l+U_v`$.

* For $`U_v\le2y`$ take $`\rho=2y-U_v`$. Then $`0\le\rho\le l`$ and the upper width is exactly $`U_v`$.
* For $`U_v\gt2y`$ and $`U_v\ge4`$ take $`\rho=0`$. At a width at least four, $`j=u-2`$ is at least two, so its isolate charge cannot remove any hit. Any hit at a smaller width would give one at $`U_v`$.
* The only remaining case is $`U_v=3,y=1`$. Take $`\rho=-1`$. This keeps width three, avoiding a possible hit at width two.

Use $`h=x-\rho`$ and $`t=v+\rho`$. For nonnegative $`\rho\le2y`$ we have $`h\ge B-y\ge0`$ and $`1\le t\le c+\rho=x+p`$. For the exceptional choice $`h=B+2\lt c`$ and $`1\le t=v-1\le c-1`$. In all cases the original direct false positive is too costly. There is no upper hit and no positive compatible lower count. This proves the table. [Widths.lean](Widths.lean) checks the two charge transformations and this choice of width, including the exceptional case.

## A certificate from small divisors

Let $`m\mid L`$ and suppose a run of $b$ consecutive residues modulo $m$ misses the union of $`Q_0,Q_1,Q_2`$. Modulo $m$ the residues tested in (1) start at $v$ and in (2) at $`v+1-c`$, in both cases advancing by one. Thus for $`m\le c-1`$ one can put the second start at the beginning of the run by choosing $`2\le v\le c`$, giving $`H\ge b`$. More generally take two coprime divisors with product at most $c-1$ and such runs of lengths $`b_1,b_2`$. Put the first start in the first run and the second start in the second run by the Chinese remainder theorem. This gives $`T_*\ge b_1+b_2`$. No analytic result is used for these lower bounds.

For example, **if $`1085\mid L`$**, take $`h=x,t=c-50`$. At $`1\le y\le7`$ the upper test uses only $`0\le j\le13`$, requiring $`Q_a(w)\equiv j-49\pmod{1085}`$. All fourteen residues are missing. For each shape and residue at least one of the divisors $`5,7,31`$ already excludes it. [Interval.lean](Interval.lean) checks the finite table and rules out the original upper congruence for every affordable count. The same run also permits $`\rho=2y,v=1036`$, hence $`h=c-x-1,t=1036+2y`$. There is then no upper count, and (1) is impossible for every $`0\le j\lt2y`$.

The hypothesis is a test on the fixed counter. For instance $`2^{542}+1081`$ is divisible by 1085, so $`k\equiv540\pmod{13020}`$ would suffice by periodicity modulo the three factors. No such congruence is assumed of the actual implementation. We neither change $k$ nor infer that both earlier families fail at these levels. The unconditional extension over their negative result is the [uniform obstruction](cover.md) for **every feasible count**.
