# What a change of order costs

**Decision for [signed reuse](../../../../../../OBLIGATIONS.md).** Even requiring exact coverage on **all** prices allows the same physical comparisons to serve every ordering of disjoint groups. The separate test for changed directions is to charge the predecessor comparisons that reverse. A size recurrence multiplying the cost of one restricted graph by the number of orders lacks a bound on this overlap.

## Statement

Use the [sprint model](../../../../SPRINT.md) with $`N=1+k+\binom k2`$ coordinates. Write $`H_x=e-c_x`$ and $`X=\{w:H_x\cdot w\ge0\text{ for all }x\}`$. No randomness or output is required. Suppose **any** supplied graph $G$ of size $s$ with $g$ binary maxima covers every generic simple apex wall. Fix a profile of positive group sizes with total $`p\le k`$. For every disjoint ordered tuple $`A_1,\ldots,A_l`$ of these sizes use the prices of [winning.md](../../../../../parity-of-optimization/runs/parity-dec31/reports/winning.md)

```math
 u_j=\sum_{h=1}^j t^{h-1} w_{A_h},\qquad 0\lt t\lt 1/4.
```

Here $`w_A`$ has height one, singles one on $A$, pairs $-2$ inside $A$, and zero elsewhere. Its reading against $`H_x`$ is $`(1-|A\cap x|)^2`$. Denote by $`v_j`$ the same prices with the groups replaced by consecutive intervals starting at position one. Call these the reference prices.

There exists **one** full covering graph with two copies of the $g$ comparisons and at most $`R=O(k^2\log k)`$ other gates apart from the sums implementing the two copies. Its total cost is at most $`8s+R`$. All other maxima depend only on the base prices $y$. Both copies have exactly the signed input gaps of $G$ at $`v_j`$ when evaluated at $`u_j`$, simultaneously at every truncation. At the last price both receive the same fixed permutation of **all coordinates** on a neighborhood, fixing height and inducing the usual permutation on pairs. It carries $`u_l`$ to $`v_l`$. This includes arbitrary further signed refinements sufficiently close to that price.

In particular take any finite family of histories and match further prices by pulling back the same reference perturbation, small enough for the whole family. In each copy the following sets agree literally across histories.

* The comparisons first strict at each step, using eventual signs for small $t$.
* The comparisons reached behind the same selected labels, following winning inputs, both at ties and sums, with reconvergence counted once. One may start at either or both inputs of the selected labels.
* At a generic simple contact in the terminal neighborhood, the comparisons exposing nonpoint faces, including simultaneous witnesses. Genericity here is required for the graph at all the pulled-back contacts. Removing the finite union of the extra proper hyperplanes leaves a dense relative open set.

For any such matched charge let $T$ be its set of copied comparisons, and $`D_\sigma`$ the set including reached auxiliary maxima for order $`\sigma`$. Thus for any two or any number of orders

```math
 |D_\sigma\cap D_\tau|\ge |T|,\qquad
 |D_\sigma\triangle D_\tau|\le R,\qquad
 \left|\bigcup_\sigma D_\sigma\right|\le |T|+R .
```

These statements concern actual graph labels. A globally stable assignment of conic coefficients is a separate issue. The proof below does not assume stability. The construction is a redesign of a **supplied full witness**. It gives no small witness from scratch and makes no assertion of minimality.

## Two arrays of prices

Here is the relabeling argument. It is useful to allow signed differences temporarily. All operations are homogeneous piecewise linear. For a nonnegative width $w$ write

```math
 [z]_w=\max(-w,\min(w,z)).
```

A transposition with width $w$ adds $`[b-a]_w`$ to entry $a$ and $`[a-b]_w`$ to entry $b$. It acts exactly if $`w\ge |b-a|`$, and does nothing at zero. Apply it coordinatewise to records. For a list of candidate transpositions at most one of whose widths is positive, use the sum of their increments from the same old entries.

First work only on **two scalars per position**. Let $`r_i`$ be the maximum absolute price among single $i$ and all incident pairs. Raise each $`r_i`$ to at least the $p$-th largest of these original numbers. This floor will keep all labels separated near $`u_l`$, even for unused positions. Initialize two arrays of records $`(y_i,r_i)`$. For $`i=1,\ldots,\min(p,k-1)`$ do the following on slots $`h\ge i`$. Compute all controls from the first array, reading its current entries $`(Y_h,R_h)`$. Put

