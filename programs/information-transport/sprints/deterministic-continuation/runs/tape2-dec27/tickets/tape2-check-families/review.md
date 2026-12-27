# Different readers can exclude each other's nearby words

**CHECK of [tape2-source-folds, separation.md](https://github.com/amcnamara/research-complexity/blob/9052aef181ea0b6a82273c66452fa5a5f94412b2/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-folds/separation.md#L5-L19) at `9052aef181ea0b6a82273c66452fa5a5f94412b2` · [source](../../../../../../OBLIGATIONS.md).** I checked (5) and the individual pools, including their uses of [sums.md](https://github.com/amcnamara/research-complexity/blob/9052aef181ea0b6a82273c66452fa5a5f94412b2/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-folds/sums.md) and [ports.md](https://github.com/amcnamara/research-complexity/blob/9052aef181ea0b6a82273c66452fa5a5f94412b2/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-folds/ports.md). Both assertions hold.

1. **Separation confirmed.** After the constants, radius multiplier and list length are fixed, one can choose the readers and a common progression. On every sufficiently large length there, a nontrivial change within the radius can pass at most one of them, for every planted reference. This permits different agreeing edges for every comparison.
2. **Individual pools confirmed.** One assignment of constants to the same countable family works for every finite list length in the question. With $`w_T=1`$ and radius $`33Z`$, the selected list and progression from the first assertion simultaneously give each member at least $`2^{16Z}-2^{8Z}`$ passing NOs per good reference. Both executions for each such pair reach the reader's post-marker budget. The common exception has original seed mass $`2^{-\Omega(Z)}`$ per length, with a list-dependent constant.

The conclusion limits a proof requiring the same nearby change to preserve crossing records. The actual running-time lower bound is outside this review.

**Prior exposure.** I reused the session that checked last-bit retention, intervals, paired choices, joint motion, the common-list law, the read tradeoff and guarded prefixes. I knew field projections, catalogue counts, splicing and clipping, and had seen program comparisons and summaries on wrong columns, read scales and controls. I [froze the test and disclosure](../../results/tape2-check-families.json) at 18:05:41 UTC on 27 December 2026 before opening this assignment's evidence. I tried sparse cancellations, independently located gaps, an incomplete sweep and a shift in the move at which observation ends. For the second assertion I give a direct proof using this family's placement of data. It dispenses with the general theorem for multiple machines.

## The source and the exact deciders

Fix rational $`0\lt\mu\lt1/8`$. Use increasing binary address order and binary logs. Fix one work head on an initially blank integer line and a separate pausable forward input with a permanent marker. A step observes only the scanned symbols and control state, edits at most the scanned work cell and moves each head at most one position. Charge every step through halt. In the move counts include work motion during input holds. Write

```math
\begin{aligned}
N&=2^n,\quad B=N/2,\quad F=0^B,\quad S=\lfloor N^\mu\rfloor,\quad
L=\lceil\log S\rceil,\quad Z=SL,\\[0pt]
q&=\lfloor(\log Z)/2\rfloor-8,\quad Q=2^q,\quad D=Q^2,\quad
2^{16}D\le Z\lt 2^{18}D .
\end{aligned}
```

Use $`(u,v,x)`$ for the address in the suffix, splitting the question's high word into the slab index $u$ and the next $q$ bits $v$. The low $q$ bits give the field argument $x$. A slab has $D$ positions. The planted value is $`U_{x,p_{u,v}(x)}`$ for $D$ independent fair bits $U$. At large lengths the distinct coefficient strings yield distinct formal polynomials of degree at most $`d=\lceil4/\mu\rceil`$ since $`q/n\to\mu/2`$. Two chunks of $Q$ positions with different high words share at most $d$ seed coordinates.

Charge one gate for binary AND or OR and unary NOT, with free inputs, fan-out and output. To check the [circuit bounds](https://github.com/amcnamara/research-complexity/blob/95949b193d4b85e9cce483cfd5368cd45d61c6cb/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/joint.md#L35-L39), take the largest power of two $`l\le L/2`$. Split the seed lookup into rows of $l$ bits. Prefix decoders for rows and columns, all subset ORs of the column indicators, one AND per row and a final OR use at most

```math
4D/l+2l+2^l+O(L)\le S/4096+o(S).
```

Here $`l\gt L/4`$. Horner evaluation in the fixed polynomial basis uses $`O_\mu(n^2)`$ gates by binary convolution and linear reduction. One high-bit AND supplies the leading zeros. Thus every plant is YES. Constants can be propagated out of nonconstant outputs and a constant output costs at most one under either convention. Counting padded gate lists and an output bounds the entire YES catalogue by $`(n+S+2)(3(n+S+2)^2)^S\le 2^{8Z}`$ eventually.

### One family, fixed before any budgets

For a power of two $`g=2^\ell\ge4`$ put

```math
p=g^5,\quad k=32\ell,\quad m=2^k,\quad r=2^{k/2}=g^{16},\quad a(g)=2^{pk}.
```

The machine indexed by a finite sequence $`\sigma`$ of earlier parameters has $`a=\max(\{1\}\cup\{a(g):g\in\sigma\})`$ data tracks. Its own current $g$ will vary with the length. Neither the number of tracks nor the finite control depends on that current value. Each packet of $a$ consecutive logical slabs occupies $D$ physical cells, one slab per track. At the relevant lengths all earlier and current parameters fit, including $`pk\le q`$ and $`a\mid Q`$. These are fixed-parameter eventual assertions.

Use the [doubling schedule](https://github.com/amcnamara/research-complexity/blob/00a6203de16fc16c67f955a248179fc6786e8963/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/spans.md#realizing-the-folded-scan) on a blank integer tape. After the first letter, batches have lengths $`1,2,4,\ldots`$. Only batches ending at $`2^n`$ for even $n$ are targeted. In the preceding ordinary batch the machine knows its own count. It stores the final letter, prepares the next layout **while still on that letter**, and advances off $F$ at the lead-in. It can compute $S$ by integer powers and roots and prepare all indices, marks and code data by finite searches. This uses no supplied length, clock, advice, feedback or reset. Prefix work is fully charged and can be enormous.

From this cut the head travels $`B/a`$ cells holding the first suffix letter. Each of the $B$ advances writes one slot and moves right one cell. Between tracks in one packet there are exactly $D$ return moves holding the next letter, starting one past the row. There is no return after the last track. Thus the number of work moves through marker arrival is

```math
B/a+B+(B/(aD))(a-1)D=2B .
```

Only the scanned work cell is edited. Endpoint marks give the turns. In particular the track and tag schedule, head and control at marker arrival can be independent of the letters. Only the $B$ filled slots need vary. This implementation detail is used below.

A targeted batch does no preparation for its successor before its final advance. A further input letter starts ordinary storage. An empty or interrupted batch is decoded using its filled tags, with the ordinary fallback also used on disabled dimensions. At a completed target the marker is permanent. Preserve all input letters through the observations, then decide by enumerating circuits on the retained stream. Use the fixed malformed-length verdict elsewhere. There is a single verdict and no need for an early decision. The family is countable and every member is a fixed deterministic full-domain machine.

## Why two passes exclude a change

### A certificate against cancellation

For the current $g$, divide the lowest $`pk`$ bits of $u$ into $p$ disjoint bands of $k$ bits. Let $`A_j`$ consist of differences supported on band $j$. Use XOR for address translation. In each coset $G$ of $`A_j`$, form the integer column sums $`b_j(G,v,x)=\sum_{u\in G} y(u,v,x)`$. A later reader with $g$ in its index can compute the energy $`E_j=\sum_{G,v,x}b_j(G,v,x)^2`$. Every such coset fits in one packet because its slab numbers differ only within the lowest $`pk`$ bits. At each cell the entire contribution of that packet for the scanned $`v,x`$ is a function of its fixed tracks. Summing those contributions counts each column once.

To check the earlier reader's information, I used the following argument for arbitrary seeds, including periodic rows.

* At $`x\ne0`$, test translations $`(u,v)\mapsto(u+a',v+h')`$ with $`a'\in A_j`$ and arbitrary $q$-bit $`h'`$ on the first $Q$ slabs and all $v$. This sample is closed under translation. Evaluation changes by a fixed additive difference independent of the starting address. The sample varies the lowest $`2q`$ coefficient bits and hence at least one complete coefficient. Its multiplier is nonzero. Every starting field value is seen, so even an accidental period of this sample extends to the whole planted row. A candidate need not have that property.
* The kernel of evaluation difference on these $`q+k`$ bits has dimension at least $k$ and lies in the period space. Its projection to $`h'`$ is injective unless a nonzero pure band shift evaluates to zero. Across $x$ there are at most $`d(m-1)`$ such exceptions by the root bound. Flag zero and any insufficient projection. Use at most $`1+d(m-1)`$ flags per direction, and emit a distinct failure bit for excess flags.
* On other arguments choose a fixed-rule $k$-dimensional subspace of the projected periods. Intersect with shifts fixing the top $`\log r`$ bits of $v$. At least $`k-\log r=\log r`$ dimensions remain. Use exactly that many. On each resulting coset of $r$ values of $v$, the planted $`b_j`$ is constant because the associated shift of $u$ permutes $G$. Report flags and bases, the sum on each such coset separately for each slab, and the raw bits on flagged arguments. Agreement of the common description fixes the partition used by the candidate.

Write $`\Delta=z-y`$ over the integers and $`M_j`$ for column summation in direction $j$. The fresh reports make $`M_j\Delta`$ sum to zero on each ordinary piece and vanish on the flagged pieces. Thus it is orthogonal to $`M_j y`$. The complete set of older energies certifies

```math
0=\sum_j\big(E_j(z)-E_j(y)\big)
 =\sum_j\left(2\langle M_j y,M_j\Delta\rangle+\|M_j\Delta\|_2^2\right)
 =\sum_j\|M_j\Delta\|_2^2 .
```

Hence each changed bit needs another change at the same $`v,x`$ in a different slab in every direction. Two directions cannot use the same partner since their bands are disjoint. At least $`p+1`$ slabs change.

The earlier reader also sends a common binary Toeplitz check on each slab with $`D/g^2`$ rows. For any nonzero difference whose first one is in column $t$, output row $b$ exposes the new diagonal bit indexed by $`b-t`$. All other contributions have smaller index. The fraction of diagonal assignments giving zero output is exactly $`2^{-D/g^2}`$. At bias $`\delta=g^{-4}`$ each word of weight at most $`D\delta`$ has Bernoulli probability at least $`2^{-D H_2(\delta)}`$. Their count is therefore at most

```math
2^{D H_2(\delta)}\le 2^{D\delta\log_2(e/\delta)}\lt 2^{D/g^2}.
```

The strict inequality follows from $`\log_2(e g^4)\lt g^2`$ for $`g\ge4`$. The union bound gives a matrix detecting every nonzero difference of weight at most $`D/g^4`$. Searching the fewer than $`2^{2D}`$ strings against at most $`2^D`$ vectors apiece fits $`2^{O_\mu(D)}\mathrm{poly}(N)`$ charged prefix steps, with constants allowed to depend on the reader. No matrix advice is needed. Any surviving nonzero difference must now have weight

```math
\mathrm{dist}(y,z)\gt (p+1)D/g^4\gt gD .
```

### Why the signals fit before the stop

For each reader $T$ stop at the earlier of halt and $`\lfloor c_T BZ\rfloor`$ work moves from marker arrival. At an internal edge keep, in order, only the states entered on leftward crossings that belong to the designated pair. The set of all agreeing edges contains a witnessing set exactly when it meets every interval of $`\lceil w_T Z\rceil`$ consecutive internal edges. The stop and the chosen edges never control the machine.

I checked the dependence on the **current** $g$ separately from constants of the fixed reader. Every older energy is at most $`mB`$ for its own fixed parameter. Sliding binary counters and fixed-length transmissions take $`O_\sigma(B\,\mathrm{poly}(n))`$ steps over the strip, with scratch at its ends. Send these fields first, using the entire strip of $`B/a=\Theta_T(B)`$ cells. The strip is fixed across suffixes at this length.

For each signal bit scan right from a marked left end, taking and clearing the first unsent mark. Return left all the way, entering the designated state for that bit on every left move. The endpoint can store continuation information while the control carries only that bit. Empty scans, repositioning, computation and the final decision avoid the two states. With $b$ cells and $s$ marked bits the cost is $`O(b(1+s))`$ with a uniform constant. Internal edges see exactly the same string. For the fresh reports use blocks of $`gD`$ physical cells, each holding $`ag`$ logical slabs. Send the success or failure bit and calibration fields first on block one. All orders and field sizes after success follow from the common header and layout.

I obtained the following costs for the [single-head procedures](https://github.com/amcnamara/research-complexity/blob/9052aef181ea0b6a82273c66452fa5a5f94412b2/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-folds/ports.md#the-fresh-strip-machine).

| Operation | Accounting through all signals |
|---|---|
| Calibration | Scanning the packed sample for translations and eliminating basis vectors fits $`O_{\sigma,g,\mu}(Q^{10}\mathrm{poly}(n))`$ steps. This is $`o(BD)`$ since $`Q^8/B\to0`$. A packet of $`O_{g,\mu}(Q\,\mathrm{poly}(n))`$ header and basis bits can slide down the strip by adjacent copies, dropping data in segment order. The cost $`O_{\sigma,g,\mu}(BQ\,\mathrm{poly}(n))`$ is also lower order. |
| Toeplitz products | Each slab has its diagonal data installed in preparation. One parity sweep and a bounded number of row shifts and output sweeps per result bit cost $`O(D+D^2/g^2)`$ per slab. The bound needs no variable-size counter carried at every cell. |
| Group by argument | Within each of the $r$ stretches of length $`D/r`$ in a slab, stably split odd and even positions until a segment has one tagged first occurrence. Splits cost at most a fixed multiple of the squared segment length using a spare track and marked frontier. The squares sum to at most $`2(D/r)^2`$ per stretch. The same grouping serves every direction. |
| Form local sums | Each argument segment has length $`Q/r`$ and retains the order of the corresponding $v$ values. Scanning it once per possible representative with local counters and translated membership tests costs at most $`O_{\sigma,g,\mu}(Q^3\mathrm{poly}(n))`$ per slab over all segments and directions. Marks can be sent one direction at a time and scratch reused. This cost is $`o(D^2)`$. |
| Broadcast | Per logical slab the main count is at most $`D/g^2+p(k+1)D/r`$ bits. Each travels across $`gD`$ cells. Extra flagged entries cost $`O_{g,\mu}(Q)`$ bits per slab. Empty scans and moving or sending the common header cost $`o_{\sigma,g,\mu}(BD)`$ in total. |

All counts include holds. There are $`B/D`$ logical slabs. The leading terms for products, splitting and sending use fixed passes or charge all repetitions explicitly. Hence for a constant $`K_\sigma`$ independent of the current $g$ the total is at most

```math
K_\sigma BD f(g)+o_{\sigma,g,\mu}(BD),\qquad
f(g)=g^{-2}+r^{-1}+g\big(g^{-2}+p(k+1)/r\big)\longrightarrow0.
```

This step bound also bounds the work moves. The estimate holds for arbitrary suffixes, allowing the short failure branch.

### Selecting the list

Fix all $`c_T,w_T\gt0`$, then $`C_0\gt0`$ and $`h\ge2`$. Start with the empty index. At step $i$ choose $`g_i=2^{\ell_i}`$ for the current reader $`T_\sigma`$ so that

```math
g_i\gt 2^{18}\max(C_0,w_{T_\sigma})+2,\qquad K_\sigma f(g_i)\lt c_{T_\sigma}/2.
```

Append it to form the next index. Do this through step $h$. The machine of index length $`i-1`$ uses the prime $`\pi_i`$ at index $i$ and computes its current exponent as $`2+\nu_{\pi_i}(n/2)`$ on even $n$. On the common arithmetic progression

```math
n=2\left(\prod_{i=1}^h\pi_i^{\ell_i-2}\right)
\left(1+b\prod_{i=1}^h\pi_i\right),\qquad b=1,2,\ldots,
```

the last factor is one modulo each prime. All valuations hold exactly. All enabling tests, including $`g_i^{100}\le n`$, the band sizes, divisibilities and tape space, eventually hold for this finite list. The strict time margin and $`D\le Z`$ put every signal before its own floored budget for all sufficiently large such lengths.

Every fresh block has $`g_iD-1\ge\lceil w_{T_\sigma}Z\rceil`$ internal edges. A pass therefore sees an agreeing edge in **each** block. At this edge the fixed-length older fields agree and the remaining strings agree. The first block forces successful matching calibration. The others then parse identically. A later reader supplies all the older energies including those for $`g_i`$ at any of its own witnessing edges. No spatial alignment between readers is used. Two passes would force distance zero or distance greater than $`g_i D\gt C_0 Z`$. This proves (5).

## Individual pools from the actual placement of the suffix

I checked the pinned adaptation of the [fixed-list exchange](https://github.com/amcnamara/research-complexity/blob/95949b193d4b85e9cce483cfd5368cd45d61c6cb/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/joint.md#stop-each-reference-run). Two details matter. Choose the post-marker stop **before** choosing the shift or the records. Also charge full headers only on potential donor tiles, as in the [earlier accounting](https://github.com/amcnamara/research-complexity/blob/5ff904a471858efdd24643c9892bfe0625bf5b65/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-check-shared/review.md#header-accounting). The following direct argument avoids overloaded-tile estimates and the conditioning on other machines' inputs.

**Constants and tiles.** For each reader choose an integer $R$ sufficiently large to cover its description, bits per state and symbol, $a$, $d$ and fixed record constants. Choose these individually before selecting any list. Set

```math
w_T=1,\quad c_T=2^{-21}R^{-20},\quad W=\lfloor D/R^8\rfloor,\quad
M=aW,\quad P=\lfloor c_T BZ\rfloor .
```

Eventually $`W\ge D/(2R^8)`$, so $`P\le BW/(4R^{12})`$ by $`Z\lt2^{18}D`$. Both $W$ and $M$ are of order $Z$ for this reader, and $`M\le D\le Z`$. Apply the first assertion with these constants and $`C_0=33`$. Work on one selected reader at a sufficiently large length of that progression.

Observe from marker arrival through exactly $P$ work moves or an earlier halt. Average over all $W$ grid shifts relative to the data strip. Every move crosses one translated boundary, so one shift has at most $`P/W`$ grid crossings. Keep full tiles within single physical packets. Exclude the tiles containing the head at marker arrival and at the end of observation, including landings. Out of $`B/M`$ tiles up to rounding, at most $`2B/(aD)+4`$ are lost to packet ends and endpoints. In particular at least $`B/(2M)`$ remain for large $R$ and large lengths.

Each such tile holds $M$ actual suffix bits, in $a$ disjoint stretches of $W$ positions in distinct slabs. Different tiles have disjoint positions. The tile's initial contents outside these slots are fixed at this length. Erase incomplete endpoint chunks in each stretch when counting independent coordinates only. With at most $`\lfloor M/Q\rfloor`$ full chunks we see at least

```math
M-2aQ-d\binom{\lfloor M/Q\rfloor}{2}\ \ge\ 3M/4
```

different seed coordinates. Indeed $`2aQ/M\to0`$ for the fixed reader, and the collision loss divided by $M$ is at most $`da/(2R^8)`$. This argument handles even a very large fixed track count.

**Short records.** Give each retained tile its shift and index relative to the strip, ordered list of visits, visit count and total post-marker move count through the observation. Include entry and exit sides and states after crossing, and any terminal flags. An entry lands at a fixed end cell and an exit writes only on departure. The input is always the marker. Visits need no timestamps or separate durations. An empty list is allowed. The total number of visits is at most $`1+P/W`$. Header fields fit $`O(n)`$ bits since $`P\lt N^2`$ eventually. Tiles outside the strip need no descriptions. Thus the sum of record lengths is at most

```math
O\left(n(1+B/M)+R(1+P/W)\right)=o_T(B)+O(B/R^{11}).
```

Take $R$ large, then $n$ large. The sum is below $`B/32`$, leaving at least $`B/(4M)`$ tiles whose records use at most $`M/8`$ bits.

For a fixed short record take the set of distinct patterns on its $M$ slots across all original seeds realizing it. Even when the grid choice depends on the run, the record fixes the slots. Each pattern has unconditional probability at most $`2^{-3M/4}`$. If there are fewer than $`2^{M/2}`$ patterns, that record occurs on at most $`2^{-M/4}`$ of seeds. A union over binary strings of length at most $`M/8`$ excludes at most $`2^{1-M/8}=2^{-\Omega_T(Z)}`$. No independence of the different records is used.

**Actual replay at the specified stop.** On a remaining reference pick

```math
s=\lceil32Z/M\rceil,\qquad 32Z\le sM\le33Z .
```

There are enough short tiles since $`B/Z\to\infty`$. For each of $s$ tiles independently choose any recorded pattern and one realizing seed. Replace the corresponding suffix slots. The read of this word puts exactly the chosen contents on these tiles and the reference contents elsewhere, with the same marker head and state. This follows directly from the fixed copy schedule. The new word need not be planted.

Follow the reference order of visits. A replaced tile uses the visits of its realizing trajectory in local order. Its first visit starts with the chosen data. Each subsequent visit finds its own previous writes, since no other tile writes on landing. Matching entry and exit states and sides join the steps even between two adjacent replaced tiles. Untouched tiles, including excursions outside the strip and the final head tile, use reference steps. The marker never changes and there is no clock. This gives the deterministic trajectory on the new word. Every grid crossing has the reference state. The number of moves agrees in total because it agrees separately on each tile, though individual visits can differ in duration.

If the reference halted short of $P$, all these words would also halt accepting. They are distinct at the selected positions and number at least $`2^{sM/2}\ge2^{16Z}`$, exceeding the entire YES catalogue. The reference must therefore reach $P$ and the replay reaches it too. Any trailing stationary steps at that cut contribute no crossings. Stopping at an earlier horizon after building these records would be unjustified. The grid edges inside the strip hit every interval of $Z$ consecutive internal edges since $`W\le Z`$. They preserve even the unfiltered crossing states through the required stop.

Subtract at most $`2^{8Z}`$ YES words. Every remaining word is a distinct genuine NO changing at most $`33Z`$ positions. Finally take a union of the bad seed events for just the $h$ selected readers. This gives one exceptional set of mass $`2^{-\Omega(Z)}`$ for the list on the same progression. The pools can differ by reader. By (5) they are disjoint.

## Independent checks and scope

[Stops.lean](Stops.lean) proves `exactStop`, `weave`, `sameCost`, `replay` and `decodeBlock`. In the first four, a visit has at most one designated grid exit, on its last move. The theorems derive equality at the exact budget from the common tile order, each tile's local event list and **per-tile total** of moves. The continuations can be arbitrary. `decodeBlock` separates fixed-length older fields from the rest of a block broadcast using one hit. Different calls can use different edges. Lean 4.19.0 reports `propext` for `exactStop` and `propext` and `Quot.sound` for the others.

The pinned [Energy.lean](https://github.com/amcnamara/research-complexity/blob/9052aef181ea0b6a82273c66452fa5a5f94412b2/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-folds/Energy.lean) replayed the integer increment, energy, partner and distance lemmas. It reports `propext` and `Quot.sound` for `increment` and also `Classical.choice` for the remaining three. These formal checks have hypotheses. Realizing the records by actual machines, calibration, the Toeplitz and field arguments, the pool and probability estimates, and asymptotic quantifiers remain hand proofs.

[probe.py](probe.py) gives finite attempts to break both assertions.

* A scaled test at one argument outside a fixed calibration sample uses four slabs of four bits. For each of 16 seed rows take the XOR translates. Three readers have directions 1, 2 and 3 on two bits, each with its own fresh pair sums and a one-row parity check, and all earlier energies. The script actually packs the layouts, charges the lead-in and returns, sweeps the marked bits and tests the longest gap of disagreement. Of 11,136 comparisons at distances one through three, 128 passed one reader and none passed two. On the identity array each reader admitted four changes. Cutting the first message schedule halfway produced 32 double passes. Allowing gaps of width nine on that reader produced 64. Both relaxations miss the imposed coverage of complete blocks.
* Four tiles with correlated initial patterns use complementary extra moves on opposite sweeps. All 2,048 products over the eight reference seeds agree through the full stop, including 1,944 multiple-tile changes. Of these 2,048 products, 1,792 disagree at some shorter stop. A separate case makes the same crossing label arrive two moves late. This tests why clipping a previously matched observation is unsafe.
* There are 30 rounded tile-budget checks and 5,120 simultaneous valuation checks. The parent's `strips.py` and `tiny.py` also replayed, including 952,164 marked-region and shift cases and the increase in the toy minimum joint distance from 16 to 32. These tests neither label the toy arrays by actual MCSP nor simulate the large uniform search.

From the repository root with Lean 4.19.0 and sibling Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`, run

```sh
d=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-check-families
p=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-folds
rev=9052aef181ea0b6a82273c66452fa5a5f94412b2
for f in Energy.lean strips.py tiny.py
do
  git show "$rev:$p/$f" | cmp - "$p/$f" || exit 1
done
python3 -B "$p/strips.py"
python3 -B "$p/tiny.py"
f="$PWD/$p/Energy.lean"
(cd ../math && export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean) &&
 "$HOME/.elan/bin/lean" --trust=0 -j2 -t0 -DwarningAsError=true "$f")
python3 -B "$d/probe.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -j2 -t0 -DwarningAsError=true "../$d/Stops.lean")
node graph/github_math.cjs "$d/review.md"
node --test graph/test_markdown_math.cjs
```

## Comparison and remaining implication

[Sudan, Essential Coding Theory, problem 3(d)](https://people.csail.mit.edu/madhu/FT04/psets/ps2.pdf#page=2) asks for a Toeplitz generator meeting the Gilbert–Varshamov bound. Here a parity check needs short movable rows. The direct diagonal count gives the required guarantee. [Thistlethwaite's simultaneous splicing lemma](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L129-L142) uses a product of compatible donor choices. [Khanukov's record exchange and projection bound](https://github.com/khanukov/mcsp-adaptive-splicing/blob/c98b0f6e4bee36ea14909ed381137e19aa0bcef6/paper.tex#L99-L125) charges bad records before restricting seeds. Here compatibility is for one reader at its own move stop. The [earlier fixed-list theorem](https://github.com/amcnamara/research-complexity/blob/95949b193d4b85e9cce483cfd5368cd45d61c6cb/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/joint.md#quantifiers) can choose a smaller budget after learning the entire list. In (5) each budget is fixed before choosing the next member. This change in quantifiers is essential.

I searched program and historical records for one-tape crossings, splicing, common negative words, Toeplitz codes and folded energies. I checked the cited primary statements. Local historical and DOI vectors were stale. The offline graph covered S2AG CS v2 dated 2026-11-10, arXiv 316 through 2026-12-25 and Crossref to arXiv through 2026-07. Both citation directions resolved for the [journal MCSP paper](https://doi.org/10.1007/s00224-022-10113-9) with nine citing records and 41 references. S2AG did not resolve the [STACS version](https://doi.org/10.4230/LIPIcs.STACS.2021.23) or the two deposits [25138444](https://doi.org/10.5281/zenodo.25138444) and [25208675](https://doi.org/10.5281/zenodo.25208675). Priority remains open.

These witnesses have uncapped charged preparation and an exhaustive fallback. A time argument still needs to handle different crossing histories on the two verdicts or charge the cost of such machines separately. The test gives no fast rejecting computation.
