# Checking the lookup size and the movement threshold

The lookup calculation below handles finite admissible parameters.
For movement I use the pinned proof's idea of recombining groups of
visits. I change the coverage proof and the grouping rule and count
only a fixed number of short records. The catalogue can be bounded
by counting arbitrary ordered gate lists.

## Parameters

Use binary logarithms. Set $`N=2^n`$, $`S\ge n^2`$ integral,
$`L=\lfloor\log S\rfloor`$, $`H=\lceil\log L\rceil`$ and

```math
 w=2^{3H},\quad D=w\left\lfloor S(L-10H)/w\right\rfloor,\quad
 \ell=\lfloor\log D\rfloor,\quad m=2^\ell,\quad b=D-m,\quad
 t=\lfloor\ell/2\rfloor,\quad q=2^t,\quad r=q^2 .
```

Require $`b+rm\le N`$ and the specified field and polynomial basis to
exist. In particular all logarithms must be defined and $D$ positive.
The possibility $`L=1`$ gives $`q=1`$, for which there is no field.
For $`2\le L\le60`$ one has $`L\le10H`$. Indeed for $`1\le H\le5`$
use $`2^H\le10H`$, and for $`H=6`$ use the upper limit on $L$.
Thus $`L\ge61`$. Throughout this range $`3H\le L`$. This holds
through 64 and persists on each successive dyadic interval since
the lower endpoint grows faster than $3H$. As $`L-10H\ge1`$ is
integral and $`w\mid 2^L`$, we have

```math
 2^L\le D\le SL,\quad L\le\ell\le L+H,\quad
 0\le b\lt m,\quad w\mid m,\quad w\mid b,\quad m\in\{q^2,2q^2\}.
```

The lower bound on $D$ follows by rounding down to a multiple of $w$
above or equal to $`2^L`$. Also $`L^3\le w\lt8L^3`$.

## Explicit membership at the given threshold

A fixed choice of $X,U$ determines the wiring. The target word is
$`X0^{N-b-rm}Z(U)`$. Number inputs from the least significant bit,
in increasing binary address order. The suffix has power-of-two
length $`2^{\ell+2t}`$ and occupies the last aligned interval.
Enable its bank when the leading $`n-\ell-2t`$ bits are all ones.
The next $2t$ bits are the slot $`(a,s)`$ in high-then-low order,
and the last $`\ell`$ bits give the offset. An empty leading test
means true.

On the grid use the coordinate $`(v+s+ay,y)`$ from the two $t$-bit
halves $`(v,y)`$ of the offset. If $`\ell=2t+1`$, perform this
operation only with the extra offset bit zero and keep that bit zero.
With the extra bit one the whole offset is unchanged. Call the
resulting $`\ell`$-bit address $z$. This is a permutation within each
slot, in fact an involution by characteristic two. The first slot
is the identity. No address bits above the slot field enter the
field operation.

Split $U$ and $X$ separately into rows of width $w$. There are
$`M=D/w`$ rows altogether. Enable each row of $U$ by its bank test
and a match against the top $`\ell-3H`$ bits of $z$. Enable each row
of $X$ only in the first $m$ input positions, using a test of the
leading $`n-\ell`$ address bits for zero and the original offset's
top $`\ell-3H`$ bits. Include only the $`b/w`$ rows of $X$.
The enabled ranges are disjoint. If $`rm=N`$, then $`b=0`$ and
there are no $X$ rows. In the gap there is no enabled row. For
one shared column index use the bottom $3H$ bits of $z$ on the
suffix and the original low bits elsewhere.

Here are explicit safe gate prices. All ANDs and ORs are binary.
An XOR uses at most four AND, OR and NOT gates in total, using
$`(x\vee y)\wedge\neg(x\wedge y)`$. A multiplexer needs four
gates including inversion. Fanout, input wires and output choice
are free.

* With no supplied constants use an input and its negation to
  synthesize zero, then invert for one. This costs at most three
  gates. With free constants omit those gates.
