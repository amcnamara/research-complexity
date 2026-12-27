# Counting forbidden pairs with two independently advancing prefixes

Let $`X,Y`$ be independent uniform strings of $N$ letters each from an
alphabet of size $`k\ge 2`$. At each cell $`(i,j)`$, $`1\le i,j\le N`$, a
rule seeing only $X$ strictly before $i$ and $Y$ strictly before $j$
either does nothing or **marks** the cell and prescribes a pair of
letters. The rule can vary with the cell. A hit means both actual
letters equal the prescription. In the bipartite graph of marked
cells use the $X$ indices as columns and the $Y$ indices as rows.

**Claim.** For any nonnegative integer $t$, the probability of no hit
and a matching of size at least $4t$ is at most

```math
2(1-k^{-2})^t .
```

No measurability of the selected matching with respect to partial
exposures is required. In particular it can come from a trajectory
chosen using the full two words.

## Two counts on the same space

Put $`L=k^2-1`$. Each count assigns a nonnegative score equal to a product
of $N$ factors, with mean $`L^N`$.

**Rows.** Fix all of $X$, then expose $Y$ in order. Keep a set of
reserved columns, initially empty. Before revealing row letter $`Y_j`$,
if there is a mark in this row in an unreserved column, try the first
such column. All these marks and their prescriptions are known. If
the predicted row letter occurs, reserve the column and use factor
$k(k-1)$. Otherwise use $`k^2`$. If no trial was possible use $L$.
The conditional mean factor is $L$ in either case since
$`k(k-1)+(k-1)k^2=kL`$. Write $a$ for the number of trials and $s$ for
the number of reservations. The row score is

```math
R=(k^2)^{a-s}[k(k-1)]^s L^{N-a}.
```

**Columns.** Fix all of $Y$, then expose $X$ in order. Before revealing
$`X_i`$, check whether some mark in this column has a correct prediction
for its row letter. Use the first such mark if one exists, taking factor
zero for a correct column prediction and $k(k+1)$ for an incorrect one.
Otherwise take $L$. Again the conditional mean factor is $L$. If $v$
columns have some mark with correct row prediction, on **no hit** the
column score is

```math
C=[k(k+1)]^v L^{N-v}.
```

These scores are defined by separate scans. We do not condition the
second on any outcome of the first.

Every mark lies on a tried row or a finally reserved column, since on
an untried row every marked column was already reserved. A matching
therefore has size at most $`a+s\le 2a`$. Also $`v\ge s`$, regardless of
whether the two scans use the same row for a column. Consequently if
there is no hit and a matching has size at least $4t$,

```math
RC\ge (k^2)^a L^{2N-a}\ge [(k^2)^t L^{N-t}]^2.
```

Here $`k(k-1)k(k+1)=k^2L`$. At least one score reaches the indicated
threshold. Bound its upper tail by the mean divided by that threshold
and take the union over the two scores. This proves the claim, including
the vacuous case $`4t\gt N`$.

## Application to bits

For prefix lengths $`0\le x,y\le n`$, let a marked cell prescribe the
next $B$ bits on both streams. Supply at least $n+B$ bits per stream.
For any residue pair of $`x,y`$ modulo $B$, condition on the initial
skipped bits and group the relevant consecutive $B$-bit blocks into
letters of size $`k=2^B`$. Pad a shorter list by independent unused
letters to give both sides the same size. The policy for these cells
still uses only previous letters. A matching of size $r$ has at least
$`r/B^2`$ edges in some residue pair. Thus the probability of avoiding all
hits with such a matching is at most

```math
2B^2(1-2^{-2B})^{\lfloor r/(4B^2)\rfloor}. \qquad (1)
```

A long list of marks confined to one row need not give a small avoidance
probability. All prescriptions there could require the same row letter.
A supply of different indices on both sides matters.

## Verification scope

[Exposure.lean](Exposure.lean) uses `w` for $k-1$.
`PrefixPairs.local_sums` verifies the two sums of factors and the pairing
identity. `large_score` verifies the deterministic threshold implication
given the inequalities on the two scans. `tail_bound` counts the leaves
reaching a threshold in an arbitrary adaptive tree with bounded sum of
outgoing weights, here $kL$. Start with product one and divide the leaf
bound by $`k^N`$. The construction of the scans, cover property, conditioning
and residue argument are by hand. Running `lake env lean` from `lean/` on
this file with Lean 4.19.0 and `import Std` reports only `propext` and
`Quot.sound` across these three lemmas.
