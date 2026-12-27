# Where a saving below the logarithm would have to occur

The [logarithmic construction](logarithmic.md) attains the
**optimal order** for a class allowing arbitrary motion of the
measuring head but restricting the contents of a separated interval.
This refinement concerns all inputs under the same unit span cap
as [the lower bound](stretch.md). Fixed additive span allowance
is permitted on the lower-bound side.

## Count the records used in one component

Take any simple initial path of relative records on bits, with
the left marker permitted initially. Use exactly the stretches
$`S=[s,e)`$ of [stretch.md](stretch.md#paths-and-component-stretches).
For a fixed named order call it nonpositive in that component if no
cycle has positive weight for the front name minus the rear name.
Let $`n_S(g)`$ count the cuts of span $g$ in $S$ at which the actual
named order is nonpositive, breaking ties as there. Define

```math
W(S)=1+\max_{g\ge0}2^{-g}n_S(g).
```

This counts only records on **one** stretch. Different middle
positions count separately, even for the same interval and control.
There is a machine constant $C$ such that

```math
e\le C(s+1) W(S). \qquad (8)
```

To prove it, suppose the ratio on the right without $C$ is
unbounded. In the scale argument of
[stretch.md](stretch.md#a-scale-away-from-all-six-maxima)
replace the lower endpoint by

```math
L=\lceil\log_2((s+1)W(S))\rceil .
```

The upper endpoint remains $`\lfloor\log_2 e\rfloor-2`$.
Choose $d$ in the upper half away from the same six maxima, so
$`d\to\infty`$, $`4T\le e`$ and $`(s+1)W(S)=o(T)`$ for $`T=2^d`$.
In particular the test epoch starts after entry. At a nonpositive
cut the current extreme names have gained at most $8q$ in signed
difference since entry, by cycle erasure in the projection with
$q$ control states. Thus their span is at most
$`G_0=\lceil\log_2(s+2)\rceil+b+8q`$. There are at most

```math
\sum_{g=0}^{G_0} n_S(g)\le 2^{G_0+1}W(S)=o(T)
```

such cuts. This replaces the only count in that proof requiring
$`(s+1)d=o(T)`$. The bounded-gap test uses the distance to the six
maxima and the ceiling on alternatives through the epoch. The
positive-component test uses the two old streams, median advances
and eventual release through $3T$. These hypotheses all hold
unchanged. They give the same contradiction, proving (8).

Charge each outgoing transition to its starting cut. For a path
of $m$ instructions with $p$ requests and stretch family
$`\mathcal S`$, multiplying (8) with the bounded initial cost and
the request costs gives

```math
\log_2(m+1)\le C_1(p+1)+
   \sum_{S\in\mathcal S}\log_2 W(S),\qquad
|\mathcal S|\le8q(p+1). \qquad (9)
```

If span is unbounded there are such paths at every large $m$ and
each prefix is realizable at length $m$. Thus if every stretch
through that time has $`W(S)\le D(m)`$ then

```math
P(m)=\Omega_A\left(\frac{\log m}{1+\log D(m)}\right).
```

Counting all placements gives $`D(m)=O_A(\log(m+2))`$. In the other
direction a saving to $`o(\log m)`$ would force unbounded normalized
counts on individual stretches, even omitting every positive order.
Equation (9) also charges their frequency. An occasional large
value need not suffice.

## A local condition with a matching bound

Here is a sufficient condition for **constant** $W(S)$. Suppose
there are fixed integers $`H,k\ge1`$ with this property on reachable
bit cuts. When both adjacent gaps are at least $H$, at least one
of the two half-open adjacent intervals omits some binary string of
length $k$ as a contiguous factor. The side and the omitted string
can vary with the cut. The same calculation works if we require
the condition only on the nonpositive cuts of simple paths.

For a fixed placement with smaller gap $`h\ge H`$ the fraction of
all bit intervals which qualify is at most

```math
2^{k+1}(1-2^{-k})^{\lfloor h/k\rfloor}.
```

Indeed, split off disjoint blocks on the chosen side and sum over
the side and the omitted string. At fixed span and smaller gap
there are only constantly many named placements. Sum over $h$,
using the trivial fraction one for $`h\lt H`$. The convergent series,
the $q$ states and the $`2^{g+1}`$ closed bit intervals bound the
number of records by $`O_A(2^g)`$. Simplicity now gives the claimed
constant. Consequently **every unbounded machine in this class
requires $`\Omega_A(\log m)`$ requests**.

The upper construction belongs to this class. In ordinary steps
$`P,L`$ coincide up to a partial block. During growth and the history
test the two rear heads coincide up to a fixed decoding delay.
When $P$ is well inside the interval, inspect $`[P,L)`$. During
the proposal it consists of the checked initial writes and a
partial block. During the mirrored sweeps it consists of parts
of two framed rows. During solo rearming it is a suffix of the
verified final row. Apart from a bounded number of exceptional
and partially decoded blocks, each complete block has digit less
than $a-1$, so it contains a zero. This includes all work symbols.
Even a failing check can expose only a fixed additional fragment
before rejection. Consequently some fixed sufficiently long string
of ones is absent, uniformly in the width and in the correctness
of the attempt.

This gives an exact order within the stated condition, including
the undecidability examples. With unrestricted intervals (9) leaves
open the factor $`\log\log m`$. Any improvement of the construction
to sublogarithmic cost would have to allow both intervals to
contain every fixed short pattern at large separations. Merely
allowing many physical placements of a partly blank work tape cannot
give that improvement.
