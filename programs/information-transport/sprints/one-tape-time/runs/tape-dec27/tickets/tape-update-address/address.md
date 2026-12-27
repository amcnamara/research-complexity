# An exponential edit cost for a short address

**UPDATE · candidate proof.** Even if we ignore all travel, an exact deterministic machine answering one query on a prepared line must change exponentially many distinct cells on most positive queries to a typical array. It can use fresh scratch space. The bound charges no particular overwrite of live data.

## Model and claim

Fix a finite deterministic transition table $M$ with $Q$ states and $G$ work symbols. Give it the whole initial work tape on the integer line, one head position and the initial state for free. This preparation $p$ may depend arbitrarily on the array and length. It must be the **same configuration before reading the first query bit** on all continuations. Even infinite advice is allowed.

The input is separate and one-way. In one step $M$ sees its state, the scanned work symbol and the current input letter. It may update the scanned cell, move by at most one in either direction, change state and consume zero or one bit. The end marker persists. An attempt to advance there consumes nothing. Count giving the one final answer as a terminal action, using two extra states if needed, included in $Q$. There is no clock, reset, coordinate readout or observation of when a step occurs. Pauses are unlimited. A permanent work boundary can be encoded with a marked symbol preserving the boundary. Count by $E$ the distinct positions whose symbol changes at least once through the answer, even if restored. Rewriting an equal symbol is free.

Let $`d\ge1`$, $`m=2^d`$, and let $A$ have $m$ independent uniform rows of $d$ bits each. On every $`i\,z`$ of length $`2d`$ the required answer is whether $`z=A[i]`$. Call a preparation exact if it halts and answers correctly on all those queries. For a nonnegative integer $e$ put

```math
F_e(A,p)=\{i:E_p(i,A[i])\le e\},\qquad c=6Q+2.
```

There is an explicit description budget $`L_M(n,e)=O_M((n+e+1)^c)`$ below. For each $`1\le r\le m`$,

```math
\Pr_A[\exists\,p\ \text{exact with}\ |F_e(A,p)|\ge r]
\ \le\ \min\{1,\,2^{L_M(2d,e)-dr}\}.
\qquad (1)
```

For example choose $`e=\lfloor 2^{d/(2c)}\rfloor`$ and $`r=\lceil 2^{3d/4}\rceil`$. For all sufficiently large $d$, outside an array exception of probability at most $`2^{-dr/2}`$, **every** exact preparation satisfies

```math
\Pr_{i\ \mathrm{uniform}}[E_p(i,A[i])\le e]\ \lt\ 2^{-d/4}.
\qquad (2)
```

Indeed $`L_M(2d,e)=O_M(2^{d/2})`$ and $`r-1\lt 2^{3d/4}`$. This lets the preparation optimize which addresses to favor after seeing $A$. The machine is fixed before drawing $A$. One can even take $`e=\lfloor 2^{d/c}\rfloor`$ and lose only an $`O_M(1/d)`$ fraction of addresses, by taking $`r=\lceil (L_M(2d,e)+2^d)/d\rceil`$. Only $d$ bits of entropy arrive on positive queries given the array. In all cases at most $`2d`$ input bits arrive.

## A common finite set of positions

First use a general suffix of $n$ bits. Freeze the **original** tape. On its cells draw both unit neighbor edges and the following directed jumps. For every state and each of the three input letters, follow the deterministic walk until just **before** its first event. Events are actual symbol changes, actual bit consumptions and terminal actions. Add a jump from the start to the position scanning the event. An infinite walk without an event gives no edge. A simultaneous change and advance gives one target, the site of the write. The same definition works for the stationary end marker.

Outdegree is at most $`D=3Q+2`$. Across any spatial cut there are at most $c$ distinct destinations of edges crossing it in either direction combined. In one direction unit edges have one destination. Every crossing jump first crosses by an event-free step onto that neighbor. Its continuation has the same frozen tape and is fixed by the arriving state and still current letter, giving at most $`3Q`$ further destinations. Crossings back and forth do not change this reasoning.

For completeness the ball of directed radius $R$ about the prepared head has at most $`P_c(R)`$ sites, where

```math
P_0(R)=1,\qquad P_{j+1}(R)=(2R+1)(1+(D+1)P_j(R)).
\qquad (3)
```

