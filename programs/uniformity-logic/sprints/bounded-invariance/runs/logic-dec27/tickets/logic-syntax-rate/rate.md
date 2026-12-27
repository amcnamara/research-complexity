# A strict logarithmic gap for each fixed binary machine

**Candidate for independent review under `syntax`.** Fix one deterministic
one-way two-head finite automaton $A$ over bits. On a word of length
$`\ell`$ the heads start on the left marker at zero. Each instruction reads
the two current symbols and simultaneously keeps or advances each head
by one, clipped at the right marker at $`\ell+1`$. There is no position or
coincidence test. Terminal states halt and a repeated configuration on
a fixed word means rejection. Let $`G_A(\ell)`$ be the maximum absolute
head distance over all words of length $`\ell`$ and all configurations,
including rejections, endmarkers and halts.

**Claim.** If $`G_A`$ is unbounded, there exists $`\epsilon_A\gt0`$ such that
for every sufficiently large $`\ell`$,

```math
G_A(\ell)\ge (1+\epsilon_A)\log_2(\ell+2). \qquad (1)
```

In particular one fixed machine satisfying the limsup bound one is
finitely synchronized. The constant can depend on the entire control.
The proof uses [a finite graph lemma](weights.md) proved here separately.
It does not assume the earlier bound in [gap.md](../logic-syntax/gap.md).

The key is to count shortest paths using both the bits consumed by the
trailer and the fresh bits exposed by the leader. Often a block with few
fresh bits can be specified by those bits alone for this count. When such
savings are scarce, most blocks must admit only small optimal gains for
their actual endpoints. The graph lemma makes those inputs scarce too.

## From individual moves to a finite graph

Suppose distances are unbounded. For any first hit of a large distance
$d$ neither head could have been at the right marker earlier. From then
on separation could only stay fixed or shrink. A move landing on that
marker can land on a bit instead, since it uses the previous symbols.
Through the hit we can truncate at the furthest reached bit or extend
arbitrarily beyond it. This works at an intermediate move of a computation
even if no completion accepts.

After the last tie before a first hit, orientation is fixed. Call the
rear head the trailer. While it stays, if the control and current symbols
repeat with some leader progress, the segment can be repeated arbitrarily
by supplying fresh copies of the leader bits. This also works for a trailer
at the left marker. Starting at the fixed witnessing prefix we reach every
sufficiently large $d$ on a bit prefix of length $`d+O_A(1)`$, proving (1)
by extension. A repeat with no progress stops the run. Hence in the
remaining case there is a constant $`B\ge 1`$, for instance $16q+2$
for $q$ control states, bounding the number of leader advances between
trailer moves, including the final simultaneous advance. It also bounds
initial and final stretches with the trailer fixed. We may bound the
number of instructions up to and including a next trailer move by $B$
in such a stretch, since the current control and symbol pairs before
the moves must all differ.

For each orientation use a finite directed multigraph. Vertices are
the control and two current bits. An edge consists of up to $B$
instructions through exactly one trailer advance, on the last instruction.
Follow the control on **separate** streams of bits. Every advance reveals
one fresh bit, every stay retains the current bit and terminal states
have no outgoing instructions. Label the edge by the single newly
revealed trailer bit, and record also the string of $h$ new leader bits,
$`0\le h\le B`$. Its weight is $h-1$, the change in distance. The label
is read on arrival at the new trailer position, even if the control
will then halt.

An actual cut with positive distance $g$ records a vertex and the interval
of $g+1$ bits from trailer to leader, inclusive. Call this a relative
configuration. For a real edge append its leader string and drop one bit
from the left. Its input label must be the second bit of the old interval.
Require positive distance at the new cut. These rules suffice as well.
The trailer stays until its last move and then reads an already fixed bit.
The leader can read exactly the appended string on the one tape. Neither
head needs data strictly before the old interval. Iteration proves two
facts used below.

1. A continuation from an identical relative configuration can be replayed
   by copying the fresh leader bits. Absolute positions are immaterial.
