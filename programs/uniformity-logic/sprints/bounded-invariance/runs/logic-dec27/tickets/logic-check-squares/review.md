# Exact balance at a prescribed size

CHECK for [clock](../../../../../../OBLIGATIONS.md) · [logic-clock-squares](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/result.md) · [review record](../../results/logic-check-squares.json)

**1. Exact images confirmed.** For each finite blank machine $M$ in the assignment, the effective construction gives a positive integer $`c_M`$ and one ordinary two-name sentence $`\theta_M(E,F)`$. Write $`B(\theta,n)`$ for existence on $`[n]`$ of one simple undirected graph of maximum degree three or less, where exactly half of the singleton interpretations $`F=\{f\}`$ make the sentence true. Labels are invisible. With $`A_M`$ the legal accepting transition counts,

```math
\{n\ge 1:B(\theta_M,n)\}
  = \{2c_M(t+1)^2:t\in A_M\}.
```

This includes $t=0$. The unary map costs $`O_M((t+1)^2)`$ including writing.

**2. Prescribed inspection confirmed in both directions.** One deterministic algorithm for $`(\theta,1^n)`$, rejecting zero and polynomial in the size for each fixed explicit sentence, exists iff $`\mathrm E=\mathrm{NE}`$ for binary languages. All description costs count. No computable assignment of polynomial exponents is assumed. The equivalence leaves the class equality open.

**Scope and exposure.** The first test and prior exposure were frozen at 14:19:42 UTC before accessing this parent for review. I checked the 17 recorded file digests against `96da699cad6b69a26b11155aaf0a87ba2b5b401c` and read the relevant bytes with `git show`. This reused session had reviewed related clocks, order tests, first-point locality, thresholds, degree-three half and slack. In particular I knew the coded arms, sums of square costs, cut and multiplier rules, the duplication issue and earlier suggestions about one isolate and a unique corner. I had seen a mention of the squares work. This limits independence. I designed the adverse plan from the statement, then built the concrete fixtures after pinning. Only the graph reader comes from the pinned implementation.

The verdicts cover the one-isolate construction on unrestricted candidates within the stated degree bound, one-sided tapes, and the prescribed-size criterion. No verdict on other isolate counts, additional restrictions on candidate graphs, two-sided tapes, through-bound inspection, a particular universal complete sentence, proof systems or priority.

## First attack and a second coverage proof

I tried to double the least witness for a machine accepting only at time zero, merge the isolates, and restore the missing vertex while keeping half. The critical distinction is between a spare vertex and a whole spare component. The following argument counts **only cells having a successful first choice**. It proves one corner in total even before reading any of the sign or digit fields. A separate argument forces a corner in every orbit.

### Why a vote identifies a cell

I checked the [changed parse](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md) against the [pointed implementation](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/pointed.py) in mode one. Here is a reconstruction of the syntax and the disjointness property used below.

A unary test can be applied to either name by rebinding the other one internally. Hence unions, differences, taking neighbours, equality of definable sets, and checking a definable set is a singleton all expand in two names. For example, uniqueness conjoins nonemptiness with

```math
\forall x\forall y\,((U(x)\land U(y))\to x=y).
```

A previously selected singleton remains available by repeating its formula from the mark. To follow a path require each selected position to be a singleton. For example, among the neighbours of a selected point discard the preceding singleton. A candidate on the path has a further neighbour if its neighbourhood meets the complement of the current singleton. This also recognizes side leaves by exclusion. No third name has to remember the current point. Comparing two walks compares their endpoint predicates. Checks on a destination are expanded to bounded depth, with no recursive definition of successful starts.

For an alphabet of size $`q\ge1`$, put $`k=q+10`$ and $`c=c_M=3+8(k+1)`$. Off the tail there are three hubs and eight arms of $k$ positions with a side leaf each. In the following list the codes give the positions of the side leaves along the arms.

