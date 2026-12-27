# What fragmentation costs on one history

SYNTH · [Static obstruction](scatter.md) · [Switch bound in Lean](Frames.lean) · [Finite controls](frames.py)

## Which choices are charged?

Write $`M=2^m`$, $s=m^2$, $`L=s\log_2 s`$ as in [the common distribution](scatter.md) at `07d25e963fb54e1747d45f95113e40b6b45b246a`. Use $n$ for the number of data and request pairs in the [stack problem](../tape-online-stack/reverse.md#target-and-devices) at `39d4c7620eab7014c578f7978b7f078270a79344`. Here $M$ is the length of **one submitted word**.

* **Cover calculation.** The split is in the random outcome. Equation (10) bounds the mass of each safe rectangle on its own split. The mixture pays no additional factor for the number of split labels. Even a menu of $F$ laws fixed in advance, followed by taking the best hit probability on each word, has mean hit at most $`F\,2^{-\Omega(m\log m)}`$ on this source by summing. This last estimate can be vacuous if $F$ is large. A new point mass designed for each word can always hit it.
* **Specifying ownership.** An unrestricted ordered choice of exactly half the positions takes $`\lceil\log_2\binom{M}{M/2}\rceil=M-O(\log M)`$ bits in a worst-case fixed-width code. The central coefficient is at least $`2^M/(M+1)`$. Forgetting owner orientation saves one bit. This cost is comparable to the length of the submission, even though the log fractional price is much smaller.
* **A recorded execution.** Fix the visit record before choosing individual donors, with one private history per owner. Use products on the two actual unions of positions. There is no extra charge for sending the split when the record already determines these sets. For a law across other labels, count only draws which match or are proved safe on this partition. The [genuine two-word failure](../tape-synth-adaptive/halves.md#why-the-fixed-test-needs-repair) at `9342ef8c25173ac93811a923494710f60b69a020` also applies here. On the fixed record, independent counting draws per name give the sum of actual negative log hits as in [ONLINE (4)–(5)](../tape-online-sparse/replay.md#charging-the-actual-words) at `6549f53351c246de754a2a2cc4263d57e279dc9e`. No independence of the submitted words is needed. A single word receives one charge even across many visits.

Grant [the stack record](../tape-online-stack/frontier.md#a-record-without-dormant-words) at `2a0dcc6368294749aab6d84ac6b025cc29a43f48`. The input is one-way and pausable, with a header and permanent marker. One finite-control head works on an initially blank two-way tape. A transition can also push an empty frame, append one bit to the top frame, or submit the top word and pop it for a stateless reply. No contents, length or depth are observable. All branches respect the cap and halt. Private choices are allowed with sound acceptance and one final verdict. A visit minimum below a level distinguishes a pop and rebuild from a frame carried across that visit. Prefix length increments assign intervals even if some visits append nothing. The physical ownership of a step is that of its departing cell in the corresponding visit. A narrow stop contributes one possible change of owner. Dormant frames and permanent tails cannot be assumed to have paid a submitted query.

## A joint bound on switches

Let $J$ be the number of junctions of the chronological visits. Select any $`f\ge1`$ distinct submitted frames with appends by both owners, even if interspersed with unselected operations. Count $`c_i`$ changes of owner between consecutive **appends to that frame**. Then

```math
\sum_{i=1}^f(c_i-1)\le J-1 . \qquad (11)
```

Keep only selected appends in chronological order and write down their owner bits. This string has at most $J$ changes, since each adjacent difference needs its own intervening junction. Delete a deepest remaining selected frame. Its bits are consecutive in the filtered string. During its lifetime every other frame that could append while it remained on the stack had to lie above it. Previously deleted and unselected frames cause no obstruction. A new frame at the same level is a different identity and has a disjoint lifetime.

Deleting a contiguous word with $c$ changes reduces the total number of changes by at least $`c-1`$, since the new join contributes at most one. Continue until one frame remains. Its own changes are exactly the remaining total. This gives (11). [Frames.lean](Frames.lean) proves the inequality for every sequence admitting these deletions, with the initial bound on chronological changes as a hypothesis. The stack-to-deletions argument is by hand.

Several nested frames can all have one switch at one common turn, so replacing the left side by the sum of the $`c_i`$ would fail. Conversely only $`(J-1)/v`$ selected frames can have $`c_i\ge v+1`$ for $`v\ge1`$. Without nesting the bound fails even for **two exactly balanced words**. Alternate appends to two indexed slots eight times with chronological owners `00111100`. Each word sees `0110`, so $`J=2`$ can give four switches in total. In a wide spatial split a change of visit requires a boundary crossing. For a narrow split remove at most one stop before counting crossings. The ownership changes in (11) can therefore force crossings when the fragmentation itself is forced. This says nothing about how far the head travels between crossings.

### Counting fragmented labels jointly

Assume the identities and lengths $`M_i`$ of the selected frames are already known. For an exact half with $c$ switches, give the first owner and the first $`c-1`$ switch positions. The last switch is forced by the equal totals because moving it one position changes the first owner's count by one in magnitude. For $`M_i=2w`$ the exact count is

```math
2\binom{w-1}{\lceil(c+1)/2\rceil-1}
 \binom{w-1}{\lfloor(c+1)/2\rfloor-1} ,
```

by the positive run lengths on each side. As usual, an impossible binomial is zero. Allowing all $`c_i`$ consistent with (11), there are at most

```math
2^f \binom{J-1+f}{f}\,M_{\max}^{J-1} \qquad (12)
```

ordered tuples of balanced labels. Distribute at most $`J-1`$ extra switches among $f$ frames, then describe the indicated positions. In particular the additional position bits beyond first switches are bounded by $`(J-1)\log_2 M_{\max}`$ before rounding, even for a tall stack. This is a count for an optional description of those partitions. It does not replace visit minima, lengths, replies, input cursors, work state or strip contents.

The [published stack example](../tape-online-stack/reverse.md#a-batch-with-one-common-turn) reverses frame order on the second traversal, retaining forward bit order inside each payload. The time cut between traversals separates two spans per frame. Actual spatial visits can subdivide them, and padding can make the word split very unbalanced. The example uses a synthetic predicate. We do not infer that any balanced genuine call is necessary there.

## A ceiling for the randomized source alone

In (2)–(3) of [the proof](scatter.md#one-placement), the ones of every word of the source have at most $t$ distinct high labels. Let $P$ be the least power of two at least $`4t`$, so $`P\lt8t`$. Eventually $`P\le2^{m-k}`$. Divide the whole table into $P$ equal consecutive groups according to an initial segment of those high bits. Choose a uniform half of the groups. Fix the complement to zero and allow every inside word giving a genuine NO with this outside. This rectangle is globally safe.

For any tested NO word, all its ones are in $`j\le t`$ groups. The hit probability is

```math
\binom{P-j}{P/2-j}\bigg/\binom{P}{P/2}
=\prod_{i=0}^{j-1}\frac{P/2-i}{P-i}\ge4^{-t}. \qquad (13)
```

These labels need at most $`P-1`$ switches. Thus the worst-word charge **on the support of this source**, still using globally safe rectangles, is exactly of order $`m\log m`$. The argument even holds with only $`O(m\log m)`$ switches allowed. This upper bound does not cover the full NO set. The split may agree with no visit history under test. In particular the common source in (10) cannot by itself prove a larger log price. A different physical placement can be stronger for bounded fragmentation.
