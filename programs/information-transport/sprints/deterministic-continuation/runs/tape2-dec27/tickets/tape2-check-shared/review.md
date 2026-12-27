# One negative completion for all the stopped runs

**CHECK · confirmed for the [assigned law](../../results/tape2-check-shared.json).** I checked the [growing-list theorem at 95949b193](https://github.com/amcnamara/research-complexity/blob/95949b193d4b85e9cce483cfd5368cd45d61c6cb/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/joint.md#L5-L33) of SOURCE against the isolated statement. The [supervisor's report](https://github.com/amcnamara/research-complexity/blob/75a39f9cfe6fc9a15a42f7bf131460490ac71056/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/reports/2026-12-27-165626-fixed.md#L79) identifies that revision. The default pin contains `joint.md` alone. Later versions and other transfers are outside this verdict.

| Question | Verdict |
|---|---|
| One law and full YES marginal | Confirmed. For each length and list, a function of the uniform seed chooses a genuine NO within $`33Z`$ bits, even on the exceptional seeds. |
| Simultaneous event | Confirmed. One set of excluded seeds of mass at most $`2^{-\Omega(Z/r^{11})}`$ covers the entire list. The two alternatives may differ across machines on the same pair. |
| Read cost | Confirmed. If the YES reaches $`rB`$ moves by arrival, so does the NO. A tie on the final advance belongs here. |
| Later cost | Confirmed. Otherwise both have exactly the same read cost below $`rB`$, then both make at least $`\lfloor B\lfloor Q^2/r^8\rfloor/r^{12}\rfloor`$ further moves. |
| Fixed list | Confirmed. Choose a sufficiently large constant $r$ covering the list and strictly above the fixed linear cap. Then the second case costs $`\Omega(BZ)`$ and the exceptional mass is $`2^{-\Omega(Z)}`$. |

I reused the CHECK session. Before the [freeze](../../results/tape2-check-shared.json) I had reviewed last-bit retention, interval and paired-choice results and the one-machine joint bound. I knew the polynomial projections, stopping rule, splicing and catalogue argument, and had seen earlier supervisor work on rejection. My test was to force different partitions and different stopping cursors. Two machines can each admit hundreds of nearby negatives in a finite test while admitting **none together**. I therefore rebuilt the argument using an explicit encoding of the bad seeds and a separate selection lemma. I found one bookkeeping point about which tile headers to count, detailed below.

## Setup and counting

All logarithms are binary. For fixed rational $`0\lt\mu\lt1/8`$ let

```math
N=2^n,\quad B=N/2,\quad F=0^B,\quad S=\lfloor N^\mu\rfloor,\quad
L=\lceil\log S\rceil,\quad Z=SL,\quad Q=2^{\lfloor(\log Z)/2\rfloor-8}.
```

Here $Z$ sets the scale, with $`8Z`$ used as the log catalogue bound. In increasing address order the high bit selects the suffix. The low $`\log Q`$ bits give $x$ in the prescribed polynomial basis. Fixed padding of the other suffix-address bits gives distinct polynomials $p$ of degree at most $`d=\lceil4/\mu\rceil`$ eventually because $`(\log Q)/n\to\mu/2`$. A chunk consists of all $Q$ values $`U_{x,p(x)}`$ for one $p$. Its coordinates in the uniform $`Q^2`$-bit seed are distinct. Two chunks have at most $d$ common coordinates by the root bound.

**Every seed gives YES.** Binary AND, OR and unary NOT suffice for field evaluation in $`O_\mu(n^2)`$ gates by Horner evaluation with binary convolution and fixed linear reduction. For the lookup use the largest power of two $`\ell\le L/2`$. Decode $`\ell`$ columns and $`Q^2/\ell`$ rows by shared prefix tests, precompute subset ORs of the columns, AND each row with its wired subset and OR those outputs. This uses free primary inputs, unrestricted sharing and a free output choice. The cost is at most

```math
4Q^2/\ell+2\ell+2^\ell+O(L)\le S/4096+o(S)
```

because $`\ell\gt L/4`$ and $`Q^2\le Z/2^{16}`$. The extra AND with the high bit and a paid zero fit. Propagating constants on nonconstant outputs, and using at most one gate for a constant, gives the same decisions for either convention. Allowing free constants and padding with unused gates gives an upper bound on the number of YES tables under either convention. For $`w=n+S+2`$ this is $`w(3w^2)^S\le 2^{8Z}`$ since $`\log w\le L+1`$ eventually.

**Order of choice.** Fix the first $r$ descriptions and keep the deterministic exact deciders specified in the question, with at most $`2^r`$ states and work symbols each after normalization. This can be a noncomputable selection. Define

```math
W=\lfloor Q^2/r^8\rfloor,\qquad V=r^3 W,\qquad
H=Q\lfloor W/(r^3Q)\rfloor,\qquad D=\lfloor BW/r^{12}\rfloor .
```

All estimates below hold for $`r_0\le r\le n`$, with $`r_0`$ a sufficiently large constant depending on $`\mu`$, and uniformly for sufficiently large $n$. Indeed $`Z/2^{18}\lt Q^2\le Z/2^{16}`$. Both $Q$ and $`B/Z`$ dominate every polynomial in $n$. Thus $`H\ge W/(2r^3)`$, $`V/H\le2r^6`$, $`H\ge Z/(2^{20}r^{11})`$ and $`D\ge BZ/(2^{20}r^{20})`$ eventually. The floors matter only in the exact thresholds.

## Which fragments can be joined?

Each deterministic decider is exact on every valid input. It starts with one blank two-way work tape and a separate pausable forward input. A step inspects both letters, may rewrite only the current work cell, moves the work head at most one cell and consumes zero or one input letter. There is one verdict. Its entire configuration just after advancing off $F$ is common across all suffixes. This includes arbitrarily much preparation paid separately. Record coordinates relative to the head at this cut. There is no input inspection past the cut yet, length advice, feedback, external clock, reset or position signal. Drain any early decision in remembered states without further work motion or edits.

For each reference stop at the $`rB`$-th work displacement during suffix reading, with priority through the transition to the permanent marker. If there is no such stop, observe through the earlier of the $D$-th later displacement and halt. Tag a halt short of the later target as actual acceptance. The observing rules send no signal. On a truncated read protect any exposed unconsumed letter. The stops can have completely different input cursors.

Tile each work line at width $W$ with its own shift. An edge is on a boundary for one shift. Average the sum of read and later crossing counts normalized by $`rB/W`$ and $`D/W`$ respectively. A shift gives at most

```math
X=1+\lfloor 2rB/W\rfloor,\qquad Y=1+\lfloor 2D/W\rfloor
```

visits in the two phases respectively, counting a final landing even if no step follows. Assign each advance, write and crossing to the departure tile. Split at the marker. Resolve all choices in fixed orders.

* During reading store the tile, shift, machine, ordered visits with states, positions, cursors, held symbols, directions, offsets, endpoint flags and displacement counts. Cursors specify the intervals consumed. A cut inside a visit creates two ports. All positions and move counts fit in $`O(n)`$ bits since $`rB+D\le N^2`$ eventually. Absolute positions before the cut play no role.
* After arrival only the marker is read. Use entry and exit states, sides and flags per visit. Give offsets at a start or stop inside a tile and **one total** later displacement count per recorded tile. A boundary crossing determines the landing inside the next tile. Each ordinary later visit takes $`O(r)`$ bits. No durations or stationary step counts need encoding.

To replay a whole tile, replace its visits in local order by those from a planted run with the same record. In the reference chronological order, each next visit has its prescribed control and landing. The tile initially agrees with its donor, and only its own visits write there. It therefore has its donor's tape at each visit, including across the marker. A transition crossing out writes only at departure. The independent choice for the adjacent tile remains valid. If just a portion of the read history is replaced, match the whole tile at its two local cuts instead. This restores the reference tape at the end of the portion, including when another portion begins immediately.

Within each reading visit take the consumed string from its owner. Across a chain of holds the port letters agree up to the advance. In particular a held bit at a boundary that is later changed cannot invalidate a fixed visit. The port equality already forces that bit to agree. Append the designated unread tail. This constructs legal single-head histories on the specified words, with each observed displacement total preserved. A true accepting endpoint still accepts. An artificial endpoint may be reached at a different step, but determinism makes this fragment part of the actual run. Replaying a costly guessed branch would not establish a shortest rejecting-path bound.

## Count bad seeds by deleting coordinates

I used one direct counting argument twice. For $`M=V`$ or $`M=H`$, suppose a descriptor of at most $`\lfloor M/16\rfloor`$ bits specifies **where** to read a pattern and any side values. Their values need not be in the descriptor. From the descriptor alone choose $`t=\lfloor3M/4\rfloor`$ distinct seed coordinates recoverable from the pattern and absent from the side positions. A bad occurrence offers fewer than $`2^{M/2}`$ patterns among planted seeds having this descriptor and the reference side values.

For each seed with any bad occurrence choose just one offending descriptor. Encode the seed using three items.

1. The descriptor from fewer than $`2^{1+\lfloor M/16\rfloor}`$ possibilities.
2. All $`Q^2-t`$ bits outside the chosen coordinates, in order.
3. The rank of the pattern among those offered for the descriptor and side values, in at most $`\lceil M/2\rceil`$ bits.

The second item determines the side values. The third recovers the missing bits. No side-value count enters this injection. Dividing by the original $`2^{Q^2}`$ seeds gives at most

```math
2^{1+\lfloor M/16\rfloor+\lceil M/2\rceil-\lfloor3M/4\rfloor}
\le 2^{-M/8}
```

for large $M$. The descriptor may be picked after all histories are seen. This avoids assuming a uniform conditional law after observing a record. [Fibers.lean](Fibers.lean) proves the finite count as `SharedFibers.adaptiveBound`, allowing descriptor-dependent deleted positions, arbitrary side alphabets and overlapping possible descriptions. Its three factors count descriptor choices, remaining strings and pattern indices.

## Exclude repeated use of a tile for too much input

Here the side string is empty. In one machine let $v$ count suffix advances assigned to a tile, $a$ its read visits. For $`v\ge V`$ divide its local read history into full portions of $V$ advances and a remainder. Across this machine there are at most $`B/V`$ full portions, with at most $`2(X+B/V)`$ visits after cuts. Keep for this test a portion having at most $`V/(16Q)`$ visits. Record the read ports and both local snapshots. This takes at most

```math
2rW + O\big(n(1+V/Q)\big) \le V/16
```

bits, since $`2rW/V=2/r^2`$ and $`n/Q=o(1)`$. Identifiers and tags are included. Each consumed interval loses at most two incomplete chunks. Complete chunks thus give at least $`7V/8`$ positions with at least $`7V/8-d(V/Q)^2/2\ge 3V/4`$ distinct coordinates by $`V/Q^2\le r^{-5}`$. The code with $`M=V`$ applies across the whole list.

Outside this event each retained portion offers at least $`2^{V/2}`$ patterns. Within a single machine they can all vary independently. At the end of the observed read the entire configuration is restored, and we keep the reference unread suffix. This works even if the read stopped during a hold. The continuation accepts by determinism. All resulting inputs are different for different pattern tuples and all are YES. Hence at most $`16Z/V`$ such portions are possible on that reference for that machine.

Any other full portion costs fewer than $`16Q`$ advances per visit on average. Including remainders at most doubles the full-portion count of advances on these tiles. On tiles with $`v\lt V`$ but $`a\gt V/Q`$, charge $Q$ advances per visit. The following upper bound on discarded advances over all machines is therefore sufficient.

```math
R=r\Big(2\big(16Z+32Q(X+B/V)\big)+QX\Big)=o(B).
```

This is uniform since $`r\le n`$, $`Q/W=O(r^8/Q)`$ and $`B/Z`$ dominates all polynomial factors. The argument rules out the adverse layout which repeatedly scans a short strip while assigning too many fresh letters to it.

## Find intervals all machines can use

Partition the suffix into length-$H$ intervals aligned with chunks. Lose less than $H$ for the tail. For each machine discard the interval of an exposed unconsumed letter, if any. This removes every interval straddling a read stop. Discard an interval if its advances use several tiles of any one machine. Such an interval needs a boundary crossing between advances, disjoint in time from those for other intervals of that machine. The loss so far is at most

```math
(r+1)H + r(X-1)H \le (r+1)H + 2B/r .
```

Each remaining interval is entirely beyond the exposed letter or wholly consumed on one tile, separately in each machine. For a discarded tile the entire interval is already charged in $R$. The surviving tile has $`v\lt V`$ and $`a\le V/Q`$.

### Header accounting

For interval $J$ record its index and for each machine either an unread flag or the complete tile record through its stop. **Count full headers only for tiles visited in the read.** This is the relevant meaning of [the whole-tile sum](https://github.com/amcnamara/research-complexity/blob/95949b193d4b85e9cce483cfd5368cd45d61c6cb/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/joint.md#L97-L113). A tile first reached after the marker is never a donor tile. Keep its history on the reference, including all its crossings back to replaced tiles. Include all visits of a recorded tile, even if no input is consumed during a visit.

This distinction matters at fixed $r$. A straight later sweep can visit order $`D/W`$ new tiles. A fixed-width $`\Theta(n)`$-bit header on every one of them would cost order $`nD/W`$, which need not be $`o(B)`$. The joint records require no such headers.

Concretely $`192n`$ bits per read visit or header suffice for large $n$. There are fewer than forty integer or flag fields of width at most $`2n+3`$, including signed positions, machine and shift, phase counts, cursors, marker and terminal offsets, two states and held letters. After arrival $`16r`$ bits per visit suffice for two states, sides and flags. A surviving tile has at most $`V/H`$ candidate intervals. An upper bound on the sum of all joint descriptor lengths is

```math
C=192nr\lfloor B/H\rfloor
+ (V/H)r\big(384nX+16rY\big)
=o(B)+O(B/r^4).
```

Indeed $`Y\le1+2B/r^{12}`$ and $`V/H\le 2r^6`$. Every read term divided by $B$ tends uniformly to zero. Discarding descriptions longer than $`H/16`$ costs at most $`16C`$ positions. First take $`r_0`$ large for the $`2/r`$ and $`O(1/r^4)`$ terms, then take $n$ large for the uniform remainders. At least $`B/(2H)`$ intervals remain.

### Keep the other letters fixed

For a fixed short joint descriptor let $E$ be the union of all input positions **outside** $J$ consumed by its recorded tiles. Cursors identify these positions independently of the actual letters. Each such tile meets at most $`v/Q+2a\le3V/Q`$ chunks. Every chunk used on $E$ is different from every chunk of $J$, since $J$ contains whole chunks.

Count both positions of any collision within $J$, and charge each collision with a side chunk to its position in $J$. At least

```math
H-d(H/Q)^2-3drHV/Q^2\ \ge\ 3H/4
```

positions are unique in $J$ and avoid every seed coordinate used on $E$. Indeed $`H/Q^2\le r^{-11}`$ and $`rV/Q^2\le r^{-4}`$. Use the code above with $`M=H`$. Outside the two events, of total mass at most $`2^{-V/8}+2^{-H/8}\le2^{1-H/8}`$, **every** surviving interval offers at least $`2^{H/2}`$ patterns with the same joint record and all the original side values. One witness seed for a pattern works across the whole list. This argument includes intervals unread by everyone, with empty side set.

### Combine without conflicts

Select an interval and delete all candidates sharing a consumed tile with it in any machine. One choice removes at most $`1+rV/H`$ candidates including itself. So we can select

```math
m=\lceil32Z/H\rceil\le\frac{B}{2(H+rV)}
```

since $`rV/H\le2r^7`$, $`H\le Z`$ and $`B/Z`$ dominates every polynomial in $n$. Give each selected interval one of its offered patterns independently of the others. The donor seeds need not be consistent on the whole table. Their witnesses serve **different tiles within each machine**. Each such tile consumes the original letters outside its assigned interval. In each machine keep the reference for all other tiles. An interval unread in that machine changes only the unobserved tail beyond the protected exposed letter. The port argument therefore realizes these exact same new words in all machines.

There are at least $`2^{mH/2}\ge2^{16Z}`$ distinct words, with one common allowed edit set of size at most $`mH\le32Z+H\le33Z`$. If any cheap-reading reference halted short of $D$, all of them would be accepted by this decider, impossible by the catalogue. Every read stop thus certifies the expensive case and every remaining stop certifies the equal cheap reads and both later costs. No machine is being asked to decide only on the planted family.

For each remaining seed use the first NO in the sorted common list. On either exceptional event permit arbitrary changes to the first $`33Z`$ suffix bits instead. This also beats the catalogue since $`33Z\le B`$ eventually. [Common.lean](Common.lean) proves the finite implication `SharedCheck.commonNegative` using distinct pool entries and a catalogue containing all accepted words. The choice depends on the seed and the list as a whole. Sampling the original seed and applying this function preserves its exact uniform marginal. There is no conditioning on a cheap read.

For any diverging schedule $`r(n)\le n`$ the list eventually includes every particular fixed decider. For a prescribed finite list take a constant $r$ at least $`r_0`$, above the fixed linear read coefficient and large enough for every enumeration index and both normalized widths. This changes the law. The growing-list conclusion gives no uniform positive constant multiplying $`BZ`$ across all fixed machines.

## Verification and limits

From the checkout root run

```sh
d=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-check-shared
python3 -B "$d/masks.py"
python3 -B "$d/counts.py"
(cd lean && for f in Common Fibers; do
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -t0 -j2 "../$d/$f.lean" || exit
done)
node graph/github_math.cjs "$d/review.md"
node --test graph/test_markdown_math.cjs
```

* **Adverse layouts.** [masks.py](masks.py) enumerates the 872 YES tables on five inputs with three gates, including 90 with the first 16 bits zero. A fixed finite control at this length can classify via a reverse scan of a forward copy. Selected ones add a right-left detour on a hold. On the zero reference every cheap read must stay at 16 moves. Complementary masks respectively allow 242 and 248 genuine NOs but jointly force all bits to stay zero. This is a control for the quantifier error outside the size and state regime. For three overlapping masks, 83 references have a common NO, with 36 mixing the alternatives. Seven fail the chosen later threshold already on the reference. Of 196,608 individual reads, 4,144 hit the cap on a hold, 640 on an early advance and 8,432 on arrival.
* **Adaptive selection.** [counts.py](counts.py) enumerates $`2^{16}`$ seeds over the field of order four. The chunk with polynomial $c$ has side chunks $`c+1`$ and $`c+x`$. Its three private bits are all zero on 8,192 seeds for a fixed $c$. Allowing any $c$ raises this to 27,120. Keeping the other thirteen bits and the choice of $c$ gives 32,768 codes. The test also checks integer margins at $`\mu=1/9,3/25,1/257`$, each at $`r=128,129,\lfloor n/2\rfloor,n`$. The first exponent product is nonintegral. These examples supplement the uniform estimates.
* **Formal coverage.** Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound` for the two selection declarations and the adaptive count. The circuit construction, projections, correspondence to actual visits, record costs, greedy packing and asymptotic estimates are handwritten. The pinned parent is a hand proof.

### Prior work and scope

[Thistlethwaite's simultaneous multi-window splicing lemma](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L868-L937) gives a product for one accepting computation. [Khanukov v1.0.2](https://github.com/khanukov/mcsp-adaptive-splicing/blob/c98b0f6e4bee36ea14909ed381137e19aa0bcef6/paper.tex#L38-L65) fixes a YES distribution with exceptions per machine. A union bound for that list could handle exceptional seeds but would not produce the same negative. These are method comparisons. The proof above assumes neither time theorem. I checked the program index, the paper sources, S2AG CS v2 of November 10, 2026 and arXiv metadata through December 25. The recent deposits had incomplete citation coverage. Priority remains open.

The local precedents are the [field source](https://github.com/amcnamara/research-complexity/blob/111510bc41dfb3b1f7ecfb2fee0b2e0b6d991498/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion/field.md#L5-L20), [single-machine stopped exchange](https://github.com/amcnamara/research-complexity/blob/111510bc41dfb3b1f7ecfb2fee0b2e0b6d991498/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion/opposite.md#short-local-records) and [joint partition for an earlier scan](https://github.com/amcnamara/research-complexity/blob/6bd4a3e1cee00c44ef095573358437ef8490460d/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/reports/2026-12-27-162350-columns.md#fixed-pairs-and-joint-guarantees). The present conclusion concerns the [source obligation](../../../../../../OBLIGATIONS.md). It supplies no efficient sampler, prescribed erroneous column, shared physical locations across machines or larger unconditional time exponent. The remaining distributional question is whether one law can keep a positive constant fraction of $`BZ`$ for each fixed cheap reader, with constants allowed to depend on that reader.