* At the root the two codes are $2$ and $`9+\ell`$ for letter index $`0\le\ell\lt q`$. The third path is the tail. The other hubs have codes $`3,4,5`$ and $`6,7,8`$. Join the first root arm to arm $3$ and the letter arm to arm $6$ by tip edges. For the two permutations join tips $4$ to $5$ and $7$ to $8$ respectively. Distinct positions give simple edges even for a fixed point or a two-cycle.
* Write $a=1$ when this letter has both marks, otherwise $a=0$. Parse exactly $c-a$ tail vertices, including the free end, throughout the test. Require pairwise distinct positions, exact neighbourhoods, and matching reversed joins. The cell has $2c-a$ vertices. Only its $c-a$ tail positions are eligible.
* Distance layers are finite iterations of taking neighbours and subtracting earlier layers. Mark points with no neighbour in the next layer and propagate each terminal depth backwards through consecutive layers. At a hub, through depth $k-1$, a coded arm shows its side leaf at depth one more than its code. Its continuing path has no early end. Tip edges cannot shorten this prefix. The tail shows no end in that range since $`c-1\gt k`$. From a genuine eligible start at depth $d$ on the tail, the free direction shows at most one terminal depth, while the root direction shows both $d+3$ and $`d+10+\ell`$ by depth $c+k$. Following the latter direction back to the first branch recovers the root. Checking the actual position of $F$ in the parse rules out starts off the tail.

For arbitrary inputs distinguish a cell parse from a **checked cell** which also verifies the four reverse joins to parsed cells. A success requires a checked source and checked cells at all one-step destinations and at the walks used by the rule. This extra level matters for malformed joins.

To see why checked cells cannot overlap partially, call any degree-three point with no adjacent leaf a hub in the ambient graph. On a parsed tail the first possible hub is the root. On an arm at depth $d$ the distances along the path to the two hubs are $d$ and $2k+1-d$. The second exceeds the first for $`1\le d\le k`$. The reverse parse certifies this entire opposite arm. A side leaf adds one to each distance. Exact neighbourhoods exclude earlier exits, and the degree-three branch at a side leaf is itself adjacent to that leaf. Thus the nearest hub of each checked position is intrinsic, including when the two endpoints are the same hub. A shared position gives a shared hub. Its terminal-depth classes fix its role and inward arm, if needed, so the root is fixed. The root then fixes the letter and tail length. All singleton choices in this parse are determined from that root, independently of the original start. Two such cells coincide or are disjoint.

### The last nonisolated vertex

A closed guard requires an isolate and two distinct nonadjacent nonisolated points. This uses the unary predicate for having no neighbours and its complement. Every intended graph passes it, since it has more than four nonisolated points and degree at most three. At an isolated first choice require that there be no isolate outside $F$. Thus with $`j\ge1`$ isolates there is one isolate vote exactly when $j=1$, otherwise none. At a nonisolated first choice apply the tail test. Failure of the common guard gives zero votes and cannot balance at positive size.

Let $N$ be the nonisolated set, $U$ the union of the $m$ checked cells with some success, $A$ their number of corners, $d$ their total number of missing eligible votes, and $b$ the number of nonisolated successes. By disjointness and the success condition,

```math
|U|=2cm-A,\qquad b=cm-A-d,\qquad
2b=|U|-A-2d\le |N|.
```

Thus $`j\ne1`$ would leave a strict deficit. With $j=1$ write $`r=|N\setminus U|`$. Balance is equivalent to

```math
A+r+2d=1.
```

So $d=0$ and at most one nonisolated point lies outside $U$. If there were exactly one, its neighbour would have to belong to $U$ since the graph is simple and the neighbour is nonisolated. An edge leaving $U$ can only be a tip edge. The source has a vote, so its destination is a checked cell. If outside $U$ at all, that cell is disjoint from $U$ and contributes at least two outside points. This contradicts $r=1$. Consequently $U=N$, $A=1$, $`m\gt0`$ and $n=2cm$. [Coverage.lean](Coverage.lean) verifies this implication from the two counts, the neighbour property and the boundary condition just proved.

Every destination is now itself a voting cell. Opposite joins undo each other, including self-joins, so the walks really do give permutations $h,v$ on these cells. Each cell has a successful start and satisfies the entire local rule. Up to this point a second orbit **without** a corner could still add an arbitrary cost.

### Excluding an unmarked orbit

I checked the [finite fields](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md) without assuming product coordinates. The permutations commute, $X$ is invariant under $v$ and $Y$ under $h$. Cut edges entering $X$ horizontally and $Y$ vertically. Along a horizontal cycle use the sign $s$, along a vertical one use $-s$. The first sign after a cut is nonpositive and a last sign nonnegative. On an uncut step a negative sign goes to a nonpositive one, and a nonnegative one goes to a positive one.

An entirely uncut cycle has no zero, since after zero all signs would be positive up to the return. Conversely, on a cycle without a zero, a first point would have negative sign. Its successor could not be first, and would remain negative. Iterating all the way around contradicts the cut. Thus a horizontal cycle missing $X$ forces the vertical cycle at the same cell to miss $Y$. Indeed, every vertical translate of that row is still uncut, so the entire column has no zero. The converse follows by exchanging the directions and negating the sign.

