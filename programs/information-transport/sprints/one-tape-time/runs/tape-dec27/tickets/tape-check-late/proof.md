# One shift suffices to witness a short run

I prove the simultaneous bound in the assignment directly. Fix one
deterministic decider with finite state set $Q$ including its halt
states and finite work alphabet $`\Gamma`$. Its read-only input can
wait or advance, with a persistent end marker. The single work head
moves by at most one on a two-way tape, initially blank. There is no
external clock or other channel. The required bit on a well-formed
input $`1^m0\,x\,y\,1^s0`$ is

```math
  F_s(x,y)=\bigoplus_{i=0}^{m-1}x_i y_{(i+s)\bmod m}
  \qquad (0\le s\lt m).
```

Both data words have length $m$. The machine must also reject every
malformed input. All the comparisons below use well-formed words.
Only displacements after the header delimiter count, through halt,
including movements while the input is paused or at the marker.

Write $`M_s`$ for this count and $`M_{(k)}`$ for its order statistics
on one pair, with ties repeated. I will show for all sufficiently
large $m$ that independent uniform words satisfy

```math
  \Pr_{x,y}[\exists k\in\{1,\ldots,m\}:\ M_{(k)}\lt amk]\le2^{-m/32}
```

for a positive machine constant $a$. The proof counts a witness with
one shift and one transcript. The set of the cheapest shifts can
depend arbitrarily on the pair.

## What has to be read

The post-header configuration is fixed by $m$. A decision by the
delimiter would have to answer both values of the function. Treat
the work head at this cut as the origin. The entire work tape there
can be arbitrary, since it is fixed independently of the data.

Discard $`x=0^m`$ at cost $`2^{-m}`$. For any other $x$, the machine
must advance past all of $x$. While still on $x$ it cannot distinguish
the zero second word from a unit vector at an index where $x$ has a
one, both with shift zero. Moreover it must at least reach the last
bit of $y$. Until then, one can vary this bit and pick a common shift
pairing it to a one of $x$. The two required answers differ. The
machine may reject without advancing past that last bit. We leave
it out of the matching count.

Consequently all shifts share the same run through the advance to
the last bit of $y$. In particular every position of $x$ and the
first $m-1$ positions of $y$ have a well-defined work cell at the
**start** of the step advancing past them, common to every shift.
The work head can be somewhere else when first reading a bit.

For each nonzero $x$ take the work configuration just after advancing
past its last bit. These configurations are distinct. With any two
different first words, a common second word consisting of a unit
vector at a differing coordinate and shift zero distinguishes them.
The remaining input is then the same, including its cursor. Equal
control, work head and work tape would force equal answers. All
configurations here are taken before the next input symbol is read.

## Numerical choices and small orders

Use base two logarithms. Set

```math
 g=\max(1,\lceil\log|\Gamma|\rceil),\qquad
 c=\lceil\log(6|Q|)\rceil,\qquad D=64g,\qquad
 h=c+g+16,\qquad R=2^h,\qquad a=\frac1{16DR}.
```

If some $`k\lt D`$ violates the bound, the common run through $x$
makes fewer than $`m/(16R)`$ moves. At the end of $x$ only the
interval of that radius around the origin can have changed. Its
contents take at most $`g(m/(8R)+1)\le m/8+g`$ bits, since $`R\ge g`$.
The head has at most $`2m+1`$ positions. By distinctness, the fraction
of nonzero first words with this property, measured among all first
words, is at most $`|Q|(2m+1)2^{-7m/8+g}`$. The same bound holds
for pairs. This pays for all small orders at once.

## A record that forgets time

Now fix $`D\le k\le m`$ and let $`b=\lfloor k/D\rfloor`$. For
$`0\le u\lt b`$ partition the work tape into tiles indexed by
$`\lfloor(z+u)/b\rfloor`$ at relative work cell $z$, also for
negative $z$. A switch is a move between tiles. For fixed $m,k,u,s$
use the following transcript for a full run after the header.

