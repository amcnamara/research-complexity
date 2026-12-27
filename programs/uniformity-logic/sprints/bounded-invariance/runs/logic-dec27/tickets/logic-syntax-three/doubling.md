# Repeating a gain with two independent old streams

This argument concerns a finite strongly connected graph $F$ with an
integer weight on each edge. Each edge consumes zero or one new letter
from each of two independent infinite fair bit streams. For each
consumption the edge specifies the required letter. Paths may be chosen
after seeing both streams. In the three-head application the leading
head's new bits are **free choices**, incorporated in the edges, and
the weight is its advance minus the rear head's advance.

For a vertex $s$ let $`H_s`$ be the supremum of the weights of finite
paths from $s$ compatible with the streams, allowing the empty path.
Say the tail is exponential if for some positive $`C,\lambda`$,

```math
\Pr(H_s\ge j)\le C e^{-\lambda j}\quad(j\ge1).
```

**Dichotomy.** Either every vertex has an exponential upper tail, or
for every $`\epsilon\gt0`$ there is a constant $`B_\epsilon`$ so that
from **each** vertex, for all sufficiently large $j$, the probability
of a compatible path gaining at least $j$ in at most $`B_\epsilon j`$
steps is at least $`e^{-\epsilon j}`$.

The point is the linear time limit in the second case. A path to
a large weight might at first have only a very long known witness.
We do not assume that the first suitable endpoint can be selected
without looking at the unread bits.

## Two prefix lengths

For a finite event $E$ on the product of two finite bit strings, write
$`p=\Pr(E)`$ and $`M_{ij}`$ for its conditional probability given prefixes
of lengths $`i,j`$. For $`a\gt0`$ and $`p\gt0`$,

```math
\Pr\bigl(\max_{i,j}M_{ij}\ge a\bigr)
\le p(1+\ln(1/p))/a. \qquad (1)
```

To prove this, let $Z$ be the maximum conditional probability over
prefixes of the second string with the whole first string fixed.
For $`u\gt0`$ the probability of $`Z\ge u`$ is at most $p/u$ by summing over
the disjoint first crossing prefixes for each first string and then
averaging. Integrating the minimum of this bound and one from zero to
one gives $`\mathbb E Z\le p(1+\ln(1/p))`$. Now fix the whole second
string and average $Z$ over completions of the first given its first
$i$ letters. This dominates every $`M_{ij}`$, since one of the choices
inside the maximum used the specified $j$, and the two streams are
independent. Apply the first crossing bound again at threshold $a$ to
these averages and integrate over the second string. This proves (1)
directly, also showing the zero-probability case is trivial.

## Dyadic repetition

At a fixed vertex consider a return to itself in at most $N$ steps
with gain at least $`J\ge 1`$. Let its probability be $`p_0\gt0`$. Define
$`p_i`$ using the same event with both bounds multiplied by $`2^i`$.
On the event at scale $i$ there is a pair of prefix lengths certifying
the return. Given these prefixes, the event at scale $i+1$ has
conditional probability at least $`p_i`$, by appending a fresh copy of
the experiment to the certified path. This statement holds separately
at each certifying prefix, without conditioning on how it was found.
All events use finite strings of length at most $`2^{i+1}N`$ per side.
Thus (1) gives

```math
p_i^2\le p_{i+1}(1+\ln(1/p_{i+1})).
```

In particular positivity propagates. Write $`s_i=-\ln p_i`$. Then
$`s_{i+1}\le 2s_i+\ln(1+s_{i+1})`$. Using
$`\ln(1+x)\le 1+x/2`$ first gives $`s_{i+1}\le4s_i+2`$, hence
$`1+s_i\le4^i(1+s_0)`$. Substituting back gives

```math
\frac{s_{i+1}}{2^{i+1}}
\le \frac{s_i}{2^i}+
\frac{\ln(1+s_0)+(i+1)\ln4}{2^{i+1}}.
```

Summation yields $`s_i\le 5(1+s_0)2^i`$. Repeating at successive doublings
keeps the loss per copy bounded even when the possible endpoint
positions are numerous.

## Producing the initial return

Suppose the exponential bound fails at one vertex $s$. There are
arbitrarily large $L$ with $`-\ln\Pr(H_s\ge L)=o(L)`$ along a subsequence.
Restrict to a finite horizon $N'$ retaining at least half this probability
by monotone convergence of the finite events. Among the finitely many
possible terminal vertices, choose one $t$ for which gain at least $L$
within the horizon retains at least a $`1/|F|`$ fraction, writing $`|F|`$
for the vertex count.

From $t$ fix a path back to $s$, of uniformly bounded length and
weight loss at most a fixed $`C_0`$. At every prefix pair certifying the
outbound event, the probability of a return to $s$ with weight at least
$`J=L-C_0`$ within $`N=N'+O_F(1)`$ steps is at least a fixed $`a\gt0`$,
by supplying the required bits. Apply (1) once more. If $u$ denotes
the probability retained for the outbound event, then the return
probability $`p_0`$ satisfies $`au\le p_0(1+\ln(1/p_0))`$, giving
$`-\ln p_0\le 2(1-\ln(au))=o(J)`$. This avoids assuming fresh independent
bits at an endpoint selected using the future.

Choose one such $J$ with $`(1+s_0)/J`$ as small as desired. For a target
$`j\ge J`$ take the least $i$ with $`2^i J\ge j`$. The doubled path uses
at most $2Nj/J$ steps, and its probability is at least
$`\exp(-10(1+s_0)j/J)`$. From any other vertex first use a fixed path
to $s$, which has a constant probability and bounded loss. Increase
the target by the loss and start with a strict margin in the desired
exponent. There are finitely many starting vertices. This proves the
dichotomy.

## One way to rule out an exponential tail

Suppose that with positive probability from a given vertex there is a
compatible path visiting infinitely many cuts with cumulative weight
at least a fixed $-C$, with both stream indices tending to infinity
along these cuts. Then the supremum is infinite with positive probability
if $F$ has a positive cycle.

Indeed, mark any prefix pair from which the indicated **past** weight
at least $-C$ is attainable from the start, choosing a single such
endpoint using just the prefixes. More precisely, the path must have
consumed exactly these two prefixes. For a fixed target $J$ prescribe
a bounded extension attaining a further $J+C$ at that endpoint, possible
by strong connectivity and the positive cycle. Pad its two required
prefixes to a common length $B$. The indicated infinite path supplies
arbitrarily large matchings of marks by choosing successively larger
indices on both sides. On $`H_s\lt J`$ all prescribed pairs are avoided.
Apply [the finite matching bound](matching.md) to increasing squares
of prefixes, first for a fixed required matching size, then send the
size to infinity. The event of arbitrarily large matchings and avoidance
has probability zero. Intersecting over integer $J$ gives the assertion.

This last sufficient hypothesis concerns paths on **independent random
streams**. A live path on one special tape does not automatically give
the required positive probability.
