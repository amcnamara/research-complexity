# The next request needs many possible trigger positions

Here is another logarithmic lower bound. It concerns ambiguity
of a request on the **same two old streams**. Even a sublinear
bound on the number of possible middle displacements at the
next request suffices. There is no hypothesis about omitted
factors or the number of instruction paths to one displacement.

Use the graphs, order $`U,V,W`$ and all-input unit model of
[walks.md](walks.md). Label each edge by the new bits consumed
by $`U,V`$ when they move, with empty labels on stays. The new
bit at $W$ is free on an advance. For a vertex of a component
$F$ in the smaller graph, consider paths of at most $N$
instructions from it up to the **first designated state**,
with no earlier designated state. Include the edge entering that
state. A label on a tape must read a prefix of the corresponding
given stream. The streams may be given as two words of length
$N$. One need never read the equality at the terminal vertex
to define this family.

A fixed finite suffix $`\pi`$ ending at such a first request
may be required. It must be reachable from $F$ without an
earlier request. Even the single terminal vertex is a possible
suffix. Define $`A_\pi(N)`$ as the maximum over starting vertices
in $F$ and the two old streams of the number of **different
advances of $V$** on such paths ending in $`\pi`$. One may
also use the unrestricted count over all terminal requests.
Counting only control states or bits returned by the request
would be different.

**Claim.** Condition 2 of [walks.md](walks.md) can be replaced
for any component and order by

```math
A_\pi(N)=o(N)\qquad\text{for some such }\pi . \qquad (1)
```

As there, if all cases are covered then unbounded span requires
$`\Omega_A(\log m)`$ worst-case requests at every sufficiently
large length. Components from which no first request is reachable
can simply be omitted in this argument.

In particular, under a saving to $`o(\log m)`$ and unbounded span,
for some nonpositive order and component one can fix **any**
reachable suffix as above and find arbitrarily large $N$ with
at least $`\gamma_\pi N`$ distinct displacements. These alternatives
can all be taken from a **single reachable old window** with the
same three positions. Each choice can use a different fresh
suffix. The original path can continue in the component for at
least $N$ steps without requesting anything. In these alternatives
all positions are still separated at the request. This is a
lower bound on the possible choices of the timing of the next
request. Only one request is charged on each such branch up to
and including its terminal test.

## Use an infinite shortest path

