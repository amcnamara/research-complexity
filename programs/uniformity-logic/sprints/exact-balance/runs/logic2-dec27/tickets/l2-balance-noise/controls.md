# What can go wrong at lower precision

## A pair-only perturbation on the rejected schedules

The sparse construction at [the earlier revision](https://github.com/amcnamara/research-complexity/blob/8f2db019633118424c4834f8e81ee9377820cde0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-defect/result.md) gives a direct test of the one-sided score with deletion noise. This application needs that construction but **does not depend on paired placement**. Use it at the desired fixed level multiplier. Its input tables are invariant under permutations fixing the winning isolate. They have exact restrictions, positive score $Q$ at most $`2^{-\gamma_C(\log_2 n)^2}`$ and $`0\le g=n-2L[B]\le Q/(2cs)`$ by [the correction bound](https://github.com/amcnamara/research-complexity/blob/5f91cedb0dbcab58defffded0b2f141f24a4c0e6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-bits/result.md#comparison-with-the-two-earlier-error-scales).

Let $`H=n/2-1`$ and $`J=n/2`$. The original probability that two given different nonisolate names both win is

```math
 w=\frac{H(H-1)-(2H-1)g/2+Q/4}{(n-1)(n-2)}.
```

Indeed sum the ordered pair indicators and expand $`(B-1)(B-2)`$ around $`B=n/2`$ using exact singleton and pair moments. For both losing replace $H$ by $J$ and reverse the sign of the linear term. Both probabilities tend to one quarter.

For every unordered pair of nonisolates remove mass $`\delta`$ from the both-winning event and put it on the both-losing event **in that pair's table only**. Use the original distribution of full answers within each event, multiplying its entries by the new event mass divided by the original one. This merely changes weights on already legal tuples. All singleton and larger tables, including all triples, remain as before. Each deletion into or out of a modified table has TV at most $`\delta`$ by contraction or equality, with equality on projection from a triple to that pair. The joint order is included automatically. The designated score is now

```math
 Q_0=Q-4(n-1)(n-2)\delta.
```

Take $`\delta=Q/(4(n-1)(n-2))`$, much less than $w$ for long suffixes. Thus the score is **exactly zero** on a rejected family, with superpolynomially small deletion error. Doubling this perturbation gives $`Q_0=-Q`$. This shows both why a lower bound on the designated square cannot be assumed, and why the order $`n^2`$ in comparing the designated square to that of a nearby family can occur. It does not optimize the sufficient exponent in [the stability proof](scalar.md).

The affected nonisolate names need no prescribed colours here. [The receiving calculation](receiving.md#testing-the-loss-in-the-opposite-direction) gives the corresponding **prescribed-winner** obstruction assuming the placement transfer at a larger input multiplier. The resulting tables also have zero designated square. The two constructions therefore distinguish two reasons the precision premise matters.

## Arithmetic at the same compiler

All examples below use the original relation $`n=2cS(j)^2`$ with $`S(j)=2j+4+(j+2)^d`$ for the fixed [clock and scan encoding](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md). Check divisibility, take an exact square root and invert the increasing $S$ by binary search, testing equality. Remove the leading one from the binary numeral for $j$ and parse the two frames and unary suffix. For fixed scans this takes time polynomial in the bit length of $n$.

* For the [waiting and stuck frames](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/controls.md) the table has respectively one or two states, an empty transition list and an empty inner word. The first accepts immediately and holds until the last relay. The second is stuck before acceptance. An exact graph supplies error zero on the first family, while the result rules out either noisy certificate on the second at the stated threshold.
* The [three-tape sparse frame](https://github.com/amcnamara/research-complexity/blob/8f2db019633118424c4834f8e81ee9377820cde0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-defect/grid.md#the-actual-table) has an empty inner word. Its writes force odd total parity whereas a successful read of all streams would force even parity. All suffixes reject. As for the two preceding families its prefixes give $`j+1=J_0 2^a`$, with fixed $`J_0`$ equal to the numeral of the prefix including the leading one, plus one. Check the quotient for a power of two. Thus the deletion obstruction at lower precision occurs even where the family is arithmetically recognizable and decision on it is constant.
* For the [40-bit waiting table](https://github.com/amcnamara/research-complexity/blob/cd05a48079fd381b8d155aea9722578d464a61a5/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-point/point.md#a-waiting-control-for-the-horizon-quantifier) keep an arbitrary inner word of length $r$ and a suffix of length $a$. Its only path advances right over every letter and accepts on the first blank. Hence acceptance is exactly $`2^a\ge r+1`$. Equality is included. This gives both outcomes by an arithmetic comparison even when the inner word varies.

For comparison the [stationary toggling machine](https://github.com/amcnamara/research-complexity/blob/5effaeeb320312b3b11237d596c534cdbcafc388/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mass/precision.md) allows stopping only on even transition counts, hence on odd square sides. This last machine has its own compiled sentence. The present stability claim is for the fixed universal compiler. None of the examples lower bounds the time to decide arbitrary sizes.

## Finite tests

[probes.py](probes.py) varies the pair weight on abstract invariant ballot laws through level three. The laws have one isolate and a mixture of two fixed totals $`n/2`$ and $`n/2-1`$, the latter with probability $`1/16`$ or $`2^{-200}`$. It checks the score, mean, nonnegativity and worst TV over 8,976 deletions under zero, cancelling and doubled perturbations. The ballot experiment only checks the arithmetic. Graph legality in the application above comes from the earlier sparse construction.

The script uses the original [parser and trace checker](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/controls.py), [sparse encoding](https://github.com/amcnamara/research-complexity/blob/8f2db019633118424c4834f8e81ee9377820cde0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-defect/stream.py) and [waiting description](https://github.com/amcnamara/research-complexity/blob/391b124f8a9dbd78b7ec4cf9eabeef88b8e16239/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-point/residue.py). It checks schedule inversion for illustrative constants $`(c,d)=(123,8),(257,16)`$ with exact integer roots, including ten sparse frames, both empty-table cases and adjacent misses. For the 40-bit wait it checks 5,110 traces, with 1,570 accepting, 278 exactly at the deadline and 556 one step late. These are arithmetic fixtures. The result uses the actual fixed constants symbolically.
