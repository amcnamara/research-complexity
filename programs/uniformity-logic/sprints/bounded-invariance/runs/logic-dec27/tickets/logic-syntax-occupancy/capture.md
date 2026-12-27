# Testing the two original extremes

The measuring head can end an update arbitrarily far behind the
leader without making **the last request** unreliable. Change which
two physical heads are tested. The following local statement uses
no premise from the logarithmic construction. It removes the
half-width premise of [the other filter](filter.md) by allowing
the third head to lead temporarily.

Use physical heads $`T,L,P`$ in the order $`1,2,3`$, so that the
designated test is $`T=L`$. Initially $`T=0`$, $`L=r`$ and
$`0\le P\le r`$ in block units after translation. Assume $`r\ge1`$.
Use fixed-length blocks, one reserved letter $D$ identifiable by
its first bit and ordinary output letters having the opposite
first bit. They are available in a framed mode. The earlier
interval is arbitrary and may contain many copies of $D$.

## A terminal trial

Require the first bit of $D$ at $L$, leaving $L$ stationary.
Let $P$ seek the first $D$ at or after its present position by
first-bit tests. This succeeds at some $`h\le r`$ or halts on an
unavailable bit. Stop before consuming that header. Keep $L$
stationary. From now on $P$ acts as a writer, checking and
consuming blocks at the same rate as $T$. Require $T$ to scan a
positive number of blocks up to its first $D$. Have $P$ emit
$D$ at the start and never again during this scan. Additional
finite checks of the copied data can only restrict the trial.
Use the first bit to stop $T$ before its header. At its stop make
the **only** request and halt rejecting on false.

If the scan consumed $s$ blocks then $`0\lt s\le h\le r`$. The header
at $h$ is an actual letter on the same input, whatever the writer
thought it was doing. The positions are

```math
(T,L,P)=(s,r,h+s).
```

Thus success implies $`s=r=h`$. In particular $`T,L`$ coincide at the
old leader and $P$ is the new leader at distance exactly $r$.
Throughout the scan after $`t\le s`$ blocks the span equals
$`\max(r-t,h)\le r`$. This includes a trial with $`h\lt r`$ and a
partial scan. A failure on a bit test can cost at most a fixed
partial-block allowance. Missing bits halt, including an unavailable
first bit at the initial leader. The first-bit check uses no head
motion, and all comparisons of positions are charged.

A true request supplies a framed interval of exactly $r$ blocks.
For instance one can mark the final block separately by a prefix
on ordinary letters, requiring the writer to choose this prefix
exactly on the last block, with a one-block output delay. To
implement this timing, first test the initial letter at $P$ and
the block at $T$, then keep the last consumed block in finite
control. On testing the next first bit at $T$ one knows whether
the buffered block is last. Flush before the request. Reject rows
too short to hold the prescribed headers. This delay cannot
increase the maximum position and the writer catches up by the
end. One may then run full sweeps with $`T,L`$ together, reading
the verified final block to find the boundary. At the last
sweep let $L$ alone scan the verified row through its final block
to restore the original physical order with $`P=L`$. During another
copy of a framed row, a mark on that row can make $P$ stop while
$`L,T`$ continue to the end. This sets any offset specified in that
row. None of these operations takes another request.

## Nonterminal trials

In contrast, consider a trial in which the same $P$ search ends
at $h$ and the original $L$ emits $D$ at $r$ and no further $D$
throughout this trial. At first keep $P$ stationary while $`T,L`$
advance to the first $D$ under $T$. Again $`0\lt s\le h`$ on a
nonempty scan. Next consume $D$ at both $`T,P`$ and have all three
move at equal rates, comparing the two rear readings. Require
that neither reads another $D$. At the end $P$ may scan a final
row by itself. Require it to stop on its prescribed last symbol
and to reject on seeing $D$ again before that stop. On the branch
$`h=r`$ require the genuine output to be framed to ensure this solo
scan is bounded by $L$. For example each sweep of $`P,L`$ can
require one final symbol at the known end of the previous emitted
row and put the new final symbol in precisely that position.

These rules keep the positions in order up to a fixed decoding
delay. In the case $`h\lt r`$ every positive displacement of $P$
is bounded by $r-h$ because the header at $r$ cannot be consumed.
This also bounds the solo scan, even if the input beyond the
old leader is untrustworthy. Until the solo scan the distance of
$P$ ahead of $T$ is $h-s$ after the park. The distance between
the two extremes remains $r$. The argument reuses the same
assumption $`T\le P\le L`$ on return, with **no restriction on how
large the lag has grown**.

In the case $`s\lt r`$ the whole trailer stream of a completed
trial, before any next mode, has length at most $r$. Indeed there
can be only one $D$ at index $s$, so the one at $r$ cannot be
consumed. If also $`s\lt h\lt r`$ then during the mirrored part
the same readings occur at **two distinct starting positions**
in the original interval. Thus any factor with a unique starting
position in a track of that interval is absent from that common
part. This observation includes overlapping readings. It says
nothing about the first $s$ blocks.

For $`s=h\lt r`$ the mirrored readings are literally the same
physical readings. For example put a permissible prefix of $s$
nonheaders followed by $D$ and a candidate transcript, start $P$
on that $D$ and take $r$ past the entire transcript. The two
readers then agree automatically until it ends. A write at $L$
cannot yet certify even one of their observations. In particular
the geometry above solves position safety and a terminal width
test. By itself it does not preserve an ordered list of launches
on these nonterminal trials.
