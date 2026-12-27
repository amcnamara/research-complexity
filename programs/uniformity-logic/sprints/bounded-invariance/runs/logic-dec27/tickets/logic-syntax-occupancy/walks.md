# A test on one finite continuation

There is a stronger way to use missing patterns. They can be
required only at a **single prescribed finite walk** for each
relevant component and order. The walk may even leave the component
and make requests. More generally it suffices that the reachable
windows there have a stretched exponential loss in the shorter
gap. There is no restriction on the other reachable windows.

This is a candidate strengthening of
[the placement bound](../logic-syntax-probes/occupancy.md) at
`4138697421cef8ecc47f9fc40b47a1170d1c0caf`. We use the model and
scale argument of [stretch.md](../logic-syntax-probes/stretch.md)
at that revision, including the all-input cap with any fixed
additive allowance $b$.

## Which walks matter?

On bits form the independent graph of the control and three
current symbols. Advancing heads independently choose their
next bits, and stationary heads keep their symbols. In the
**larger graph** use the false answer at every designated
instruction. In the **smaller graph** remove the designated
states altogether. The larger graph describes legitimate
choices only while positions are separated and new readings
are consistent with old bits. No assertion about an arbitrary
long path in that graph is needed.

For each strongly connected component $F$ of the smaller graph
and each order $`U,V,W`$ from back to front, let $`F^+`$ be the
containing component in the larger graph. Weight an edge by the
advance of $W$ minus that of $U$. Fix a finite walk $`\pi`$ of
the larger graph reachable from $F$. A single vertex is allowed.
At a placement in this order of span $g$ and smaller gap $h$,
let $`C_\pi`$ count the distinct closed words at the **start** of
$`\pi`$ on actual initial bit paths following $`\pi`$ from there.
Count only this one named placement and allow any input length.
The histories need not be shortest. All requests on these
paths, whether false or true, are charged.

Call the count sparse if for some $`c,\alpha\gt0`$, uniformly at
all sufficiently large $h$,

```math
C_\pi\le 2^{g+1}\exp(-c h^\alpha). \qquad (1)
```

For example it suffices that one adjacent interval there miss
one binary factor of a prescribed fixed length $k$. Splitting
the interval into disjoint length-$k$ blocks and summing over
both sides and the possible factors gives a fraction at most

```math
2^{k+1}(1-2^{-k})^{\lfloor h/k\rfloor}.
```

**Claim.** Unbounded span requires worst-case
$`\Omega_A(\log m)`$ requests at every sufficiently large length
if, for every $F$ and order, at least one of the following holds.

1. There is a positive cycle in $`F^+`$ for the specified weight.
2. There is a finite reachable walk $`\pi`$ with (1).
3. One common name is ignored throughout $F$ in the sense of
   [projection.md](projection.md), or the sensitive middle
   placement count of [sites.md](sites.md) for this order at
   states in $F$ is uniformly bounded.

The choices may differ across components and orders. In
particular for condition 2 **one** vertex with a local omission
anywhere downstream suffices. It need not occur on the long
path being bounded.

## Reduce to a single epoch

Take shortest prefixes and stretches $`[s,e)`$ as in
[projection.md](projection.md). It suffices to prove
$`e\le C_A(s+1)`$. Otherwise take a sequence with diverging ratio
and fixed $F$. Use the lower scale endpoint
$`\lceil\log_2(s+1)\rceil`$ and upper endpoint
$`\lfloor\log_2 e\rfloor-2`$. In the upper half choose an integer
$d$ at diverging distance from all six signed maxima on the
stretch, as in the parent. Put $`T=2^d`$. Then

```math
d\longrightarrow\infty,\qquad s+1=o(T),\qquad
4T\le e,\qquad D=d+b+2 .
```