```math
 B=\max_{h\ge i}R_h,\quad q_h=(2k+h)Y_h,\quad
 u_h=\min\left(D,16\left(q_h-\max_{j\ge i,\ j\ne h} q_j\right)_+\right).
```

Omit the cap $D$ at the first stage. Only one $`u_h`$ can be positive. On the first array transpose slots $i,h$ with width $`u_h`$, on the second with width $`(u_h-2B)_+`$. A self-transposition has no effect. Save the widths. The next cap is

```math
 D'=2\left(\max_h u_h-4B\right)_+ .
```

The norm entries remain nonnegative even on partial transpositions. **At every input at least one array has only exact transpositions and zero moves throughout.** While the cap stays positive after a stage, both arrays agree and have had full width there, since the required differences are bounded by $2B$. At the first stage with zero outgoing cap, if $`\max_h u_h\ge 2B`$ the first array has a full move. Otherwise the second has zero width. Every subsequent move is zero on both. This proves the assertion, including equality cases. Call a side clean if at every stage its used width is zero or at least $2B$.

On a truncation the nonzero groups move to the front in order. Indeed, at the largest remaining single value $z$ the largest current slot index with that value beats the others in $q$ by at least $z$. Singles of later groups are at most $`z/4`$. The current $B$ is at most $2z$ and nonincreasing, including the floor. A previous cap of at least $8B$ suffices for both widths to be full and the next cap is at least $8B$. With no remaining positive singles the unfilled tail is all zero. This proves cleanliness of **both** sides and the same sequence of moves. At the final truncation every performed selection has a unique largest key with slack to spare, and the floor is positive. The transpositions therefore persist on an open neighborhood.

### Moving the pair fields at low cost

To obtain a cubic bound one can already apply each candidate transposition directly to the affected fields. The following refinement pays only once for moving all fields by a comparison network.

For each array separately, in its final slot order set $`B_j^*=\max_{h\ge j}R_h`$ and $`T_i=\sum_{j\ge i} B_j^*`$. Send these scalar tags back through the saved transpositions in reverse order using $k$ times their respective widths. On a clean side every reversal is exact. At the reversal of stage $i$ every tag in the current tail lies between zero and $kB$, since the final tail norms there were at most that stage's $B$. Thus at original positions the tags prescribe the intended order. Two tags differ by at least the larger of their original raised norms, by the term $`B_j^*`$ at the earlier of their final slots. Equal tags can only involve zero rows.

Use a fixed comparison network sorting the tags in descending order. At each comparator move all affected single and pair fields by its transposition with width four times the positive part of the tag inversion. The mutual pair stays fixed. On a clean side this transports exactly the same permutation, since every changed entry comes from a row with norm at most the tag difference. Zero rows can be exchanged freely. This proves the permutation guarantee for one array everywhere and both arrays on the ordered prices. Near the last truncation both sides have strictly separated tags and the same fixed permutation.

