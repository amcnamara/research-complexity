# A smaller logarithmic correction for unrestricted placements

> This is an intermediate result. See [unit.md](unit.md) for the
> subsequent argument at the full unit bound.

**Candidate under `syntax`.** In the [specified three-head model](windows.md),
let $`q\ge1`$ count the states and put $`S=8q`$, $`\delta=1/(32S)`$. If the
span is unbounded, then for every sufficiently large $m$,

```math
G(m)\ge\log_2 m-(1-\delta)\log_2\log_2 m-O_A(1).
```

There is no restriction on how the interior offset varies. The improvement
over counting [all relative windows](windows.md) is in the coefficient of
the correction term. A positive coefficient still remains.

Take the simple live path with minimal nonempty set of unbounded future
signed differences from [placements.md](placements.md). Its construction
through the choice of path does not use a cap. If it keeps a head forever
at zero then its unbounded spans already give a first hit of every $m$
on a word of length $m$. Otherwise discard a fixed prefix so the heads
are on bits. Let $a$ be the fixed length of the word prefix through the
maximum at this starting cut.

For a large integer $d$ put

```math
T=\lceil d^{1-\delta}2^d\rceil,\quad
K=\lceil 2\delta\log_2 d\rceil,\quad n=\lfloor\sqrt d\rfloor .
```

We show that span $d$ is reached on a bit prefix of length at most $2T$.
Suppose otherwise. The first $T$ instructions from the starting cut stay
at span below $d$, and the same holds if an extra $`O_A(n)`$ instructions
on arbitrary new bits are taken from any of these cuts. Indeed the prefix
length is at most $`a+T+O_A(n)`$.

## Many advances of the median

The median of the three positions is nondecreasing and moves at most one
per step, even when its name changes. At least $`\lfloor T/q\rfloor`$
instructions move some head, since $q$ consecutive instructions fixing all
positions would repeat a relative configuration. The sum of the three
positions differs from three times the median by less than $d$. Thus the
median makes at least $`(\lfloor T/q\rfloor-2d)/3`$ advances.

Call an advance useful if immediately before it the span is at least
$d-K$ and both adjacent gaps are at least $3n$. The number of predecessor
cuts failing those tests is at most

```math
O(qd2^{d-K}+qn2^d)=o(T).
```

For low span use all placements. At any other span there are only
$O(n)$ placements having a small adjacent gap. The contents and control
count as in [windows.md](windows.md) and the path is simple. Therefore
at least $T/(4q)$ advances are useful for large $d$.

Divide the $T$ instructions into blocks of length $n$ with at most one
short final block. At least $T/(10qn)$ blocks have at least $n/(10q)$
useful advances, by counting the contributions of the other blocks.
In each such block take the cut just before its first useful advance
as an anchor. We count these distinct anchor configurations.

## Adaptive tests from one anchor

Name its heads in increasing order $`U,V,W`$. For the next $n$ instructions
the order cannot change since each gap decreases by at most one per
instruction. In particular $V$ supplies all the remaining median advances
of this block. Fix the anchor placement, control and three current bits.
Let $`X,Y`$ be respectively the next $n+B$ bits strictly after $`U,V`$,
where

```math
B=S(S+K+1),\qquad 2^{2B}=O_A(d^{1/8}).
```

These are disjoint parts of the old interval for large $d$. For counting
its possible contents they are independent uniform strings. The bits
beyond $W$ can be chosen freely.

Use the independent-stream graph with vertices the control and three
current bits. Each move retains stationary bits and freely chooses the
new bit for each advancing head. Give it weight the advance of $W$ minus
that of $U$. A vertex admitting some gain at least $K$ admits one in
at most $B$ instructions. If there is no reachable positive cycle, erase
cycles. Otherwise follow a simple path to a positive simple cycle, losing
at most $S$ units, and repeat the cycle at most $S+K$ times. Fix one
short witness per productive vertex.

For each $`0\le x,y\le n`$ use only prefixes of lengths $`x,y`$ of $`X,Y`$.
Mark this cell if some path of length at most $n$ from the anchor
advances $`U,V`$ exactly $`x,y`$ times, using the specified bits and arbitrary
fresh bits for $W$, and finishes at span in $`[d-K,d-1]`$ in a productive
vertex. Select one path by a fixed order and take the required new bits
for $`U,V`$ in the fixed short witness from its endpoint. Pad each string
to $B$ bits. They form a forbidden pair at this cell.

