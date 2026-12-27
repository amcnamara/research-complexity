# Fast rejection would have to cover much harder partial assignments

**LAYOUT · candidate · [reuse](../../../../../../OBLIGATIONS.md).** On the [literal-bit replacement](https://github.com/amcnamara/research-complexity/blob/3a465941ceae359d9e18d9cb619b6531e172d964/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-flip/pins.md), the negative pins are costly to collect faithfully. Even a shortcut that skips collecting them but requires that the reduced labels have cost **exactly** $S$ cannot be fast on a substantial seed mass. A one-sided lower-bound test escapes this restriction. The point is that many different assignments on the sampled positions must follow the same rejecting branch with the same move totals.

## Claim

Keep the [parameters and positions](geometry.md). Write $F$ for the designated sample, viewed at $`(e,r_1,r_2,D)=(1,0,0,0)`$, and $J$ for the entire reduced domain. Let $`x_U^+`$ and $`x_U^-`$ be the actual YES word and its wrong-bit version. Take any fixed deterministic exact [sprint machine](../../../../SPRINT.md), with arbitrary coding and pauses. The work head is local, the input is one-way, the permanent marker carries no information, and all costs include work through the verdict. Even common length-dependent initialization is allowed in this lower bound. Translate the starting head to zero. Drain any early verdict with stationary work head.

Fix $`A\gt0`$. Cut immediately after advancing off the penultimate bit and before inspecting the last bit. Let $P$ count work moves through the cut and $T$ count subsequent moves on the specified rejection. The actual prehistory is shared with the acceptance. For some $`c,\delta\gt0`$, for all sufficiently large $n$ outside seed mass $`2^{-\delta Z}`$, the following implication holds.

If $`P\le AN`$ and $`T\le cNZ`$, then the machine rejects on words with at least

```math
2^{6Z/5} \qquad (1)
```

different restrictions to $F$, with the **same last bit, same final state and exactly the same early and late work moves** as on $`x_U^-`$. The alternatives are independent choices on 160 disjoint sets of input positions, one option being to keep the original bits. These sets and options can depend on the machine and seed. In fact the work steps, times and edits summed in each phase can be kept equal. A fixed internal choice to use a particular shortcut can also be recorded. We do not require these other words to be in the displayed family.

Consequently this fast path must include words on which the specified bits of $F$ alone require **more than** $`\lfloor 11S/10\rfloor`$ gates in every extension. Even changing $`\lfloor 2^{-13} Z\rfloor`$ of those bits does not help on most of the displayed patterns. By contrast, every $`x_U^-`$ has an extension of its $D=0$ pins with exactly $S$ gates by construction. Counting only words within a single fixed negative cylinder cannot give (1).

Here are two specific consequences, both with an exponentially small **joint** exception for the cap and a fast specified rejection using that method.

* A machine cannot issue such rejections via a branch guaranteeing on every use that the reduced labels on $J$ have partial cost at most $`11S/10`$. This includes a branch computing the exact cost and obtaining $S$, a successful verification of an attainable saturated assignment, and even a test certifying only near-attainability on $F$. No explicit table output is required.
* A machine cannot first gather all the pins faithfully in a local work area and use them for such a rejection. The same applies to approximate list recovery under the conditions below. A given aligned mark track is allowed here. Thus the [aligned collection cost](geometry.md#placement-and-transport-controls) of $O(NZ)$ moves is tight in order for faithful collection within an exact decider. This conclusion does not price the subsequent cost test.

The estimates are for each fixed machine and cap. They also give exponential joint exceptions within either final-bit class, since each has probability one half. No conditioning on having a cheap prefix is used.

## Step 1. The prehistory cannot concentrate the designated advances

Assign each input bit to the work position of the transition advancing off it. There exists $`\lambda\gt0`$ such that, outside unconditional seed mass $`2^{-\Omega(Z)}`$, whenever $`P\le AN`$, **every** union of at most 1024 work intervals of total length at most $`\lambda N`$ accounts for fewer than $`M/6`$ of the designated advances. We prove this using only acceptance and the common prehistory. The claim concerns positions of the head when consuming input, regardless of whether it stores any raw bits.

Here is the localization of the [accepting argument](https://github.com/amcnamara/research-complexity/blob/3a465941ceae359d9e18d9cb619b6531e172d964/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-flip/pins.md#acceptance-with-imperfect-chunks). Let $g$ be the fixed number of bits per tape symbol. Use the source degree bound $`d=\lceil4/\mu\rceil`$ and put

```math
K=\lfloor q/(4d)\rfloor,\quad m=Kq,\quad h=\lfloor m/4\rfloor,\quad\space
W=\lfloor h/(128g)\rfloor .
```

Tile the work line at spacing $W$ with a shift giving at most $`Q=P/W`$ early boundary crossings by averaging. At most $Q$ chunks of $q$ consecutive designated letters have their advances split across tiles. Suppose a union as above accounts for at least $`M/6`$ advances. Enlarge it to whole tiles, adding $O(W)$ cells, since the number of intervals is bounded. Sort intact chunks on the selected tiles by tile and then by input position. Group in consecutive sets of $K$, dropping one possible remainder. The number $j$ of groups satisfies

```math
jm\ge M/6-qQ-m=M/6-o(N).
```

Here $`qQ=O(N/\sqrt Z)`$. Distinct chunks have at most $d$ common seed indices, by the polynomial root bound. Hence the target on a group sees at least $`m-d\binom K2\ge m/2`$ distinct fair bits. A good group has at most $`m/64`$ actual errors. Fewer than $`M/(8m)`$ groups can be bad by the deterministic error budget $`M/512`$.

### Local record and its weight

For each group take its portions of the selected tiles' early histories. Split the chronological visits on a shared tile at the last advance of the preceding group's last chunk on that tile. A cut inside a visit also records the local head position. Each group uses at most one consecutive portion per tile in that tile's own time order. At the outer ends one can retain unused portions on the reference. There are $`O(Q+j+1)`$ visits including splits. Store the following in a prefix code for each group.

1. Record shift, tile identities, portion endpoints, visit order, entrance and exit sides, states, cursor indices and held letters, head offsets, flags for split, advance, start and cut, and the first and last counted chunks per portion. The list of advances of that tile follows from the visit cursor ranges. This identifies every intervening intact chunk in the group. A departure crossing belongs to its departing tile. No step after the penultimate advance is needed.
2. Record the **whole tile** at the two ends of each portion, also at the cut when the portion reaches it. Start and cut mean before the next local update. Use length fields before lists. Each ordinary field fits $O(n)$ bits under the prefix cap. Include the interval list if needed at $O(n)$ bits per group. All records are for the same length.

There are at most $j$ extra tile portions beyond one per touched tile. Thus with lengths $`\ell_i`$,

```math
\sum_i\ell_i
\le 2gWj+2g\lambda N+O_{\mathcal A,A}(n(Q+j+1)+W). \qquad (2)
```

The non-snapshot cost is $o(N)$. The bound uses **only the selected tiles**, even if the accepting continuation later revisits the entire tape.

For a fixed record $u$ of length $\ell$, consider all actual designated patterns on good occurrences of that record. The counted positions are fixed by $u$. The chance on a fresh seed of any one such pattern with that few errors is at most

```math
2^{-m/2}\sum_{a\le m/64}\binom ma \le 2^{-h}.
```

This bounds the event of an occurrence anywhere with those counted positions, even for a seed-dependent choice of union or shift. If the number of possible patterns is less than $`2^{h-\ell-\lfloor h/8\rfloor}`$, the probability of a good occurrence is at most $`2^{-\ell-\lfloor h/8\rfloor}`$. Sum the prefix weights over records. Outside mass $`2^{-\lfloor h/8\rfloor}`$ **all** good occurrences have at least that many choices.

For each good group independently substitute any donor portion with the same record. Use the reference visits for everything else. Each substituted visit starts on the recorded local tape and state, including when joined to an earlier portion by a snapshot. Successive visits within the portion see their own previous writes. At every crossing the prescribed cursor and held symbol agree, so the bits consumed by the successive visits form one input even if there are long pauses. Equal snapshots at the ends restore all local tape data for the next portion and at the cut. The reference last bit and accepting continuation therefore work verbatim. The resulting accepted words are distinct on the disjoint groups. The full YES count is at most $`2^{8Z}`$ by the parent. Hence

```math
(7/8)h(j-M/(8m))\le 8Z+\sum_i\ell_i .
```

Since $`2gW\le h/64`$, the difference between the left side and $`2gWj`$ is at least $`(h/m)(M/32-o(N))`$. Indeed $`(7/8)(1/6-1/8)-1/(6\cdot64)\gt1/32`$. Choose for example $`\lambda=1/(65536g)`$. Then (2) and $`h/m\to1/4`$ contradict this last inequality for large lengths. This proves the spatial claim. The argument uses the actual accepting branch only to constrain **where the common prefix was consumed**.

## Step 2. Few crossings would give many independent choices on the pins

Take a second, much larger spacing $`w=\lfloor\lambda N/2048\rfloor`$. Consider grid boundaries covering the pre-cut range $`[-\lceil AN\rceil,\lceil AN\rceil]`$ with one strictly exterior boundary on each side, using the two remaining half-lines as exterior tiles. There are constantly many tiles depending only on the machine and cap. Average over shifts. For a run with the two small move totals, one shift has at most $`4AN/w=O(1)`$ early crossings and $`4cNZ/w=O(cZ)`$ late crossings in total. This follows by applying Markov's inequality to the two counts separately with the same uniform shift. All late movements outside the grid are allowed. The exterior tiles have no designated advances.

Call an interior tile heavy if it accounts for at least $`M/1024`$ designated advances. There are at most 1024 heavy tiles. Together their total length is at most $`\lambda N`$ by the choice of $w$. Step 1 bounds their combined designated mass by $`M/6`$. In spatial order, skipping the heavy tiles, complete a new collection whenever the designated mass reaches $`M/256`$. Each completed collection weighs less than $`5M/1024`$, with remainder below $`4M/1024`$. Starting with more than $`5M/6`$ gives at least 160 completed collections. Keep 160 and call them bands. They are disjoint collections of whole tiles and need not themselves be intervals.

The designated inputs consumed in each band form a union $R$ of constantly many address intervals, since the early path has constantly many tile crossings. The [mask argument](geometry.md#distribution-of-the-designated-sample) gives

```math
|\pi(F\cap R)|\ge 49B/100 . \qquad (3)
```

In fact a missing fraction of $`51/100`$ would give at least $`(M/256-o(M))(51/100-1/q)\gt M/512`$ missed errors. This holds for every band. Pin values there are the actual indicated seed bits even on the specified negatives.

### The coarse crossing record

For each eligible specified rejection fix one successful shift. Store the shift and band choices, the complete chronological sequence of boundary crossings, and the start, cut, last advance and halt. At crossings record the direction, entering state, phase, cursor and any held bit needed on a pause. One may include the letters just before and after the transition. Record the actual last bit and final state. Divide visits also at the cut and final advance. Include the positions and states at interior splits. Record per tile the numbers of moves, edits and steps charged to its departing transitions in each phase.

Early crossings cost $O(n)$ bits each. After the cut the cursor can be only at the final bit or the marker. The next boundary is determined by the current tile and the direction. The late charge is thus **constant per crossing**, including pauses. The lengths of the lists, extreme positions and tallies cost $O(n)$ bits in total with constants depending on the fixed grid size. Indeed between successive work moves or input advances the number of steps is bounded by a machine constant. If the state and scanned symbol repeated with both heads stationary and the same read-only letter, the deterministic decider would loop. The two move bounds thus also bound the total number of steps by $`O(N+NZ)`$.

A specified shortcut can be marked by a state flag and its first use split out with its visit number, local offset and control information. An extra $`o(B)`$ bits of portable output or transcript may be preserved when the replay itself guarantees the same output, for example a short sequence of locally emitted symbols with visit indices encoded by separators. This does not grant preservation of an arbitrary function of the assembled tape.

For $c$ sufficiently small the number of records is at most $`2^{B/200}`$ eventually since $`B\gt Z/64`$. Discard all records used by fewer than $`2^{99B/100}`$ different seeds. The discarded mass is at most $`2^{-B/200}`$, even if only a small fraction of all seeds met the two move bounds. Use the remaining class of the reference run.

### Replay and counting

Choose one donor from this class independently per band, retaining the reference elsewhere. On each tile use **all** visits of its chosen donor, including marker work. The crossing sequence gives the same visit itinerary. The input positions advanced in each visit are determined by the recorded cursors. Concatenate the consumed bits in order. A letter held across one or more crossings agrees at every interface, including a visit with no advance at all. At the final marker there is no new input choice. A tile starts on the common tape and executes its own local visits in order, with all writes preserved. The path is legal, and determinism makes it the actual path. The per-tile tallies give identical total costs in both phases. The marked branch and verdict agree.

On one band the restriction to the sample determines at least $`49B/100`$ seed bits. Each possible restriction therefore accounts for at most $`2^{51B/100}`$ seeds. The class supplies at least $`2^{48B/100}`$ **distinct restrictions** per band. Choose one donor per restriction, using the reference for its own restriction. Distinct tuples differ on the actual positions of $F$. Their number is at least

```math
(2^{48B/100})^{160}=2^{76.8B}\gt 2^{6Z/5}.
```

Every represented word is NO by exactness. The entire construction concerns single runs with the given cost. It never adds motion from the two answers.

## Step 3. What that rules out

For $`s=\lfloor 11S/10\rfloor`$ the number of reduced tables of size at most $s$ is bounded by $`2^{s\log s+O(s)}=2^{(1.1+o(1))Z}`$. In a depth-first traversal of a cone of $j$ gates, $`j-1`$ pins first discover a gate. At most $`j+1`$ references to earlier discoveries, inputs or constants remain, with $O(j)$ bits for types and flags. This [cone calculation](https://github.com/amcnamara/research-complexity/blob/312495a66ce7521d00505a29e55e4032f14eef98/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-many/base.md) also covers direct outputs. Project to $F$. The Hamming ball of radius $`\lfloor 2^{-13}Z\rfloor`$ about any result has size at most $`2^{Z/40}`$ for large lengths by $`|F|\le16384Z`$ and the binomial bound $`\sum_{i\le t}\binom vi\le(ev/t)^t`$ for the indicated small radius, padding to the maximum size. This excludes only an exponentially small fraction of (1). In particular, a fast path must tolerate even these errors relative to **every** circuit of that larger budget.

The argument applies if the branch actually emits an exact partial cost or a certified upper bound, stored in local control or on a small tape area. To preserve such an area, keep the donor equal to the reference in each band meeting it. A signaled area of $o(N)$ consecutive cells meets at most two tiles for large lengths. Use endpoints fixed by the signaled state and head or a locally identifiable output convention. Record the location, event and index of its visit. When it occurs, the other unchanged tile has completed the same number of visits as in the reference, so the whole interval agrees. The remaining 158 bands still give $`2^{75.84B}\gt 2^{1.18 Z}`$ patterns. Thus the same counting contradiction holds. A claim of correctness only on the promise would invalidate this step.

### Faithful local recovery

More generally, suppose a signaled local output at some point through the verdict determines, from the state, position, length and an interval of $o(N)$ cells, a list of at most $`2^{B/8}`$ candidate vectors of sampled bits. Suppose on **every** use on this branch one candidate is within $`B/8`$ Hamming errors of the actual values on $F$. The decoding may be arbitrarily expensive. This includes an exact local copy and a lossless local code. Preserve the output interval as above. From the untouched-by-output bands choose 64, giving mass at least $`M/4`$. Replace those bands by a **single** donor, all other bands retaining the reference. The [stronger probe bound](geometry.md#distribution-of-the-designated-sample) supplies at least $`63B/64`$ different seed indices there. Read one representative at each such index. For a fixed candidate the number of donor seeds within the allowed errors is at most

```math
2^{B/64}\sum_{j\le B/8}\binom Bj \le 2^{2B/3}.
```

Even the whole list misses a donor in the class of size $`2^{99B/100}`$. Its mixed input has the very same signaled local output. This contradicts fidelity. If the signaled quantity is meant to give the entire reduced assignment on $J$, restriction to $F$ suffices for this proof.

A two-part check also follows. The 64 changed bands and the remaining bands each have mass at least $`M/4`$. More than $`31B/32`$ seed indices occur on both sides. Some donor differs from the reference on more than $`B/8`$ of those indices by the same ball bound. Each such index contributes an inconsistent pair, so the mixture is more than $`B/8`$ positions away from every single coherent target on those representatives. This tests the common-seed check directly.

## Escape and verification

The [projected YES marker](https://github.com/amcnamara/research-complexity/blob/3a465941ceae359d9e18d9cb619b6531e172d964/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-flip/marker.md#an-exact-control-with-a-projected-yes-test) can give zero on all these hard mixtures. A test proving **only** that the reduced partial cost is at least $S$, together with the observed change under $D$, may also reject them all. The argument forces broad coverage by any fast rule. It cannot use this coverage as a contradiction for such a rule. It also requires the same prehistory as the accepting computation. A guessing machine with an unconstrained rejecting branch has no such requirement. No bound on rewrites alone is deduced.

[Bands.lean](Bands.lean) proves simultaneous exchange of complete tile histories at a fixed itinerary and the integer threshold for 160 bands. [Swap.lean](Swap.lean) proves the two-side case and the disagreement inequality. Their axiom lists are subsets of `propext`, `Classical.choice` and `Quot.sound`. The interpretation of a visit, entropy estimates, record sizes and gate counts are by hand. [bands.py](bands.py) checks 16,384 three-region replays and 250 mass partitions. [swap.py](swap.py) checks 131,072 ordered half swaps including 36,864 changing both words, a held-letter failure control, 325 spatial quantile tests, 37,448 pattern triples and five ball estimates. The finite machines test the record mechanics only.
