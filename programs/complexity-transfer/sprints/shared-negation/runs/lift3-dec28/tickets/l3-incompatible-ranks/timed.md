# One sufficient scalar along the entire coupled experiment

**Candidate.** Use [the fixed comparison and guards](projection.md). Keep the [two coupled sweeps](../l3-many-levels/switches.md) through `0079027df0c55f4d355b505175fe9be5f99a1d14` inside the same [pinned residual](../l3-moving-schedules/fusion.md#a-sweep-wholly-inside-the-remaining-promise) at `2139d0d6124d90480ecb0406e0071046c1f85062`. The public parts are the monitored pieces, the timing including group order, the exterior rank padding and the one pinned internal edge. The active layouts, their counts, switch permutations and steps, right sides, translations and rows are chosen **after** the circuit. There is no list of realized layouts.

Assume on each active piece the projection test (2) in the quadratic regime. Require the guards valid on the two laws and the pinned and free local answers both one at each upper, both one on each fixed deletion, and both zero on each moving deletion. This includes the [incompatible extensions](fork.md). The other pieces at all stages contain their prescribed rows with zero incidences toward the active piece.

There is a **single monotone integer** $Y$ with all its cuts produced together in $O(P^5)$ positive gates. Parity of $Y$ decides **both full closures** with no other information. On the entire timed upper trajectory and each concatenated fixed sweep its number of changes is $`O(P/\ell)`$. Inserting all fixed permutation steps at a chosen time costs zero changes there. Each moving deletion changes $Y$, each fixed deletion leaves it unchanged, and

```math
 \sum_{q\lt T}\Delta_q=T. \qquad (6)
```

This holds for every permitted selection, including the choices with the two incompatible extensions at every activated site. No averaging over a favorable order or concentration of early NOT inputs is used. On the full cube its positive chain height is **linear**. Thus (6) excludes an argument using only these coupled trajectories and their discrepancies to force large height. A proof using a separate global height hypothesis remains possible.

## A safe exterior test in each time interval

Let $c$ count how many of the $T$ initially pinned crossing incidences in the unoccupied padding groups permit a one, by OR over the corresponding ports. On the trial words $c=q$, since exactly one more incidence is released at each step. This avoids looking at any active data. Divide $`0,\ldots,T`$ into consecutive intervals of length at most $`\lfloor\delta\ell\rfloor`$ refining the partition by the piece held active, for a small fixed $\delta\gt0$. There are $`O(P/\ell+\log P)=O(P/\ell)`$ intervals. Include the final time with the last active piece. A transition between active assignments can also be isolated as a separate interval. The two parity sweeps need the same timing only at the selected times.

For each interval let $A$ be its active piece. Among the exterior vertices put into $D$ every vertex whose list can change during that interval on a single trial. Include the affected group in each partial activation or release and the padding vertices that change. This public set has size $`|D|\le\ell/4`$ for sufficiently small $\delta$ since groups have bounded order. All other exterior vertices form $F$. Along one trajectory their data are fixed during the interval. In particular across the fixed switch steps the whole exterior stays the same. No comparison of the initial rows across independent trials is required.

For each proposed count $t$ of raw ports enabled on $F$ recover both signs of all its port bits by the threshold $t$ on the other bits. At the true count, compute $e$ testing agreement on the exterior with zero boundary to $A$, using local affine hulls on $F$ and actual enabled tuples on $D$. Enumerate $`16^{|D|}\le P`$ choices on $D$, checking their presence positively. Use one linear system whose right sides take these prescribed tuples as constants. The coefficient matrix depends only on the signed lists on $F$ and the fixed graph. Pad each vertex's hull to a fixed number of equations, using a contradiction for an empty hull. Eliminate the coefficient matrix once while recording the same row operations on an identity matrix. Zero rows and this transformation test each candidate right side in $O(P^2)$ extra gates. The $O(P)$ row steps with fixed-order pivot selection have cubic cost with both signs available, as in [the affine projection construction](../l3-many-levels/fixed.md). Thus $O(P^3)$ per proposed count suffices. All numerical operations use Boolean gates. In particular this is a **positive circuit** on raw ports with its meanings conditional on the count.

Any true exterior row with this boundary implies $e=1$. When $e=1$ and the active piece has a pinned local row, the combined assignment uses a star in the affine hull at every vertex. Such a word cannot be in $V$. Indeed a two-entry table is affine in the incident bit, and the covering equations hold on those hulls. Summing them cancels both ends of every edge but the charges sum to one. This proves the acceptance guarantee even if the exterior has no raw row. All sampled exteriors do have a row.

## Phase and fallback

Use the unmodified active tests $a,b,J_f,J_0$ from (2). With $A_1=a\land e$ put

```math
 p=4(2b+A_1)+J_0+J_f,\qquad 0\le p\le14 .
```

These are constant-size positive threshold computations. At the correct exterior count, phase four implies valid guards and no free row on $A$, hence excludes $U$. Phase six implies valid guards and both $e=1$ and $J_0=1$, hence excludes $V$. On all other phases call on a common fallback. In particular no membership in the test family or either closure is a circuit input.

Take a full solution bit $f$ testing affine-hull agreement everywhere, and use all positive cuts of

```math
 G=2|x|+f .
```

At a proposed raw weight use omitted counts to get both signs of the ports and compute $f$ by the same binary elimination. Clip the test at the weight, true above and false below. This gives the odd cuts, and even cuts are ordinary counts. The total price is $O(P^4)$. This is correct on the full closures by the same covering argument. It works even if the word in the gap gets either answer.

Set $M=2(P+1)$ and $B=15M$. The integer for that count is

```math
 S=Mp+g_p,\qquad
 g_4=0,\quad g_6=1,\quad g_i=G\quad(i\notin\{4,6\}).
```

For a threshold $Mi+j$ with $`0\le j\lt M`$ use
$`[p\gt i]\lor([p\ge i]\land[g_i\ge j])`$.
At the wrong count the same gates are positive, with no validity required.

Index intervals by $i$ starting at zero and let there be $n$ of them. With the actual interval and exterior count, the desired scalar before the last guard is

```math
 Y_* = B((P+1)i+t)+S,\qquad 0\le Y_*\lt n(P+1)B . \qquad (7)
```

For each proposed $i,t$ clip its thresholds first by count and then by interval. The count clip on a candidate cut $g$ is $`[|x_F|\gt t]\lor([|x_F|\ge t]\land g)`$. The interval clip on its result $g'$ for $`[l,u]`$ is $`[c\gt u]\lor([c\ge l]\land g')`$. These give exactly the cuts of (7), including the zero cut at each digit. At a wrong interval the exterior set used there is irrelevant. Because $M,B$ are even, parity is the required answer.

Use the designated pin defining this residual as a further guard. Let $`b_*`$ report whether either endpoint permits zero on that edge. When $`b_*=0`$ use $`Y=Y_*`$. When $`b_*=1`$ use $`Y=n(P+1)B+G`$. OR the lower cuts with $`b_*`$ and AND the upper cuts with $`b_*`$. Thus all cuts are positive and parity still works. This branch simply sends inputs outside the tested pin to the general decision.

## Costs and the two different height questions

There are $`O(P^2/\ell)`$ interval and count pairs. Pay once for the active tests per piece, once for the global fallback, at most cubic per pair for the exterior including omitted counts, and linear per pair to route the cuts. The full joint monotone price is $`O(P^5/\ell+P^4)`$ within $P^8$ and $P^9$ eventually. The integer range has length $`O(P^3/\ell)`$. For an explicit decoder, use balanced search on even cuts with one shared NOT per depth and select the corresponding odd cut at the leaf. This costs $`3\ell-L+O(1)`$ NOTs at most and $`O(P^3/\ell)`$ gates by ordinary flag routing. It fits the physical cap, with a larger NOT budget than the target. In particular no saving is inferred from the cost of reading a single integer.

On every sampled upper, $`b_*=0`$, $e=1$ and $p=6$. Inside a time interval $t$ is constant since it counts only ports of $F$. Both parts of $S$ are constant, independently of the actual switches. In the fixed experiment each chosen sweep is confined to one such interval, with $p=6$ throughout. At the other selected times of that parity the parent coupling gives the correct exterior row law. Successive chosen sweeps use different pieces and hence different intervals. This proves the asserted change bounds, including when taking the entire fixed switch permutation. If the concatenation interpolates additional raw points, the assertion counts the specified trajectories. Arbitrary insertions between different plateaus need not have small height. On a moving deletion $p=4$ with all higher digits unchanged. This gives (6) even conditionally on all the schedule data. The same observer works on all words, including outside the sweeps.

Globally the $`b_*=1`$ branch contains a row and allows all remaining ports to be added. Each addition changes $G$. Thus height on positives is $`\Theta(P)`$. Moreover its actual seven-rank loss is zero. Use the [fixed grid](../l3-many-levels/paths.md#fixed-comparison). Fix one crossing edge to agree at both ends for the positive and to disagree for the negative. Free all internal addresses, including the pin, and release the other crossing incidences one by one. The usual slope on the conflicting edge gives the negative by offset adjustment. At each rank through $D_{\rm cross}-2$ the raw weights match, with $D_{\rm cross}$ the number of crossing incidences. They strictly increase from rank to rank. In branch $`b_*=1`$ the negative code at a rank comes just before the positive and exceeds the positive at the preceding rank. Selecting a rank in each selector bin yields all the charges, so $F=F_0$ even with the exact rank also supplied. This uses ordered cells, without a claim that opposite labels share a cell of a sufficient observation.

[Timed.lean](Timed.lean) checks the two phase implications, mixed-radix cut, parity and single-step charge. [timed.py](timed.py) checks all 4,096 words and 24,576 increasing edges of a two-component model, 64 paired trials, 32 flat intervals and 5,841 digit cuts. Its clocks are padding bits and its rigid components are single-bit equality constraints. The original graph, timing, prices and height interpretations are hand calculations.
