# Fluctuations of the best weight between two specified states

**Finite graph lemma.** Fix a finite strongly connected directed multigraph
with each edge labelled by one bit and carrying an integer weight of
absolute value at most $B$, where $`B\ge 1`$. Assume there is a positive
weight directed cycle. Let $`M_{st}(u)`$ be the maximum sum on a path from
$s$ to $t$ spelling $u$, undefined if there is no such path. For uniform
binary $`U_k`$ of length $k$ and every fixed $`C\gt 0`$,

```math
\Pr\!\left[\exists s,t\colon M_{st}(U_k)\text{ is defined and }
  |M_{st}(U_k)|\le C\log_2(k+2)\right]\longrightarrow 0. \qquad (1)
```

Endpoints can be chosen after seeing the whole input. Arbitrarily many
paths may spell the same word. The proof below uses a minimum image of
the **unweighted** relations and a random chain of subsets. It requires
no limit theorem about products of weighted matrices.

## A word with a small image

If some nonempty word has no path, disjoint trials for that word give
an exponentially small probability of any path. Hence assume **every**
word has a path. For a set $X$ of states write $Xu$ for the set reachable
from $X$ on $u$, with $su$ abbreviating $`\{s\}u`$. Use left-to-right products.

Choose a nonempty word $e$ minimizing the number of distinct sets $Xe$.
We can take its relation idempotent. Indeed the positive powers eventually
repeat periodically, so take a sufficiently large multiple of the period.
Taking a power cannot increase the image size. Write
$`\mathcal H=\{Xe:X\subseteq V\}`$, where $V$ is the state set.

Every word $eue$ acts on $`\mathcal H`$ by a permutation. Its full image
lies in $`\mathcal H`$, depends only on $Xe$, and has at least the minimum
size. Its restriction is thus onto, since $e$ fixes every member of
$`\mathcal H`$. The permutation and its inverse preserve inclusion, the
inverse being a positive power. In particular it permutes the minimal
nonempty members.

Take any such member $R$ and any state $b$ with $be$ nonempty. From
some $`a\in R`$ take a path labelled $u$ to $b$. Then $`be\subseteq R(eue)`$.
The right side is minimal nonempty, so this is equality. Thus every
nonempty row $be$ is minimal and all such rows are in one orbit. Every
minimal nonempty member is a row since each image is a union of rows.
Two different minimal members cannot share $a$. Otherwise use the same
path from that $a$ to a state $b$ with $be$ nonempty. The permutation
would take both members to $be$.

Number the distinct nonempty rows $`R_1,\ldots,R_r`$ and set
$`L_i=\{s:se=R_i\}`$. The $`R_i`$ are pairwise disjoint, as are the $`L_i`$.
The relation of $e$ and that of $eue$ respectively are

```math
\bigcup_{i=1}^r L_i\times R_i,\qquad
\bigcup_{i=1}^r L_i\times R_{\pi(i)}, \qquad (2)
```

where $`\pi`$ is the permutation on rows for $eue$. Since $`R_i e=R_i`$,
$`R_i`$ meets $`L_i`$ and meets no other $`L_j`$. Consecutive words of
the second form therefore compose their permutations, with every
displayed pair still connected. For any two indices a fixed word of the
second form sends the first to the second by the orbit argument. Fix
these finitely many words as connectors.

## Two interchangeable words for each index

Suppose (1) fails. We produce, for each $i$, two distinct words $`P_i,Q_i`$
of the same positive length, each having exactly the relation of $e$.
For **every** $`s\in L_i,t\in R_i`$ they satisfy

```math
M_{st}(P_i)\ge M_{st}(Q_i)+1. \qquad (3)
```

Let $`\rho\gt0`$ be the mean weight of a fixed positive cycle.

**High weights.** Fix $`a_i\in R_i\cap L_i`$. Use the word $e$, a fixed
path from $`a_i`$ to the cycle, many turns, a fixed path back to $`a_i`$,
and $e$ again. Its permutation fixes $i$. Every indicated endpoint pair
can use this route, losing at most a constant in the two copies of $e$
and the connecting paths. Take enough turns for weight per bit at least
$`3\rho/4`$ for every such pair.

