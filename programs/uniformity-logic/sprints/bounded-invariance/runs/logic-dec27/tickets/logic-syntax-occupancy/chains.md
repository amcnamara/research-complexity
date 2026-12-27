# Consecutive large gains between requests

There is a fixed machine and **one** infinite simple initial path
with arbitrarily long runs of consecutive requests such that
**every** intervening request-free gap multiplies elapsed time
by a growing factor. The spans at these runs go to infinity.
Within each run the span is constant. The total multiplication
attains the order permitted by counting at that span.

This strengthens [the returning tours](repeated.md), in which
the large ratios at successive selected widths were separated
by many ordinary requests. We use the same unit span promise
on **all** inputs and still allow expensive setup. This is
a statement about simple paths. The even shorter alternative
that skips the tour remains available.

## Quantifiers and the upper bound

At infinitely many spans $`g=2d`$ one can prescribe a positive
integer $`k=k(d)`$ with $`\lambda=d^{1/k}\to\infty`$. On the path
there are $k+1$ consecutive requests at instruction times
$`t_0,\ldots,t_k`$ such that, uniformly over the gaps,

```math
\frac{t_{j+1}+1}{t_j+1}=\Theta(\lambda),\qquad
\frac{t_k+1}{t_0+1}=\Theta(d).
```

For instance take $`k=\lfloor\log d/\log\log d\rfloor`$ at
large $d$. The machine is independent of the schedule. Each
gap contains a single request-free component stretch attaining
the same order of gain, up to bounded endpoint losses.

The qualification about endpoints is necessary. In the
independent bit graph the nonrequesting vertex immediately
before a designated instruction has no successor in the
smaller graph. The current control and symbols already
determine the next control. That last vertex alone cannot
belong to a large strongly connected component. We count
consecutive *requests*, without requiring that every component
of the projected path be large.

On any simple initial path with fixed positive span $g$ throughout
such a run, there are at most $`6q(g+1)2^{g+1}`$ possible bit
records, by the order, middle offset, control and closed word.
Also $`t_0+2\gt2^{g-1}`$ by the unit bound through the current
maximum. Consequently

```math
\prod_{j=0}^{k-1}\frac{t_{j+1}+1}{t_j+1}
\le C_A(g+1).
```

Thus the assertion concerns the full available product at one
span. It cannot yield a succession of such products without
an account of how the next spans are reached.

## Interrupting an Euler circuit

Take the setup, arming, block conventions and exit of
[repeated.md](repeated.md). In particular $`T,L`$ are the tested
heads and $P$ is between them during the circuit. Use two copies
of the tick control, called $A$ and $B$, starting in $A$.
For a match to the ordinary rule

```math
b_d=b_0\mathbin{\oplus}x_0\mathbin{\oplus}1
```

take the usual tick and stay in the current copy. At a mismatch
apply the following table. Write $`y=x_d`$.

| Current copy and bits | Action |
|---|---|
| $A$, $`y=0`$ | Request $`T=L`$ once, take a tick, enter $B$ |
| $A$, $`y=1`$, $`b_d=1`$ | Take a tick, enter $B$ |
| $A$, $`y=1`$, $`b_d=0`$ | Use the original exit |
| $B$, any mismatch | Take a tick, enter $A$ |

The first line uses a designated state with both answers leading
to the same action. The request is fully charged. One can
dispatch into this state without moving, remembering all the
old control. Its instruction starts the tick. The offset
exchange and physical moves of a tick never use the $b$ row.
The ordinary width proof therefore applies to arbitrary
sequences of mismatches, including every failed or repeated
interruption. An actual exit still has $`b_d=0`$, and has the
same guarded capture and verification as before. Use the
same missing-bit rejections. Each continued tick consumes
fresh bits, so added requests cannot create a loop on a finite
tape. Nothing about the new controls authorizes earlier growth.

On the ordinary Euler circuit of $`8(d+1)4^d`$ ticks choose
a tick $i$ with $`y=0`$ and at least $d+2$ ticks remaining.
At the physical leader change just the single bit $`b_d`$ for
tick $i$. Its $x$ and every subsequent bit are unchanged.
This makes a mismatch, inserts the request and sends the
path into $B$. For ticks $i+t$, $`1\le t\le d`$, the only
altered block in the old row is at offset $d-t$. The current
$x$ letters, remembered preceding $x$ letters, offsets and phase
follow exactly the old path. Thus the next mismatch occurs
at $i+d$, when the flipped bit is under $T$. That mismatch
sends the path back to $A$. At $i+d+1$ the flipped block is gone.
Every part of the tick record now agrees with the original.

