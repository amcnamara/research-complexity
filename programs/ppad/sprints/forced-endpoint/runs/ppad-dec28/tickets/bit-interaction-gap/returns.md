# The return count can be large

Use the [path protocol](checkpoints.md) with $`b=m`$. Fix the full catalogue of ordered, distinct live input names and arbitrary truth tables of arity at most two, with unused name and table fields zero. Allow inessential live names. Count descriptions before imposing the source constraints. Even a unary pair can have $`h=\Theta(\log m)`$ misleading checkpoints in this catalogue.

## A swapped order

Reserve the first bit for colour. Both maps output constant zero there. Take any ordering of the other $`m-1`$ positions. The successor shifts along that order, inserting one at the beginning. The predecessor shifts back, inserting zero at the end, using the order with the second and third positions exchanged. Take $`m\ge4`$.

The proposed vertex $`x_j`$ has just the first $j$ positions of the original order on, for $`0\le j\le m-1`$. The source conditions hold. The predecessor applied to $`x_2`$ produces the singleton at the original third position, so the real path already ends at $`x_1`$. For $`3\le j\le m-1`$ the set of the first $j$ positions is unchanged by the swap. Hence $`P^j(x_j)=s`$ with first arrival exactly at $j$. The reverse path differs at level two. All vertices with a nonzero incidence have colour zero, since each end of a mutual edge is an output of one of these two maps. The instance satisfies the full promise. Colour is trivial here.

## Why many positions are selected

Write $`C_j`$ for the catalogue count agreeing through time $j$. By permuting the noncolour coordinates the $`(m-1)!`$ orders have equal counts at time $`m-1`$, and the corresponding prefixes are disjoint. Therefore $`C_0/C_{m-1}\ge(m-1)!`$. To infer many checkpoints one must also bound overshoot of the threshold.

For a fixed history, each prescribed output at each time tests a single record on a fixed input vertex. Thus $`C_j`$ is a product of per-output counts. One record has $`2+4m+16m(m-1)`$ possibilities. At the first step exactly half survive independently in each row. At a subsequent step $`2\le j\le m-1`$ there are three cases.

* One row switches to one. A genuine record survives, so the ratio of old to new count in that row is $`O(m^2)`$.
* For a constant history including the new value, at least $`m(m-1)`$ records survive by using constant binary tables. To be lost now a record has to read the input bit newly switched on between the last two tests. Only $`O(m)`$ records do.
* For each other nonconstant row the output had switched once earlier. A surviving record must read the input bit whose change caused that switch. If it is lost now, it must also read the newly changed, distinct bit. There are at most 32 such records. At least $`m-1`$ survive by copying the earlier bit with an arbitrary distinct dummy.

The last two ratios are $`1+O(1/m)`$ per row. Over all the rows and including the switching row, the loss $`\log_2(C_{j-1}/C_j)`$ is $`O(\log m)`$. Thus every completed interval before repetition loses at most $`m+O(\log m)`$ bits, and the leftover interval loses less than $m$. The factorial bound forces $`\Omega(\log m)`$ checkpoints by time $`m-1`$. All but at most two positive-index checkpoints in that range are false returns. There are only $`O(\log m)`$ total. This shows a limitation of estimating (2) by the total number of false returns. It gives no lower bound on the number actually queried, much less on the communication of an optimal protocol.

## Checks

Run `python3 -B orbit.py` here. The [script](orbit.py) enumerates every true interval and binary suffix of test replies for sizes from 1 through 14. Only the true trial succeeds in this stress test. All 32,752 patterns passed the shrinkage and operation inequalities, with at most 22 operations. Next it takes the catalogue of all 192 successor functions on four vertices with nonzero first step, counted once per function, and all compatible predecessor functions. For each of three budgets it found a genuine other endpoint on 2,736 common and 336 mixed pairs. The protocol is allowed to answer freely on the latter. For the swapped-order test it uses the full record catalogue specified above, counting compatible tables without enumerating map products.

| $m$ | Selected indices through $`m-1`$, including the initial zero |
|---|---|
| 8 | 0, 1, 3, 5 |
| 16 | 0, 1, 4, 8, 12 |
| 32 | 0, 1, 7, 13, 19, 25, 31 |
| 64 | 0, 1, 10, 19, 28, 38, 48, 58 |