Use [the shortest ray](projection.md#why-use-shortest-prefixes)
when span is unbounded. On it there are infinitely many
designated instructions. Otherwise multiplying the original
[stretch bound](../logic-syntax-probes/stretch.md) over a bounded
number of stretches would bound the length of every prefix.
Thus an actual later first request is always graph reachable.

Suppose the ratio $e/(s+1)$ is unbounded on stretches of this
ray. Take a contrary sequence and use the epoch $`[T,2T)`$,
span bound $D$, and median count of [walks.md](walks.md).
Retain the estimates there for all orders already handled.
For an order needing (1), every cycle of $F$ has nonpositive
weight for $W-U$. Fix from each vertex a path to the next
request with the prescribed suffix, first moving inside $F$
as needed. Let $`B\ge1`$ be a common constant length bound.

## Many distinct prefix pairs

At a counted median advance of smaller gap $h$ put
$`n=\lfloor h/4\rfloor`$. Take $h$ large enough that $`n+B\lt h`$.
In the next $n$ instructions both orders and component are fixed.
Indeed $`h\le D`$ and the stretch lasts through $4T$. Fix a small
$`\delta\gt0`$. Discard starts with fewer than $`\delta n`$
median advances in their next $n$ instructions, including the
starting instruction. This costs at most $`\delta(T+D)`$ starts
**over all scales together**. Greedily take the earliest such
start and cover it and all starts in its length-$n$ interval,
then repeat at the earliest uncovered start. The intervals
used for the cover are disjoint and lie inside the epoch extended
by at most $D$. One can perform the discard for all orders at
once, using the median without regard to its name.

Count relative to a fixed vertex and a fixed placement of a
remaining start. Expose the following $n+B$ bits after each of
$`U,V`$ as independent fair strings. These are disjoint pieces
of the original closed window. At a cell $`(x,y)`$ with
$`0\le x,y\le n`$ mark if some walk inside $F$ of at most $n$
instructions reads **exactly** these two prefix lengths.
Choose one such walk by the two prefixes only, allowing the
leader any fresh bits. No constraint is imposed on how far
the leader has moved. Declare a hit if the next $B$-blocks
on the two streams permit the fixed route to the request
from that endpoint. At least a fraction $`2^{-2B}`$ of the pairs
hit, and the rule is determined by the two prefixes.

The actual median advances give distinct $y$, since $V$ is
the median throughout this short interval. We claim that
except on an exponentially small fraction of old words there
is a matching of size at least $`\beta n`$ for a constant
$`\beta\gt0`$. Here a matching requires distinct $x$ as well
as distinct $y$.

To prove this, group the actual advances by $x$. Within
each group, $U$ stays in place between the first and last
starts. Hence $W$ advances at most $8q$ in between, by cycle
deletion in $F$. Split the group further by the position of
$W$. In each resulting part all except possibly the last
median advance are solo advances with fixed extreme symbols,
and the middle indices are consecutive. Eventual release is
certain along this path, since all heads subsequently move.

With both extreme symbols fixed there are at most $2q$
control and middle-bit pairs. Starting at any pair from
which a release is possible, at most $2q+1$ prescribed new
middle bits suffice to force a release, **if only the middle
head moves until release**. A release means a move by either
extreme or departure from $F$. This uses a shortest path to
the first release and determinism before that point. If a
group ends exactly on the last prescribed bit of a forcing
word one can allow one fewer complete group in the bound.
After a union over the finitely many initial symbols and
controls, for all sufficiently large $K$ the probability that
a given block of $K$ fresh middle bits permits $K$ solo advances
with release still possible is at most $`\exp(-c K)`$, for some
$`c\gt0`$. This is a property of those $K$ bits alone, allowing
any initial pair. It thus multiplies for disjoint prescribed
blocks.

Partition the $n$ middle indices into successive fixed blocks
of length $K$, ignoring a final fragment. A consecutive part
of $a$ advances with both extreme positions fixed covers
at least $(a-2K-1)/K$ complete blocks of solo advances, by
discarding its possible last step and the two end fragments.
If there are fewer than $`\beta n`$ distinct $x$, the number
of such parts is at most $`(8q+1)\beta n`$. First choose $K$
large, then $`\beta`$ so small that
$`(2K+1)(8q+1)\beta\lt\delta/2`$. At least $`\delta n/(2K)`$
complete blocks would then satisfy the rare property.
The union bound

```math
2^{n/K}\exp(-c\delta n/2)
```

is exponentially small for $K$ sufficiently large. Otherwise
choose one mark for every distinct $x$ to obtain the matching.
The proof works for every possible actual path from that word.
It did not assume that its decisions depend only on the past
of the two strings.

## Force linearly many different terminal positions

Apply [the two-stream matching bound](../logic-syntax-three/critical.md#b-linear-dependence-on-the-mass-of-a-forbidden-set)
at `d68e9910d951af4f923ad27930edfe81718a9a8e`, deleting marks
in any **fixed** set $Y$ of at most $`\epsilon n`$ middle indices.
For $`\epsilon\lt\beta/2`$ a matching of size $`\beta n`$ leaves
one of size at least $`\beta n/2`$. The no-hit probability together
with this remaining matching is at most $`\exp(-c' n)`$ for
large $n$, uniformly in $Y$, since $B$ and the forbidden
fraction are constants. Take $`\epsilon`$ still smaller so the
number of such sets is at most $`\exp(c'n/2)`$. For instance,
for $`0\lt t\lt1`$ their count is at most
$`t^{-\epsilon n}(1+t)^{n+1}`$ by the binomial expansion. Choose
$t$ first and then $`\epsilon`$.

Thus, except on an exponentially small fraction of old words,
hits occur in more than $`\epsilon n`$ different rows $y$.
The corresponding terminal middle displacements belong to
$`[y,y+B]`$, so there are at least $`\epsilon n/(B+1)`$ distinct
ones. Each uses at most $`N=n+B`$ instructions from the same
start, within both old gaps. All choices of new leader bits are
realizable on this one old window. Every designated test there
would return false. Two different terminal displacements cannot
be realized with the same fresh suffix by determinism.

Under (1) these starts are impossible for large $h$ except for
the exponentially rare words. For a fixed span and smaller gap
in this order there are at most two placements. Sum the rare
fractions over all spans up to $D$ and all $h$ above a fixed
threshold. Since $`2^D=O_A(T)`$ the fraction of epoch starts
can be made arbitrarily small by increasing that threshold.
The greedy discard costs at most $`\delta(T+D)`$ for arbitrarily
small fixed $`\delta`$. This gives the contradiction in
[walks.md](walks.md) and proves the claim. Conversely a
counterexample to the logarithmic bound on the ray would have
a fixed order accounting for a positive fraction along a
subsequence. For each chosen suffix the same estimates then
give actual windows with the asserted linear branching at
arbitrarily large gaps.

## A finite sufficient test

Fix $`k\ge1`$. At each vertex in $F$, compare all paths of
length $k$ staying in $F$ with all paths of length $k$ that have
not previously requested, or shorter paths stopped at the
first requesting vertex. Require that whenever their two old
labels are prefix-compatible on each tape, their first edges
are the same. This is a finite check. It can be weaker to
look further ahead, since an apparent choice may immediately
die on one branch.

The test suffices in place of (1) by using the same argument
on the ray. In fact no hit is possible. The actual path stays
inside $F$ for at least $`N+k`$ further steps and advances each
old reader by at least $N$ before leaving $F$ for large $T$.
For the latter assertion use simplicity on $`[2T,3T)`$ and the
$`O_A(d)`$ span bound, as $`N=O(d)`$. Extend this long actual
projected path to an infinite one inside $F$ by strong
connectivity. It still agrees with both old labels of any
hit. At the first divergence with the finite path reaching
the request, the two tests of length $k$, truncating at the request
if needed, would disagree on the first edge. The initial symbols
and moves at divergence agree, and both old readings agree, so
only a choice of a **different fresh leader bit** can cause
this divergence. If a projected path has parallel identical
edges, identify them in advance.

This is an obstruction to implementing the counter by a
uniquely determined continuing writer. It does not exclude an
optional proposed exit chosen by the next input bit. In
particular there may be many possible early requests, all
but one leading immediately to rejection. The model charges
the requests actually made on each input.