* A field product uses at most $`9t^2`$ gates. Use $`t^2`$ pairwise
  bit products and at most $`t^2`$ XORs for convolution. Reduction
  adds to each of the $t$ low coefficients a fixed subset of the
  $t-1$ high coefficients, using at most $`t^2`$ more XORs. This
  works with any chosen defining polynomial. Two field additions
  cost at most $8t$ gates.
* The two leading tests, including input negations, cost at most
  $3n$ gates. Routing the tail and the shared low bits costs at
  most $`8\ell`$ gates. Negating the routed and original index
  bits as needed costs at most $`3\ell`$ further gates. One-hot
  column indicators cost at most $`3Hw`$ gates. Each row indicator
  costs at most $`\ell+1`$ more gates.

These operations, excluding row indicators, fit within
$`32n+1000L^4`$, since $`t\le\ell\le2L`$, $`H\le L`$ and
$`w\lt8L^3`$. This allowance includes synthesizing both constants.

Put $`u=L-6H\gt0`$ and $`J=\lceil w/u\rceil`$. Divide the $w$
columns into $J$ consecutive groups of at most $u$ columns. For each
group generate the OR for every subset of its column indicators by
adjoining one element to a previously available subset. This uses
at most $`2^u`$ gates per group. For each nonzero bit pattern of the
group, OR the indicators of **all rows with that pattern** in those
columns, then AND this result with the subset OR corresponding to
the ones of the pattern. OR the terms across all groups and patterns.
Unused terms can be omitted. The result is zero on the gap, and
elsewhere it selects the correct bit of the unique enabled row.

For one column group the rows are partitioned by pattern. Their
OR gates cost at most $M$ altogether. The ANDs and final ORs are
bounded by two gates per pattern. Thus it suffices to pay

```math
 J(M+3\cdot 2^u)+(\ell+1)M+32n+1000L^4 .
```

For every admissible case,

```math
 \begin{aligned}
 JM &\le D/u+D/w\le S(1-4H/L)+S/L^2,\\[0pt]
 3J\,2^u &\le 3wS/2^{6H}=3S/w\le3S/L^3,\\[0pt]
 (\ell+1)M &\le 2S/L,\qquad 32n+1000L^4\le S/L .
 \end{aligned}
```

For the last line use $`\ell+1\le 2L`$, $`n\le\sqrt S`$,
$`64L\le2^{L/2}`$ and $`2000 L^5\le2^L`$. Both numerical
inequalities hold at 61 and persist by comparing consecutive
ratios. The displayed prices sum to less than $S$, since
$`3+1/L+3/L^2\lt4H`$. This proves the membership claim, including
the case without supplied constants.

## A crude catalogue suffices for movement

Let $Y$ be the entire set of tables with the stated gate bound.
For any fixed prefix $`P=X0^{N-b-rm}`$, put
$`Y_P=\{z\in\{0,1\}^{rm}:Pz\in Y\}`$.
Order the circuit gates topologically and pad to $S$ gates. Even if
one permits both constants and invalid references, a wire name
costs at most $`L+2`$ bits since $`S+n+2\le2S\lt2^{L+2}`$.
Two type bits, two wire names per gate and one output name give

```math
 \log |Y_P|\le\log |Y|\le (2L+6)S+L+2\le 3SL\le 12m
```

eventually. Indeed $`D\ge S(L-10H)-w\ge SL/2`$ eventually and
$`m\gt D/2`$. These asymptotics are uniform since $`S\ge n^2`$.
No random choice of prefix is used.

## Physical chunks and their distinct coordinates

In each slot take the $q$ consecutive length-$q$ chunks with $v$
fixed on the grid. Skip the unchanged tail when selecting chunks.
There are $`B=q^3`$ physical chunks. The coordinates of chunk
$`(a,s,v)`$ lie on the line

```math
 \mathcal L_{a,z}=\{(z+ay,y):y\in\mathbb F_q\},\qquad z=v+s .
```

