# First visits to a large distance between two heads

**Verdict for `logic-syntax` under `syntax`.** All three assigned claims in [the pinned gap proof](https://github.com/amcnamara/research-complexity/blob/67d8475a9213b4ebd6daa32dff8320f42f3defee/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax/gap.md) are confirmed.

1. For a fixed machine with unbounded attainable distances the earliest visit satisfies $`N_d=O_A(2^d d^{-1/(8q)})`$.
2. An upper bound of $`\log_2(\ell+2)+O_A(1)`$ on **every** word and run therefore forces a uniform constant.
3. Under that promise one can decide emptiness without receiving a constant. The proof gives neither a test for the promise nor a running time bound.

The default pin records the entire handback at `67d8475a9213b4ebd6daa32dff8320f42f3defee`. This verdict covers only these three claims in `gap.md`. It leaves other models, other allowances, reductions and priority unassessed.

## Independent test

**Prior exposure.** I had reviewed the path and square-root history claims. I knew the motion rules, the bounded search storing the interval between the heads, the program summaries and the startup discussion of checked caps and padding. I had seen no proof or result for this quantitative all-word question. I froze that exposure and a falsification test before opening the linked work.

**Test.** Could a circulating counter visit almost every possible interval before the next increase? Could repeated short excursions just below the largest distances spoil a counting argument? I also tested splicing through overlapping intervals, change of leader, simultaneous motion, endmarkers, repetition and a first hit on a rejecting halt. The derivation below was developed before reading the source proof. It charges observations across overlapping time intervals and counts the lost prefixes by an injection.

## Audit of the pinned argument

This section uses the source's symbols. Here $`S=4q`$, $`K=\lfloor(\log_2 d)/(2S)\rfloor`$, $`m=\lfloor d/4\rfloor`$ and the high distances are $`d-K,\ldots,d-1`$.

**First visits.** The [prefix splice and short gain](https://github.com/amcnamara/research-complexity/blob/67d8475a9213b4ebd6daa32dff8320f42f3defee/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax/gap.md#first-visits-to-large-distances) work even when the last instruction enters a rejecting state or lands on the right marker. Replacement of that marker by a bit affects no prior read. The last tie can be shortened using the cheapest prefix for that tie type, regardless of how often the heads previously separated. In the source's independent-stream graph a reachable positive cycle contains a positive simple cycle. A simple entry path loses at most $S$ units and each circuit gains at least one. This validates the source's $`B=S(S+K+1)`$ with $`S=4q`$. In the absence of a positive cycle, deleting loops preserves sufficient gain. My walk proof below uses the minimum length directly.

**Adaptive count.** In the [source count](https://github.com/amcnamara/research-complexity/blob/67d8475a9213b4ebd6daa32dff8320f42f3defee/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax/gap.md#counting-high-windows-without-assuming-independence-of-a-run) the essential distinction is between an observed high visit and the path selected to forbid a block. The visit proves existence. The selector can use a fixed order on all graph paths of length at most $m$ with the given initial data and the $p$ exposed rear bits. This finite test uses none of the next $B$ bits. Even a different selected path can be replayed because $`m+B\lt d-K\le g`$ keeps all fresh rear symbols strictly inside the starting interval, disjoint from the new leader symbols. A high visit repeated at the same offset can cost at most the factor $qK$ for the state and gap.

At least $`m/2`$ high observations give at least $`m/(2qK)`$ marked offsets. Some residue modulo $B$ has at least $`R=\lfloor m/(2qKB)\rfloor`$ marks. For each residue, condition just on the free initial bits. The disjoint block tree then branches at most $`2^B-1`$ ways at a marked node and at most $`2^B`$ otherwise. A prefix determines the mark. With $R$ marks required, [LagBlocks.avoiding](https://github.com/amcnamara/research-complexity/blob/67d8475a9213b4ebd6daa32dff8320f42f3defee/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax/Avoid.lean) gives a fraction at most $`(1-2^{-B})^R`$ after division by the unrestricted count. Free trailing bits cancel. I replayed the pinned lemma with Lean 4.19.0 at trust zero and obtained only `propext` and `Quot.sound`.

Since $`B\le S(S+1)+(\log_2 d)/2`$, we have $`R2^{-B}=\Omega_q(\sqrt d/(\log d)^2)`$. Thus even after summing over residues, $`B\exp(-R2^{-B})`$ decays faster than every inverse power of $d$. The other eligible high starts have more than half their observations low, and each low time is charged at most $m$ times. This handles arbitrarily many short excursions. The independent argument below bounds all marked observations together.

**Two consequences.** The [last step of the source](https://github.com/amcnamara/research-complexity/blob/67d8475a9213b4ebd6daa32dff8320f42f3defee/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax/gap.md#summation-and-global-inspection) can use any shortest witness, including a rejected one. Its length is at most $`N_d`$ after truncation. In the source's search for the first missing distance, unit changes make the truncation exact up to its first hit. If distance $d$ is missing, no omitted state farther out can be needed to reach acceptance. The direct search below gives the same decision by exploring each reachable type once.

## Independent bound

Fix a deterministic machine $A$ with $`q\ge 1`$ states and two named one-way heads reading the same binary word. Both start on the left marker. The state and scanned symbols determine the next state and simultaneous moves by zero or one, clamped at the right marker. The markers are distinct. There are no other observations or storage. Count every configuration, including a terminal arrival. A repeated configuration rejects.

Suppose the set of attainable distances is unbounded. Since distance changes by at most one, every positive integer $d$ is attainable. Choose a run with the globally earliest first visit at time $`N=N_d`$. Number configurations from zero.

### Eliminate returns and boundary effects

A **type** records state, signed displacement of the second head from the first, and the closed interval of symbols between them. It remembers which name leads. No type occurs twice before $N$. Suppose it occurs at $i$ and $j$ with $`i\lt j\lt N`$. Retain the word through the leading position at $i$ and copy everything strictly beyond the leading position at $j$ onto that prefix. No earlier instruction could have read farther. No later instruction at or after $j$ needs a position left of the rear at $j$. The common interval supplies all old symbols still needed, even if the two original intervals overlap. The continuation therefore replays with translated positions. Markers in the type remain markers. The resulting run reaches $d$ earlier. A repeated absolute configuration could only repeat the same future forever, so it cannot intervene before a new distance in this replay.

Each distance $g$ admits $`O_A(2^g)`$ types. Only the two outer symbols can be markers. A second use of the splice is important. Among all reachable types at distance zero, take the maximum of their minimum arrival times over all words. This is a finite constant depending only on $A$. The last coincidence before $N$ must occur by then, since a shorter prefix to its type could replace the original prefix. The head order stays fixed thereafter.

The leader cannot be at the right marker before $N$, since then the distance could only decrease or stay fixed. While the rear still reads the left marker after the last coincidence, there are at most $qd$ steps by the absence of repeated absolute configurations. Let $I$ be the remaining consecutive times before $N$, with both heads on bits and the order fixed. We have discarded $`O_A(d)`$ times. Arrival at $N$ can still be at the right marker or at a rejecting halt.

### Find a short way up on freely chosen bits

For this order of names, consider a graph with $`s=4q`$ vertices recording the state and the two current bits. At each instruction give each moving head any new bit and keep each stationary bit. Terminal states have no outgoing edges. Edge weight is the leader's advance minus the rear's advance. The graph temporarily ignores the requirement that the heads see the same tape.

From any time in $I$ with distance $g$, a walk of gain $`h=d-g`$ exists. Use the actual continuation, substituting any bit on a final arrival at the right marker. That arrival symbol has no effect on the last move. In a shortest walk to gain $h$, the accumulated gain strictly increases between any two visits to the same vertex. Deleting a segment of nonpositive gain would give a shorter walk ending at gain at least $h$, which must hit $h$ by unit increments. Hence the first visits to zero and successive negative levels down to the minimum have distinct vertices. The minimum is at least $`1-s`$. Each level below $h$ occurs at most $s$ times. The walk has length at most $`s(h+s)`$.

For sufficiently large $d$ set

```math
K=\left\lfloor\frac{\log_2 d}{8q}\right\rfloor,\qquad
W=s(K+s),\qquad R=\lfloor d/4\rfloor .
```

Then $`K\ge 1`$ and $`R+W\lt d-K`$. Call a time in $I$ high if $`d-K\le g\lt d`$. The total number $L$ of low times is $`O_A(2^{d-K})`$ by summing the type bounds. Every high time allows a graph walk reaching $d$ in at most $W$ more moves. On the real tape the next rear bits are already fixed. This is why the graph alone does not give a shortcut.

### Count high observations without separating excursions

Take as starts the $H$ high times $i$ with $`N-i\gt R+W`$. Each contributes $R$ observations at $`i+a`$ for $`0\le a\lt R`$. At most $RL$ pairs are low, since each low time is observed from at most $R$ starts.

Group the starts by distance $g$, state and endpoint bits. The head order is fixed. In a group let $`n=g-1`$ and let $x$ be the $n$ bits strictly inside the starting interval. These words are distinct by type uniqueness. A high observation marks the event $`(x,j)`$, where $j$ is the number of rear advances in the first $a$ steps. An event represents at most $qK$ pairs. Indeed, $x$ identifies the start, $j$ fixes the absolute rear position, and there are only $K$ high distances and $q$ states with no repeated absolute configuration.

**One forbidden extension per event.** Choose any observation giving the event. Any other start in this group with the first $j$ bits of $x$ could replay those $a$ steps if we supply the same fresh leader bits. Both initial endpoint bits are fixed. Now choose the short graph walk from the observed vertex. Specify the next $W$ rear bits to realize its rear advances, filling unused bits arbitrarily. All these bits are strictly inside the starting interval since $`j+W\le R+W\le n`$. Every leader advance during the replay or short walk goes to a fresh position beyond that interval. Stationary heads keep their bits. The walks therefore agree on one tape, with a right marker placed farther on.

The resulting prefix of length $`j+W`$ cannot occur in **any** starting word of this group. If it did, keep the run to that start, retain its entire interval and append the chosen leader bits. This reaches $d$ in at most $`a+W`$ additional moves. Even that start has more than $`R+W`$ moves left until $N$. This contradicts minimality. The argument needs neither a common choice of continuation across events nor an assumption of independent observations.

**Injection.** Form $y$ by replacing the $W$ bits of $x$ starting at offset $j$ (zero based) by the forbidden extension. Encode the event by

```math
\bigl(y,\ j\bmod W,\ \text{the }W\text{ overwritten bits of }x\bigr).
```

If two codes coincide at offsets $`j\lt j'`$, then $`j+W\le j'`$ by the common residue. The later source agrees with $y$ on the entire earlier forbidden prefix, a contradiction. Equal offsets recover the source by restoring the saved bits. Thus a group contributes at most $`2^n W 2^W`$ events. The residue takes care of overlapping replacement blocks.

Summing $`2^{g-1}`$ over the high band gives at most $`2^d`$. There are at most $`4q`$ choices of state and endpoints per distance. Counting the $RH$ observations, with the multiplicity bound above, gives

```math
RH\le RL+4q^2 K 2^d W 2^W .
```

At most $`R+W`$ high times are too late to start. Adding the discarded boundary times gives

```math
N_d=O_A\!\left(d+2^{d-K}+\frac{2^d K W 2^W}{R}\right)
   =O_A\!\left(2^d d^{-1/(8q)}\right).
```

Indeed $`2^{-K}\le 2d^{-1/(8q)}`$ and $`W\le (\log_2 d)/2+16q^2`$. The last summand divided by $`2^d`$ is $`O_A((\log d)^2/\sqrt d)`$. All constants here can depend on the fixed machine.

## Two separate consequences

**All-word bound.** In $N$ instructions no position beyond $`N-1`$ has been read, counting the left marker as position zero. Keep a shorter word unchanged or truncate a longer one to $N$ bits. This preserves the first hit on a word of length $`\ell\le N`$. An all-word ceiling $`\log_2(\ell+2)+C_A`$ would force

```math
d\le\log_2(N_d+2)+C_A
  \le d-\frac{\log_2 d}{8q}+O_A(1),
```

which fails for large $d$. Hence the distances have a finite uniform bound. A restriction only on accepted words would not justify applying the ceiling to this witness.

**Emptiness under the promise.** Search reachable types from the initial state with both heads on the left marker. Make the simultaneous move with clamping. If the maximum position increases, append one symbol chosen from the two bits and the right marker. Heads arriving together see the same symbol. Drop symbols strictly left of the new rear and retain the signed displacement. Stop outgoing moves at terminal states. Every real run projects to this graph. Every finite path can be realized by retaining the successive appended symbols and adding the right marker if still needed. Repetition of an absolute configuration precludes later acceptance and cannot create a new distance. Marking each type once therefore preserves reachability of acceptance. Under the promise only finitely many types occur, so the search either finds acceptance or exhausts the graph. It needs no bound as input. This gives no test of the promise and no running time guarantee.

## Adverse controls and verification limits

[The controls](controls.py) force a long wait at a fixed distance. For each width $w$ the finite control checks an initial block of $w$ zeros. At distance $w$ it then compares adjacent little-endian blocks bit by bit, carrying to test increment by one. On overflow it advances just the leader and halts. Other failures halt without expanding. Starting with the move off the left marker, the earliest hit of $`w+1`$ takes $`1+w+w2^w`$ moves. A word listing all blocks in order and then zero again realizes the hit on the right marker. This is a real exponential delay. The width is stored in the machine through its state count, and each individual machine has bounded distance. It cannot contradict the asymptotic bound for a fixed machine.

For widths one through eight I compared unconstrained type search with the explicit witness, its last-bit truncation and both accepting and rejecting final states. All 16 cases passed. I also compared the first times to each distance and to acceptance in the type search with those from direct simulation on all 1,023 words of length at most nine, through nine instructions. All 99 machines agreed. They included a change of leader through coincidence, an immediate loop, clamping at the right marker and 96 seeded transition tables. These finite checks test the conventions and search implementation.

Lean checked two counting arguments.

- [FirstGain.length_bound](Height.lean) bounds the number of pre-hit times assuming a finite vertex set, initial gain zero, downward steps of at most one, gains below the target and strict increases at repeated vertices. The graph construction and shortest-walk deletion supply these premises by hand.
- [MissingPrefix.count](Prefix.lean) bounds the number of distinct word-offset events assuming the replacement fits, leaves all other positions unchanged and has a prefix absent from the source set. The tape replay, multiplicity bound, summation and consequences are hand arguments.

Both axiom reports list only `propext`, `Classical.choice` and `Quot.sound`. I used Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. From the repository root, with `LEAN_PATH` set to the built Mathlib and dependency libraries, replay with

```sh
d=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-gap
python3 -B "$d/controls.py"
node graph/github_math.cjs "$d/review.md"
(
  cd lean
  lean --trust=0 -DwarningAsError=true "../$d/Height.lean"
  lean --trust=0 -DwarningAsError=true "../$d/Prefix.lean"
)
```

## Comparison

Ibarra and Tran, [On synchronized multi-tape and multi-head automata](https://doi.org/10.1016/j.tcs.2012.04.006), [author manuscript, section 7.1, Theorems 14 and 16](https://www.researchgate.net/publication/267077351_On_synchronized_multi-tape_and_multi-head_automata), distinguish undecidability of finite synchronization for one-way two-head DFAs from decidability of checking a supplied constant in a larger class. Their finite control simulation explains the bounded case. Here the all-input logarithmic ceiling supplies the reason that exploration terminates. I use the one-tape multi-head section for comparison and keep the present marker and halting conventions throughout the proof.

I checked the program index under head separation, the academic index under synchronized multi-tape automata, both citation directions on the DOI and the author text. The local S2AG CS snapshot of 2026-11-10 restricts citing years to 2020 onward and returned no outgoing references for this paper. The arXiv metadata window ran through 2026-12-25. No priority conclusion follows from this coverage.
