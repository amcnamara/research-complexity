# A diameter bound using two accepting paths

Here is a second proof of the assigned probability bound.
It pairs two selectors and chooses one partition of the work
line **after seeing both complete paths**. It does not produce
a predictor from a single history.

Use $`p=k^2`$, $`m=kp`$ and
$`B=\lfloor(1-\epsilon)k\rfloor`$. The machine has fixed finite
control and work alphabet. One prepared tape, head position and
state are shared by all continuations of this header. Count work
moves from the delimiter through halt, including pauses and marker
work. A path is cheap if it takes at most $`a_*kp^2`$ such moves.
All logs below are binary.

Let $`u\in\{0,1\}^m`$ specify all target bits $y$. Present all
five ports of each bundle with their required values, so each
port contains the target at its image in the grid. The selector
vector $b$ follows all the data. Soundness must hold on arbitrary
formatted data, including data outside this sampling law.

## A fixed word of choices

Order the two local alternatives at each branch. A string $w$
of $B$ bits supplies the next bit only at an actual branch. Extend
a shorter accepting path's list of choices with arbitrary padding.
Missing bits never authorize more branches. A decision to guess
now or later is itself a branch if both options are possible.

On a given seed, for each such $w$ let $`S_w(u)`$ be the selectors
with a cheap accepting path supplied by $w$. For paths in this
set the histories through the step consuming the last data bit
agree. Indeed the current state and scanned symbols determine
whether there is a branch, and the next supplied bit then fixes
the transition. That step can expose the first selector bit but
cannot read it. If necessary normalize an early accept by draining
the rest of the input to the marker, making no work moves or further
choices. This creates no new accepted inputs or motion. The head
writes only at its old position throughout.

Fix $`0\lt\delta\lt1/2`$ with $`H_2(\delta)\le\epsilon/2`$.
Call a seed bad if for some $w$ two members $`b,b'`$ of
$`S_w(u)`$ differ on a set $I$ of more than $`\delta k`$ blocks.
The two paths may diverge as soon as selectors can be read.
Their completion times and actual numbers of choices can differ.

## One common partition and two records

Let $g$ be a positive integer giving enough bits per work symbol
and let $q$ count states after normalization. Set

```math
 \beta=\delta/225,\qquad \tau=\beta/16,\qquad
 W=\lfloor\tau p/g\rfloor .
```

For a small constant $`0\lt\eta\le\beta/8`$ to be fixed later,
choose $`a_*=\eta\tau/(4g)`$. Partition the integer work line
into intervals of $W$ cells, called tiles. Use the initial head
as coordinate zero. Each unit move contributes one crossing
over all $W$ offsets combined. Counting even the common part twice,
there is an offset where the total $C$ over both paths satisfies

```math
 C=C_1+C_2\le 2a_*kp^2/W\le\eta m ,
```

since $`W\ge\tau p/(2g)`$ for sufficiently large $k$.

Assign each input bit to the tile of the old work cell on the
step advancing past it. In each block of $I$, take a tile owning
a largest number of zeroth ports, breaking ties by spatial order.
Immediately after consuming the last port bit of that block,
save this tile's contents and give it a new label. This happens
even if another tile contains the head. Each label consists of
a tile and the number of its previous changes of label. The
location of every change and the label of every data bit agree
between the two paths. No change of label lies inside a bundle.

Record the offset, $w$, $`b,b'`$ and the following fields for each
path.

* At each crossing keep the direction, post-step state, cumulative
  number of actual input bits consumed and newly exposed symbol
  (zero, one or the permanent marker). Tile indices and entry
  cells follow from the offset and directions.
* Insert a visit boundary at each change of label, even if the
  current tile retains its label. Keep the affected tile index,
  image, post-step state, head offset in the current tile, cursor,
  exposed symbol and placement relative to crossings. Merge a tie
  with the crossing after performing the old write. Distinguish
  such a tie from a cut immediately before or after a crossing.
* End with halt. Keep the cumulative actual choice count at the
  end of every visit, including the last. Marker advances leave
  the input count fixed. One may also save final state and head
  offset and flag a terminal crossing.

These records determine which segment of the input and of $w$
belongs to each visit. A visit consumes an interval of input bits
and can additionally inspect the held bit at its end. That bit is
either recorded or the permanent marker. In the common data
history there can be many empty visits with the same held bit.

## What a pair forces

Fix a realized pair of records. Let $E$ consist of seeds having
that pair. Within each path choose any label and take its visits
from one seed in $E$, all other visits from a second seed in $E$.
Assign each data bit from the donor of its advancing label. Use
the path's own fixed selector.

The resulting path is legal. At the start all donors have the same
preparation. At each entrance the state, position and cursor agree.
A tile inherits its own donor's writes up to a change of label,
when the recorded image agrees for both donors. A crossing writes
only on the departing tile. The held bit agrees with the combined
input, because every donor showing that bit at the boundary has
the recorded value, including the donor that ultimately consumes
it. The choices used in a visit start and end at the same indices
in $w$. Thus each visit follows its donor exactly until its end.
The same induction applies after the data, including any return
to an old tile after the marker. No elapsed time is transmitted.
The resulting accepting path stays within the choice budget.
It need not stay within the move threshold.

In each block of $I$ count the distinct target coordinates whose
$y$ label differs from at least one incoming port label. Write
$t$ for the total over those blocks. Each such port is checked by
at least one of the two selectors. In that path use the port's
label as the first donor label. A difference in the corresponding
seed bit would give a false equality in the mixed input. This is
still a formatted word and would be accepted, contradicting soundness.
Consequently every seed in $E$ agrees on all $t$ coordinates, so

