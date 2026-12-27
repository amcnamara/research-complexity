# A finite sufficient condition allowing arbitrary changes of placement

> This is an intermediate result. See [unit.md](unit.md) for the
> subsequent argument at the full unit bound.

**Candidate under `syntax`.** Work in the [three-head model](windows.md).
Here is a separate sufficient condition for the **unit** implication.
It tests the control on independent streams. It allows any number of
placements and does not need a prediction of the middle head's speed.

## The test

Use the finite graph on a control state and three current bits. An
instruction retains the bits at stationary heads. Supply the new bits
at moving heads independently. A terminal state has no outgoing edge.
Consider a strongly connected component $F$ and an assignment of the
names $`U,V,W`$ to the three heads. We only use assignments in which
the advance of $W$ minus that of $U$ has a positive cycle in $F$.

Choose any fixed integer $`k\ge1`$. For each pair of vertices $`s,t`$ of
$F$ and pair of binary words $`x,y`$ consider paths of exactly $k$
instructions in $F$ from $s$ to $t$ with $`x,y`$ as their respective
strings of **new** bits at $`U,V`$. For each nonempty class put just
one edge in a block graph, retaining a path with greatest number $c$
of advances of $W$. Set

```math
p_e=2^{-|x|-|y|}, \qquad w_e=c-|x|.
```

Require positive numbers $z$ and $`h_s`$ for the vertices satisfying

```math
\sum_{e:s\to t}p_e z^{w_e}h_t\le h_s
\quad\text{for each }s, \qquad (1)
```

where the sum includes all targets and all parallel edges from $s$.
The choice of $k$ and the weights may vary by $F$ and assignment.
These are finite inequalities for each proposed $k$. No bound on
which $k$ to try is asserted.

**Claim.** If the test succeeds for all indicated components and
assignments, the all-input unit cap for any fixed $b$ forces bounded
span. For example $`k=1`$, $`z=h_s=1`$ work when, inside each relevant
component, for each state with its current triple and each choice of
new bits on $`U,V`$, at most one choice of fresh leader bit stays in
the component. A stationary leader just retains its bit. Determinism
of the instructions alone does not give this extra condition.

## A strip estimate

Every block edge lies within a strongly connected part of the block
graph. Indeed a path of length $k$ in $F$ from $s$ to $t$ can be
followed by a return in $F$. Repeat this closed walk $k$ times. The
remaining length from $t$ back to $s$ after the first block is a
multiple of $k$, so that a block return exists. Also from each vertex
there is a positive closed walk in $F$, by connecting to the positive
cycle and taking sufficiently many turns. Repeating the walk $k$
times and maximizing inside each block preserves positivity. Thus each
block component has a positive closed walk.

Give an edge probability

```math
P_e=p_e z^{w_e}h_t/h_s .
```

Any deficit in the outgoing sum kills the path. From any starting
vertex the probability of surviving $l$ blocks with all partial sums of
$`w_e`$ in $`[-J,J]`$ is at most

```math
C_1\exp\{-c_1 l/(J+1)^2\} \qquad (2)
```

for positive constants of the fixed weighted graph. If some row in
the component has deficit, killing has uniformly positive probability
in bounded time. It remains to justify (2) for an irreducible stochastic
component with vertex transition matrix $P$ obtained by summing edge
probabilities.

Let $`\pi`$ be a stationary probability and $`f_s=\sum_{e:s\to t}P_e w_e`$.
Put $`\mu=\pi f`$. There is a real vector $u$ with
$`(I-P)u=f-\mu\mathbf1`$. Indeed Cesàro averages of distributions have
a stationary limit point, and the right kernel of $I-P$ consists of
constants by the maximum principle and irreducibility. The displayed
right side is orthogonal to the one-dimensional left kernel.
The corrected increments $`w_e+u_t-u_s`$ have conditional mean $`\mu`$
at every vertex.

For nonzero mean, stop at exit from the strip or after $N$ blocks,
whichever comes first. The expected corrected sum equals $`\mu`$ times
the expected stopped length by summing the conditional means before
stopping. The sum is bounded in absolute value by $J$ plus a fixed
constant for overshoot and the correction. Thus the expected stopped
length is $O(J+1)$ uniformly in $N$.

For zero mean, some corrected increment is nonzero because the sum on
a positive closed walk stays positive. Group a fixed number $`l_0`$ of
steps so the expected square of the corrected sum per group is uniformly
positive from every starting vertex. To see this, the cross terms have
mean zero, and from every vertex there is a positive probability of
using the indicated edge within $`l_0`$ steps. Stop now only at group
ends, at the first group-end exit or after $N$ groups. The expected
square of the stopped corrected sum is at least a fixed positive
constant times the expected number of groups, again by summing before
stopping and using zero conditional means. Its absolute size before
squaring is at most $J$ plus a constant. Thus the expected stopped number
of groups is $`O((J+1)^2)`$. Survival within the strip at all steps
implies survival at group ends.

In either case a sufficiently large constant times $`(J+1)^2`$ steps
suffices to leave with probability at least half. To restart at a
point still in the original strip, apply that bound to radius $2J$
around the new point. Multiplying the conditional bounds proves (2).

On such confined paths the ratio of the product of the $`p_e`$ to the
product of the $`P_e`$ is at most
$`(\max h/\min h)\max(z,1/z)^J`$ by cancellation. Consequently the sum
of products of the $`p_e`$ over these paths from a given vertex is at most

