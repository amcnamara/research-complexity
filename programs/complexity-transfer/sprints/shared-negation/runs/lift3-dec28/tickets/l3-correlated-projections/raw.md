# Splitting individual raw permissions

**PRIOR · compare · candidate.** The [common-distribution obstruction](frontiers.md#one-distribution-for-every-proposed-receiver) extends to arbitrary partitions of the raw ports. There is just **one designated raw bit per terminal**, namely the permission for its all-zero tuple. The partition can change from one accepting rectangle to the next. Require at least $`m/3`$ designated bits on each side. Either side can inspect everything it receives, including unrestricted absences. There is no test for independence of presentation here.

## One common law at one weight

Use the same induced socket graph $J$, dormant options, long pin and exterior. Allow all live permissions to vary independently at total live weight $m$. These words all have the same physical weight $a$. The regional repair still works even at a terminal with no live permission. The dormant coefficient there must be zero by the pin, contradicting oddness. Thus among all words at this weight the positives are exactly the matchings and **every** other choice of live bits is a negative in $Z$. This is the same data predicate as in [the earlier overlap experiment](https://github.com/amcnamara/research-complexity/blob/36751891f574b3a1105d8fa7845ef87d5d76321b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-reference-unions/cuts.md#a-linear-number-of-sites-in-the-residual), with another placement and the independent edge marking law from [the communication count](frontiers.md#count-communication-even-when-the-cut-changes). The proof also works on that earlier placement.

Consider a rectangle across any allowed partition $`A,B`$. Assume it contains no tested negative. Take its matching inputs and divide them by the number of their live ones in $A$, giving at most $`m+1`$ classes. Within one class any left-right mixture is still at weight $a$. The rectangle contains that word, so it has to be a matching.

In such a class each terminal has a fixed side holding its selected live permission. If two words differ on that side, combining the two halves omitting the permission leaves that terminal empty. Write $S$ for the sites whose selected bit belongs to $A$. There are two possibilities.

* If the number of sites where the all-zero port belongs to the other side from the selected bit is at least $`\xi m`$, then every one of those sites is matched throughout the class. Take a linear number of pairwise nonadjacent such vertices. The events that no incident edge is marked there are independent, each of probability at least $`1/8`$. Any one of these events would leave the vertex unmatched. Thus the class has exponentially small mass.
* Otherwise $S$ differs from the set of $A$-designations at fewer than $`\xi m`$ sites. The designated cut crosses $`\Omega(m)`$ edges. Moving these vertices changes the crossing count by at most $`3\xi m`$, so for a sufficiently small fixed $`\xi\gt0`$ the selected cut still crosses linearly many edges. Each crossing bit is fixed throughout the class by the mixture argument. The independent packing of crossing edges gives exponentially small mass again.

Absorb the $`m+1`$ factor into the exponent. Thus every such rectangle has mass at most $`2^{-\gamma P}`$ for a fixed $`\gamma\gt0`$. A family of sound receivers with communication costs $`c_j`$ on their respective partitions covers at most a fraction

```math
 2^{-\gamma P}\sum_j 2^{c_j}
```

of this **same** distribution. The expression works for any finite family, including after seeing the circuit. No sampling, output of a chosen row or promise of efficiency of the local functions is required.

## Physical use

For one physical cut, include raw ports as sources and place each gate on one side. Order the distinct crossing producers topologically, including all direct input bypasses. Send each value once. Given a record, consistency of the sent values is a local condition for each participant, and so is final acceptance on the side of the output. Therefore each accepting record describes a rectangle. This counts the cost of the physical cut even with negations and repeated use. It gives no gate lower bound above linear. The argument also covers a bank of projections using different cuts whose output is an OR of individually sound tests. It allows a rectangle-dependent cut in a cover, provided the cover is actually justified. A circuit need not admit such a cheap cover.

The previous [matching proof bound](https://github.com/amcnamara/research-complexity/blob/36751891f574b3a1105d8fa7845ef87d5d76321b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-reference-unions/cuts.md#charge-a-mixed-certificate) already allows different supports for different proofs with few required absences. That overlap result is counted once. Here absence tests can be unlimited at the cost of respecting a partition on each rectangle. The [physical fixed-cut calculation](https://github.com/amcnamara/research-complexity/blob/36751891f574b3a1105d8fa7845ef87d5d76321b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-boundary-queries/residual.md#statement-on-the-physical-dag) handles more auxiliary guards, but chooses its input square after the partition. Our distribution works simultaneously for all these raw partitions on one short-path experiment. We do not assert survival of every auxiliary guard there.

Run `python3 -B raw_cuts.py` in this directory. [The finite check](raw_cuts.py) uses the seven matchings of a four-cycle. It tested all 1,536 partitions balanced on zero choices, comparing 11,076 pairs of equal side weight. Among them 1,324 tested mixtures were consistent and satisfied the asserted fixed-side and crossing consequences. The 21,180 pairs of different side weights were counted separately. The test concerns the data predicate alone.
