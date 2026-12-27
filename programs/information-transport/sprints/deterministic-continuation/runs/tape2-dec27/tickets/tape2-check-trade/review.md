# One nearby negative across different read budgets

**CHECK · confirmed.** The [assigned claim](../../results/tape2-check-trade.json) holds at [SOURCE's tradeoff (3)](https://github.com/amcnamara/research-complexity/blob/00a6203de16fc16c67f955a248179fc6786e8963/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/trade.md#L5-L27), including the unconditional conclusion for the largest permitted $t$. The default pin is `00a6203de16fc16c67f955a248179fc6786e8963`. I checked the parts of [joint.md](https://github.com/amcnamara/research-complexity/blob/00a6203de16fc16c67f955a248179fc6786e8963/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/joint.md#L35-L148) used there. This verdict excludes `spans.md`, other pair laws and later changes.

| Claim | Finding |
|---|---|
| Pair law | For each schedule one law preserves all uniform seeds, with genuine opposite labels and distance at most $`33Z`$ on every draw. |
| Common event | Except on seed mass at most $`2^{-H/16}`$ eventually, every included decider meets its own alternative on the same pair. |
| Read threshold | On reaching $`R_i`$ by marker arrival, including a tie, both reads cost at least $`R_i`$. |
| Below the threshold | The reads agree exactly. Both later costs reach $`D_i`$. |
| Largest $t$ | For each fixed exact decider, each of the two executions costs $`\Omega_{i,\mu}(B\sqrt S)`$ moves from the cut, off mass $`2^{-\Omega_\mu(n\sqrt S)}`$. No read cap is needed. |

**Exposure and method.** This CHECK session had already reviewed last-bit retention, common intervals, paired choices, the single-machine joint bound and the [earlier list law](https://github.com/amcnamara/research-complexity/blob/5ff904a471858efdd24643c9892bfe0625bf5b65/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-check-shared/review.md). I knew the field source, stopped exchange, side-coordinate argument and earlier supervisor comparisons. The [freeze](../../results/tape2-check-trade.json) records this. The pinned `joint.md` has the same bytes as at `95949b193`. The new risk is how often each tile record must be repeated when the read cap grows. I chose a second tiling before opening `trade.md` and checked both with the same integer inequalities.

## Quantifiers and the two scales

Use binary logs. Take $`N=2^n`$, $`B=N/2`$, $`F=0^B`$, fixed rational $`0\lt\mu\lt1/8`$, $`S=\lfloor N^\mu\rfloor`$, $`L=\lceil\log S\rceil`$ and $`Z=SL`$. Define

```math
Q=2^{\lfloor(\log Z)/2\rfloor-8},\qquad
t\to\infty,\quad 1\le t\le Q/\sqrt n,\qquad H=Q\lfloor Q/t\rfloor .
```

An integer schedule $t$ fixes the law at each length. Use the padded enumeration in the question. Keep exact deterministic deciders on the full domain, with index $`1\le i\le n`$, at most $`2^i`$ states and work letters each after normalization, and $`j^{13}\le t`$ for $`j=Ci`$. The constant $C$ is fixed independently of the schedule, length and individual decider. The law may use this entire semantically filtered list. No recognition procedure for that list is required.

Write $`P^\pm`$ for the displacements from the cut through marker arrival and $`T^\pm`$ for the displacements thereafter through halt. The cut is after advancing off $F$ before inspecting the next symbol. Each machine actually starts from blank. All prior work counts separately and has no cap. Set

```math
R_i=\lfloor Bt/j^{12}\rfloor,\qquad D_i=\lfloor BH/j^{10}\rfloor .
```

The following bounds expose where the upper limit on $t$ enters.

```math
Z/2^{18}\lt Q^2\le Z/2^{16},\qquad
Q^2/2\le tH\le Q^2,\qquad nt^2\le Q^2,\qquad nt\le 2H .
```

For $`n\ge2`$ this gives $`H\ge t`$ and hence $`D_i\ge R_i\ge Bj`$ whenever included. In particular the two alternatives imply that each run individually pays at least $`R_i`$ from the cut. At $`t=\lfloor Q/\sqrt n\rfloor`$, $`L\sim\mu n`$ gives $`t=\Theta_\mu(\sqrt S)`$ and $`H=\Theta_\mu(n\sqrt S)`$. Every fixed exact decider eventually qualifies. Its two thresholds then have orders $`B\sqrt S`$ and $`Bn\sqrt S`$ with constants depending on the index and exponent. This argument neither adds costs from different words nor conditions the probability estimate on a cheap read.

## Source, histories and replay

The last $B$ positions form the subcube with high bit one. In increasing binary address order, interpret the low $`\log Q`$ bits as $x$ in the fixed polynomial basis over the binary field of order $Q$. The remaining suffix bits of the address give the coefficients of $p$ in consecutive field words. A chunk consists of the $Q$ consecutive entries $`U_{x,p(x)}`$ for that polynomial. The fixed padding gives distinct polynomials of degree at most $`d=\lceil4/\mu\rceil`$ eventually, since $`(\log Q)/n\to\mu/2`$. Each chunk uses $Q$ distinct seed bits. Any two share at most $d$ by the root bound. All $`Q^2`$ seed bits are independent and fair.

Horner evaluation with binary products and fixed linear reduction takes $`O_\mu(n^2)`$ gates. For lookup let $`\ell`$ be the largest power of two at most $`L/2`$. Decode $`Q^2/\ell`$ rows and $`\ell`$ columns by shared prefix tests, form all column subset ORs once, mask one wired subset per row and OR those outputs. The cost is at most $`4Q^2/\ell+2\ell+2^\ell+O(L)\le S/4096+o(S)`$. The AND with the high bit and a paid zero fit. This uses binary AND and OR, unary NOT, free inputs, sharing and output selection. Propagate constants for nonconstant functions. Constants themselves cost at most one. With $`w=n+S+2`$, padding by unused gates gives at most $`w(3w^2)^S\le 2^{8Z}`$ full YES tables even with free constants.

Each local step inspects the current work and input letters, writes only at the single work head, moves it by at most one on the two-way line and consumes zero or one forward input letter. There is no reset, clock, position signal, advice, length or feedback. Drain early verdicts without edits or displacements. Each machine has its own common configuration at the cut across all seeds. Stop the reference at displacement $`R_i`$ of the read if reached, giving the last advance priority. Otherwise observe the complete read and then stop at $`D_i`$ later moves or an earlier accepting halt. The observer has no effect on the run.

Tile the tape relative to the cut head at width $`W_i`$. By averaging over one period of shifts, each edge is a boundary once. Minimize the sum of the two crossing counts divided by $`R_i/W_i`$ and $`D_i/W_i`$. Its mean is at most two. The resulting counts are bounded respectively by

```math
X_i=\lfloor2R_i/W_i\rfloor,\qquad Y_i=\lfloor2D_i/W_i\rfloor .
```

Record ordered visits per tile, splitting at marker arrival. Use the departure cell for every write, displacement and input advance. During reading match states, sides, positions, input cursors, held letters, flags and moves per visit. Count any landing at a stop even if no step follows. After arrival the permanent marker suffices, so keep states, sides and flags per visit, with a single later displacement total per recorded tile. Store interior start and end offsets in the header. Head positions relative to the cut and displacement counts are bounded by $`R_i+D_i\le N^2`$ eventually. No absolute position or running time from the zero prefix is encoded.

On replacing a whole tile, replay the donor visits in their original local order, keeping the reference order across tiles. Only those visits write the tile, so each starts on its donor's contents, including across marker arrival. Ports give the next control and landing. Match currently held symbols through chains of pauses up to consumption or the protected stop letter. The consumed strings form the new input, with any unobserved tail supplied separately. For a portion of a tile's reading history, also match the two full tile snapshots at its local cuts. This restores its tape for later visits. These inductions preserve displacement totals without demanding equal durations. Determinism places the resulting fragments on the actual executions. Exact acceptance on a genuine terminal fragment forces a YES word.

## A budget that works for either tiling

The pinned proof uses $`W_i=\lfloor Q^2/j^8\rfloor`$. My independent choice was $`W_i=H\lfloor t/j^7\rfloor`$, keeping all widths multiples of $H$. Set $`V_i=j^3W_i`$ and $`a_i=\lfloor V_i/H\rfloor`$. For either choice, inclusion and the floor bounds give

```math
H\le W_i,\quad W_i\ge tH/(2j^8),\quad
Q^2/(4j^5)\le V_i\le Q^2/j^4,\quad
a_i\le 2t/j^4,\quad X_i H\le4B/j^4 .
```

The wider second tiling spends more of the side-coordinate allowance. The following bounds include that cost. Throughout, $`\sum_i j^{-p}\le2/C^p`$ for $`p\ge2`$, by $`1/i^2\le2/(i(i+1))`$ and telescoping.

### Records of repeatedly used tiles

Here is the probability estimate used at both scales $`M=V_i`$ and $`M=H`$. A descriptor of length at most $`M/16`$ fixes a target set and possibly side positions. Suppose at least $`\lfloor3M/4\rfloor`$ distinct seed coordinates can be recovered from the target pattern and are absent from the side positions. If some occurring descriptor offers fewer than $`2^{M/2}`$ target patterns at the given side values, encode the seed by one such descriptor, all bits other than a prescribed set of $`\lfloor3M/4\rfloor`$ recoverable coordinates, and the pattern rank. The retained bits determine the side values. This injects the bad seeds into at most

```math
2^{1+\lfloor M/16\rfloor+Q^2-\lfloor3M/4\rfloor+\lceil M/2\rceil}
\le 2^{Q^2-M/8}
```

codes for large $M$. This uses the original seed count even if the descriptor is chosen adaptively. The finite injection is also proved in the [previous check](https://github.com/amcnamara/research-complexity/blob/5ff904a471858efdd24643c9892bfe0625bf5b65/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-check-shared/Fibers.lean).

For one index, split tiles consuming at least $`V_i`$ suffix letters into full portions of $`V_i`$ advances in local read order, discarding a final remainder. Among full portions consider those using at most $`V_i/(16Q)`$ visits. With the two snapshots they take at most

```math
2iW_i+256n(1+V_i/(16Q))\le V_i/16
```

bits for large $C$ and then large $n$. Indeed $`i/j^3\le C^{-3}`$, $`n/Q=o(1)`$ and $`V_i\ge H\ge Q\sqrt n/2`$. The allowance of $`256n`$ per header or read visit covers identifiers, shift, endpoint fields, counts and ports with fewer than forty fields of at most $`2n+3`$ bits. At most two chunks per visit are incomplete. Full chunks therefore expose at least $`7V_i/8-d(V_i/Q)^2/2\ge3V_i/4`$ distinct seed bits. Apply the count with empty side set.

On the remaining references all those portions within one machine can vary independently. Their snapshots restore the common end-of-read configuration for that reference, or the stopped configuration and the protected unread tail. The continuation accepts every mixture. The YES bound limits these portions to $`16Z`$ advances altogether. There are at most $`2(1+X_i+B/V_i)`$ visits including the cuts. A full portion with too many visits costs at most $`16Q`$ advances per visit on average. Remainders at most double the discard on these tiles. For tiles with fewer than $`V_i`$ advances but more than $`V_i/Q`$ read visits charge $Q$ advances per visit. A bound on the lost positions is

```math
\sum_i\Big(2\big(16Z+32Q(1+X_i+B/V_i)\big)+Q(1+X_i)\Big)=o(B).
```

In fact $`nZ=o(B)`$, $`\sum_i QX_i/B\le 8Q/(HC^4)=o(1)`$ and $`\sum_i Q/V_i\le4C^5 n^6/Q=o(1)`$. The last sum needs a bound stronger than $`V_i\ge H`$ when all indices enter.

### The cost of repeating one record

Partition the suffix into aligned intervals of length $H$. Discard a short remainder, any interval containing a stopped exposed letter, and those whose advances in some machine use several tiles. Each split charges a distinct crossing for that machine. This costs at most $`(n+1)H+\sum_i HX_i\le(n+1)H+8B/C^4`$ positions. Each remaining interval at each index is unread beyond the exposed letter or owned entirely by one tile. Discarding intervals on the excluded tiles therefore costs no more than the preceding advance count.

For each survivor send its index and, for each machine, an unread flag or the complete record of its owner. Include all visits through the observation stop, even visits consuming nothing. Only **read tiles** need complete headers. Tiles first reached after the marker always keep the reference history. A used tile supplies at most $`a_i`$ intervals. The sum of all description lengths is bounded by $`G+512A+16E`$ where

```math
\begin{aligned}
G &= 256 n^2\lfloor B/H\rfloor+\sum_i a_i(512n+16i),\\[0pt]
A &= \sum_i a_i n X_i,\qquad E=\sum_i a_i i Y_i .
\end{aligned}
```

There are at most $`1+X_i`$ read visits and at most that many read tiles. Each ordinary later visit takes at most $`16i`$ bits for states, sides and flags. The initial visits are included in $G$. We have $`G=o(B)`$ since $`n^2/H=o(1)`$ and $`nt=o(B)`$.

For the other two terms the width cancels **before summing**. From $`Ha_i\le j^3W_i`$ and the two crossing caps,

```math
j^9 a_i n X_i\le 2nBt/H\le4B,\qquad
j^6 a_i i Y_i\le 2Bi/j\le2B .
```

Thus $`A\le8B/C^9`$ and $`E\le4B/C^6`$. [Charges.lean](Charges.lean) proves these integer bounds for arbitrary widths, including both floors in each crossing cap. An omitted index has zero charge. Discard descriptors longer than $`H/16`$, losing at most $`16(G+512A+16E)`$ positions. For example choose $`C\ge32`$ and $`C^4\ge96d`$ with the above encoding. Together all losses leave at least $`B/(2H)`$ intervals eventually, uniformly over allowed $t$.

At maximal $t$ one cannot treat the $A$ term as automatically negligible for a fixed low index. As a control beyond the stated range, take $`t=Q`$, $`H=Q`$ and fixed $j$ in the pinned tiling. Then $`a_i n X_i\sim2nB/j^9`$ for the budgeted caps. This diagnoses a limit of this estimate. It gives no lower bound on record size for an actual trajectory.

## One product of words for the entire list

Fix one short joint descriptor and its interval. The side positions are all other letters consumed by any recorded tile. Visit cursors fix them. Each tile meets at most $`3V_i/Q`$ chunks, using the advance and visit limits. The side letters lie in other chunks because the interval has whole chunks. Charge both endpoints of a collision inside the interval and one endpoint for each collision with a side chunk. The number of positions unique in the interval and absent from every side set is at least

```math
H-d(H/Q)^2-\sum_i3dHV_i/Q^2
\ \ge\ H(1-d/t-6d/C^4)\ \ge\ 3H/4
```

eventually. The count with $`M=H`$ shows that every short descriptor on a good reference offers at least $`2^{H/2}`$ patterns with **all side values fixed simultaneously**. This does not assume that separate sets of alternatives for different machines intersect. The two exclusion steps together remove mass at most $`\sum_i2^{-V_i/8}+2^{-H/8}\le(n+1)2^{-H/8}\le2^{-H/16}`$.

Selecting an interval eliminates at most $`1+\sum_i a_i\le1+4t/C^4`$ candidates including itself by conflicts on consumed tiles. We can greedily choose $`m=\lceil32Z/H\rceil`$ mutually compatible intervals. Indeed $`mH\le33Z`$ and $`B/(Zt)\to\infty`$ uniformly since $`t\le Q/\sqrt n`$ and $`\mu\lt1/8`$.

Take one donor seed for each chosen pattern. In each machine, replace the corresponding whole tiles, which are distinct there. All of their other consumed positions agree with the reference. An unread interval can vary freely beyond the protected letter. Thus each pattern tuple gives a **single input** with the designated histories in every machine. The product contains at least $`2^{mH/2}\ge2^{16Z}`$ words, differing from the reference only at the selected positions. If any cheap-reading reference halted before its later target, exactness would put that entire product in the YES catalogue. This is impossible.

Choose the first true NO in binary order in this common product. Every expensive read is preserved through its threshold. All cheaper reads have their exact displacement count preserved and attain the later threshold on both executions. On a bad seed vary the first $`33Z`$ suffix bits freely and again choose the first true NO, possible since $`33Z\le B`$ eventually. This gives a function of the original uniform seed, fixed before any individual decider is selected. A different schedule may select a different function.

## Reproduction and prior work

```sh
d=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-check-trade
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -t0 -j2 "../$d/Charges.lean")
python3 -B "$d/budgets.py"
python3 -B "$d/holds.py"
node graph/github_math.cjs "$d/review.md"
node --test graph/test_markdown_math.cjs
```

* **Formal scope.** Lean 4.19.0 verifies `TradeCheck.interval`, `TradeCheck.sumCharges` and `TradeCheck.duplicated`. I replayed the pinned [parent lemmas](https://github.com/amcnamara/research-complexity/blob/00a6203de16fc16c67f955a248179fc6786e8963/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/Joint.lean#L1-L112) `packing`, `coordinates`, `common` and `patterns`. All printed axioms are contained in `propext`, `Classical.choice` and `Quot.sound`. The uniform estimates, actual machine replay, source and correspondence to the code lengths are handwritten.
* **Integer tests.** [budgets.py](budgets.py) evaluates both widths on 58 combinations. The exponent and length pairs are $`(1/9,4096),(3/25,6400),(1/101,22222)`$, with $`C=32`$. Checks include nonintegral threshold powers, the maximal schedule, and consecutive integers straddling admissions up to 6,400 indices. The conservative discard and collision fractions in these tests were at most 5 and 1,249 parts per million respectively. The pinned [trade test](https://github.com/amcnamara/research-complexity/blob/00a6203de16fc16c67f955a248179fc6786e8963/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/counts.py#L42-L82) also passed all six settings.
* **Held letters.** [holds.py](holds.py) uses the [sprint enumerator](https://github.com/amcnamara/research-complexity/blob/00a6203de16fc16c67f955a248179fc6786e8963/programs/information-transport/sprints/deterministic-continuation/control.py#L1-L23) on five inputs at three gates. Of 872 YES tables, 90 have the zero prefix. Three copies use widths 4, 6 and 5, read caps 25, 27 and 12 and later caps 11, 14 and 7. All 845 changed trials preserved the costs, including 779 with NO labels, 92 ties on arrival and 246 with the third stop during an excursion. This diagnostic lies outside the asymptotic size and state requirements.
* **Countercheck.** Dropping the held letters at visit ports led to 902 cost mismatches in 1,766 changed trials. With the first suffix address in the least significant bit, donor `0x0303` supplies the first two bits of `0x0003` on the zero reference. Side positions 2 through 5 agree. The result is NO. The first bit triggers an extra detour on the preceding tile before being consumed, raising the first two read counts from 17 to 19. Full records exclude this exchange. Separately, the pinned [trace check](https://github.com/amcnamara/research-complexity/blob/00a6203de16fc16c67f955a248179fc6786e8963/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/traces.py) covered 43,683 interval and pattern tuples and reported 810 failures on dropping side agreement.

[Thistlethwaite's multi-window product](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L868-L937) and [Khanukov's common YES source](https://github.com/khanukov/mcsp-adaptive-splicing/blob/c98b0f6e4bee36ea14909ed381137e19aa0bcef6/paper.tex#L38-L65) are related methods. An accepting-path bound on a shared YES law alone does not select a common nearby negative with costs on both verdicts. Neither external time theorem is a premise. The comparison used the programs index, source texts, the partial S2AG CS v2 snapshot of November 10, 2026 and arXiv metadata through December 25. Recent deposit citations are incomplete. Priority is open.

The [source obligation](../../../../../../OBLIGATIONS.md) gains an unconditional two-verdict guarantee under a particular shared law. It supplies no efficient sampler, prescribed error locations or uniform constants across the infinite enumeration. The factor lost relative to the [single-machine comparison](https://github.com/amcnamara/research-complexity/blob/111510bc41dfb3b1f7ecfb2fee0b2e0b6d991498/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion/field.md#L21-L56) is $`\sqrt L`$ at the largest allowed $t$. Whether the repeated read records can be made cheaper while preserving the same joint quantifiers remains open.
