# How one verdict forces repeated head moves

ONLINE · [Signed cut estimate](rank.md) · Candidate hand proof

## Machine, distribution and guarantees

Use the bit $`F=z^{\mathsf T}Ax`$ in [equation (1)](rank.md). The $n$ data bits and the $n$ request bits are mutually independent fair bits. A separate one-way input presents one pair at a time from index zero, may pause and has a permanent end marker. There is one initially blank doubly infinite work tape. A transition reads the current symbols, writes only at the old work position, and moves each head at most one cell. The finite control and alphabet are fixed. The only required answer is a bit at halt. There is no external clock, random access or reset.

Let $M$ count unit work-head moves, beginning before any preparation and including all such moves during input stalls and after input ends. Total steps dominate $M$. A decision can be drained to the marker in the control, keeping the work head still. This changes no move count. A binary encoding in data-then-request order allows the usual phase in control, leaving a pair only on the second advance. This preserves each work move. The claims below concern well-formed lengths. Use $q$ states after normalization and $`g=\max(1,\lceil\log_2|\Gamma|\rceil)`$ bits per work symbol.

For all sufficiently large $n$ put

```math
\begin{aligned}
p&=\lfloor\log_2 n\rfloor,\qquad k=2^{p-1},\qquad t=\lceil n/64\rceil,\\[0pt]
w&=\lfloor n/(256g)\rfloor,\qquad
c=\left\lfloor\frac{2^{-12}n}{\sqrt p\log_2(p+2)}\right\rfloor,\qquad T=wc.
\end{aligned}
\qquad (5)
```

1. **Exact deterministic.** Except on a fraction $`2^{-\Omega(n/\sqrt p)}`$ of all inputs, $M$ exceeds $T$. Thus a single final bit forces
```math
\Omega\!\left(\frac{n^2}{\sqrt{\log_2 n}\,\log_2\log_2 n}\right)
\qquad (6)
```
moves on a typical input. In fact $w$ consecutive physical boundaries are each crossed more than $c$ times on that run.

2. **Verified guesses.** This same exceptional-set statement holds simultaneously for every returning path, when every return certifies the correct bit and an abort certifies nothing. For one-sided recognition apply it only to acceptances, with no requirement on rejecting branches. Conditional on a positive input the exceptional probability still decays exponentially in $`n/\sqrt p`$ by the balance calculation following (1).

3. **Fresh coins.** Allow a fresh independent local draw at each transition and assume almost sure halting. Write $Y$ for the returned bit. For every set $`J\subseteq\{0,\ldots,T\}`$, under the joint input and coin law,
```math
\left|\Pr[M\in J,Y=F]-\Pr[M\in J,Y\ne F]\right|
  \le 2^{-\Omega(n/\sqrt p)} .
\qquad (7)
```
The same estimate holds with an additional restriction on $Y$. In particular success at least $`1-\epsilon`$ on this law forces
```math
\Pr[M\gt T]\ge 1-2\epsilon-2^{-\Omega(n/\sqrt p)}.
\qquad (8)
```
For success $`2/3`$ this gives at least $`1/3-o(1)`$ joint mass and the order in (6) in expectation. Two-sided error can put substantial mass on fast guesses. The assertion (7) bounds their **signed** contribution and gives no exponentially small upper bound on their number. Under one-sided soundness, fast acceptances alone have exponentially small mass.

## Cutting a completed path

An input advance belongs to the old work cell on the departing transition. Label a boundary by the integer $b$ between work cells $b$ and $`b+1`$. Sort the old work cells of the first $k$ advances with multiplicity. Let $L$ and $R$ be respectively entries $t$ and $`k-t+1`$ in this sorted list, indexed from one. The boundaries with at least $t$ of these advances on each side are precisely $`L\le b\lt R`$. The prefix stop is immediately after advancing past pair $`k-1`$, before inspecting pair $k$.

A crossing log records the initial region and, at each crossing, which oriented boundary was crossed, the post-step state, the number of consumed pairs and the **new held symbol**, including the end marker. For one boundary or two bounding a strip, up to $d$ crossings cost at most

```math
H(d)=3(d+1)(20q)^d\binom{n+d}{d}
\qquad (9)
```

possibilities, apart from locating the boundaries themselves. There are at most three initial regions, four oriented edges and five held symbols. The cursors are nondecreasing. An event on the last step before a stop is included. A visit starting at cursor $a$ and leaving at cursor $b$ consumes exactly $`[a,b)`$. Any repeated inspection of position $b$ is covered by its held symbol at the crossing, even for $`a=b`$. The final visit ends at the marker or just past the last prefix advance.

Use the following two cases for every path with $`M\le T`$. A boundary is cheap on an interval if crossed at most $c$ times there. Only one case and one selection is made per path.

### Wide middle

If $`R-L\ge w`$, there must be a cheap boundary in $`[L,R)`$ through halt, since every move crosses only one boundary. Select the leftmost such boundary. Save $`L,R`$, this boundary, its log through halt, the verdict and the two subtotals of moves according to the departing side.

