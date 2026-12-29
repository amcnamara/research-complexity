# Choosing pairs across many cuts

**WIDTH · structural lemma.** Take disjoint nonempty finite groups of physical bits. A cut assigns each position to a first or second side. Write $`h_j`$ for the number of groups meeting both sides of cut $j$. The task is to choose at most **one ordered pair per group**, simultaneously for all cuts. Its first position is a row bit and its second a column bit. The signed imbalance $`b_j`$ is the number of row bits on the first side of cut $j$ minus the number of column bits there.

Let $`t_1,\ldots,t_q`$ be positive integer targets. In any order with

```math
 t_i+\sum_{j\lt i}(2t_j-1)\le h_i
 \quad(1\le i\le q),
 \qquad (1)
```

there is a single choice giving $`|b_i|\ge t_i`$ for every $i$. In particular if $`h=\min_i h_i`$ and $`q\ge1`$, the uniform guarantee is

```math
 \min_i|b_i|\ge
 \left\lfloor\frac{h+q-1}{2q-1}\right\rfloor .
 \qquad (2)
```

A zero guarantee is automatic. For a positive target $t$, the last cost in (1) is $`t+(q-1)(2t-1)`$. The test pays once per excluded integer on a previous cut, regardless of the number of times that cut splits a group. It does not require any pair crossing all cuts.

## How far is a feasible choice from a preferred one?

Take a finite list of slots. Slot $i$ has an alphabet $`A_i`$. A test excludes the zero set of

```math
 F_j(x)=c_j+\sum_i f_{ji}(x_i)
```

for arbitrary integer-valued functions on individual slots. Suppose an assignment $x$ passes all $d$ tests. For **every** preferred assignment $y$, some assignment still passes all tests and differs from $y$ on at most $d$ slots. Moreover we need only choose between $`x_i`$ and $`y_i`$ at each slot.

For $U$ a subset of slots let $`x(U)`$ take $x$ on $U$ and $y$ elsewhere. Put $`P(U)=\prod_{j=1}^d F_j(x(U))`$. Take a smallest $S$ with $`P(S)\ne0`$, which exists since the full set works. If $`|S|\gt d`$ then

```math
 \sum_{U\subseteq S}(-1)^{|U|}P(U)=0 .
 \qquad (3)
```

Indeed, expand the product. Each term uses at most $d$ slot choices, so some slot of $S$ is immaterial to it. Toggling that slot cancels its contributions in pairs. But by minimality only $`U=S`$ contributes to (3), a contradiction. Thus $`|S|\le d`$.

This is a direct application of [Alon and Füredi, Theorem 1, page 79](https://web.math.princeton.edu/~nalon/PDFS/Publications/Covering%20the%20cube%20by%20affine%20hyperplanes.pdf#page=1) ([European Journal of Combinatorics, 1993](https://doi.org/10.1006/eujc.1993.1011)). On the Boolean subcube indexed by $S$, the tests are affine forms. Their zeros cover every vertex except the full set. Complementing the coordinates moves that vertex to the origin. A form constant on the subcube has no zeros there and can be dropped. The alternating sum above gives a short proof for the exact version used here. The distance bound can be attained by requiring $d$ distinct binary slots to be one when the preferred point is zero.

## Two independent slots per group

Use two slots per group, each ranging over **all** its positions. Repeating the same position in both is allowed in the choice problem. It gives zero in every imbalance. Omit this group before forming the matrix. For each cut the contribution of the row slot is its first-side indicator and that of the column slot is minus its indicator. Replacing one slot loses at most one unit of any signed imbalance.

Induct on the cuts in order. For each earlier cut $j$ forbid the $`2t_j-1`$ values $`-t_j+1,\ldots,t_j-1`$ of $`b_j`$. Each exclusion has exactly the form above. They are jointly feasible by induction. Prefer a choice maximizing $`b_i`$ for the next cut. Each of its split groups can independently supply one unit, and all other groups supply zero. So its maximum is $`h_i`$. Keeping the old tests costs at most $`\sum_{j\lt i}(2t_j-1)`$ changes to the preferred slots. The resulting $`b_i`$ is at least $`t_i`$ by (1). Later changes may change its sign but must keep its absolute value at least $`t_i`$. This proves (1) and (2).

The independent slots matter. Replacing an entire oriented pair at once could lose two units. Requiring distinct positions during intermediate changes would couple the slots and invalidate the subcube argument.

## Three cuts with no opposite masks

For three cuts (2) gives $`\lfloor(h+2)/5\rfloor`$. To see the difference from the [two-cut choice](https://github.com/amcnamara/research-complexity/blob/2392e9e1f409c0037d816b05db27f1476da3b1aa/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-approximate-cuts/proof.md#a-common-diagonal-in-every-enabled-stratum), label bits by their three membership indicators. Groups using only masks $`000,110,101`$ can split on all three cuts without any pair crossing all three. If every group contains all three masks, a single group cannot contribute to every cut. Two such groups suffice to get imbalances $`(2,1,1)`$ by using the two nonzero masks as rows and the zero mask as both columns. Thus (2) is a sufficient guarantee and need not be optimal. In applications a group represents one independent fair bit copied to several positions. Discarding a group means summing all of its positions, preserving mass.

## Formal coverage

[Avoid.lean](Avoid.lean) proves (3) by expanding over choices of one summand per factor, then the distance statement, the unit-loss bound and the simultaneous construction. `CutAvoid.simultaneous` permits different thresholds when every nonempty subfamily has a possible last cut. Condition (1) implies this by taking its last remaining index. `CutAvoid.pairs` takes any family of actual two-sided masks with at least $h$ split groups per cut and proves feasibility whenever $`t+(q-1)(2t-1)\le h`$, using natural subtraction. The row and column may agree and then count zero. The passage from labels to groups and from chosen pairs to matrix rank requires separate arguments.

All nine checked declarations `cancel`, `alternating`, `repair`, `retain`, `extendRow`, `simultaneous`, `uniform`, `readPair` and `pairs` in the `CutAvoid` namespace report only `propext`, `Classical.choice` and `Quot.sound` under `#print axioms`. Replay from the repository root with the pinned Lean 4.19.0 and Mathlib build `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
base=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-many-cuts
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" ~/.elan/bin/lean --trust=0 -j2 -DwarningAsError=true "../$base/Avoid.lean")
```
