# A computable excess from the number of states

Fix an integer $`q\ge1`$. Use one binary input and a deterministic finite
control of at most $q$ states including terminals. Both heads start on the
left marker. They read the two current symbols and simultaneously stay or
advance one, clipped at the right marker. There is no position or coincidence
test. A repeated configuration rejects. Let $`G_A(\ell)`$ be the greatest
distance at **any** configuration on **any** word of length $`\ell`$,
including marker arrivals, rejection and halting.

**Candidate lower bound.** If $`G_A`$ is unbounded, then for all sufficiently
large $`\ell`$,

```math
G_A(\ell)\ \ge\ (1+\delta(q))\log_2(\ell+2),
\qquad \delta(q)=2^{-2^{52q}}. \qquad (1)
```

Only the excess is made effective. The start of the inequality may
depend on reachability in the machine. Define

```math
f(q)=\inf_{A}\left(\liminf_{\ell\to\infty}
  \frac{G_A(\ell)}{\log_2(\ell+2)}-1\right)
```

over the unbounded machines above, allowing an empty infimum of
$`+\infty`$. Thus $`f(q)\ge\delta(q)`$. All logarithms below use base two.

## The precise finite target

We use the [normalization and shortest path count](../logic-syntax-rate/rate.md)
and the [Boolean row argument](../logic-syntax-rate/weights.md) at
`8f535e4d3397f6ec701279cae9ed2f7435829d51` in
`programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-syntax-rate/`.
These are candidate dependencies. The present estimate replaces the
asymptotic choice of a block length by a finite calculation.

If the leader can advance while the stationary trailer, control and
both symbols return to their initial values, repeat that segment with
fresh leader bits to obtain linear growth. Here and below consider
predecessors before either head has reached the right marker. Otherwise,
on a positive-gap segment in a fixed orientation with both heads on bits,
compress instructions through each next trailer advance. A repeated
control and symbol pair before that advance would either enable the
repetition just described or stall forever. Thus the respective bounds
on graph vertices and instructions per edge are

```math
S=4q,\qquad B=16q+2\le5S .
```

A vertex stores the control and current bits in this orientation.
The word labelling a path consists of the newly exposed trailer bits,
one per edge. An edge exposing $h$ leader bits has weight $h-1$ with
$`0\le h\le B`$. This graph is an analysis of the original bit instructions.
Its separate bit streams are realizable for any path shorter in edges
than the initial gap if the trailer labels match the old interval.

Unbounded distance gives a strongly connected component with positive
weight cycle and a fixed reachable entrance with unbounded positive-gap
continuations. The argument takes a first such component in reachability
order. Strict predecessors have bounded reachable gaps, so there are
finitely many possible first entrance intervals. The left marker and
the last portion before a hit with no trailer advance cost a bounded
gap unless the repetition case applies. No algorithm for selecting
the component or bounding its entrance time is assumed.

In **any** such graph on at most $S$ vertices let $`M_{st}(u)`$ be the
maximum weight of a path from $s$ to $t$ with bit word $u$, undefined if
no such path exists. Write

```math
\begin{aligned}
D&=2^{12S}, & K&=2^{9D},\\[0pt]
H(k)&=1+\lceil\log(S+2)\rceil+\lceil\log(Bk+1)\rceil .
\end{aligned}
```

We will find some $`1\le k\le K`$ such that on uniform $k$-bit words
the probability of **any** defined $`M_{st}`$ in $`[-8H(k),8H(k)]`$
is at most $1/16$. This allows endpoints to depend on the word.

## A bounded idempotent

A word acts on subsets of vertices by taking all destinations of paths
with that label. If any word is unreadable, a shortest one has length at
most $`2^S`$ by following the full set to the empty set without repetition.
On $K$ uniform bits take disjoint trials for this word. The probability
of even one path through the entire input is at most
$`\exp(-\lfloor K/2^S\rfloor 2^{-2^S})\lt1/16`$, as needed.
Assume henceforth all words are readable.

On the at most $`N=2^S`$ subsets choose a nonempty word $w$ of minimum
transformation rank, meaning the size of the image family. It can be
chosen with $`|w|\le N^3`$. Start with a single letter. While the image
is larger than minimum, some pair in it can be merged by appending a
word of minimum rank. A shortest merger for that pair uses at most
$`\binom N2`$ letters by following unordered distinct pairs. Each such
merger decreases the image size, giving the bound.

Let $T$ be the least common multiple of $`1,\ldots,S`$. We use
$`T\le 2^{3S}`$. Indeed, with $`m=\lceil S/2\rceil`$, any prime power in
$`(m,S]`$ has its preceding power at most $m$ and contributes a factor of
that prime to $`\binom Sm`$ by the factorial valuation formula. There
is at most one such power per prime. Thus $T$ divides the corresponding
least common multiple through $m$ times $`\binom Sm`$. Induction using
$`S+3m\le3S`$ for $`S\ge2`$ suffices.

The action of $w$ on its own image is a permutation by minimality.
It preserves unions, as does its inverse by taking a power. The image
family is generated under unions by the at most $S$ singleton images.
Each nonempty member that is not a union of strictly smaller members
is among these generators. These irreducible members generate the family
by induction on cardinality, and the permutation permutes them.
Consequently $`w^T`$ fixes the image pointwise. We have a nonempty
minimum-rank word $`e=w^T`$ with idempotent relation and length
$`E\le 2^{6S}`$.

