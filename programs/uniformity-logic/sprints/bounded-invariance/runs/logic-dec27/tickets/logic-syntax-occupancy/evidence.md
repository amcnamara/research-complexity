# How much time can the middle position buy?

**Candidate answer under syntax.** The auxiliary ratio is unbounded.
On a simple initial path it can attain the full order
$`\Theta(\log(s+2))`$ for a request-free component stretch starting
at instruction time $s$. It can do so infinitely often on one
continuing path. There can even be arbitrarily many **consecutive**
request-separated gaps all with growing ratios. These examples
have costly setup and admit shortcuts.

**The main comparison remains open.** I have no proof that every
machine with worst-case $`o(\log m)`$ requests has bounded span and
no machine achieving both that request bound and unbounded span.
The new [scale count](scales.md) shows how many different widths
would have to support the phenomenon on shortest paths. It proves
a logarithmic lower bound with sparse exceptional widths. Other
sufficient tests below apply even when the two gaps contain all
short binary factors.

## Model and dependence on earlier work

Use a deterministic finite control on a single immutable binary word
of length $m$, with three named heads initially at the left marker.
All read their symbols and simultaneously stay or step right, clipped
at the right marker. Only designated instructions observe equality
of positions of physical heads $`1,2`$. Count **every** executed
designated instruction, including false, ignored and repeated
readings, through rejects, markers, halt and loops. Bound the maximum
over all words by $P(m)$. At every cut on every word require

```math
\max_i \mathrm{pos}_i-\min_i \mathrm{pos}_i
\le \lceil\log_2(m+2)\rceil .
```

A relative record includes the control, named offsets from the
minimum and **all** letters of the closed interval. A simple path
has no repeated such record. A shortest prefix minimizes elapsed
instruction count to the last record over all input choices.
The distinction permits changing a fresh suffix to save time.

* [The previous stretch estimate](../logic-syntax-probes/stretch.md)
  and [the omission test](../logic-syntax-probes/occupancy.md) at
  `4138697421cef8ecc47f9fc40b47a1170d1c0caf` supply the parent
  bound $`e\le C(s+1)\log_2(s+2)`$ and the unrestricted necessity
  of $`\Omega(\log m/\log\log m)`$ requests for unbounded span.
* The positive-cycle and two-prefix arguments use
  [the relative graph](../logic-syntax-three/windows.md) and
  [the two estimates](../logic-syntax-three/critical.md) at
  `d68e9910d951af4f923ad27930edfe81718a9a8e`.
* For **setup only**, the examples use the
  [one-pair width traversal](../logic-syntax-onepair/onepair.md)
  at `8aeb821de214fe4e3efe2eea55194881427ecb65`. Its tests are
  charged. Choosing to enter a tour never authorizes growth.
* The earlier [logarithmic upper construction](../logic-syntax-probes/logarithmic.md)
  at `4138697421cef8ecc47f9fc40b47a1170d1c0caf` and its independent
  review are separate. None of the proofs here assumes that
  construction or supplies a verdict on it. The two-head objective
  in the program and the general logical inspector are unchanged.

## Three tests of the auxiliary claim

| Test | Finding |
|---|---|
| [One tour](tour.md) | At span $d$ an offset exchange controlled by real tape bits gives $`8(d+1)2^d`$ distinct tick starts in one circuit. One word realizes all middle offsets above every closed bit window. For any fixed factor length almost every tick has all those factors on both sides. |
| [Return and continue](repeated.md) | At odd block widths $d$ a second track permits a verified exit after $`8(d+1)4^d`$ ticks at bit span $2d$. A sparse sequence of these tours has entry times $`\Theta(4^d)`$. The same path reaches larger spans again. |
| [Consecutive gaps](chains.md) | For $k$ with $`d^{1/k}\to\infty`$, one can insert $k+1$ consecutive requests with every intervening time ratio $`\Theta(d^{1/k})`$ and total product $`\Theta(d)`$. The product is optimal at fixed span by record counting. Each gap has a long component stretch, with bounded endpoint losses. |

The third test flips just one incoming bit per interruption. The
discrepancy travels to the trailer and triggers a second change
of mode, restoring the old path exactly. Distinctness across
alterations requires controlling the changed **intermediate**
records. The choice of times excludes collisions with earlier
alterations. Erasure inside one visit to the auxiliary mode
preserves the one-word realization. All modes keep the same
outer width except the guarded exit. A premature or malformed
exit cannot authorize a larger width. The bounded displacements
at intermediate bit instructions, missing required bits and
terminal requests are part of the construction.