Computing the initial floor costs $`O(k^2)`$ by insertion comparisons. Prefix and suffix maxima give all leave-one-out maxima per stage at linear cost. With binary addition chains the slot factors and reverse widths cost $`O(k\log k)`$ per stage. All stage controls, record and tag updates together cost $`O(k^2\log k)`$. Use the established [Ajtai, Komlós and Szemerédi sorting network](https://doi.org/10.1007/BF02579338) with $`O(k\log k)`$ comparisons. Each moves $`O(k)`$ fields. This is a size bound, with arbitrary fan-out, for one graph per length and prescribed profile. Insertion comparisons alone give the independent $`O(k^3)`$ alternative.

## Physical contacts and predecessors

Represent a signed scalar by two ordinary wires with that difference. Subtraction swaps slots of the subtrahend before addition. Use

```math
 \max(a-b,c-d)=\max(a+d,c+b)-(b+d).
```

This costs one actual maximum and three actual additions, and preserves the signed gap. Each sum costs two additions. Carry height unchanged as the pair consisting of height and zero. This proves the cost with the auxiliary arithmetic included in $R$. Within either copy of $G$ every negative slot is an addition of negative slots, hence a function only of $y$ and built without any copied maximum. The positive slot of a maximum takes its winning positive child plus the opposite negative slot. These facts give the asserted agreement of predecessor sets and signs by induction. They apply also to repeated or bypassed wires.

At any generic simple wall price all auxiliary wires independent of height expose points, since $`H_x`$ has first coordinate one. Hence both relabelings are linear on a ball there. One is an actual permutation on the ball. Indeed the finitely many equalities between these two linear maps and the possible permutations cover the ball, so one equality holds identically. The chosen copy receives a simple apex contact. In $G$ every simple contact has some nonpoint maximum, by density of generic contacts and closedness of the finite union of the nonpoint loci. Applying an invertible permutation and adding a locally linear negative slot preserves this nonpoint face up to translation and permutation. This proves exact coverage even off the ordered approaches. In the terminal neighborhoods the same argument applies to each maximum in both copies individually.

On the matched terminal neighborhoods one can also pull back each nonnegative high-chamber identity of [winning.md, equation (1)](../../../../../parity-of-optimization/runs/parity-dec31/reports/winning.md#setup-and-result) from one copy. Permute the word labels, keep its coefficients and set the rest to zero. Full chambers there refine the pulled-back comparison signs. The identities are identities of linear forms, so extend to the entire corresponding closed chamber. This is a local matching of choices. It does not assert that their supports agree on links elsewhere.

## Exactness controls and attribution

The [exact-subtraction review](../../../../../parity-of-optimization/runs/parity-dec31/tickets/po-check-accuracy/review.md) applies to the new graph, with $P$ summing **all** its physical maxima once, $`Q=P\cap(P+C-e)`$, and $`P+C=Q+K`$. No cost for $Q$ is inferred. Every argument uses open wall neighborhoods or closed limits with no prescribed margin. An approximate inclusion at any fixed precision alone would not justify the first contact in $G$. The [one-last-maximum review](../../../../../parity-of-optimization/runs/parity-dec31/tickets/po-check-wall/review.md) concerns a stronger parity premise. Here every witness is transported, with no parity test. The [unrelated breaks](../../../../TRANSFER.md#failure-test-for-b) may be present already in $G$. They can also be appended after the construction at linear cost in the fold count. Refining the generic set changes none of the coverage requirements by the same closedness argument. A fold using height and one single cannot supply a generic wall of weight at least two.

The historical paths above, including [the selected-chamber control](../../../../../parity-of-optimization/runs/parity-dec31/tickets/po-sum-centers/levels.md#adverse-test-for-all-reorderings), are pinned at `bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699`. That control can miss every generic wall of weight at least two. Here both copies arise from a supplied **full** graph. For prior methods see [Zhang, Naitzat and Lim, ICML 2018, Proposition 5.1](https://proceedings.mlr.press/v80/zhang18i/zhang18i.pdf#page=6) on tropical rational arithmetic and the published comparison formulas above. [Dym, Lawrence and Siegel, v2, Corollary 2.9 and Section 4](https://arxiv.org/pdf/2402.16077v2#page=6) address continuity-preserving frames for permutations of point clouds. The two arrays here need no equivariance. One may leave the orbit, and only the ordered prices must share an image.

On 31 December 2026 I checked the published program index, semantic paper searches on sorting networks and permutation continuity, and academic graph records for arXiv 2402.16077, 1805.07091, their arXiv DOIs and both AKS identifiers (also [STOC 1983](https://doi.org/10.1145/800061.808726)). Snapshots used arXiv 316 through December 29, the November 10 CS citation subset with citing year at least 2020 and July Crossref links. Outgoing references were missing for both AKS records and incomplete elsewhere. I did not reconcile all editions or check every citing paper. Priority and independent review are open.

## Checks

[Lean](Transport.lean) proves the common clean side over a list subject to the cap, the ordered cap inequality, scalar clipping, reverse width, pair transport inequalities and signed maximum identity. The eight axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. The norm and tag inductions, network application, genericity, physical reachability and costs are written proofs. [Integer replay](transport.py) uses insertion comparisons. Of 3,987 arbitrary cases, 1,448 had only the second clean side, 199 only the first and 2,340 both. All 3,601 truncations of 1,081 five-position histories and 1,081 signed terminal perturbations passed. The checks concern relabeling alone.

```sh
d=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-charge
python3 -B "$d/transport.py"
node graph/github_math.cjs "$d/orders.md"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Transport.lean")
```
