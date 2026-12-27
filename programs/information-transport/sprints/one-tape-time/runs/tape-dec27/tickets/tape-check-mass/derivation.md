# Independent proof by resampling specified input positions

The central difficulty is that an accepting path on an erroneous input
can have arbitrarily small probability. I fix all the random choices
by time, show a counting inequality for each such fixing, and average
only at the end. This keeps the input used for each application of the
error guarantee independent of the machine's random choices. Specifically
I show that $X$ always belongs to $Y$, and that
$`\mathbb E_X p_X\ge1/2`$ with $`p_y\le2^{-S}`$ for each
$`y\notin Y`$ implies $`L=\Omega(NS/(n^2\log S))`$.

## Source and gate accounting

All logs are binary. Use $`N=2^n`$, $`n\ge8`$ and an integer threshold
$`2^{21}n^3\le S\le N/(64n)`$. Write

```math
 P=2^{\lfloor\log n\rfloor},\quad
 r=\left\lfloor\frac{S}{64n^2}\right\rfloor,\quad
 q=\lfloor\log r\rfloor,\quad K=rq,\quad s=\lceil\log S\rceil .
```

Let $Y$ be all tables of length $N$ made with at most $S$ binary
AND, binary OR and unary NOT gates in total. Inputs, constants, fanout
and the choice of output are free. Increasing binary addresses have
wire zero least significant. Divide the address by $P$. Its quotient
$j$ gives the coordinates of the field element $z$ in the specified
power basis, from low to high and padded by zeros. Its remainder
selects one of the first $P$ coordinates of the polynomial value.
Use $K$ independent uniform coefficients in $`\mathbb F_{2^n}`$,
starting with degree zero. This gives the table $X$ in the question.

Any prescribed bits meeting at most $K$ rows are uniform. Evaluation
on those distinct field points is a surjective linear map by polynomial
interpolation. Coordinate projection is also surjective. Every fiber
has the same size. We count coefficient choices with their multiplicities
throughout.

For each fixed seed, XOR needs at most four gates. One field product
needs at most $`9n^2`$ gates. Convolution uses $`n^2`$ ANDs and at most
$`n^2`$ XORs. To reduce, each low coordinate XORs its original value
with a fixed subset of the $n-1$ higher coefficients. This costs at most
$`n^2`$ more XORs, for any power basis.

Write the polynomial in $r$ blocks of $q$ coefficients. Compute
$`1,z,\ldots,z^q`$ with at most $q$ products. For each of the $n$
coordinates of the first $q$ powers, form all subset XORs, adding one
bit to an already computed subset each time. This costs at most
$`4n2^q`$ gates. Each block value is a fixed binary linear function of
the $nq$ power coordinates. Each output bit uses one chosen subset
wire per coordinate and at most $n-1$ further XORs. Horner evaluation
of the block values in $`z^q`$ uses at most $r$ field products and $r$
field sums. A selection tree for the requested bit needs at most $4n$
gates. Since $`1\le q\le r`$ and $`2^q\le r`$, the total is at most

```math
 9n^2(q+r)+4n2^q+4rn^2+4rn+4n\le34rn^2\le S .
```

Thus every sample belongs to $Y$, including at finite admissible
lengths. Conversely, order a circuit topologically, pad to $S$ gates
and allow two references per gate from all $`S+n+2\le2^{s+1}`$
names. Two type bits suffice. Even counting invalid descriptions gives

```math
 \log |Y|\le S(2s+4)+s+1\le3Ss.
```

## Coupling at a fixed inclusive deadline

Consider the specified machine at this length. It has at most $N$ states,
one pausable one-way binary input with permanent marker, and one
initially zero semi-infinite binary work tape. Both heads start at zero.
A transition sees the control and current symbols, writes the old work
cell, changes control and moves each head by at most one, with a work
move left from zero clamped to zero. The machine has no external clock,
oracle or reset. The event is a visit to a final state at any time
$`0,\ldots,L`$, with no restriction after the deadline.

For the analysis, make every final state absorbing, keeping the work
cell and head unchanged and advancing input up to the marker. This
preserves the event, including initial acceptance. If needed, treat a
halt without acceptance as a rejecting sink. Fix a table $`\omega`$ of
transition choices at every time before $H=L+N$ and for every local
observation at that time. Draw entries independently with the specified
local transition probabilities. Only a finite set of outcomes per entry
is needed, even for real probabilities. For each individual input this
has exactly its original law up to first acceptance, since the next
time slice is fresh. The same table couples all inputs. The time index
belongs to the proof alone.