The physical implementation remembers **current** $b$ letters,
overwriting them on an advance. So even at the moment of
restoration it has no extra memory of the altered $b$.
Nonoverlapping alterations of this kind compose exactly.
The exit after the circuit remains unchanged.

## Choose separated opportunities without collisions

All ordinary edge-start records on the circuit are distinct.
For any fixed $t$ in $`1,\ldots,d`$ the mapping from the
original record at tick $i+t$ to its altered $B$ record is
injective. It changes the copy and flips one specified $b$,
at offset $d-t$. If a head remembers that bit its stored
copy changes too. The inverse uses the same bit flip, including
the stored copies. Thus a previously used $B$ record forbids
at most $d$ candidate starts $i$. After selecting at most
$k$ interruptions, at most $`kd^2`$ candidates are excluded by
such collisions.

For each $`j=0,\ldots,k`$ choose a tick in the interval

```math
[\,4^d\lambda^j,\ (3/2)4^d\lambda^j\,].
```

For large $d$ these intervals are disjoint with more than
$d+2$ ticks between them. They lie well within the circuit.
There is a $`y=0`$ in every sufficiently long subinterval
of length $O(d)$. Indeed after $d+1$ ones the whole $x$ row
including the preceding bit consists of ones. Further ones
rotate $b$ unchanged, fix the offset and toggle phase.
More than $2d$ such edges would repeat an edge. Each proposed
interval therefore contains far more than $`kd^2`$ candidates,
since eventually $`k\le\log_2 d`$. Choose in increasing order,
excluding all the earlier $B$ records.

The mismatch records dispatching to a request are distinct
by undoing their initial flip, and differ from valid $A$
records by the mismatch. They also differ from the exit by
$y$. Use separate controls for the designated state and keep
the source copy when identifying the substeps of a tick.
As in [the reconstruction argument](repeated.md), every
intermediate record identifies its tick start and substep.
Even a changed $b$ at the end of the **preceding** tick causes
no problem. Undoing that half-step discards the new bit.

If any $B$ tick starts repeat within the same interruption,
erase the intervening complete ticks, preserving the relative
record and continuing with the later fresh bits. Both copies
are in that one visit to $B$. No request is erased. The last
$B$ start is the only mismatching one there. The remaining
substeps are still distinct by reconstruction. These erasures
cost at most $O(kd)$ ticks in all. They are erasures of actual
relative records, and thus preserve a realization on **one**
word, with its next fresh bits translated along with the cuts.
They need not preserve the original absolute bit indices.

## Time accounting

All valid tick starts in each copy, with the ordinary edge
choice included, communicate without requests in the
independent projection by the circuit proof. The two copies
also communicate there. Use a mismatch with $`y=1`$, $`b_d=1`$
and required bit zero to go from $A$ to $B$, then any mismatch
to return. Such a choice can be made after an incoming
ordinary tick at the corresponding source vertex, and the
next tick can be valid. Thus even the nonrequesting part of
a return from $B$ to $A$ between valid starts is in that
component. Between consecutive inserted requests only the
bounded substeps out of the designated state and into the
next dispatch may have to be dropped. Each remaining interval
lies in a single request-free component.

Select the same sparse widths and the same simple connecting
paths as in [repeated.md](repeated.md), using disjoint controls
for the other modes. Their cost together with all earlier
tours through entry at width $2d$ is $`\Theta(4^d)`$ by the old
setup bounds and unit promise. Each retained tick takes between
two and four instructions apart from the extra dispatch, and
the $O(kd)$ erasures are negligible even at the first prescribed
time. Hence $`t_j+1=\Theta(4^d\lambda^j)`$ with uniform constants.
Taking the ratios proves both claims. The sparse-width
construction again gives a single infinite simple initial
path whose finite prefixes can all be supplied on finite words.

## Small checks

[chain.py](chain.py) flips the chosen bits on a single input
and replays every bit move. It also checks distinct intermediate
records, the timing of both mismatches, exact restoration and
the terminal capture. The finite examples use approximately
doubling tick indices. The times reported by the program
start in the tour, excluding setup. No internal erasures
were required on these samples.

| $d$ | Ticks | Inserted requests | Distinct records through exit dispatch |
|---:|---:|---:|---:|
| 3 | 2,048 | 4 | 4,485 |
| 5 | 49,152 | 7 | 108,552 |
| 7 | 1,048,576 | 9 | 2,326,538 |

These tours admit the shortcuts of [hubs.md](hubs.md) in
their ordinary copies. They give no lower bound on the number
of elapsed instructions **necessary** to pass a width.
