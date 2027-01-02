# Real coefficients with a changing destination

This is the comparison count used in [the joint lift](transfer.md#composing-one-residual-witness-with-comparisons). We count scalar positive parts. Linear forms, including sums on fixed index sets, use only equations. Every signal is globally continuous and positively homogeneous. The identities are required only on the specified input set. There is no lower bound on a nonzero input magnitude.

Take $n$ sources, $n$ destinations, and at most $n$ columns, padding with zeros. Source $i$ has nonnegative capacities $`c_{ij}`$ with **at most one** positive entry, and a vector $`V_i`$ with $`|V_{ik}|\le d_i=\sum_j c_{ij}`$. With
```math
                        O(n^{11/4}\log^2(2n))                         \qquad (1)
```
comparisons we can form every coefficient
```math
                      W_{jk}=\sum_{i:\ c_{ij}\gt0} V_{ik}.
```
Sources may share a destination. In particular capacities may be tied across sources. This applies to signed destinations too. Given a split of $`d_i`$ into two nonnegative parts $`p_i,b_i`$, at most one nonzero, multiply $`V_{ik}`$ by the indicated sign by replacing each of its two nonnegative parts $v$ by $`\min(v,p_i)-\min(v,b_i)`$ and subtracting. This costs $`O(n^2)`$ comparisons. We give the argument for one nonnegative part of all vectors. The other part uses the same proof.

## Equal thicknesses and sparse remainders

Put $`s=\lceil n^{1/4}\rceil`$. Sort the $`d_i`$ in decreasing order and take entries $`1,1+s,1+2s,\ldots`$, appending zero. Between successive boundaries $`U\ge L`$ there are at most $s$ strictly intermediate capacities. In this interval put $`T=U-L`$ and replace every scalar $v$, both capacity entries and vector entries, by
```math
                          [v]=\min(T,(v-L)_+).
```
Summing over intervals recovers the original entry. Within the interval let $`d=[d_i]=\sum_j[c_{ij}]`$ and $`v=[V_{ik}]`$. Split
```math
             a=\min(v,(2d-T)_+),\qquad b=v-a .
```
Both are nonnegative. When $`a\gt0`$ the source has $`2d\gt T`$. Also $`b\le\min(d,T-d)`$, since in the case $`v\gt(2d-T)_+`$ we have $`v-(2d-T)_+\le d-(2d-T)\le T-d`$. For $`T=0`$ both answers below vanish identically.

### The sparse part

Use the capacities $`e_{ij}=\min([c_{ij}],T-[c_{ij}])`$ for the $b$ terms. At most $s$ sources have any such capacity and they feed at most $s$ destinations. Choose once $`O(s\log(2n))`$ pairs of maps partitioning the sources into $`4s^2`$ boxes and destinations into $`4s`$ boxes. For every possible pair of active sets and each selected active destination $j$, one map pair separates all active sources and isolates $j$ from the other active destinations. Indeed independent uniform maps fail the first event with probability at most $`\binom s2/(4s^2)`$ and the second with probability at most $`(s-1)/(4s)`$. Repeat independently and union bound over at most $`(n+1)^{2s+1}`$ tests. Fix a successful list for this size. It now works deterministically for every row, column and interval.

For each map pair, each column and each destination box $B$ take the following sum over source boxes $A$.
```math
      \sum_A \min\left(\sum_{i\in A} b_{ik},
                       \sum_{i\in A,\ j'\in B}e_{ij'}\right).             \qquad (2)
```
Both arguments of each minimum majorize the actual contribution from $A$ into $B$. If active sources are separated, one active source per occupied box makes (2) exact for $B$. For each $j$ take the minimum over its containing boxes in the list and its own total $`\sum_i e_{ij}`$. Inactive destinations give zero. The specified pair gives exactness for active $j$. Even if many sources coincide, the cost is $`O(ns^4\log(2n)+n^2)`$ per interval including all columns, by counting one minimum per box pair and the final minima over maps.

### The remaining terms

Assign each source key
```math
                    K_i=\sum_{j=1}^n j\min(T,2[c_{ij}]).
```
Every nonzero $`a_{ik}`$ now has key exactly $`jT`$ for its destination. Other keys may be arbitrary within $`[0,nT]`$. Adjoin an empty record at every key $`(j+1/2)T`$ for $`1\le j\le n`$. Sort all keys by a fixed network of $`N=O(n\log^2(2n))`$ comparisons, using padding at $`(n+1)T`$. Orient each compared pair so its first output takes the smaller key. Keep the input keys of every comparison. The record values start at $`a_{ik}`$ and zero for the added records.

For completeness the usual [Batcher network](https://doi.org/10.1145/1468075.1468121) on a power of two suffices. Sort halves in opposite orders, compare opposite positions and recursively merge each half. After thresholding at any level the upper entries form a circular interval before the merge. If their count is at most half, the lower half becomes empty of upper entries and their projection in the other half is a circular interval. Otherwise use the complementary argument with the lower entries. Induction proves sorting at every threshold, hence sorting over the reals. The merge takes logarithmically many parallel layers, giving the asserted bound.

Assume $`T\gt0`$. For input keys $`A,B`$ and values $`X,Y`$ in one column put $`\delta=T/(32N)`$ and
```math
 r=32nN(A-B)_+,\qquad
 M_r(X,Y)=X-\min(X,r)+\min(Y,r).
```
Send $`M_r(X,Y),M_r(Y,X)`$ to the two outputs. This preserves total mass and the interval $`[0,nT]`$. When $`A\le B`$ nothing moves. For $`A-B\ge\delta`$ it swaps the two values exactly. In the remaining case any portion staying or moving changes its associated key by at most $`\delta`$. In fact of $X$ the amount $`\min(X,r)`$ goes to the other wire, and likewise for $Y$. Following these splits through all $N$ comparisons, **every portion of positive mass** is within $`T/32`$ of its starting key. Equal keys need no tie rule beyond the displayed formula.

Now use the inclusive prefix sums of each column on the sorted wires. For a particular added key $`c=(j+1/2)T`$, all these prefixes on wires within $`T/4`$ of $c$ are identical and equal the mass through destination $j$. This follows from the half-unit margin, the drift bound and sortedness. All sums are in $`[0,nT]`$. We still need the result on a fixed wire for each $j$.

Traverse the comparisons backwards, applying the same two formulas to the new values with the saved $r$. If all outputs in a band of radius $R$ around $c$ have the desired value, all inputs in the band of radius $`R-\delta`$ receive that value. A straight or full swap follows its exact key. In an ambiguous inversion **both** outgoing keys are within $R$ of $c$ whenever either input is in the smaller band, and the formulas fix two identical values. The interval bound on the new values is preserved throughout. This argument applies to each $c$ at once. After all comparisons the remaining radius is positive, so every original added wire has the desired prefix. Difference successive prefixes starting at zero.

Sorting keys, transferring the values forward and backward and reading these differences costs $`O(n^2\log^2(2n))`$ per interval. With $`s^4=O(n)`$ and $`O(n/s)`$ intervals, the total, including sorting the original capacities and all clippings, satisfies (1). Even a very small nonzero destination weight never needs to be rounded to a bit.

## Verification and attribution

The classical ingredients are Batcher's sorting network and the small-universe splitter idea, for example the [introductory reduction of Naor, Schulman and Srinivasan](https://users.cms.caltech.edu/~schulman/Papers/splitters.pdf#page=1). The [sorting lift of Goemans, Theorem 3](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4) projects fixed comparator constraints to a permutahedron. Those comparisons alone give no rule for moving additional varying real vectors through ties. The split, clipped transfer and reverse reading above are deductions here. Priority is open.

[Transport.lean](Transport.lean) proves the capacity split, the range and conservation identities and the reverse induction step at a real comparison. All three axiom reports give only `propext`, `Classical.choice` and `Quot.sound`. [transport.py](transport.py) checks the displayed formulas using exact numerators, including all possibilities with at most two sources and integer capacities up to three, and larger examples through seventeen sources. It checks each chosen map list on every required support at the tested size. There were 1,058 vector-coordinate readings and 2,222 interval checks including 317 with nonzero sparse parts, 11 near inversions with transfer cap strictly between zero and $`nT`$, and 993 forward ties carrying positive mass. These are finite identity tests. The global induction, asymptotics and existence of the map lists are hand proofs. No fast generation of the map lists or uniformity of lifts is asserted.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-parabola-section
python3 -B "$d/transport.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Transport.lean")
```