Write $`A_\omega(y)`$ for the indicator of being final at time $L$ in
this modified machine. Then $`\mathbb E_\omega A_\omega(y)=p_y`$.
For each success extend the computation to $H$. At most $L$ work moves
occur, and all $N$ bits have been advanced past. The extension allows
unread positions to be assigned to visits. Reaching a final state for
the first time after $L$ still gives indicator zero.

For the lower bound take $`n\ge64`$ and suppose

```math
 L\le 2^{-46}\frac{NS}{n^2s}.
```

We will show that under the pointwise error cap the mean on the source
is strictly below one half. Here $`H\le N^2`$. Let

```math
 h=P\lfloor K/2\rfloor,\qquad W=\lfloor S/(2^{25}n)\rfloor .
```

The floor inequalities give
$`r\ge S/(128n^2)`$ and $`q\ge\log S-8-2\log n\ge s/3`$ by the
lower bound on $S$. Since $`n/2\lt P\le n`$, $K\ge2$ and $`q\le s`$,

```math
 \frac{Ss}{2304n}\le h\le\frac{Ss}{128n},\qquad
 \frac{S}{2^{26}n}\le W\le\frac{S}{2^{25}n}.
```

## Timed records

For each successful reference computation, partition the work tape
into tiles by assigning cell $a$ to $`\lfloor(a+u)/W\rfloor`$.
For shifts $`0\le u\lt W`$ a unit move crosses a boundary in exactly
one shift. A clamped move crosses none. Choose a shift giving at most
$L/W$ crossings. A tile may be shorter at zero.

A step belongs to its departure tile. A bit belongs to the step that
advances past it. For each tile separately list its steps in chronological
order, retaining their absolute times. End a window whenever its bit
count reaches $h$ and give any remaining steps a last window. A visit
is a maximal consecutive stretch of steps in a window. Ignore windows
with no bits when selecting changes, but retain their reference steps.
With $J$ cuts at multiples of $h$ and $V$ total visits,

```math
 J\le N/h,\qquad V\le 1+L/W+J .
```

An input advance simultaneous with a crossing ends on the old tile's
list. An event which is also a window cut can only reduce the upper
bound on visits.

For a window of $v$ visits consuming $b$ bits record the following.

1. Save the shift, the positive count $v$ in unary with a stop bit,
   and two flags for a previous or a following window on this tile.
2. For every visit save both endpoints, just before its first step
   and just after its last. At each endpoint save absolute time,
   control, work position, number of input bits consumed, and current
   input symbol, including the marker.
3. If there is a previous window, save the tile contents just before
   the first step. If there is a following one, save them just after
   the last step. Pad a short tile with zeros. An untouched tile starts
   at zero and a tile never visited again needs no outgoing snapshot.

This is a self-delimiting description. A time or work position costs
$2n+1$ bits, a control or input index at most $n+1$ each, a symbol
two bits and the shift $n$ bits. Thus its length $`\ell`$ is at least
$n$ and at most $32nv$ plus $W$ per saved snapshot. There are at most
$2J$ snapshots. Summed over one run, the length satisfies

```math
 \sum\ell\le32n(1+L/W+N/h)+2WN/h\lt N/(256s).
```

Indeed, multiplying the middle expression by $s/N$ bounds it by

```math
 32ns/N + 2^{-15} + 73728 n^2/S + 4608/2^{25}\lt 1/256
```

using $`n\ge64`$, $`s\le n`$ and $`S\ge2^{21}n^3`$.

Call a nonempty window cheap if $`128s\ell\le b`$. More than half of
all bits lie in cheap windows by the summed length bound. The record
specifies each consumed interval by its endpoint input counts. A cheap
record determines a set $I$ of $b$ positions meeting at most

```math
 b/P+2v\le h/P+2h/(128sn)\le K
```

rows. This allows partial rows at both ends of every visit. In
particular, uniformity applies to each **fixed** such set.

## Why all substitutions use the same deadline

