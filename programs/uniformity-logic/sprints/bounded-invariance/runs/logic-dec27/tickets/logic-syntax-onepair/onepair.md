# One fixed coincidence test suffices

**Candidate theorem under `syntax`.** Give a deterministic finite control
three named heads, numbered $`1,2,3`$, on a single binary word of length $m$.
Start all three at the left marker. At each instruction read the three
symbols and the single bit telling whether heads $`1,2`$ coincide. Move each
head zero or one place right simultaneously, clipped at the right marker.
Charge the maximum span $G(m)$ over all words of that length and all
configurations, including markers, rejection, loops and halt.

There is a fixed machine with

```math
G(m)\le \lceil\log_2(m+2)\rceil\quad\text{for every }m,
\qquad G(m)=\log_2(m+2)+O(1).
```

In particular **bounded span does not follow**, even for $`b=0`$.
Global emptiness under this promise is undecidable for each fixed integer
$`b\ge0`$. Existential inspection through a unary length bound is polynomial
for each fixed promised description.

The [earlier construction](../logic-syntax-three/sensing.md) times a row
by one coincidence and resets by a different one. Here the return also
resets the measuring head. We use the same physical pair throughout.
In fact head $2$ need never use its input symbol.

## A scan with no midpoint signal

Write $`t,p,l`$ for the positions of heads $`1,2,3`$. View the $`d=l-t`$ bits
from $t$ through $l-1$ as a queue. To append a bit, **check** that the
next input bit at $l$ has the required value. The input is read-only.
Reject a mismatch or a missing required bit before taking the move.
In a tick, consume the front and append one bit by advancing $`t,l`$
together. The width stays fixed. Start each scan with $`p=t`$.

Represent one by $+$ and zero by $-$, with values $`+1,-1`$. A row $x$
of length $`d\ge6`$ is *strict* if every nonempty prefix and suffix has
positive sum. Write $`S_i`$ for its first $i$ signs summed, $`K=S_d`$ and
$`\bar x`$ for its bitwise complement. On the stream $`x\bar x`$ the height
after each number of ticks is

```math
H_i=S_i\quad(0\le i\le d),\qquad
H_{d+i}=K-S_i\quad(0\le i\le d).
```

Hence $`0\lt H_i\le d`$ for $`0\lt i\lt 2d`$, and $`H_{2d}=0`$.
The second half measures suffix sums of $x$. For example, with
$`x={+}{+}{-}{+}{+}{+}`$ the successive heights starting at zero are
$`0,1,2,1,2,3,4,3,2,3,2,1,0`$.

On an unchanged scan, use the front sign as the step and append its
opposite. Stop at the first positive time of height zero. Thus the first
$d$ ticks append $`\bar x`$, the next $d$ append $x$, and the queue is
restored. Neither the width nor the midpoint is observed.

An **editing scan** takes the same steps except that it substitutes a
sign for the front sign at specified early ticks. Use the substituted
sign for both the height update and the complemented append. Each edit
below finishes during the first $d$ ticks and switches itself off.
If the edited row is $y$ and is strict, the step stream is exactly
$`y\bar y`$ up to the first return, which again occurs at $2d$, leaving
$y$ in the queue. This follows by induction up to the proposed return.
The first half still takes its input from the old row. The second takes
its input from the first half's verified appends. Strictness excludes
any earlier stop. In particular, the controller need never guess a
boundary from the leading bit.

### Physical implementation

Keep $`c=\min(H,3)`$ in the finite control and maintain
$`p-t=\max(H-3,0)`$ at tick boundaries. The following instructions use
only the equality of $t$ and $p$.

* On plus, advance all three. If $`c\lt3`$, increment $c$. Otherwise keep
  $`c=3`$ and next advance $p$ alone once.
* On minus, if $`p=t`$, advance all three and decrement $c$ (reject on an
  attempted decrement from zero). If $`p\ne t`$, advance just $`t,l`$ and
  leave $`c=3`$.

Test the return by $`c=0`$ after each completed tick. The equality bit is
needed when a minus takes the height down from three or from above
three. These moves maintain the invariant, including the first step
of the two-instruction plus. In that intermediate configuration the
distance $p-t$ is unchanged. The height bound gives $`t\le p\le l`$
throughout. Any extra advance of $p$ starts strictly behind the new $l$,
even if $l$ just reached the right marker. The returning configuration
has $`p=t`$. There is no test involving the position of head $3$.

## A traversal without a stack

A strict row passes the *guard* if every prefix and suffix of length at
least three has sum at least three. On an unchanged scan this means
$`H_i\ge3`$ for $`3\le i\le 2d-3`$. The controller can ignore the first
two ticks and delay each later check of $`c=3`$ by three ticks, including
the check due on the return tick. It discards the final three samples.