* Save the last bit of $y$, the answer and the number $t$ of switches
  in unary with a stop bit for the count.
* At each switch save the direction, the control just after the step
  and the current input symbol **after** the step. This uses $c$ bits.
  Save also the number of ordinary input symbols advanced past since
  the preceding switch, starting at the header cut and including
  any advance on the switching step. Movement at the marker makes
  no further input progress.

The gaps sum to at most $`2m+s+1\le3m`$. For a gap $v$ encode
$`\lfloor v/R\rfloor`$ in unary with a stop bit and use $h$ bits
for the remainder. Thus for $`t\le m/R`$ the transcript length is
at most

```math
 3+(c+h+2)t+3m/R\le 3+(c+h+5)m/R\le 3+m/128 .
```

Indeed $`c+h+5\le2h+5\le 2^h/128`$ for $`h\ge17`$ by doubling.
There are at most $`2^{4+m/128}`$ such strings. This bound charges
neither an absolute head address per switch nor a time for a pause.

The directions determine the visited tiles, including the initial
one, and the exact entry cell on every return. Each step belongs to
its departure tile. A visit ends with its outgoing switch, or at
halt. A switch entering a halt state may leave an empty terminal
visit. The cursor counts determine which tile owns the advance of
each of the $2m-1$ marked positions. In the terminal visit any
remaining marked positions must advance. The record omits visit times.

### Local reproducibility

For a fixed transcript a tile's visits can be replayed in order
from its initial cells and the bits assigned to it. The first state
and head are fixed, and on later entries they come from the switches.
Only that tile's steps write its cells. The input it reads consists
of the bits advanced over and possibly the next bit seen on a hold.
If the next bit belongs to a later visit, it is the saved symbol at
the outgoing switch. If a switch advances, that consumed bit belongs
to the departing tile. The last bit of $y$, the shift suffix and
the marker are already fixed. A final visit has no unaccounted
marked bit on which it could halt without advancing.

More precisely, choose for each tile one realizing run, using that
same run on every return to the tile. Give each marked position the
bit of its owner's run. A bit held across several switches agrees
with all its saved symbols, because the owner too realizes the
transcript. Induction through the visits therefore reproduces the
chosen local steps in the recorded order. Each entry matches the
previous exit even if visit durations differ. There is no clock.
The resulting word has the recorded answer. This conclusion uses
exactness on all well-formed inputs, even if a recombination could
fall outside the set counted when obtaining the transcript.

The same replay stopped at the advance past $x$ determines all
cells of a tile from its marked bits and the record. For this stopped
replay one need only run through the first $m$ advances, with the
same boundary symbols. In particular the relevant visit containing
the last such advance is known from the cursor counts.

## Two ways to lose pairs in one transcript

Call a tile heavy if it owns at least $`k/4`$ positions of $x$.
There are at most $`4m/k`$ heavy tiles, fixed by the transcript.
A shift has a separated edge when it matches a marked position of
$y$ to a position of $x$ owned by a different tile.

**Many first-word bits in heavy tiles.** Suppose the heavy tiles
together own at least $`m/4`$ first-word bits. Restrict attention
to pairs with $`M_s\lt amk`$. Encode $y$, the first-word bits outside
the heavy tiles, and the complete contents of the heavy tiles at the
cut after $x$. The latter cost at most

```math
  (4m/k)\,bg\le m/16
```

bits. Also save control and head at that cut, with at most
$`|Q|(2m^2+1)`$ choices since the displacement count is less than
$`m^2`$. Local replay gives all the other cells at that cut from the
record and supplied bits. Unvisited cells are still as in the fixed
header configuration. Distinctness at that cut recovers $x$.
Hence at most

```math
  |Q|(2m^2+1)2^{2m-3m/16}
```

pairs realize this record with the specified movement bound.

