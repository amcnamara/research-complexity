# When each span admits only a bounded number of placements

> The [unit theorem](unit.md) uses the single-placement estimate
> proved here, then handles unbounded placement multiplicity.

**Candidate under `syntax`.** In the [three-head model](windows.md), a
placement is the triple of named positions minus their common minimum.
Order, ties and the exact middle offset are part of it. Suppose some
constant $C$ bounds the number of different reachable placements **at
each given span**, over all words and instructions. Then for any fixed
$b$ the bound

```math
G(m)\le\lceil\log_2(m+2)\rceil+b
```

implies finite synchronization. For example the middle head may be
within a constant of the midpoint, or within a constant of any of
finitely many functions of the span, allowing arbitrary switches and
changes of order. The functions need not be computable. This proof
does not assume the two-head theorem. It uses the same adaptive counting
idea on one or two separate portions of the old word.

## A path on which the current extremes can always gain

Suppose spans are unbounded. Use the finitely branching graph of reachable
relative configurations from [windows.md](windows.md), keeping the left
marker but always choosing bits at fresh positions. First hits are still
unbounded by the marker replacement there. The graph admits replay on
any compatible prefix.

For each vertex $v$ let $P(v)$ consist of the ordered pairs of names
$`(i,j)`$ for which position $i$ minus position $j$ is unbounded above on
vertices reachable from $v$. The sets can only decrease along edges.
Call $v$ live if $P(v)$ is nonempty. Choose a reachable $`v_0`$ with
minimal nonempty set $`P_0`$ and fix an input prefix to it. All live
descendants have the very same set. All signed differences outside
$`P_0`$ are bounded above throughout the descendants, by a common constant.

There are infinitely many live descendants. Otherwise finitely many
edges from them would lead to nonlive vertices with bounded reachable
spans, contradicting liveness. The live descendants can all be reached
by live paths. Take an infinite simple path of them from $`v_0`$, for
example a branch of a finitely branching shortest-path tree. In a bounded
span there are only finitely many relative configurations. Hence the
spans on this path tend to infinity. All three heads are eventually on
bits, since a head still at zero at span $g$ gives a word of length $g$
attaining that span and contradicts the cap for large $g$. Discard a
fixed initial part, keeping the fixed prefix to the new start of length
$a$ through the maximum.

Thus at **every** remaining cut with sufficiently large span the ordered
pair of current extremes belongs to $`P_0`$. For any fixed positive $K$,
there is a continuation increasing this very signed difference by $K$.
The continuation can have arbitrary changes of order. This is stronger
than just saying that the span will increase later. The continuation
need not consist of live vertices.

## No single placement can occur at positive density on its own scale

Fix any constant $`D\ge1`$. Among the first $`\lfloor D2^g\rfloor`$
cuts of this simple path, **uniformly** over placements of span $g$,
the number with that placement is $`o(2^g)`$ as $g$ tends to infinity.
This assertion does not assume the bound $C$.

Otherwise, on an infinite sequence of spans one placement per span
occurs at least $`\eta 2^g`$ times for a fixed $`\eta\gt 0`$. Pass to a
subsequence with fixed sorted order of names, breaking ties by name.
Pass again so each adjacent gap is either constant or tends to infinity.
Group neighbors at constant gaps together. This gives either three
singletons or one fixed pair and a singleton, separated by gaps tending
to infinity. The groups are used at the chosen cuts. No condition is
imposed on order or spacing between those cuts.

Choose a positive integer $K$ so large that

```math
\lceil\log_2(D+1)\rceil+b\lt K.
```

For any fixed extra number of steps, no continuation of that length
from any of the indicated cuts can reach span $g+K$ for sufficiently
large $g$. Its prefix including all the new bits would have length at
most $`a+D2^g`$ plus that fixed number, so even adding two gives at most
$`(D+1)2^g`$. The conclusion also holds for a terminal move. We will
only need bit continuations.

Give each group a separate forward bit stream. Retain its entire interval
between the extreme members inclusive and their named offsets. Evaluate
the true control on these streams, choosing new bits freely at each
group front. It cannot inspect order or distances. Measure the change
in the signed difference of the original extreme names from the moves
of those names. Every one-tape continuation on bits projects to this
model. A group can spread out or change internal order as much as
needed in the continuation.

