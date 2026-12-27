# A nested schedule with charged head travel

Take a nonempty catalogue $Y$ of binary words of length $`N\ge1`$. Write $`M=|Y|`$, $`h=\log_2 M`$, $`s=1+h+\log_2 N`$ and fix an integer cap $`1\le r\le M`$. In the [positive experiment](../tape-window-switch/guard.md) at `b662246dc2d4147d957cd72e06741aca34567fe9`, one fixed deterministic local machine can use $O(s)$ common initial bits and time

```math
N\,s^{O(1)}r\,2^{O(\sqrt{\log_2(r+1)\log_2 s})}
 \ \le\ N\,\mathrm{poly}_{\epsilon}(s)\,r^{1+\epsilon}
 \qquad (\epsilon\gt0). \qquad (1)
```

Here $`s\ge 1`$ and small bounded values are absorbed by constants. The transition table and even the preparation for the first bound can be kept the same for every $`\epsilon`$. Every timed legal assembly returns an entire supplied history. This holds under the control rule alone, the cell rule alone, or their conjunction, and after any finite number of iterations. The machine accepts unsupplied words too.

## What is being tested

The preparation depends on $`N,Y,r`$, is contiguous from cell zero and includes all delimiters. The rest of the semi-infinite binary work tape starts zero. Both heads start at zero. There is a fixed initial state, one writable scanned bit and a single work head with unit moves or stays. A separate one-way input may pause, with persistent end marker. The current state and scanned symbols determine the entire step. Charge every step after preparation, through the single final answer. Only finding the preparation is free.

All supplied paths have equal duration. At each absolute step a donor provides a step with its observed reads. Require legal replay from the common start on one input with the actual work contents. Donors are unrestricted within the supply. At most $r$ distinct supplied histories may be used as references within a batch, chosen adaptively and interleaved without a bound on changes.

* For the control rule, a donor change requires both public ports to agree with the active reference at the cut, including time, state, both positions and exposed input symbol.
* For the cell rule, consecutive visits to one work cell by different donors require the transferred bit to occur on the reference there at some cut from just after the write through just before the next visit. Use the reference active at the witnessing cut.

Either proof below allows an independently chosen witness for each required link from the batch's pool. It follows in particular that both restrictions may use the same reference at each cut.

## The value protected in each batch

Use the earlier prefix preparation. Let $`b=16(1+\lceil h\rceil+\lceil\log_2(N+1)\rceil)`$ and $`W=2b`$. We have $`b=\Theta(s)=O(N)`$. For each length call a prefix live if it occurs in $Y$. Choose one modulus $`m\le4(N^2M^2+1)`$ separating the integer values of distinct live prefixes at every common length.

For existence, multiply all positive differences of equal-length distinct live prefixes over all lengths. This product lies in $`[1,2^{N^2 M^2}]`$, with empty product one. A nondivisor $m$ in the indicated range divides no factor. The [small nondivisor lemma](../tape-window-switch/Switch.lean), `WindowSwitch.small` at the same revision, proves this range using the central binomial coefficient. This requires no decision about prefixes outside the catalogue.

Read a block of $b$ real bits or the remaining shorter suffix into consecutive logical cells. Store trailing zeros and validity marks for any padding. Keep the input stationary after collection. Protect the $W$ bits consisting of the old prefix residue $a$ in $b$ bits and this block in $b$ bits. Initially $`a=0`$. The pair is immutable through the tests. Only afterward feed each real bit $e$ into the update $`a\gets(2a+e)\bmod m`$. The batch consists of collection, all tests and the update.

## One evaluation family at every level

All logarithms below are binary. Put

```math
n=\lceil\log_2(r+1)\rceil,\qquad
g=\lceil\log_2(2W)\rceil,\qquad
k=\left\lceil\sqrt{n/g}\right\rceil,\qquad
a_0=g+\lceil n/k\rceil,\qquad
D=2^{a_0},\quad P=D^k. \qquad (2)
```

