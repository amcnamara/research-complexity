# Logarithmic degree, bounded acceptance and proof translation

Statement-only CHECK for `logic-check-logdegree` under [symmetry](../../../../../../OBLIGATIONS.md). I checked the [linked parent](https://github.com/amcnamara/research-complexity/blob/d71ba02d019e1eaa89e27bab4b6a0248ff1c23ac/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-logdegree/result.md) at `d71ba02d019e1eaa89e27bab4b6a0248ff1c23ac`. The [review record](../../results/logic-check-logdegree.json) preserves the test, prior exposure and 29 hashes including the parent result. My verdict covers only the three assigned existence assertions.

## Verdicts

**The three assertions are equivalent.** The following names fix the time and quantifier conventions for each implication.

* $G$ is one deterministic inspector on an ordinary two-name first-order sentence $`\theta`$ and a unary horizon $U$, polynomial in $U+1$ per fixed sentence. It asks for some $`1\le n\le U`$ and one simple undirected graph with maximum degree at most $`k=\lceil\log_2(n+1)\rceil`$. At least $k$ choices of the first singleton must give each sign. Only equality, adjacency and that singleton are visible. Labels play no role.
* $S$ is one deterministic algorithm on a one-sided nondeterministic blank-tape machine $P$ and a positive unary deadline $t$. It decides whether some branch accepts at time zero or by step $t$. The same algorithm takes $`2^{O_{P,\varepsilon}((t+1)^\varepsilon)}`$ for every fixed $`\varepsilon\gt0`$.
* $T$ is one polynomial-time surjection $Q$ from bit strings onto propositional tautologies. For each such competitor $D$ some deterministic translator sends every $u$ to $v$ with $`Q(v)=D(u)`$, in $`2^{o(|u|)}`$ time for that $D$.

Both decisions reject external horizon zero. All costs include preparation, simulation and writing on standard Turing machines. None of the algorithms receives performance constants, exponents, rates or a procedure selecting a translator.

| Implication | Verdict | Decisive check |
| --- | --- | --- |
| $`G\Rightarrow S`$ | Confirmed | The same degree cap forces all selector tests and a unique vertex per address. The inclusive query and subsequent finite search handle different deadlines. |
| $`S\Rightarrow G`$ | Confirmed | A binary size has a certificate polynomial in its bit length at fixed syntax. A positive reply about a later witness only triggers an exact scan. |
| $`S\Rightarrow T`$ | Confirmed | Two written time budgets make simulation polynomial in the receiving proof length even for invalid programs. |
| $`T\Rightarrow S`$ | Confirmed | A universal search validates proofs at explicitly written larger deadlines. Its code is independent of the competitor and the translator. |
| $`G\Rightarrow T`$ | Confirmed by composition | The single algorithm obtained from $G$ can be built into the receiving proof system for all competitors. |
| $`T\Rightarrow G`$ | Confirmed by composition | The single algorithm obtained from $T$ applies to every compiled graph verifier, however high its fixed polynomial degree. |

I found no missing implication within these assertions. Their truth values remain open in this review. The argument supplies no polynomial bound on $S$ and no polynomial translation guarantee.

**Exposure.** This reused session had substantial exposure to earlier graph, degree, clock, endpoint and minority reviews. In particular I had reviewed [fixed degree](https://github.com/amcnamara/research-complexity/blob/99dcd500cdd93afb29bfef609abd23738844d0ed/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-degree/review.md), and had just returned the [unrestricted-degree review](https://github.com/amcnamara/research-complexity/blob/ea068192a42784f2598a636c31885e13ee47a5a1/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-unbounded/review.md) using words, exceptional cells and finite certificates. I knew the problems with hidden exponents, padding and shared witnesses. I did not recall a proof of this particular equivalence. I froze the adverse test and exposure at 15:38:49 UTC on 27 December 2026 before inspecting this linked parent. My independent checks include replacing the graph outside a union of balls, formalizing the address argument without parent uniqueness, and changing signal edges while preserving all degrees.

## From the graph inspector to bounded acceptance

I checked the [layout](https://github.com/amcnamara/research-complexity/blob/d71ba02d019e1eaa89e27bab4b6a0248ff1c23ac/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-logdegree/layout.md), [table](https://github.com/amcnamara/research-complexity/blob/d71ba02d019e1eaa89e27bab4b6a0248ff1c23ac/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-logdegree/grid.md) and [time transfer](https://github.com/amcnamara/research-complexity/blob/d71ba02d019e1eaa89e27bab4b6a0248ff1c23ac/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-logdegree/clocks.md) with particular attention to graphs smaller than the intended one. Fix $P$ and an integer $`a\ge1`$ before reading any horizon. The goal is to encode a square of side $`m^a`$ with $`m=k-3`$. The integer $m$ is a property of a successful graph. It is never a constant of the sentence.

### One frame for every successful start

All sets in the test are unary formulas. Neighbor, adjacency to every element of a set, Boolean operations, nonemptiness and uniqueness use just the two variable names. A formula defining a set at one argument can bind the other name locally. In the singleton test the two copies at different arguments can do this separately. Iterating typed paths any *fixed* number of times preserves the syntax. I checked this in the [compiler](https://github.com/amcnamara/research-complexity/blob/d71ba02d019e1eaa89e27bab4b6a0248ff1c23ac/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-logdegree/compiler.py) and its [term writer](https://github.com/amcnamara/research-complexity/blob/cfad8bd783934af14f5aa207414ef4dde196b6a7/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-radix/syntax.py). There is no free name for an extra vertex. The actual flag remains available under any rebinding.

Let $s$ be the number of roles, $h=2a$, $p=s+h+3$ and $b=p+6$. A successful parse covers the live graph, with five arms of lengths $p+2$ through $b$. All live points off the frame have depth at most $p+1$. The last two arms attach only at the center. For any live start off the longest arm, its tip is uniquely farthest. Reaching it takes the distance to the center plus $b$, while every other vertex can be reached via the center in strictly fewer steps. The tip has just the center at distance $b$. From depth $i$ on the longest arm the farthest vertex is instead the next-longest tip, at distance $i+b-1$. The outward distance on its own arm is only $b-i$. The layer at distance $b$ from that other tip contains several first steps and fails uniqueness. These distances fit the search radius $2b-1$. Isolated starts cannot cover the frame.

Thus a single successful parse forces the same center for every successful reading. Above depth $p+1$ the end tests locate just the prescribed tips. At **every** backward step the required unique predecessor fixes the inward path, including steps permitting attachments. The same gate, common neighbor, selectors and role sets are recovered. No second frame in a separate live component can contribute extra votes.

### Two uses of the degree budget

Only the gate's two arm neighbors, its one designated external neighbor and the selectors can vote. The selectors must pass the additional tests. With $m$ selectors and $c$ passing,

```math
 k\le \#\{\text{true starts}\}\le c+3\le m+3=\deg(g)\le k .
```

Every selector therefore passes on the same graph, and the size checks require $`m\ge2`$. This rules out evasion by collecting the three unconditional votes at a small size.

At each level a word reads its newest digit by paths through the signal roles. Earlier digits propagate via every possible parent. Path images commute with unions. A path from one selector and a path from any different selector to the same digit position would violate the disjointness test at the first selector. Nonempty newest digits and the existence of parents give at least one reading at each coordinate. Thus *every* incoming edge transmits the entire parent address as a prefix.

Each nonleaf has three distinct neighbors outside the children. The empty word has two different auxiliary roles and a coding predecessor. Every other nonleaf has an earlier word, a signal endpoint and a coding predecessor. The first two are in disjoint roles at depth $p+1$ and the predecessor is at depth $p$. Hence there are at most $m$ children. Every selector requires its own child and two distinct letters cannot share one. Choosing a child for each letter therefore exhausts the children. From the unique empty word, induction gives one vertex per word. Conversely every vertex has such an address by tracing parents. If two different parents merged at a child, their transmitted prefixes would coincide, contradicting uniqueness one level earlier. [Addresses.lean](Addresses.lean) proves these steps from the typed incidence, coverage, exclusion and cardinality conditions. It stores newest digits first.

### From addresses to one computation

Strict inclusion of selector neighborhoods among the columns defines a linear order. For a nonempty selector set, a least member is exactly one that sees no column outside the intersection of all its members' neighborhoods. The greatest member of the alphabet sees their union. These tests work with repeated columns and with jumps in neighborhood size. Taking the least larger member or wrapping to the least implements cyclic successor.

There are $h$ digits. The first $a$ give the position and the rest the time, least significant first on each axis. Every required step is a typed path through two connector roles. It must exist away from the upper boundary and is forbidden on that boundary. Fix a step and one digit. Its own source selector tests **all** destinations of this step. It requires the same digit except when this axis increments and all lower digits on the axis are maximal. Then it requires the cyclic successor. Consequently lower maximal digits wrap, the first nonmaximal digit advances, and every other digit stays fixed. The unique destination address and its tile are forced even if several paths reach it.

The [tile rule](https://github.com/amcnamara/research-complexity/blob/cfad8bd783934af14f5aa207414ef4dde196b6a7/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-radix/tiles.py) carries the whole outgoing instruction at the head. Horizontal overlaps identify neighboring symbols, including that choice. Missing symbols mark precisely the tape ends. Vertical comparisons write at the old head, keep other letters and transfer the state to exactly one cell. From the prescribed initial row this preserves one head. No central move through a missing end is allowed. The final head must accept. Conversely accepting loops extend any accepting branch to the last row, including one starting in acceptance. In $`m^a-1`$ moves the head cannot exceed cell $`m^a-1`$. This uses one-sided moves staying within the tape. If a convention holds the head at zero on a left move, mark the first cell and implement that case as a stationary move. The initial state reads the special blank at zero on its first transition, writes a marked letter and thereafter keeps the mark. This preserves step counts.

### Realization and inclusive horizon

For $`m\ge4`$, the prefix tree has $`m^h`$ leaves. Per selector the number of nonempty words ending in its letter is $`1+m+\cdots+m^{h-1}\le m^h`$. Group their signal paths backwards in batches of at most $m$ for $h$ internal levels. This gives one top point per selector. There are at most $`m^j`$ signal points at its $j$-th level across all selectors. Together words and signal points cost at most $`4m^h`$, step connectors at most $`4m^h`$, and columns plus auxiliaries $m+2$. Thus $`9m^h`$ role points suffice. A coding tree from arm step $j$ has depth $p+1-j$, at least $h+4$, so it has adequate capacity at branching $m$. Fresh internal vertices and the common final depth prevent shortcuts between roles. Each edge changes the intended depth by at most one and each point has an intended path of exactly its depth. The increasing paths used for coding enter a data role only on their last edge.

Gate and nonleaf word degrees are $m+3$. Each selector, column and signal point uses at most $m+2$ incidences. A leaf uses at most seven, counting four grid incidences, one parent, one signal and one role edge. The center uses five. Other attachment steps have at most $m$ external children and two arm neighbors, except the separately counted gate. This accounts for the degree cost of the encoding itself.

The live size fits

```math
 B(m)=2+\sum_{j=p+2}^{p+6}j + m+9p\,m^h .
```

Charge a role point together with its full code path at most $p$ points. The two extra points are the center and common neighbor. Search from $`\max(4,3h)`$ for $`B(m)\le2^{m+2}`$. This terminates, and the inequality persists since $`(1+1/m)^h\le\sum_{i\ge0}(h/m)^i\le3/2`$. Padding by isolates to $`2^{m+2}`$ gives degree and true count exactly $m+3$ with at least that many false starts.

Write $`B_P(t)`$ for acceptance by step $t$, including the initial state even at the *internal* deadline zero. For $m$ at or above the onset the equivalence is

```math
 G(\theta_{P,a},2^{m+2})\iff B_P(m^a-1).
```

Indeed every positive size $n$ satisfies $`2^{k-1}\le n\lt2^k`$. Any qualifying graph through the query therefore has its own radix $`k-3\le m`$ and certifies acceptance no later than the specified time. The necessity argument has no onset restriction. Below the onset use direct finite checking. Expanding and writing the sentence costs a computable constant for fixed $P,a$, however large. Writing the unary query and running the inspector cost $`2^{O_{P,a}(m+1)}`$.

### A single algorithm over all powers

For positive $t$ and any fixed $a$ use the least $m$ with $`m^a\ge t+1`$. A no at the enlarged deadline is conclusive. On yes check the actual computation tree in increasing depth through $t$, stopping at first acceptance. If this scan ever starts, an accepting depth exists for this fixed $P$. Thus its work apart from input costs is bounded by a constant for that $P$, even on deadlines before the first acceptance. A machine that never accepts never triggers the scan.

Run all these exact procedures by restarting at stages $`s=1,2,\ldots`$ with $`a\le s`$ for $`2^s`$ steps each. Return the first completed answer. All preparation and arithmetic inside a trial count against its budget. For a fixed winning index $a$ and work $W$, a sufficient stage has $`2^s\le2^{a+1}(W+1)`$. Total work through it is polynomial in this quantity plus the input size, by ordinary bounded universal simulation. For each $`\varepsilon\gt0`$ analyze that same schedule with a fixed $`1/a\lt\varepsilon`$. This proves $S$ without varying the description in a fixed-description time guarantee.

## From bounded acceptance to graph inspection

The needed step is a verifier for a graph of a guessed **binary** size running in time polynomial in its bit length $k$ per fixed sentence. I checked the [pinned test](https://github.com/amcnamara/research-complexity/blob/d71ba02d019e1eaa89e27bab4b6a0248ff1c23ac/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-logdegree/upper.md) and independently derived the [simultaneous replacement proof](replacement.md). The latter keeps balls around all selected starts, preserves all isolates and replaces surplus live points with disjoint edges and at most one short path. Only polynomially many points need explicit treatment. The verifier charges the multiplicities of identical components to their signs. For example, two or three representative isolates cannot be counted as the whole isolated population.

For the pinned route, the [seed argument](https://github.com/amcnamara/research-complexity/blob/d71ba02d019e1eaa89e27bab4b6a0248ff1c23ac/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-logdegree/control.md) requires two disjoint edge components away from the marked points. The seed test uses finitely many singleton flags. A type occurring once retains its point and a dedicated witness per unmet true slot. Repeated types supply three cyclic pools with separate destinations per slot. Preserve whole incidence rows to unique points from original representatives, including each dedicated witness. For other distinct pairs use allowed realized bits, with cyclic requests avoiding collisions. Induction on quantified occurrences preserves all flags and tests. This bounds the finite search independently of $n$. The large-degree branch pays for any degrees produced in this auxiliary search by waiting until $k$ exceeds the seed bound.

With more live points than the stated radius bound, the original graph has a remote live reply and a remote live nonneighbor for the retained variable. Excluding the smaller ball and one closed neighborhood suffices since the last layer allowance $`k(k-1)^{q-2}\ge k+1`$ for $`q,k\ge3`$. The two detached edges provide both replies in a seed. Copying the live part preserves each specified answer by identity near the root and these replies farther out. If an isolated sign is necessary, the witness has at least $k$ isolates and the seed records at least three. After reserving the start and one retained choice this leaves a fresh isolate. Thus a seed supplies a padded graph at sufficiently large sizes. Without a seed the live part of a witness has size polynomial in $k$ and the remaining isolates can be weighted. The small exceptions are effectively bounded because $`n\ge2^{k-1}`$.

Compile either verifier into a blank machine for $`\theta`$. Guess a positive length $j$, then a size with exactly $j$ bits and a certificate. A never-ending guess does not accept. Compute a fixed integer $d$ so every accepting branch completing that guess within the prescribed test fits $`(j+1)^d-1`$ steps, including one-sided sweeps. This exponent comes from the explicit verifier. No exponent of the hypothesized decision algorithm is needed.

For $`U\gt0`$ set $`r=\lceil\log_2(U+1)\rceil`$. Ask $S$ at unary deadline $`(r+1)^d-1`$. Its guarantee at $`\varepsilon=1/d`$ gives time $`2^{O_\theta(r+1)}`$, polynomial in $U+1$ including preparation. A witness through $U$ forces yes. A yes only implies some finite witness, possibly beyond $U$. On yes enumerate graph sizes from one through $U$ exactly, stopping at first success. The work is bounded for this sentence by the finite search through its first successful size, plus polynomial handling of $U$. Without any successful size this scan is never run. This proves the inclusive implication. It supplies no such scan bound for a prescribed exact size.

## From bounded acceptance to proof translation

I checked both directions of the [translation argument](https://github.com/amcnamara/research-complexity/blob/d71ba02d019e1eaa89e27bab4b6a0248ff1c23ac/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-logdegree/translation.md). Use explicit machine descriptions, self-delimiting tuple fields and ordinary explicit propositional formulas. A default output is one fixed tautology. A truth-table branch guarantees surjectivity by accepting a well-formed formula accompanied by enough padding for exhaustive checking, returning the default on failure. Check the padding length before enumerating assignments. Count distinct variable names, even with large binary indices.

For the simulation branch let the submitted data be a deterministic program $D$, a word $u$ of length $l$ and unary budgets $b,z$. Run $D$ for $b$ simulated steps on $u$ and require a well-formed output. Build a nondeterministic blank machine $`P_D`$ that guesses an arbitrary finite input, simulates $D$ and accepts on malformed output or a falsifying assignment. An unfinished simulation gives no acceptance. For a fixed polynomial $p$,

```math
 D(u)\text{ halts within } b \text{ steps with invalid output}
 \quad\Longrightarrow\quad B_{P_D}\big(p(|D|+l+b+1)\big).
```

The machine can guess that very word and at most the written formula length many truth values. A fixed interpreter can scan the submitted transition table and the portion of the tapes written so far at each step, then parse and evaluate by repeated scans. Sweeps for one-sided simulation preserve a fixed polynomial. Choose its coefficients large enough for initialization and the finite interpreter overhead and take the deadline positive. Crucially $`P_D`$ depends only on the program, even on a bad submission.

Run $S$ at this deadline for at most $z$ simulated steps. Release the exact submitted program's output only on a completed negative answer. Timeouts, malformed data or acceptance produce the default. This is sound even for a partial program. An invalid output on this input would force acceptance by the specified deadline. Another input causing acceptance can only suppress a release. Writing the query, simulations, checks and output are polynomial in the proof length since both budgets are written in unary.

For a genuine competitor, time its run to determine $b$, run $S$ to completion to determine $z$, and emit those budgets and the data. No input to that competitor can cause a violation, so this proof maps to precisely $`D(u)`$. The deadline is polynomial in $l+1$ for fixed $D$. The small-power bounds survive substituting that polynomial and paying polynomial simulation and writing overhead. In particular the logarithm of charged time is $`O_D(\sqrt{l+1})=o(l)`$. The translator uses neither the degree of the competitor nor a time estimate for $S$.

## From proof translation to bounded acceptance

Fix the one $Q$ from $T$. Use a canonical propositional formula $`\alpha(P,s)`$ negating an accepting computation through $s$. Include cells zero through $s$, times zero through $s$, unique symbols, head and state, a single legal instruction per transition, copying all untouched cells, a blank initial row and acceptance on the final row. Pad after acceptance, including at time zero. The unique choices can use explicit pairwise exclusions. Thus the formula is computable in polynomial time in $`|P|+s+1`$ and is a tautology exactly when there is no such acceptance.

Interleave direct increasing-depth checking through $t$ with universal search for a pair $`(1^s,v)`$ with $`s\ge t`$ such that $`Q(v)=\alpha(P,s)`$. Verify actual output equality. A verified pair proves nonacceptance by $t$. The direct branch can stop early on acceptance and always decides by finite search. Split the cost analysis, without making a decision about eventual acceptance in the algorithm.

* If $P$ ever accepts, direct work is bounded per fixed $P$ by search through the first accepting depth, even when $t$ is smaller. Dovetail by individual machine steps so a slow candidate verifier cannot delay this branch without bound.
* If $P$ never accepts, then **for each fixed** $`b\ge1`$ there exists an ordinary competitor mapping $`0\,1^j`$ to $`\alpha(P,j^b)`$ for $`j\ge1`$, with the truth-table branch for surjectivity. Its polynomial degree can depend on $b$. Use the least $j$ with $`j^b\ge t`$. The translator for that competitor yields a successful program producing $`s=j^b`$ in unary and the required proof. The work is polynomial in $t+1$ plus $`2^{O_{P,b}(j+1)}`$, since the translator's logarithmic cost is sublinear in the short proof length $j+1$. Small exceptional lengths are absorbed into the constant.

At stage $r$ simulate every program of length at most $r$ on the given input for $`2^r`$ steps. There are fewer than $`2^{r+1}`$ codes. Check outputs within polynomial time in the input length plus the simulation budget. The unary field ensures an alleged large deadline cannot cost more to check than a fixed polynomial of that length. For any one successful program of fixed length $e$ and work $W$, [Deadline.lean](Deadline.lean) gives a sufficient stage with $`2^r\le2^{e+1}(W+1)`$. All earlier stages and checking at the successful stage cost a polynomial in this bound and the input size. For each desired exponent use a fixed $b$ with $`1/b\lt\varepsilon`$ in this estimate. The universal search never needs a map from competitors to translators or a common effective convergence rate. This proves the claim for one algorithm, including its exact no answers.

## What was verified

**Lean.** With Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, all reported axioms were subsets of `propext`, `Classical.choice` and `Quot.sound`.

* [Preserve.lean](Preserve.lean) proves the two-name semantic comparison under the common balls, incidences, live set and spare points in [the independent construction](replacement.md).
* [Addresses.lean](Addresses.lean) proves uniqueness of address, child per digit, vertex per word and incoming parent. Its hypotheses include the typed paths, coverage, degree budget and exclusion of simultaneous different readings. The graph argument above supplies those hypotheses.
* [Deadline.lean](Deadline.lean) checks existence of a fixed bound on a triggered scan, the restart-stage inequality, polynomial substitution, and the small-power and sublinear deductions. For an integer bound $L$ on log work, `Small` means that for every integer $`a\ge1`$ there is a $c$ with $`L(n)^a\le c(n+1)`$ for all $n$. This is the same growth test by taking reciprocal powers. `fromRaces` assumes the per-power estimates for the same $L$, with a root index $j$ satisfying $`(j-1)^a\le n+1`$. `substitution` uses the bound at the product of the desired power and the padding degree. `sublinear` uses the square bound. The stage lemma makes no assertion about the time of an arbitrary losing program.

**Hand proofs.** Recovering the frame, translating the unary operations into ordinary syntax, the grid semantics, counting the realization, obtaining the geometric conditions, compressed multiplicities, machine constructions, tableau formula, totality and charged simulation estimates are hand arguments. There is no end-to-end machine formalization here.

**Finite controls.** [gate_test.py](gate_test.py) uses the pinned compiler and witness builder and their four stated [radix imports](https://github.com/amcnamara/research-complexity/tree/cfad8bd783934af14f5aa207414ef4dde196b6a7/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-radix). I independently interpreted the shared syntax as sets. For each of three graphs I checked the frame at every one of 1,024 starts. Outside the gate neighborhood I used the recovered selector and bonus sets to exclude a vote. At each candidate with a valid frame I also compared every term to the optimized reader. The full expanded formula was not printed.

| Stationary accepting fixture with eight selectors | Outcome |
| --- | --- |
| Original 810 live points plus isolates | Maximum degree 11 and exactly 11 true starts |
| Switch the two last-signal edges at addresses $`(2,2)`$ and $`(2,3)`$ | Every degree preserved, shape and tile tests passed, zero-based selectors 1, 2 and 3 failed, leaving eight votes |
| Join two isolates by an edge | No frame covers the disconnected live graph |

[controls.py](controls.py) compared 392 marked roots under simultaneous replacement by joint equality, neighbor and distinct-nonneighbor color refinement at ranks two through five. Replacing surplus live points by isolates failed a rank-two control. The script also checked 73,728 synthetic deadline cases, including initial acceptance, equality, lateness and no event. It saw 10,181 positive overshoots that required filtering. These are arithmetic and finite semantic controls. They establish no general time or termination bound.

## Source comparison and scope

[Chen and Flum, Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/3hal-fel.pdf#page=9) compare polynomial optimality with uniform polynomial inspection for parameterized halting, using nonacceptance as the yes answer. Their [bounded logic Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5) concerns bounded order semantics. [Khaniki, Definition 2.3](https://arxiv.org/pdf/1904.01362v2#page=4) distinguishes deterministic translation from a proof-length bound, and the [discussion before Theorem 4.2](https://arxiv.org/pdf/1904.01362v2#page=14) specifies the subexponential scale. Here the input length is the competing proof length and the same decision procedure must meet every positive power. I used the explicit constructions above to check that change of resources.

[Dawar and Kopczyński, Theorem 5.2](https://lmcs.episciences.org/4050/pdf#page=12) bound spectra at fixed degree. [Kopczyński and Tan, Theorem 2.1](https://arxiv.org/pdf/1304.0829v4#page=4) concern the spectrum of a fixed counting sentence. Here both degree and required numbers of singleton interpretations grow with the size. The cost of the joint witness is the issue these comparisons alone leave open.

I used the program index, historical local index, semantic paper and scholar title searches on singleton degree, parameterized halting and subexponential proof simulation. Citation and reference searches covered the two Chen–Flum conference identifiers listed in the [source record](https://github.com/amcnamara/research-complexity/blob/d71ba02d019e1eaa89e27bab4b6a0248ff1c23ac/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-logdegree/sources.md) and both preprint and journal identifiers for Khaniki and Kopczyński–Tan. The historical local index was stale. Coverage included CS S2AG v2 of 10 November 2026 with citing years from 2020 and abstracts from 2018, arXiv 316 through 25 December 2026 and Crossref to arXiv from July 2026. Several reference lists were incomplete or empty. The cited editions were checked for statements, without reconciling all revisions. Priority remains open.

The evidence concerns only this conditional equivalence. I give no verdict on different caps, full polynomial inspection, oracle statements or class separations. Any transfer requiring a polynomial upgrade of the clock would need an additional argument.

## Replay

Run in Bash at the checkout root with the Lean package cache available. The graph test reads the specified revisions with `git show` into a temporary directory.

```sh
set -eo pipefail
p=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-logdegree
export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
for file in Preserve Addresses Deadline; do
  (cd lean && "$HOME/.elan/bin/lean" -t0 -j1 -DwarningAsError=true --stdin < "../$p/$file.lean")
done
python3 -B "$p/controls.py"
python3 -B "$p/gate_test.py"
node graph/github_math.cjs "$p/review.md" "$p/replacement.md"
```