If both matched the actual next bits, choose the fresh bits at $W$ to
realize the two paths. Neither of the other heads can reach the next
head's initial position in $n+B$ instructions. All stays and prior reads
are consistent. This reaches span at least $d$ within the prefix budget,
a contradiction even if the last instruction halts. Thus all marks avoid
the prescribed pairs.

Every useful advance from this anchor within the block gives a mark at
its two progress counts just before the advance. Indeed the current
signed difference of $W$ and $U$ is large and hence unbounded in the
future from this live vertex, by minimality of the chosen set. Project
such a continuation to the graph to witness productivity. This reasoning
allows the names to change order later.

## Long scans by the interior head alone

The marked points just obtained have different $y$ coordinates. To get
a matching we also need many different $x$ coordinates. We first exclude
a small set of anchor contents.

With $`U,W`$ stationary on prescribed bits, consider a segment in which
only $V$ moves, with stays of all heads also permitted. At the first
instruction moving $U$ or $W$ the segment ends. Call such a release
possible from a control and current $V$ bit if it occurs on some extension
of the $V$ stream. The graph up to release has at most $2q$ vertices.
Whenever release is possible, some simple route achieves it within
$2q+1$ instructions, using at most $2q+1$ fresh bits.

Under uniform new bits, the fraction allowing at least $s$ solo advances
and still admitting eventual release is at most

```math
(1-2^{-(2q+1)})^{\lfloor s/(2q+1)\rfloor}.
```

Indeed in each group of $2q+1$ new bits either release is already
impossible or at least one choice forces release before that many solo
advances. At the next cut after those advances the same test applies
to the remaining fresh bits. A stay never supplies a new independent
symbol. On the actual path release must eventually occur since all
positions tend to infinity. To see this last property, if a position
stabilized at a fixed value $z$, reaching span $d$ would need only
$z+d$ bits at the first hit, contradicting our assumption for large $d$.

Take $`s=\lceil H_q\log_2 d\rceil`$ with $`H_q`$ a sufficiently large
constant. Union over initial controls, current bits, the two parked
symbols and at most $n+1$ starting offsets after the anchor. We need
only the first $s$ new bits for any scan counted inside the block.
The fraction of anchors permitting such a scan there is $`O_A(d^{-5})`$.
When using this union one can restrict to offsets with $s$ further
advances possible within the block.

## Finish the count

At fixed $x$ between the first and last useful advances with that $x$,
the rear head stays put. The leader can advance at most $K$ times,
since the span starts at least $d-K$ and stays below $d$. Outside
the exceptional set, the intervening at most $K+1$ solo scans contribute
fewer than $s$ middle advances each. Allow also simultaneous leader
advances and the last useful advance itself. At most $(K+1)(s+1)$
useful advances have that $x$. Selecting one per distinct $x$ therefore
gives a marked matching of size at least

```math
r=\left\lfloor\frac{n}{10q(K+1)(s+1)}\right\rfloor .
```

Apply [the two-stream count](matching.md) to the independently chosen
old blocks at this placement. The fraction avoiding hits with this
many disjoint marks is at most

```math
2B^2\exp\left(-2^{-2B}\left\lfloor r/(4B^2)\right\rfloor\right)
\le 2B^2\exp\left(-\Omega_A(d^{3/8}/(\log d)^4)\right).
```

Together with the solo exceptions this is $`O_A(d^{-5})`$. Summing over
the $`O(qd2^d)`$ possible anchor records before exclusions yields
$o(T/n)$ anchors. This contradicts the required block count.

Finally let $d$ be the greatest index with $`2T\le m`$. The bit prefix
can be extended to length $m$. By maximality,
$`\log_2 m\le d+(1-\delta)\log_2(d+1)+O(1)`$ and $`d\le\log_2 m`$,
giving the stated correction.

## Limitation

A gain of $K$ can cost order $qK$ fresh bits on each old stream. The
probability bound depends exponentially on that cost. At the unit cap,
the raw sum over unrestricted placements requires discarding low levels
down to about $`d-\log_2 d`$ before they are negligible at time $`2^d`$.
Our test with $K$ of that size need not save even a constant fraction.
This is a remaining quantitative gap after accounting for the two
asynchronous prefixes.
