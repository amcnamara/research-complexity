# Repeated requests on one continuation

A choice among many possible *first* requests need not be costly.
Here is a condition under which an entire sequence of requests
can be made on **one** word. It gives a further sufficient condition
for the logarithmic lower bound. The finite graph used for the
test can be **downstream**, even after an irreversible exit from
the long stretch. We give two tests. The first uses only languages
of pairs. The second handles the extra dependency when the middle
reader sees the new output early.

## Two kinds of placement

Use the [all-input model](../logic-syntax-probes/stretch.md) at
`4138697421cef8ecc47f9fc40b47a1170d1c0caf` and the graphs and
orders of [walks.md](walks.md). Write the gaps and their sum as

```math
i=V-U,\qquad j=W-V,\qquad h=\min(i,j),\qquad g=i+j .
```

Names in position formulas denote positions. For a component $F$
of the smaller graph, work at one nonpositive order. One can split
its remaining count according to $`j\ge i`$ or $`j\lt i`$ and use
different tests on the two parts. For each part the following is
sufficient.

* **Long gap in front**, $`j\ge i`$. Use the language test below or
  the finite rule test without its product condition.
* **Short gap in front**, $`j\lt i`$. Use the finite rule test with
  its product condition.

Either part can also use an applicable earlier bound. If all
components and orders are covered, unbounded span implies
$`\Omega_A(\log m)`$ worst-case requests for every sufficiently
large $m$. A finite rule passing the product test works for
**both** parts. No missing-factor condition is imposed.

All tests use the larger graph where every request returns false.
A macro step is a fixed finite path in that graph. Use a finite
list of them with a common bound on instruction length. Mark a
step if a designated instruction is **executed** in it. The two
labels are the new bits read at $`U,V`$ respectively, always $b$
bits apiece for the same fixed $`b\ge1`$. At a sufficiently separated
cut the old bits fix these labels. A path also specifies the
leader's new bits, to be supplied on that continuation.

## A full language of pairs when $`j\ge i`$

Use a strongly connected finite graph $C$ of macro steps reachable
from $F$ in the larger graph. At least one step must be marked.
No equal advance condition is needed on $W$. Require the language
of macro labels, with any initial and final vertex, to contain
**every word** over the alphabet of pairs of $b$-bit strings.
This can be checked by the finite subset construction.

For a label word $v$ let $D(v)$ be the set of its possible starting
vertices. Take $w$ with minimum cardinality of $D(w)$ and write
$`D=D(w)`$. This set is nonempty. One may extend $w$ to positive
length by inclusion and minimality. For every $z$,

```math
D(wz)=D,\qquad
\text{from each }p\in D\text{ one can read }wz
\text{ and end in }D . \qquad (1)
```

For the second assertion apply the first to $wzw$ and cut before
the last $w$.

There is a fixed word $f$ starting with $w$ that can be read
**from every member of $D$ back to $D$ with a marked step**.
For one vertex read $w$ and follow a route through a mark to
some vertex of $D$ by strong connectivity. For each other vertex
in turn take its current endpoint in $D$ on the word so far,
and append such a word for this endpoint. The old marked paths
extend into $D$ by (1), and (1) also provides endpoints in $D$
for all the unprocessed starting vertices. This finite induction
gives $f$. It selects paths with the desired marks, without
requiring every path on $f$ to use a mark.

Fix $`p\in D`$ and a particular realization of $w$ from $p$.
Use that finite walk as $`\pi`$ in [walks.md](walks.md). Its start
is reachable from $F$. On an old window permitting this walk,
start anew at $p$ with the same old labels beginning with $w$.
One can choose new leader bits from this point on. After the
initial $w$ look in disjoint slots for copies of $fw$. Take
one marked path per successful slot. To get to the first $f$ use
(1) with the initial $w$ and the intervening string. After each
$f$ there is another $w$ for the same purpose, including the
arbitrary tail. This produces one path carrying **all** those
charges.

Use only $`L=\lfloor g/(4b)\rfloor`$ macro steps. For large $h$
the order cannot change. The rear two readings advance equally
at step boundaries, with at most $b$ variation within a step.
The middle reader cannot cover even half its gap to the old
leader. Thus both strings are in the original closed word,
even if they overlap each other. The choices of leader bits
are all fresh. If $W$ stays, the graph already preserves its
symbol. This proves realizability by one input.

