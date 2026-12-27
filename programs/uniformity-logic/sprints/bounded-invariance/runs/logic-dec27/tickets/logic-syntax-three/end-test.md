# A conditional reduction for promised global emptiness

> The [unit theorem](unit.md) rules out the interval hypothesis below
> if the candidate proof is correct. This earlier transfer is conditional.

**Candidate under `syntax`.** The [bounded inspection algorithm](windows.md)
is unconditional in the stated promise model. Here is a separate
implication for **global** emptiness. It is conditional on where a
hypothetical counterexample can put its middle head. The transfer preserves
the exact allowance, including zero. It uses no sensing.

Fix any $`b\ge0`$. Suppose some machine $A$ obeys the all-input cap with
this allowance and satisfies the following hypothesis for some $`c\gt 0`$.
Decrease $c$ to a rational at most $1/2$ if necessary.

* For arbitrarily large integers $D$, there are $`2^{D-o(D)}`$ or more
  distinct binary interval contents at reachable cuts with all heads
  on bits, all spans through the cut at most $D$, and the middle position
  at least $cD$ behind the front. The interval includes both endpoints.
  Words, lengths and instructions at these cuts may vary.

Then promised global emptiness is undecidable at this $b$. Only existence
of the one fixed machine and constant is needed for the implication.
No such machine is established here.

A sufficient way the hypothesis could arise is a positive fraction of
the first $`2^d`$ cuts of the simple path in [placements.md](placements.md)
having that much space ahead of the median for infinitely many $d$,
with $`D=d+b+1`$. Spans through these cuts are at most $D$ for large $d$
by the cap. Each interval content admits only $`O_A(D)`$ records, all
distinct on the path. Conversely if the hypothesis always fails, on
each such simple path the median-to-front gap divided by $D$ tends to
zero **in density** in these prefixes.

## Stop the front and reuse two readers

Simulate $A$ until a head first reaches the right marker. Suppress its
original acceptance. If no such arrival occurs, never accept. Intercept
the arrival even on a halting instruction by using a control that checks
the new symbols before dispatching a halt. If several heads arrive
together, or a remaining head is at the left marker, reject. Otherwise
park the head at the right marker permanently. Use the other two heads
as follower $X$ and guide $Y$. Make two compiled machines with the two
possible assignments by name, and use the disjunction of their nonemptiness
answers. No observation of order is needed.

The original cap holds through arrival and the span can only decrease
afterward. In particular every failed attempt, every cutoff in the middle
of an encoding and every loop is safe. The rest of the construction is a
finite control for the two readers, parametrized by a deterministic source
machine on blank tape and a sufficiently large fixed lookahead $R$ depending
on $c$. Modify the source to have a nonaccepting initial configuration and
to need at least one step to accept.

Use logical head positions with bounded lookahead, implemented by reading
ahead and retaining a fixed buffer and an EOF flag for each reader. The
physical heads never need to back up. They can fill the buffers in
separate instructions, with the parked head still at the marker.
Make decisions using only requested logical symbols, so prefetch alone
does not trigger an EOF test.

### Idle steps and attempts

In idle mode compare the next $R$ bits at the two logical positions.
An incomplete comparison at EOF rejects.

* On inequality advance only $X$ by one.
* On equality other than $`0^R`$ advance both by one.
* On two copies of $`0^R`$ consume those $R$ bits at both positions and
  begin an attempt.

In an attempt advance $Y$ alone over one initial row. Then read rows
in parallel, one bit at each head per logical move, requiring at least
one pair. Require the first row at $X$ to be initial. Check that each
row at $Y$ is the one-step successor of its simultaneous row at $X$,
with equal lengths. When $Y$ is at EOF at a valid paired row end,
require the remaining suffix at $X$ to consist of one or more complete
accepting rows through that **same EOF**. Accept only then.

On failure before EOF return to idle at the current positions. It is
enough to reject outright on failure involving EOF. Enforce in addition
that the bits consumed by $Y$ in an attempt contain no consecutive ones,
breaking off before consuming the second one. Include the trigger zeros
in the attempt. One can check this on every consumption with one flag.
Use bounded lookahead no larger than $R$ for parsing, taking $`R\ge 5`$.
On an infinite bit extension an attempt always advances the guide
whenever it consumes, and until guide EOF never consumes more bits at
the follower. No progress-free retry is possible since each trigger
consumes $R$ bits. If $X$ starts at or behind $Y$, it stays at or
behind $Y$ until the residual check, and idle inequalities cannot move
it past $Y$.

