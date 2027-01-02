# A directed reveal exposes a symmetric rule

DESIGN · [pin](../../../../../../OBLIGATIONS.md) · author candidate · [guard construction](guard.md) · [proof cost](simulation.md) · [Lean](Groups.lean)

## Local model

At a physical node with $S$ slots use nonnegative means $`H_a`$ and nonnegative symmetric pairs $`Z_{ab}`$ with diagonal zero, $`\sum_a H_a=S`$ and row sums $`(S-1)H_a`$. Write $`F(U)=1-H(U)+Z(E(U))`$. A terminal must certify $`F\ge0`$ for every cut. At an internal node the outgoing probability at label $a$ is $`H_a/S`$. Each positive edge has a normalized child of size $S-1$ with label $a$ absent. Allow splitting at the label. After pooling the pieces at any positive $a$, require

```math
 H^a_b=Z_{ab}/H_a\quad(b\ne a).
```

Reinsert $a$ with mean one and pairs to the others equal to their child means. Require the average reinserted pairs over **all** edges to be $Z$. The singleton average also recovers $H$ by the row sums. The parent loss is then the same weighted average of reinserted losses. On a miss this is the child loss, on a hit the sum of the other internal pairs. Hence safety propagates from the leaves, and every zero pair or absent label persists down each positive edge whenever both indices remain. There is no assumption on the orientation of $`H_a Z^a_{bc}`$.

The result below applies also to a shared invariant certifying this induction for arbitrary histories. Only the group cuts indicated below are needed locally at internal nodes. They hold because the original proof is sound. The final projected proof can instead check them explicitly.

## Full groups

Call a set $G$ full when its internal pairs are zero and $H(G)=1$. Then

```math
                Z(x,G)=H_x\quad(x\notin G).                            \qquad (1)
```

Indeed $`F(G\cup\{x\})\ge0`$ gives the lower bound. The sum over all outside labels is $S-1$ on both sides by the degree equations. Also any set with zero internal pairs has mean at most one by its own cut. Consequently a full group survives any outside reveal in **each** positive piece. Its internal zeros persist, the conditional mean of the group after pooling is one by (1), and each piece is bounded above by one. The same saturation argument applies to a group first made full by the guard.

## Which groups are full after the guard?

Use the [enlarged input](guard.md) and suppose the large root expands. Follow **all** pieces of the guard reveal. The blanks, dummies and both guard labels are absent after deletion. This follows from the prescribed pooled means and nonnegativity. For each original pair $ij$ the four cells of the register form a full group $`G_{ij}`$ because their pooled means sum to one and incompatible pairs are absent. The following are full as well.

* For every incident index $i$, an alternative group consisting of $`x_i`$ and the two cells in $`G_{ij}`$ that prescribe zero at $i$. Its pooled mean is $`h_i+(1-h_i)=1`$. The internal pairs are incompatible.
* The $r$ position groups of the independent copy and every singleton of compulsory padding. These have pooled mean one and no internal pair.

From now on follow **only data-label reveals** $`x_i`$. Every register, position group and pad stays full. Every alternative group for a label not yet revealed stays full, whether or not the data label has positive mean. These statements apply separately after splits. Compatibility zeros among the remaining labels persist.

At such a state retain just the data labels, using $`h'_i=H_{x_i}`$ and $`z'_{ij}=Z_{x_i x_j}`$. The disjoint full groups outside the data account for exactly $3d+r$ slots. Thus the projected size is $s=S-3d-r$. By (1), each data row loses exactly $`(3d+r)h'_i`$ in its row sum, yielding degree $`(s-1)h'_i`$. Its cuts are physical cuts. Previously revealed labels have mean zero. No list of their names is required to compute the projection.

## Why orientations agree

For any unrevealed $i$, the register $`G_{ij}`$ and its alternative share the cells prescribing zero at $i$. Apply (1) to each and subtract. The intersection of $`x_i`$ with any outside label equals that of the two cells prescribing one at $i$. For distinct unrevealed $i,j$, apply this to $`x_j`$. The cell prescribing zero at $j$ cannot contribute. The remaining cell $`c_{ij}`$ lies outside the alternative group for $j$ and has zero pairs with its zero cells. Thus (1) gives

