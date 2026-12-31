# Reuse on actual lifts after a paid change of representation

**JOINT · author result on the scope of the obstruction.** The [fixed-path example](core.md) used two outer formulations. There is also an **all-price transfer from any supplied pair**. It costs a constant factor plus the stated sampling overhead. The small sampled dictionary becomes a list of physical inequalities in exact lifts. Even after keeping the old losses, a common group of recipients carries an entire diagonal minor across many sources. At smaller caps one can concentrate **all** terms on the displayed switches on the minimizing cut's recipients. This is an existence result for a choice of witnesses after redesign. A test that may seek other witnesses or other layouts remains live.

## 1. Quantifiers and rate

Take any nonempty real polytope $Q$, $`R=Q+C_n`$ and lifts of sizes $a,b$ as in the [brief](../../../../SPRINT.md), with arbitrary finite widths. The sprint tests the regime $`a+b\le n^3`$. Use a fixed layout. Before changing the bodies fix a subcube at each register stage, with at most $`f\le d/2`$ free bits, and a departure allowance $`1\le k\le t`$. Use the [branching result](branching.md) at `a9da4d55c86911efaf788f5bfebdb8fd2827bfe5`. Its parameter $s$ for free bits is called $f$ here. Take

```math
 p=\lfloor d/1024\rfloor,\quad s=\binom p2,\quad
 I=tm,\quad K_0=\lfloor 2^{d/64}\rfloor,\quad T=2^{d/512}.
```

There are genuine lifts of a new pair $`Q_*,R_*=Q_*+C_n`$ of widths $`a_*,b_*`$ satisfying

```math
 a_*+b_*\le 3a+2b+O\big((1+k)n^2+tfn\big).                           \qquad (11)
```

Write $A_0$ for the number of **additional** negative positions in the sampled dictionary of Section 2, so

```math
                         A_0\le a+O\big((1+k)n^2+tfn\big).
```

At sampled prices choose zero multipliers on the other $`a_*-A_0`$ positions. Every inequality is charged in (11). Only the $A_0$ designated positions can receive positive payments from the sampled rows with these choices.

Use **one** set of choices on this pair. For *every* path departing at most $`k-1`$ times, use the same $I$ positive positions with unit demands. At every stage use all siblings with a continuation inside the later subcubes. Each source has $`K_0`$ disjoint blocks with $s$ pair alternatives per block. In fact each alternative has exponentially many choices of its starting mask. A whole unit can go to its indexed negative position. Within a stage on one path every one of these raw blocks has a diagonal $`s\times s`$ minor on the same rows. Over all these stages and paths the rows lie in **one set of size at most $`ks`$**.