## A shorter route through the returning example

The $`O(d^2)`$ diameter argument in [repeated.md](repeated.md)
can be improved to $`O(d\log(d+1))`$ in the returning tick graph.
This further limits the use of its large occupancy to enforce
time. The independent bound in [hubs.md](hubs.md) counts visits
even when they are interrupted.

Work on a cleared $x$ row with offset $`h\lt d`$ and either phase.
Take any positive $N$ with

```math
N\le h+1,\qquad 2(N-1)\lt d-h .
```

Over $6d$ ticks put ones at times $2k$ and $3d+2k$ for
$`0\le k\lt N`$ and zeros elsewhere. Each pair cancels its two
changes to $b$ because the times have equal residues modulo $d$.
All the inputs have moved out by the end, the ordinary complements
rotate back and cancel, and the phase returns. The two trains do
not overlap in the window. Each has its last insertion before
the first departure to the remembered position. Thus the two
boundary bits cannot both be one. When just one is one, no
swap occurs. When both are zero, swaps can use only a moving one.

Within one train the moving ones have the same parity of index,
tracking the toggling phase. Since $d$ is odd, the extra $3d$
permits exactly one of the two trains to act. Measure ticks
locally from that train's first insertion. Before tick $d-h$
all inserted ones still in the row are strictly above $h$.
On tick $d-h+k$ the one inserted at time $2k$ has index
$h+k$. These $N$ consecutive ticks are after the last insertion
and before the first remembered one, by the two inequalities.
So at each the current offset exchanges upward by one. Thereafter
all remaining ones are below $h+N-1$. The final offset is $h+N$.

Choose $N$ to be the least of the distance to the desired larger
offset, $h+1$ and $`\lceil(d-h)/2\rceil`$. Until the target is
reached, each operation doubles $h+1$ or halves the remaining
distance to $d$ with rounding down. Each can happen only
$`O(\log(d+1))`$ times. To reach a smaller offset first go to
$d$, use the single cyclic increment of [repeated.md](repeated.md)
to get zero, and increase again. Clearing the row, preparing
the other data and prescribing a suffix still take $O(d)$
additional ticks. [collisions.py](collisions.py) also checks
every intermediate offset for 2,080 train choices, both phases,
and odd $`3\le d\le31`$.

## A stronger requirement on any saving

For $`n=\lfloor\log_2 m\rfloor`$ and any fixed positive pattern
length, a saving to $`o(\log m)`$ and unbounded span would require
at least

```math
(1-o(1))\,n/\log_2 n
```

different spans $`g\le n`$ with growing numbers of visits after
normalization by $`2^g`$ on **each** shortest ray. The visits
are on windows with every such pattern in both gaps. Within
the same stretch there are growing numbers of placements on
one control and closed word. Separately at least as many
distinct spans must admit growing sensitive placement counts.
The transfer changes span by at most $8q$ for $q$ controls.
At $`O(\log m/\log\log m)`$ requests, polynomial multiplicities
in $n$ are necessary at $`\Omega(n/\log n)`$ spans.

Thus for any fixed $K$ and $`\epsilon\gt0`$, a logarithmic lower
bound already follows if at most $`(1-\epsilon)n/\log_2 n`$
spans up to $n$ can exceed $K$ sensitive placements on any
common key, for every large $n$. The same holds using $`K2^g`$
visits on shortest prefixes instead. See [scales.md](scales.md)
for the quantitative exceptional count and the hypotheses on
the individual histories.

## Additional ways to force a logarithmic lower bound

Use [walks.md](walks.md) for the combination by projected component
and physical order. The tests can be different on different parts
of the graph. They are sufficient conditions.

