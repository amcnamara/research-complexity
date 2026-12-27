# Upper crossing estimates for critical oriented sites

We need two finite-size estimates to bound the cost of searching an XOR component at the critical probability. This note gives the site versions used here. The argument adapts the topmost-path conditioning, reflection and finite-size arguments of [Duminil-Copin, Tassion and Teixeira, sections 2 and 3](https://www.ihes.fr/~duminil/publi/2016oriented.pdf#page=7) for **bond** percolation. We only need the upper half of their box-crossing conclusion and growth over widely separated scales. The conditioning below specifies the endpoint convention for independent **sites**.

## Statement

On the centered lattice # Upper crossing estimates for critical oriented sites

We need two finite-size estimates to bound the cost of searching an XOR component at the critical probability. This note gives the site versions used here. The argument adapts the topmost-path conditioning, reflection and finite-size arguments of [Duminil-Copin, Tassion and Teixeira, sections 2 and 3](https://www.ihes.fr/~duminil/publi/2016oriented.pdf#page=7) for **bond** percolation. We only need the upper half of their box-crossing conclusion and growth over widely separated scales. The conditioning below specifies the endpoint convention for independent **sites**.

## Statement

On the centered lattice x\equiv t\pmod 2`$ with steps # Upper crossing estimates for critical oriented sites

We need two finite-size estimates to bound the cost of searching an XOR component at the critical probability. This note gives the site versions used here. The argument adapts the topmost-path conditioning, reflection and finite-size arguments of [Duminil-Copin, Tassion and Teixeira, sections 2 and 3](https://www.ihes.fr/~duminil/publi/2016oriented.pdf#page=7) for **bond** percolation. We only need the upper half of their box-crossing conclusion and growth over widely separated scales. The conditioning below specifies the endpoint convention for independent **sites**.

## Statement

On the centered lattice $``x\equiv t\pmod 2`$ with steps (\pm1,1)`$, independently open vertices at the [site critical probability](blocks.md#percolation-inputs-and-small-probabilities) $`p_c`$. All vertices of an open path, including both endpoints, must be open. In $`[0,w]\times[0,h]`$ let $`V(w,h)`$ be the probability of a directed bottom-to-top crossing and $`H(w,h)`$ that of a directed left-to-right crossing. A path stays in the box. Its endpoints on the named sides are free. The coordinates used for translation below are even integers.

**Claim.** There are absolute $`\delta>0`$ and $D$ such that for each sufficiently large multiple $h$ of 24 a positive multiple $`W(h)`$ of 200 satisfies

```math
V(W(h),h)\le 1-\delta,\qquad H(9W(h)/10,h)\le1-\delta. \qquad (1)
```

For **any** choices satisfying (1), $`h'\ge D h`$ implies $`W(h')>4W(h)`$. Here $D$ may depend on the chosen $`\delta`$. Existence and growth are proved separately.

We say an event is high along a sequence if its probability tends to one. For a bounded number of increasing events, if their union is high then their maximum probability tends to one. Indeed the joint failure probability is at least the product of failure probabilities by positive association. For independent bits, condition on one bit, use induction on the others and note that the two conditional means are monotone in the same direction. This proves association for two increasing or two decreasing events and hence for finite intersections. One can pass to a subsequence so a particular event is high.

## Widening a crossing

Let $`k,\ell`$ be multiples of four, $b$ even with $`3k/4\le b\le k`$. Along any sequence, high $`V(k,\ell)`$ and $`H(b,\ell/2)`$ imply high $`H(k,\ell)`$.

Use $`B=[-k/2,k/2]\times[0,\ell]`$. In $`[0,b]\times[\ell/2,\ell]`$ choose a horizontal open crossing $`\gamma`$ with the latest start on the left and then lexicographically smallest successive positions. Stop at the first hit of $b$. Fix a possible $`\gamma`$, with time span $`[a,d]`$. The event of choosing it depends only on sites of this latter box

* at $`a\le t\le d`$ with $`x\le\gamma(t)`$, and
* at $`t>d`$.

Indeed, check that $`\gamma`$ is open. A better crossing starting after $d$ is visible. A later start during $`[a,d]`$ is at or left of $`\gamma`$ there. A crossing with the same start that improves the order is strictly left at its first difference. From that comparison point until the first meeting it stays strictly left, since equal parity and unit steps forbid switching order without equality. A meeting lets us use the suffix of $`\gamma`$, keeping the improvement. Without a meeting the alternative is visible throughout, since it cannot reach $b$ from the left before $`\gamma`$ ends. Thus existence of a better open crossing can be checked using only the listed sites.

For fixed $`\gamma`$ consider paths inside $B$ from time zero up to a first hit of $`x=\gamma(t)`$ or $`x=-\gamma(t)`$ in $`[a,d]`$. At all earlier times $`s\ge a`$ require $`|x(s)|>\gamma(s)`$. Require openness **only before** the terminal vertex. The two hit events are increasing and have equal unconditional probability by reflection, counting a hit of both for both. Every vertical open crossing of $B$ hits one, since $`\gamma(a)=0`$ and $`\gamma(d)>k/2`$, with first equality forced by parity. Consequently either particular hit has probability at least $`1-\sqrt{1-V(k,\ell)}`$ by association of the two failures.

The test for a hit of $`\gamma`$ uses no sites of the selection event. The ignored terminal vertex is open upon selection. Summing over disjoint selections and appending the chosen suffix gives with high probability a path $P$ from the bottom of $B$ to $`x=b`$, still inside $B$ through time $`\ell/2`$. Also with high probability there is an early horizontal crossing from $`k/2-b`$ to $`k/2`$ in the first time half. If the two meet, splice the early crossing into $P$. If disjoint, $P$ is strictly left of the early crossing when the latter ends and hence when it starts. Either way a path goes from $`k/2-b`$ to $b$. Trimming at the last visit to the first side before hitting the second gives width $`2b-k/2\ge k`$, so also a crossing of width $k$. This proves the implication.

## Stacking returns

Write $`E(w,r)`$ for existence inside $`[0,w]\times[0,3r]`$ of an open path starting at $`x=0`$ at a time in $`[0,r]`$ and ending either at $`x=w`$ in $`[2r,3r]`$ or at time $`3r`$. Take $`w,r`$ even. If $`E(w,r)`$ is high then $`V(w,Cr)`$ is high for any fixed positive integer $C$.

Indeed reflect time about $`3r/2`$ and reverse the path. The reflected event has the same probability. Whenever both paths exist they meet. At the start of their time overlap the first is weakly to the left, since either it starts there or the reflected path starts on the right. At the end the order reverses. Splicing gives an open return from the left side in $`[0,r]`$ to the left side in $`[2r,3r]`$. Stack a fixed number of these returns shifted successively by $r$. The path built so far meets the next return since the latter starts on the left no later than the current end and ends weakly later, with the current end on the left. This builds a vertical span covering $`[r,(C+1)r]`$ with high probability.

## Existence of the width

If (1) fails, take $`h=12r\to\infty`$ with $r$ even, and $`\epsilon\downarrow0`$ so that at every positive multiple $W$ of 200 at least one of the two probabilities exceeds $`1-\epsilon`$. Use the smallest such $W$ with $`V(W,h)>1-\epsilon`$, which exists by independent translated trials at fixed height. For fixed width an all-closed time slice occurs with probability tending to one somewhere as height increases. Hence $`W\to\infty`$. By minimality $`H(9(W-200)/10,h)`$ is high. Thus $`H(b,h)`$ is high with $`b=21W/25`$, an even integer, by trimming the crossing.

Pass to a subsequence on which either $`H(b,2r)`$ is high or it stays bounded away from one.

1. In the first case use $`V(W,4r)`$, high by restriction, and widening to get high $`H(W,4r)`$. With $`V(W,12r)`$ this gives $`E(W,4r)`$ with high probability by meeting the vertical crossing in the initial third and following it to the top.
2. In the second case divide possible starts of the crossing for $`H(b,12r)`$ into twelve intervals of length $r$. Crossing with a start in the **first** interval is high, since its probability dominates each of the others by translation and we have association. Such a path ends by $`2r`$, or reaches the right side between $`2r`$ and $`3r`$, or runs through time $`3r`$. Thus the union of the crossing for $`H(b,2r)`$ and $`E(b,r)`$ is high. By association and the fixed deficit of the former, $`E(b,r)`$ is high.

Stacking now gives high $`V(W,Ch)`$ for each fixed integer $C$ in both cases. Widen $`H(b,h)`$ to $`H(W,2h)`$, then repeatedly to width $`6/5`$ times the previous width rounded down to a multiple of four, doubling the height each time. At every step the required vertical probability is high already by inclusion of a strip of width $W$. In ten steps total the width exceeds $`4W`$ for large $W$. Hence for $`L=1024h`$ both $`H(4W,L)`$ and $`V(W,2L)`$ are high.

These two high probabilities contradict critical extinction. For coarse vertices $`(i,j)`$ with children $`(i,j+1),(i+1,j+1)`$ put $`x=(2i-j)W`$. Require the following events for goodness.

* A vertical crossing of $`[x,x+W]\times[jL,(j+2)L]`$.
* Both horizontal directions of crossing of $`[x-W,x+2W]\times[(j+1)L,(j+2)L]`$.

Every event is high by translation, trimming and reflection. A good parent can transfer from its vertical crossing to either good child's vertical crossing in the overlap, by splicing along the horizontal crossing in that direction. It meets the parent's crossing before or at its meeting with the child's since their strips are ordered. At successive levels the overlap intervals are ordered too. Thus arbitrarily long good paths from one coarse root give arbitrarily long open site paths starting in the same finite initial segment.

Color $`(i,j)`$ by both indices modulo four. Events of one color are independent by disjoint boxes. Once individual failure is at most $`q^{16}`$, for $`q=2^{-16}`$, any prescribed set $A$ is all bad with probability at most $`q^{|A|}`$ by its largest color class. The [single-seed contour estimate](holes.md#two-boundary-estimates) bounds the failure probability to **any** height by

```math
q+\sum_{a\ge4} (3q^{1/4})^a<1.
```

Taking decreasing events gives positive survival from a finite initial segment, impossible at $`p_c`$. This proves (1).

## Growth across scales

First note a covering consequence of (1). Write $`W=W(h)`$ and $`d=W/20`$. A vertical path of height $h$ inside any interval of width $`aW`$ at an even starting time witnesses one of at most $`C(a+1)`$ events from (1), including translates and horizontal reflections. If its horizontal range has length at most $`19d`$, round the minimum position down to a multiple of $d$ and take a vertical box of width $W$. Otherwise round the minimum up to a multiple of $d$ and use a horizontal crossing of width $`18d`$ in whichever direction the two positions occur along the path. Trim to keep this subpath between the chosen sides. All grid translations preserve parity. In particular by association a vertical crossing of the original strip has probability at most $`1-\delta^{C(a+1)}`$.

Suppose $`W'=W(h')\le4W`$ while $`h'/h`$ is arbitrarily large. Fix a large multiple $M$ of four and write $`L=MW'`$. A horizontal crossing of width $L$ in time $`2h'`$ forces a crossing of the first half-width in the first $`h'`$ units or the second half-width in the last $`h'`$ units. Use its position at $`h'`$ if the path covers that time. Either half-width requires crossings of at least $`M/4`$ disjoint strips of width $`9W'/10`$ spaced $`W'`$ apart. Hence

```math
H(L,2h')\le2(1-\delta)^{M/4}.
```

Also $`V(3L,h')`$ is small for large $`h'/h`$ at fixed $M$. Indeed $`3L\le12MW`$ and one may test consecutive strips of height $h$, skipping every other strip to separate their endpoints. The preceding covering bound gives a fixed deficit in each. We can therefore make both probabilities arbitrarily small, in this order.

To see why this is impossible, tile the plane by closed boxes of width $L$ and height $`h'`$, indexed by their two integer grid coordinates. An infinite forward open path visiting a box must either cross the neighboring width on one side horizontally within that time row and the next, or cross the triple width vertically in the next time row. Indeed follow the path to the first outer side reached, or to the end of the next time row. The union of the three possible events has probability at most $`2H(L,2h')+V(3L,h')`$. It is a finite event, so a sufficiently small bound, say below $`16^{-16}`$, persists at some $`p>p_c`$ by continuity.

At this $p$ these events are independent within colors given by both grid indices modulo four. Any chain of $s$ distinct adjacent boxes therefore has probability at most $`16^{-s}`$ of satisfying all the events. An infinite path visits an infinite connected set of boxes, giving arbitrarily long simple chains from a starting box with at most eight choices per step including diagonals. The union bound excludes this at every fixed start, contradicting positive survival. This proves the claimed growth.

## Coverage

[Lean](Boxes.lean) checks the first meeting with order preserved before it, the reflected first-hit assertion and the widening arithmetic. [Finite checks](boxes.py) cover 123 horizontal paths, 7,503 pairs in preference order including 3,009 needing visible replacements, 328,329 reflected pairs, 66,564 pairs of consecutive returns and 546,000 horizontal ranges. The conditioning, probability estimates and passage to infinite survival are hand arguments. Critical extinction and the definition of the transition are the [external inputs](blocks.md#percolation-inputs-and-small-probabilities). Neither a critical exponent nor a lower bound for crossing probabilities is used.