For clarity, let $`R_i`$ range over the distinct nonempty rows of this
relation and $`L_i`$ the sets of vertices with those rows. Write $`r\le S`$
for their number. The row argument gives pairwise disjoint $`R_i`$,
with $`R_i`$ meeting exactly $`L_i`$ among the entry sets. The relation of
$eue$ for any word $u$ is a union of rectangles
$`L_i\times R_{\pi(i)}`$ for a permutation $`\pi`$. Briefly, each sandwich
acts as an inclusion-preserving permutation on the image family.
From a point of a minimal nonempty member one can reach any specified
vertex by strong connectivity. Its nonempty row is therefore contained
in the permuted minimal member and equals it. If two minimal members
share a point, use the same route from it to get equal images, forcing
equality. Idempotence gives the meeting property. This proves the stated
row description including the case of ambiguous paths.

## A profitable alternative of a different length

Fix $`a_i\in R_i\cap L_i`$. Between two copies of $e$ take a path from
$`a_i`$ to a positive simple cycle, go around it $4B(E+S)$ times and
return to $`a_i`$ by a fixed path. Use simple access and return paths of
length at most $S$ each. Each circuit gains at least one by integrality.
The resulting sandwich has permutation fixing $i$ and, for **every**
$`s\in L_i,t\in R_i`$, admits a path of weight at least
$`4B(E+S)-2B(E+S)=2B(E+S)`$. Raise this word to power $T$ to get $`P_i`$
of length $`p_i`$. All its classes now have the same unweighted relation
as $e$. The indicated good routes concatenate at $`a_i`$, whereas any
traversal of $e$ weighs at most $BE$. Thus

```math
M_{st}(P_i)\ge M_{st}(e)+1
\quad(s\in L_i,\ t\in R_i),\qquad
\sum_i p_i\le ST(2+4SB)(E+S)\le D .
```

For the last bound use $`44S^3 2^{9S}\le2^{12S}`$ for $`S\ge4`$.
The lengths $`p_i`$ exceed $E$. Comparing different lengths avoids
searching for a low-weight word of a prescribed length.

## Random lengths, then one fixed length

Take $`n=2^{8D}`$ independent frames. In each frame take one independent
slot for every $i$ in order. Give slot $i$ length $E$ or $`p_i`$ with
probabilities proportional to $`2^E`$ and $`2^{p_i}`$. Fill each slot with
independent fair bits. Conditional on **all lengths** the concatenated
string is uniform at their sum, so it is also uniform conditional only
on the total length $k$. Always $`n\le k\le nD\le K`$. Throughout this
range $`8H(k)\le128D`$.

Select a frame if each slot $i$ equals one of the two words $`e,P_i`$.
Each of these two particular outcomes has the same probability
$`1/(2^E+2^{p_i})`$. Thus the selection probability $p$ satisfies
$`p\ge2^{-\sum_i p_i}\ge 2^{-D}`$. With probability at least
$1-4/(np)$ there are $`b\ge np/2\ge2^{7D-1}`$ selected frames by the
binomial variance bound.

For this next argument **do not condition on total length**. Reveal
only the selected frame indices and all unselected frames, including
their lengths. Keep the absolute bit offsets hidden.
The selected slots are still independent fair choices between their two
words. Each selected frame has relation $e$. Fix endpoints and the entry
index in the first selected frame. Each intervening revealed word $z$
determines the next index by the permutation of $eze$. The index
is unchanged within each selected frame. Feasibility at these endpoints
and first index is independent of the hidden choices.

In each selected frame with index $i$, keep only slot $i$ hidden.
For every feasible case the constrained maximum rises by at least
one whenever a hidden $e$ changes to $`P_i`$. Use an optimal path and
replace this one piece at its actual endpoints, shifting the suffix
by the length difference. The weight already charges every extra input
bit. Neither feasibility nor the other chosen indices change.

For a function rising by at least one on each upward edge of a fair
$b$-cube, the probability of lying in $`[-128D,128D]`$ is at most
$`(256D+1)\sqrt{2/b}`$. A uniformly random maximal chain visits at most
$256D+1$ qualifying points and is uniform in each layer. The largest
layer fraction is at most $`\sqrt{2/b}`$ by the central binomial bound,
also derived in the [earlier chain count](../logic-syntax-rate/weights.md).
The unrestricted maximum, when defined, is one of the constrained ones.
Sum over at most $`S^3`$ endpoint and initial-index choices. The resulting
unconditional probability is at most

```math
2^{2-7D}+S^3(256D+1)2^{1-7D/2}\lt1/16 .
```

For example $`S^3\le D`$ and $`D\ge16`$ suffice for this last estimate.
Since the original sampling is a mixture of uniform fixed-length laws,
at least one $k$ in its support meets the required probability bound.
The variable-length experiment has selected a **fixed analysis parameter**.
It adds no operation or randomness to the two-head machine.

## Back to the distance

For this $k$, the [shortest path count](../logic-syntax-rate/rate.md#count-by-the-shorter-side-of-each-block)
uses $`L=\lfloor d/(4k)\rfloor`$ blocks in a window of gap at least $d-L$.
It stores the boundary vertices and the shorter of input and output
per block. The present $H(k)$ only enlarges the allowed overhead.
Large total deficit saves $L$ bits. Otherwise replacing blocks by their
fixed-endpoint maxima forces at least half the input blocks into the
small event, a fraction at most $`2^L(1/16)^{L/2}=2^{-L}`$ of possible
inputs. The conclusion is a bit prefix reaching distance at least $d$
of length at most $`2^{(1-1/(8k))d}`$ for all large $d$.

The prefix can be extended to any larger length because the right marker
need never be read before the hit. A final move onto the marker can land
on a bit instead. Truncations and incomplete graph edges cannot invalidate
the counted witness. The resulting eventual excess is at least
$`1/(16k)\ge 1/(16K)\ge 2^{-2^{52q}}`$, since
$`4+9\cdot2^{48q}\le 2^{52q}`$. This proves (1).
