# Count only prefixes that are used

ONLINE · Candidate lower tail · [Compressed record test](frontier.py)

## The sharp exponent and a stronger question

Use [the stack and delayed task](reverse.md#target-and-devices) with independent fair pairs and $`1\le H\le\lceil\sqrt n\rceil`$. At each length $m$ one reply has at most $`2^{C\sqrt m\log_2(m+2)}`$ words for a fixed constant $C$. The rare polarity can vary. Each positive input must admit an accepting path and every acceptance is sound. Interior private choices are allowed. All paths obey the height, avoid underflow and halt.

There is a short comparison for the assigned power. Represent stack depth by a hidden integer, keeping the frame at level $i$ in indexed slot $i$. Each newly entered slot is already empty since every previous pop from that level erased it. A push only increases the depth. An append uses the current level, and a pop submits there before decrementing the depth. The previous [indexed comparison](../tape-online-ring/links.md#machine-and-costs) at `7fde29964d8c7adadf17590e1f3d3e6dab48b5ed` allows a logarithmic address field. Equivalently, log the entering and leaving heights at every visit for use in its proof. Thus the [indexed lower bound](../tape-online-ring/links.md#time-and-turns) gives exponent $`5/4`$ at the assigned cap. The comparison can hide the additional information from the stack control and does not require free RAM on the work tape.

Consider instead **how often many unfinished frames must matter**. Write $T$ for elapsed steps, $D$ for unit work displacements and $L$ for the sum of lengths of submitted words, with multiplicity. Then $`Z=\max(D,L)\le T`$. A frame is productive just after a step if it is nonempty then and will eventually be submitted. This is a statistic of the entire path, invisible to the machine. Mark a step when the work head moves or an input pair is consumed, counting a coincidence once. Write $`q_t`$ for the productive count after step $t$, and put

```math
W=\sum_{t\ \mathrm{marked}}q_t,\qquad
Q=\max_{t\ \mathrm{marked}} q_t,\qquad
A=1+D/n,\qquad U=W/n,\qquad \ell=\log_2(n+2).
```

Use zero for an empty maximum. Outside probability $`2^{-\Omega(n/\sqrt\ell)}`$ over the input, every accepting path satisfies

```math
A+U+\sqrt{UL}=\Omega(n/\ell^{3/2}).
\qquad (5)
```

In particular an arbitrarily long stack segment never popped, or one consisting of empty frames, generates no productive charge. The assertion also holds conditional on a positive input, since (1) has positive probability $`(1-2^{1-n})/2`$ by the rank $`n-1`$ of its lag matrix.

## Choose the stop as well as the spatial boundary

Start with [the two cases of the physical cut](../tape-online-ring/links.md#one-input-split) at the same revision. Drain remaining pairs after an early verdict without further work moves or stack actions. Those extra advances have zero weight. All work, pair and stack actions belong to the departing work cell. For the fixed work alphabet $`\Gamma`$ put

```math
g=\max(1,\lceil\log_2|\Gamma|\rceil),\quad
p=\lfloor\log_2 n\rfloor,\quad k=2^{p-1},\quad
s=\lceil n/64\rceil,\quad w=\lfloor n/(256g)\rfloor .
```

The following changes to the cut matter. Take the ordered list of work cells consuming just the **first half** of the first $k$ pairs, with multiplicity. Let $a,b$ be entries $s$ and $`k/2-s+1`$, counting from one. Within any $w$ candidate boundaries one can choose a boundary with at most $`4D/w`$ crossings and with sum of $`q_t`$ at those crossings at most $`4W/w`$. Each displacement crosses only one boundary. Each test excludes at most a quarter of the candidates, and a zero total excludes none.

* If $`b-a\ge w`$, use such a boundary in $`[a,b)`$ through halt. The two sides own the corresponding visits. Each consumes at least $s$ of the first $k$ pairs, so the [dyadic mixed rank](../tape-online-mask/rank.md#two-ways-to-get-rank) is at least $`n/(256\sqrt p)`$, using revision `1bf3bfb56edb6797f34d62b24c02155bc8231bd6`.
* Otherwise choose a stop immediately after some number $`k/2\le j\le k`$ of consumed pairs such that the stop's productive count is at most $`2W/k`$. This follows by averaging over these distinct marked advances. Use cheap boundaries in $`[a-w,a)`$ and $`[b,b+w)`$ for the prefix through that step. The first owner takes only the interior prefix visits. The second takes all exterior prefix visits and the whole suffix. Record the strip of at most $`3w`$ cells at the stop. The first owner consumes a subset of the first $k$ pairs of size at least $`k/2-2(s-1)\ge3n/32`$. Each of their indices shifted forward by $k$ lies on the other side. Rows at these shifted indices against the original columns give a unit triangular minor, since there is no lag strictly between $k$ and $`2k`$. The mixed rank is at least $`3n/32`$, exceeding the strip bill of $`3n/256`$ bits by a linear margin.

End visits at the selected crossings and at the narrow stop, counting a coincidence once. Include the suffix as one visit in the narrow case. Denote the number of junctions by $J$ and the sum of their productive counts by $P$. In both cases

```math
1+J=O(A),\qquad P=O(U).
\qquad (6)
```

The variable stop avoids any blanket charge of $H$ frames for a single potentially crowded time. Retain the usual ordinary record, including case, boundaries, stop index, crossing directions and new head and state, input cursor and held symbol, and the strip and continuation fields in the narrow case. The stop follows a consumption. No unrecorded suffix input has yet been read on that step. The first-owner and second-owner sets of consumed pairs are fixed by the record.

## A record without dormant words

For each visit give the entering and exiting stack heights and the **minimum height during the visit**, counting both endpoints. Denote these by $`d_{v-1},d_v,c_v`$. Levels are numbered from one at the bottom. At junction $v$ define

```math
f_v=\min\bigl(\{d_v\}\cup\{c_u:u\gt v\}\bigr).
```

Exactly the bottom $`f_v`$ current frames are never submitted. Indeed the old frame at level $i$ disappears precisely when the height first falls below $i$. Thus this future floor is already specified by the visit fields. At every junction list only the productive levels. For each list entry give its level, current length, eventual submitted length and actual reply. Every unlisted level above $`f_v`$ is empty at this junction. No contents of the permanent bottom segment are recorded.

Decode the list entries as follows.

1. Across visit $v$ an incoming productive level $`i\le c_v`$ carries the same frame out, with a nondecreasing prefix length. It stays productive. Associate its two entries.
2. If $`i\gt c_v`$ the incoming frame is submitted in this visit. Even if the list on exit includes the same level with exactly the same fields, the outgoing entry starts a new name. Any other outgoing entry with no incoming associate also starts a name. Its earlier contents were empty or its frame was freshly pushed.
3. A name ends at the visit popping that frame. Length increments from zero through the final length give consecutive intervals written by the successive visits. Combine all intervals by owner, retaining order. Every name has at least one entry and corresponds to one distinct pop.

Hence for $h$ names of lengths $`m_i`$, we have $`h\le P`$ and $`\sum_i m_i\le L`$. The minimum is important even when both endpoint heights agree. For instance a visit can replace a one-bit frame with another of the same length by popping, pushing and appending. A visit leaving the frame alone would have a different minimum.

## Simultaneous replay

Choose for every name a product of the two owners' word fragments contained in its recorded reply. Retain paths whose named words lie in these products. As in [whole-visit pasting](../tape-online-ring/links.md#pasting-entire-visits), take one retained donor for all visits of each owner. The intersection conditions for all the names hold on each donor before mixing.

Replay by local steps. Each owner sees its own work cells, as all writes are to departing cells. Across a junction the ordinary fields reconcile work state, position and the held input symbol, including on pauses. In the narrow suffix the exterior is the second donor's and the recorded strip restores the interior. Each visit starts at its donor's height. Up to any step reached with its donor's replies it therefore performs the same pushes, appends and pops and stays within the original cap. No transition can inspect the hidden frames.

A pop of a frame loaded entirely in the visit, including a previously empty frame, sees the donor's own bits. For a frame with an incoming productive prefix the pop is the first descent below its incoming level. Earlier nested operations may depend on other replies. By induction they have followed the donor, so the current word consists exactly of the recorded owner intervals recombined from the two donors. The chosen product ensures the same reply. No donor can ever pop a permanent incoming frame, since the recorded later minima forbid that descent. This proves the induction even for empty calls, repeated use of a level, different visit durations and a pop on the step causing the stop. Safety requires no test by the machine. A mixed accepting path need only exist and need not satisfy its donors' resource bounds.

Thus the product of the two input projections is positive. The [mixed-difference bound](../tape-online-mask/rank.md#any-split-of-the-positions) gives mass at most $`2^{-r}`$ for rank $r$. The internal quadratic terms cancel. The two difference spans are orthogonal under the mixed matrix, so their codimensions sum to at least $r$.

## Count records and reply products

We can assume $`D\le n^2`$. Also assume $`L\le n^3`$ if $`W\ge1`$, since otherwise (5) follows from $`\sqrt{UL}`$ alone. When $`W=0`$ there are no productive fields or names and no submitted length has to be specified. Thus every required field costs $`O(\ell)`$ bits, even if a never-submitted tail is arbitrarily long. Use fixed widths at known $n$ and counts for lists. By (6) the total ordinary and stack record outside the strip costs $`O((A+U)\ell)`$.

For a length $m$ with $K$ rare words, either reply has a cover by at most $`K+1`$ rectangles at any owner split. Use singletons for rare words. For the other reply take each row containing a rare word with its common columns and pool all remaining rows. So by Cauchy–Schwarz the log cost of all named choices obeys

```math
\sum_{i=1}^h\log_2(K_{m_i}+1)
\le h+C\log_2(n^3+2)\sqrt{hL}
=O\bigl(\ell(U+\sqrt{UL})\bigr).
```

Here $`K_m`$ is the rare count at length $m$. Use cost zero for the empty list. A record admitting a path violating (5) with a sufficiently small implied constant $`\delta`$ has combined cost at most $`O(\delta n/\sqrt\ell)`$ before the strip. Count all such records with all their product labels. For each, the projected input rectangle above suffices regardless of ambiguity. The total exceptional probability is bounded by

```math
2^{O(1)+O(\delta n/\sqrt\ell)}
\left(2^{-n/(256\sqrt p)}+2^{3n/256-3n/32}\right).
```

This proves (5). No union over private guesses, local operation sequences or elapsed durations is required.

## Time versus productive depth

Since $`U\le QA`$, paths with $`Z\le n`$ have left side in (5) at most $`O(1+H+\sqrt{Hn})=o(n/\ell^{3/2})`$. For larger $Z$ use $`A\le 2Z/n`$ and $`Q\le H\le n`$. The left side is at most $`O(Z(1/n+\sqrt{Q/n}))`$. Thus on the same good inputs

```math
T\ge Z=\Omega\!\left(\frac{n^2}{\ell^{3/2}\sqrt{1+nQ}}\right),
\qquad Z=\Omega\!\left(\frac{n\sqrt{n/H}}{\ell^{3/2}}\right).
\qquad (7)
```

For $`Q=0`$ the original inequality even forces $`D=\Omega(n^2/\ell^{3/2})`$. For every fixed rational $`0\le\beta\le1/2`$ the cap $`H=\lceil n^\beta\rceil`$ gives power $`3/2-\beta/2`$ by (7) and the [one-head construction](reverse.md#prices-on-the-physical-tape). In particular constant depth retains power $`3/2`$, and the assigned depth gives $`5/4`$. The exponent lower bound already permits any number of sound private choices while the stack is nonempty.

Fix $`d\ge0`$ and consider paths with $`T\le n\sqrt{n/H}\,\ell^d`$. Then $`A=o(n/\ell^{3/2})`$. Either $`U=\Omega(n/\ell^{3/2})`$ or $`UL=\Omega(n^2/\ell^3)`$. Since $`L\le Z`$ and $`Z\gt n`$, both imply

```math
W=\Omega\!\left(\frac{n^3}{Z\ell^3}\right),
\qquad W=\Omega\!\left(\frac{n^{3/2}\sqrt H}{\ell^{3+d}}\right).
\qquad (8)
```

All advances without work moves together contribute at most $`nH=o(n^{3/2}\sqrt H/\ell^{3+d})`$. Thus (8) holds even summing only on work moves. At the assigned cap this forces at least $`n^{7/4}`$ productive frame incidences up to logs. The construction has at most $`HT`$ incidences, matching this power. By discarding displacements below half the bound in (8) divided by $T$, at least half the necessary incidences remain. At least order $`n\sqrt{n/H}/\ell^{3+d}`$ work moves must therefore each see at least order $`H/\ell^{3+2d}`$ nonempty frames destined for submission. An initial rush of empty pushes does not pay for this requirement.

## Finite replay test

Run `python3 -B frontier.py` here. [The test](frontier.py) enumerates all legal eight-step traces through height three with idle, push, append either bit or submit. It uses three different partitions into four alternating visits, with a short palindrome test whose polarity changes with length. It reconstructs all owner intervals from the record alone and checks them against the true histories. The rectangle label fixes the shorter owner fragment, ties to the first owner.

Across 149,067 paths with cuts there are 46,088 names, 19,236 continuations and 224 live rebuilds. Against a representative of each of 3,147 labeled records all 291,840 directed comparisons with other members preserve replies. Against representatives of 2,095 records without product labels there are 16,124 failures. The test covers the stack part of the replay. The geometry, general induction and asymptotics are hand arguments.
