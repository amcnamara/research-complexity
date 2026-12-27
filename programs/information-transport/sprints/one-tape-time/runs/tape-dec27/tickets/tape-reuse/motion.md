# When reuse forces fresh head movement

Consider one deterministic machine with a pausable one-way binary input, a permanent end marker, one initially blank two-way work tape and a single final bit. There is no external clock, reset, advice or length input. A step reads the two current symbols, writes the current work cell and moves each head at most one place. Charge **work-head moves** through the answer, including work after input ends.

Fix any prefix and start immediately after the advance past its last bit, before reading the next bit. The entire configuration is common to all completions. The tape may contain arbitrary encodings, copies and auxiliary states. For the empty prefix use the initial configuration. Fix a suffix length $`n\ge 1`$ and one answer value. Let $`A`$ consist of all suffixes yielding that value. Normalize early termination by draining the remaining input with the work head stationary, keeping the answer, then halting on the marker. This adds no moves. Write $`q`$ for the fixed number of states after normalization and $`g\ge2`$ for the work alphabet size.

**Consequence.** If $`A`$ has at least $`2^{\rho n}`$ words and distinct words are at Hamming distance at least $`\delta n`$, for fixed $`\rho,\delta>0`$, then all but a $`2^{-\Omega(n)}`$ fraction of them require $`\Omega(n^2)`$ additional moves from that cut. The constants are uniform over prefixes for this machine. The cost is on each indicated run. No sum over overlapping suffixes is required.

## A finite criterion

For $`1\le h\le n`$, partition the $`n`$ coordinates arbitrarily into parts of at most $`h`$ positions each. Allow an arbitrary set of patterns in each part and take their Cartesian product. Call the result a box. For a probability law $`\mu`$ supported on $`A`$ define

```math
D_h(A,\mu)=-\log_2\max_{B\subseteq A,\ B\ \mathrm{a\ box}}\mu(B).
```

Maximize over the partition too. This is a property of the answer set and law, independent of any machine. It is unchanged by coordinate permutations and fixed bit flips, and nonincreasing in $`h`$. With a common $`h`$ it adds on independent products of answer sets with their product law. Indeed the two projections of any box are boxes after empty parts are dropped, and the product of any two admissible boxes is admissible. This composition concerns the statistic alone.

**Claim.** For any integer tile width $`w\ge1`$ and crossing budget $`c\ge0`$, put $`s=\lfloor n/h\rfloor`$ and $`r=c+s`$. If $`M`$ is the number of work-head moves from the cut, then

```math
\Pr_{\mu}[M\le wc]\ \le\ U\,2^{-D_h(A,\mu)},\qquad
U=w(r+1)\binom{n+r}{r}(15q)^r(wg^w)^s .
\qquad (1)
```

The proof also covers the event of **some** fast accepting continuation in a nondeterministic machine from **one fixed entry configuration**, provided every acceptance from that configuration belongs to $`A`$. It suffices to pick one such path per fast word. A nondeterministic machine need not share that entry configuration after reading the prefix. The rejecting-path version requires deterministic correctness or an independent soundness hypothesis for that polarity.

## One record for the run

Partition the work tape into intervals of $`w`$ cells. Among the $`w`$ shifts, each unit move crosses a tile boundary exactly once in aggregate. Choose one shift having at most $`c`$ crossings on this run and record it. Anchor indices at the common starting head. Count input advances locally for the tile of the **old** head. After every $`h`$ advances on that tile, mark it and start its next window, even if this step also crosses. Windows of one tile can contain multiple visits. There are at most $`s`$ marks in all.

An event is a crossing, a mark or both. End a visit just after the event step. The final visit ends at the halt. Save the following for each event in chronological order.

* The type has five possibilities, a left or right crossing with or without a mark, or a mark alone. Save the state after the step.
* Save the number of suffix bits consumed by then and the symbol now under the input head, possibly the marker.
* At a mark save the updated contents of the **departed window's tile** and, if still in it, the new head offset. On a crossing the head lands at the unique incident cell in the adjacent tile.

