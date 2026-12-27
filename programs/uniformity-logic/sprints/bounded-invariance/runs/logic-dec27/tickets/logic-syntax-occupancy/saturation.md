# What the short routes can already realize

The [continuing example](repeated.md) passes several necessary
tests for a saving on requests at once. In fact these features
are visible on records reached by **short** routes through its
tour. This locates the remaining issue in the distances between
records along a required computation.

Take a width of $2d$ bits for odd $`d\ge3`$. Use the component
containing the valid ticks and the order $`T,P,L`$. The independent
projection with designated tests answered false has no cycle
returning from the exit to these ticks. Such a return would need
the terminal capture to succeed. Within the component the two
extremes advance equally even on bit substeps. Thus it is a
nonpositive order in the larger graph of [walks.md](walks.md).

## Full windows and sensitive middle positions

At tick start fix **any** binary word of length $2d+1$ as the
closed physical interval. It contains $`x_0`$, all intervening
blocks and the entire leader block $`(b_d,y)`$. The one missing
bit of the old blocks, $`b_0`$, can be set to satisfy

```math
b_0=b_d\mathbin{\oplus}x_0\mathbin{\oplus}1 .
```

Take $`x_{-1}=y`$ and any interior offset $h$ in blocks. Choose
phase equal to the parity of $h$. All of this specifies a valid
vertex and edge. By connectivity it is reached from the armed
entry using $`O(d^2)`$ ticks, even if one allows only histories
that can go on to future widths. Indeed apply the edge, steer to
the exit vertex and supply the successful exit.

At this start the tested pair of offsets has lower endpoint
$h$. The swap occurs exactly when $`x_h\ne y`$, so flipping
the middle bit changes the move or the saved instruction
state. There are $d-1$ offsets and only a fixed number $q$
of controls. **On every such closed word** at least
$(d-1)/q$ placements have one common control and are
sensitive in the sense of [sites.md](sites.md). They can be
reached on words of length $`O_A(4^d)`$ including setup, taking
no earlier tours. This is the correct length order because
of the unit ceiling. By the disjoint-block estimate, for each
fixed $k$ one may also restrict to offsets in the middle third
and words on which every such offset has all patterns of
length $k$ on both sides. In that case the number of common
sensitive placements is still linear for all sufficiently
large $d$.

## Projected continuations of fixed length

Fix any finite walk $`\pi`$ in the larger graph reachable from
the valid ticks. From one fixed actual tick vertex of the
independent graph, choose a route to the start of the walk.
Let $B$ bound the combined number of instructions. Use a middle
offset of the prescribed parity with both gaps greater than
$2B+8$. A valid initial vertex with those current symbols and
the prescribed control is available at this new placement.
The preceding first bits and the two preceding second bits
require only a fixed number of positions. Any constraints due
to coincidences at the original vertex can still be imposed
on separate bits.

Specify the following $B$ bits of each head to realize the
walk, prescribing a bit only on an advance. These three
regions do not intersect. The saved bits refer only to the past
of each stream. Each designated answer is false on the physical
input. By the first part every such choice of the old bits can
be reached, and any required fresh bits after the leader can be
supplied. The window at the start of $`\pi`$ has lost at most $B$
of the freely varied old positions. Its span $g$ differs from
$2d$ by at most $B$. The placement reached is fixed for that
choice of starting offset and route. Hence

```math
C_\pi \ \ge\ 2^{g+1-O_\pi(1)}
```

at arbitrarily large smaller gaps. This applies even when the
specified continuation takes the exit and rejects. The cost
of a short route to the initial window is unaffected by the
choice of the subsequent fresh suffix.

## Many alternative triggers on one word

Here is a simultaneous test of the growth in [branches.md](branches.md)
and [sites.md](sites.md). Fix $`k\ge1`$ and take $d$ sufficiently
large. Start with all $x$ bits one, including $`x_{-1}`$, and
$b$ equal to repetitions of $110$ truncated at $d$. Insert a
concatenation of all words of length $k$ as physical bits starting
at block indices $`\lfloor d/8\rfloor`$ and $`\lfloor3d/4\rfloor`$.
Each insertion overwrites only $`k2^{k-1}`$ blocks. Set the phase
to zero and take all multiples of six $h$ in $`[d/3,d/2]`$.
These have a common control, including the saved bits. Set
$`b_d=y=1`$. Each middle placement is sensitive.

For $`i=1,4,7,\ldots`$ below $`\lfloor d/12\rfloor`$, follow the
valid ticks with new $x$ bits one up to tick $i$. Choose the
new first bit for tick $i$ to be zero, violating its required
one. No offset changed since all encountered $x$ were one.
At both $T$ and $P$ the current $b$ is the last one of a pair
and the next $b$ is zero. Thus $P$ moves one block in its
search. The writer then sees a one at $x$ and a one in the
following first bit. The trailer takes one block step to its
first zero. The request is false. The middle displacement from
the common starting record is $`2i+4`$ bits. The choices begin
after the common closed interval, since $`i\ge1`$.

This gives linearly many displacements on each of linearly
many common placements, with both gaps containing every fixed
short pattern. The choices fit a horizon of order $d$. The
request-free alternative is simply to keep writing the valid
blocks. The three streams used in each test are restrictions
of one input. The alternatives have different fresh suffixes.

[saturation.py](saturation.py) checks these assertions on
specified sizes. For a representative position at each size
it also constructs a short route from the all-one setup after
arming. The proof of the common placement count uses all the
vertices, independently of that sample.

The example spends many requests in its original setup. It
therefore cannot resolve the sublogarithmic question. Its
diameter bound shows why the existence of rich, reachable,
sensitive positions with many exits does not certify a long
shortest path.
