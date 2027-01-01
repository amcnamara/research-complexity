# Separating three mask contributions with uncertain pair readings

**GROUP · [slack](../../../../../../OBLIGATIONS.md) · local lemma for the [direct mixtures](../../../../MODEL.md).** All comparisons in this note use the run at `3f3376a4f86bde944fa91a25a657cf7ba607685d`. The purpose is to replace the two-addition sign lists of [OUTER](../om-outer-blends/blend.md) inside its terminal lift. The observations below will be linear readings of the given mixture. Nothing in the list of expressions depends on its representation.

## A finite list with margins

In one part of at most $k$ labels, write $`a_i^h`$ for the membership bits of three added masks, of masses $`w_h\ge0`$ with sum at most one. Allow zero masses. Suppose the readings $`d_{ij}`$ satisfy

```math
 d_{ii}=0,\qquad
 \left|d_{ij}-\sum_{h=1}^3 w_h |a_i^h-a_j^h|\right|\le u,\qquad u\ge0 .
```

With a unit reading and these entries, there is a **constant number of lists** of scores on the labels using $`O(k^2)`$ alternatives of maxima of linear combinations of earlier values and readings. Minima use negation. Except for masks of total mass at most $`104u`$, each positive mass has a list $f$ satisfying

```math
                    (2a_i^h-1) f_i \ge w_h/500
                    \quad\text{for every label in this part}.             \qquad (1)
```

Three copies suffice for distinct assignments. Even $u$ is unnecessary as an input. Only the existence proof uses the bits, the ordering of the weights and the error bound.

**Cuts by weight.** Order the three masses from smallest to largest. Call a cut before mass $m$ good if $`m\gt2p+8u`$, where $p$ is the sum of the preceding masses. Leave the prefix before the first good cut unassigned, or all three if none is good. At each failure the prefix sum increases to at most three times its former value plus $`8u`$. This proves the bound $`8(1+3+9)u=104u`$.

For each remaining mass $w$, take the last good cut up to and including its own index. Its leading mass $m$ satisfies $`w\le25m`$. Indeed each subsequent failure up to $w$ costs less than five times its immediate predecessor. There are at most two preceding terms, each at most that predecessor, which itself exceeds $`8u`$. Partition labels by equality of all bits in the suffix starting with $m$. There are at most eight classes. A constant list $`\pm1`$ works if there is just one.

Otherwise let $B$ be the least observed entry across classes. Entries within a class are at most $`p+u`$, and

```math
 B\ge m-u\gt7u,\qquad p+u\lt B/2,\qquad B/10\ge w/500 .
```

**Eight scalar tests.** Include the following values for each input table, with the displayed thresholds at each of the eight indices.

```math
 R_0=\max_{ij} d_{ij},\qquad
 R_{j+1}=\max_{a,b}\min(d_{ab},R_j-d_{ab}),\qquad
 T\in\{2R_j/5,3R_j/5\}\quad (0\le j\lt8).
```

Some $`R_j`$ lies in $`[B,2B)`$. Otherwise $`R_0\ge B`$, and whenever $`R_j\ge2B`$ the entry $B$ gives $`R_{j+1}\ge B`$. Include the next value $`R_8`$ for this argument. Take an observed maximizing entry $`D_j`$ for each index. Then

```math
 D_{j+1}\le R_j-R_{j+1}\le D_j-B .
```

But all observations lie in just eight intervals of length $`2u\lt B`$, around the eight subset sums of the three masses. Nine such separated observations are impossible. At the successful index use $`3R_j/5`$ below $`3B/2`$ and $`2R_j/5`$ above, either at equality. The result lies between $`3B/5`$ and $`9B/10`$. Thus $`s_{ij}=T-d_{ij}`$ has positive sign for equality of classes and negative sign otherwise, with absolute margin at least $`w/500`$.

**Assigning class names.** Fix an order of the labels. The score $`r_i=\min_{j\lt i}(-s_{ij})`$, with $`r_1=1`$, is positive exactly at the first label of each class. To indicate at least $h$ first labels among the first $i$ labels put $`C_{i,0}=1`$, $`C_{0,h}=-1`$ for $`1\le h\le8`$, and use

```math
\begin{aligned}
 C_{i,h}&=\max(C_{i-1,h},\min(C_{i-1,h-1},r_i)),\\[0pt]
 A_{i,h}&=\min(r_i,C_{i-1,h-1},-C_{i-1,h}),\\[0pt]
 L_{j,h}&=\max_i\min(s_{ij},A_{i,h}) .
\end{aligned}
```

Indeed $`A_{i,h}`$ marks the $h$-th first label, so $`L_{j,h}`$ marks membership in that class. Negation, minimum and maximum preserve the stated absolute margin and implement complement, conjunction and disjunction of the signs. For each subset of the eight classes include the list of maxima over that subset of $`L_{j,h}`$, using $-1$ for the empty set. Each suffix bit is constant on each class. This proves (1), including arbitrarily unbalanced masses and ties. The eight scalar tests and the scans for first labels and memberships cost $`O(k^2)`$ alternatives altogether. No choice of an attaining entry occurs in the expressions.

## Verification and comparison

The [earlier bounded-pattern argument](../om-descent/profiles.md) projects exact disagreement profiles, and [GLUE](../om-glue/patterns.md) uses exact low moment rank. Here the full mixture can have growing rank and small disagreements in the residual can be entirely hidden in the error. The prefix exception needs to be paid from the base loss. This lemma alone makes no claim about incidence cost.

[Scale.lean](Scale.lean) checks the eight-interval contradiction from the maximizing-entry inequalities, the three-failure bound, the adjacent-weight estimate, the cut and threshold margins, and the polynomial reserve inequality used for the stage losses. The signs, class scan, stage interpretation and cost are hand arguments. At trust zero all six declarations reported only `propext`, `Classical.choice` and `Quot.sound`. No independent review or priority claim.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-group-incidence
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Scale.lean")
```