**Many separated edges.** Suppose the shift has at least $`m/8`$
separated edges. Split tiles into two sides so at least $`m/16`$
edges go between the sides. Independent fair colors on the finitely
many relevant tiles have this expected guarantee. Use any such split
for this record. No color description is sent.

Write $r$ for the number of edges retained across the split. The
edges are a matching, even when the shift has a large common divisor
with $m$. Project the realizing pairs onto the $r$ endpoint bits on
each side, ordered by the same edges. Let $A,B$ be the two sets of
projections. For each projection on each side fix one extension to
that side from a realizing pair. By local reproducibility, arbitrary
left and right extensions so chosen combine to give the recorded
answer. All remaining terms in the inner product involve just one
side or a fixed bit. Thus on $`A\times B`$ the sign
$`(-1)^{v\cdot w}`$ factors into a sign of $v$ and a sign of $w$.

For completeness, let $`\sigma(w)`$ be the right sign. Then

```math
 |A||B|^2
 \le \sum_{v\in\{0,1\}^r}
       \left(\sum_{w\in B}(-1)^{v\cdot w}\sigma(w)\right)^2
 =2^r|B| .
```

The diagonal terms give the equality after expansion. For distinct
columns flip a coordinate of $v$ where they differ to cancel the
corresponding terms in pairs. Therefore $`|A||B|\le2^r`$, including
the empty case. Even allowing all the other bits independently, the
number of realizing pairs is bounded by

```math
 2^{2m-2r}|A||B|\le2^{2m-r}\le2^{2m-m/16}.
```

In particular the argument handles both answers. It does not add
parities for different shifts, which could cancel.

## Finding one witness without naming the cheap shifts

Take any pair with $`x\ne0^m`$ violating the claim at this $k$.
Choose any $k$ distinct shifts with $`M_s\lt amk`$. Each unit work
move switches tiles at exactly one of the $b$ offsets. This includes
backtracking, moves before the first data advance and work after
the marker is reached. There is a **common** offset with switch
counts $`t_s`$ satisfying

```math
  \sum_{s\ \mathrm{chosen}}t_s
  \lt amk^2/b\le 2Damk=mk/(8R).
```

Here $`b\ge k/(2D)`$. Fewer than $`k/8`$ of the chosen shifts can
have $`t_s\gt m/R`$. The marked positions have common owners for
the chosen offset because the prefix is deterministic and the shift
has yet to be seen.

If the heavy tiles own at least $`m/4`$ first-word bits, take any
chosen shift with few switches. Otherwise count edges internal to
tiles over the $k$ shifts. The heavy first-word positions account
for at most $`km/4`$ internal edges. For each marked second-word
position in a light tile, the $k$ matched first-word positions are
distinct. Thus fewer than $`k/4`$ of its edges can be internal.
Together the internal edges number at most $`km/4+k(m-1)/4`$.
The number of separated edges is at least

```math
 k(m-1)-km/4-k(m-1)/4\ge 3km/8\qquad(m\ge6).
```

If $j$ shifts have at least $`m/8`$ separated edges, the same count
is at most $`jm+km/8`$. Hence $`j\ge k/4`$. At least one of these
shifts has few switches. Its transcript gives the second bound.
Both arguments use one real run with few switches and the required
property. They never charge the sum of the costs of distinct runs
as the cost of one run.

There are at most $`m^3`$ triples of order, offset and witness shift.
For each triple the transcript count and the two previous estimates
apply to fixed strings. Including the small orders and excluded first
word, the failure probability is at most

```math
 2^{-m}+|Q|(2m+1)2^{-7m/8+g}
 +m^3\,2^{4+m/128}
 \left(|Q|(2m^2+1)2^{-3m/16}+2^{-m/16}\right).
```

The slowest exponential decay here has rate $`7/128\gt1/32`$. All
polynomial factors and the fixed machine constants are absorbed for
sufficiently large $m$, as required. This union already includes
every $k$, even with ties. No independence of the answers to different
shifts was assumed.
