# Infinitely many large ratios on one continuing path

**Strengthening of the auxiliary answer.** There is a fixed
machine under the all-input unit span cap, testing only physical
heads $`1,2`$, with one infinite simple initial path of bit records
on which infinitely many request-free component stretches
$`[s,e)`$ have

```math
e/(s+1)=\Theta(\log_2(s+2)).
```

The path goes on to larger and larger spans after each of these
stretches. Every finite prefix is realizable on a finite input.
This adds an exit to the [single tour](tour.md) while retaining
a positive fraction of the full record count. As there, setup can
use many requests. The construction is independent of the earlier
logarithmic-request upper bound.

## Blocks, arms and an observable exit

Use $`T,L,P`$ as physical heads $`1,2,3`$. Complete each width by
the [one-pair traversal](../logic-syntax-onepair/onepair.md)
at `8aeb821de214fe4e3efe2eea55194881427ecb65`, with $`T,L`$ the
tested rear pair and $P$ the leader. At a completed width the
rear pair coincide and the interval before $P$ is all ones.

At widths $2d$ with $`d\ge3`$ odd, allow the choice of a tour. A
one at the leader invokes the usual growth step. A zero arms
the tour. Move $L$ to the first zero, exactly at $P$. Now move
all three heads one bit. The old interval of length $2d$ has
shifted one bit to the right, replacing its last one by zero.

Regard this interval as $d$ pairs of bits $`(b,x)`$, with $b$
first. Keep the $b$ bits in the control by reading them and
moving all heads one more bit. At subsequent tick starts **the
actual heads are on the second bits** with the preceding first
bits remembered. Each head now has a well-defined block position.
In block units $`T\le P\le L`$ and $`L-T=d`$. Let $`h=P-T`$.

As in [the first tour](tour.md), remember the preceding $x$
at $T$ and $P$, the parity of $h$ and a phase. Initially the
preceding $x$ at $T$ is one, that at $P$ is zero, the parity
is odd and the phase is zero. Write $`b_i,x_i`$ for the block at
offset $i$ from $T$, and $`y=x_d`$. The new rule is

```math
b_d=b_0\mathbin{\oplus} x_0\mathbin{\oplus}1 . \qquad (1)
```

Here $`\oplus`$ is addition modulo two. If (1) fails with $`b_d=0`$,
enter the exit protocol below, without taking a tick. Any other
failure rejects. On success $y$ is unrestricted. Use exactly the
offset rule of the first tour on the $x$ letters. In particular
the two fictitious edge pairs cannot exchange on **any** input.

If the required number of block advances of $P$ is two, first
let it advance one block alone. Now move $`T,L`$ one block together,
moving $P$ with them if it still needs an advance. Each block move
consists of two bit moves. Remember the new $b$ bits as they are
passed. A stationary head retains both its block and its preceding
$x$. This keeps the actual span at exactly $2d$ even between
moves. Use disjoint intermediate states retaining the old control,
the move choice and substep, and the bit left behind by $T$ when
it has moved. All of this requires only a fixed set of states.

## The directed graph of valid ticks

The vertices are

```math
((b_i)_{0\le i\lt d},(x_i)_{-1\le i\lt d},\phi,h)
\in\{0,1\}^d\times\{0,1\}^{d+1}\times\{0,1\}\times\{0,\ldots,d\}.
```

Each outgoing edge chooses $y$, appends (1) and $y$ to the
respective rows, shifts, toggles phase and permutes the offsets.
Each vertex has indegree two. The missing old $`x_{-1}`$ has two
choices. The old $`x_0`$ is known from the new preceding bit.
The old $`b_0`$ is recovered from (1) and the new last $b$.
The offset permutation is invertible for each such choice.

Here is a connectivity proof including control of the additional
row. Feed $d+1$ zeros to the $x$ track to clear it, including
the remembered bit. On zeros each tick complements the departing
$b$ and rotates the row. The offsets stay fixed.

* To reach any $b$ row and phase on zeros, allow $3d$ or $4d$
  ticks. The parity choice is possible because $d$ is odd.
  Choose the first $d$ input letters and use zeros thereafter.
  Relative to the all-zero input, each one changes exactly one
  final $b$ coordinate. It prevents the complement when that one
  is discarded $d$ ticks after insertion. The $d$ possible
  discarded positions have distinct residues modulo $d$, so all
  changes can be prescribed. The $x$ track is clear again.
