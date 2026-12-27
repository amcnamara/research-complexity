# A two-stream test on the cycles that can occupy a stretch

This gives another sufficient condition for the logarithmic
lower bound, using only finite pieces of the small instruction
graph. In a part where all relative displacements are balanced
on cycles the test can be decided by ordinary finite automata.
The new restrictions are on **pairs of streams**. Both individual
streams could admit all binary words.

Use the notation of [walks.md](walks.md). Fix a component $F$
in the smaller graph and an order $`U,V,W`$ with no positive
cycle for $W-U$. Work on an infinite shortest ray when span
is unbounded. Discard components with a cycle of entirely
stationary instructions. In such a cycle determinism and
stationary symbols force the entire future. There is no exit,
and the cycle cannot occur on a simple ray.

## Retain the cycles of zero gain

For a finite strongly connected graph with integral weight $w$
and no positive cycle put

```math
a(v)=\max\{\text{weight of a walk ending at }v\}.
```

Allow every starting vertex and the empty walk. Deleting cycles
shows that $`0\le a(v)\le 8q`$ here. Call an edge $`v\to v'`$ tight
when $`a(v')=a(v)+w(v,v')`$. In general the left side is at least
the right side. On the actual walk, the signed position difference
for the weight minus $a$ at the current vertex stays constant
along tight edges and drops by at least one at every other edge.
The cycles made up of tight edges are precisely the zero-weight
cycles.

Apply this with $w$ the advance of $W$ minus that of $U$.
Split the tight graph into strongly connected components $H$.
At each value $`\ell`$ of the corrected signed difference, at
most $8q$ intervals in these components occur. Indeed the walk
cannot leave a component and return along tight edges. For a
stretch $`[s,e)`$ put $`D=\lceil\log_2(e+2)\rceil+b`$.
There are $`O_A(D+1)`$ such intervals in all, since both signed
position differences and potentials are bounded.

For an $H$ with one common ignored name on all internal steps
one may stop the test here. As in [projection.md](projection.md)
one may ignore a name only at the encountered table entries,
but all three moves must be invariant under that bit flip.
At level $`\ell`$, cuts in this order have span at most $`\ell+8q`$.
The two-reader erasure bounds their number on one interval by

```math
O_A(D+1+2^{\ell+8q}).
```

Cut the interval just before any exiting instruction if necessary.
Such a boundary costs one cut. Relevant values have
$`-8q\le\ell\le G_0`$ where
$`G_0=\lceil\log_2(s+2)\rceil+b+8q`$ is the bound at a nonpositive
order. The geometric sum over levels is $`O_A(s+1)`$, including the
margins since $`D=O_A(\log_2(s+2))`$. This permits different
ignored names in different outer tight components.

For any remaining $H$ inspect the advance of $V$ minus that of
$U$. If its cycles have both signs, take $`C=H`$. Otherwise choose
the sign giving no positive cycle, and split again into strongly
connected components $C$ of the corresponding tight graph.
Within a component from this second split **all** named
displacements are zero on every cycle. In either case the
whole stretch is partitioned into $`O_A((D+1)^2)`$ component
intervals and boundary cuts for the purposes of this order.
The bounds do not assume the actual physical order is fixed
throughout any interval.

## Sum the masses of distinct pairs

For an edge take its labels on two of the heads, a new bit
if that head advances and the empty word otherwise. Concatenate
on each stream separately. For $`N\ge1`$ let $`\mathcal L_C(N)`$
be the set of **distinct pairs** $`(x,y)`$ obtained on walks
of $N$ instructions within $C$, with any start. Define

```math
Z_C(N)=\sum_{(x,y)\in\mathcal L_C(N)} 2^{-|x|-|y|}.
```

Use the pair $`U,V`$ or the pair $`W,V`$. A component passes the
test if **some** $N$ on **either** pair gives $`Z_C(N)\lt1`$.
This is a finite positive certificate, without a simultaneity
requirement on the advances. If a word pair can be realized
by different interleavings its summand occurs just once.
Splitting a walk gives $`Z_C(N+M)\le Z_C(N)Z_C(M)`$ because
concatenation multiplies the weights and coincidences of
different concatenations only lower the sum.

Suppose every remaining $C$ passes. Then the number of cuts
of this order on the stretch is $`O_A(s+1)`$. To see this,
discard $D+1$ cuts at each end of every component interval.
The cost is $`O_A((D+1)^3)=O_A(s+1)`$. Fix an interior cut,
its span $g$ and placement with smaller gap $h$. Take
$`m=\lfloor h/2\rfloor`$.