At fixed width the root is $`+^d`$. A node failing the guard is a leaf.
For a passing node $x$ with $r$ initial pluses, the children change just
one plus at position $j$ to a minus, in increasing order

```math
3\le j\le\min(r,d-2).
```

Positions start at one. A passing node has at least three pluses at each
end. A passing nonroot therefore has $`3\le r\le d-4`$.

**Every child is strict.** A prefix of length below $j$ is unchanged,
and a longer prefix including position $j$ has old sum at least three
and loses two. A suffix containing the change also has length at least
three, so the same argument applies. The changed sign is the first
minus of the child. Erasing that minus (changing it back to plus)
recovers its unique parent. The tree is finite since depth counts
minuses.

**Every passing row occurs.** Erasing its first minus preserves the guard
and strictness by monotonicity. The erased position is in the permitted
range of the resulting parent, since the original row starts and ends
with three pluses. Induction on the number of minuses gives reachability.

Here is the complete traversal. All tests are made on unchanged scans.
A scan result can select the edit on the next scan.

1. On entry to a node, run $64$ unchanged scans, testing the guard on
   the last. If it passes, make an editing scan changing the third plus
   (at position three) to minus and enter that child. Otherwise mark
   the current subtree complete.
2. When a subtree is complete, take an unchanged scan to classify the
   row. At the root finish the width. If there is a next sibling, make
   an editing scan changing the first minus and the following plus to
   plus and minus, respectively. Enter that sibling.
3. In the remaining case, make an editing scan erasing the first minus
   and mark the resulting parent's subtree complete. Continue at step 2.

To implement the classification, the root is exactly the case of one
sign change in $`x\bar x`$. All strict rows start and end with plus.
If $x$ has $k$ nonempty runs of minuses then $`x\bar x`$ has $4k+1$
changes. Thus exactly one minus in $x$ is detectable by five changes
and a singleton first negative run. Counts can saturate at six.

* With just one minus, the parent is the root. The next sibling exists
  precisely when the plus run immediately after this minus has length
  at least three. This is exactly $`j\lt d-2`$ because that run ends at
  the midpoint, just before the first sign of $`\bar x`$.
* With more than one minus, the parent is a passing nonroot. Its first
  minus is at $r+1$. Thus $`j\lt r`$ precisely when the first minus of
  the current row is followed by plus.

The three edits use just a short initial count or a search for the first
minus and possibly one further sign. The tests guarantee all substitutions
are within $x$. Moving to the next sibling directly produces another
child of the same passing parent. This proves the strictness premise
of every editing scan and implements ordinary depth-first traversal
with finite control. There is no stored list of ancestors. Upon completing
the width the queue again holds $`+^d`$.

## Why the delay meets the unit bound