Use the graph of [CUT, equations (2)–(3)](../pr-cut/cut.md#1-common-data-and-the-cut) at `844ebd73eb356ae8a7cbff358c1feb0fdb336bdf` with threshold $T$, source quota $s$ and integer recipient cap $`B\ge1`$. Let $H$ denote the recipients with at least $B$ neighbors in the minimizing source set.

* **Whole minors.** After reselection of intervals and splits within these lists, the maximum at threshold $T$ is at most $`B A_0`$. On each such path, except on at most $`B A_0/s+k(B-1)`$ sources, **every** minimizing cut's $H$ contains all $s$ indicated rows for that source. This holds on every block without deleting any entries. It holds also for switches selected one per block and paid entirely on the indicated rows.
* **Whole support.** Put $`u=B+\lceil B A_0/s\rceil`$. For $`u\lt m`$, on each such path keep the first $`m-u`$ substeps at **every** stage. Remove at most $`t A_0\lceil T\rceil`$ common block labels on that path. Then **all nonzero physical payments** on every remaining alternative of those sources belong to $H$ for **every minimizing cut**. This includes the original summand's contributions. The removed labels can depend on the path. At polynomial $A_0$ there are still $`(1-o(1))K_0`$ blocks. Cycling through pairs still gives a simultaneous whole-demand assignment.

For instance, take $`k=\lfloor\log_2 n\rfloor`$ and $`f=\lfloor\log_2^2 n\rfloor`$. With $`a=O(n^2\log n)`$ we have $`A_0=O(n^2\log n)`$. The first conclusion includes $`(1-o(1))I`$ sources for **every** $`B=o(n^2/\log^2 n)`$, the entire winning range in DESIGN's quadratic-quota count. Indeed $`I=\Theta(n^2/\log n)`$, $`s=\Theta(n^2)`$, and both the omitted count and $`B A_0/s`$ are then $`o(I)`$. For $`B=o(n/\log n)`$ one has also $`u=o(m)`$. On a hypothetical sequence with $`a+b=O(n^2\log n)`$ the full new widths stay at that order. One may instead take $`k=1,f=0`$ to pay only quadratic additive overhead and get one identical minor throughout an arbitrary preselected path. In that case (11) is a constant-factor change for all pairs by $`b\ge D+1`$ from full dimension.

These incidence assertions apply unconditionally, for instance to the original point with a simplex lift of the target. That example has exponential true cost. The precise bound (11) applies even when the original finite cap is exceeded. This construction neither supplies the hypothetical cheap sequence nor increases the unrestricted lower bound.

## 2. Paying for genuine lifts

Use REGISTER's $`td`$ segments $Z$ as in [the sampled example](core.md#1-one-fixed-realization). Take

```math
 Q_0=Q+Z,\qquad R_0=R+Z,\qquad \lambda=n^9,\qquad
 Q_*=Q_0+\lambda R_0,\qquad R_*=(1+\lambda)R_0 .
```

By products and scaling, the true lifts before augmentation cost $`a+b+4td`$ and $`b+2td`$. Their support difference holds at all real objectives, independently of the sample. On the finite price sample take the left dictionaries of the branching result and its [exact padding rule](branching.md#4-which-costs-persist-after-changing-the-bodies). Include the old $a$ negative terms **once per lift**, repeated across the old blocks with the same left factors. The original negative point in each column has a single old preimage, fixed across prices.

For each genuine lift with output $v$, adjoin variables $`z\ge0`$ indexed by the corresponding sampled dictionary and equations

```math
                    w\cdot v-\min w\cdot v=u_w z                     \qquad (12)
```

on the sampled prices, with the minimum taken on the true body. Here $`u_w`$ is the dictionary's row of coefficients. Every point of the body has such a right factor, since all generating columns are represented and convex combinations preserve the equations. Hence the projection is unchanged, including with unbounded fibers. Conversely any chosen right factor can be paired with **any** genuine preimage over that same point. At the sampled price take $`u_w`$ as the optimal multiplier list on these new inequalities and zero on the true lift's inequalities. This is a valid dual certificate by (12) and attainment. Away from the sample the genuine formulation remains in force. There is no counting of equations or hidden cost per column. Applying the construction to both lifts proves (11).

This is the elementary slack-factorization argument used in [the full-list comparison](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-check/review.md) at `b1bf8cbb3f80c021e0587c32aba64319b0f11f85`, applied here to extra constraints on already exact lifts. It gives a choice of physical representatives for the sampled dictionary. One must still pay for the genuine lifts. In particular the payload-pair objective that failed for [the standalone outer systems](core.md#1-one-fixed-realization) is now exact.

## 3. Common columns, prices and repeated rows

For **every** complete history $V$ fix an old terminal optimizer in $Q$ by successive minimization, then its old preimage, before calibrating the cumulative weights. Use it together with the mask endpoint of $Z$ as $`q^0_V\in Q_0`$. Use [DESIGN's columns](../pr-design/pairs.md#fix-columns-before-selecting-any-switches) at `b6ba8464f6fe6d1266a40069f21c8302a1d55814`, exactly as in [the sampled construction](core.md#1-one-fixed-realization). The component outputs are $`(1+\lambda)q^0_V+\lambda c_V(X)`$, with data weight at most two, all registers matched, payload zero. Average uniformly, and use the fixed word translations of that average on the other side. For the old negative terms the corresponding right factors are $`(1+\lambda)`$ times the old slacks. They are independent of $X$. Nothing is discarded, even at crosses with other histories. These choices work for all column histories, including those outside the row sample.

Choose sufficiently large preceding-price multipliers at least one, uniformly at each depth of the finite tree. Apply [CUT's amplification (7)](../pr-cut/cut.md#4-exact-support-after-a-failed-cut) to the original negative terms. Explicitly, first take a sufficient multiplier and an optimal old dual solution at each node. Increase the preceding-price multiplier further, adding the corresponding multiple of its optimal dual solution. This preserves optimality because the new minimizing face lies in the preceding one. By finiteness the increase can be chosen to make every previously positive old term on the fixed terminal points at least one. This property persists at all later substeps of the mask. These choices are made across all nodes before selecting witnesses. Cumulative target and segment formulas continue to hold. At all nodes beyond the sample one can use true dual certificates. No lower bound here presupposes that the same choice is forced on other presentations.

For a path with at most $`k-1`$ departures, every price on each sibling up to and including its own payload and closing step is in the sample. Complete the sibling using later masks inside their subcubes. Repeat [the core blocks](core.md#2-sources-blocks-and-starts), with one common $p$-set $J$, probe index $z$, and binary tail of $`\lceil\log_2 K_0\rceil`$ bits encoding the $K_0$ block labels. Reserve also a disjoint set of $`\lceil\log_2 K_0\rceil`$ additional bits. Outside all these indices choose at stage $h$ a fixed subcube coordinate $`w_h`$, possible since at least half the coordinates are fixed. Set its bit opposite to the fixed value on **both** start and end. Thus both are departures regardless of the mask actually used by the path at this step. Keep the end zero on $J$, $z$ and the additional bits. For each subset $`E\subseteq J`$, a start sets $E$ and $z$ to one, leaving the rest of $J$ zero. Use $K_0$ different patterns of the additional bits for each $E$. Thus the earlier hits shatter $J$. Use the sets $E$ of size two for the diagonal minor. Use end probe $`\{z\}`$. Starts vary only on the specified bits of the end. The masks are distinct within and across blocks at the prefix. The optional marked-mass filling still works since $`(2^pK_0+1)(2/3)^d\lt 2^{-d/64}/(2K_0)`$ eventually.

The designated positive position for each payload step still pays the entire unit at its own disjoint mark for every mask. Its coefficient is one. Its word term uses the actual endpoint mask, and all other terms vanish on that unit probe since the complete nonnegative sum is one. Thus all masks are tied in these lists. Fix the indicated common ordering over all payloads and prefixes at the stage, and allow all alternatives in a block before its one common end. At the start the end probe hits once. Every switch uses the original witnesses.

At stage $h$ let $`r'=1+\sum_{g\lt h}a_g`$, using the path's prior departures. The aligned column decoder equals the end mask at that slot. The old negative terms occupy different positions. The computation of [the common minor (9)](core.md#3-reading-the-very-same-negative-positions) therefore applies unchanged using slot $`r'`$, because the new bits have no effect on its row or column indicators. For pair alternatives and $`i\lt v`$ in $J$ the raw payment on the slot's data position labeled $`(i,1,v,1)`$ is

```math
                 \lambda c_h(1+1/N_0)\,[E=\{i,v\}],                  \qquad (13)
```

where $`N_0=1+d+\binom d2`$. All $`K_0`$ starts for a given pair in the block have this vector. The scalar is at least one. Taking one start for each pair gives the desired rank. This is a simultaneous incidence assertion. Taking only one alternative per block suffices for the actual disjoint assignment of whole demands.

## 4. Two levels of retention

**Whole minors.** For a fixed path, every starting price allowed at a sibling is in the sample, even when using any other end occurrence. The true block can never be paid with these multipliers. Thus [the cut comparison (10)](core.md#4-why-even-the-remaining-payments-lie-in-the-cut) gives $`s(I-|X|)\le \Phi\le B A_0`$ for any minimizing $X$. Each source has every row of its assigned minor in its neighborhood at threshold $T$, by repeating that pair on all $K_0$ disjoint blocks. Partition the sources by their slot $`r'`$. Each part with at least $B$ sources in $X$ has all $s$ of its positions in $H$. The remaining parts contain at most $`k(B-1)`$ sources in $X$ altogether.

One can take the **same** exception set for all minimizing cuts. For any fixed neighborhood, adding one source increases the capped degree by one if adjacent and not yet saturated, and by zero otherwise. This increment can only decrease as the set grows. The linear term has constant increment. Adding the elements of $`X\setminus Y`$ successively to $`X\cap Y`$ and to $Y$ thus shows that the sum of the two cut values on $X,Y$ dominates that on their intersection and union. Intersections of minimizers minimize. Apply the preceding count to the intersection of all minimizing sets. Its $H$ lies in each of the others.

**Whole support.** Fix the path and a stage $h$. Consider all displayed alternatives on the first $`m-u`$ substeps. If a negative position has a positive payment at an alternative on one of them, it pays at least one at the **same** start, end and column on each of the last $u$ payload substeps. This uses two facts.

* The old terms have the amplified multipliers above, with the same old terminal point. The inequalities of the true lift have zero selected multipliers.
* On the remaining positions use [the list of active entries](core.md#4-why-even-the-remaining-payments-lie-in-the-cut) with the current slot. Every differing bit goes from one to zero, now including any selected additional bits. The previous counts agree, so only the direct segment terms, aligned mismatch, data, count, register and already present payload terms can pay. Their positive values are at least one and persist when the weights increase and another payload is read. This uses the same mask and the same endpoint column. Earlier completed stages contribute zero because they match, including the earlier exceptional stages.

The positive mark at the later step uses its own unit payload. Its end optimizer, tie order and demand are unchanged. At **each** of the last $u$ sources, one can therefore choose the indicated switch separately in each block where such a positive payment occurred. Let $`n_{h\ell}`$ be the number of these blocks for recipient $`\ell`$, taking the union over alternatives and early substeps before counting. If $`n_{h\ell}\ge\lceil T\rceil`$, that recipient has at least $u$ neighbors in the graph, even though different recipients can use different switches.

By the same comparison **every** minimizing source set omits at most $`B A_0/s`$ sources. A recipient with $u$ neighbors has at least $B$ left and belongs to every corresponding $H$. For each stage and recipient with fewer than $`\lceil T\rceil`$ blocks, discard just the block labels counted for that pair. The union bound over the $`t A_0`$ pairs proves the claimed exception count. At polynomial width it is $`o(K_0)`$ because $`1/512\lt1/64`$. There is no union over paths. This argument neither replaces the original columns by truncated ones nor charges all alternatives in a block simultaneously.

## 5. Validity, evidence and next test

**Changing the dual can destroy containment at the same column.** Take the initial point $`Q=\{0\}`$ and a simplex lift on the words of $C_n$ as the original positive lift. In the true negative product $`Q_0+\lambda R_0`$, take the preimages of the word components given by their unit simplex vectors, then average. With the sampled dual, every simplex position has zero multiplier and lies outside every $H$ by zero degree. At the start of a displayed switch use the true product's dual instead, zeroing the dictionary multipliers. For the simplex choose the multipliers equal to the scaled target gaps. On the word $`c_V(\{z\})`$ the earlier stages match, the current register is zero, the start has one hit and the payload is zero. Thus the payment on that simplex position is $`\lambda\sum_j\lambda_{hj}/N_0\ge1`$, at the very same preimage, for sufficiently large $n$. This tests containment in the **original** $H$. Recomputing the graph can change $H$ itself.

Hence the support conclusion is for the choices supplied. It does not imply any containment of all possible supports in the sense of [CUT's characterization](../pr-cut/reserve.md#1-an-all-price-criterion) at `ad741bb0515dc70bffd16200c2a55e0a8d76ffed` and the supervisor's comparison of tight positions on two lifted faces. Nothing here limits the union over all optimal duals or all preimages.

The augmented lifts project exactly onto the **new** bodies. All sampled payments use these lifts. The addition, padding and factor charges in (11) matter. For a lower bound that can choose its own favorable probes after seeing the lifts, these constructions do not show that every path fails. In particular few-departure paths need not be typical in the [reviewed experiment](../pr-check/review.md) at `7c46987a9e3a4f13022e5d64c667eac8a838d86f`. Although the special columns are fixed across every price, the special multipliers are supplied for the sample. The full-row comparison and the order $`\Omega(D\log D)`$ remain unchanged. A new attack would have to exploit simultaneous constraints outside the selected price family, or a choice of representatives that these examples cannot force.

[Transfer.lean](Transfer.lean) checks preservation of the projected set given the nonnegative column witnesses, and the simultaneous deletion step from the degree implication. Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. [Exact replay](transfer_check.py) tests 576 old segment payments under amplification, including a position that first pays at the last step and one whose early payments require deleting exactly one rare tail. It also checks 5,992 two-slot cuts (3,256 with multiple minimizers) and 1,776 payments under the second simplex dual. These examples test the argument using just the displayed switches. Other switches could increase their graph degrees. The remaining steps, including LP duality, the calibrated choices and the asymptotics, are hand arguments. No independent review or priority claim. The [fixed-path checks](core.md#5-verification-and-remaining-decision) at `cf89bd3b0a75b9a30477885d9f4eed140582e607` and [search record](path.md#4-limits-checks-and-provenance) give the local dependencies and prior work. The extension here uses CUT's amplification with common ordered blocks supplied by the sampled dictionary.

```sh
p="$PWD/programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-joint"
python3 -B "$p/transfer_check.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$p/Transfer.lean")
```