By filling only to the requisite position, cuts in $`[T,2T)`$
and bit continuations from them of up to $D$ instructions have
span at most $D$ for large $d$. The epoch contains at least
$T/(4q)$ median advances, with $q$ the number of control states.
All three heads subsequently advance before $3T$. The proofs
use simplicity to force motion every $q$ steps and the span
bound to compare the median with a third of the sum of positions.
The [bounded-gap test](../logic-syntax-probes/stretch.md#bounded-gaps-including-actual-coincidences)
also gives $o(T)$ cuts with smaller gap below any fixed threshold.
It uses the distance from the six maxima, and the gain there is
still witnessed inside the smaller component $F$.

For condition 1, the
[separated positive-component test](../logic-syntax-probes/stretch.md#separated-median-advances-in-a-positive-component)
applies with $`F^+`$ as the graph for the rate and gain
witnesses. The actual later equal-span cuts are still in $F$.
Every replacement in that test has length at most a quarter
of the smaller-gap scale plus a logarithmic term. Hence the
three positions stay distinct, all designated answers agree
with the graph, and the two old prefixes and the fresh leader
are disjoint throughout. Any additional requests on a
replacement cannot invalidate the span bound. The same
summable upper bounds on the fraction of median advances
follow, including when the positive cycle uses a request.

For all remaining orders no positive cycle occurs even in $F$.
Thus every counted span is at most
$`G_0=\lceil\log_2(s+2)\rceil+b+8q`$. For condition 3 the
ignored-name argument gives $`O_A(s+1)`$ counted cuts of this
order. The sensitive-site argument gives at most

```math
O_A\left((s+1)(1+\log_2((e+1)/(s+1)))\right)
```

by (4) of [sites.md](sites.md) for this order alone. This is
$o(T)$, since choosing in the upper half gives
$`T/(s+1)\ge c_0\sqrt{e/(s+1)}`$ for an absolute $`c_0\gt0`$.
No global conclusion from [sites.md](sites.md) is being assumed.

## Forcing the prescribed walk

It remains to treat condition 2 for a nonpositive order. Fix
its walk and for every vertex of $F$ prescribe a route to the
start of $`\pi`$, followed by $`\pi`$. The connecting part can
first travel inside $F$ by strong connectivity. A constant
$`B\ge1`$ bounds the total lengths. When old readings on $`U,V`$
are supplied by independent fair streams, the next pair of
$B$-bit blocks permits the prescribed continuation on at least
a fraction $`p=2^{-2B}`$ of its choices. Bits at $W$ can be
chosen freely. This is only a count of old words.

For dyadic $H$ count median advances of this order at smaller
gap $`h\in[H,2H)`$. We consider only sufficiently large $H$.
Fix $`0\lt\eta\lt\min(\alpha,1)`$ and put

```math
n=\lfloor H^\eta\rfloor,\qquad J=\lceil4\log_2 H\rceil .
```

Then $`n+B\lt H/2`$. Spans below $D-J$ cost
$`O_A(H2^{D-J})=O_A(T H^{-3})`$ records by simplicity.
Partition the epoch into blocks of $n$ instructions. In each
block at each remaining span discard the last $`\lceil\sqrt n\rceil`$
counted starts or all if fewer. This costs
$`O_A(T\log H/\sqrt n)`$. Both costs are summable as fractions
of $T$ on dyadic scales.

Fix the initial vertex and placement of a remaining start.
The first $n+B$ bits following each of $`U,V`$ form disjoint old
portions of the closed word. At prefix lengths $`x,y\le n`$
mark a cell if a path of at most $n$ steps inside $F$ can
advance the three names by $`(x,y,x)`$, reading just those
prefixes and using free bits for $W$. Choose such a path by
the two prefixes alone. Declare a hit when the two subsequent
$B$-bit blocks permit the prescribed route from its endpoint,
including the fixed walk. Any hit is replayable on the same
old window by choosing the fresh suffix accordingly. All
designated tests on the route are false and no order can
change in the allotted time.

**Few words avoid every hit.** The actual later median
advances in the block give at least $`\lceil\sqrt n\rceil`$
marks with distinct $y$. Equal $x$ forces both extremes to
stay fixed between the two corresponding cuts. Outside an
$`O_A(H^{-5})`$ fraction of old words there are at most
$`O_A(\log H)`$ such marks per $x$. To see this, freeze the
two extreme symbols. The control and middle bit form at most
$2q$ states. Whenever a release by either extreme moving or
the path leaving $F$ is possible, a prescribed sequence of
at most $2q+1$ fresh middle bits forces one. An unreleasable
state cannot occur here since the actual extremes later move.
Thus each further group of $2q+1$ solo advances with release
still possible costs a factor at most $`1-2^{-(2q+1)}`$.
Sum over initial states and the at most $n+1$ starting middle
indices. A sufficiently large multiple of $`\log H`$ advances
has the asserted exceptional fraction.

There is therefore a marked matching of size at least
$`c_1\sqrt n/\log H`$ outside that exception, for fixed
$`c_1\gt0`$. Apply
[estimate (B)](../logic-syntax-three/critical.md#b-linear-dependence-on-the-mass-of-a-forbidden-set)
at `d68e9910d951af4f923ad27930edfe81718a9a8e`. With $`p,B`$
fixed the no-hit fraction for this matching size is at most
$`O_A(\exp(-c_2\sqrt n/\log H))=O_A(H^{-5})`$.
The argument allows the retained starts and the matching to
depend on the entire word.

**Few words admit a hit.** At the start of the prescribed walk
the placement is still in this order, at smaller gap at least
$H/2$. Its span differs from $g$ by at most $B$, because
the marked path advanced both extremes equally. The prefix
history and the chosen continuation show that the resulting
window counts in (1). At most $n+B$ old bits on the left have
been lost. Given the new window and the number of lost bits,
choose those bits and truncate the concatenation at length
$g+1$ to recover the old word. There are at most $`(n+B+1)^3`$
choices of the three displacements. Hence for this original
placement the hit fraction is at most

```math
(n+B+1)^3 2^{n+2B}\exp(-c(H/2)^\alpha)=O_A(H^{-5}).
```

This step uses the reachable word count after changing the
fresh input. An arbitrary projected walk on unrelated streams
would not be enough.

There are $O(H)$ placements in this order per span. Summing
both fractions over placements, initial vertices and the
geometric series of closed words gives $`O_A(T H^{-4})`$ more
starts. The dyadic tails of all the estimates can be made
smaller than $T/(8q)$ in total over the six orders. The
bounded-gap and condition 3 estimates cost $o(T)$. This
contradicts the median count and proves the uniform stretch
bound. Multiplication on shortest prefixes as in
[projection.md](projection.md) gives the claim.

## Implication for attempted savings

For $`o(\log m)`$ requests and unbounded span there must be an
order and component where the larger component has no positive
cycle, arbitrarily many sensitive middle positions can occur
on one common window, and **every** fixed walk reachable in the
larger graph fails (1). Thus at arbitrarily large smaller gaps
each such walk can really be read with both adjacent intervals
containing every fixed short word. This is a necessary condition
on alternative continuations, stronger than exhibiting one
high-occupancy path. It still allows full-alphabet operations
on all three heads.
