# A delayed length check and a failed invariant

This gives a finite protocol using the **emitted** stream to check
a length. It can preserve an ordered word through one untrusted
attempt. It also gives a counterexample to iterating that argument.
Everything here is local to an inherited interval. There is no
assumption that the counterexample is reached during initial setup.

## Reading the fresh writing after a delay

Use fixed binary blocks with a projection bit $b$, a separate header
flag and a fixed number of work tracks. At a block boundary translate
the positions to $`T=0`$, $`P=r-p`$, $`L=r`$, with $`0\le p\le r`$. The outer
readers consume one block per tick. The leader checks its output on
the fresh input. Wrong or missing required bits halt. Require exactly
one leader header, at tick zero. The first header at $T$ must come
at some tick $`s\gt0`$, and no further one can be consumed there.
Let the total number of ticks be $n$, with $`s\lt n`$. Define a final
phase starting at a chosen tick $a$ with $`s\lt a\lt n`$ and length
$`u=n-a`$. Phase boundaries can be indicated on fresh work tracks.

Move $P$ twice per tick to the first header at or after its start.
Require it to arrive after an even positive number $2d$ of blocks,
with $`d\ge 4`$, by tick $s$. Leave that header to be consumed on
tick $d$. Require the projection of the $2d$ blocks to be
$`1^{2d-3}010`$. From tick $d$ advance $P$ once per tick and forbid
consuming any second header there. If $h$ is the position of its
first header, then

```math
s\le h=r-p+2d\le r,\qquad P(t)=h+t-d\quad(d\le t\le n).
```

The first pair of inequalities uses the real header at $r$ on
one word. For $`t\le d`$ the position is $r-p+2t$. Thus $P$ stays
between the outer readers even on failures. In the first part
one stops on any early header, including one at an odd displacement.
If no measuring header has been reached by the trailer header
one rejects. The marker at $r$ bounds even an unfinished search.
Interleaving moves and decoding a partial block require at most
constant extra span. The check needs no request.

If $`h=r`$ the last reader's output track is available at $P$
**exactly $d$ ticks later**. A finite controller can impose
the following on every successful attempt with $`h=r`$,

```math
u=s,\qquad 2d\le s\lt d\,2^{cd},\qquad d\mid a . \qquad (1)
```

Here $c$ is a fixed positive integer. For every indicated $s$,
all sufficiently large multiples $a$ of $d$ are possible on these
tracks. There is no promise of (1) when $`h\lt r`$.

Here are implementation details. Use one flag set on tick zero,
zero otherwise during the fast approach, then copy its delayed
value. This marks consecutive chunks of $d$ ticks. In the first
chunk write a zero counter with $c$ bits per tick, low bits first.
Increment the delayed counter once per chunk by passing the carry
along the chunk. In the chunk containing tick $s$ finish exactly
the same increment. This leaves the number
$`N=\lfloor s/d\rfloor`$ on that chunk. Check for overflow at every
boundary. Require at least two completed chunks before $s$.
Set a second flag on tick $s$ and repeat it with delay $d$ from
then on, initializing its earlier values to zero.

Copy the completed counter over intervening chunks. Require $a$
to be a marked chunk start after at least one such copy. In the
final phase subtract one per chunk from the delayed counter,
rejecting underflow on any completed subtraction. Stop at the
same phase in a chunk as the flag from $s$, requiring the **whole**
delayed counter to be zero in that chunk. To perform this last
test without looking past the stop, compute a zero indicator
while writing each chunk, retaining it for the next one.
Allow a partial last subtraction without completing it. Signal
the stop on the last output of the final phase. For a direct
implementation consume **one extra block** at $P$ alone on that
signal, checking the delayed flags for tick $n$. This is safe
since $P(n)$ is at least $d$ blocks behind the leader. Retain
the prohibition on a second header. In a genuine trial this block
is already in the emitted stream. If the chunk flag is set,
check the last completed subtraction and switch to its zero
indicator for the boundary decision, otherwise use the indicator
retained from the preceding chunk. Require the repeat flag
and the applicable zero indicator. Thus the stop has exactly $N$
completed subtractions and the prescribed remainder.
Flags claiming an end prematurely are checked, including a
stop at a boundary. These checks give (1) on genuine delay and
admit the same flags and counter values conversely.

## One successful attempt

Write $`B(j)=1\,0^{j-3}10`$ for $`j\ge5`$. Impose the following
additional regular checks.

* The trailer projection through tick $s-1$ starts with $110$
  and ends with $010$. Require $`s\ge 8`$.
* From tick $s$ through the end require $B(n-s)$ at the trailer.
* The output is $B(a)$ followed by a word of length $u$ starting
  with $110$ and ending with $010$. Require $`a-s\ge 8`$, $`u\ge8`$.
