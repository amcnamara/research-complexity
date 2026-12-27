# One edit set preserves both motion guarantees

**Independent CHECK · [MOTION at 111510bc4](https://github.com/amcnamara/research-complexity/blob/111510bc41dfb3b1f7ecfb2fee0b2e0b6d991498/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion/field.md#L5-L56) · confirmed for the [assigned statement](../../results/tape2-check-joint.json).** The field construction and joint observation rule use the [free preparation and return test](https://github.com/amcnamara/research-complexity/blob/111510bc41dfb3b1f7ecfb2fee0b2e0b6d991498/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion/opposite.md). I reviewed only that combination.

| Part | Verdict | What is common |
|---|---|---|
| Planted YES | Confirmed | Every seed works, with either convention for constants. |
| Many nearby NOs | Confirmed | One set of $`O(SL)`$ allowable input positions for at least $`2^{2Z}`$ distinct negative completions of the same prefix. |
| Expensive read | Confirmed | Every selected NO reaches the same move threshold by marker arrival, including equality at that transition. |
| Cheaper read | Confirmed | All selected words, including the YES, agree on the read move count, span and a set of altered marker symbols. Both incident edges of each selected cell meet the return bound on every run. |
| Simultaneous clipped sum | Confirmed | The **same** family in the cheaper case also meets the clipped bound on the old span. Each execution uses its own actual crossings. |

I previously checked retention, common intervals and the paired-choice construction. I also knew parts of the supervisor's stopped comparison before the [freeze](../../results/tape2-check-joint.json). My main concern was that a negative completion might preserve a long scan but evade a specific location by reaching the two targets in a different order. I charge an edit for threatening **either endpoint** of a selected crossing and even a **neighbor** of a selected site. A single weighted selection then protects both lists, without asking the observer to stop at the same time on different words.

## Source and parameters

Take binary logs, $`N=2^n`$, $`S=\lfloor N^\mu\rfloor`$ for fixed rational $`0\lt\mu\lt1`$, $`L=\lceil\log S\rceil`$ and $`D=SL`$. Put $`M_0=n+S+2`$. With binary AND and OR, unary NOT, free inputs, fan-out, output selection and free constants, pad with dead gates to describe each YES table by $S$ instructions and an output. This gives the catalogue bound

```math
Z=\lceil\log(M_0(3M_0^2)^S)\rceil,\qquad
D\le Z=O(D),\qquad \#\mathrm{YES}\le 2^Z .
```

Allowing free constants upper bounds the catalogue with unit-cost constants too. Fix any eligible power of two $`2^{14}Z\le B\le N/2`$ and prefix $F$ whose zero extension has cost at most $`S/4`$. In increasing address order the last $B$ positions form one subcube with all upper address bits one. Use the field and lookup of the assignment there. Let

```math
t=\lfloor(\log D)/2\rfloor-8,\quad Q=2^t,\quad
d=\lceil4/\mu\rceil,\quad K=\lfloor Q/(2d)\rfloor,\quad h=KQ/2 .
```

Here $K$ is my grouping size. For large $n$, $`D/2^{18}\lt Q^2\le D/2^{16}`$, $`t\le\log B`$ and $`t/n\to\mu/2`$. The high suffix-address bits, in fixed padded blocks, give distinct formal polynomials of degree at most $d$ since at most $`\lceil n/t\rceil`$ coefficients are needed. The low $t$ bits give $x$ in the field of size $Q$. The entry is the independent seed coordinate indexed by $`(x,p(x))`$.

**Gate check.** Horner evaluation takes $`O_\mu(n^2)=o(S)`$ gates by binary convolution, fixed linear reduction and basis addition. XOR uses at most four gates. To look up the $`Q^2`$ seed bits take the largest power of two $`l\le L/2`$. Decode the low and high addresses to $l$ column and $`Q^2/l`$ row indicators, using shared prefix tests and negations. Compute all subset ORs of column indicators with at most one gate per nonempty subset. For each row mask one such wire and combine by OR. With $`l\gt L/4`$ this costs at most

```math
4Q^2/l+2l+2^l+O(L)\le S/4096+o(S).
```

One paid zero is harmless. Mask this output by the upper-address test and OR into the zero extension at additional cost $`O(n)`$. Thus every $Fy$ fits. The source does not depend on a decider.

**Projection check.** Each aligned chunk of $Q$ consecutive suffix bits uses $Q$ distinct coordinates. Two chunks overlap in at most $d$ by the root bound. For any $K$ specified chunks the number of distinct fair bits is at least

```math
KQ-d\binom K2\ge 3KQ/4\ge h,\qquad
D/(2^{21}d)\lt h\le D .
```

The last lower estimate uses $`K\ge Q/(4d)`$ eventually. A pattern there has original seed mass at most $`2^{-h}`$. The positions must be specified before applying this estimate. The proof below charges for specifying them adaptively.

## Observe the reference run

Fix a deterministic decider $M$ with finite control and alphabet, exact on **every completion** and any common configuration before the first suffix inspection, including the whole initial tape. The input is forward only with pauses and a permanent marker. Each step reads the two local letters, writes only at the work head and moves each head by at most one. There is no signal for time, position, resets or feedback. Drain early decisions in remembered states without work moves or writes. Use a stationary terminal verdict. The observer sends nothing to the machine.

Write $P$ for work moves through the advance to the marker, $V$ for the inclusive span of work positions during this read, $`A=1+\lfloor P/B\rfloor`$ and $`H_e`$ for post-marker crossings of edge $e$ through halt. Use a positive symbol width $g$ in bits. One choice of read threshold is

```math
c=1/(2^{40}gd),\qquad p_0=\lceil cB\sqrt D\rceil .
```

If the $`p_0`$-th move occurs before **or on** marker arrival, stop immediately after that move. If fewer than $`B/2`$ advances have occurred, vary the last $`3Z`$ bits. Even the next exposed symbol stays fixed. At least $`2^{3Z}-2^Z\ge2^{2Z}`$ resulting words are NO and have already incurred the read cost. Otherwise the record argument below applies at this read stop.

For $`P\lt p_0`$, take small fixed positive $`\delta,\eta,\lambda`$ and set

```math
r=\left\lceil\frac{\delta B}{\log(2A)}\right\rceil,\qquad
u=\left\lceil\frac{\eta D}{A}\right\rceil,\qquad
T=\lceil\lambda BD\rceil .
```

After the marker keep two running lists.

1. List cells different at marker arrival from the common initial tape as soon as both their incident edges have been crossed at least $u$ times since the marker. Include edges outside $V$ for this test. Break ties by position.
2. List moves across edges internal to $V$, retaining just the first $D$ per edge. Write $X$ for the length of this list so far.

Observe until **both** lists have reached lengths $r$ and $T$, or until acceptance if earlier. At this endpoint either the first count is at most $`r+1`$ or $`X\le T`$. A move can qualify at most two cells and add at most one clipped crossing. Use the last target reached, breaking a tie either way. At a halt missing a target, use the missed target. Only that one statistic needs to have a cheap description. We will protect *both* when choosing edits.

## Two types of substitution

The observed read fragment has $`p\le p_0`$ moves and has consumed at least half the suffix. Tile the line relative to the common start with width $`W=\lfloor h/(4096g)\rfloor`$. Let $C$ count tile crossings in this read fragment. If using the clipped statistic, let $J$ count the listed moves across tile boundaries internal to $V$. Choose one shift with

```math
C\le 2p/W,\qquad J\le 2X/W
```

when applicable. Average the sum of the counts divided by their respective means, omitting zero terms. This works because each edge is a boundary for exactly one shift. Since $`W\gt D/(2^{34}gd)`$ eventually and $`p_0\le 2cB\sqrt D`$, we have $`C\le B/(16Q)`$.

Assign each step to its departure tile, including a joint crossing and input advance. At least $`B/(2Q)`$ chunks have been read completely. At most $C$ of those have advances assigned to multiple tiles, since each such chunk contains a crossing between its first and last advances. The corresponding time intervals are disjoint. Use only the intact chunks to form groups.

* **Parts of one tile.** If a tile has at least $K$ intact chunks, cut its local read history immediately after each successive batch of $K$ chunks. Each complete part is a group, including *all* of its steps between cuts on that tile. Match the entire tile at the start and end of the part. Leave the incomplete tail and every post-marker visit on this tile with the reference.
* **Groups of whole tiles.** Pool the remaining tiles with intact chunks in spatial order, stopping each group once it has at least $K$ chunks. It has fewer than $`2K`$. Drop an incomplete last group. A group owns all read visits on all its tiles. Only groups of this second kind can change the marker tape.

This separation adapts my [earlier two-case test](https://github.com/amcnamara/research-complexity/blob/b0da71b40278269c5fb385cd4785a949ae98cabe/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-check-choices/review.md#two-kinds-of-disjoint-substitutions). Each tile of the first kind contributes at least its intact chunk count divided by $`2K`$. Thus the number $G$ of groups satisfies

```math
G\ge \frac{B/(2Q)-C}{2K}-1\ge \frac{B}{16h},\qquad
G\le \frac{B}{2h}.
```

The floor loss is covered even at $`B=2^{14}Z`$ since $`h\le Z`$.

## A short description for most groups

For each group give the stop and record types, shift, $p$, read endpoint state, position, cursor and exposed letter, tile identities and a list of $K$ intact chunk indices it owns. Record the read visits in order per tile, splitting at crossings, part endpoints and the read endpoint. Give state, relative work position, input cursor and currently held symbol at each port, and flags for crossings and endpoints. Include the **move count, minimum and maximum** work position on each visit including its landing. Neither durations nor absolute time appear. At an artificial stop a landing needs no further write or inspection.

Use fixed-size headers and counted lists. The ordinary read fields take $`O_M(n)`$ bits each, since $`p\le N^2`$ eventually and positions are relative to the start. Here subscripts on cost estimates allow dependence on the fixed machine. There are at most $`C+G+1`$ read visits across the records. The total price, including the two snapshots per complete part, is bounded by

```math
2gWG+O_M\big(n(C+G+1+KG)\big)=2gWG+o(B).
```

Indeed $`n/Q=o(1)`$ and $`K/h=2/Q`$. At a read stop nothing else is needed. Otherwise $`A\le1+c\sqrt D`$. At most $`2+(P+1)/W=O_{M,\mu}(AB/D)`$ tiles meet the read span, with total length $`O(AB)`$. Additional $`O_M(n)`$-bit headers per such tile cost $`o(B)`$ uniformly. The next records are needed only on whole tiles.

### If the site count is small

On each such tile include its two bounding edges when inspecting post-marker traffic through the observation endpoint. Of the edges with fewer than $u$ crossings, take the leftmost and rightmost as delimiters. If they are distinct the cells between them form an interior, otherwise use an empty interior. A visit to this interior starts at the marker or by an entry across a delimiter. Record the list of such visits in order, with sides, entry and leaving states, and endpoint flags. Include offsets for an interior start or terminal position. This covers an endpoint immediately after entering, even with no further step. A visit ending on a crossing owns the step writing the departure cell. The number of visits per interior is at most $`1+2u`$. Only the marker is held, so apart from the headers these lists cost

```math
O_M\big((1+u)AB/W\big)=O_{M,\mu}(\eta B)+o(B).
```

On the exterior send the exact differences at marker arrival from the common starting tape. Outside an interior, only the exterior cell adjoining either delimiter can have an incident low edge. With just one low edge its two endpoints are the only exceptions. With none there are no exceptions. Send these at most two symbols per tile separately. Every other exterior difference belongs to the first list. There are at most $`r+1`$ of them in total.

To test sparse location coding, partition each tile into blocks of length at most

```math
a=\lceil A\log(2A)/\delta\rceil
```

using full blocks and a possible last short one. Send a unary count per block and a fixed-width offset and symbol for each remaining exterior difference. The decoder knows the delimiters and $A$. There are $`O(AB/a+AB/W)`$ blocks in total. The cost is bounded by

```math
O_M\big(AB/a+AB/W+(r+1)(1+\log a)\big)
=O_{M,\mu}\big(\delta(1+\log(1/\delta))B\big)+o(B).
```

This allows the locations themselves to carry information. It works uniformly since $`\log a=O(\log(2A)+\log(1/\delta))`$ for small fixed $`\delta`$ and $`\log(2A)=o(B)`$.

### If the clipped count is small

Use the full marker snapshot on the at most two extreme tiles and wherever a bounding edge internal to $V$ has at least $D$ later crossings in the observed fragment. Every other whole tile has both bounding edges internal to $V$. Send its entire post-marker visit list through the endpoint in the same format as above. Outside the extreme tiles each raw snapshot costs at most $`gW\le D`$ and can be charged to a saturated boundary. Each boundary is incident to at most two tiles. Recorded entrances from a boundary with fewer than $D$ crossings are charged to those crossings. The only other start is the head at marker arrival. Including headers, the additional cost is at most

```math
2gW+O_M(J+1)+o(B)
\le 2gW+O_{M,\mu}(\lambda B)+o(B).
```

There is no time or distance charge for a post-marker excursion outside the represented regions.

### Count original seeds

In all cases the possible fixed snapshot terms satisfy $`2gWG+2gW\le Gh/1024`$. Since $`Gh\ge B/16`$, choose the three target constants small enough, then $n$ large enough, for total description length at most $`Gh/16`$. At least $`3G/4`$ descriptions have length at most $`h/4`$. Call these groups eligible.

Fix all problem parameters, the machine and the common preparation. For each short description collect the set of possible patterns on its $K$ specified chunks over **all** its occurrences on planted runs. If the set has size below $`2^{h/2}`$, the probability that this description occurs anywhere is at most $`2^{h/2}2^{-h}`$ by the projection bound. This is a bound for an event in the original seed space. It does not condition on the shift, path or choice of positions. There are fewer than $`2^{1+h/4}`$ possible short bit strings including all tags. Excluding their small-pattern events costs at most $`2^{1-h/4}=2^{-\Omega_\mu(D)}`$. From now on every eligible group offers at least $`2^{h/2}`$ patterns.

## Why replacements give actual executions

Choose any subset of eligible groups and one pattern for each. Find a planted occurrence of the corresponding description with that pattern and take its visits as the donor for the group. The following checks allow independently chosen donors.

* **Read.** Follow the reference order of visits. A replaced part starts and ends with matching tile contents. A whole tile starts with the common tape and its read visits remain in donor order. No outside step can write into the tile. A crossing writes only at departure. Control and landing coordinates match, including splits on a crossing. Form the new input from the letters consumed by the advances. Cursors match at the ports. A held letter through a chain of pauses agrees across every join up to its advance or the marker. At a read stop append the reference unconsumed tail, including any held symbol. This proves legality and preserves move counts and extrema on the observed read.
* **After the marker.** Substitute only the recorded interiors or whole tiles with visit lists. On every other cell the marker contents agree exactly, by the matched final snapshots or exterior differences. Keep the reference steps there. Within a replaced region replay its donor visits in local order. Its contents start at the donor's marker values and thereafter change only through those visits. Sides fix boundary landings and the states agree, including for adjacent substituted regions. An initial or final position inside is matched separately. This supplies a legal fragment through the corresponding endpoint, regardless of how long each visit takes.
* **Verdict.** A true accepting endpoint still accepts. An artificial stop merely ends the comparison. Determinism makes the fragment part of the actual execution on its new input. Its continuation is determined by the machine. The observer on the new run need not stop there, or even reach both original targets in the original order.

The proof uses all positions consumed by the chosen groups, including those outside the specified chunks. Restricting edits to just the chunk bits could invalidate the donor computations.

## Selecting a single family

When both targets were reached, mark the first $r$ listed cells and the first $T$ listed crossings. On a read stop or a halt missing a target there is no need to protect either list. Use zero charges for both in these cases and positive dummy denominators if necessary.

For each eligible group $i$, let $`e_i`$ count the input positions consumed by its read visits. A group of whole tiles has two further charges.

* $`s_i`$ counts marked sites for which the site **or one of its neighbors** is in the group.
* $`t_i`$ counts marked moves with **at least one endpoint** in the group, with multiplicity.

A part on a single tile has both charges zero, since it restores the tile and leaves its entire return unchanged. Disjoint read steps and unique ownership of whole tiles give

```math
\sum_i e_i\le B,\qquad \sum_i s_i\le 3r,\qquad \sum_i t_i\le 2T.
```

Let $b$ be the number of eligible groups and $`m=\lceil 8Z/h\rceil`$. Then $`b\ge 3B/(64h)`$ and $`m\le 9Z/h`$, giving $`Bm\le192Zb`$ and $`m\le b`$. Take the $m$ groups with smallest combined price $`e_i/B+s_i/r+t_i/T`$. Their total price is at most

```math
6m/b\le1152 Z/B\le1152/16384\lt1/8.
```

Thus at most $`1152Z`$ input positions can change. At most one eighth of each marked list is exposed. This selection occurs **before** choosing any replacement pattern. [Select.lean](Select.lean) proves the finite selection inequality for distinct group indices, with repeated or correlated prices allowed.

Every marked site outside the exposed set has the same altered symbol as on the reference at arrival, and both incident edges have both endpoints outside the varied whole tiles. Their reference crossings still occur. Likewise every unexposed marked move is present in every mixture. Its edge was selected at most $D$ times, so these surviving moves give a lower bound even after clipping the counts on the new run. The read span and move count are unchanged in the marker case.

The $m$ disjoint sets of specified chunks distinguish all pattern choices, yielding at least $`2^{mh/2}\ge2^{4Z}`$ different completions on a **single** allowed edit set. At a true halt before both targets this would give more accepted words than the entire YES catalogue. This rules out such a reference. At an artificial stop at most $`2^Z`$ mixtures are YES, leaving at least $`2^{2Z}`$ genuine NOs. Their full computations must extend the exhibited fragments.

Consequently in the expensive case each chosen NO has made at least $`p_0`$ moves by marker arrival. In the cheaper case each chosen NO and the original YES have exactly the same $P$ and $V$. They share at least $`7r/8=\Omega(B/\log(2A))`$ altered cells and each incident edge at each of these cells is crossed at least $`u=\Omega(D/A)`$ times on every run. Each also satisfies

```math
\sum_{e\ \text{internal to }V}\min(D,H_e)\ge 7T/8=\Omega(BD).
```

These two charges can use the same moves. All constants are uniform in eligible $B$ and $F$. The exceptional set is per fixed decider and preparation. The NO family and locations may depend on the reference and machine.

## Verification and limits

From the checkout root run

```sh
d=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-check-joint
python3 -B "$d/margins.py"
python3 -B "$d/coupled.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -t0 -j2 "../$d/Select.lean")
node graph/github_math.cjs "$d/review.md"
node --test graph/test_markdown_math.cjs
```

* **Integer estimates.** [margins.py](margins.py) tests both extremal eligible powers for $`\mu`$ equal to $`1/1009`$, $`1/2`$ and $`63/64`$ and two symbol widths. It brackets $Z$ tightly enough to certify the smallest power, includes a nonintegral threshold exponent product, and checks the rounded read stop and group budget.
* **Opposite labels on the same traces.** [coupled.py](coupled.py) uses a six-bit suffix address, 64 leading zero bits, seven circuit inputs and four gates. It enumerates all 29,983 YES tables, of which 1,954 have that prefix. A fixed finite control copies the suffix over a nonblank preparation, makes input-dependent excursions and later checks its stored copy. Each read record includes both held symbols, the moves and the extrema. The post-marker visits depend on the copied bytes. A final finite-control membership scan can decide exactly on every completion. This is a finite diagnostic outside the theorem's size range.
* **Results.** With eight marked sites and clipped targets 80 and 160, each reference and target supplied at least two distinct NOs on one chosen pair of tiles. The toy test requires half of each list to survive. Across 31,032 reference, target and NO triples, 15,491 changed both tiles, 704 shortened the observed return and 581 changed the target order. A separate read-stop check covered 108,920 combinations, including 5,374 stops during a hold and 1,904 on arrival. Counts are per trial. Omitting the move field allows a first byte `0xaa` from the repeated-byte YES to replace the first zero byte of the zero word. This gives a genuine NO, matches the held letters and extrema, and adds two moves. Equal move counts alone can also hide different extrema.
* **Formal scope.** `JointCheck.cheapest` and `JointCheck.jointChoice` use only `propext` and `Quot.sound` in Lean 4.19.0. I also reran the pinned parent's `opposite.py`, `joint.py`, `Paid.lean` and `Return.lean`. Their reported checks passed. The printed parent axioms are contained in `propext`, `Classical.choice` and `Quot.sound`. The correspondence to actual machines, source construction, coding estimates and probabilistic proof above are handwritten.

### Attribution and remaining question

The [supervisor's chronology](https://github.com/amcnamara/research-complexity/blob/9c978c159486939e268a5cf863e9a3dd01cb312a/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/reports/2026-12-27-162942-motion-attribution.md) identifies the overlap with the stopped rejection argument. [Thistlethwaite, Theorem 1 and simultaneous splicing](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L868-L937) and [Khanukov, v1.0.2, local projection and record argument](https://github.com/khanukov/mcsp-adaptive-splicing/blob/c98b0f6e4bee36ea14909ed381137e19aa0bcef6/paper.tex#L57-L185) are close method comparisons. Their accepting-computation arguments do not by themselves locate common paid cells on nearby negative words. The proof here does not assume either time theorem. Searches used the programs index, partial S2AG CS v2 of November 10, 2026 and arXiv metadata through December 25. Local vectors were partly stale and recent deposit citations incomplete. Priority remains open.

The common preparation may cost arbitrarily much. A high read cost of order $`B\sqrt{SL}`$ already meets the first alternative. I found no implication for a prescribed negative column, an efficient way to generate the nearby negatives, or a larger unconditional time exponent. An immediate rejecting branch would also defeat any transfer to the shortest rejecting path of a nondeterministic machine. The [update obligation](../../../../../../OBLIGATIONS.md) beyond the stated alternative remains open.