At the chosen cuts there are only finitely many initial records for
this relaxation, consisting of the control, the groups and their
contents and offsets. Neither distance between groups nor the bits
between them are used. For each such record admitting gain at least
$K$ for the chosen ordered pair, fix a witnessing finite path. Let
$`B\ge1`$ bound all those lengths. By liveness and minimality of $`P_0`$
every actual occurrence admits this gain. The bound may depend on the
constant gap in the subsequence.

### Return to the same placement

Take an integer $n$ large but **fixed** before taking $g$ large enough
that all intergroup gaps exceed $n+B$. At one occurrence of the chosen
placement, condition on its initial record. For each group except the
frontmost, let its stream of bits **after** its front begin with the next
$n+B$ old bits. These one or two blocks are disjoint from one another
and from all group intervals. The leading group has free fresh bits.
For counting records, a uniform choice of the unspecified old bits
therefore gives independent uniform columns, one bit per nonleading group.

Test each $`0\le p\le n`$ using just the first $p$ columns. Mark $p$ if
there is a path of at most $n$ instructions that advances **every name**
exactly $p$ times, uses those columns for new reads in the nonleading
groups and finishes with a record admitting the fixed gain. Choose one
such path deterministically from this information, including its fresh
leading bits. Each head moves only forward and so no head in this test
could have read past the specified prefixes. At the end each group has
exactly its initial geometry, translated by $p$.

From the chosen endpoint use its fixed witness for gain $K$. Its new
requirements on the nonleading groups, padded arbitrarily to $B$ columns,
give a forbidden block immediately after column $p$. If it matched,
supply the chosen fresh bits beyond the leading position and realize
both paths on one word. Each group stays short of the next group's
original rear for the entire $n+B$ instructions, and consistency inside
a group was enforced on its own stream. The resulting signed difference
is at least $g+K$, impossible by the cap. Crucially, we need not realize
a gain using independent streams inside a pair separated by a fixed
distance.

Every actual return to this placement within $n$ instructions supplies
a mark. The common translation $p$ follows from equality of **named**
offsets at the two cuts, with no restriction on interleaved moves. For
each $p$ there are at most $q$ such cuts, since all positions on this
word and the read interval are then fixed and the path is simple.

### Count and contradiction

Divide the first $`\lfloor D2^g\rfloor`$ cuts into successive blocks of
$n$ cuts, including a possibly shorter last one. For
$`r=\lfloor \eta n/(4D)\rfloor`$, at most $r$ occurrences per block lack
$r$ later occurrences in that block. Thus at least $`\eta 2^g/2`$ of
the chosen occurrences have at least $r/q$ marks, for sufficiently
large $g$. Some residue class modulo $B$ has at least
$`R=\lfloor r/(qB)\rfloor`$ marks.

Write $u$ for the number of nonleading groups. For one fixed class the
disjoint $B$-column blocks have $`2^{uB}`$ possibilities each. After
exposing the prefix, a marked block has at most $`2^{uB}-1`$ surviving
possibilities. Induction on the number of remaining blocks, decreasing
the quota only at marks, bounds the surviving fraction with at least
$R$ marks in this class by $`(1-2^{-uB})^R`$. See the integer tree bound
[`LagBlocks.avoiding`](../logic-syntax/Avoid.lean) in the earlier ticket
at `67d8475a9213b4ebd6daa32dff8320f42f3defee`. The same estimate holds
for every initial record. Taking the union over classes, the number of
possible relative configurations of this placement with so many marks
is at most

```math
q\,2^{g+1} B(1-2^{-uB})^R .
```

Choose $n$ large enough to make this strictly less than $`\eta 2^g/2`$.
Simplicity gives the contradiction. All randomness here counts possible
windows. There is no assumption on the distribution of the actual run.

## Bounded multiplicity now suffices

Consider the first $`2^d`$ cuts. The bound on the length of each prefix
and the cap put all spans at most $d+b+1$ for large $d$. With at most
$C$ placements per span and distinct relative configurations, fewer than
$`2qC2^{d-J}`$ of these cuts can have span below $d-J$. Fix $J$ large
enough to make this less than half the cuts. At each of the remaining
finitely many levels relative to $d$, use the density bound with
$`D=2^J`$. The total over those levels and at most $C$ placements per
level is $`o(2^d)`$, a contradiction.

The argument through this point works for any **fixed** number of
heads with bounded placement multiplicity, by grouping maximal strings
of neighbors whose gaps are constant along the subsequence. The number
of old streams in a column is then one less than the number of groups.
The three-head question without that hypothesis still allows order $g$
placements per level. A bound per placement cannot simply be summed
over them, and unequal translations of the middle and rear heads give
different prefixes to expose.