* From tick $d$ up to but excluding $a$ require a one then only
  zeros at $P$. At genuine delay this reads the first $a-d$
  symbols of $B(a)$.

Choose $Q$ large. Suppose the old circular word has one unique
run of $Q$ ones and no longer run. Orient the word by cutting
**three positions after** that run, with $010$ in those three
positions. Require that the three bits preceding the trailer
at entry are also $010$, using genuine remembered bits.
Assume the old word additionally satisfies the following bounds,

```math
\begin{aligned}
\text{each zero run has length } &\le Q-16,\\[0pt]
1^j0101\,0^z\text{ a factor},\ j,z\ge1
\quad&\Longrightarrow\quad z+j/2\le Q-16 .
\end{aligned} \qquad (2)
```

The asymmetric coefficient permits a union bound of order
$`O(r2^{-Q})`$ for a random word at thresholds near $`\log_2 r`$.
Indeed the sum over $j$ costs a geometric series in $`2^{-j/2}`$
by taking the shortest offending $z$ for each $j$. This observation
concerns unconditioned words and factors within one circumference.

On a successful early trial $`s\lt r`$ one has $`n\le r`$ since the
header at $r$ cannot be consumed again. In particular
$B(n-s)$ is old and $`n-s\le Q-13`$. Also

```math
a\le Q-12 .
```

For $`h=r`$ use (1), giving $`a=n-s`$. For $`h\lt r`$ the measuring
stream before tick $a$ is all old. In particular the factor
$`1^{2d-3}0101\,0^{a-d-1}`$ is old. Its score in (2) equals
$a-5/2$. This proves the bound. Both $s$ and $u$ are smaller
than the respective bounds on $a$ and $n-s$.

The net effect is to replace one contiguous arc of $n$ positions
by the emitted stream. Neither the old nor the new arc contains
the long run. The preceding zero separates the initial ones
and the old and new arcs end in $010$. Hence no run of $Q$ ones
can be created or destroyed. None of the three positions just
before the arc can be the last one of that run since the only
one there is isolated on the left. Consequently the three
positions following the run are untouched. With this cut the first
difference is a decrease at the second bit of the arc. This
establishes a one-step decrease analogous to
[the replay lemma](../logic-syntax-probes/replay.md), under (2).

## Why the same argument cannot be repeated

The new $B(a)$ can follow the *true* long run and $010$.
The score of the new factor $`1^Q0101\,0^{a-3}`$ would then be
$a-3+Q/2$. A global invariant (2) would have needed a much
stronger restriction on $a$ at just this position.

Here is an explicit planted example. Take $`d=4`$, $`c=2`$,
$`s=u=16`$, $`a=80`$, $`n=96`$ and $`Q=120`$. Use a much larger circle
and start the trailer exactly in the indicated orientation.
Place the following data on disjoint intervals.

* Immediately before the trailer put $`1^{120}010`$. On the first
  16 trailer positions put $110$, ten alternating bits $1010101010$
  and $010$. On the next 80 put $B(80)$ with its header at
  the start.
* At the measuring start put $`1^5 010`$, then the first $93$ output
  blocks of a genuine delayed transcript. These have projection
  $B(80)$ followed by the first 13 bits of the same 16-bit
  word. At the leader supply that entire output transcript.
  Give the old measuring stream the same work tracks and header
  as that output. Supply the counter and phase tracks as above.
* Fill the remaining arcs with alternating bits, using at least
  200 such bits per arc and ending with zero before each initial
  run. Take no other headers on the old circle.

The only old long zero runs have length 77 and occur in the two
copies of $B(80)$. At those runs a preceding $`1^j0101`$ has
$`j\le5`$. Elsewhere $z$ is at most four and $`j\le120`$. Thus
(2) holds. The trailer sees its header at 16, the measuring head
sees a false first header and the supplied delayed counter passes.
All consumed old and fresh letters are consistent on a single
word. The new score at the true cut is $`77+60=137`$, exceeding
$104$. The long run survives and the word decreases as proved.
This refutes closure of (2) even for a trial with exact lengths.
It does not refute a protocol imposing further tests, or
establish reachability of the inherited interval from the
initial markers.

[delay.py](delay.py) checks the delayed digits, carries, repeat
flags and possible stops on 7,740 choices of lengths and parameters,
including overflows and nonzero remainders. For the planted example
it uses width 720 and initial markers.

[delay.py](delay.py) checks the delayed digits, carries, repeat
flags and possible stops on 7,740 choices of lengths and parameters,
including overflows and nonzero remainders. For the planted example
it uses width 720 and h=304`$, checks the projected streams and
header positions, and obtains old and new maximum scores of
$159/2$ and $137$. The work tracks at the false position are copies
by construction. These are logical block checks only.
