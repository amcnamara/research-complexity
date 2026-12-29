# Short descriptions even after many adaptive reads

The word game in [gaps.md](gaps.md) preserves the right range of signed counts. A long list of replies could still require a large circuit. Here the adversary ensures a short **completing word** at the same game value. There is no computation bound on either player in the word game.

Take $`H=9L`$, $`W=H/2`$, $L$ divisible by eight, $`L\ge128n`$, and $`n\ge1`$. Suppose the reader can leave as few as $U$ interior labels unread. Fix

```math
1\le b\le\min(2n-1,C(U)),\qquad
A_0=\lceil b/2\rceil,\quad B_0=\lfloor b/2\rfloor.
```

**Claim.** There is a reply strategy maintaining the following at every prefix of the reads. For **each** integer $`-B_0\le D\le A_0`$ some compatible lift $z$ ends at $`-3D`$, stays within $`|z|\le W-13n`$ and has only $`O(n+\log H)`$ runs of constant increments. The same replies work for all these choices. In particular the representation cost need not grow with the number of reads.

Use the notation of the [gap calculation](gaps.md#gap-arithmetic). Each gap of length $s$ and costs $p,q$ has width $w$. Its possible raw sums are

```math
-s+p+3a=s-q-3(w-a),\qquad 0\le a\le w. \qquad (1)
```

At a split let $`\delta`$ be the loss, zero or one. The child widths add to $`w-\delta`$. If the loss is one, charging $p$ decreases $A$ by one, and charging $q$ decreases $B$ by one. Both choices are possible. Think of $A,B$ as capacities, with lower limits $`A_0,B_0`$.

## A short initial stage measured in losses

Use the alternating rule by height half from [the height proof](gaps.md#keeping-room-on-both-sides-of-the-seam) for the first $`J=128n`$ losses only. During this stage $`A,B\ge3L-J\ge n`$. Once the stage finishes, the same proof puts at least $`J/4`$ units of each cost in one half. The resulting height bound on **every** subsequent completion of interest is $`W-J/8+3n=W-13n`$.

If the transcript ends earlier, the short-variation completion there has height at most $`3J+3n\le W-13n`$ and at most $`6J+3n`$ nonzero steps. This already gives the required number of runs. If it lasts through $J$ losses the sum of the costs across the current gaps is exactly $`3J`$. There may be many gaps of cost zero.

## Allocating the remaining width

Assign two nonnegative integer quotas to each gap, adding to $w$, with column totals $A,B$. The first quota is the $a$ in (1), so the assigned sums together give zero. A gap with all width in the first quota has sum $`s-q`$, close to all positive steps. Call its preferred sign positive. A gap with all width in the second quota has sum $`-s+p`$ and prefers negative steps. Call these gaps pure and assign a width-zero gap either preference. A gap with two positive quotas is mixed.

Fill the first quota from left to right in the height ordering of gaps until its total reaches $A$. This creates two consecutive pure groups with at most one mixed gap between them. The sum of the defects of pure groups, measured as $q$ on a positive gap and $p$ on a negative one, is at most $`3J`$. For as long as both global capacities are above their lower limits, use the following rules.

1. Split a pure gap by charging $p$ for the positive preference and $q$ for the negative preference if a loss occurs. Both children inherit the same preference. The sum of their defects is unchanged, because the opposite cost is unchanged. The two quota totals track the global capacities.
2. For the mixed gap use phases. At the start of a phase let $M$ be its width. Prefer its larger quota $F$, breaking a tie either way. Thus $`M/2\le F\lt M`$. Follow just the mixed descendant, ignoring any intervening splits in pure groups. During this phase charge losses on the mixed descendant to the preferred quota.

Here are the full mixed-gap instructions. Suppose the width spent in the phase so far is $s'$ and the child widths are $`x\le y`$. Before the split the quotas in preference order are $`F-s',M-F`$ and $`s'+x+y+\delta=M`$. The preferred quota is still positive.

* If $`x+\delta\le F-s'`$, give the smaller child only preferred width. Give the larger child the remaining quotas $`F-s'-\delta-x,M-F`$. Increase the spent width by $`x+\delta`$. Continue on the larger child if it is mixed, starting a new phase when its width is at most $`M/2`$.
* Otherwise $`0\le F-s'-\delta\lt x`$. Give the smaller child only opposite width. Put all remaining preferred width in the larger child and fill it with opposite width. This is feasible and $`y\le M-F\le M/2`$, since $`x+\delta\gt F-s'`$. End the phase and start another if a mixed gap remains.

If a child is left with only opposite width, mark it pure with that preference. A phase with no remaining mixed gap ends the mixed process. There are at most $`1+\lfloor\log_2 H\rfloor`$ phases. This also covers the case of many zero-loss splits.

To count consecutive pure groups, in one phase all the smaller children given the preferred sign are removed from one end or the other of a single shrinking interval. They make at most two groups. Their combined defect is at most two, since on this chain the opposite cost is conserved and the original mixed gap had opposite cost at most two. Subsequent splits of these groups preserve their defects. The terminating split adds at most two further pure groups of opposite preference. Each has defect at most two. In total at most four groups and six units of defect are added per phase. These bounds also apply if the transcript ends inside a phase.

## Stopping at a reserve

At the first equality $`A=A_0`$ or $`B=B_0`$, freeze the current list of gaps and their quotas. The reader continues to choose sites. Charge all further losses to the **other** capacity. If both equalities hold, further losses are impossible. Indeed after every permitted read the sum of maximal widths is at least $`C(U)\ge b=A_0+B_0`$. Maximality and the lower limits persist, so all target integers are still feasible.

We next show that the number of runs stays small, including after the freeze.

* **Before a freeze**, change the first quotas in one direction by $`|D|`$ units in total, reducing their sum to $`A-D`$. This is possible by the two capacity bounds. In each pure group the total extra defect is at most three times the absolute changes there by (1). In the one mixed gap, if present, take steps of the required sign and then zeros. That gap adds at most two runs.
* **After a freeze at $`A_0`$**, use any final completion at the desired winding. Its sums on the **frozen** gaps give new first quotas by (1). These sum to $`A_0-D\le b`$. The old first quotas sum to $`A_0`$. The sum of absolute changes is therefore at most $`2b`$. Apply the same defect bound to the frozen pure groups. Even the frozen mixed gap is now within $`2+3b`$ of the all-negative sum since its new first quota is at most $b$. This conclusion holds regardless of how many times that gap was subdivided. A freeze at $`B_0`$ uses the second quotas, whose new sum is $`B_0+D\le b`$, and compares the mixed gap to the all-positive sum.

For a positive group, the defect of the chosen word is the sum of one minus each step. The analogous negative defect uses one plus each step. Every step different from the preferred sign costs at least one, so the number of runs in that group is at most one plus twice its defect. There are $`O(1+\log H)`$ groups and a total defect of $`O(n+\log H)`$. This proves the claim. In particular a reader that concentrates all its late probes on one sign cannot force an exponentially long list of exceptional positions.

[Compact.lean](Compact.lean) checks the split and halving arithmetic, reserve bounds, gap defect inequality and variation bound on runs. [compact.py](compact.py) implements the reply rule and constructs completions given transcripts. The grouping argument above is a hand proof.