Suppose the horizontal cycle at $x$ misses $X$. Fix any positive horizontal period $w$ there. Define

```math
S_j=\sum_{i=0}^{w-1}D(h^i v^j x).
```

Commutation makes $w$ a period in every row used. The preceding argument at each translate gives no cuts in either direction there. Digits are positive, the multiplier pair is constant along each row and outgoing carries feed the next incoming carries. Summing the vertical equations therefore gives $`S_{j+1}=2S_j`$ or $`3S_{j+1}=S_j`$. At a positive vertical period $u$ we get $`2^a S_0=3^b S_0`$ with $a+b=u$. Cancellation and parity force $a=0$, and hence $b=0$, a contradiction. Every horizontal cycle has an $X$ and every vertical cycle has a $Y$.

Choose such a column and then a row from any cell. Invariance retains the column mark, giving a joint mark in the same orbit. [Cuts.lean](Cuts.lean) proves the stronger predecessor form directly from the displayed field assumptions. For every cell $x$ there exist a corner $z$ and natural numbers $i,j$ with $`x=h^i v^j z`$. No balance, unique mark, grid or reachability promise enters that proof.

### Size and machine

There is just one corner $z$ by coverage. Take the least positive periods $w,u$ at $z$ in the two directions. The preceding representation covers every cell after reducing exponents. If two pairs of residues give the same cell, commutation and cancellation give $`h^{i-i'}z=v^{j'-j}z`$, using inverse permutations for negative exponents. The left side has $Y$, the right side has $X$. The common value must be $z$, so both residues agree. This excludes sheared identifications even across cuts.

A marked column meets row zero at a corner and hence is column zero. Likewise only row zero has $Y$. Each row and each column has a zero by the sign argument, and after a zero all subsequent signs up to the next cut are positive in the corresponding convention. Counting zeros by rows and by columns gives $w=u$, so $m=w^2$.

Each row carries one state and a **joint** instruction index or a permitted stop, propagated across every uncut horizontal edge. The first row has blank symbols and exactly one head per tape at column zero. For a nonfinal row each head must meet its own read condition in that same instruction. At the heads require the prescribed writes and legal moves. Elsewhere require symbol copies. The next head bits are exactly the arrivals from the same or adjacent columns, excluding sources across a cut, and the next state must match. Inductively there remains one head on each tape. A left exit cannot disappear into the preceding column across a cut. The last row must allow the actual stop, including any read conditions. There is no comparison back to the initial row. A singleton square meets both endpoint tests. A continuation from an accepting state uses a real instruction, so there are exactly $w-1$ transitions. No idle padding is implicit.

Conversely, a legal $t$-step accepting history fits on the modular square of side $t+1$, since no head goes beyond column $t$ and the remaining tape stays blank. Mark column and row zero. Use the sign of column minus row and the joint history tags. To supply digits start with slope $`\alpha=1`$ and take $`(p,q')=(2,1)`$ if $`\alpha\le3`$, otherwise $`(1,3)`$. Then $`\beta=p\alpha/q'`$ stays in $`[1,6]`$. In column $i$ use

```math
D_i=\lfloor(i+1)\alpha\rfloor-\lfloor i\alpha\rfloor,\qquad
C_i=p\lfloor i\alpha\rfloor-q'\lfloor i\beta\rfloor.
```

The digits lie between one and six. Cancellation of the linear terms gives $`-p\lt C_i\lt q'`$, inside the allowed integer range from $-1$ to $2$. Use carries $`C_i,C_{i+1}`$. Their difference gives the required equation to the row of slope $`\beta`$. No return to the starting slope is needed at the vertical cut. This works also for the last row and for a side of one.

The decorated graph has exactly one shortened tail. Add one isolate. All $cm-1$ eligible starts and the isolate succeed. There are no other successes by the checked-cell disjointness argument. Arbitrary labelling gives the required graph of size $2cm$. Conversely the extraction just proved applies at **every** positive size, including sums that happen to be squares numerically.

The alphabet is a finite product of the fields, with a forbidden letter available to keep it nonempty even for a degenerate machine. Testing all permitted tables, paths and singleton comparisons has a finite expansion determined by $M$ alone. Count this effective setup and the entire description output as a fixed cost for $M$. On unary input make two work strings of length $t+1$, sweep and return along the second for each position of the first, and emit $2c$ symbols per pair. The cost bound includes the empty input and the full output.