Fix $`\omega`$ and a cheap record $R$. Let $`D_R`$ be the set of
patterns on its consumed positions arising in successful runs on
source tables with that record, allowing all shifts. No computation
of this set is required.

On a single successful reference run select any collection of its
cheap windows. Choose a pattern independently from each corresponding
$`D_R`$ and use one donor exhibiting it for all visits of that
window. Change just the selected positions, keeping all others from
the reference. The result still has $`A_\omega=1`$.

To check this, follow the reference visits in their actual time
intervals. Each chosen donor has the same interval endpoints, controls
and work-head positions. The departure tile is the only tile written.
For a first window the initial cells are zero. At a change of window
on the same tile the snapshots match, and between visits to that tile
no other step changes it. Thus the active tile agrees with its donor
at each entry. The absolute positions also enforce the same left-edge
behavior. The symbol advanced over comes from the visit's owner.
A visit from input count $a$ to $b$ can also test position $b$ without
consuming it. The saved exit symbol agrees with the reference, as do
the entrance symbols of subsequent visits holding that position.
This includes $a=b$ and the permanent marker. Induction now reproduces
the selected transitions because the same $`\omega`$ is used at the
same times. An unselected visit uses the reference itself. At time
$L$ the active computation is final, whether that time lies inside a
visit or on a boundary. This also handles $L=0$.

## Paying for choices made after seeing the random table

For fixed $`\omega`$, call a record deficient if
$`|D_R|\lt2^{b-2\ell}`$. A random seed whose successful run exhibits
this record must have one of those patterns. Uniformity gives a
probability at most $`2^{-2\ell}`$, without conditioning on the record.
There are at most $`2^\ell`$ strings of each length. The probability
of any deficient cheap record is at most

```math
 \sum_{\ell\ge n}2^{-\ell}=2^{1-n}.
```

For a successful reference outside this exception, select cheap
windows until their combined bit count $B$ first reaches $8Ss$.
This is possible since $`8Ss\le N/8`$. Write $M$ for the union of
their positions. The sets are disjoint, and

```math
 8Ss\le B\le 8Ss+h,\qquad
 \sum_{\rm selected}\ell\le B/(128s)\le Q=\lfloor S/8\rfloor .
```

The last inequality holds for the integer sum, using the slack in
$`h\le Ss/(128n)`$. Define a fixed family $`\mathcal M`$ by decoding
all concatenations of records of total length at most $Q$ and taking
the union of their consumed positions. This definition uses no
transition choices. Hence $`|\mathcal M|\le2^{Q+1}`$, even though
the witnessing $M$ can depend on both the seed and $`\omega`$.

For a fixed word $x$ let $`y_M(x,Z)`$ overwrite $M$ from an independent
uniform word $Z$ of length $N$. For the witnessing $M$, the product of
pattern sets above covers at least $`2^{B-2Q}`$ distinct assignments.
There is no need to count paths realizing the same assignment. Thus
with $`D=2^{\lfloor S/4\rfloor}`$,

```math
 \Pr_Z[A_\omega(y_M(x,Z))=1]\ge 1/D,\qquad
 \Pr_Z[y_M(x,Z)\in Y]\le2^{3Ss-B}\le1/(2D).
```

At least $`1/(2D)`$ of the overwrite choices are erroneous acceptances.
For this fixed table of randomness we obtain

```math
 \mathbb E_X A_\omega(X)\le 2^{1-n}
 +2D\sum_{M\in\mathcal M}
 \Pr_{X,Z}[y_M(X,Z)\notin Y,\ A_\omega(y_M(X,Z))=1].
```

[Mask.lean](Mask.lean) proves the finite counting steps
`TimedMask.projected` and `TimedMask.transfer` behind these two
exception and error estimates. The latter sums over a fixed family
even when different witnesses work for different successful draws.

Finally average over $`\omega`$. For **each fixed** $M$, the query
word depends only on $X,Z$, which are independent of $`\omega`$.
The pointwise false-acceptance hypothesis gives

```math
 \mathbb E_X p_X\le2^{1-n}+2D\,2^{Q+1}2^{-S}
 \le 2^{1-n}+2^{2-5S/8}\lt1/2 .
```

This contradicts the premise. Since $`s\le2\log S`$, the requested
bound follows with an absolute constant, independent of the power
basis, machine, transition probabilities and threshold sequence.