Except on a fraction $`O(\exp(-c g))`$ of old words, linearly
many of the slots match. To see this let $`\ell=b|fw|`$ in bits.
Each slot uses two disjoint intervals of length $`\ell`$ since
$h$ is large. On each stream separately the intervals of all
slots are disjoint. One of them can meet at most two of the
other stream's intervals. Hence the conflict graph on slots
has degree at most four. Keep a fixed disjoint subcollection
of at least one fifth by greedy selection. Under uniform old
word counting, the indicators in that subcollection are
independent with common mean $`2^{-2\ell}`$. The chance that
their sum is below half its mean is exponentially small.
For example apply Markov to two to the power minus the sum,
using $`(1-x/2)2^{x/2}\lt1`$ for success probability $`x\gt0`$.
We count exceptional words without conditioning on reachability
or on availability of $`\pi`$.

## A finite rule for feeding bits back to the middle reader

For this test each macro step advances $W$ by exactly $b$ too.
Use a finite memory set with a specified initial memory $`z_0`$.
A rule takes the memory and the two new $b$-bit strings $`X,Y`$
as arguments. It produces a new memory and $b$ new leader bits
$Z$. It may use an independent draw from a finite distribution
at each step. The draws are only a device for counting and
selecting a fresh input. The machine itself remains deterministic.

Use a starting vertex $p$ of the larger graph reachable from $F$,
taking $`\pi`$ to be this vertex. On every reachable combination
of the graph vertex and memory impose the following.

1. Every pair $`X,Y`$ and supported draw can be used. With the
   prescribed $Z$ there is a listed macro step with these
   three new bit strings. Use a fixed choice if needed.
2. From each such combination there is some finite sequence of
   pairs and supported draws executing a marked step.

These are finite conditions. The memory update and choice of
$Z$ must use only the rule's arguments. If the graph vertex is
needed in the rule it must be tracked in the memory.

The **product condition** is that for some distribution $`\mu`$
on memory with $`\mu(z_0)\gt0`$, independent memory of law $`\mu`$
and independent uniform $`X,Y`$ give independent new memory of
law $`\mu`$ and uniform $Z$. This is a finite linear feasibility
test for a specified rule with rational probabilities. For
example a memoryless deterministic rule passes if the number
of pairs giving each $Z$ is the same. Copying either stream
or taking the bitwise exclusive or have this property.
The two graph conditions are still necessary for this test.

Again use $`L=\lfloor g/(4b)\rfloor`$ steps. For $`j\ge i`$ all
required old letters are in the window. For $`j\lt i`$ the
$U$ letters come from its first gap, but the letters at $V$
can now read the fresh stream. There are no collisions for
large $h$. The following proof gives constants $`\rho,c\gt0`$
for which, except on an $`O(\exp(-c h))`$ fraction of old words,
there is an actual continuation with at least $`\rho g`$ requests.

### Chunks of fresh pairs

For independent uniform pairs and independent draws, uniformly
over all starting combinations in the finite test, the probability
of fewer than $`\gamma t`$ marks in $t$ steps is $`O(\exp(-c t))`$
for some fixed $`\gamma,c\gt0`$. Indeed some fixed number $B$
of steps and probability $`\delta\gt0`$ suffice to get at least one
mark by condition 2. At each successive complete group of $B$
steps the conditional probability of a mark is at least $`\delta`$.
Consequently the expectation of two to the power minus the number
of successful groups is at most
$`(1-\delta/2)^{\lfloor t/B\rfloor}`$. Use the preceding Markov
argument. By a union bound the same exponential estimate holds
for the existence of **any** bad starting combination on the
given pairs and draws.

Split the $L$ steps into chunks of $`t=\lfloor h/(8b)\rfloor`$
steps, dropping the last fragment. For $`j\ge i`$, within each
chunk the two inputs to the rule are disjoint old intervals.
Thus the bound just proved applies even when the actual starting
combination depends on their letters. No independence across
chunks is required.

### When $`j\lt i`$

At every step the next $j$ bits after $V$, up through the current
bit at $W$, form a queue. Pop its first $b$ bits for $Y$ and
append $Z$. For uniform old word counting the initial queue is
uniform, and independent of all $U$ bits used and all draws.
One may count even words with the wrong current symbols for $p$,
running just the external rule on those words. Including the
old $W$ bit in the queue is important.

First randomize the initial memory with law $`\mu`$. At every
step the joint law of memory and queue is still $`\mu`$ times
the uniform law. Indeed the unused tail of the queue is
independent of memory, the removed bits, $X$ and the draw.
The product condition supplies exactly the required independent
new memory and appended bits. This induction also leaves
all future $X$ and draws independent of the current pair.
Starting instead with $`z_0`$ therefore costs at most a factor
$`1/\mu(z_0)`$ in any upper bound on event probabilities.

