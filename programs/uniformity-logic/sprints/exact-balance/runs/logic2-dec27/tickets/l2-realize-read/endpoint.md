# A polynomial test at a stack endpoint

Use the [row comparisons](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/cuts.md#horizontal-comparisons) after restoring the conditional masses with [fixed winners](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/reweight.md). Time is measured as in [the parent argument](https://github.com/amcnamara/research-complexity/blob/8fad97ec40253013a4147748c2115911e4c5d6fb/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-choices/phase.md). A stack is the interval of cells **strictly on one side of a physical head**, ordered away from that head. Its nearest cell is called first. Each actual stack has length at most the side $s$. This test does not distinguish positions by name.

Let $`p,m,W`$ be positive integers with $`W\le s`$. A window starts at a pivot cell of the stack and uses that cell and its next $p$ cells outward, all before any cut. Specify a word $v$ of length $`p+1`$. In the comparison stack let $i$ be the number of cells of this stack before a particular start. Use power sums
```math
 A_l(v)=\sum_{i:\,v\text{ starts at }i} i^l,\qquad 0\le l\le m ,
```
with the zeroth power always one. In the laws the same symbols mean **formal** sums. Read the pivot, its window, the head and order, then count $l$ ordered nearer cells with replacement. A repeated choice uses the same answer. Sum joint probabilities termwise over names. In particular there is no random variable for an integer rank in this definition.

We will apply this criterion only to words such that

1. no two copies can overlap at a displacement at most $`p/2`$, and
2. every actual start has $`i\le W`$.

The first is a condition on the word. The second is imposed only on an ordinary comparison computation, never on the supported observations. On a short stack with no such word it holds vacuously.

## Separation

Set
```math
 D=28W,\qquad Q=\lceil\log_2(4sD)\rceil,\qquad
 m\ge Q,\qquad mp\ge 2DQ .
 \qquad (1)
```

Suppose all the power sums agree with their comparison values in conditional expectation after retaining an observation of the first $`p+1`$ cells, including the head, computed time and endpoint comparisons. We use further observations only to evaluate or bound summands under this conditioning. Assume the comparison stack has these cells as well. Then the retained window at the first cell equals $v$ exactly when the comparison window there does.

Use the same linear combination of the sums on both sides,
```math
 F(v)=\sum_{l=0}^m\binom ml(-1/D)^l A_l(v).
 \qquad (2)
```
On the comparison side this sums $`(1-i/D)^m`$. It is tempting to apply this last interpretation to the laws. The signs in (2) require a separate argument.

## A measured total for each pivot

In each pivot term retain the pivot's reading, including its window and comparison strips, extending the reference for the head. Let $R$ be the sum of the **key lengths** of the stack cells strictly before this pivot. It is observed using only the endpoints. On the right it is the pivot key minus the head key and head length. On the left it is the head key minus the pivot key and pivot length. Use [the same strip direction and same first column](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/order.md#reading-order-including-the-last-endpoint) throughout the row.

Under every further conditioning in budget the conditional sum of these lengths is exactly $R$. Indeed telescope the key changes on the interval from just after the smaller endpoint to the larger one, excluding that larger endpoint. Each internal incidence cancels by the inverse horizontal step, immediacy and restriction. This also gives zero for consecutive endpoints. The lengths are observable integers in $`[1,6]`$. Write $S$ for the formal count of all cells strictly between head and pivot. Thus, under each such conditioning,
```math
 R/6\le \mathcal L[S]\le R .
```
Here $`\mathcal L`$ denotes conditional termwise expectation. Each identity or inequality may be used after fixing any already selected cells, since they are actual tests on the joint tuple. The time and the pivot readings stay fixed. No rank calculated before fixing these cells is reused.

For this pivot put $`a_l=\mathcal L[S^l]`$, with powers expanded as ordered choices and $`a_0=1`$. Its contribution before multiplying by the pivot probability in (2) is
```math
 f=\sum_{l=0}^m\binom ml(-1/D)^l a_l .
```
The common pivot readings and any extra strips can be inserted even in terms of lower degree by restriction and the unit-mass rule. All windows are tested with their actual edges. Nonzero probabilities from different summands need no common extension beyond the indicated tuple experiments.

## When the measured total fits

If $`R\le D`$, replace each nearer cell of key length $`d'`$ by $`d'`$ formal choices of that cell, distinguishing one of them. Add $`D-R`$ dummy choices. In conditional mass there are exactly $D$ choices, **including after each previous choice**. This is an accounting of finite sums, with a dummy requiring no query. Select with replacement $m$ times, dividing by $D$ at each step. The contribution $f$ is the mass of avoiding the distinguished choices every time.

Indeed the mass of a hit at each of $l$ prescribed steps, leaving the others free, is $`a_l/D^l`$. Sum out each free choice after conditioning on the specified ones and on any other choices still present. The experiments agree in either order by restriction, including repeated names. Inclusion and exclusion gives the claim. In particular $`0\le f\le1`$. If there are at least $r$ fixed or forced nearer cells after every further observation, the conditional hit probability at each step is at least $`r/D`$ and
```math
 f\le (1-r/D)^m .
 \qquad (3)
```
For the first pivot $`R=0`$ and $`f=1`$. No support test on an unobserved column index is involved.

## When the measured total overflows

A short actual tape can have a very long blank suffix in the graph. We cannot even assume every tested pivot has small conditional distance. For $`R\gt D`$, summing one more nearer cell after each tuple gives
```math
 a_{l+1}\ge (D/6)a_l,\qquad
 |f|\le \sum_{l=0}^m\binom ml D^{-l}(6/D)^{m-l}a_m
       =(7/D)^m a_m .
```
Thus the **entire** contribution from these pivots has absolute value at most
```math
 (7/D)^m\mathcal L[A_m(v)]\le s(7W/D)^m\le 1/(4D).
 \qquad (4)
```
We used nonnegativity of the unsigned top moment, its assumed equality **before** selecting the pivot and the actual position bound. This is also why the height $s$ of a possible blank suffix enters only a logarithm in (1).

## Distinguishing the first start

If the first window is $v$, its pivot has unit mass by head uniqueness and the horizontal step. The other contributions from $`R\le D`$ are nonnegative. Hence (2) is at least $`1-1/(4D)`$.

If the first window is different, consider the starts at distances one through $`\lfloor p/2\rfloor`$ in the retained physical prefix. They contribute at most $`1-1/D`$ in total from $`R\le D`$. In fact at most one of them can start $v$. To see this in the laws, extend the prefix by at most $`\lfloor p/2\rfloor`$ further steps, stopping at the cut. This tests all these windows together. Every eligible position in this range lies on the path by immediacy. Two successes would violate the overlap condition. Marginalize back to bound the sum of their indicators by one, and use (3) with $`r=1`$ separately for each.

Every other eligible pivot has more than $`p/2`$ nearer cells forced by the retained prefix. The total contribution of these from $`R\le D`$ is at most
```math
 s\exp(-mp/(2D))\le 1/(4D)
```
by (1), using total row mass $s$. Together with (4) this gives at most $`1-1/(2D)`$. The comparison stack satisfies the identical bounds directly, since its powers are ordinary powers and $`i\le W`$. Opposite answers at the first position contradict equality of (2).

## Why one of the two words qualifies

At a disputed pop suppose the first $p$ letters $u$ agree and there are two proposed next letters. At most one extension has a period at most $`p/2`$. Indeed if the periods were $a$ and $b$, both periods hold on $u$ and $`a+b\le p`$. With zero-based indexing the proposed final letters would be
```math
 u_{p-a}=u_{p-a-b}=u_{p-b}.
```
Thus one of the two extensions has no such period. It cannot overlap itself at a positive displacement up to $`p/2`$. It is not constant if $`p\ge2`$, which we impose in the application, so at least one of its letters is nonblank. Its actual starts are bounded by the furthest nonblank distance in the true stack. The test thus works no matter how often **both** extensions occur farther away.
