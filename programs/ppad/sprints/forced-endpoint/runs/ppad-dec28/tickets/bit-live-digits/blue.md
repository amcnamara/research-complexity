# Closing the detached paths with blue endpoints

The [first construction](arms.md) can leave the middle red vertices unmatched. Here is a strengthening of the same obstruction using **only blue endpoints**, including all sparse test inputs. The old graphs have at most five edges. No larger locality or extra copy assumption is needed. This note states the replacements to [capacity](capacity.md) and [selection](selection.md) in the order in which the choices are made.

## Local equations

Keep the four special rules on $`q,t,b,r`$ from [the arm test](arms.md#old-records). Again $`X\to Y`$ denotes a mutual edge, and $`t,r`$ are common to both ends with $`r=0`$ at $`t=0`$. Each helper still gives the same one of $`0,t,r,t\oplus r`$ in both directions. Require both of the following helper squares, with corner order $`00,10,01,11`$.

| Use | Values in order |
|---|---|
| Successor switch | $`t,t\oplus r,r,r`$ |
| Predecessor switch | $`0,r,t\oplus r,t\oplus r`$ |

We require separate availability of each pattern for every subcube request in [Section 1 of selection](selection.md#1-choice-order-and-helpers). The failure bound for a specified pattern is unchanged. A factor of two in the number of requests still gives a sparse choice. Use these helpers and four special coordinates before computing eligibility.

Make every eligible ordinary successor record NOR and every eligible ordinary predecessor AND. Others are zero. These tables are fixed **before** sampling ports and forming the potential read set $R$. The default helper values are $`t,t`$ for the two names of each eligible successor and $`0,0`$ for each eligible predecessor.

Use disjoint pairs $`(i,j)`$ with eligible $`S_i,P_j`$. Place the same reciprocal pointers as in selection. Their remaining arguments have helper values $`A,B`$ on the successor and predecessor sides respectively, so that

```math
                   Y_i=\neg(X_j\lor A),\qquad X_j=Y_i\land B.
```

Choose one of two implementations for each pair. In each, corner $00$ of the chosen square is idle, $10$ requires $`r=0`$ at tag one, and $01$ or $11$ requires $`r=1`$ there. Use only three of the four corners at once. Write $v$ for whether the requirement is met, counting idle as met.

- **Successor switch.** Use the first square for $A$ and $`B=t`$. Keep the default for $`P_i`$, which may even be ineligible.
- **Predecessor switch.** Use $`A=0`$ and the second square for $B$. Require $`P_i`$ eligible too. Set **both** its names to helpers carrying $t$. This is a fixed setting across all switch values. It is the only extra eligibility cost.

At tag zero all offsets and helpers vanish. Then $`X_j=0,Y_i=1`$. In fact all ordinary tail bits are zero, and the ordinary head bits are one exactly at eligible successor rows. The path bits change from $00$ to $01$ and give a single blue edge from zero with $`P(0)=0`$. The potentially numerous ones in the head cause no return error because every ordinary predecessor reads a zero helper here or is constant zero.

At tag one a violation in either implementation gives $`A=0,B=1`$, which would require $`X_j=\neg X_j`$. When $`v=1`$ there is exactly one solution.

| Switch | $`(A,B)`$ | $`(X_j,Y_i)`$ | Other outputs $`(Y_j,X_i)`$ |
|---|---|---|---|
| Successor | $`(1,1)`$ | $`(0,0)`$ | $`(0,0)`$ |
| Predecessor | $`(0,0)`$ | $`(0,1)`$ | $`(0,1)`$ |

Indeed $`S_j`$ gives zero at tag one even when ineligible, and $`P_i`$ gives exactly the bit needed to agree with $`Y_i`$. Every unused ordinary bit is zero on both words here. Thus for each satisfying $r$ **all data agree at both ends**. The mutual pairs on $`(q,b)`$ form just $`00\to10\to01`$ on these same data. This is one detached path through red with both endpoints blue. No other tail can pass the displayed equations. With no arms, the two possible $r$ give exactly two detached paths.

The two active settings $`10,11`$ differ in one digit. They name inputs with opposite values at tag one. With $`X_j=0`$ in NOR or $`Y_i=1`$ in AND, that one digit changes the proposed output. A second requirement on another arm makes it change whether a whole detached path exists. The other argument really points to the separately chosen reciprocal index. It cannot be replaced by a common value without affecting the inconsistent equation.

## Charging the return record

Keep [capacity Sections 1 to 3](capacity.md#1-many-variable-positions-in-the-successor) throughout. Use the preceding no-arm setting for the baseline of [Section 4](capacity.md#4-the-second-image). The address sampling and degree argument of [selection Section 2](selection.md#2-compatible-pairs-before-deleting-any-rows) still apply. Set the new defaults by the same correction procedure. There are still just three paths, hence the same second-image bound $`V\le1.082m`$ on kept successor fields with output in $R$.

Take $w$ to be the new name width, $k$ the old low digit count and $`q_*`$ the number of private digits retained for adjustment. Change the offset test in [selection Section 4](selection.md#4-the-deletion-budget). Reject as a switch any slot with **fewer than** $`0.003w`$ adjustable digits whose successor output row lies outside $R$. If there are $Z$ such slots, then

```math
        0.996w Z\le Vw+(4mk-q_*)\le(1.082+0.0205)mw ,
        \qquad Z\le1.107m .
```

Indeed $`k\ge0.999w`$ for sufficiently large widths. Each rejected slot pays at least $`0.996w`$ digits, each either lost or adjustable in one of those $V$ fields. Count both old maps together. This charges missing digits only where they occur.

Write $`E\le0.103m`$ for the total number of reserved or ineligible records. Start with the same $`1.995mD`$ lower bound and retain the losses from endpoint records and dominated ports, at most $`(2E+V)1.001D`$. Of the remaining edges, failure to plant means **both** of the following hold.

1. The successor offset fails the new switch test.
2. The predecessor offset fails that test or $`P_i`$ is unavailable.

Each failed offset costs at most $`1.001D`$ incidences. Each unavailable $`P_i`$ costs at most $`2(1.001D)`$ over the two port choices of $`S_i`$. Therefore at most $`(Z+2E)1.001D/2`$ further edges fail. The lower bound on the remaining fraction in units of $mD$ is

```math
         1.995-1.001\left(0.206+1.082+
                        \frac{1.107+0.206}{2}\right)\gt0.048 .
```

Use [selection Section 5](selection.md#5-avoiding-indirect-interactions) on the survivors. The graph of conflicts already counts all four slots of each old coordinate, including those of $`P_i`$. The switch retains at least $`(0.003-202\cdot10^{-5})w`$ hidden adjustable positions after fixing exceptional fields. This suffices for two designated digits. Both slots of an extra eligible $`P_i`$ are unplanted helper requests and keep the same $`0.7w`$ lower bound on available positions. They can select $t$ independently, even when their fields also carry some of the planted digits. Make these choices only for surviving pairs. Neither the fixed nonkept reads nor the exceptional reads are changed.

All remaining steps of [isolation](selection.md#6-verification-of-the-isolation-property) and [splicing](arms.md#why-the-shorter-segment-survives) now apply to these prints. In particular the off-diagonal setting involved in splicing is itself promised blue. Varying two arms over opposite requirements yields exactly the source edge on either diagonal and that edge plus one detached path off the diagonal. The bound on predecessor reads still uses just three settings per arm, for example $`00,10,11`$.

## Checks

[Blue.lean](Blue.lean) proves the local equations, agreement of the incident data at tag one, the path-bit test and the revised deletion and switch margins. The axiom reports use at most `propext` and `Quot.sound`. The graph and placement remain hand arguments.

[blue.py](blue.py) checks $`4{,}097`$ sorted, full two-name prints including an empty baseline and three disjoint arms, both orientations, both address halves, all four helper corners and cases with unavailable records. It enumerates all tails remaining after the forced bits and compares the mutual edges with an independent description of complete paths. Across $`8{,}581`$ edges it finds only blue endpoints. Of $`3{,}072`$ comparisons changing one digit between active requirements, $`2{,}112`$ change the existence of a detached path.
