# The last degree drops are exact even with entire rows

Use [the square and costs](pairs.md#model-and-upper-bound). Strengthen a read further. Let it reveal **all labels at one height**, including the seam, for the same price. The adversary here works for this stronger model, hence also for arbitrary single-vertex reads.

Write $`f=2n-1-t`$, $`U=\max(0,H-1-r)`$, $`m=\lfloor f/2\rfloor`$ and $`C(U)=\lceil 2U/3\rceil`$. In either model,

```math
\boxed{\min\{\max(0,m-1),C(U)\}\le d\le\min\{f,C(U)\}.}
```

In particular the answer is **exactly** $`C(U)`$ whenever $`C(U)\le m-1`$. This captures the entire final descent through an interval of length proportional to $f$ for growing $f$. Throughout the rest of the range with $`f\ge4`$ the bounds differ by at most a factor of five. For fixed small $f$ the stronger row model can be easier. For example with a single full face, the horizontal cut sum reveals whether it lies below the cut. Bisection and then two adjacent rows identify it.

We prove the lower bound for $`m\ge2`$, $`U\ge1`$. The upper bound is [seam interpolation](pairs.md#model-and-upper-bound). The earlier [period-four construction](pairs.md) gives only one switch per two-site block. To attain the rounded two-thirds value, one must sometimes use two adjacent switches independently.

## A reference grid

Use the fixed left exterior face and $`\lfloor t/2\rfloor`$ left neutral pairs of [the paired construction](pairs.md#a-fixed-exterior-with-local-switches). Supply any fixed $t$ of them. The remaining capacity is $m$ positive-negative pairs.

The new background has a reference lift $z$ on the seam. Its endpoints are zero, its steps are in $`\{-1,0,1\}`$ and $`|z|\le W-6`$. At column $x$ and height $y$ clamp $`z(y)`$ to the interval $`[-h,h]`$ with $`h=\max(0,W-5-|x-W|)`$. Use the lift plus two modulo three. Overlay the prescribed exterior and the fixed column-three pulses, which lie in the blank region. The clamp is one-Lipschitz on each grid edge, including diagonals. Thus the reference contributes no further full triangles. The seam has an identical neighbour column on each side. Importantly, one assigned integer $`z(y)`$ specifies the entire reference row.

We assign those integers **online**. After the reads, some unqueried seam sites may be changed. We also allow at most one permanent seam change declared on the first read at its height. The reference lift remains unchanged at every measured site.

## Gaps with integer endpoints

For consecutive observed heights, include zero and $H$ as observed from the start. Let $s$ be the number of steps in a gap and $D_0$ its assigned increment, the difference of its integer endpoint values. Use the [maximal gap calculation at 9c794f62e](https://github.com/amcnamara/research-complexity/blob/9c794f62e87c224f76a579eaafe4f90e56bc46b4/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-seam-samples/gaps.md#gap-arithmetic) with least nonnegative residues

```math
p=(s+D_0)\bmod3,\quad q=(s-D_0)\bmod3,\quad
a=\frac{D_0+s-p}{3},\quad b=\frac{s-q-D_0}{3}.
```

Require $`|D_0|\le s`$ and $`p+q\le2`$. Thus $a,b$ are nonnegative integers with

```math
a+b=w=\lfloor 2s/3\rfloor,\qquad
D_0=-s+p+3a=s-q-3b.
```

The numbers $a,b$ will become counts of positive and negative switches. On splitting a gap, the [residue reply table](https://github.com/amcnamara/research-complexity/blob/9c794f62e87c224f76a579eaafe4f90e56bc46b4/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-seam-samples/gaps.md#a-reply-to-every-split) preserves maximality. The child widths add to $`w-\delta`$ for $`\delta\in\{0,1\}`$. At a loss either cost $p$ or $q$ can be increased by three in total, leaving the other unchanged. Otherwise both totals stay the same.

Charge a loss only to a nonzero quota, reducing $a$ by one if the cost $p$ increases or $b$ by one for $q$. Distribute the remaining quotas between the children to fill their widths. This is always possible by filling one quota first. The displayed formula gives the two child increments. They lie in range and sum to $D_0$, hence specify the new integer at the measured row consistently. This establishes the online rule even if complete rows are returned.

### Keeping the lift inside the square

The following short initialization ensures room for the clamp. Track a central gap initially equal to the whole seam. When it is split, retain the longer child, breaking ties arbitrarily. Let $l,r'$ be the lengths already removed from its two ends and $`T=l+r'`$. Stop this initialization as soon as $`T\ge36`$. Queries in already removed intervals use any legal integer split above.

On a central split give the shorter child, of length $s$, an increment of absolute value at most one. Indeed use a maximal residue reply and its shortest integer representative on the short child. Choose zero when $`s=1`$ and $`T\equiv1\bmod3`$. In that case the parent length is two modulo three, and both child lengths are one modulo three. Copying the near endpoint is permitted. The other child is at least $`W-18`$ steps long and easily accommodates the residual increment. Its two endpoint heights have magnitude at most 36 because each advance changes one endpoint by at most one. Both child quotas are therefore legal and add up by the same cost calculation.

The two endpoint magnitudes have sum at most $`T-\lfloor(T+1)/3\rfloor`$. In an advance of length $s$ their sum grows by at most one, and by zero in the exceptional single step just specified. The increase in $`\lfloor(T+1)/3\rfloor`$ is at most $`s-1`$ except in that single step. [Rows.lean](Rows.lean) checks this inequality. At the stopping time the slack is at least twelve. Any unit-step completion in the retained gap now has absolute value at most $`W-6`$, by adding the distance bounds from its two ends and dividing by two. Each removed side has length at most $`W+18`$ since the last removal took at most half the then remaining length. Its outer endpoint is zero and the other has magnitude at most 36, giving the same bound there.

There have been at most 36 distinct new measured sites by this time. Before the last advance they could lie only in the removed parts of total length below 36. If reading stops before initialization ends, the retained gap has both endpoints within 36 of zero. Use the alternating triple order described below in that gap. Its height stays within 45 of zero. On the removed parts the endpoint bounds already suffice.

### A direction that changes the decision

Write $A$ for the sum of the first quotas, initially $`H/3`$. It cannot reach one during initialization. At any point before $`A=1`$ use legal splits as above, with the size refinement below. Once $`A=1`$, charge a loss to the second quota of the split gap whenever possible. If a loss has to consume the last positive unit, the gap must have $`a=1,b=0`$, hence length two. Its unique internal site is now being read for the first time. Commit its **positive switch** as part of that row's reply. Keep the two neighbouring columns at the reference values. Repeat the modified reply on any later request for this row. In every other case reply from the reference row.

For this last switch $`D_0`$ is one or two. For increment two the middle height is forced. Change its colour to the starting colour. For increment one the middle height equals an endpoint. Change its colour to the third colour. These create precisely the desired pair by the two-step calculation below, reflecting the choice of equal endpoint when necessary. The permanent switch is confined to this now completed gap. Thereafter $`A=0`$ and only negative switches remain.

## Realizing the full gap width by literals

Split each final gap into $`\lfloor s/3\rfloor`$ triples of steps and a remainder of length zero, one or two. Within each piece normalize the starting colour to zero by cyclic translation. All columns adjacent to the seam retain the reference word. A switch changes only a seam site.

| Reference steps | Reference colours | Effects on the right signed count |
|---|---|---|
| $`(+1,+1,+1)`$ | $`0,1,2,0`$ | $`+1,+1`$ |
| $`(-1,-1,-1)`$ | $`0,2,1,0`$ | $`-1,-1`$ |
| $`(+1,0,-1)`$ | $`0,1,1,0`$ | $`+1,-1`$ |

In each triple independently toggle either inside colour between one and two. The middle edge sees only these two colours, even with both toggles. The bottom edge contributes the first pair on the upper triangles of the two adjacent cells when its switch is on. The top edge contributes the second pair on the lower triangles when its switch is on. The left sign is always the opposite of the listed right sign. See [the local calculation](Rows.lean). Thus even a pair of adjacent switches gives only literal indicators.

A one-step remainder takes the unique step with the prescribed residue and has no switch. A two-step remainder has distinct end colours. The two possible increments are either one and minus two or two and minus one. Choose the one with the required sign. For magnitude two take equal steps and switch the middle colour to the start colour. For magnitude one put the stationary step first and switch the middle colour to the third colour. Either toggle replaces the sum by the alternative. There is a single pair of the chosen sign on the right, supported on the second edge. Putting the stationary step last instead moves that pair to the first edge. These are also the two-step cases used at the permanent change.

To see that this fits **every** assigned increment, allocate $a$ positive units and $b$ negative units to the $w$ available positions. Fill the triple positions with positive units first, leaving at most one mixed triple. The remainder gets the outstanding unit if its length is two. The triples alone contribute minus three per triple plus three per positive unit. The remainder contributes its minimum legal increment plus three per positive unit in it. This is $`-s+p+3a=D_0`$. All joins use unswitched ends. The equalities of the face indicator vector hold for every choice of switches, independently of the other gaps.

If initialization never finished, place as many opposite pure triples in alternating pairs as possible in the retained gap. Those pairs return to the same height every six steps. The leftover pure triples move monotonically, with at most one mixed triple and at most two further steps to accommodate. The endpoint magnitudes are at most 36, so 45 is ample.

## Threshold and size

The sum of the final maximal widths is at least $`C(U)`$ by subadditivity of the ceiling, since at least $U$ interior heights are still fresh. Choose $`d_0=\min(m-1,C(U))`$ switches, including a positive one if $`A\gt0`$. If $`A=0`$ the permanent switch gives initial right sum one and all chosen switches are negative. These are precisely the two cases of [the nonconstant threshold argument](pairs.md#one-transcript-including-the-biased-case). The cap permits all choices since $`d_0+1\le m`$. The pullback keeps literal indicators and the full threshold coefficient is nonzero, proving the lower bound.

Here are the details needed to keep the circuit short for arbitrarily many probes. Once initialization ends start the [compact splitting procedure](https://github.com/amcnamara/research-complexity/blob/9c794f62e87c224f76a579eaafe4f90e56bc46b4/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-seam-samples/compact.md#allocating-the-remaining-width) **separately on each of the at most 37 current gaps**, with its actual two quotas already prescribed. Use only its phase allocation rule until $`A=1`$. There is no global reallocation of any measured integer.

* In a pure gap one quota is zero. Keep the preference in both children, charging only the other, nonzero quota on a loss. For a positive preference the total defect $q$ stays fixed, for negative it is $p$ that stays fixed.
* In a mixed gap start a phase preferring the larger quota. In that phase charge it on losses. Give the smaller child only that preference when it fits after the loss. Otherwise give that child only the opposite preference and end the phase. Follow the larger child if mixed, starting a new phase whenever its width is at most half the phase's original width. The [halving argument and allocation check](https://github.com/amcnamara/research-complexity/blob/9c794f62e87c224f76a579eaafe4f90e56bc46b4/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-seam-samples/Compact.lean) apply unchanged. Each phase leaves at most two runs of preferred groups with total defect at most two and at most two opposite groups of defect at most two each. The preferred pieces come off the two ends of a single shrinking interval and their opposite cost is conserved. Thus the number of groups and their total defect are $`O(\log H)`$.
* If $`A=1`$ is reached, keep this partition for counting runs. Every pure group keeps its integer increment over the whole group regardless of future reads. In particular its defect stays fixed. Each then mixed gap has first quota at most one. Its fixed increment is within five of the all-negative sum since $`p+3a\le5`$. Even arbitrarily many later splits add only constantly many exceptions per such gap.

For a pure group every step that differs from its preferred sign uses at least one unit of defect. Any remaining mixed gap at the end can simply group its pure triples by sign and then append the mixed triple and remainder. The early-stop periodic case also has a short description. Thus the reference lift has $`O(1+\log H)`$ constant-slope runs, allowing also one period-six part. With $`P=\lceil\log_2(H+1)\rceil`$ and $`O(n)`$ switch or fixed pair records, this costs

```math
O((n+P)P)\ \text{bounded fan-in gates},\qquad
O((n+P)P\log((n+P)P+1))\ \text{printed bits}.
```

One interval comparison, height evaluation and selection costs $`O(P)`$ per run. The clamp, reduction modulo three or six, and exceptional sites use the same arithmetic as [the earlier strip circuits](https://github.com/amcnamara/research-complexity/blob/9c794f62e87c224f76a579eaafe4f90e56bc46b4/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-seam-samples/proof.md#printed-scales). The list and dimensions add $`O((t+1)P)`$ bits. The read budget charges one actual vertex at a time in the original question. Giving away entire rows in this lower bound costs no extra description of the instances and imposes a stronger restriction on the adversary.

[Grid replay](rows.py) · [Local arithmetic and sign checks](Rows.lean)