```math
                      z'_{ij}=H_{c_{ij}}.                             \qquad (2)
```

In particular the projection averaged over the guard pieces is **exactly** the original $h,z$, by the guard singleton prescription.

For three distinct positive data labels define

```math
 t_{ijk}=Z_{x_i,c_{jk}}
        =Z_{c_{ij},c_{jk}}
        =Z_{c_{ij},x_k}.                                               \qquad (3)
```

The middle identity follows by using the register for $ij$ to describe $`x_i`$ against $`c_{jk}`$. Only the cell also prescribing one at $j$ survives. The other substitution uses the register for $jk$. This proves complete symmetry. Use zero on repeated indices or labels with zero data mean. In particular one need not read a register involving a previously deleted index to form a triple for an absent label.

**Actual child projection.** At any expanding state choose data label $i$ with probability $`h'_i/s`$, keeping every physical piece and its probability conditional on that label. Its projected child after pooling has means $`z'_{ij}/h'_i`$. By (2) **in each piece after the reveal**, for other distinct positive parent labels $j,k$ the pooled pair is

```math
 (z')^i_{jk}=H^{x_i}_{c_{jk}}=\frac{Z_{x_i,c_{jk}}}{h'_i}
                         =\frac{t_{ijk}}{h'_i}.                       \qquad (4)
```

The first equality uses the mean of the register cell after pooling, even if one of the two data labels disappears in some pieces. Both sides vanish in the required triple identity if either parent data mean was zero, by inheritance and our zero convention. No claim about $`H^{x_i}_{c_{jk}}`$ for previously deleted $j,k$ is needed. Thus the projected transition has a common triple.

Exact recovery follows anew at the smaller size. In the weighted reinserted pair $jk$ the two direct reveals contribute $`2z'_{jk}/s`$. By symmetry and the child degree at $j$, $`\sum_i t_{ijk}=(s-2)z'_{jk}`$, giving the remainder. Zero rows give the same equation trivially. This proves the parent implication simultaneously for every data reveal. The averaging in the physical proof is essential for inheritance of zeros, although the physical transitions need no symmetry.

## A terminal can supply one extra transition

A safe physical terminal along the selected paths projects to a safe data terminal. If $`s\ge3`$ we may also obtain a full symmetric step there, **without invoking any physical successor**. For positive $i$ use the same proposed means and (3)–(4). To verify the child degree for positive $`j\ne i`$, sum $`Z_{c_{ij},x_k}`$ over all remaining data labels. The register containing $`c_{ij}`$ has no internal pairs and all $3d+r-1$ other disjoint groups contribute $`H_{c_{ij}}`$ each. This leaves $`s H_{c_{ij}}`$ in the data rows. Both $`x_i,x_j`$ contribute $`H_{c_{ij}}`$ by (1) on their alternatives. Thus the remaining total is $`(s-2)z'_{ij}`$ as needed. The projected parent row sums give the child total mean $s-1$.

For any child cut $U$, discard absent labels and the deleted $i$. In a register involving $i$ choose the two cells prescribing zero there, forming a set $C$ of mean $`1-h'_i`$. They have no pairs with each other or with any $`c_{ij}`$. Use the physical cut

```math
                  C\ \cup\ \{c_{ij}:j\in U\}.
```

Its loss is

```math
 h'_i-\sum_{j\in U}z'_{ij}+\sum_{\{j,k\}\subseteq U}t_{ijk}
          = h'_i F^i(U)
```

by (2)–(3). Thus all children are safe, even if the terminal has no full law. The fixed terminal proof supplies these signs at once. There is no enumeration of cuts in the simulation.

[Groups.lean](Groups.lean) checks the degree saturation, propagation through a positive split, the single-register substitution, the weighted pivot cut identity and the sparse mass calculation. [guard.py](guard.py) replays the physical equalities on two different hidden laws and their mixture. The structural proof applies also to arbitrary safe choices with the stated equations.