The log determines the split $S$ of pair positions according to which side consumed them. Take the entire left history from any path in this class and the right from any other. All uses of a given cell stay with its donor, including reentries after arbitrary returns to the opposite side. The work tape starts identically. The landing cell is forced by the crossing. State, cursor and held symbol agree. By induction each visit sees its original inputs, performs its original writes and makes its original choices. The mixed input has the recorded verdict. Nothing requires equal visit durations.

**Selection is preserved.** The number of the first $k$ advances on each side is fixed by the log. The order statistic $L$ is on the left and $R$ on the right. Each is recovered from its own side and the fixed counts. Every earlier candidate crossing count in $`[L,b)`$ comes entirely from the left donor. Thus the pasted path selects the very same boundary. The subtotals ensure its exact $M$ is unchanged. By (3) the split has $`r(S)\ge r_*=n/(256\sqrt p)`$.

### Narrow middle

If $`R-L\lt w`$, take on the left the **largest** cheap $`a\in[L-w,L)`$, on the right the **smallest** cheap $`b\in[R,R+w)`$, now counting only through the prefix stop. Each choice exists by the same movement budget. Cells $`a+1,\ldots,b`$ form a strip of width at most $`3w`$. Fewer than $t$ prefix advances are in each exterior.

Save $`L,R,a,b`$, the combined prefix log for both boundaries, and the verdict. In addition save the following information.

* All exterior pairs consumed in the prefix, in order, at cost at most $`4(t-1)`$ bits. The log identifies their indices.
* The **final strip contents at the prefix stop**, at cost at most $`3wg`$ bits, and, if the head is inside, its offset and state. The last region is known. There are at most $`1+3wq`$ possibilities for the extra head information.
* One subtotal for moves departing inside the strip in the prefix and another for all other moves, including the entire continuation.

Paste the interior prefix visits from the first donor and both exterior prefix histories from the second. The crossing argument still applies. The resulting input up to the stop is exactly the first donor's prefix since the exterior pairs agree. At the stop the entire configuration agrees with the second donor. Exterior work cells have their own history, the strip agrees by the snapshot, and a head in the exterior is already the second donor's. Append the second continuation on its suffix. If the last prefix advance itself crossed, saving the new held symbol only restricts the class further. In every case no earlier step inspected the new suffix.