### Rows and soundness for arbitrary starts

Each row starts with `1000` and contains a nonempty list of cells.
Encode tape symbols with an optional state and head by fixed-width
binary codes, then encode each code bit by `10100` or `10010`.
Only row starts contain `1000` and no row or concatenation contains
`11`. Check legal codes, one head per row, blanks and an arbitrary
initial origin in initial rows, and the state in accepting rows.
A fixed buffer checks each update using the old cell and its two
neighbors, delaying the comparison until the right neighbor is available.
Reject moves outside the finite row. Row ends are the next header
or EOF. All these tests are finite-state for the fixed source.

Even if the follower was originally ahead of the guide, acceptance
certifies a computation. At the start of the paired scan the follower's
suffix is strictly longer than the guide's, by lockstep motion and
the required nonempty remainder. The entire follower suffix is a list
of rows. The first paired guide header must therefore start some later
row in this very list. Say its index is $`j\ge1`$ with indexing from zero.
If there are $N$ rows, every row $i$ with $`i+j\lt N`$ has its successor
at $i+j$. The last $j$ rows are all accepting. Starting at zero and
taking strides of $j$ reaches one of those rows after valid updates
from a blank initial configuration. This handles false initial matches
and all retries. [Stride.lean](Stride.lean) checks exactly this last
chain argument given the paired and residual row conditions. Lean 4.19.0
with `import Std` reports `propext`, `Classical.choice` and `Quot.sound`.
Parsing, compilation and the counting argument below are by hand.
Conversely from a tie on a trigger followed by a
complete accepting history ending at EOF, the attempt succeeds with
$`j=1`$. Any accepting computation has a sufficiently wide encoding.

## Why a long old interval can launch the test

All probability bounds below count possible interval contents. They
need no randomness in the input to $A$. Put $`\epsilon=c/100`$ and choose
$R$ sufficiently large as below. Let the interval be $`[u,z]`$ of span
$g$, with middle position at most $z-cD$. We may restrict to
$`D-g\le\epsilon D`$, since shorter contents number at most
$`2^{(1-\epsilon)D+2}`$.

Consider ordered idle starts $`x\le y`$ on a bit word extending the
interval, with

```math
x\ge u-(c/8+\epsilon)D-2,\qquad y\le z-cD .
```

Here and below round interval endpoints to integers, allowing bounded
rounding errors. Run the reader on an infinite extension for the argument.
The guide passes every later position, since idle inequalities must
eventually stop by coincidence if nothing else intervenes. For counting,
classify each guide bit by the step consuming it. In particular a
**tied idle** bit means an ordinary one-bit idle advance from $`X=Y`$.
There is no test of this equality in the program.

### Two exceptional sets, uniform over all these starts

All but an exponentially small fraction of the $`2^{g+1}`$ intervals
have both following properties, simultaneously for all such ordered
starts and arbitrary exterior bits. Restrict the counts to positions
of $Y$ through $z-R$, so idle lookahead stays inside the word when
both starts of a comparison are at least $u$.

1. Fewer than $`\epsilon D`$ positions in the interval are consumed by
   ordinary idle matches with $`u\le X\lt Y`$.
2. Fewer than $`\epsilon D`$ positions in the interval are consumed in
   attempts, including trigger zeros.

For the first assertion a violation supplies
$`r=\lfloor\epsilon D/R\rfloor`$ matching pairs of length-$R$ substrings
with increasing starts on each side and disjoint guide blocks.
Take them from left to right, skipping at most $R$ guide positions
per choice. The follower position increases at each such match.
For prescribed starts the fraction is at most $`2^{-Rr}`$, since every
bit of each guide block is prescribed by a strictly earlier bit,
even for overlapping comparisons. The choices of starts number at
most $`\binom{D+1}{r}^2`$. With $R$ fixed sufficiently large this product
is exponentially small, using $`\binom{n}{r}\le(en/r)^r`$.