For now any positive depth $k$ with $`k a_0=O(s)`$ works. By Bertrand's postulate choose one prime $`D/2\lt q\le D`$ in the preparation. For a pair $`x=(x_0,\ldots,x_{W-1})`$ use the polynomial

```math
p_x(z)=\sum_{j=0}^{W-1}x_j z^j\quad\text{over }\mathbb F_q.
```

A trial is a $k$-tuple $`t=(t_1,\ldots,t_k)`$ of digits in $`[0,D)`$. Its address $`A_x(t)`$ is the integer in $`[0,P)`$ with most significant digit first,

```math
A_x(t)=\sum_{j=1}^{k} p_x(t_j\bmod q)\,D^{k-j},
```

using the least nonnegative representatives. Every trial is executed, including tuples with repeated digits. The machine needs no list of references.

Two different pairs give a nonzero difference polynomial of degree at most $`W-1`$. Each root has at most two representatives among the $D$ trial digits. Thus for any one different pair there are at most $`c=2(W-1)`$ equal-output digits, and at most $`c^k`$ trials with the same entire address. For an assembled pair and up to $r$ distinct other pairs, the number of trials with **any** collision is at most

```math
r c^k\lt D^k=P,
\qquad D^k\ge (2W)^k\,2^n. \qquad (3)
```

This is also a recursive split as in the supervisor's proposal. Of any pool of $u$ other pairs, some first digit retains at most $`uc/D`$ collisions by averaging. Condition on this digit and repeat on the survivors. After $k$ levels fewer than one remain. The complete enumeration makes the argument independent of how the assembly chose its pool. Counting changes alone would give a different restriction.

## How the head visits the addresses

First take the full spatial range $P$. At each trial the left end of a movable interval is at the logical cell $`A_x(t)`$. For a fixed first output digit the remaining possible addresses form a region of length $`D^{k-1}`$. Each more specific output prefix refines this into $D$ disjoint subregions. These are regions of **left endpoints**. Physical intervals on different paths may overlap. A separate mark track will make that harmless.

Enumerate trial indices from zero to $`P-1`$ in base $D$, with the last digit moving fastest. If an increment changes $i$ trailing digits, the first $`k-i`$ input digits and hence the first $`k-i`$ output digits are unchanged. Thus the two addresses differ by less than $`D^i`$. In every run reserve exactly $`D^i`$ single-cell shift iterations for this increment, **even on a run that need not move**. Use the actual required shifts in the direction of the destination, then stationary iterations. Reserve $P$ more iterations at each endpoint, from the origin to the first address and from the last address back to the origin. Include both even if the route returns earlier.

There are exactly $`(D-1)D^{k-i}`$ increments of this type. The last $`i-1`$ digits were maximal, the next digit admitted an increment, and the higher digits are arbitrary. The schedule therefore reserves

```math
2P+\sum_{i=1}^k (D-1)D^{k-i}D^i
   = (2+k(D-1))P \qquad (4)
```

iterations. In particular the $`D-1`$ changes of the first digit each pay the entire range $P$. Running the inner tests only at the current endpoint never grants free transport to a new outer region. All counter operations and the cost of carrying the interval in one such iteration are priced below.

## The measurement at a trial

Form a movable copy of the pair on tracks separate from the stationary preparation. Carry the test data, counters and scratch on the movable tracks too. At the destination set a single one on a dedicated physical mark track, at the first cell of the interval. Keep it there for a list of full left-to-right scans, one for each of the $W$ pair positions. Fetch the indicated digit by a traversing flag pass, return with it, and retain it in disjoint states throughout its measured scan. Each scan reads the whole copied pair and the mark cell. Return passes, fetching passes and all intermediate steps preserve the mark. Clear it before any travel. There is no other one on this track at any time.

