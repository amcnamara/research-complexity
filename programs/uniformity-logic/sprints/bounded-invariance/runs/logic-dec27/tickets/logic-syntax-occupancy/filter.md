# A test with an uncertain initial position

This gives a single-attempt filter for the sublogarithmic problem.
The gain is that there can be many initial placements of the
measuring head. The cost is a lower bound on its initial offset
which must be preserved **also on unsuccessful shortcuts**.

## The physical test

Consider three heads $`T,P,L`$ in order at block boundaries. The
only permitted request tests $`T=P`$. Translate the first position
to zero and let $`L=r`$. All letters are fixed-length binary blocks.
Write by checking at $L$ and have $`T,L`$ consume one block per tick.
Use a particular letter $D$ at the start of the emitted blocks and
nowhere else in this attempt. The actual input may have earlier
copies of this letter. Use the first bit one for a block of type
$D$, the prefix zero then one for $E$ and two initial zeros for
ordinary blocks. Require every consumed block to be complete.

Start the measuring scan at $`P=h`$ with $`0\le h\le r`$ and require
the block at $h$ to be $D$. For example, if $P$ begins at
$r-p$, first seek the first $D$ from there with the other heads
stationary. The first bit of $D$ at $r$ bounds this search.
Now advance $P$ once per two ticks, on the second of the
two. Require that it never reads $D$ again in its consumed blocks.
Require the $T$ stream to have exactly one $D$ in the attempt,
at a proposed cut $s$ strictly inside the stream. It may parse
additional data before requesting a meeting. Allow this request
only after a positive even number $2a$ of ticks. Reject a wrong
answer and never retry the test. At the logical cut $`T=2a`$ and
$`P=h+a`$. All conditions on the read streams are checks in finite
control when the proposed cut is indicated by the letter itself.

Suppose $`2h\ge r`$. A true answer forces $`a=h`$. If $`h\lt r`$
and $`2h\gt r`$, the measuring reader consumed $`[h,2h)`$, including
the second $D$ at $r$, a contradiction. To cover the tie $`2h=r`$
also **inspect the next block at the measuring head** and reject
if it is $D$. On a genuine run this position is the new row start
at $2r$, so reserve a different starting letter there. The tie
would see $D$ at $r$. Consequently

```math
2h\ge r\quad\Longrightarrow\quad
\text{a successful request forces } h=r,\ a=r,\ s=r .
```

The last equality follows because $T$ read the actual $D$ at $r$.
The extra inspection of the first bit precedes the request and
requires no move.

This test can be run safely under the initial half-width premise
by requiring $`h\ge\lceil r/2\rceil`$ and using the following
additional rules. Impose the uniqueness test also on $T$ through
the end of a trial, including an incomplete proposed second row.
The first $D$ checked at $L$ bounds the first row. Check and write
a distinct second header $E$ at its proposed end, require $T$ to
stop on the first such header in the second part and forbid any
earlier $E$ there. More precisely, use $D$ at output index zero,
$E$ at output index $s$, and no other $D$ in the attempt. Require
the $T$ stream to reach its $D$ at $s$ and seek the $E$ at or
after that cut. In a block machine emit the header at $s$ on seeing
the trailer's $D$, and stop before the trailer consumes its
terminating $E$. Impose the even-length condition at that point.
For the bit implementation $T$ can look one bit into the next
block to recognize $E$. On recognizing it, give $P,L$ the same
one-bit advance before the request, preserving equality at the
logical cut. Otherwise complete the prescribed tick.
On real data the trailer either fails earlier or sees $E$ no later
than index $`r+s\le2r`$. The next block under $P$ is available
for the tie test only if the input is long enough, else reject.

For an unaligned trial with $`h\lt r`$, the check at $P$ sees $D$
again at the latest when its displacement reaches $r-h$.
Thus the width is safe even during the attempt, as follows.
At $n$ completed ticks the signed gaps from $P$ to the leader
and from $T$ to $P$ are

```math
L-P=r-h+\lceil n/2\rceil,\qquad
P-T=h-\lceil n/2\rceil .
```

When $`h=r`$ the time limit $2r$ suffices. For $`h\lt r`$, inspect
the next $P$ block at each positive displacement and reject on
the second $D$ before the next tick. Then $`n\le2(r-h)`$, so
$P$ stays between the extremes. Partial-block decoding costs
a constant allowance. The attempt needs no free end marker.
Every missing required bit rejects. The component is a local
test and does not supply the repeated machine.

## The cost of restoring the position

As an illustration, suppose the initial distance of $P$ from $L$
is at most $p$, with $`2p\le r`$. Let $`b=r-h`$ after the preliminary
search, so $`0\le b\le p`$. A trial with $`b\gt0`$ can complete
only with $`a\lt b`$ if the final extra inspection passes. If the
machine instead attempts an **unprobed** update at that time,
the distance still to be restored is $b+a$. The single-attempt
proof gives only $`b+a\lt2p`$. This is insufficient for induction
at a fixed allowance $p$. An example of the loss uses any
$`a\ge2`$, $`b=a+1`$ and $`r\gt 4b`$. Plant the following copies in
disjoint parts of the initial row.

* At the trailer put a length-$a$ row avoiding both letters,
  then $D$ and $a-1$ ordinary blocks, then $E$.
* At $`h=r-b`$ put $D$ followed by $a$ ordinary blocks.

The leader emits the prescribed $D$, ordinary blocks, $E$ and
ordinary blocks. The trailer stops at $2a$ and the measuring
head has read $a$ blocks without detecting the true $D$. Its next
block is ordinary. All local guards hold. The unprobed cut has
distance $2b-1$ to the leader. A request there would be false.
This is an example on an inherited interval for the local
protocol. No reachability from the global initial configuration
is asserted for this example.

## Counting selected letters

A related possible representation during a copying phase is to
keep $P$ at the $p$-th last marked block of $`[T,L)`$, counting the
block under $P$. Marks depend only on bits that are copied from
$T$ to $L$. When a marked block leaves and a new one enters,
move $P$ to the next marked block, using the newly checked one
as a guaranteed endpoint. Otherwise leave it fixed. It can stay
when $T$ moves because in this case $T$ was unmarked. If $`T=P`$
at a tick start the marked case applies. During the search, moving
the two extremes together first may leave $P$ one block behind
temporarily. All moves therefore use at most a constant overhead.
For positive $p$ this preserves the rank without storing it in
the finite control. Zero rank can be handled by moving at $L$
when that case is known.

The half-speed argument also works in the sequence of marked
positions when comparing offsets **in that sequence**, provided
the compared heads end at marked blocks and the genuine inserted
marker and trial guards are enforced there. Empty gaps between
marks do not themselves create extra rank. This requires enough
marks ahead of the trailer and a bound on physical excursions
during work. Erasing the marks to free a work track can invalidate
the premise, and a bound on rank alone does not bound the physical
lag. These distinctions obstruct a direct use of the filter to
obtain repeated amplification.
