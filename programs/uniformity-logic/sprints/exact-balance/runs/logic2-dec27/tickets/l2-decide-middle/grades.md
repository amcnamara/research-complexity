# Three thresholds for a common source

DECIDE · [Decision obligation](../../../../../../OBLIGATIONS.md) · [Finite Lean proof](Grades.lean) · candidate for independent review

One extra repeated bit in each bucket suffices to allow arbitrary intermediate source fractions in the [pair experiment](https://github.com/amcnamara/research-complexity/blob/caae6c9ee0b47149ca62e8b84e94abfc18f8e792/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-pairs/protocol.md). The bit tests for two labels at a **lower** threshold than the label names. The residual uses a still lower threshold. If a true name gets suppressed, the reason for its suppression forces a positive pair at the residual threshold. A different label may supply that pair in every map.

## Finite hypotheses

Let $`N=2^n`$, $`n\ge1`$. Label $i$ has a fixed fraction $`p_i`$ in the unit interval. We only want to include all high labels and exclude all low ones. Write

```math
 H=\{i:p_i\ge2/3\}\subseteq A=\{i:p_i\gt5/9\}
 \subseteq B=\{i:p_i\gt4/9\}\subseteq S=\{i:p_i\gt1/3\}. \qquad (1)
```

We use the same $S$ throughout and assume $`|S|\le d`$. No distributional assumption on $`S\setminus H`$ is needed. The decoder knows none of these sets. For the finite claim **any** nested sets as in (1) suffice. This includes empty levels and ties at the endpoints with the indicated convention.

There are $W$ positions, each with $m$ cells. Up to $E$ unknown common positions may have arbitrary replies throughout. On other positions require just the implications below. Unconstrained replies can differ at every occurrence.

Use $h$ indexed maps $g$ on labels with $b$ buckets each. Define

```math
 Y_g(U)=\{i\in U:\exists j\in U,\ j\ne i,\ g(j)=g(i)\},
 \qquad V_U(P)=|\{g:P\cap Y_g(U)\ne\varnothing\}|. \qquad (2)
```

The first element of a pair must lie in $P$. The second may be anywhere in its map bucket. We use the [previous packing](https://github.com/amcnamara/research-complexity/blob/caae6c9ee0b47149ca62e8b84e94abfc18f8e792/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-pairs/protocol.md#fixed-positions-and-exact-labels) with a different list in the first half.

1. **Names.** For every map bucket, query both sides of each of the $n$ binary label bits. If a side meets $H$, force one. If it misses $A$, force zero.
2. **Collision flag.** In each such bucket ask one further question. Force one for at least two members of $A$. Force zero for fewer than two members of $B$.
3. **Residual.** In a single shared group of $`m/2`$ tables ask about pools $P$. Force one when $`V_B(P)=h`$. Force zero when $`4V_S(P)\le h`$. The lower and upper conditions refer to the **same reply**.

Each name side and each flag uses $`T\gt2E`$ copies at distinct positions. Take their strict majority separately. Any forced bit survives, and a positive majority has a clean positive witness. The decoder needs no list of bad positions. For the residual require each label to belong to a specified list of $`w=qR`$ pools at **different positions**, and to share at most $`DR`$ of these trials with any other fixed label. Use positive integers $`h,q,R,D`$ satisfying

```math
 8E\le w,\qquad 32D\sum_g |Y_g(S)|\le hq. \qquad (3)
```

## Readout and proof

Include $i$ if on **some** map the flag of its bucket is zero and every side for its own name is positive. Also include $i$ if it receives a strict majority on its $w$ residual trials. Write $O$ for the union. Then

```math
 H\subseteq O\subseteq S . \qquad (4)
```

**No invented name.** A zero flag implies that the bucket contains at most one member of $A$. Each positive side used in reading $i$ has some member of $A$ with that bit. Because $`n\ge1`$ there is at least one such member. It must be the same one at every bit. Its name is $i$, so $`i\in A`$. We never infer consistency among free replies. In particular, combining bits supplied by two different middle labels would force the flag.

**Every missed high label has partners.** A label $`i\in H`$ forces all sides of its name on every map. If the name rule misses it, every corresponding flag is one. Thus on each map there are two distinct members of $B$ in its bucket. As $`i\in B`$, at least one of these is a different label. This proves

```math
 H\setminus\{\text{labels read by name}\}\ \subseteq\ \bigcap_g Y_g(B). \qquad (5)
```

Every pool through such a label has $`V_B(P)=h`$. At least $`w-E`$ positive replies remain, so the label is included.

**Outsiders.** For $`i\notin S`$ let $`P_t`$ be its incident pools. Count first by map and then by possible first member in (2). That member differs from $i$, so

```math
 \sum_t V_S(P_t)
 \le\sum_g\sum_{j\in Y_g(S)}|\{t:j\in P_t\}|
 \le DR\sum_g |Y_g(S)|
 \le hw/32. \qquad (6)
```

Each clean positive costs more than $`h/4`$ in (6), including a free positive. There are at most $`w/8`$ of them. Even changing every cell at all $E$ positions leaves at most $`w/4`$ positives by the distinct-position condition. Thus no outsider enters. This proves (4). The estimate uses the aggregate collision bound on the largest set, even if all near-threshold labels favor the adversary on different trials.

[Grades.lean](Grades.lean) checks the no-invented-name implication, (5), the repeated majority rule and (4) for each label. It applies the [pinned vote lemmas](https://github.com/amcnamara/research-complexity/blob/caae6c9ee0b47149ca62e8b84e94abfc18f8e792/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-pairs/Votes.lean) to $B$ for inclusion and $S$ for exclusion. The physical packing and the derivation of these hypotheses from actual probabilities are separate obligations.

## Which interval promise is being used

The [single-interval converse](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/positions.md#the-distance-that-the-promise-supplies) permits all replies between a fixed monotone row on $H$ and on $S$. The operations here are stronger. For example if two middle labels in a bucket both have fractions above $`5/9`$, its flag is forced even if $H$ is empty. More generally, declaring a side positive without a high label still requires a possible supplier in $A$. Two distinct suppliers in the bucket prevent a zero flag there. This coupling comes from using different calibrated calls on the **same** fractions. It would fail if each call could invent its own middle population. It does not require finding a threshold with a sparse boundary, a real-valued estimate of a fraction, or any agreement between two replies that are each truly free.