2. For $`m\lt g`$ consecutive edges it suffices to match the next $m$
   trailer bits of the old interval. All leader strings along such a
   graph path can be realized by changing the suffix beyond the old
   leader. The separation stays positive even with no leader advances.

These replays use legal instructions through a trailer advance. A repeated
absolute configuration followed by such progress is impossible on a
deterministic tape, since an exact repeat forces an endless stationary loop.

## A component with unbounded reachable distances

Take as seeds all reachable relative configurations on bits with
$`1\le g\le B+1`$, with a fixed witnessing prefix for each. Positive
paths from this finite set attain unbounded distances at edge boundaries.
Indeed immediately after the last tie the distance is one. If the trailer
is still on the left marker, wait for its first move onto a bit. This
must happen before a sufficiently large first hit by the bound on a
stationary trailer. The new positive gap is at most $B+1$. The final
portion up to a first hit after the last complete edge adds at most $B$,
even if that hit is a halt.

Partially order the strongly connected components by reachability and
choose a minimal one $F$ in which reachable cut distances are unbounded.
Use the disjoint union over orientations. All strict predecessor components
have bounded reachable distances, so first entry to $F$ has bounded gap.
There are finitely many possible entrance relative configurations. Pick
one with unbounded continuations in $F$ and fix its witnessing prefix.
A path ending in $F$ cannot have left it after entry. The graph within
$F$ has a positive weight cycle, since otherwise deleting cycles would
bound all path gains by the maximum over simple paths.

For each large $d$ let $`N_d`$ be the fewest edges within $F$ from this
entrance reaching a cut with gap at least $d$, using actual one-tape
paths with positive gap. Fix such a shortest path and number the cuts
from $0$ to $`N_d`$. Before the last cut all gaps are less than $d$.
No relative configuration repeats, since replay from the first occurrence
would shorten the path. The last gap is at most $d+B$. The entire bit
prefix needed has length at most

```math
c_A+N_d+d+B, \qquad (2)
```

where $`c_A`$ is the fixed entrance trailer position. This counts every
trailer advance once. Using cuts can postpone observation of a first hit
by a few instructions. The resulting bit witness still attains the claimed
distance, and no restriction is put on earlier hits within an edge.

## Count by the shorter side of each block

For $k$ edges let $`M_{st}(u)`$ be the best weight in $F$ for the given
endpoints and input word of length $k$, ignoring the one-tape constraint.
Set

```math
a=\lceil\log_2(2+|V(F)|)\rceil,\quad
b=\lceil\log_2(Bk+1)\rceil,\quad H=1+a+b .
```

Fix $k$ large enough that at most a fraction $1/16$ of all $k$-bit words
have **any** defined $`M_{st}(u)`$ of absolute value at most $8H$. Call
these words small. Such a fixed $k$ exists by the [graph lemma](weights.md)
because $`8H=O_A(\log_2(k+2))`$. The machine does not use this $k$.
For each sufficiently large target $d$ write

```math
L=\lfloor d/(4k)\rfloor,\qquad m=kL .
```

Count starts at cuts $t$ with $`t+m\lt N_d`$. The other predecessor cuts
number at most $m$. At most $`O_A(2^{d-L})`$ starts have gap $`g\lt d-L`$,
by uniqueness and summing the possible intervals over those gaps. At
each remaining start $`g\ge d-L\gt m`$.

Divide the following $m$ edges into $L$ blocks of $k$ edges. Write $`s_j`$
for the vertex at boundary $j$ starting with $`s_0`$, $`u_j`$ for the
trailer input of block $j$, $`v_j`$ for its fresh leader string and
$`h_j=|v_j|`$. The old interval has the form

```math
c\,u_1\cdots u_L\,Z,\qquad |Z|=g-m,
```

where $c$ is the current trailer bit and $Z$ ends at the old leader.
The final interval is the last trailer bit followed by $`Zv_1\cdots v_L`$.