```math
 |E|\le2^{m-t}.
```

This is [`BudgetReview.projected`](Pair.lean). Its two possible
checks stand for the two completed paths. It assumes the equality
obtained from mixing one label. No property of the probability of
a mixed word is needed.

## Counting separated coordinates

Consider one block in $I$. Write $f$ for the label of each
vertex's zeroth port and $l$ for the size of its largest class.
The split tile gives a new label before the targets are scanned.
Every vertex in that class therefore has its zeroth port separated
from its target. Write $s$ for the number of separated targets
in this block, so $`l\le s`$.

Let $D$ count the four forward edges $`v\to T_jv`$ for $`1\le j\le4`$ at each
vertex with different $f$ labels, with multiplicity. The four maps are
the two shears $`(a,c)\mapsto(a+2c+j,c)`$ and the two shears
$`(a,c)\mapsto(a,c+2a+j)`$ with $`j=0,1`$ in each pair.
Use the [four-shear inequality](https://github.com/amcnamara/research-complexity/blob/6966ce399a53c9731153b4da869d6fde832e0ff5/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-check-order/derivation.md#a-direct-estimate-for-the-four-shears)
for each color indicator minus its mean. The sum of the variances
is at least $`1-l/p`$, since the class proportions sum to one and
each is at most $`l/p`$. A differing forward edge contributes two
to the sum of squared differences over colors. Thus

```math
 1-l/p\ \le\ 28\cdot 2D/p .
```

Write $r$ for the number of bundles with any internal label
difference. At most $`4r`$ differing edges leave these bundles.
On another differing edge, the port of the source and the
zeroth port at the destination have different labels, so at
least one is separated from that destination's target. Each
shear is a permutation. With at most four incoming edges per
target, we obtain

```math
 D\le 4(r+s),\qquad p\le l+56D\le225s+224r .
```

[`BudgetReview.bill`](Pair.lean) proves this estimate from the
color inequality and the label hypotheses. It works with
coincident images of different permutations.

For every internally split bundle there was a crossing between
two successive old cells used to advance past its bits, counting
a crossing on the first such step. The corresponding time
intervals can be chosen disjointly for distinct bundles.
They lie in the common data phase. Hence the sum of these $r$
counts is at most $C$. Summing over $I$ gives

```math
 t\ge |I|p/225-C\ge(\beta-\eta)m\ge 7\beta m/8.
```

## Paying for both records

Fix the crossing counts. The direction, state and exposed
letter fields give at most $`(6q)^C`$ possibilities. Each cursor
sequence is weakly increasing with values from zero through
$`6m+k\le7m`$. The product of the two counts is at most

```math
 \binom{7m+C_1}{C_1}\binom{7m+C_2}{C_2}
 \le \binom{14m+C}{C}.
```

For positive $C$ the log cost including those fields is at most

```math
 C\log_2(90\mathrm e q m/C)
 \le \eta m\log_2(90\mathrm e q/\eta).
```

Here $`\mathrm e`$ is Euler's number. We used $`C\le m`$ and
monotonicity in this range. At zero crossings the cost is zero.
Choose $`0\lt\eta\le\beta/8`$ small enough that this log cost is at
most $`\beta m/8`$.

Even charging both snapshots at each split costs at most
$`2kgW\le 2\tau m=\beta m/8`$ bits. All remaining fields together
cost $`O_M(k\log(k+1))`$ bits. In detail, each path has at most
$`C+k+1`$ visits. The weakly increasing choice counts through
their ends have at most $`\binom{C+k+1+B}{B}`$ possibilities per
path. This includes the choice length actually used. All split
positions, head offsets, cursors and affected tile numbers each
take $`O_M(\log(k+1))`$ bits, since the head starts at relative
zero and moves only polynomially far. There are at most $k$
such extra cuts per path. This also pays for both selectors,
the padded word, the offset and crossing counts. These costs are
at most $`\beta m/8`$ for all sufficiently large $k$ at fixed
$`\epsilon`$ and machine.

Each bad seed occurs in some pair of records. We have included
all choices of the two selectors and the common word, and each
record pair fixes at least $`7\beta m/8`$ of the uniform seed bits.
A union bound therefore gives

```math
 \Pr_u[\text{bad}]\le 2^{3\beta m/8-7\beta m/8}
 =2^{-\beta m/2}.
```

## The selector fraction

For a remaining seed take any one member of each nonempty
$`S_w(u)`$ as center. Every other member lies within Hamming
distance $`\delta k`$. Under the product measure on error patterns
with bias $`\delta`$, each pattern in that radius has mass at least
$`\delta^{\delta k}(1-\delta)^{(1-\delta)k}=2^{-kH_2(\delta)}`$,
where $`H_2(x)=-x\log_2 x-(1-x)\log_2(1-x)`$.
So the union of all sets has uniform fraction at most

```math
 2^{B+kH_2(\delta)-k}\le2^{-\epsilon k/2}.
```

Every cheap accepting path was included by padding, and the
selectors are independent of the data. Since $`m\ge p`$, the
joint probability in the question is at most
$`2^{-\epsilon k/2}+2^{-c_*p}`$ with $`c_*=\beta/2`$.
The cost threshold and constants depend only on the machine
and $`\epsilon`$. This calculation requires only the fixed
positive budget deficit in the assignment.
