# A short replay can only decrease the circular word

This is the part of the [request problem](stretch.md) where omitting
a test seems especially dangerous. At the proposed end of an arithmetic
phase the trailer can find a plausible end **early**. The measuring
head can even reach the leader again after a whole successful update
on that shorter length. The following construction allows that behavior.
It makes the first forward passage through the ordered list expensive.

## Records and geometry

Use fixed size blocks with a bit $b$ and a digit $x$ in base $a$, a
sufficiently large power of two. At a cut between blocks write $`T,P,L`$
for the three positions in block units. A write means checking the
required block at the leader $L$ and consuming it. Start an ordinary
phase with $`P=L`$ and $`L-T=r`$. The ordinary steps consume one block
at each head and copy the bit from $T$ to $L$. They may change the
digit. Thus at every cut the bit word on $`[T,L)`$ rotates. The digit
word need have no special symbols at all during this phase.

For an integer $r$ sufficiently large put

```math
q(r)=\lceil\log_2 r\rceil+5 .
```

An admissible bit word of length $r$ starts with four ones, ends
in $`1\,0^{q(r)}`$, and has no other cyclic occurrence of $`0^{q(r)}`$.
It has a unique longest zero run. Orient a word with this unique run
so that the run is last. Order oriented bit words lexicographically,
with zero before one. This order remains defined even on words whose
first four bits fail the test.

A launch record uses such an admissible bit word in its given
orientation. Its first four blocks are $`E=(1,0)`$, its last is
$`Z_0=(0,a-1)`$, and every other digit is zero or one. Extra conditions
on the digit payload can select a finite ordered list of records
for each bit word. Let $`Z_1=(1,a-1)`$ and $`D=(0,2)`$.

## How to attempt an update

On an allowed proposal, instead of taking another ordinary step
park $P$ at the **old** leader. With $`T,L`$ moving together, check
the first four old blocks are $E$ and emit $`Z_1,D,E,E`$ there.
Copy the rest through the first old digit $a-1$, requiring its bit
to be zero. Reject every other intervening digit outside $`\{0,1\}`$.
Check the first digit condition also during the first four blocks,
so no earlier occurrence can be ignored. Missing or wrong required
symbols reject. A proposal in the application has a distinct
leader digit from an ordinary step and uses no extra choice.

Write $s$ for the number of blocks consumed in this scan. On success,

```math
s\le r,\qquad P-T=r-s,\qquad L-P=s .
```

Indeed if no terminal digit occurs inside the original interval,
$T$ reaches the just written $`Z_1`$, which fails the bit test.
Even this failure needs no move past the parked position. The
controller can reject on reading the bad block, with a fixed
partial-block allowance for decoding. In the successful case the
interval $`[P,L)`$ consists of exactly the proposed row with the
two initial substitutions. In particular $P$ is at its real start,
even on a false proposal.

Validate and compute on **this interval** with $`P,L`$ in full sweeps.
At every read by $P$ require the very same block at $T$ and advance
$T$ with $P$. Equality of symbols is free. There is no equality
request here. Restore the first two blocks on the first sweep and
check the entire proposed record at its own length $s$, including
admissibility, the payload and the lower bound on allowed widths.
Fail on any mismatch. During the sweeps use the following rules.

1. The first sweep consumes $`Z_1,D`$ at the start and ignores the
   first block in its search for the terminal digit. Thereafter only
   $`Z_0`$ at the last position has digit $a-1$. Never write $`Z_1`$
   a second time.
2. On all completed work rows the bit word is the restored
   admissible one of length $s$. Store work in the digit track.
   The last sweep may write the next launch instead, again with an
   admissible bit word of length $s$. Take at least three full sweeps
   after the proposal scan, using unchanged sweeps as needed.
3. On an ordinary successful update, at the end of the last sweep
   let $P$ alone advance over the new row through its unique $`Z_0`$.
   Thus $`P=L`$ again, while $T$ is at distance $r$ behind $L$.
   Restart ordinary steps. On a proposed **completion of the width**
   instead request $`T=P`$ before the solo advance. Reject if false.
   This is the sole place requiring a request.

