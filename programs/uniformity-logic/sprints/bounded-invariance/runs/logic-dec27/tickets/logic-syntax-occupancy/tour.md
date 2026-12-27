# One simple stretch can realize the entire placement factor

**Candidate answer to the auxiliary question.** Under the all-input
unit span cap with designated tests of one pair, the ratio $e/(s+1)$
on a reachable request-free component stretch $`[s,e)`$ of a simple
initial path can grow as $`\Theta(\log(s+2))`$. One fixed machine
attains this for infinitely many stretches at different widths.
At span $d$ it can see the same arbitrary binary interval at every
one of the $d+1$ middle positions on **one input**, in one stretch.
The bound for arbitrary simple paths in
[stretch.md](../logic-syntax-probes/stretch.md) is therefore tight.

This is a statement about the unit span promise, without a sublogarithmic
budget on the setup. The tour is optional. Short routes between its
configurations exist, as shown below. We use no premise from the
logarithmic-request upper construction.

## A width-preserving instruction

At entry the positions satisfy $`T\le P\le L`$, with $`L-T=d`$.
Identify these heads with physical heads $`1,2,3`$. There is no
position test during this mode. At the start of each tick write

```math
h=P-T,\qquad x_i=\text{bit at }T+i\quad (0\le i\le d),\qquad y=x_d .
```

Store the two bits $`x_{-1}`$ and $`x_{h-1}`$ preceding $T$ and $P$,
a phase $`\phi`$ and the parity of $h$. At entry with $`h=0`$ the two
preceding bits may be initialized to a common virtual bit. It is
used only in the first window and in the remembered bit before a
head which has not moved. Reject on missing required current bits.

Select the pair of adjacent offsets $`i,i+1`$ containing $h$ with
$`i\equiv\phi\pmod 2`$. Exchange the two offsets precisely if

```math
x_i\ne x_{-1}\quad\text{and}\quad x_i\ne y . \qquad (1)
```

If $`h=i`$, the tested bit is the one under $P$. If $`h=i+1`$, it is
the remembered bit preceding $P$. The fictitious pair at the left
has $`i=-1`$, making the first condition false. At the right $`i=d`$
makes the second false. Thus the new offset $h'$ stays in $`[0,d]`$
on every word, including when adjacent heads start together.

Advance $`T,L`$ one place and $P$ by $1+h'-h$. Toggle the phase,
update the offset parity on exchange and retain the preceding
bits for the next tick. For zero or one middle moves, use one
instruction, retaining the old preceding bit for a stationary $P$.
For two, first move $P$ alone once, saving the old control in a
distinct intermediate state, then move all three. Use the new bit
under $P$ before this second move as its next preceding bit. In
the intermediate state $P$ is at most at the old $L$. Occurrence
of the right marker on the final move is safe. The next tick can
halt immediately. The span is always $d$ and no input bit is
prescribed in this mode.

## The graph read from one word

For the proof form vertices

```math
(x_{-1}x_0\ldots x_{d-1},\phi,h)
\in\{0,1\}^{d+1}\times\{0,1\}\times\{0,\ldots,d\}.
```

There are two outgoing edges labelled by $y$. Shift the word one
bit, appending $y$, toggle the phase, and use (1) on the offset.
For a fixed word, phase and appended bit the offset map is a
product of disjoint transpositions. Both endpoints of each pair
use the very same $`x_i`$. Each vertex has two incoming edges since
each choice of the discarded bit gives exactly one predecessor
offset and the old phase is fixed.

The graph is strongly connected. First feed $d+1$ zeros to get an
all-zero word. A further zero here toggles phase without changing
offset. Starting on zeros, feed one, followed by $d+1$ zeros.
On insertion and on the last step there is no exchange since
$`x_{-1}\ne y`$ and the alphabet is binary. In between, the lone
one passes through indices $`d-1,d-2,\ldots,0`$. Choose the phase
so that it selects $`i=d-1`$ on that first interior tick. The moving
one and the phase change parity together. Thus the successive
permutations exchange

```math
(d-1,d),\ (d-2,d-1),\ \ldots,\ (0,1).
```

