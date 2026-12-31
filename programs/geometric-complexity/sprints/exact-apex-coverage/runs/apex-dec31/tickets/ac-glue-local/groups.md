# What one group of high choices can force

This is a further consequence of the [forest](forest.md) and its [level calculation](https://github.com/amcnamara/research-complexity/blob/50144d59cf1bc91aa603861f336eaf08bc8e6677/programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-glue-local/threshold.md). The width counterexample and the exact level do not use any result here.

**A weaker test survives the forest change.** On a row strictly above a specified wall, ask how many choices have to be prescribed before some positive physical slot slack vanishes at **all** marked rows still present. The choice of prescription and slot may depend on the pair. A sublinear power bound on a constant fraction of pairs in a minimum graph would give a stretched exponential cost. The necessary upper bound on the number of choices is open. The lower bound on that number for the stronger test in [threshold.md](threshold.md#the-additional-hypothesis-for-arbitrary-sharing) does not transfer automatically.

## A group and its common equalities

Fix one exact cover $G$ with $g$ physical maxima. Given a nonempty group of complete high choices, take the cone of single vectors of price and wires satisfying the raw and addition equations, both inequalities at every maximum and equality at every slot selected throughout the group. Call the group sufficient for $X$ if $`H_X w\ge0`$ throughout that cone. For this definition $X$ can be any word. A single high choice is sufficient for every word. Let $`u_X(G)`$ be the minimum number of sufficient groups covering all high choices. Groups may overlap and depend on $X$.

For any of the tested gaps negative at a target $`w^*`$, the forest redesign satisfies

```math
               m+1\le u_X(G')\le (m+1)u_X(G).                               \qquad (14)
```

In particular the direct example has **exactly $m+1$ groups**, even if only one such gap is requested. For the upper bound, divide the new high records according to their first negative flag or the all-positive case, with signs referring to chosen inputs. This fixes a zero-shift copy and the relevant equalities at every one of its flag occurrences. Its old record is high by the [support argument](threshold.md#upper-bounds). Pull back each sufficient old group in this case. Any vector in the new group's cone restricts, after removing the common offsets, to one satisfying the old group's equalities and inequalities. This proves sufficiency. The direct comparisons have one old group because every high resolution takes the height slot at every terminal.

For the lower bound take the $m+1$ high records of the center and ordinary rows. For any distinct two of them, let $j$ be an ordinary member of the pair. At any gate where the pair agrees, the center has that bit as well. Each gate differs from the center on at most one ordinary row. So $`\widehat Z_0+Z(w_j)`$ from (11) satisfies all the pair's common equations, and (12) gives every inequality. Yet

```math
 \frac{H_X(\widehat w_0+w_j)}{H_X(v)}
   =\frac{H_X w^*+H_X(w^*+\gamma\Delta_j)}{H_X(v)}-(m-1)A\gamma
   \lt 0 ,
```

by the strict target gap and the bound $`A\gamma/2`$ on the second normalized term. A group containing this pair has at most these common equations. Thus no sufficient group contains two of the records. This proves (14), including for the shared separator.

## A necessary property on the two layers

Now use the balanced rows $B$ and columns $X$ of size $2r$ on $`n=4r\le k`$ labels, the canonical prices $`w_B`$ from [the parent](forest.md#the-prices-to-be-admitted), and $`1\le t\le n/8`$ integral. A mark has $`|B\cap X|=r`$. On the separated layer $`|B\cap X|=r-t`$ the gap is $`t^2`$. Write $`\delta_\alpha(w_B)`$ for the actual nonnegative slack of physical input slot $`\alpha`$ at this price. A row belongs to a group if **some** high choice in the group has $`w_B`$ in its weak cone. No tie selection has to be fixed across columns.

Take a sufficient group containing a separated row. **Some slot positive at this row is zero on every mark in the group for this column.** Indeed, sum the actual marked price and wire vectors in the group, counting each marked row once. The sum satisfies the common equations and has zero gap. If every positive slot of the separated row is positive somewhere among these marks, subtract a sufficiently small positive multiple of its actual vector. The finitely many inequalities survive and the common equations still hold. The new gap is negative, a contradiction. The same argument applies to an empty sum.

There is a stronger implication. Work on the linear subspace of input and addition equations alone. At the marked sum let $I$ be all slots of zero slack. These include all common equalities. In every direction in this subspace killing the slots in $I$, small steps in **both** directions stay in the group's cone. Thus $`H_X`$ annihilates their common kernel. By finite-dimensional linear algebra, on this subspace it is a signed linear combination of the slots in $I$. In particular, on actual graph vectors this gives a global identity

```math
                 H_X w=\sum_{\alpha\in I} c_\alpha\delta_\alpha(w).             \qquad (15)
```

Both signs have zero loss on every mark of this group. There is no coefficient bound.

Consequently the [supervisor's masking result, (1)–(2)](https://github.com/amcnamara/research-complexity/blob/0ac83b1ee1fffe108fcba5d42635551cc23d53bc/programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/reports/mask-loss.md#quantifiers) obstructs even **column-specific** sufficient groups. Under that result take its masked graph starting from a supplied cover of size $s$, set $`n=4\lfloor k/4\rfloor`$, and put

```math
            l=\lceil\log_2(4(s+1))\rceil,\qquad d_0=\lfloor n/(4l)\rfloor .
```

Outside a fraction at most $`(n+1)2^{-3n/4}`$ of columns, each sufficient group has at most a fraction $`(2r+1)^2(3/4)^{d_0}`$ of that column's marks, by applying that result to (15). Every marked row admits a high choice by approach from the high interior and exact coverage. Thus $`u_X`$ of the masked graph is at least $`(4/3)^{d_0}/(2r+1)^2`$ on the good columns. With a polynomial supplied cover this is $`\exp(\Omega(n/\log n))`$ after the polynomial change with masking parameter zero. This conclusion uses the published masking claim as a premise. It concerns groups sufficient on a whole cone.

## A weaker test with a choice of prescription for each pair

For a prescription $E$ let $`\mathcal A_E`$ be the rows admitting at least one complete high choice through the row and extending $E$. The event is determined by $E$ and the graph. Ties are included. Each supporting choice must have a full-dimensional cone, even though the rows form a finite set.

For a separated pair $(B,X)$ let $`h_G(B,X)`$ be the fewest prescribed maxima in an $E$ with $`B\in\mathcal A_E`$ such that either

* $`\mathcal A_E`$ has no mark for $X$, or
* some slot is strictly positive at $`w_B`$ and zero on all $X$-marks of $`\mathcal A_E`$.

A full high choice through $`w_B`$ exists and suffices by the group argument, so $`h_G(B,X)\le g`$. The mark-free option makes it convenient to discard constant tests. It adds no power here. If every slot vanished at $`w_B`$, then in any high choice through this row all its homogeneous weak comparisons would also hold at $`-w_B`$, contradicting $`H_X w_B=t^2`$. The test requires neither a signed identity nor validity of the gap on a cone.

For a uniform separated pair put $`f_h=\Pr[h_G(B,X)\le h]`$, with $`0\le h\le g`$. Write $`a_0=\lfloor n/(8t)\rfloor`$ and $`\eta=\exp(-a_0/256+O(\log(a_0+1)))`$. Then

```math
           \tfrac34 f_h\le 2g\left(\sum_{i=0}^{h}\binom gi 2^i\right)\eta .   \qquad (16)
```

To see this, for each $E$ of size at most $h$ and each slot $`\alpha`$, take the rectangle of rows in $`\mathcal A_E`$ with that slot positive, times the columns with **no** mark among those rows. It contains no marked pair. The union contains every pair counted by $`f_h`$, even when the group, high extension and slot all vary with the pair. This uses at most the displayed number of rectangles. There is no partition requirement.

Use [SUBTRACT's first layer map](https://github.com/amcnamara/research-complexity/blob/0bc42c03e2ea1365e3260790fdeeb1fd3ab6b591/programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-subtract/layers.md#1-a-bound-in-both-directions-between-two-interior-layers) and just the binary rectangle estimate of [Braun, Fiorini, Pokutta and Steurer, v3, Lemma 4, p. 10](https://arxiv.org/pdf/1204.0957v3#page=10), with error parameter $1/4$. Replicate each coordinate of the two $`a_0`$-sets on $`4a_0-1`$ places $t$ times. Pad each side with a fixed set of size $`2r-a_0t`$, overlapping in $r-t$ places. They fit since $`2a_0t\le r`$. After a common random permutation the disjoint input law gives the separated layer and the one-intersection law gives the marked layer. Each fixed permutation pulls rectangles back to rectangles. Thus each mark-free rectangle has separated mass at most $`4\eta/3`$. Summation proves (16). The proof also works with any predetermined collection of row sets, replacing the sum in (16) by its cardinality.

If $`f_h`$ stays above a fixed positive constant and $n/t$ grows, then

```math
                  \log(2g)+h\log(2eg/h)=\Omega(n/t),                          \qquad (17)
```

where the second term is zero at $`h=0`$ and $e$ here is Euler's number. For $`h\ge1`$ use $`\sum_{i\le h}\binom gi2^i\le(2eg/h)^h`$ by weighting with $`(h/(2g))^i`$ in the binomial expansion. At $`n=4\lfloor k/4\rfloor`$ and $`t=1`$, a bound $`h=o(k/\log k)`$ on a fixed positive fraction of pairs for one minimum cover at each sufficiently large size would exclude every polynomial bound on $L(k)$. The stronger $`h=O(k^{1-\delta})`$ for fixed $`0\lt\delta\lt1`$ would give $`L(k)\ge 2^{\Omega(k^\delta)}`$. These are **conditional** implications.

## What changes under the controls

Here the price in the separation test is always the original canonical row. Different perturbations can support different high resolutions at that row. We use the following elementary fact about the finite graph. A high choice whose weak cone contains a row holds on an open set in the high interior arbitrarily close to that row. Conversely a full choice holding on such an open set has a high cone by exact coverage, as proved in [forest.md](forest.md#why-the-vector-tests-all-pass). If the open sets approach the row for this same record, closedness puts the row in its cone. In refining by additional comparisons, pass to open pieces and a constant subsequence of records, since the list is finite. A tie identical on an open piece allows either input. This treats the full-dimensional requirement even on nonsimple rows.

**Additional gates retaining the old graph.** Every old high record through the row has an extension through it by this fact. Every new high record through the row restricts to an old one, since the restricted cone contains an open set in the high interior. Thus old prescriptions define exactly the same row sets, and old slots are unchanged. Adding even exponentially many irrelevant breaks via extra gates cannot increase $`h_G`$.

**Forest change with the balanced forms.** In fact, for the same $n$ as in the change,

```math
                              h_{G'}(B,X)=h_G(B,X).                          \qquad (18)
```

At every canonical row $`c(w_B)=2r(2r-1)`$ and $`F_i(w_B)=0`$. Hence all flags are strictly positive there and throughout a neighborhood. The residual copy is locally unshifted. Its actual slacks are exactly the old ones, and its resolutions through the row are precisely the old high resolutions there.

In each other copy the coefficient of $v$ in the translation is at least $`2mA c(w_B)`$. The estimate before (7) with target $`w_B`$ applies since (3) holds for $`w_B`$ itself. Every nonzero old formal comparison has the strict sign of its reading at $v$. An identically zero comparison under those choices permits either bit on a neighborhood. In gate order, the choices giving a tie have equal linear forms there, so the tie choice cannot change a later linear form. Thus every bit other than those of the copied old maxima in the residual copy is either fixed across **all** rows or freely tied across all rows. Every extra slot is either always positive or always zero there. Conversely every old high resolution through the row extends together with any allowed extra bits by the open-piece argument. This includes the option of one shared flag.

Lifting a prescription and slot to the residual copy preserves the event and all tested slack values. For the converse, a prescription through $B$ can drop all extra bits without changing its row set. An extra positive slot can only help when there is no mark in that row set. This proves (18) in both directions. In particular, the direct forest can have arbitrarily large level in (10) while $`h_G(B,X)=0`$ on every separated pair. The original terminal for $X$ has second-slot slack equal to the gap on all canonical rows.

**Masking the physical slots.** Write $`G_{\rm mask}`$ for the [seven-comparison replacement (3)](https://github.com/amcnamara/research-complexity/blob/0ac83b1ee1fffe108fcba5d42635551cc23d53bc/programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/reports/mask-loss.md#one-change-to-each-maximum), using its stated shifts. Then

```math
                    h_{G_{\rm mask}}(B,X)\le2h_G(B,X)+1 .                    \qquad (19)
```

At one old maximum let $`d=x-y`$ be the gap, $`p(d)=\max(d,0)`$ and $`F(d,u)=\max(p(d+u),p(d-u))`$. The replacement is $`y+\min(F(d,u),F(d,v))`$. At each canonical row exactly one shift is zero, the other has magnitude $T$ and $`|d|\le T/4`$. Thus the outer minimum strictly takes the zero-shift side. This persists on a neighborhood since the nonzero shift stays nonzero and at least one shift vanishes everywhere. On the selected side the first inner maximum $p(d+0)$ has exactly the two old slot slacks. The signed-pair implementation preserves these physical slacks, with the fixed correspondence of slots at a minimum.

For an old test through $B$, prescribe the selected outer arm at $B$ for each mentioned old maximum, including the one supplying the positive slot if needed. For each of the old prescribed bits also impose its corresponding bit on the first inner maximum of the selected side. This uses at most $`2h_G(B,X)+1`$ comparisons. At $B$ any old supporting high resolution lifts with these bits. On nearby open pieces in that resolution, each selected inner comparison is the old comparison, so even a locally flat choice is available. The other new choices can be refined as above. Conversely any new supporting high resolution through another row in this event gives an old one through that row. On a neighborhood of this row read the bits of the first inner maxima on the locally selected sides of **all** blocks. They are simultaneous old comparisons on one open piece and satisfy the old prescription. Exact coverage of the old graph ensures that their old cone is high.

Thus the new event retains $B$ and is contained in the old one. On the new event the indicated inner slot has precisely the old slack. This proves (19), also when the old event has no mark. The argument uses only the displayed block and row conditions of the masking report. In particular, the large number of sufficient groups from (15) alone does not obstruct this weaker test.

## Scope and checks

Equations (16)–(19) concern support of individual physical slacks at fixed rows. They apply with shared ancestors, one final witness or simultaneous witnesses. Each physical slot contributes once to the list for a given prescription. These tests are separate from the exact subtraction and missed-wall controls in [forest.md](forest.md#exact-walls-including-the-approximation-control). They use no cost estimate on the intersection, no approximation margin and no assumption that a width bound survives arbitrary redesign. The missing step is to force a small value of $`h_G`$ on enough pairs in an economical presentation, or to show that this too can fail. Exact coverage supplies the full-level case only. No class conclusion follows.

[Groups.lean](Groups.lean) checks seven statements covering the finite support perturbation and slot consequence, the sign contradiction, the union estimate, strictness in the masking block, the inner slacks and the number of prescribed bits. All reports use only `propext`, `Classical.choice` and `Quot.sound` in the [parent environment](forest.md#verification-boundary). The full-dimensional extensions, common-kernel argument, external rectangle estimate, layer transfer, asymptotics and applications are written mathematics. The graph replay in [threshold.md](threshold.md#verification-and-replay) tests the ten distinct record pairs for each small graph. Independent review and priority are open.

For attribution, (16) applies the ordinary rectangle inequality and the earlier layer map to a family of row events with one positive slot. The [published local moments argument](https://github.com/amcnamara/research-complexity/blob/0bc42c03e2ea1365e3260790fdeeb1fd3ab6b591/programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/reports/local-choices.md) concerns a single empty price per column and a simultaneous table. Here the event may differ on each separated pair. The forest and masking comparisons measure the cost of preserving these events. In the [academic snapshots](threshold.md#comparison-with-other-width-statements) the rectangle paper's [article DOI](https://doi.org/10.1287/moor.2014.0694) and preprint identifiers match. S2AG lists 17 citing records and no references, with further incoming links from Crossref and a 2026-12-30 OpenAlex supplement. The version used above is the direct preprint statement. This comparison gives no priority verdict.

```sh
ticket=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-glue-local
node graph/github_math.cjs "$ticket/groups.md"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$ticket/Groups.lean"
)
```