For the second assertion the consumed guide positions in attempts form
at most $(D+1)/R+2$ disjoint intervals after restriction. Only boundary
attempts may have lost their trigger zeros. The number of ways to choose
the intervals, merging adjacent ones for the count if necessary while
keeping their possible breakpoints, is at most
$`\exp(O(D\log R/R))`$ for large fixed $R$. For example encode the
nondecreasing endpoints as a multiset of at most $2(D+1)/R+4$ elements
of $D+2$ cut positions. With total length at least $`\epsilon D`$,
at least $`\epsilon D/2-(D+1)/R-2`$ disjoint bit pairs must each avoid
`11`. The fraction for fixed intervals is at most $(3/4)$ to this power.
Taking $R$ large proves the assertion. Both estimates depend on $c$,
independently of the source machine.

### Merge before choosing the truncation

Use the interval of guide positions

```math
I=[z-cD,z-cD/2).
```

Apart from the two exceptional sets, each trajectory spends strictly more
than half these positions on tied idle advances. Indeed idle matches with
follower before $u$ consume at most $`(c/8+\epsilon)D+O(1)`$ positions by
monotonicity and advancement of the follower. All other exceptions together
consume at most $`2\epsilon D`$. This is less than half the length of $I$.

Compare with a reference reader started in idle with both logical positions
at the left of $I$ (round down). Its set of tied idle positions intersects
that of each trajectory in $I$. At an intersection both have the very same
logical state and positions on the same tape. Idle mode forgets all previous
attempts. Hence all trajectories agree with the reference after $I$.
Only bits through a bounded lookahead are needed for these comparisons.

### Find an accepting suffix and end the word there

Suppose the source accepts. Fix the bit string $H$ of one complete
accepting history and let $`h=|H|`$. This is used only in the proof.
In $`[z-cD/8,z-cD/16)`$ the reference reader has linearly many tied
idle advances on every nonexceptional interval. Here the follower
is already within the interval, and $`2\epsilon D`$ is smaller than
the length of this last range. Use these advances as opportunities
to expose the bits in a uniformly counted interval.

At a tied ordinary idle advance from position $p$, the decision is
known from bits through $p+R-1$. All prior decisions can also be made
with that prefix since the follower is never ahead and neither reader
looks more than $R$ bits forward. If the next $1+R+h$ bits are

```math
1\,0^R H,
```

then every intervening idle comparison through $p+R$ includes that one.
The tied heads therefore reach the new trigger at $p+R+1$ and can
accept if the word ends just after $H$. The test of that suffix has
conditional probability $`2^{-(1+R+h)}`$ for fresh bits. To make the
trials disjoint, after each test skip opportunities until the next
tested bits would be fresh. This loses at most a constant number per
trial. The decision to test is made from the exposed prefix alone.
Thus the fraction with linearly many opportunities and no success is
exponentially small, by successive conditional probabilities, or
the adaptive count in [placements.md](placements.md). For large $D$
the whole tested segment lies in the interval.

There are only polynomially many choices of span and middle offset.
All the losses above together exclude at most $`2^{D-\Omega(D)}`$
contents. The hypothesis supplies a reachable good interval with a
successful test. Choose the **earlier truncation** making the new
right marker the position $z'$ just after that copy of $H$.
We have $`z-cD/8\le z'\le z`$.

Until its first arrival at $z'$, the original control sees exactly its
old symbols. At that arrival only the original front name can be there,
since the two others are still at or behind $z-cD$ by monotonicity.
The arrival was an actual cut of the old execution, including if it
would dispatch a halt. Its span is at most $D$. In the correct one
of the two compiled assignments the remaining logical starts obey

```math
z'-D\le x\le y\le z-cD,\qquad
x\ge u-(c/8+\epsilon)D .
```

They are on bits for large $D$ since $g$ grows and the cap forces
the original front position to grow exponentially in $g$ on its
reaching prefix. The starts therefore fall under the uniform merge
argument. All actions up to the successful trigger use only bits
before $z'$, for any such start. The finite reader now sees the
required EOF at the end of the accepting history. This proves
completeness without assuming the histories were planted independently
of the original computation.

## What remains conditional

The residual-row check establishes soundness without an order promise.
The supply of text after the median is used for completeness. If its
length is sublinear in the span, the fixed lookahead and counting
argument above do not ensure a meeting. The unrestricted three-head
question and its global consequence remain open here.