Throughout the sweeps $`P-T=r-s`$. In block units the two moving rear
heads advance the same distance and the leader appends exactly as
many blocks. A fixed delay of output within a sweep, flushed by its
end, costs at most a constant allowance. The solo scan is bounded
by its verified row. There is no change of head identities.

## What is left in the large interval?

Let $U$ be the stream consumed at $T$ during the entire attempt
up to the end of the last sweep, and $V$ the stream appended at
$L$. Both have length $n$, a multiple of $s$ with $`n\ge4s`$. The
individual sweeps and the initial scan have the same input and
output lengths. At success the following statements hold even
when $`s\lt r`$.

* $U$ consists of the validated launch row, then the altered
  initial row, then the work rows that were read. This follows
  because $T$ copied every observation of $P$ during the sweeps.
* $V$ begins with the altered row, then contains the emitted work
  rows and finally the next launch or a restored work row.
* In $U$ the unique $`Z_1`$ is at zero-based index $s$. In $V$ it is
  at index zero.

If $`s\lt r`$ then **$`n\le r`$**. Otherwise $U$ at index $r$ would read
the first block emitted at $L$, namely $`Z_1`$. This contradicts
uniqueness. This is a test on the same immutable input. It would
be invalid to choose separate streams after the read has caught
the write.

It follows that $`q(s)\lt q(r)`$. The bit projections of $`U,V`$
both start with one, both end in $`1\,0^{q(s)}`$ and neither contains
a longer zero run. The altered initial row only changes its second
bit between ones. The rows cannot join zero runs through their
starts. Also the **first difference** is at the second bit, changing
one in $U$ to zero in $V$.

On the true circle of length $r$ the net change replaces the
contiguous arc $U$ by $V$, up to a rotation. This follows by
splitting the old queue into $U$ and the untouched rest, since
$`n\le r`$. Every run of length at least $q(r)$ is preserved in
place. No such run fits inside either arc. The left edge has the
same initial one, and the right edge has the same last one and
zero suffix, even if the suffix continues outside the arc. The
case $`n=r`$ would leave no room for the old long run.

In particular the unique long run in the original bit word survives,
with no new run that long. The cut just after this run cannot lie
strictly between two changed bits in the arc. In fact if any part
of the long run lies inside the arc it belongs to its unchanged
final suffix. Thus in the orientation determined by the long run
the first difference is still the second bit of the replaced arc.
**Every successful short update strictly decreases the oriented
bit word.** This statement allows a short computation to borrow all
the correct symbols, return the measuring head to the leader and
change the digit payload arbitrarily. The proof uses no inference
that the return authenticates the length.

## First passage

Suppose every true update at $`s=r`$ checks an ordered record, then
either advances within that word's list or starts the first record
of the next admissible bit word. At the last record of the last
word it may instead propose completion. A true check of an
admissible bit word forces the orientation by the unique long run.
At a true update the next launch is exactly the record on $`[T,L)`$.
Assume an uninterrupted sequence of ordinary steps from any proper
launch to a true update must return to the same record, with a
specified cost. Fixed extra repetitions per record can use an
ordinary finite control counter reset to its initial value at each
change of record.

Start at the first record of the least admissible word. The first
passage to a strictly greater word can only be a true advance
from its immediate predecessor. No admissible word can be skipped.
For each word take the last entry from below before first passing
it, using initialization for the least word. If the trajectory fell
below this word again it would have to reenter from below once
more. Hence no short successful update intervenes. This entry starts
with the proper first launch and initial repetition count, so every
record and repetition for this word must be paid for in sequence.
For the greatest word use the first successful completion as the
upper endpoint. A false completion fails its sole request. Even a
short update that corrupts the next control counter can therefore
save none of these required costs.

This argument does not bound the time spent on detours. Each
proposal reaching the sole request either terminates the run or
completes a true width. Earlier failed symbol checks use no requests.
