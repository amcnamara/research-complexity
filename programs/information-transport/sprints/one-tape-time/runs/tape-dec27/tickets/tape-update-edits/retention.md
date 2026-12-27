# How many changes can disappear by the next cut?

The number of distinct changed cells and the number still different at a later cut obey a joint bound. The locations of a few surviving marks can encode a long word. Placing them on this machine requires many **other** sites to have changed, even if time is free.

Use the [fixed deterministic control, one prepared tape and one-way input](edits.md#statement). Between two pre-read cuts let

* $h$ be the number of new input bits,
* $T$ be the number of unit work-head moves,
* $E$ be the number of distinct cells changed at least once, and
* $J$ be the number of cells whose symbols actually differ between the cuts.

Always $`J\le E\le T+1`$. No restriction on the preparation, stationary steps or later work is added. All logarithms are binary.

**Candidate tradeoff.** On the [packed MCSP law](packed.md#exact-claim) the following holds on one run simultaneously for all the designated data intervals, with the same quantifiers and exceptional orders as in that theorem. For some fixed $`\beta_M\gt0`$,

```math
J+1\ \ge\ \frac{\beta_M h}{\log(2+E/h)},\qquad
E\ \ge\ h\left(2^{\beta_M h/(J+1)}-2\right).
\qquad (1)
```

In particular, $`E=O(h)`$ forces $`J=\Omega_M(h)`$ for large $h$ with the implicit constant also depending on the edit budget coefficient. Leaving $`J=o(h)`$ requires superlinear distinct changes. Leaving only the head and state, $`J=0`$, requires exponentially many changed sites. These are statements about the configuration at the second cut. A machine may erase everything later.

For the first whole data block $`h=m=\Theta(S\log S)`$, put a budget $e$ on distinct changes and $t$ on moves **through halt on the samples**, with $`B=\min(e,t)\ge C m`$ for a sufficiently large constant $C$. Then the sharp order of $`J+1`$ at the end of this block is

```math
\Theta_M\left(\max\left\{1,\frac m{\log(2+B/m)}\right\}\right).
\qquad (2)
```

The lower bound holds on the typical runs satisfying the budgets. More precisely, the probability of satisfying the budgets and violating the lower bound is exponentially small under the original law, without conditioning on the cost. The upper bound is one fixed finite-control procedure with the grouping parameter encoded in the common preparation. It meets the budgets on every sample and retains exactness on the entire suffix space. There is no cost restriction on the other paths for this control.

## The joint configuration count

Fix the whole initial configuration. Let $`C(h,e,j,t)`$ count the configurations at the later cut with $`E\le e`$, $`J\le j`$ and $`T\le t`$, allowing unrestricted $t$. Then, for a machine constant $c$ and $`v=\min(t,h+2(e+1))`$,

```math
C(h,e,j,t)\ \le
2^{c(j+1)\log(2+v/(j+1))}.
\qquad (3)
```

Here is a second proof of the [first-change estimate](edits.md), strengthened by keeping only the final differences. Use the frozen jump graph there, adding directed unit edges between each pair of neighbors in both directions. The outdegree and number of different landing sites over any one cut remain bounded by machine constants. The same polynomial bound on the number of cells within $r$ directed edges holds. No direction reversal of a jump is allowed.

**Join the first changes.** Make the initial head cell the root. Mark each other cell the first time it changes and finally mark the head location if it is still unmarked. A marked site remains in this proof record even if its symbol is restored. For each new mark, its parent is the cell at the last visit to any older mark before this event. Use the position of the head just before a step as a visit. In particular a departure on the very step that first changes the parent's cell is allowed. The origin guarantees such a visit.

There is a short directed walk in the frozen graph from the parent to the new mark. Take a unit edge for the departure. After that departure no older marked cell is scanned before the event. The tape on the scanned cells is still the initial one. Follow one frozen jump per advance there, then at most one additional jump to the cell just about to change. The virtual last mark is already at a landing, possibly the immediate neighbor. The graph permits an arbitrary starting state and bit on each jump.

These approaches, including the departures and excluding the actual changing steps at the destinations, span disjoint transition intervals. Indeed the previous event was at a now marked site, so a later last visit cannot precede that event. The directed walks therefore use at most $`h+2(E+1)`$ edges altogether. Omit loops that return to their own starting cell. Each remaining edge used at least one physical move in its own part of the approach. Thus the total number of edges is at most $v$. This counts a first change made on an advancing departure correctly, since that transition can be used only on the next approach.

**Keep only the necessary sites.** The parent pointers form a rooted tree because they point strictly back in order of discovery. Keep the root, the final head and all $J$ differences as terminals. Delete subtrees with no terminal. Suppress any nonterminal with a single remaining child by concatenating its two directed walks. This preserves the walks from parent to child and cannot increase total length. All remaining nonterminals have at least two children. With at most $`j+2`$ terminals the tree has at most $`2j+3`$ vertices by counting edges.

**Decode.** Order children by their physical positions. A traversal with a pair of parentheses per vertex records the shape. Give a head flag and final symbol at each vertex. For every edge transmit its length $r$ and the rank of the child within the directed ball of radius $r$ from the parent in the frozen graph. This needs $`O_M(\log(2+r))`$ bits by the polynomial growth bound and a self-delimiting integer code. The decoder knows the preparation and recovers positions from the root outward. All omitted cells have their initial values. The last control state costs a constant. Summing, padding up to $`2j+2`$ edge lengths with zeros and using concavity gives (3). There is no charge for specifying an arbitrary subset of all past changes.

## Applying the count at the actual, variable cost

For each interval and each fixed earlier data history in the [packed proof](packed.md#paying-with-actual-changes), select histories that violate

```math
(J+1)\log\left(2+\frac{h+2(E+1)}{J+1}\right) \gt \alpha h
\qquad (4)
```

for a sufficiently small fixed $`\alpha\gt0`$. There are at most $`h+1`$ possible values of $J$ for a violation. For each such value $j$, take the **largest** nonnegative integer $e$ for which (4) fails, skipping empty cases. This maximum is finite by monotonicity and divergence. Estimate (3) at $`t=\infty`$ then covers all violating end configurations by at most $`(h+1)2^{c\alpha h}\le 2^{h/4}`$ names eventually. This argument never assumes a common edit budget on the chosen inputs.

Use exactly the heavy and light residual counts of [the packed argument](packed.md#how-many-new-histories-have-the-same-answer-set). For an interval of length $`128SH\le h\le m`$ the probability of a violation is at most $`2^{-3h/8}+2^{-h/4}`$ at any good prepared prefix, before selecting paths. The same union over intervals works.

To deduce (1), put $`x=(J+1)/h`$, $`y=2+E/h`$. If $`x\le1`$, the left side of (4) divided by $h$ is at most

```math
x\log(4y/x)\ \le\ 3x\log y+x\log(1/x).
```

Choose $`0\lt\beta_M\le1/4`$ with $`3\beta_M+\beta_M\log(1/\beta_M)\lt\alpha`$. If $`x\le\beta_M/\log y`$, monotonicity of $`x\log(1/x)`$ up to $`1/4`$ would contradict (4). Larger $x$, including $`x\gt1`$, already give the required bound. Rearranging gives the second inequality in (1). For (2) use $`E\le B+1`$ and the trivial $`J+1\ge1`$.

## A matching counter and marker walk

The raw-data block $U$ has $m$ bits. Choose any $`1\le a\le m`$. Divide into consecutive groups of $a$ bits, with the last possibly shorter. In preparation give every group of length $l$ a separate frame. It has $l$ blank counter cells and a strip of $`2^l`$ blank marker cells. Static delimiters on separate physical sites specify the boundaries. The normal verification lanes for the prepared $A$ and incoming $U,V,W$ can be interleaved by group, using a constant number of physical cells per column. All frames are shared by every continuation.

1. Write the group's bits on the counter, using nonblank codes for zero and one. Pause **before advancing** past its last bit, with the bit already read. A marker starts at strip position zero. Repeatedly decrement the binary counter and shift the marker one place to the right until the counter is zero. Full scans and ordinary binary borrow suffice. Erase the counter to actual blanks and walk to the next group or a marked end. Only then advance the input past this last bit.
2. Immediately after the last advance of $U$, each frame has exactly one surviving marker and all other originally blank fields are blank. The changes still present number $`J=\lceil m/a\rceil`$. The head location and control suffice to start the return walk. No online answer is required.
3. With the input paused, reverse the process. Count down the marker's position by moving it left and incrementing a binary counter, then transfer the restored group to its normal lanes. Read the remaining two blocks and check the column equation as in the [matching walk](packed.md#sharpness-on-this-law). Outside (1) of that proof, all bits are available to an unrestricted exact fallback. All operations are deterministic and local.

A frame costs $`O(2^l)`$ sites and $`O(4^l)`$ unit moves since there are at most $`2^l`$ scans of length $`O(2^l)`$ in either direction. Passing the frames while checking the other blocks fits the same budget. Thus through the answer on the samples both $T$ and $E$ are at most $`C_0 m4^a`$ for an absolute implementation constant $`C_0`$. Taking

```math
a=\min\left\{m,\left\lfloor\log_4\left(\frac{B}{C_0 m}\right)\right\rfloor\right\}
```

for $`B\ge4C_0m`$ proves the upper bound in (2). For $`a=m`$ one may even walk to the sole marker and erase it while parked there before the advance. The next step can restore the marker under the head. Then $`J=0`$ at the cut. The cost is exponential as (1) requires.

For example taking $`a=n`$ gives $`O(mN^2)`$ travel and $`J=\lceil m/n\rceil`$. At any fixed polynomial movement bound in $N$, (1) forces $`J+1=\Omega_M(m/n)`$ with a constant also depending on the degree. To reduce retention to this scale the construction uses many temporary sites. Linear total edits would instead force linear retention. The result separates these quantities on the same decision and distribution. It leaves the cost of operating on an old encoding and the total-time target open.