**Selection is preserved.** The log fixes the counts in the two exteriors. Both order statistics lie inside, so the interior donor fixes both. The tests for a closer left boundary use only edges strictly to the right of $a$ and below $L$. The corresponding right tests are inside the strip too. All these tests concern prefix motion, before the change of donor. Subtotals again preserve $M$. The actual rectangle is on the fixed **temporal** split $`[0,k)`$ versus its suffix and has rank $k$ by the triangular block in the [rank proof](rank.md#two-ways-to-get-rank). No charge was assigned to the untouched exterior beyond the log and its consumed pairs. Every stored cell may be reused later.

## Counts on one run

For the capped paths all coordinates saved above have magnitude at most $`T+w+1`$. Let $`B=2(2T+2w+3)^4(T+1)^2`$ cover coordinates, verdict and subtotals in either case. The counts of possible records are at most

```math
U=B H(c),\qquad
V=B H(2c)(1+3wq)\,2^{4(t-1)+3wg}.
\qquad (10)
```

In the exact case take one witness per input with any fast certified return. The product of its record class projections is monochromatic by pasting and soundness, even if different witnesses used different guesses. By [equation (2)](rank.md#any-split-of-the-positions) the mass of such inputs is at most
```math
E_n=U2^{-r_*}+V2^{-k}.
\qquad (11)
```

The polynomial $B$ has logarithm $`O(\log n)`$. By $`\binom{n+c}{c}\le(e(1+n/c))^c`$ we get $`\log_2 H(c)\le(2^{-13}+o(1))n/\sqrt p`$ and $`\log_2 H(2c)=o(n)`$. Also $`4(t-1)+3wg\le 19n/256`$ and $`k\gt n/4`$. This proves $`E_n=2^{-\Omega(n/\sqrt p)}`$.

For the **consecutive boundaries** claim, consider even paths with unbounded total movement on the blank initial tape. If there is no interval of $w$ consecutive boundaries each crossed more than $c$ times through halt, there is a cheap boundary in every such interval. Both selection arguments still apply. Omit absolute coordinates, order statistics and move totals. Keep the strip width if present. Align single boundaries or strip left edges at zero for pasting, retaining the starting region in the log. Start at the initial head of the donor providing the starting region, then translate the entire assembled path to the actual origin. Blank initial contents and translation invariance suffice. The mixed computation need not select the same witnesses because only soundness is being used. Both rank bounds still apply and the counts fit (10). Thus on every other input, **on each certified run**, at least $w$ consecutive boundaries have more than $c$ crossings apiece. After the first crossing of a boundary a later crossing lands on a previously used cell. Except at the last step each landing is followed by a distinct physical probe. The proof makes no assumption that a cell's contents are discarded on a probe.

## Fresh coins and exact fast classes

Fix the following coupling across inputs of length $n$ for the proof only. Place independent sequences of fresh draws at each absolute work cell, separately for the two phases before and after the prefix stop. A transition uses the next draw at its old cell and phase, including stays. The step advancing past pair $`k-1`$ is in the first phase. The address of each next draw is determined before it is exposed, so on any one input this has exactly the original chronological law of fresh coins. No extra observable memory or instruction is given to the machine. Unused draws may be ignored. A draw retained for future reference must be held in the ordinary configuration.

Fix the entire array. Almost surely all finitely many inputs at this length halt. On the wide split every cell retains its donor in both phases. The cursor at every visit is preserved. On the narrow split a changed interior at the stop uses a fresh sequence for its entire continuation. Every used cell and phase therefore has exactly its donor's sequence of uses. This makes every pasted run the actual run on its mixed input with the fixed array. The canonical selection and the two subtotals prove that the class **equals** the rectangle of its projections, including when it is restricted to $`M\in J`$ or a particular answer.

Fixing a single chronological string across all inputs would not justify this step. If one visit takes one or two transitions according to a local bit, then on a fixed string beginning `001` the following visit could see that bit as its first draw although the crossing state is identical. This is the duration problem in [REUSE's fresh-coin control](../tape-reuse-late/coins.md#fixing-choices-at-the-right-places) at `6c1fea4a2c9a7dad0025abbe482fcc7c52885802`. A chronological source of **fresh independent** draws poses no problem in law. A readable indexed random tape, a clock, or a prescribed correlated advice sequence could impose extra constraints. The argument does not treat those as fresh coins.

For the fixed array the selected classes are disjoint. Write their masses as $`\mu_j`$ and ranks as $`r_j`$. Apply (2) to each signed prediction and sum by Cauchy–Schwarz. This gives

```math
\left|\mathbb E\,{\bf1}_{M\in J}(-1)^{F+Y}\right|
\le \sum_j\sqrt{2^{-r_j}\mu_j}
\le\sqrt{E_n\,\Pr[M\in J]} .
\qquad (12)
```

Averaging over the array and using concavity of the square root preserves the last bound under the joint law. The same proof handles a fixed verdict. This proves (7). The contribution from $`M\gt T`$ is at most its probability, proving (8). Moreover, for an event of probability $a\gt0$ specified this way, the absolute conditional bias is at most $`\sqrt{E_n/a}`$. When every return counted in the event is correct, (12) itself gives $`a\le E_n`$. Simply bounding a union of overlapping witnesses by signed discrepancies would not give these statements.

## How much preparation is permitted?

The capped argument works from **any one fixed initial configuration** independent of the remaining inputs, even with an arbitrary fixed work tape. Count coordinates relative to its head and keep the coordinates in (10). No translation is needed. For a fixed prefix of a longer input, the remaining target differs from (1) on the new coordinates by an affine term, absorbed by (2). A deterministic start at the first instant after the prefix has the same configuration for all continuations. Independent future coins allow conditioning on that start for the signed bound. For a randomized machine already biased by its preparation one must average the signed bound before invoking the overall accuracy guarantee. A verified guess during the prefix need not give a common configuration. For that model use the blank-start theorem, counting the guesses from the beginning.

In particular even for a deterministic machine on a longer stream, for each fixed prefix the exception bound holds on uniform independent continuations of length $n$ including all late work. These overlapping suffix costs cannot be added as disjoint time intervals.

The spatial and temporal logs adapt [the two-case analysis](../tape-online-claims/movement.md) at `68205afc64fa6a75b56c0a4ce0c1a516bd089234`. Here the answer is a parity on independent variables. The proof uses the two quantiles, canonical selections, exact subtotals and cell-by-phase coupling to handle signed error without charging for every visit duration. Independent review is open.

## Finite geometry check

Run `python3 -B walks.py` here. [The audit](walks.py) uses five advances, a stop at four, five through seven total steps and $`(t,w,c)`$ equal to $`(1,2,2),(2,2,2),(1,3,1)`$. It enumerates all unit or stationary walks within each movement budget. Control, input symbols and tape contents are constant so the checks isolate the geometry. Among 55,024 parameter and walk cases, the script pairs adjacent distinct walks in each record class in both directions, counting by enumeration slot. It checks 19,292 wide and 90,364 narrow pastes. The donors had unequal lengths in 3,342 comparisons and 28,304 resulting walks differed from both donors.

The test checks the ownership sets determined by the log, exact subtotals, reselection of the same certificate and the addresses of the per-cell per-phase draw sequences. It includes repeated and stalled crossings, a last prefix advance that crosses, movement on the marker and candidates skipped because they were expensive. This finite check does not verify the state or tape-content induction, soundness or the asymptotic rank argument.
