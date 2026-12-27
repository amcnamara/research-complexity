# A comparison with one extra observation

Permit the third head to test whether its position equals that of either
other head. Keep the alphabet, simultaneous instructions, movement
direction and all-input charging rule of [the question](windows.md).
This section only concerns this **sensing variant**.

## Counting without any reserved binary word

Name the trailer $T$, the leader $L$ and the measuring head $P$.
Begin by moving all three off the left marker together. Read one zero
with $L$ alone and advance it to make span one. At width $d$ the
interval starting at $T$ and ending just before $L$ is a verified
$d$-bit row, initially zero. First move $P$ alone until it coincides
with $L$. For one new row leave $P$ stationary and compare $`T,L`$ in
lockstep until $T$ coincides with $P$. These tests cost one instruction
each if separate from the moves. The comparison uses exactly $d$ bit
pairs and ends at span $d$, even if the last move lands on EOF.
Reject any attempted read of an absent bit. Repeat from the new row.

Check addition of one modulo $`2^d`$ with one carry, least significant
bit first. Only final carry one authorizes expansion. The verified
new row is then all zero. In the counting-only version $L$ checks
and consumes one extra zero, making the next width $d+1$.
For example the first width costs the initial zero followed by one
and then zero before the extra zero can be consumed. Every completed
width costs $`2^d`$ full comparisons before expansion. All attempts
at width $d+1$ therefore have length at least $`d2^d+1`$, enough for
the zero-allowance cap even at the instant of growth. Width one already
satisfies it. The infinite intended sequence gives arbitrarily large
first hits on finite prefixes. Stopping on rejection, truncating a row
or entering a halt on arrival cannot undo the charged prefix.

## Global emptiness in the sensing variant

One can use the option after a successful overflow to test a bounded
computation, without keeping any simulation payload through the count.
If the next leader bit is zero, expand as before. If it is one, stay at
width $d$ for the rest of the run and require a computation history
starting at that bit. This choice itself requires no move.

For a given deterministic blank-tape machine encode cells in fixed-width
binary blocks, one symbol with an optional head and state. Use a single
one-bit header of value one followed by a nonempty whole number of cells
in each $d$-bit row. Require the first such row to be blank with a single
initial head in a guessed cell, allowing space on both sides. Check it
using the previous all-zero row as the old row. The code width and
the registers for decoding two blocks are constants of the description.
The sensing tests give the row ends and detect a partial block.

Check successive configurations at the same width. Require exactly
one head per row. The old row determines the new symbol and possible
head at each cell from its old cell and both neighbors. Delay the check
by one cell, buffering the proposed output until the right neighbor
is read. Treat exterior neighbors as blank and reject a head move
out of the represented interval. The row-end test flushes the last
pending check. Use the accepting state of the source as the only
acceptance condition after a full valid row, requiring EOF at the
leader. A rejecting source halt has no continuation.

An accepting computation fits a sufficiently large choice of $d$
with the right block alignment, reached by the zero branches.
Conversely the unary width selection and the chosen origin cannot
invent an accepting computation because the checks are exact up to
rejection at the boundary. This gives undecidable global emptiness
in the sensing variant at allowance zero by blank-input acceptance.
Inspection through a finite unary bound is polynomial per fixed
description by the absolute graph in [windows.md](windows.md), where
head equality is directly available.

## Why this comparison needs a new argument without sensing

Two stops used position equality. One ends the paired scan and one
returns the measuring head to the front. Equality of symbols alone
does not give either stop. Take the valid old row $`01^{d-1}`$,
representing $`2^d-2`$ in this bit order. The next row is $`1^d`$.
A proposed rule that lets $P$ advance only while its symbol differs
from $L$ does avoid passing $L$, since equal positions have equal
symbols. But after its very first advance from $T$ it already sees
one, at distance $d-1$ from the target.

More generally, if the other two heads must stay fixed through this
return, a $q$-state scanner cannot always stop $P$ exactly at $L$.
From the first advance through the desired stop it reads the constant
triple $`(0,1,1)`$ in the order $`T,P,L`$. A repeated control before
the stop forces repetition of the same action sequence while the
triple persists. A first stop during this interval can thus occur
only within $q$ further instructions, too soon for $`d>q+1`$.
This rules out even a state-dependent exact return for these valid
increments with the extremes parked. It leaves other encodings and
schedules open.