```math
C_2\exp\{C_3 J-c_1 l/(J+1)^2\}. \qquad (3)
```

## Why the maximizations are usable

Assume unboundedness and the unit cap. Use the infinite simple path of
[placements.md](placements.md), after all heads reach bits. Its projection
to the independent-stream graph eventually remains in one component $F$.
Discard a fixed prefix to arrange this. If an ordered difference of two
names has no positive cycle there, its increases on this suffix are
bounded by the largest weight of a simple path, by erasing nonpositive
cycles. Thus for all sufficiently large spans the current extreme names
in increasing order $`U,W`$ have a positive cycle for their difference
$W-U$.

Take the first $`2^d`$ cuts of the remaining path. All their spans are at
most $`D=d+b+1`$ for large $d$. This upper bound holds also after any
$O(D)$ extra instructions on bits from any such cut, since even after
adding the fixed prefix and two the bit length is at most $`2^{d+1}`$.

Take a cut of span at least $D-J$, with both adjacent gaps at least
$R$, and suppose the following $l$ blocks of $k$ steps have $`kl\lt R`$
and all block-end spans at least $D-J$. Name the heads in increasing
order $`U,V,W`$ here. They keep this order over the blocks. Replace
each block by its maximizing representative in the test. Every
consumed bit of the two old streams agrees, their consumption lengths
are unchanged, and block-end vertices agree. The leading head can be
given the newly chosen bits by appending them beyond its initial
position. Neither old stream can reach the next head's initial position
in the entire segment. Thus the replacements concatenate on one word,
even though the number of leader advances can change. At every block
end the new span is at least the actual span there. The upper bound
$D$ holds for this new path too. Hence every partial sum at block ends
belongs to $`[-J,J]`$.

Condition on the cut placement, current bits and control. In a uniform
count of possible old intervals, each particular block path requires
the specified prefixes of the two disjoint old streams. Their probability
is the product of the $`p_e`$. The union bound and (3) therefore control
the fraction of possible cut records even though the actual leader
choices can depend on both old streams in their entirety.

## Sum on the scale of the smaller adjacent gap

Fix a large power of two $`R_0`$. For smaller adjacent gap in $`[R,2R)`$
with $R$ a power of two at least $`R_0`$, take

```math
J=\lceil 5\log_2 R\rceil,\qquad l=\lfloor R/(2k)\rfloor .
```

The finite choices in the test allow common constants, increasing $`R_0`$
if necessary. At each span there are $O(R)$ placements in this range.
For cuts with all the required lower bounds on the span, (3) and
distinctness of relative configurations bound their count by

```math
O_A\!\left(R2^D\exp\{O_A(\log R)-\Omega_A(R/(\log R)^2)\}\right).
```

If the span falls below $D-J$ at the start or any of the indicated
block ends, charge the start to such a low cut. Its smaller adjacent
gap is at most $3R$ by the step bound, so there are only $O(R)$
placements per span to count there. Allow the path to continue beyond
the prefix for this charge. All its vertices remain distinct. At most
$R+1$ starts can charge any one cut at this scale, giving
$`O_A(R^2 2^{D-J})`$. These two bounds divided by $`2^D`$ are summable over
the powers of two, with tails tending to zero.

For smaller adjacent gaps below the fixed $`R_0`$ there are only
$`O(R_0)`$ placements per span. Below $d-H$ their total contribution is
$`O_A(R_0 2^{d-H})`$. At each of the remaining boundedly many levels for
fixed $H$ the per-placement density bound of
[placements.md](placements.md) gives $`o(2^d)`$ cuts, using its time
constant $`2^H+1`$ to allow a fixed prefix shift. Choose $`R_0`$ first
and then $H$ large enough to account for less than half of $`2^d`$ by the
two tails, and finally let $d$ grow. This contradicts having $`2^d`$ cuts.

## First missing premise

A failure of (1) may reflect paths on independent streams that cannot
all be used on one word. In fact (1) need not follow from the promise
even for a component visited on real runs. Take one working state.
If $`U,W`$ agree, advance all heads. Otherwise advance only $W$. Start
together and halt at a marker on the right. On one tape the heads
always coincide, so the zero-allowance cap holds.

On independent bit streams all triples are in one component, since
from disagreement the next bit at $W$ can give agreement and agreement
allows every next triple. Disagreement also allows a positive loop.
Fix any $k$. Among triples with $`U,W`$ agreeing, choose $s$ of minimum
$`h_s`$ on that set. For every pair of $k$-bit strings at $`U,V`$,
supply identical new bits at $W$ and $U$. These paths stay in
agreement and have $`c=k`$, already maximal. Their retained edges have
total $`p_e`$ equal to one and weight zero, so their terms in (1) sum
to at least $`h_s`$. Changing just the last leader bit gives an extra
edge ending in disagreement, still of weight zero. This violates (1)
for every $z$ and $k$.

Thus this version of the test is sufficient only. The proof also shows
that any unbounded unit-cap example would need a component and assignment
failing it for **every** block length. One may apply the argument to
the strongly connected graph consisting only of the vertices and edges
used infinitely often in the simple path's projection, since it contains
a tail of the path. The example above has no such positive loop on the
edges of its real runs.