Choose a parent at the preceding distance for each reachable nonroot site. In the resulting finite tree of degree at most $`D+1`$ and diameter at most $`2R`$, crossing edges have distinct children. Hence at most $c$ edges cross any cut. In spatial order remove the path between the two extreme vertices. It meets every internal cut, has at most $`2R+1`$ vertices and leaves at most $`(D+1)(2R+1)`$ attached components. Every cut in the induced order of any component can be taken at an original cut, where at least one removed edge crossed. The new cap decreases by one, with no increase in diameter. A tree with cap zero has just one vertex. This proves (3), the growth argument of [the previous edit estimate](../tape-update-edits/edits.md#a-read-only-walk-has-polynomially-many-destinations) with the expanded edge set.

**Claim about changing tapes.** Take

```math
R=2(n+e+1).
\qquad (4)
```

This **one ball** contains every event position on every run changing at most $e$ sites. It also contains every site previously changed on any prefix of such a run. There is no assertion that every traversed position lies inside it.

Call a site old once it has changed, forever after. In chronological order retain each step that scans an old site or is an event. A retained step on a fresh site consumes a bit, makes a first change or terminates. Hence there are at most $`n+e+1`$ such fresh steps. Count even a simultaneous pair just once.

After $j$ fresh steps all retained positions so far are within $`2j`$ edges. An old-site visit inherits the bound from its first change. For a new fresh step, start immediately **after** the preceding retained step, using at most a unit edge from its position. Take the actual new state and current input letter there, including any effects of that preceding step. Up to the new event all intervening scans are fresh and event-free. The fresh event also sees its original symbol. Hence one frozen jump suffices to reach its position. If there is no preceding retained step, start directly at the prepared head. This proves the invariant by induction over all retained steps, regardless of how many old cells are rewritten or restored. Post-event head positions would need at most one more edge.

The graph is common even when two queries edit disjoint sets of cells. Rebuilding a separate graph after each first write would lose precisely this property.

## Erasing the distances

List the $s$ sites of the ball in order. Record their original symbols, a bit at each site identifying the initial head, and the initial state. The remaining gaps are the $`s-1`$ open intervals and the two exterior rays. Some intervals may be empty. Store this finite table for each gap.

* An entry specifies which end we enter from, the state **after** departing the listed site, and the input letter now under the input head.
* On the original gap, run until landing on a listed site. Return the end reached and the arriving state. Abort if an event is due inside the gap first, or if the walk stays inside forever. For an empty interval return the other end and the input state of the table immediately. Fill inaccessible inputs arbitrarily.

These tables need no distances or absolute positions. A return to the site just left is allowed. The table stops before **reading** any listed destination, which could by now contain an entirely different symbol. Even an infinite ray gives only a finite table. We count possible descriptions, without requiring them to be computable from an arbitrary infinite preparation.

A decoder given the suffix executes single steps on listed sites and uses a table for each departure. It maintains the current symbols, permanent first-change flags and input cursor. It aborts on a table abort, on changing site number $`e+1`$ in order of first change, or on repetition of a complete simulated configuration. For fixed input and description this is a finite configuration space. A repeat forces identical future behavior, so cannot be followed for the first time by acceptance. The decoder lists just the suffixes on which it reaches an accepting answer.

For a realized description, induct on simulated steps until stopping. Every completed excursion had no event inside its gap, so the gaps are still original. Each table return has the true state, side and unchanged input letter throughout the excursion. Each listed step uses the correct local data. This proves soundness even for a run exceeding the budget later. Conversely on any accepting run within budget, **every** event lies on a listed site by (4), all excursions return in finite time, and there is no reason to abort. The decoder therefore lists exactly the accepting suffixes of cost at most $e$. No bound on the length of slow or negative runs enters the argument.

Write $`b(u)=\lceil\log_2 u\rceil`$. Encode $s$ in unary with a terminator, use $`b(G)+1`$ bits per listed site and $`b(Q)`$ for the state, and allow $`6Q`$ replies at $`b(2Q+1)`$ bits each per gap. Pad to

```math
L_M(n,e)=
\left(2+b(G)+b(Q)+6Q\,b(2Q+1)\right)
\left(P_c(2(n+e+1))+1\right).
\qquad (5)
```

Hence for fixed $`M,n,e`$ the number of possible lists is at most $`2^{L_M(n,e)}`$. This statement about entire truncated decision functions holds without any array promise.

## Counting on the positive law

For an exact preparation the listed pairs form the graph of a partial function of $i$. Discard descriptions listing conflicting values at any address or fewer than $r$ addresses. Each remaining description fixes at least $r$ **specified** rows. Its probability of consistency with the random array is at most $`2^{-dr}`$. Union over the descriptions proves (1). There is no extra choice of which addresses to count, and no union over unbounded tapes. Slow negative suffixes cannot insert a single false pair.

This also yields a simultaneous bound. For $`\lambda\ge0`$ outside probability $`2^{-\lambda}`$, every exact preparation and every integer $`e\ge0`$ satisfy

```math
d\,|F_e(A,p)|\le L_M(2d,e)+\lambda+\log_2((e+1)(e+2)).
```

Apply (1) at the smallest violating integer if one exists and sum the telescoping weights $`1/((e+1)(e+2))`$.

## Where the argument stops

The common graph and gap proposal came from the supervisor after [the first-edit work](../tape-update-edits/edits.md) at `55dd54e551b75595d32627ed0d1d930d08428832`. That work bounds information acquired **from the intervening input** on one preparation. Here the small description constrains how much of the **old array** the machine can use over all cheap continuations. This is a single-query bound. Summing it over hypothetical queries on different runs would be invalid.

An unrestricted trie can take one free transition per input bit and answer in its last state. With random read access to array entries, saving the address and a column counter uses $`O(d)`$ writable bits. With nondeterminism on the very same line, prepare a delimited list of literal pairs $`i\,A[i]`$. With the input paused, branch to select a record or continue to the next. Reject if none was selected. Compare the chosen record and input in one pass through both, requiring both ends to match. This has zero edits, finite paths and exactly the required existential acceptance. The state and current letter on entering a region now allow many first stops there. Even the first jump can have unboundedly many destinations. An early guessed witness cannot be treated as a deterministic shared view.

The estimate does not yet apply to the residual membership function of a truth-table prefix at a given circuit budget. It requires a proof that the fast positives of such a function must reveal many bits of the preparation. No claim here has independent review.