A label $`(a,z)`$ occurs at most $q$ times, since it and $s$ recover
$v$. Two distinct lines share at most one point. For equal slopes
and different intercepts they are disjoint. Otherwise the difference
of the slopes is nonzero, fixing the second coordinate of any
intersection.

Set $`K=q^2/2`$. Any $K$ different physical chunks represent at
least $`q/2`$ different lines. Pick that many. At each insertion
there are at most $`q/2-1`$ previous lines. The new line therefore
adds at least $`q/2`$ fresh points. The union contains at least
$`q^2/4\ge m/8`$ distinct seed indices. This argument applies even
to a choice based on the whole run. [Cover.lean](Cover.lean) proves
this finite claim as `LineReview.cover`.

## Partition of a putative short run

Fix the machine, parameters, basis, prefix and an arbitrary common
preparation valid for all suffixes. There is one run per seed.
All these suffixes are accepted by membership. On early decisions
continue in a draining control that moves the input to the permanent
marker with no further work motion, then halt with the original bit.
Output is still given only once. Use relative work coordinates with
the initial head at zero. The prepared tape can be nonblank, with
no bound on how much preparation it took.

Let $`g\ge1`$ bits encode a work symbol. For a fixed integer $A$
large enough for the record format below put

```math
 W=\lfloor m/(1024g)\rfloor,\quad F=A\ell,\quad
 c_M=1/(2^{23}gA).
```

Only for constructing records consider runs having
$`T\lt c_M m^{5/2}/\ell`$. In particular $`T\le m^3`$. Partition
the work tape into tiles of $W$ consecutive cells with a common
offset for this run. A unit move crosses for exactly one of the $W$
offsets, also for negative coordinates. Choose an offset with $C$
crossings satisfying $`C\le T/W`$. This charges movements on holds and
on the marker as well. Since eventually $`W\ge m/(2048g)`$ and
$`\sqrt m\le2q`$,

```math
 2048 F C \le qm .
```

Assign each step, including a crossing step, to the tile of its old
work head. A position belongs to the step advancing past it. Drop
a chunk from the count if more than one tile advances its bits.
There are at most $C$ dropped chunks. Each requires a crossing from
the first advance through just before the last advance, and these
step ranges for different chunks are disjoint. All steps of the
run, including those for dropped chunks, are still retained.

I use the following alternative grouping.

1. On each tile with at least $K$ intact chunks, take its own steps
   in time order. Cut after the last advance of every $K$th intact
   chunk on that tile. Each completed window forms one group.
   Any leftover window stays on the reference run. There is at most
   one cut per group, also when it coincides with a crossing.
2. For tiles with fewer than $K$ intact chunks, accumulate whole
   tiles with positive counts in order of their coordinates. Stop a
   group as soon as it reaches $K$ intact chunks, then start afresh.
   Each group contains fewer than $2K$ intact chunks. An incomplete
   last group and any other tiles stay on the reference run.

Every group controls at least $K$ chunks, along with **all** the
other advances in its windows. Call the number of groups $G$.
A tile with $j\ge1$ completed windows had fewer than $`2Kj`$
intact chunks including the leftover. Therefore

```math
 B=2qK\le C+2KG+K .
```

A visit ends with a crossing or window cut, or at halt. The last
visit may be empty. Write $`v_i`$ for the number of visits in group
$i$. There are at most $`C+G+1`$ visits in total.

## Records and short groups

Store for one group its offset, group kind and a list of windows.
For a whole tile the window is all its visits. For a partial tile
the group consists of a single window. Each window gives the tile,
flags indicating initial and cut boundaries, and its visits in
order. On a partial tile save incoming and outgoing contents at
the bounding cuts. Even saving both ends costs at most $`2gW`$.
No window on a different tile of that group needs a snapshot.

At both ends of every visit save control, relative work position,
input cursor and the visible symbol. Include boundary flags for
crossing, cut and halt. Exit fields refer to the state **after**
the last step, with the landing position on a crossing. Include
empty advances, including visits entirely on the marker.