Over the next $t$ steps at a chunk start, all $Y$ bits come
from the then current queue because $`bt\le j`$. Thus the pairs
and draws of that chunk have the required independent uniform
bit law under the randomized initialization. For fixed $`z_0`$
use the domination factor. For a correct graph start the actual
trajectory of the chunk is among the finitely many starts in
the union bound. This proof does not condition the queue on the
current control state.

### Count on one tape

In both cases the expected fraction of bad chunks is
$`O(\exp(-c t))`$. The probability that at least half are bad
is at most twice that. Complete chunks occupy at least half the
steps for large $h$. On the remaining event a positive fraction
of steps have marks. Every old word admitting the required
start but **no** such continuation is bad for all draws.
Consequently the same exceptional fraction bounds such words
alone. On success fix the draws and write the resulting leader
stream. Each step runs on exactly the two old strings used in
the proof, including the bits just fed back. This gives one
word with linearly many executed requests.

## Put the count on the input length scale

Suppose the asserted logarithmic lower bound fails with
unbounded span. There are arbitrarily large $m$ with
$`P(m)=o(\log m)`$ along a sequence. On the
[shortest ray](projection.md) restrict to cuts between
$`\lceil\sqrt m\rceil`$ and $`\lfloor m/8\rfloor`$. That prefix
extends to a word of length $m$, so there are only $`o(\log m)`$
requests and hence only $`o(\log m)`$ component stretches there.
Some stretch has diverging $e/(s+1)$ along a subsequence.
Otherwise multiplying the successive ratios, counting also
the single requesting cuts, could not cover the factor of
order $`\sqrt m`$. The argument permits truncation at these
two endpoints.

Choose the epoch $`[T,2T)`$, scale $d$ and span bound as in
[walks.md](walks.md). Here $`d=\Theta(\log m)`$. Spans below
$d/2$ cost $`O_A((d+1)2^{d/2})=o(T)`$ cuts by simplicity. At the
remaining spans an alternative continuation of $`O_A(g)`$
instructions from the epoch, even after the short route to
$`\pi`$, can be supplied on a word of length $m$. There is ample
room before a right marker. The span at the start of $`\pi`$
differs by at most a constant from the original span in the
equal-extreme transfer of [walks.md](walks.md). Therefore
linearly many requests in this span would contradict the
budget at **that same $m$**. The use of a length subsequence
does not require monotonicity of $P$.

Use the transfer argument in that note with the following
small adjustment. At smaller gap in $`[H,2H)`$ take the short
search horizon $`\lfloor H^{1/2}\rfloor`$. A successful hit
may change which gap is smaller. In the long-front case
use $`L=\lfloor g/(8b)\rfloor`$ instead throughout the local
proofs, as the new front gap is still at least $g/3$ for
large $H$. In the short-front case the product test applies
to either order of the gap lengths. For these shorter horizons
one may also use chunks of $`\lfloor h/(16b)\rfloor`$ steps.
All estimates retain positive constants.

The window at a hit belongs to the exceptional set bounded
above by $`O_A(\exp(-c H))`$. This count is needed only for
histories short enough to extend at length $m$. Every hit
in that transfer is on such a history. The number of old
preimages per placement contributes at most a polynomial in
$H$ times $`2^{O_A(\sqrt H)}`$, so the resulting exceptional
fractions are still summable over gaps. The no-hit estimate
is unchanged. Splitting the starts by which gap is shorter
before this argument costs at most a factor two. This proves
the claimed additional tests.

The hypotheses are substantive. For instance an exit to an
isolated request that always halts after a false answer cannot
supply either recurring mechanism. Nor does arbitrary branching
on unrelated streams establish the product condition.

## Checks

[Force.lean](Force.lean) proves the common word and repeated
visit lemmas from stability of the domain and existence of marked
routes between vertices. The latter follows from strong connectivity
and one marked step. The former is the minimum-domain argument
in (1). The Lean file does not encode the probability estimates
or the instruction model.

[transport.py](transport.py) enumerates all 65,536 deterministic
one-bit rules with one memory bit. Exactly 2,520 preserve the
uniform product with uniform memory. It checks each of those
on every queue length from one through six. A two-bit example
also checks queue lengths from two through twelve, including
lengths not divisible by the size of a macro step. These are
checks of the one-step distribution only.