## The prescribed-size equivalence

I checked the [prescribed-size argument](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/inspection.md#prescribed-sizes) using a direct language-by-language reduction for the hard direction.

**From class equality.** Encode the explicit formula and the binary integer with unambiguous boundaries and linear overhead in their combined length. Reject malformed inputs and zero. Guess **one** adjacency table, verify symmetry, zero diagonal and the degree cap, and keep this table through all first choices. For each mark compute the truth tables of subformulas bottom up with at most $`(n+1)^2`$ assignments per subformula. A projection scans at most $n$ replacements per assignment. Even repeated sequential scans and tallying all successes for the equality test take a fixed polynomial in $`|\theta|+n+2`$ on every branch. This puts the joint binary language in $`\mathrm{NE}`$. Under equality one deterministic decider therefore costs $`2^{O(|\theta|+1)}(n+2)^{O(1)}`$ after converting the unary size. The conversion, syntax and setup all fit. This gives one algorithm across descriptions.

**From the inspector.** Fix any binary language in $`\mathrm{NE}`$, its machine and a valid constant in its exponential bound. On positive unary $j$, form its binary expansion $1x$, remove only the first bit and simulate that machine on $x$ with its bound. This has an effective polynomial clock in $j+2$ since $`|x|=\lfloor\log_2 j\rfloor`$. A direct tape simulation with polynomial overhead suffices. Fix $`D\ge1`$ so $`(j+2)^D`$ strictly exceeds that test's time on every branch, including input conversion and setup. This choice concerns only our own test.

Build a blank machine. Generate at least one mark nondeterministically, with the same $j$ on the data and all $D$ timer tapes. The left delimiter, marks and right delimiter cost $j+2$ steps, moving left on the last write. Return over $j$ marks and stay at the left delimiter once. The setup has cost $2j+3$. After setup the first stage gets one signal per step. A stage takes $j+1$ signals to cross to the opposite delimiter. Its next signal reverses direction in place and relays to the next stage **in that transition**. The finite product of directions and scanned symbols determines all relays at once. A separate set of tapes runs the test in parallel. This is a joint machine transition, with no serial simulation factor depending on the number of relays.

After receiving $s$ signals a stage has sent $`\lfloor s/(j+2)\rfloor`$ pulses. Iterating the floor division gives the first final relay after $`(j+2)^D`$ ticks. Store early success or failure, and allow an accepting halt only on that first final relay with stored success. Infinite guessing never accepts. The only possible accepting times are therefore

```math
T(j)=2j+3+(j+2)^D,\qquad j\ge1,
```

and each occurs exactly when the corresponding test has an accepting branch. [Timer.lean](Timer.lean) checks the phase recurrence, first relay, strict increase and inversion after the square map. Implementing those signals with tape heads and running the test concurrently are hand arguments.

For a word $x$ of length $h$ choose $`j=\mathrm{value}_2(1x)`$. The empty word, `0` and `00` give $1,2,4$ respectively. Since $`2^h\le j\lt2^{h+1}`$, strict increase gives a lossless test at the single unary size $`2c_M(T(j)+1)^2`$, with $M$ now the fixed blank machine above. Compute the numeral by fixed-degree arithmetic and pay to write the full unary input. The compiled sentence, all fixed setup and the running time of the inspector on this one sentence give total time $`2^{O(h+1)}`$. Dependence of the polynomial on the sentence is harmless. No step searches for its degree. Hence $`\mathrm{NE}\subseteq\mathrm E`$, and the reverse inclusion holds by deterministic simulation as a single branch.

## What the tests covered

[adverse.py](adverse.py) constructs the graphs and the two-tape examples locally and reads only the pinned `pointed.py`, verifying its digest. It supplies this reader with an adjacency list after shuffling, a fixture alphabet and a local test. Coordinates are used only by the generator and to compare the returned set with the expected one. The fixtures use subsets of letters. They exercise the finite set operations without printing or evaluating the fully expanded sentence.

There were 300 graphs and 166,271 first choices. Seven tests balanced, including two deliberately weakened controls. In the table the signed difference is twice the number of successful first choices minus the graph size.

| Test | Observation |
|---|---|
| Optional initial stop, one transition, two different two-transition histories | All four intended graphs balanced. With only the initial stop enabled at the start, just the singleton square still balanced. A forced left exit failed. |
| Splice two different joint instructions after separating the heads | At size 4,950 the difference was $-550$. Deleting horizontal tag equality gave zero on that same graph. |
| Attach a headless unmarked six-cell component with vertical wrap shifted by one column to a valid initial stop | At size 3,850 the difference was $-3300$. Deleting the vertical digit equation gave zero, even with only the initial stop available. The component uses an otherwise unreachable idle state. |
| Two initial stops on disjoint copies | With two isolates the difference was $-4$. Identifying the isolates gave $-1$. Crossing horizontal or vertical joins also gave $-1$. |
| Restore the exact double size after identifying isolates | With $c=99$, all 198 subdivisions of the first component and 81 bridges through one new point between the two copies failed at size 396. |
| Sum of the first two square costs | The shared-isolate graph had difference $-1$. Adding one bridging vertex reached size 2,750 with difference $-2748$. |

The large fixtures use $q=23$ and $c=275$. The initial stop is at the largest letter index, stressing the terminal-depth cutoff. The weakened tests isolate dependencies. None of these samples proves the spectrum equality.

**Formal coverage.** I checked the three new files and the parent's [Balance.lean](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/Balance.lean) and [Grid.lean](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/Grid.lean) with Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, zero trust and warnings as errors. All printed dependencies were contained in `propext`, `Classical.choice` and `Quot.sound`. The parent verifies conditional counting and the period-coordinate argument. The new files separately verify coverage from the voting boundary, corner predecessors from local fields, and timing arithmetic. These are separate implications. The syntax expansion, graph interpretation, field realization, history induction, machine implementation and complexity reductions are checked by hand.

## Comparison and limits

* [Dawar and Kopczyński, Definition 2.3 and Theorem 2.4](https://lmcs.episciences.org/4050/pdf#page=4) transform partial-injection spectra to degree-three spectra with an affine change of sizes. They allow unary colours and general first-order formulas. Here the only unary relation is the varying first point.
* [Kopczyński and Tan, Corollary 2.2](https://arxiv.org/pdf/1304.0829v4#page=4) prove semilinearity for ordinary two-variable counting spectra. The external equation here compares successes across singleton interpretations on a **shared** graph. [Bednarczyk and coauthors, Theorem 6](https://drops.dagstuhl.de/storage/00lipics/lipics-vol213-fsttcs2021/LIPIcs.FSTTCS.2021.36/LIPIcs.FSTTCS.2021.36.pdf#page=8) allow repeated global half quantifiers inside formulas and address finite satisfiability.
* [Siefken, equation (1) and Proposition 3](https://arxiv.org/pdf/1410.1572v2#page=4) gives the multiplier calculation for Kari–Culik rows. Above we only use finite cycles and a separately checked carry range.
* [Chen, Müller and Yokoyama, Theorem 3.7 and proof of Proposition 7.7](https://arxiv.org/pdf/2211.06121v1#page=10) discuss the fixed-parameter exact halting criterion and [encoding exact times in ordinary spectra](https://arxiv.org/pdf/2211.06121v1#page=23). The direct reduction checks the weaker per-description time requirement and the restricted graph semantics together.

I searched the published program and historical indexes, semantic paper search and academic titles for exact halting, singleton balance and bounded-degree spectra. The historical index reported stale data. I sampled citations and references under preprint and publication identifiers for these comparisons. Coverage included S2AG CS v2 of 10 November 2026 with citing papers from 2020 and abstracts from 2018, arXiv release 316 updated through 25 December 2026 and July 2026 Crossref links. The half-test publisher identifier and multiplier records lacked local citation coverage. The halting editions returned different lists. I used the linked primary versions. Priority remains open.

## Replay

Run from the repository root with the checkout's built Mathlib dependencies.

```sh
set -eo pipefail
base=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets
here=$base/logic-check-squares
parent=$base/logic-clock-squares
pin=96da699cad6b69a26b11155aaf0a87ba2b5b401c
for name in corner squares inspection
do
  git show "$pin:$parent/$name.md" >/dev/null
done
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  for name in Coverage Cuts Timer
  do
    "$HOME/.elan/bin/lean" -t0 -j1 -DwarningAsError=true --stdin < "../$here/$name.lean"
  done
  for name in Balance Grid
  do
    git show "$pin:$parent/$name.lean" | "$HOME/.elan/bin/lean" -t0 -j1 -DwarningAsError=true --stdin
  done
)
python3 -B -u "$here/adverse.py"
node graph/github_math.cjs "$here/review.md"
```