No elapsed times are saved. The initial head and these entries fix all event head positions, the sequence of tiles and the window labels. The last visit ends on the marker and need only halt with the specified answer. For $`j\le r`$ events the input counts form a weakly increasing list in $`\{0,\ldots,n\}`$, with $`\binom{n+j}{j}`$ possibilities. The list permits arbitrarily many crossings while reading the same bit. Bounding each of the $`r+1`$ choices of $`j`$ by the largest factors gives $`U`$ in (1), including the shift. Only marks pay for tile contents.

## Why one record gives a box

Group all chosen runs with the same record. A visit entering at consumed count $`a`$ and exiting at $`b`$ consumes exactly $`[a,b)`$ in zero-based indexing. All its steps see only this interval and possibly position $`b`$. That last symbol agrees across the group by the event record or the final marker. This also covers $`a=b`$, when a whole visit can depend on just one paused symbol. The coordinates consumed by the visits of each tile window therefore give a common partition into parts of size at most $`h`$. Ignore empty parts.

Choose one donor from this group independently for each window, including windows with no advances. Take each part of the input from its donor. Concatenate the donors' visits in record order, retaining every step within the selected visits. The following invariant proves that this is a run.

1. At entry, each tile holds the contents of its current window's donor at the corresponding visit boundary. Initially every donor has the same tape. The control and heads agree there too.
2. The active donor reads its own symbols, including the right endpoint if needed. It can perform its entire visit, however long that takes. Other tiles are unchanged in every donor on this visit.
3. At a crossing the state and heads agree for the incoming visit. At a mark the snapshot gives agreement for the new donor on exactly the tile that changes windows. If both happen together these conditions hold simultaneously. The final visit needs no saved tape, head or duration.

Thus the product of all observed patterns is contained in $`A`$. The mixed run need not be fast. Consequently the proof needs separation in the full answer set. A selected subfamily alone can have large distance while the other members admit the mixed word. Each record covers fast inputs of mass at most $`2^{-D_h(A,\mu)}`$, proving (1).

Two checks show where the agreement matters.

* Take $`h=3`$ and start at the last cell of a tile. On the first tile remember a first bit in the state, advance input without moving, compare to the paused second bit and cross on success, dropping the remembered bit. On the next tile compare that same second bit to the third. No marks occur. With the post-crossing symbol omitted, `000` and `111` have matching event data but taking the first part from one and the second from the other produces `011`, which fails.
* Take $`h=2`$ with no movement. Keep the first bit in the cell, require two zeros, then compare the last bit to the stored one. Use a fixed control after the first two bits and erase the cell on success. On `0000` and `1001` the two marks see a zero and the end marker respectively. Without the first snapshot all other event data agree, yet `0001` fails.

## Distance and limits

If every pair of distinct members of $`A`$ differs on more than $`h`$ positions, any nonempty box in $`A`$ is a singleton. Otherwise varying one part gives a forbidden pair. More generally every box lies in a single connected component of the graph joining members at distance at most $`h`$, since one can change the parts successively.

For the consequence take uniform $`\mu`$ and $`h=\lfloor\delta n/2\rfloor`$ for sufficiently large $`n`$, so $`D_h\ge\rho n`$ and $`s`$ is bounded. Choose $`w=\lfloor\alpha n\rfloor`$ and $`c=\lfloor\beta n\rfloor`$. The binomial bound $`\binom{n+r}{r}\le(e(n+r)/r)^r`$ gives

```math
\limsup_{n\to\infty}\frac{\log_2 U}{n}
\le (\limsup s)\alpha\log_2 g
+\beta\log_2\!\left(15qe(1+1/\beta)\right).
```

First choose $`\alpha>0`$ small and then $`\beta>0`$ small to make this less than $`\rho/2`$. Thus the fast fraction is at most $`2^{-\rho n/2}`$ eventually. Using a separate fixed-width index or timestamp at every crossing would lose this conclusion at a linear number of events.