By deterministic replay the assembly is the actual run on its word. Collection advances the input in a fixed pattern on every supplied path. The reads before the first end marker force the same length on every such replay. Absolute trial times and all relative scan steps coincide across words. If a reference already has this pair, it witnesses it. Otherwise choose the trial in (3), separating the replay from the entire pool.

* **Control alone.** During a measured scan each reference head has a nonzero constant offset from the assembled head, also at the internal cuts during binary simulation. No reference can authorize a switch. The single donor of the scan reads the whole copied pair. Donor and assembled scan are aligned in relative coordinates, hence their pairs agree.
* **Cell alone.** At the marked physical bit of the replay all references have zero for the whole list, regardless of whether they visit the location. The replay holds one there. All consecutive visits to this bit from the first measured read to the last must have one donor, including any extra visits. The tags in the donor's state on these reads give the assembled digits in order. This again gives a whole-pair witness. An empty gap or a very long gap offers no cut where a reference can supply the bit.

Only links inside this one list are used. A pool may change completely on a batch boundary and no inter-batch or inter-trial transfer condition is needed. The proof applies even if unrelated donors cover the individual cuts of the replay. It requires the pool bound over a complete enumeration on the unchanged pair.

Starting from the empty prefix, assume the assembled prefix before this block is live. Its residue equals the witness prefix residue at the same length. Both prefixes are live, hence equal. Their new real digits agree. This makes the longer prefix live and the final word supplied. Determinism gives its full original history, including all stalls, writes and the final answer. Induction on the number of assemblies permits previous results as donors and references. The argument restricts to any nonempty subsupply.

## Uniform binary execution

Only bounded-width tracks and ordinary local sweeps are needed. Here are implementation details to account for computation in addition to distance.

1. Use a working interval of $`B=\Theta(s)`$ logical cells, large enough for the $W$ pair bits, the padded indices of $`k a_0`$ bits, the prime and two extra high arithmetic bits in each of a constant number of tracks. The parameters in (2), endpoint flags, digit separators, a flag for the choice of spatial range and $m$ cost $O(s)$ contiguous physical bits. Unused tracks start zero. For a general depth use $`B=O(W+k a_0)`$. No control state encodes an unbounded parameter.
2. Collection advances once per real digit, with a final exhaustion check including the exact multiple case. Input stays exposed and stationary during travel and testing. The real digits and the old residue are copied onto the moving tracks at the origin. At the end clear the returned tracks. Updating the stationary residue takes $`O(B^2)`$ steps for the block. Fetch a digit with a flag, form twice the residue plus this digit and trial-subtract $m$ in a low-to-high sweep. Select the difference unless there was a borrow. Ignore invalid digits with the same sweep times.
3. Keep the trial counter, current address, next address, destination, loop extents and temporary registers in the traveling interval. Delimit digits of the trial counter by a track with an endpoint mark per field. The position of the last bit touched by an incoming carry identifies the suffix length by rounding up to the end of its field. In little-endian storage a mark at this bit count sets the public shift budget $`2^{i a_0}`$ in an extra-bit register. The last overflow ends enumeration. A traversal for each digit or bit, using one-hot position marks, costs at most $`O(B^2)`$ per counter operation. The positions of trial carries are independent of the input values.
4. For each trial digit copy it to a local register and reduce once modulo $q$, since $`D\lt2q`$. Compute the polynomial by Horner's rule. Modular multiplication can process $B$ multiplier digits in high-to-low order, each using a fixed number of full sweeps to fetch the digit, double the running residue modulo $q$ and add a selected multiplicand or zero modulo $q$. Each reduced addition requires at most one subtraction. The next coefficient is added by the same routine. Carry, borrow and the immediately selected bit need only finite control. Index and scratch flags are moved by sweeps. A product takes $`O(B^2)`$ steps. There are at most $W$ such products per trial digit and $k$ digits. Digit gathering and output placement by individual sweeps fit within $`O(B^4)`$ steps per trial. Compute both addresses before movement or retain the previous one. No arithmetic loop exits early on its data.
5. Subtract the two positions by full sweeps to determine direction and distance. The movement counters are carried **inside** the interval. Each reserved iteration costs $O(B)$ steps, including decrementing and testing, with full sweeps even after the real distance is exhausted. For a right shift begin at the old first cell. Move right $B$ times writing the previous movable symbol with a one-symbol buffer, leaving blank at the old first cell. Store the final buffered symbol on the next cell and return $`B-1`$ positions to the shifted first cell. A left shift first goes to the old last cell and then reverses this procedure. It is requested only when the starting index is positive. A stationary iteration travels to the far end and back. Turn and final stays equalize the durations, as in the [earlier shift implementation](../tape-window-switch/motion.py). Only movable tracks shift. All needed counters and delimiters shift with them. At the origin the permanent tracks are preserved even through overlapping moves. Actual movement is monotone between endpoints, so the extent is $`O(B+P)`$.
6. A measurement list costs $`O(B^2)`$ steps by a fixed number of traversals for each pair bit. Compile each logical cell to a fixed-size binary block. Load into finite control, rewrite and move to the requested block start, padding bounded cases to a common duration. Advance the input only on the last microstep when required. Carry the measured tag throughout, and rewrite the dedicated physical mark bit identically on every internal visit. The marker is separate from the counters. In particular no temporary copy occupies another location on its track. Thus displacements persist through measurement at every cut. After the last batch issue one acceptance on the end marker.

