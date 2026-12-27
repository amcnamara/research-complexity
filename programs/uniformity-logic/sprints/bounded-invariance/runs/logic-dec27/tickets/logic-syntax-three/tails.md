# An exponential tail is necessary in the independent graph

> The later [unit theorem](unit.md) treats the remaining exponential
> case by using the rate in both directions.

**Candidate under `syntax`.** Suppose a [three-head machine](windows.md)
has unbounded span and satisfies the all-input unit cap, with any fixed
allowance. Take the simple live path of [placements.md](placements.md)
on bits. Its projection in the finite graph of control and three current
bits eventually stays in one strongly connected component $F$.
One may also take just the strongly connected subgraph of vertices and
edges traversed infinitely often, discarding a fixed prefix.

For some assignment of names $`U,V,W`$ as rear, middle and front, the
following must hold together.

1. The graph $F$ has a cycle on which $W$ advances more than $U$.
2. When $`U,V`$ have independent fair streams of fresh bits and $W$
   has freely chosen bits, the supremum of the gain of $W$ over $U$
   along finite paths in $F$ from any vertex has an **exponential
   upper tail**, as defined in [doubling.md](doubling.md).
3. For some fixed positive fraction of the first $`2^d`$ cuts along
   infinitely many $d$, the heads are in this order and the median
   advances. The minimum adjacent gap at these cuts can be required
   to exceed any fixed constant, with a common positive lower fraction
   for all fixed constants and sufficiently large $d$ in the sequence.

The quantifier in part 2 allows path choices depending on both entire
streams. The proof uses [doubling.md](doubling.md) to obtain **many**
forbidden continuations of logarithmic length in the alternative case.

## Dense forbidden sets in place of single pairs

In [matching.md](matching.md) allow a marked cell to prescribe an entire
set of pairs of density at least $`p\gt0`$ among the $`k^2`$ possibilities.
Write $`\gamma=p/2`$. A fraction at least $`\gamma`$ of the row letters
each forbid at least a fraction $`\gamma`$ of column letters, by averaging.
Call these row letters good for this mark.

Perform the same greedy row scan. At a trial reserve the column when
the row letter is good for the tried mark. Use factor
$`(1-\gamma)/(1-\gamma^2)`$ on reservation and $`1/(1-\gamma^2)`$ on other
trials. Untried rows have factor one. Each conditional mean is at most
one. In the column scan, on columns having some mark with good realized
row letter choose the first such mark. Give factor zero for a forbidden
pair and $`1/(1-\gamma)`$ otherwise. Other columns have factor one.
These conditional means too are at most one.

On avoidance the product of both scores is at least
$`(1-\gamma^2)^{-a}`$, since the number of columns scored in the
second scan is at least the number of reservations in the first, and
$a$ is the number of trials. The cover argument still gives $`a\ge 2t`$
on a matching of size $4t$. Thus for prescriptions on $B$ bits after
each of two prefixes, the residue argument yields an avoidance fraction
with a marked matching of size $r$ at most

```math
2B^2(1-p^2/4)^{\lfloor r/(4B^2)\rfloor}. \qquad (1)
```

The original integer check in [matching.md](matching.md) concerns the
single-pair version. See [critical.md](critical.md) for a later
strengthening and its formal checks.

## Work by the smaller adjacent gap

As in [weight-test.md](weight-test.md), set $`T=2^d`$ and $`D=d+b+1`$.
All of the first $T$ cuts and any continuations of $`O_A(D)`$ instructions
on bits from them have span at most $D$. Allow constants depending on
the finite graph. At large spans an ordered pair of current extremes
has a positive cycle for its signed difference in $F$, since otherwise
the difference is bounded along the path by cycle erasure.

The median advances at least $T/(4q)$ times for large $d$, by the
sum-of-positions argument of [deficit.md](deficit.md). For any fixed
bound on the smaller adjacent gap the number of cuts below that bound
is $o(T)$, by the per-placement count of [placements.md](placements.md)
and its low-level summation, since there are boundedly many such
placements per span. Thus by a subsequence and pigeonhole some assignment
has property 3 and hence property 1.

