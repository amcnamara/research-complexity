# A length certificate from the distance between two readers

A different use of the middle position gives a dichotomy for an
unprobed trial. The position can be small compared with the whole
interval. At the start use block positions $`T=0`$, $`P=p`$, $`L=r`$
with $`1\le p\le r`$. A trial reads a proposed prefix of length $s$,
ending at a header $D$ checked at the trailer. Mark the start of
the emitted stream at $r$ with $D$, so that $`s\le r`$. The
certificate is in the **old interval**. It may have arbitrary
additional data. This section works at one fixed spacing and
does not assume any earlier verification of the data.

There is a finite check with the following guarantee on all
successful trials.

```math
s\lt p \quad\text{or}\quad
    p\,2^{p-1}\le s\lt p(2^p+1). \qquad (1)
```

In the second case all the complete chunks have exactly $p$
blocks. Conversely every $s$ in the indicated large range can
be supplied when $`s\le r`$. The gap in (1) costs a fixed number
of tracks on the candidate row and no requests.

## A terminal header fixes the phase

Use $D$ recognizable by the first bit. In nonheaders use a start
flag $H$ and a counter bit. Advance $`T,P,L`$ at the same rate
throughout the scan, leaving their offsets unchanged. A missing
required bit or a violated guard halts. Stop at the first $D$
at $T$, insisting on positive $s$. During the scanned blocks
require a first $D$ at $P$, say on tick $u$ with $`0\le u\lt s`$.

* Before tick $u$, require $H$ to agree at $`T,P`$.
* At $u$, require $H$ under $T$. Then ignore the higher reader's
  symbols and forbid any more $H$ under $T$ before $s$.

For $`s\ge p`$, the first $D$ at or after $p$ is at $s$ on the
same input. Hence $`u=s-p`$. The last $p$ blocks have exactly one
start at $s-p$. Propagating the flags backwards by $p$ gives

```math
H(i)\ \Longleftrightarrow\ i=s-jp\text{ for some positive integer }j,\qquad 0\le i\lt s .
```

In particular there cannot be two or more starts per period.
Merely checking the periodicity of the flag would allow those.
There is a partial initial piece of length less than $p$, then
$`n=\lfloor s/p\rfloor`$ complete chunks. The finite controller
can ignore the partial initial piece by waiting for the first
start. It need not know the value of $p$.

## Binary lengths

Read one counter bit per block, low bit first within a chunk.
Require that the first complete chunk has counter zero. Starting
at each flagged block before tick $u$, compare the next counter
at $P$ with the current one at $T$ plus one. Set the carry to one
at the start. Reject an incorrect output or a carry left at the
next start. At tick $u$ check any pending carry before switching
to the final chunk. Require the last bit of that chunk to be one.
This is a finite check, including when there is only one chunk.

The last counter is $n-1$, so $`2^{p-1}\le n-1\le2^p-1`$.
For the exact inclusive lower endpoint in (1) allow **also**
the case that the last counter consists of $p-1$ low ones and
a high zero. This alternative is regular, checked with a one-bit
delay. It gives $`n=2^{p-1}`$. Now (1) follows, and the indicated
counters with any unused initial partial bits give the converse.
Using $c$ parallel counter bits per block instead replaces the
power exponents $`p-1,p`$ by $`cp-1,cp`$ for a fixed positive
integer $c$. Thus the long case can be made to require a spacing
smaller than the logarithm of its length by a fixed factor.

The writer can emit $D$ on its first tick and arbitrary prescribed
blocks thereafter. The reader at $P$ never passes $L$ and its
later ignored readings can be inside this output. All three heads
may advance bit by bit together, so even a partial block is safe
up to a constant decoding allowance. No subsequent input outside
the leader's stream is needed. A pure test of the data preceding
$D$ can leave the header under $T$ unconsumed. A bit available
there is guaranteed by a successful check of the first output
bit or by an earlier copy.

## The short alternative is unavoidable for this test

Take $`p\ge2`$, $`s=1`$ and $`r\gt p`$. Put one ordinary flagged block
with counter zero at zero and $D$ at $`1,p,r`$. The higher reader
sees a header at once. A one-bit zero is the alternative final
counter. All guards hold. One can even borrow an entire larger
valid trial at a still larger physical spacing. For a successful
trial of $s$ ticks with spacing $`p_0\le s`$, take $`p\gt s`$ and
$`r\gt p+s`$. Supply the original trailer symbols through position
$s$, the higher reader's first $s$ symbols starting at $p$ and
the old emitted stream at $r$. The prescribed intervals are
disjoint so one word suffices. This gives the very same control
history even when a counter check with additional tracks is used.

In particular a successful return at $`s=r`$ certifies the long
case. An arbitrary earlier return may be very short. The
dichotomy is useful only with an account of the changes on both
branches. The short alternative can bypass checks intended to
regulate changes of $p$. This argument neither maintains $p$ at
the desired scale over many such changes nor rules out using it
to pay for a longer computation. No assertion here requires
reaching the planted example from an initial configuration.

[Spacing.lean](Spacing.lean) checks the first common terminal
position and the resulting exact description of all start flags.