**Low weights.** Failure of (1) gives arbitrarily large $k$ with a
positive fraction bounded away from zero of words admitting a pair with
maximum at most $`C\log_2(k+2)`$ in absolute value. Fix
$`0\lt\eta\lt 1/4`$ so small that $`2B\eta/(1-2\eta)\lt\rho/8`$.
With probability tending to one there is a full copy of $e$ within each
of the first and last $`\lfloor\eta k\rfloor`$ bits, by disjoint trials.
Take a word having both properties and fix such endpoints and a path.

Write the word as $xvy$ with $`v=eue`$ delimited by those two copies,
so $`|x|+|y|\le 2\eta k`$. Let the path traverse $v$ from $`L_j`$ to $`R_h`$.
Every path through $v$ from **any** state of $`L_j`$ to **any** state of
$`R_h`$ has weight at most

```math
C\log_2(k+2)+2B\eta k+4B|e|. \qquad (4)
```

Indeed change only the first and last copies of $e$ to attach this
competitor to the original paths for $`x,y`$. Equation (2) lets the first
copy end at the competitor's first cut in $`R_j`$ and the last copy start
at its last cut in $`L_h`$. The change costs at most $`4B|e|`$. The outside
paths weigh at least $`-2B\eta k`$. A violation would exceed the stated
upper bound on the maximum for the original endpoints.

For each $i$ put the fixed connectors sending $i$ to $j$ and $h$ to $i$
on the two sides of $v$. This permutation fixes $i$. Every traversal in
index $i$ passes through $v$ in the indicated pair of classes. The
connectors add bounded length and weight, uniformly even as $`j,h`$ vary.
Since $`|v|\ge(1-2\eta)k`$, for sufficiently large chosen $k$ every such
traversal has weight per bit at most $`\rho/4`$.

For both words take a positive power making the entire permutation the
identity, then take further powers to match lengths within each pair.
At every join a path starting in $`L_i`$ stays in index $i$, with the cut
in $`R_i\cap L_i`$. The high routes can be concatenated there and the low
bound holds for every path. The rate difference gives (3) by integrality.

## Independent choices inside a uniform word

Partition $`U_k`$ into disjoint frames of length $`D=\sum_i |P_i|`$, ignoring
a final remainder for this test. A frame is selected if it consists,
in order, of one choice from each pair $`(P_i,Q_i)`$. Selection has fixed
positive probability $`2^{r-D}`$. Except with probability tending to zero,
the number $n$ selected is at least $`2^{r-D}\lfloor k/D\rfloor/2`$,
by the binomial variance bound. Reveal the selection, all unselected
bits and the remainder. In the selected frames the choices are still
independent fair bits. Every such frame has relation $e$.

Fix endpoints $`s,t`$ and the entry index in the first selected frame.
All the later selected indices are determined. Indeed between two
successive frames with intervening word $z$ the relation is that of
$eze$, so the two indices are related by its permutation. All pieces
within a frame share the frame's index. Feasibility for these endpoints
and first index is unchanged by any choices, since each piece retains
the same relation.

In each selected frame with index $i$ leave just its $i$-th choice
hidden. Conditional on everything else these $n$ choices are independent
fair bits. When feasible, the maximum for the fixed endpoints **and
first index** goes up by at least one on changing any one hidden choice
from $`Q_i`$ to $`P_i`$. Replace just this piece in an optimal path using
(3) with its actual two endpoints. This also preserves the first index.

For clarity, the fraction of the cube where such a function lies in
$`[-w,w]`$ is at most

```math
(\lfloor 2w\rfloor+1)\binom{n}{\lfloor n/2\rfloor}2^{-n}
=O\!\left((w+1)/\sqrt n\right).
```

In a uniformly random order switch the bits on one by one. At most
$`\lfloor2w\rfloor+1`$ members of this chain qualify. Each level is
uniform in its layer, so the expected number qualifying is at least
the number of qualifying subsets divided by the largest layer size.
For $`n=2m`$ the normalized largest size is
$`\prod_{a=1}^m(1-1/(2a))\le 1/\sqrt{m+1}`$ by the harmonic sum bound.
The odd case is no larger than the preceding even case.

Apply this with $`w=C\log_2(k+2)`$. The bound tends to zero. Sum over
the finitely many endpoint pairs and first indices. Any defined
unrestricted maximum is attained for one of those indices. This
contradicts the assumed failure of (1), proving the lemma.