* To change just the offset, use $6d$ ticks on zeros, inserting
  ones at steps zero and $3d$ only. The two changes of the $b$
  coordinate cancel, since their residues agree. The baseline
  $6d$ complements each coordinate six times. The two impulses
  have opposite initial phases and do not interfere. Exactly one
  makes the full descending sweep of adjacent transpositions of
  [the impulse argument](tour.md#the-graph-read-from-one-word).
  The other misses every moving one. Thus the offset increases
  by one cyclically on $`0,\ldots,d`$, with both tracks and the
  phase restored.
* To finish at a general vertex, prescribe its $d+1$ desired $x$
  bits as a suffix. Starting on zeros this fixes the rotation
  and complementation of the $b$ row, a bijection. The starting
  phase is fixed by the desired final phase. The offset map is
  also a permutation. Prepare the required starting row, phase
  and offset by the preceding two operations.

Consequently there is an Euler circuit of

```math
8(d+1)4^d \qquad (2)
```

edges. Begin at the vertex after arming. All old $b$ are one,
the current $x$ row is all ones except the last zero, $`x_{-1}=1`$
and $`h=d`$. Supply each edge at the physical leader. Every read
by the other heads is then a read of this same word. On return
to the starting vertex supply $`b_d=0`$ and $`y=1`$. This is an exit,
since (1) requires one.

The tick records along the circuit are distinct. The stored
first bits, the preceding $x$ at $T$, the actual closed interval,
the phase and the named positions give the entire source and
edge. The extra exit record differs by its **stored** $`b_d`$,
even if the $y$ bit has already occurred at this vertex.
Intermediate records reconstruct the previous tick record.
During the solo move the extremes have not moved. Halfway
through the common move the only missing old bit is the one
saved from $T$. The substep identifies how far to undo $P$.
Hence these records are distinct as well.

With the first valid edge supplied again instead of the final
exit, the tick path would close up exactly. Thus all the ticks
through the start of the last tick belong to one request-free
component in the control and current-symbol projection. The
actual exit choice can affect the last intermediate record.
Discarding that final tick still gives order $`d4^d`$ instructions
in one component. Setup and exit use separate controls. On
interior offsets each half-open gap of the physical bit interval
contains every fixed short binary factor for all but a vanishing
fraction of the edges, by the same disjoint-block argument as
before. Indeed the $d$ old blocks are fully free in the vertex
count. A boundary bit at either end can simply be discarded.

## Recover exactly the old width

Use the [terminal capture](capture.md) with remembered first
bits as headers. Leave $L$ parked. Let $P$ advance in blocks
to the first remembered $`b=0`$, at the latest the one at $L$.
From here $P$ is the writer. Advance $`T,P`$ together to the
first remembered $`b=0`$ at $T$, requiring a positive scan.
Every block step by the writer consumes **two ones**, the
current $x$ and the following $b$. The next $x$ becomes current.
All first bits are remembered when passed.

If $P$ stopped its search at offset $j$ and $T$ scans $a$ blocks
then $`0\lt a\le j\le d`$, because the header at $j$ is on the
same word. After $`t\le a`$ steps the span in blocks is
$`\max(d-t,j)\le d`$. Halfway through a block this remains safe
in bits, since $`P,T`$ move together while $L$ is fixed ahead
of $T$. Request $`T=L`$ at the end. Reject a false reading.
Success forces $`a=j=d`$. Now $`T,L`$ coincide, $P$ leads by $2d$
bits, and **all $2d$ bits from the new rear to just before the
new leader are ones**. This follows from the checked writes
starting at the actual $x$ of the parked head. The spent header
bit is behind both rear heads. Require a one at $P$ and grow
as usual. There is no second tour at this width.

On the chosen circuit all older $b$ at the exit are one and
$`P=L`$. The exit $x$ was chosen to be one. Thus the verified
writes and growth can be supplied. All other attempts either
remain at this width, terminate, or restore exactly the required
row before growth. Missing required bits reject before moving.
A landing on the right marker is safe and can halt. No tour
on a finite input can loop since each continued tick consumes
leader bits. The unit bound holds on every input by the old
setup charges at each width. A failed exit also spends its
request if it reaches that instruction. This is a construction
with no small budget on the requests of setup.

## A single path with repeated high ratios

For example take tours only at $`d_i=2^{i+2}+1`$ for $`i\ge0`$.
Choose ordinary growth at the intervening widths. The old setup
through width $`2d_i`$ costs $`O(4^{d_i})`$ instructions without the
tours. All earlier tours together cost $`O(4^{d_i})`$ too, since
$`d_{i+1}=2d_i-1`$ and a tour at $d$ costs $`O(d4^d)`$.

Make the path simple by deleting repetitions in the connecting
parts. The tick controls, including every substep, are separate
from the connecting parts. At different selected widths these
controls occur at different spans. Within one tour their records
are distinct by the reconstruction argument. The connecting
parts can use separate controls for arming, searching, restoring
and growing. Their records in a fixed mode have a fixed width
determined by the named gaps or a monotone scan between its
endpoints. More explicitly, during arming the distance from $T$
to $P$ is the old width. During the search it is the distance
from $T$ to $L$. During restoration the distance from $T$ to
$P$ is the old width on the chosen path. During the original
traversal the width is the distance between its rear and front
names. Give each of these modes disjoint controls. Repetitions
can therefore be erased within each width independently of the
others, preserving the chosen starting records and future fresh
letters by translation. The resulting infinite path of relative
records defines one infinite input by the consistent fresh bits.

At entry time $s$ the unit cap gives $`s+2\gt2^{2d_i-1}`$ by
realization through the current maximum. Hence $`s=\Theta(4^{d_i})`$.
The component containing the valid ticks can include at most
a constant additional part at its ends by using separate
one-directional controls for entry and exit, with no return
except across a request. Together with (2) this gives the
claimed ratio. In particular a binary input supporting repeated
high occupancy need not be assembled from separate streams.

One can also choose tours at **every** eligible width. Then
previous tours increase the entry time so the ratio stays bounded.
In both versions the valid-tick graph has diameter $`O(d^2)`$ by
the connectivity proof. The long tours are avoidable even
between the prescribed entry and exit. The conclusion does
not extend to shortest prefixes by this argument.