Every trial has public loop bounds. Travel durations depend only on trial counters and chosen widths. All runs start every measurement simultaneously, with the same relative steps. This implements the schedules without access to absolute time or address. At $`\lceil N/b\rceil`$ batches, a convenient loose time bound from (4) and the computation above is $`O(Ns^4 D^{k+1})`$.

## Optimizing depth

For fixed $k$ one has $`D=O(s(r+1)^{1/k})`$, so depth three gives $`N\,\mathrm{poly}(s)\,r^{4/3}`$. For the common depth choice (2),

```math
\begin{aligned}
(k+1)a_0
 &\le n+n/k+(k+1)(g+1)\\[0pt]
 &\le n+3\sqrt{ng}+4g\\[0pt]
 &\le (1+\epsilon)n+(4+9/(4\epsilon))g .
\end{aligned} \qquad (5)
```

The second line uses $`\sqrt{n/g}\le k\le\sqrt{n/g}+1`$ and $`g+1\le2g`$. The last follows by a squared difference. In particular $`ka_0=O(n+g)=O(s)`$, verifying the common start and interval sizes. Equation (5) proves (1), with the same choice of $k$ for all fixed positive $`\epsilon`$. The growth in $s$ of the polynomial allowed in (1) can depend on $`\epsilon`$.

## Spending fewer cells

For a power of two $`1\le R\le P`$ use the low $`\log_2 R`$ address bits for physical displacement $v$ and the remaining bits for a time slot $u$, so $`A_x(t)=uR+v`$. If an increment changes $i$ trailing digits the displacement changes by less than $`\min(R,D^i)`$. Indeed reduction to a power-of-two range either keeps the unchanged higher bits within that range or leaves only a distance less than $R$. One can keep (4) unchanged, padding every unused iteration by stays and sweeps.

At the displaced position run $`P/R`$ equal slots. Compare slot counters with $u$ using full traversals. Only slot $u$ is active, with the active bit retained in control and the mark set only during that slot. All other slots make the same relative scans with inactive states and mark zero. At the separating trial any reference has either different displacement or a different active slot. Hence the control and cell proofs still apply separately. Counter overflow can implement the power-of-two slot loop. This is the [time and position test](../tape-window-switch/motion.md) with the movement order now shared across successive trials.

The work extent is $`O(s+R)`$ and total time is bounded by

```math
O\left(Ns^4\left(D^{k+1}+\frac{P^2}{R}\right)\right).
\qquad (6)
```

The parameters and table remain uniform. Equation (6) charges each group of stationary slots as well as all travel.
