# Keeping the original numeral in a sum of many scheduled areas

A fixed number $`t\ge3`$ is chosen before input. We leave the whole first numeral unchanged and use $t-1$ other legal, immediately accepting inputs of the **same** [universal test](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language). Their lengths will depend on the length fields of the first input. This changes the additive offset from $`(t-1)R`$. The reason matters, as a single rounding with omitted terms can give changes of opposite signs.

Write $`f(z)=1^{|z|}0z`$. Call any $`1f(e)f(z)1^a`$ framed, including syntactically framed inputs whose descriptions are invalid. For index $i$ set its height to $i+1$. Use the [fixed polynomial](https://github.com/amcnamara/research-complexity/blob/c91c16f417267f047e6d7379c0cd4babaa4092a0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-extra/collision.md) and constants

```math
V(y)=L((y+1)^d+2y+1)+1,\quad A(y)=V(y)^2,\quad K_i=A(i+1),\quad P=2d,\quad C=(P+8)2^{P-1}.
```

**Isolation.** There is an effective length and payload rule below. Take $`j_1=j`$ with enough final ones as specified there, and let $`M=\sum_{\nu=1}^t K_{j_\nu}`$. Suppose a sum of $q$ framed areas equals $M+b$ with $`|b|\le63182`$. Then the competitors include **the original index** $j$ in either case

* $`q\le t`$, or
* $`q=t+1`$ and $b=1$.

Repetitions and unpadded competitors are allowed. Also $M$ can be kept off all three shapes $`w(w+a')`$ with $`0\le a'\le2`$. This last condition uses just the payloads of two auxiliaries.

## Projections of a frame

Take an ambient width $`\ell`$ allowing leading zero padding. Each framed index has exactly three marks in that width,

```math
b_0=\text{number of leading pad zeros},\qquad b_1=b_0+2|e|+2,\qquad b_2=b_1+2|z|+1=\ell-a .
```

At a precision $r$ the projection of the height depends on the marks at most $r$.

| Marks reached | Projected height |
|---|---|
| Zero | $0$ |
| One | $`2^{\ell-b_0}`$ |
| Two | Replace everything after the machine frame by ones and add one to the resulting numeral |
| Three | Exact height |

Each term changes strictly at all three marks. The first change is positive and each later one is negative since it restores a zero delimiter. This also holds after taking the $P$-th power. For a fixed integer $`\beta`$ take

```math
2^\beta\gt(2t+2)(C+P)+63182+A(0),\qquad G=Pr+\beta,\quad X=2^\ell,\quad Q=2^{\ell-r},\quad S=2^{\ell-G},\quad Z=2^{G-r}.
```

Whenever $`2\le r`$, $`2G\le\ell`$ and a frame has no mark in $`(r,2G]`$, the [rounding estimates](https://github.com/amcnamara/research-complexity/blob/c91c16f417267f047e6d7379c0cd4babaa4092a0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-extra/collision.md#choose-a-precision-shared-by-both-competitors) give a projection $u$ of its height $y$ such that

```math
0\le u\le X,\qquad Q\mid u,\qquad |y-u|\le S,\qquad u\ne0\Longrightarrow (u=y\ \text{or}\ u\ge y+Z) .
```

Indeed if the first mark is beyond $2G$ the index drops to zero. At a proper upward rounding the first restored delimiter is at column $v$ with either $`2v=b_0+b_1+2`$ or $`2v=b_1+b_2+1`$. Thus $`G+1\le v\le(r+\ell+2)/2`$ and the gain is in $`[2^{\ell-v},2^{\ell-v+1})`$, proving both bounds. Divisibility follows from the last reached mark. No comparison of $y$ with the target is needed here.

At any such common precision, equality of the two area sums up to $b$ implies **exact equality of the two sums of projected leading powers**. In fact for $`0\lt y\le X`$,

```math
0\le A(y)/L^2-y^P\le CX^{P-1},\qquad |y^P-u^P|\le PSX^{P-1}.
```

These follow by the [power estimates](https://github.com/amcnamara/research-complexity/blob/c91c16f417267f047e6d7379c0cd4babaa4092a0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-extra/collision.md#the-leading-powers-and-the-constant-term). The difference of the projected sums is divisible by $`Q^P`$ and has magnitude bounded by

```math
(2t+1)(C+P)SX^{P-1}+63182\lt2^\beta SX^{P-1}=Q^P .
```

## The spacing and length rule

Let $`\delta=t+10`$ and $`\ell=\delta+\lambda(j)`$, with $`\lambda`$ denoting binary length. Use first offset $`b_0=\delta`$. Its other two marks are fixed by the two original payload lengths. We reserve a gap after its **last** mark, then after each of the three marks of each subsequent target. To reserve a gap after mark $m$ start at $r=m$ and repeat the update

```math
r\longmapsto 2(Pr+\beta)
```

exactly $`3(t+1)+1`$ times. Put the next target mark strictly past that endpoint, or require $`\ell`$ at least the endpoint if there is no next mark. There is no spacing requirement between the three marks of the first input.

For each auxiliary first choose its pad length one past the preceding endpoint. Its one-state, one-tape description with no rows is accepted at time zero. Enlarging the unused alphabet from three to $r'$ increases the description length by $r'-3$ without changing that fact. Choose the least such length making the second mark fit. Choose the least input length making the third mark fit and leaving enough payload bits for the finite condition below. Fill out the remaining width by final ones. Increasing $`\ell`$ adds to all deadlines and leaves all marks fixed. The last endpoint gives a lower bound on the original deadline length. All these lengths are bounded by a fixed multiple of $`1+|e|+|z|`$ for the minimum padding, since the number of updates depends only on fixed parameters. The total width is linear also when more final ones are supplied.

Every putative competitor fits the ambient width. All targets have heights at most $`Y=2^{\ell-\delta}`$, and $`A(Y)\le L^2((Y+1)^d+2(Y+1))^2\le L^2(4\cdot2^d Y^d)^2`$. Thus $`M+63182\lt L^2 X^P`$ by $`P=2d\ge4`$ and $`\delta=t+10`$. Any longer competitor alone exceeds this bound.

In each reserved gap the $`3(t+1)+1`$ disjoint half-open intervals miss all target marks and one of them misses all competitor marks. Choose this one **after** seeing the competitors. Take its left endpoint as precision. The projection identity holds simultaneously at the resulting ordered cuts.

## Why the first cut forces the target

At the last cut all target projections are exact. Suppose first that $q=t+1$, $b=1$ and **every** competitor projection there is positive. Any upward rounding increases a leading power by at least

```math
ZQ^{P-1}=2^\beta X^{P-1}\gt(t+1)CX^{P-1} .
```

Indeed $`u^P-y^P\ge (u-y)u^{P-1}`$. The other changes are nonnegative. Equality of projected powers would then put the competing area sum strictly below $M$, impossible. If all are exact, $Q$ divides every height. The original area equality modulo $Q$ gives $`A(0)\equiv1\pmod Q`$, also impossible since $`1\lt A(0)\lt2^\beta\le Q`$.

Thus in both cases of the claim there are at most $t$ surviving competitors at the last cut. Those dropped have had no mark at any cut. At the first cut the target side is $`H^P`$ for $H=j+1$. At the remaining $`3(t-1)`$ cuts it changes strictly each time, since exactly one auxiliary passes exactly one mark. Every change on the competitor side needs at least one further mark. At most $3t$ marks are available through the last cut, so **at most three marks** have been reached at the first cut.

Here is the full first-cut check.

1. A sole positive contribution must have height $H$. A one-mark completion has no delimiter. A two-mark completion has the unique first length field and its payload followed just by ones. Neither can equal the framed target after subtracting one and removing leading zeros. Hence that competitor has reached all three marks and equals $j$.
2. Two positive contributions require at least one one-mark completion, giving $`H^{2d}-u^{2d}=2^e`$ for integers $`0\lt u\lt H`$ and $`e\ge0`$. Remove common factors of two from $H,u$, reducing the exponent accordingly. Both $`H^d-u^d`$ and $`H^d+u^d`$ of the reduced pair are powers of two greater than two, since $`d\ge2`$. Both are divisible by four, forcing both bases even, a contradiction.
3. Three contributions must all be powers of two before raising to $P$. The first height has $`5Y/8\le H\lt Y`$. For a nonempty description it starts with at least two ones before adding one. For the empty description the smallest case is the numeral beginning with $100$ followed entirely by ones, giving $`5Y/8`$ after the increment. Each contributing power of two is at most $Y/2$. If one is at most $Y/4$ then $`2(4/5)^P+(2/5)^P\lt1`$ makes the sum too small. Three equal to $Y/2$ give a sum of valuation one at three, impossible for $`H^P`$.

This proves isolation. [Marks.lean](Marks.lean) checks the cumulative mark bound and the two-height exclusion, including the descent. No general equal-sums conjecture or hypothesis about the competitors' deadlines enters.

## Excluding a bare damaged rectangle

For $`a'\in\{0,1,2\}`$ reserve distinct odd primes $`l\gt(2P+2)^2`$ coprime to $L$. We ensure that $`4M+(a')^2`$ is a nonsquare modulo the corresponding prime. This forbids $`M=w(w+a')`$. The original height is given, and all but two auxiliary payloads can be fixed first.

In the field of $l$ elements put $`S_*=\{4A(y):y\in\mathbb F_l\}`$. Its size $m$ is at least $`l/P\gt1+\sqrt l`$ by the degree bound. For any translate $b'$ the set $`b'+S_*+S_*`$ contains a nonsquare. To see this, let $`\chi`$ equal one on nonzero squares, zero at zero and minus one elsewhere. If all sums were squares, then

```math
m^2-m\le\sum_{s,t'\in S_*}\chi(b'+s+t')\le\sqrt{m\sum_{z\in\mathbb F_l}\Big(\sum_{s\in S_*}\chi(z+s)\Big)^2}\le m\sqrt l .
```

At most $m$ pairs yield zero. The last inequality uses the diagonal correlation $l-1$ and off-diagonal correlation $-1$. For distinct shifts divide one linear factor by the other, omitting its zero. The ratios run over the field except one, whose character is one. This proves the asserted correlations and the contradiction.

Pick the two height residues by finite enumeration for each prime, taking $b'$ to include all other terms. Combine the choices by the Chinese remainder theorem. If the product of the three primes is $`m_*`$, reserve $`\lambda(m_*)`$ low bits of each of the two **payloads**. Their contribution to the height is multiplied by a power of two, a unit modulo $`m_*`$. Thus the residues are obtained without moving a delimiter, changing the original input or affecting either initial halt. The chosen payloads depend on the input only through the known arithmetic and lengths. The primes and table sizes are constants.

## Why a single cut is less conclusive with repeated constant areas

For comparison, take $`M=K_j+(t-1)R`$ with fixed $t$ and allow any fixed bounded shift of the right side. Exclude $j$ from the competitors. For sufficiently long padded targets each competitor is smaller than $j$, by the increasing gap to the next area. Enlarge $`2^\beta`$ to dominate the entire absolute offset in the power estimate and take one empty interval after the last target mark. The projected powers must sum to $`H^P`$, with at least two positive terms by the delimiter argument.

If every surviving projection is exact, the coefficients of $A$ give a growing excess even with dropped terms. For positive projected heights $u$ and $`0\le a\lt P`$ one has $`u^a\ge u^P/H^{P-a}`$. For the second largest survivor $v$ one has $`v\ge Q`$ and $`2v^P\le H^P`$. At degree $P-1$ alone the excess over $`H^{P-1}`$ is at least

```math
v^{P-1}(1-v/H)\ge Q^{P-1}/(2P)
```

because $`1-(v/H)^P\le P(1-v/H)`$. The coefficient is positive and the other degrees have nonnegative total excess. The omitted actual terms only increase it. If instead a survivor is rounded up and **none** drop, the earlier $`ZQ^{P-1}`$ bound rules out equality once the margin also exceeds the fixed offset.

The remaining adverse case has both a dropped term and a proper rounding. Their changes oppose each other. An excess bound for exact survivors does not bound that cancellation. The several cuts above resolve this for the changed additive offset. The [uniform obstruction](cover.md) applies to both offsets independently of any isolation proof.