Strict rows are bidirectional ballot sequences. See Zhao,
[Definition 3.1 and Proposition 3.2](https://arxiv.org/pdf/0908.4442#page=3),
and Hackl, Heuberger, Prodinger and Wagner,
[Corollary 4.2](https://arxiv.org/pdf/1503.08790#page=24).
The enumeration order of magnitude is known. Here we need an explicit
lower bound for the subset that passes the guard at every width.

Write $`n=d-6`$. Take three pluses, then $n$ arbitrary signs with all
prefix and suffix sums nonnegative, then three pluses. Every such row
passes the guard. For fair independent signs the probability that all
prefix sums are nonnegative is

```math
a_n=2^{-n}\binom{n}{\lfloor n/2\rfloor},
\qquad a_n^2\ge \frac{1}{2(n+1)}.
```

For the count, among paths with $`k\ge n/2`$ pluses, reflect through
the first hit of height $-1$ on bad paths. This bijects them with
paths having $k+1$ pluses, the inverse reflecting through the first
hit of one. Summing the differences telescopes. For the inequality,
$`a_0=1`$ and $`a_2=1/2`$. Induction gives $`a_{2s}^2\ge 1/(4s)`$ for
$`s\ge1`$ since $`a_{2s+2}/a_{2s}=(2s+1)/(2s+2)`$ and the squared ratio
is at least $s/(s+1)$. Also $`a_{2s+1}=a_{2s+2}`$.

The two nonnegativity events are increasing in the signs. Their joint
probability is at least the product of their probabilities by the
elementary Harris inequality. Indeed, condition on the last sign and
induct on the dimension. For conditional probabilities $`u_-,u_+`$ and
$`v_-,v_+`$ of the two events, the average of products exceeds the
product of averages by $`(u_+-u_-)(v_+-v_-)/4\ge0`$.
Reversal gives the same marginal for suffixes. Thus at least

```math
2^{d-6}a_{d-6}^2\ge \frac{2^d}{128(d-5)}
```

nodes receive entry scans. Each of those nodes costs at least $64(2d)$
fresh leader bits. Hence completing width $d$ consumes at least $`2^d`$
bits at that width. Conversely a strict row must pass the nonnegativity
test on prefixes of its first half and on suffixes of its disjoint
second half. Taking the halves of lengths $`\lfloor d/2\rfloor`$ and
$`\lceil d/2\rceil`$, the central binomial estimate $`a_n=O(1/\sqrt n)`$
gives $`O(2^d/d)`$ strict rows. Each node incurs a bounded number of scans,
including edits and the classification on completing its subtree.
Thus a completed width costs $`O(2^d)`$ bits.

### Growth and adverse inputs

Move off the left marker together. Consume $64$ ones with all heads
together, then six ones by the leader alone to initialize width six
at the root. After a completed width, consume one more plus by the
leader alone to expand and enter the next root. In the basic machine
reject a different bit. As everywhere, reject a missing required bit.

Until initialization has consumed the common prefix the span is zero.
During creation of width six we already have $`m\ge64`$. A move from
$d$ to $d+1$ thereafter requires $`m\ge2^d`$ from the preceding scans
alone, so $`\lceil\log_2(m+2)\rceil\ge d+1`$. All other moves during
the traversal preserve width, including the intermediate instructions
on plus. A wrong bit or truncation can only end the verified prefix
before a required consume. Arrival at the right marker, including into
a halt, satisfies the same bound. No step relies on eventual acceptance.

Conversely, at every fresh position the required bit can be supplied.
The queue invariant ensures that its subsequent reads agree. Completing
each finite tree and expanding produces arbitrarily large spans on
finite prefixes. The sum of the width costs through creation of width
$d$ is $`O(2^d)`$. A prefix ending with that creation still witnesses the
span on every extension, since the arriving instruction used only old
symbols. This proves the stated two-sided asymptotic.

## Global emptiness and finite inspection

For a deterministic blank-tape machine, modify only the post-traversal
choice. A one still expands. A zero starts a computation history at
the current leader bit with the old row $`1^d`$. For the remainder move
all heads in lockstep whenever consuming a pair at $`t,l`$, keeping the
width fixed. The computation check uses no coincidence test.

Use one zero header per row and a nonempty sequence of fixed-width
cell codes, **each starting with one**. A cell encodes its symbol and
optionally the unique head and state. Choose a fixed injective code
depending only on the given machine. Use a two-way infinite blank tape
and allow the starting cell anywhere in the finite interval.

* Check the first proposed row against the old ones, stopping before
  the first zero at $t$. This zero is exactly the proposed header
  after $d$ steps. Require a properly aligned whole row with blank
  cells and one initial head. An incomplete proposal rejects.
* Thereafter the trailer reads the verified old row and the leader
  reads the proposed successor. Require paired zero headers and
  paired whole cell codes. At block boundaries the next zero at $t$
  must be the successor header, so the same length is enforced
  inductively. Check exactly one head per row and the deterministic
  local step at each cell using its old neighbors. Delay one cell
  to get the right neighbor, flushing at the boundary with blank
  exterior neighbors. Reject a move across either boundary. All
  buffers have fixed size.
* Accept only a fully checked accepting row with the leader at the
  right marker. A rejecting halt or a missing required successor
  rejects. A halt has no successor.

Every finite accepting computation fits at some reached width of the
form $1+kw$ for cell width $w$ and number of cells $k$. Conversely a
checked history gives a genuine accepting computation by filling the
exterior with blanks. The reduction is effective and all its machines
keep the zero-allowance promise, on erroneous histories as well.
Undecidability follows by blank-tape acceptance.

For a given length $m$ use the [absolute graph](../logic-syntax-three/windows.md).
Store the control, the three absolute positions and the intervening
closed interval of symbols. Equality is determined by the positions.
Retain all overlapping symbols and branch only at a fresh maximum.
The two extremes are nondecreasing, so a position cannot leave this
interval and reappear. Each graph path therefore uses one word.
For $q$ states and $`C=\lceil\log_2(m+2)\rceil+b`$, the reachable graph
under the promise has $`O(q(m+2)(C+1)2^C)`$ vertices by choosing the
minimum, the span, the named order, the middle offset and the bits.
Each has at most two successors. Reachability, summed over lengths
through a unary bound, takes polynomial time per fixed promised
description, including loops. This finite calculation gives no
termination criterion for the unbounded search.

The two parent links refer to `logic-syntax-three` at
`d68e9910d951af4f923ad27930edfe81718a9a8e`. The construction here
does not depend on the proposed nonsensing theorem.