The composition sends $d$ to zero and every $`h\lt d`$ to $h+1$.
One may now reach any desired offset and phase on zeros. To finish
at a specified vertex, feed its $d+1$ word bits. Choose the starting
phase for the desired final phase. This fixed suffix permutes the
offsets, so start at the unique required offset.

The finite balanced connected graph has an Euler circuit. For
example exhaust unused edges until returning to the start by
balance, then splice further such circuits at visited vertices
with unused exits until every edge has been used. Rotate the
circuit to begin with any desired edge. Its edge count is

```math
N=8(d+1)2^d . \qquad (2)
```

Supply the edge labels successively at the leader. The old word
and each new letter fix the whole next word, including the middle
symbol at its new location. This is an ordinary sliding window on
**one** binary word. Neither the trailer nor the middle reader gets
an independent choice of bits.

Each edge has a distinct relative record at tick start. The offset,
phase, previous trailer bit and closed bit interval recover its
source and label. The extra intermediate records are also distinct.
The state distinguishes a first solo move just taken, retains the
old control, and subtracting one from the current offset recovers
the old offset. The two extremes and their closed interval have
not changed. Thus all these cuts form a simple path. One more
letter, the first edge label again, would give the very first
record again at the next cut. This proves that the whole projected
walk is in one strongly connected component of the request-free
control and current-symbol graph. Stop the simple path just before
that repetition, losing at most one outgoing instruction in the
length count.

The component contains only states of this mode, since it has no
exit back to setup. The extreme names $`T,L`$ always have equal
moves even at the intermediate instructions. Thus away from ties
their order is nonpositive in the sense of
[the occupancy estimate](../logic-syntax-probes/occupancy.md).
The interior offsets alone give a normalized count of order $d$.
For each fixed positive $k$, all but a vanishing fraction of the
edges have both adjacent intervals containing every binary
length-$k$ factor. Indeed, discard the offsets within $`\sqrt d`$
of an end. On either remaining interval the fraction missing a
specified factor is at most
$`(1-2^{-k})^{\lfloor\sqrt d/k\rfloor}`$ by disjoint blocks.
Sum over the two sides and all factors. This tests precisely
placements beyond the local omission condition.

## Setup, simplicity and the time ratio

Use the [one-pair width traversal](../logic-syntax-onepair/onepair.md)
at `8aeb821de214fe4e3efe2eea55194881427ecb65` up to a completed
width. The property used is the return at each $`d\ge6`$ to
$`T=P`$ and $`1^d`$ before the leader, in $`O(2^d)`$ total instructions
from the initial configuration. Its tick and finite bookkeeping
take a bounded number of instructions per consumed leader bit.
All equality readings in this preparation use heads $`1,2`$, and
can be charged as designated instructions. A one at completion
continues the old growth rule. A zero enters the new mode without
consuming this zero. A missing bit halts. The old all-input unit
cap covers every prefix through this decision. The new part has
constant span and terminates at the right marker. In particular
the unit cap holds on every finite input. This setup can spend
linearly many requests in the length of a word.

At the chosen entry take the vertex with word $`1^{d+1}`$, offset
zero and phase zero, and the first edge with label zero. Keep the
new states separate from all preparation states. Erase any repeated
relative records in the initial part, including the control, named
offsets and closed interval as in
[windows.md](../logic-syntax-three/windows.md) at
`d68e9910d951af4f923ad27930edfe81718a9a8e`. Translation preserves
every equality and the extension at the leader. The simplified
prefix therefore still reaches the entry record and can use the
same tour. No record of the prefix coincides with a tour record.

At the resulting entry time $s$ we have $`s=O(2^d)`$. Conversely
the prefix can be realized on at most $s$ bits through the
current maximum, so $`d\le\lceil\log_2(s+2)\rceil`$ and
$`s+2\gt 2^{d-1}`$. Together with (2) this proves the claimed ratio.

## Why mere occupancy leaves a gap

Between any two prescribed tick vertices the construction above
takes at most $`O(d^2)`$ steps by repeated impulses. A prescribed
initial edge can be taken first and a final edge supplied at the
end. Thus even if one could exit this mode from a selected record,
the long path to that record could be replaced by a short one.
This growth of $e/(s+1)$ on simple paths does not establish it
on shortest paths. To force a sublogarithmic number of tests one
would need delays that survive shortcuts on successive scales.