| Evidence | Condition or consequence |
|---|---|
| [Two effective readers](projection.md) | Ignoring one bit, including its effect on moves, permits pumping and then erasing the projection on an interior interval of a shortest prefix. The cost of changing the ignored name is explicit. |
| [Sensitive positions](sites.md) | With $M(n)$ the maximum number of reachable middle placements where flipping that bit changes the instruction on one fixed control, order and window, unbounded span requires $`\Omega(\log m/(1+\log(1+M(2m))))`$ requests. |
| [One continuation](walks.md) | A stretched exponential loss in the shorter gap at a single reachable finite walk suffices, even on an alternative continuation taking false requests. |
| [First request](branches.md) | A saving requires linearly many distinct displacements to a prescribed reachable first-request suffix on the same two old streams, for arbitrarily large horizons. These choices can have different fresh suffixes. |
| [Repeated requests](feedback.md) | A full language of pairs with a recurring request suffices when the front gap is long. A finite writing rule with an invariant distribution can handle reuse of the newly written bits. The charges are on one continuation. |
| [Paired labels](pairs.md) | A small total probability for distinct pairs of old readings, forward or backward, suffices after splitting at zero-gain cycles. In balanced components the test reduces to a regular language. |
| [Irreversible exits](gains.md) | A downstream positive cycle component with gain rate strictly below $`\ln 2`$ suffices, with a finite certificate by common-length pairs of readings. |
| [Short routes](hubs.md) | Small total directed route lengths through selected records can bound all visits to covered records on any shortest path. Applied to the returning example this permits only $`O(d^2)`$ valid tick starts at span $2d$. |

The [simultaneous examples](saturation.md) put sensitive middle
positions, common words rich in short factors and many alternative
false requests together, already with short steering paths.
Thus even these additional features of a reachable window do
not show that a long traversal is compulsory.

## A polynomial form of the continuation test

Here is a consequence of combining the first-request and
one-continuation proofs. In the sparse-window test of
[walks.md](walks.md) one can replace stretched exponential
loss by **sufficiently high inverse polynomial loss**. More
precisely, fix the nonpositive component and order, and a
walk $`\pi`$ as there. There is a constant $K$ depending on
this choice and the machine such that it suffices to have

```math
C_\pi\le 2^{g+1}h^{-K}
```

at all large smaller gaps $h$. A superpolynomial saving at just
this walk always suffices. The exponent here need not work
uniformly for all prescribed walks.

To prove this, use the same contrary sequence of epochs of
length $T$ and median advances as in [walks.md](walks.md).
Fix a sufficiently small constant $`\delta\gt0`$, for example
$1/(100q)$ for $q$ controls. At each such start set
$`N=\lceil M\ln h\rceil`$, with $M$ to be fixed. Discard starts
having fewer than $`\delta N`$ median advances over the next
$N$ instructions. By the greedy disjoint interval argument
in [branches.md](branches.md) the total discard for this test
is at most $`\delta(T+O_A(\log T))`$ across all orders and gaps.
This argument also works with the different $M$ for finitely
many orders. Only large $h$ are at issue.

At fixed initial placement and vertex use all prefix pairs
reached in the component in at most $N$ steps as marks.
The matching proof in [branches.md](branches.md) applies
verbatim with this shorter horizon. It uses only the density
of median advances, eventual release, nonpositive extreme
gain on cycles and disjoint old prefixes. Except for a fraction
$`O(\exp(-cN))`$ of words, every retained start supplies a
matching of size at least $`\beta N`$ for a fixed $`\beta\gt0`$.
The realized path need not have been chosen from the prefixes
alone. The rule for choosing a witness at each mark does use
only the two prefixes.