Suppose this assignment fails property 2. Fix a large power of two $R$,
and count the median advances in this order whose smaller adjacent gap
is in $`[R,2R)`$. Use

```math
J=\lceil 4\log_2 R\rceil,\qquad n=\lfloor\sqrt R\rfloor .
```

Those starting below span $D-J$ number at most $`O_A(R2^{D-J})`$
by distinctness, using only $O(R)$ placements per span. Count the
others as useful advances at this scale. Their order is fixed for
$n$ further steps because both gaps start at least $R$.

Divide the first $T$ instructions into blocks of length $n$, with a
possible final short block. Blocks with fewer than $`R^{1/4}`$ useful
advances contribute $`O(T R^{-1/4})`$ in total. In each other block
use the cut at its first useful advance as anchor.

## Gain from a marked prefix pair

At each anchor apply the independent-prefix test of
[deficit.md](deficit.md) within $F$. Fix the placement, control and
current bits. The next $n+B$ bits at each of $`U,V`$ are disjoint old
strings, with $`B=O_A(\log R)`$ chosen below. For each $`0\le x,y\le n`$
mark if some path of at most $n$ instructions in $F$ reads these two
prefixes exactly, on arbitrary fresh leader bits, and attains span
at least $D-J$ at its endpoint. Choose one such path from these
prefixes alone. All actual useful advances of this block from the
anchor onward produce marks.

From the chosen endpoint prescribe **all** pairs of next $B$-bit
blocks allowing gain at least $J+1$ within $B$ instructions in $F$.
By failure of property 2, the dichotomy of
[doubling.md](doubling.md) supplies $`B\le C_A(J+1)`$ with density
at least $`p=R^{-1/32}`$ at every endpoint for large $R$. Indeed choose
a sufficiently small fixed exponent there and round the time bound
up. Every such pair is forbidden by the cap. We can realize the two
paths together on a single word with a changed fresh suffix since
$`n+B\lt R`$. This includes a gain on the last move before a halt.

As in [deficit.md](deficit.md), an anchor allowing a solo scan of
$`s=\lceil H_q\log_2 R\rceil`$ middle advances within these $n$ steps
with eventual release costs a fraction $`O_A(R^{-5})`$ for large
enough $`H_q`$. A head cannot stay put forever on this path by the cap.
Outside this set, at any fixed $x$ there are at most $(J+1)(s+1)$
useful advances from the anchor in the block. Their $y$ indices are
distinct. We have a matching of size at least

```math
r=\left\lfloor R^{1/4}/((J+1)(s+1))\right\rfloor.
```

In (1) the exponential saving in the exponent is at least a constant
times $`R^{3/16}/(\log R)^4`$, so these anchors too cost at most a
fraction $`O_A(R^{-5})`$. There are $`O_A(R2^D)`$ anchor records before
these exclusions, and each accounts for at most $n$ advances. The
total number at this scale, including low spans and sparse blocks,
is therefore at most

```math
O_A(R2^{D-J}+TR^{-1/4}+nR^{-4}2^D).
```

Dividing by $T$ gives a summable bound over the powers of two with
vanishing tails. This contradicts property 3, proving necessity.

## Scope of the obstruction

In particular a positive probability of indefinitely returning to
bounded loss with both old streams progressing, as in
[doubling.md](doubling.md), rules out the required tail. So does any
slower than exponential decay of the gain probability, even when the
witnessing paths initially have no useful time bound. The remaining
case is an exponentially small gain tail **despite** the positive
cycle. That combination is possible on abstract independent streams,
for example a repeatable unit gain which must consume a prescribed bit
each time and cannot continue on the opposite bit. That example alone
does not have the dense one-tape trajectories required by the question.
The missing step is to exclude or realize this combination with those
trajectories.