* For $`U,V`$, the next $m$ instructions in $C$ read their fresh
  bits from two disjoint portions of the current word. For a
  prescribed pair $`(x,y)`$ of labels the fraction of words
  agreeing with those positions is $`2^{-|x|-|y|}`$.
* For $`W,V`$, use the **preceding** $m$ instructions. Their new
  bits form two strings ending at the current positions. These
  are again disjoint and contained in the current closed word.
  The lengths of the strings determine where they start even
  when the two advances differ. No time reversal of the
  instruction table or hypothesis about predecessor uniqueness
  is needed.

In either case the fraction allowing the segment is bounded
by $`Z_C(m)`$ by a union bound. Use mass one at $`m=0`$.
Submultiplicativity and the fixed successful test give
$`Z_C(m)=O_A(\exp(-c m))`$ for some $`c\gt0`$. This is summable
over $h$. Allowing all states and all $C$ loses only a fixed
factor. At a fixed span and smaller gap there are at most
two placements in this order. Thus simplicity bounds the
remaining cost by $`O_A(2^{G_0})=O_A(s+1)`$.

This estimate suffices as another option for each nonpositive
order in [walks.md](walks.md). In its epoch the count just
obtained is $o(T)$. Under the resulting combined tests
unbounded span still requires $`\Omega_A(\log m)`$ requests.
The test at the inner components uses a **summable mass**
rather than erasure interval by interval. There may be many
changes of the inner component at the same outer span.

## Exact finite test in the balanced case

Suppose all cycles of $C$ have zero differences between the
three heads. On the chosen pair call the first head $I$ and
the second $V$. There is an integer potential $f$ normalized
to have minimum zero with

```math
f(v')-f(v)=\text{advance of }V-\text{advance of }I .
```

All edges are tight for this weight, since every edge is on
a zero cycle. Let $`K=\max f`$. In any realization,
$`\mathrm{pos}_V-f(v)`$ advances exactly with $I$. Define the
following regular language over pairs of bits. Augment a graph
vertex with a buffer holding the last $K$ bits before the
current bit of $V$. Permit any initial buffer, update it on
moves of $V$ and drop the oldest bit. On a move of $I$ output
the current bit of $I$ paired with the bit $f(v)$ places
behind the current bit of $V$, using the current bit itself
for zero. Other edges emit nothing. All augmented vertices
are initial and final.

The language is closed under taking contiguous factors, by
cutting the emitting path. The pairing uses ordinary forward
sequences in each stream. In particular if a path emits $a$
pairs and starts at potential $`f_0`$, then at index $j$ from
zero its two readings are at relative indices $j$ and
$`j-f_0`$ in the streams beginning at their initial current
symbols. This follows by induction using the potential equation.

**The mass test succeeds on this pair if and only if the regular
language omits a word.**

Suppose a word of length $k$ is missing. On a walk of length
$N$ whose new-bit labels have lengths $`a,b'`$, both lengths
are $`\Omega_A(N)`$ for large $N$. Indeed every $8q+1$ steps
include a cycle and every cycle moves each head at least
once, since stationary cycles were excluded. For fixed $`a,b'`$
and initial $`f_0`$, all paired readings at indices
$`K+1\le j\lt a`$ are supplied by **new** bits in the labels.
They must avoid the missing word. These paired letters are
independent uniform letters under the counting measure, so
disjoint length-$k$ blocks give fraction at most

```math
(1-4^{-k})^{\lfloor(a-K-1)/k\rfloor}.
```

Sum over $K+1$ possible initial offsets and at most $`(N+1)^2`$
choices of lengths. The total mass tends to zero.

Conversely suppose every paired word occurs. Choose a uniformly
random paired word of length $N+K+2$. In any producing path
the first $N$ instructions supply new-bit labels of lengths
at most $N$ each. These bits must occur at indices starting
at one in the first coordinate and at $`f_0+1`$ in the second.
The path emits enough letters to include all of them. Summing
the chance of these matches over all labels and all possible
$`f_0`$ gives

```math
1\le(K+1) Z_C(N).
```

Any successful mass test would drive the right side to zero
along multiples of its witness length. This proves equivalence.
Universality of the finite automaton can be checked by the
subset construction, treating silent edges by closure.

For example if all three move synchronously and every
continuing step requires equality of the current bits at $`U,V`$,
each individual stream could still be unrestricted. On internal
vertices that enforce the equality the paired language misses
both unequal letters. More generally this argument detects
a forbidden aligned pair of longer words with bounded delays.
For components allowing both signs of relative drift, the
finite mass witness is still sufficient. The synchronized
regular-language equivalence above uses the bounded potential.