The continuation from the endpoint of that witness to and
through $`\pi`$ uses at most a fixed $B$ further steps. Its hit
fraction on the next pair of blocks is at least $`2^{-2B}`$.
Use [estimate (B)](../logic-syntax-three/critical.md#b-linear-dependence-on-the-mass-of-a-forbidden-set)
with **no** deleted rows. The fraction with such a matching
and no hit is $`O(\exp(-c'N))`$. Both constants in the exponents
are independent of $M$. Choose $M$ large enough to make both
errors $`O(h^{-5})`$.

On a hit the new span at the start of $`\pi`$ is at most
$g+8q+B$ by cycle deletion before the final route. There is
no need for the two extreme advances to agree. The smaller
gap is at least $h/2$ since $`N+B\lt h/2`$ eventually.
Every hit is realizable by a fresh suffix on the original
word. Counting backwards, there are at most $`(N+B+1)^3`$
displacement triples and at most $N+B$ lost old bits. The
fraction of old words with a hit is at most

```math
(N+B+1)^3\,2^{N+2B+8q}(h/2)^{-K}.
```

Taking $`K\gt M\ln 2+7`$ makes this $`O(h^{-5})`$ too. Sum these
fractions over at most two placements per gap and order at
each span, then sum the geometric counts through the epoch
ceiling. The cost above a fixed gap threshold can be made
arbitrarily small compared with $T$. The bounded-gap, positive
and other treated cases are unchanged, giving the claimed
contradiction to the median count. This still permits full
density on every fixed walk as in [saturation.md](saturation.md).

## Attempts to make the extra placements compulsory

The [half-speed test](filter.md) authenticates a final meeting
under an initial offset bound that need not be restored.
[Testing the original extremes](capture.md) removes that premise
at a terminal request and is used for the returning tour.
An untested meeting at an early false header can leave two
readers literally coincident. [Marked-block transport](weights.md)
accounts for the resulting displacement but supplies no general
reset. [The spacing test](spacing.md) distinguishes a long
counter from a very short borrowed transcript. [The delayed
check](delay.md) compares row lengths when the new writing is
read at its actual delay. It permits a one-step decrease of an
ordered word under a run bound. The planted width-720 example
disproves preservation of that bound even with exact lengths.

The missing implication on the lower side is a way to prevent
repeated high multiplicity at the required widths on shortest
prefixes in the remaining components. On the construction side
the missing step is to force the cost while keeping the measure
of progress valid after every untrusted replay. A useful next
test is the case of an isolated request that rejects every
false reading. The [recurring-request argument](feedback.md)
cannot charge a series of those false exits.

## Verification and priority

These are candidate proofs. No full instruction table, shortest-ray
argument or asymptotic theorem is machine checked. The Lean files
below use Lean 4.19.0 and `Std`. The printed dependencies are
subsets of `propext`, `Classical.choice` and `Quot.sound`.

| Check | Coverage |
|---|---|
| [Tour.lean](Tour.lean) and [Pulse.lean](Pulse.lean) | Offset involution, legal motion, descending transpositions, the two discrepancy times, row restoration and recovery at a fixed delay. |
| [Capture.lean](Capture.lean) and [Spacing.lean](Spacing.lean) | First-header geometry, the last common header and exact start flags. |
| [Sites.lean](Sites.lean) and [Hubs.lean](Hubs.lean) | Common-word evolution through the first sensitivity, placement capacity and counting by intervals of shortest distances. |
| [Force.lean](Force.lean) | One marked word for a stable domain and arbitrarily many marked visits with intervening gaps. |
| [tour.py](tour.py), [returns.py](returns.py), [chain.py](chain.py) | One-word bit replays through $`d=12`$ for the first tour and $`d=7`$ for the returning variants. The last interrupted replay has 2,326,538 distinct records through exit dispatch. The exit sweep also checks 167,480 cases. |
| [saturation.py](saturation.py) | At $`d=241,361,481`$ checks 49, 100 and 182 placement and false-exit pairs on windows containing all length-four words in both gaps. |
| [delay.py](delay.py), [transport.py](transport.py) | 7,740 length checks and the failed invariant, plus all 65,536 deterministic one-bit rules with one memory bit and a two-bit queue example. |

A further [collision check](collisions.py) considers **each**
eligible single interruption with room for the return at $`d=3,5`$.
For $`d=5`$ the 24,575 candidates actually need 24 internal erasures,
removing 48 ticks in total. Replaying the retained letters verifies
return to the correct ordinary vertex in every case. Before erasure
there are 38,763 conflicting pairs with separated start times.
One candidate rules out at most ten others by this test, within
the bound $`d^2`$. This checks why picking arbitrary times and ignoring
collisions would be unsafe.

Run the following from the checkout root with Python assertions enabled.

```sh
set -eu
ticket=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax-occupancy
export PATH="$HOME/.elan/bin:$PATH"
for script in tour returns chain collisions saturation delay transport
do
  python3 -B "$ticket/$script.py"
done
for file in "$ticket"/*.lean
do
  (cd lean && lake env lean "../$file")
done
node graph/github_math.cjs "$ticket"/*.md
node --test graph/test_markdown_math.cjs
```

[Source comparisons and search limits](sources.md) cover the
sensing convention, synchronization, universal cycles, graph
lifts and queue enumeration. The traversal and permutation
methods have classical precedents. Independent priority remains
open. These computations and local proofs carry no independent
review status.