Record $g$, all $L+1$ boundary vertices, all $L$ lengths $`h_j`$, the
string $Z$ and, per block, $`u_j`$ if $`k\le h_j`$ or $`v_j`$ otherwise.
Here $c$ and the last trailer bit are part of the boundary vertices.

**The record is injective on these starts.** Suppose two starts $`t\lt t'`$
agree. From the earlier one replay blocks with the earlier trailer inputs
and the later leader strings. Where $`u_j`$ was recorded use the later
path, since both inputs agree. Where $`v_j`$ was recorded use the earlier
path, since both outputs agree. The boundary vertices match. The whole
span is feasible by $`m\lt g`$. It leaves exactly the later final relative
configuration, including its terminal trailer bit, $Z$ and all appended
bits. Now replay the continuation from $t'+m$. This shortens the path
by $t'-t$, even when the original spans overlap.

Write $`D=\sum_j\max(0,k-h_j)`$. The record uses at most

```math
\lceil\log_2 d\rceil + a(L+1)+bL+g-D
```

bits, since the shorter strings total $m-D$. The lengths determine how
to parse every part. Starts with $`D\ge HL`$ thus number at most
$`O_A(d\,2^{d-L})`$, counting even all binary strings up to this length.

## Count the remaining inputs

Consider a remaining start, with $`D\lt HL`$. Let
$`W_j=M_{s_{j-1}s_j}(u_j)`$ for $`1\le j\le L`$. We have $`W_j\ge h_j-k`$,
so the sum of the negative parts of the $`W_j`$ is at most $D$. Choose
maximizing paths independently in each block and concatenate. The
endpoints in the graph are preserved, and $`m\lt g`$ makes all their new
leader outputs feasible together. This time no continuation is needed.
Since $`t+m\lt N_d`$, minimality gives

```math
g+\sum_j W_j\lt d,\qquad
\sum_j |W_j|\le\sum_j W_j+2D\lt (1+2H)L .
```

As $`H\ge 1`$, at least half of the input blocks must be small. Among
uniform $m$-bit strings this has probability at most
$`2^L(1/16)^{L/2}=2^{-L}`$ by choosing a witnessing subset of blocks.
This is a count of possible old intervals. It assumes no randomness or
independence of successive cuts on the path. For each $g$ we may choose
the vertex, those $m$ bits and the remaining $g-m$ bits of $Z$. By
uniqueness, summing over $`g\lt d`$ gives at most $`O_A(2^{d-L})`$ such
starts. Together the counts give

```math
N_d\le m+O_A(d\,2^{d-\lfloor d/(4k)\rfloor}). \qquad (3)
```

By (2) and (3) for all large $d$ a bit prefix of length at most
$`2^{\beta d}`$ reaches gap at least $d$, where $`\beta=1-1/(8k)\lt1`$.
For large $`\ell`$ take $`d=\lfloor(\log_2\ell)/\beta\rfloor`$ and extend
the prefix to length $`\ell`$. This proves (1), for example with
$`\epsilon_A=(1/\beta-1)/2`$ in this case.

## Quantifiers and use

The earlier [comparison](../logic-syntax/comparison.md) supplies different
fixed controls for target coefficients arbitrarily close to one from
above. Here $F$ and then $k$ depend on one fixed control, before taking
$d$ large. There is no uniform positive margin over all controls.
Both earlier references and the [model](../logic-syntax/rows.md) are
from `programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax/`
at `67d8475a9213b4ebd6daa32dff8320f42f3defee`. Their review is separate.

The proof counts arbitrary bit inputs and charges the full history.
A cap checked only on eligible words does not permit changing their suffix
freely. In particular this result alone gives no polynomial-time checker
for bounded inspection. No effective bound on the synchronization constant
is needed or asserted.

[Splice.lean](Splice.lean) verifies the installation and mixed replay
steps for the normalized graph, including the contradiction to minimality.
[Rows.lean](Rows.lean) verifies the row disjointness and transport steps
given the idempotent, inverses and a minimal nonempty member. The passage
from instructions to the graph, the finite minimum argument, the weight
estimates and the counts above remain mathematical proofs on paper.