**Ceiling for (1).** A nontrivial bound from this particular right side requires $`\log_2 U\lt D_h\le\log_2 |A|`$ because a heaviest singleton is a box. Set $`D=D_h`$. Already $`ws\le\log_2 U`$ and $`r\le\log_2 U`$. Also $`\binom{n+r}{r}\ge(1+n/r)^r`$ by the product formula. Hence any such parameters satisfy

```math
wc\lt\frac{D^2}{s\log_2(1+n/D)} .
```

**Both answer values.** Suppose one side $`Y`$ has $`1\le |Y|\le 2^a`$. If $`Y`$ is empty the answer is constant and its nonempty side is one box. For $`A=Y`$, $`D_h\le a`$. For $`A=Y^c`$, take consecutive chunks of $`h`$ bits, shortening the last if needed. Walk the trie of $`Y`$ by chunks. Each negative word has a first missing edge. At each live internal node, fix the path to it, allow all missing next chunks together and leave later chunks unrestricted. This gives one box contained in $`Y^c`$. Each depth has at most $`|Y|`$ live nodes, so for every law on the negative words,

```math
D_h(Y^c,\mu)\le a+\log_2\lceil n/h\rceil\le a+s .
```

For $`Y=\{0^n\}`$ and the uniform law on words of weight one, each admissible box must forbid the zero pattern on at least one part. It captures mass at most $`h/n`$, attained by requiring a nonzero pattern in a chosen part of size $`h`$. Thus the chunk factor can matter.

The extra $`s`$ is already paid in (1). Since $`(15q)^r\ge 2^{s+r}`$, a strict bound below one on **either side** implies

```math
ws+r+r\log_2(1+n/r)\lt a,\qquad
wc\lt\frac{a^2}{s\log_2(1+n/a)}
\quad (a>0).
\qquad (2)
```

For $`a=0`$ no strict bound is possible. A free trie suffices for this obstruction to a counting proof. Its transitions have no claimed efficient tape implementation. In particular, changing polarity or conditioning on a common prefix alone cannot evade the catalogue ceiling for (1). The [program's gate-list estimate](../../../../../../BASELINE.md) costs $`a=O(S\log S)`$ for $`S`$ at least the address length with two binary gate types, unary negation, free input wires, at most two named constants and a named output. A prefix cannot increase that count. Taking $`a\le n`$ by truncation caps a single such charge below $`a^2`$ moves. This calculation is specific to the global record bound (1). It leaves open stronger counting, separate local matching and proofs forcing multiple disjoint costs.

## Verification and attribution

[Visit.lean](Visit.lean) proves `TapeReuse.paste` for arbitrary local visit relations that inspect the indicated inclusive interval and update just the active tile. The shared record fixes the entry and exit requirements of those relations. `TapeReuse.unique` proves equality of donors under single-part isolation, closure of the legal word format under mixing, and soundness of the visit model. Use the end marker at and beyond $`n`$. The legal word format is binary before $`n`$ with this constant tail. This is a formal check of the substitution step. Extracting this model from machine runs, counting, the distance premise and the asymptotics above are hand proofs.

From the repository root, with the pinned Lean 4.19.0 toolchain in `lean/`, run

```sh
file="$PWD/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse/Visit.lean"
(cd lean && "$HOME/.elan/bin/lean" "$file")
```

Both axiom reports list `propext`, `Classical.choice` and `Quot.sound`.

The underlying window construction has close precedents. [Thistlethwaite, section 3, simultaneous multi-window splicing](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L84-L120) uses intact blocks and permits separate matching of each slot. [Khanukov, v1.0.1, local time and compatibility](https://github.com/khanukov/mcsp-adaptive-splicing/blob/v1.0.1/paper.tex#L65-L95) already uses the consuming step, local counts, post-step symbols and region snapshots. Both store times in local records. These are December 2026 preprints. [Viola's simulation, section 3](https://theoryofcomputing.org/articles/v018a010/v018a010.pdf#page=6) also describes crossing-ordered simulations. Here the donors agree on one global record. The trade is freedom to concatenate unequal-duration visits and count all cursors together, with a weaker choice of donors. No external lower bound or compilation of the preprints is assumed. Priority for this combination is open.
