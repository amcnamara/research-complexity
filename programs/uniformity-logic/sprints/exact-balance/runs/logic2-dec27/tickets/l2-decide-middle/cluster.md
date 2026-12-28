# What goes wrong with one common threshold

DECIDE · [Charged repair](clock.md) · [Finite lemmas](Cluster.lean) · candidate for independent review

Consider exactly the [old names and word-selected pair pools](https://github.com/amcnamara/research-complexity/blob/caae6c9ee0b47149ca62e8b84e94abfc18f8e792/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-pairs/clock.md#one-word-for-all-alternatives), including the old $`t=2304n`$ observations, threshold count $`k=7t/12`$, map family and placement. Allow middle source fractions now. **Two fixed deterministic CLOCK sources have a common permitted answer array on every large block and opposite promised answers at one label.** Each source supplies all its fractions, across all positions and queries. A single simultaneous procedure can give those arrays if the assumed premise holds at all.

This defeats any decoder seeing only those indexed reports and the public layout. It also defeats the original readout directly. It leaves free a decoder that sees the source description or the literal compiled tables and reasons about them. In fact these particular sources have simple deterministic length calculations. The counterexample will not rely on arbitrary, separately specified acceptance sets for different lengths.

## A center covered in every side

Use (8) and (13) of [the new calculation](clock.md#packing-and-collision-charge) and the old $`2nhb`$ signed sides. Here $h$ is the number of maps and $b$ the number of buckets per map. Mark a label if some signed side contains **only** it among all $N$ labels, before any support is chosen. There are at most $`2nhb=O(nN^{3/5})=o(N)`$ marks. Let $z$ be the first unmarked label.

For each map and bit select the first label other than $z$ in the same bucket with the same bit. Write $D$ for the union of these witnesses. Thus

```math
 z\notin D,\qquad |D|\le nh,\qquad
 z\in P\ \Longrightarrow\ P\cap D\ne\varnothing
 \quad\text{for every signed side }P. \qquad (20)
```

First take no other background. For a second version put $`d=\lfloor N^\kappa\rfloor`$ and take $`s=d-1-|D|`$ additional labels, the first ones outside **all** the map buckets of $z$. There is room. For a given map the first digit of its output is $`f_i(y)`$. Within consecutive blocks of $p$ labels starting at multiples of $p$, every constant coefficient occurs once. Thus the bucket of $z$ has size at most $`\lceil N/p\rceil`$. Since $`h\lt p\le2h`$,

```math
 N-h\lceil N/p\rceil\ge N/p-h=\Omega(N^{1-a})\gt d \qquad (21)
```

eventually. No additional label can partner $z$. We have $`nh=o(d)`$. The first version corresponds to $`s=0`$.

## One tuned cluster and a spread across the middle

Take $`Q=2^{n+6}`$. For $`0\le j\le Q`$ set

```math
 F(j)=\Pr[\mathrm{Bin}(t,j/Q)\ge k],\qquad
 j_*=\min\{j:F(j)\ge3/8\},\qquad \rho=F(j_*). \qquad (22)
```

Changing $j$ by one changes the independent tail by at most $`t/Q`$. Couple the observations with the same $t$ independent uniform integers below $Q$. At least one must equal the newly included integer to change the event. By the first crossing and $`t/Q\le1/32`$ eventually,

```math
 3/8\le\rho\le13/32,\qquad j_*/Q\longrightarrow 7/12 . \qquad (23)
```

Indeed at any fixed positive distance on either side of $`7/12`$, the binomial tail tends uniformly to zero or one by the elementary centered estimate in the [walk proof](https://github.com/amcnamara/research-complexity/blob/e3d8d2959628d43d981375fce23feaca89a7e561/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-batch/walk.md#threshold-and-generation-cost).

Define two sources by giving each label $i$ a prefix cutoff $`a_i`$ between zero and $Q$. On an input of length $`N+i`$, interpret its first $`n+6`$ bits as a nonnegative binary integer. Accept precisely below the cutoff. All labels therefore use nested prefix events on a shared observation.

* Source zero has $`a_z=0`$. Source one has $`a_z=Q`$.
* All members of $D$ use $`a_i=j_*`$ in both sources.
* In the second version, additional label number $`j=1,\ldots,s`$ uses

```math
 a_i=\left\lfloor Q\left(\frac13+\frac{j}{3(s+1)}\right)\right\rfloor . \qquad (24)
```

All remaining cutoffs are zero. For large $N$ the additional fractions are strictly inside the middle and distinct since $`Q\gt3(s+1)`$. Their spacing tends to zero. Every fixed open subinterval of the middle eventually contains a positive proportion of the additional labels. The larger possible support has size exactly $d$ in this version. The fraction at $z$ is always zero versus one, and it is the only high label in source one. In both versions all the labels of $D$ eventually have fractions strictly above $`5/9`$ and below $`2/3`$.

## A common clean array

Use the **old** shared walk, including its common restart for the two members of a pair. On a particular seed the threshold count predicate is increasing in the cutoff $`a_i`$. Thus a pair is positive exactly at the smaller of its two cutoffs, even when it could use different successful indices. For a fixed map, an arbitrary union of these alternatives succeeds at the maximum of the smaller cutoffs. Use zero for the empty union. The same rule for a single-label disjunction uses just the largest cutoff.

Consequently for each fixed map the independent-observation probability is given by (22) at **one** integer. The actual walk probability differs by at most $`1/48`$ eventually, uniformly in that integer, by [the count comparison, (6)](https://github.com/amcnamara/research-complexity/blob/e3d8d2959628d43d981375fce23feaca89a7e561/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-batch/walk.md#a-count-bound-under-dependence). This holds after averaging over the independent word field choosing a map. There is no separate error per pair.

For a signed side through $z$, (20) gives independent probability at least $`3/8`$ for both sources. Answer one, which is allowed even after the error. Other sides are identical between sources. For those, answer one above independent probability $`3/8`$ and zero otherwise.

For a residual pool and fixed map $g$, let $`u_g,v_g`$ be its independent probabilities in sources zero and one. Every new positive pair involves $z$. Its partner with nonzero cutoff must be in $D$ since (21) excluded all additional partners. Hence, for their averages $u,v$ across maps,

```math
 \begin{aligned}
 u_g\le v_g&\le\max(u_g,\rho)\le (13+19u_g)/32,\\[0pt]
 u\le v&\le (13+19u)/32 .
 \end{aligned} \qquad (25)
```

Choose one for both when $`u\gt3/8`$. Each actual fraction is then above $`3/8-1/48\gt1/3`$. Otherwise choose zero for both. Each actual fraction is at most

```math
 \frac{13+19(3/8)}{32}+\frac1{48}=\frac{161}{256}+\frac1{48}\lt\frac23. \qquad (26)
```

Give padding cells zero. This completes the common array using no bad positions. The two versions of background each give a separate pair of fixed sources, and the same answer rule applies.

For the cluster alone one may more simply answer one on all sides meeting $D$, zero on other sides, and zero on all residuals. Every residual has independent probability at most $\rho$ even in source one. The two sources give identical side answers by (20). In source one, in every bucket through $z$ at least one witness differs from it. Both sides of some bit therefore light and $z$ fails the old singleton rule. It also fails every residual vote. With the new tests, these same witnesses force the flag in source one and every residual trial through $z$ is forced positive on clean positions. In source zero the outsider estimate (6) prevents a false positive, even with the extra background.

## Realizability and the single simultaneous procedure

All four sources above can be ordinary fixed deterministic one-sided multitape machines. Hardwire the rational parameters, choice of background and center bit. No table of cutoffs is supplied.

1. Count the input length, compute the dyadic block and label, and retain the initial bits. For each block use the same prime $p$ and irreducible polynomial as in the [pinned maps](https://github.com/amcnamara/research-complexity/blob/caae6c9ee0b47149ca62e8b84e94abfc18f8e792/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-pairs/maps.md#deterministic-tape-construction). This needs $`(h^2+p^{42})n^{O(1)}`$ ticks. The source does not need the pool prime $q$.
2. For each map and bit, list the $N$ records consisting of bucket, bit value and label. Sort by the first two fields. A stable binary radix pass distributes to two tapes and copies back, with sequential rewinds and $`O(n)`$ passes. Scan the equal runs and append to a separate tape the labels of singleton runs. Sorting that tape and scanning from zero finds the least unmarked label. Compute the least witness in each required side by another scan per map and bit. Sort and deduplicate the witnesses. The total number of records processed before sorting overhead is $`O(nhN)`$. All fields and counters take $`O(n)`$ bits. A fixed number of tapes suffices.
3. To find the additional labels in order, scan all labels and recompute bucket membership against $z$ on all $h$ maps. Count the qualifying labels and remember the rank of the input label if present. The two sets are disjoint. Compute $d$ by integer roots and (24) by division. Binary search computes (22) with $`O(n)`$ exact tail comparisons by summing binomial numerators over the common denominator $`Q^t`$. All these integers have $`O(n^2)`$ bits. This last search costs polynomial time in $n$.
4. Compare the prefix integer to the appropriate cutoff. Use dummy values on ill-sized early blocks. The total bound, including reinitialization and travel on the tapes, is

```math
 O\!\left((Nh+p^{42}+h^2)n^{O(1)}\right)
 =O(N^{128/125}n^{O(1)})=o(N^{9/8}). \qquad (27)
```

This fits even $`D_{1/8}(N)`$ eventually. Fixed finite controls and the bounded alphabet give constant literal source sizes, which therefore fit $`n/32`$ eventually. The chosen events describe the actual fractions at the inclusive source deadline. The [old path and loading argument](https://github.com/amcnamara/research-complexity/blob/caae6c9ee0b47149ca62e8b84e94abfc18f8e792/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-pairs/clock.md#paying-for-the-tables-and-histories) implements the same amplified predicates on those deterministic sources. Its semantic description of a single path uses no assumption of promised source fractions. Only the old inference to a unique amplified support required that assumption.

For clarity, the simultaneous procedure in the premise need not be an independent adversary per question. Given any procedure satisfying the premise, at length $\ell$ reconstruct $W$, $N$ and the old eligible lists of tables for these fixed sources. Match the supplied description against those lists, leaving all other calls to the original procedure. At each large block a matching description determines its source and column uniquely by the lossless loader. Distinct backgrounds give distinct literal sources, which can also be arranged by adding unused states. Different blocks have disjoint ranges of pooled lengths. For matches implement the common entries above. Computing cutoffs as above, enumerating all candidate pairs and maps, computing (22) exactly and averaging by integer sums all take polynomial time in $N$. This computation uses only the specified length arithmetic of the controls. It requires no decision about arbitrary sources. Early blocks may use arbitrary replies. Thus the modified procedure still has common time $`2^{O(\ell+1)}`$ and the same eventual bound on its exceptional positions. It witnesses the permitted confusion even with a single rule across descriptions.

[Cluster.lean](Cluster.lean) verifies the cover and witness count, the crossing given the adjacent step bound, ordering of count events, collapse of the pair union, the average estimate and strict margins at both sources after clearing denominators. The actual sorting, calibration, walk and realization costs remain hand arguments.