A group has at least one visit and no more windows than visits.
Use fixed-width counts and fields at these parameters, giving the
number of windows and the number of visits per window. Positions
relative to the origin have absolute value at most $`m^3`$,
cursors are bounded by $`rm\le m^2`$, and the number of visits
is bounded by $`m^3+B+1`$. Counts of stationary steps are unnecessary.
Consequently a fixed $A$ depending only on the machine suffices
for a record of length at most $`Fv_i+2gW`$. These fields make
the record unambiguous without describing the rest of the run.

Call a group short if $`128Fv_i\le m`$. Its record has length at
most $`m/128+m/512\le m/64`$. For large $m$ there are at least
193 short groups. To verify this, $`m\le4K`$ and the crossing
bound give $`2C\le qK`$. Together with the packing inequality
and $`q\ge1024`$ this yields $`q\le2G`$. Now $`2048F\le m`$
eventually. Thus

```math
 512 F\sum_i v_i \le 512F(C+G+1)\le Gm.
```

At most a quarter of the groups can fail the shortness test, and
$`G\ge512`$. The finite implication is verified in `LineReview.manyShort`.

## One record at a time

For any fixed short record $R$ occurring among the selected runs,
its cursor fields specify a set of physical positions. Denote by
$`S_R`$ the distinct patterns there realized by occurrences of this
record. The position set covers at least $K$ intact chunks in a realizing
run. Hence those positions touch at least $`m/8`$ distinct seed
coordinates, even if some other coordinates repeat many times.

For a uniform seed, the probability of matching any one such
pattern is at most $`2^{-m/8}`$. The event that the run is selected
and exhibits $R$ has probability at most $`|S_R|2^{-m/8}`$.
This is under the original seed law, without conditioning on
selection or on the path. There are fewer than $`2^{1+m/64}`$
binary strings of the allowed length. The probability of exhibiting
any short record with $`|S_R|\lt2^{m/16}`$ is bounded by

```math
 2^{1+m/64}\,2^{m/16-m/8}
 = 2^{1-3m/64}\le 2^{-\lfloor m/64\rfloor}.
```

It remains to exclude any selected run outside that exception.

## Recombining visits

Fix such a reference run. Choose 193 short groups, and choose one
pattern in $`S_R`$ for each. Use one realizing run per group, including
all its windows and repeat visits. Substitute the corresponding
visits in the order of the **reference**. All remaining visits use
the reference. Set each input position to the bit of the run chosen
for its advancing step.

For a whole tile all visits come from one donor starting on the same
prepared cells. A window on a cut tile starts either on the initial
contents or with a matched incoming snapshot. Between two visits
to that tile no other tile writes it. Departing writes affect only
the old cell. The outgoing snapshot after a cut supplies the cells
for the following window even if the step also crosses to a different
tile. This induction preserves the work contents needed at every
visit. In particular a return after many unrelated visits does not
require agreement on their interior steps.

A visit advancing positions $`[i,j)`$ can also see position $j$.
If it does, its symbol is fixed by the exit field. Across successive
empty visits the same boundary symbol propagates to the entrance
of the visit advancing it, or remains the marker. This applies also
to unmodified visits. Thus each visit can execute its own steps
with its own scanned symbols. Its entry and exit controls, heads
and cursor match the reference boundaries. Durations can differ.
All runs have the same initial configuration and no clock or other
side channel. The final visit supplies the accepting halt. There is
no requirement that the resulting run be short.

Different pattern tuples yield distinct suffixes because the groups
consume disjoint physical positions. The suffixes need not come
from a single seed. Exactness on **all** continuations therefore
forces

```math
  2^{193m/16}\le |Y_P|\le2^{12m},
```

which is impossible. This proves the stated movement tail. All
choices of the parameters needed for the estimates are uniform
over the prefix, polynomial basis, initial head and tape, and
over the two constant conventions. Only the fixed machine enters
$`c_M`$.
