# A common law on failures of an intersection

**PRIOR · compare · candidate.** Consider a conjunction of checks on a single interior band of the [short-path supplier](https://github.com/amcnamara/research-complexity/blob/487445313c539bb2e769e060594e1c6f533e2ac6/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-reference-unions/paths.md#a-supplier-on-the-fixed-host). Every check has to accept all the required positives. Each can miss an arbitrary subset of the failures. There is one distribution of required negatives at one weight for which **any** rectangle excluding the positives on a balanced partition has exponentially small mass. This holds simultaneously across partitions of individual raw ports. Both the inputs to be balanced and the failures are fixed before any checks are given.

Use the [original experiment and installation](https://github.com/amcnamara/research-complexity/blob/487445313c539bb2e769e060594e1c6f533e2ac6/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-reference-unions/regions.md#fixed-installation). Keep the ordered split graphs, labelled matching, requests, split trees, all constants and the singleton charge on the first core vertex. At $`P=16v`$ require every superset $U$ of a coherent binary edge-address row and exclude every subset $V$ of a common two-entry edge table word with the prescribed parities. The remaining answers are free. Price every binary AND, OR and unary NOT once, including complements and shared producers. Raw ports, fan-out, wires, depth and constants are free. All decisions are exact and nonuniform. Write $`\ell=\log_2 P`$, $`L=\log_2\ell`$. On the all-owner direct cube $Q$, use the actual residual $`Z=\{F_-=0,F_+=1\}`$ of [the projected decisions](https://github.com/amcnamara/research-complexity/blob/487445313c539bb2e769e060594e1c6f533e2ac6/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md).

## Reverse the earlier equality test

On the [matching product](https://github.com/amcnamara/research-complexity/blob/487445313c539bb2e769e060594e1c6f533e2ac6/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-correlated-projections/raw.md) each edge can separately demand that its endpoint choices agree. An AND can detect any disagreement. To test the opposite orientation we need **agreement to be a failure**.

Let $J$ be a fixed simple subcubic expander on $`m=\Theta(P/\ell^2)`$ vertices for a sufficiently small multiplier. Use, for example, a smaller order of the socket family with constant expansion by cycle rounding. Put $`r=m+|E(J)|`$. There are two permissions per vertex and two per edge. In a binary space with independent units $`t,e_1,\ldots,e_m`$ take the respective columns

```math
 e_i+b t,\qquad e_i+e_j+b t,\qquad b\in\{0,1\},\quad ij\in E(J).
```

Test whether the permitted columns span $t$. A **double** at any position, meaning both permissions present, suffices by summing that pair. At weight $r$ absence of doubles forces exactly one permission per position. For that case the following are equivalent.

* The target is **not** spanned.
* There is a point $`x\in\{0,1\}^m`$ whose selected vertex bits are $`x_i`$ and whose selected edge bits are $`x_i+x_j`$.

Indeed any wrong edge bit gives a triple consisting of that edge and its two vertices summing to $t$. Agreement everywhere gives the functional taking $t$ to one and $`e_i`$ to $`x_i`$, vanishing on all present columns. Sample $x$ uniformly and enable its indicated permissions. Denote the resulting negative law by $`\mu`$.

### Physical placement and additions

Use [the signed sparse substitution](https://github.com/amcnamara/research-complexity/blob/487445313c539bb2e769e060594e1c6f533e2ac6/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-reference-unions/paths.md#encoding-the-left-side-of-1), with $`2r`$ variables and at most $`6r`$ matrix ones. Each permission is a separate physical raw port, occurring once. Its unary coefficient leaf permits zero unconditionally and one via that port. The rest of the system uses binary copies, parity and a common distinguished wire pinned to one. Three or more internal sites before routing per wire allow fixed alternating signs with at most one repetition, interrupted at both terminals. Ternary nodes exclude $111$ after signing. Thus every successful span test gives a coherent logical row whose one-edges are vertex-disjoint paths of at most two edges. Every odd solution yields an actual solution since the used local lists are affine and their binary marginals agree. Failure gives $V$. For any observed region a missed site on the long distinguished wire allows a repair joining the pin to the homogeneous zero system. Together with the anchor this puts all these words in $Z$.

Only $`o(P)`$ sockets are needed by elementary routing. Retain the unused zero tuples. With $D$ fixed ones, $N$ sockets, $M$ permissions and a fixed allowed margin $`\eta\gt0`$, take

```math
 D+N+\eta P\le a\le a+w-1\le D+M-\eta P .
```

Pad once on unused sockets to place weight $r$ at $a$. Every tested mixture of weight $r$ uses the **same** additions. One can repeat with any common padding of the right size, and at any weight in the band. Every extension in the band of a placed positive must also be accepted, even if it enables additional tuples on the layout. No upper construction for the supplier may impose a normal form on these additions. The lower test uses only a subset of this duty.

With [the separate minor premise and multiple copies](https://github.com/amcnamara/research-complexity/blob/487445313c539bb2e769e060594e1c6f533e2ac6/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-reference-unions/paths.md) one may instead use $`m=\Theta(P/\ell)`$ for a small multiplier. Only the elementary bound is used below.

## Arbitrary interleaving

Designate the single raw port of the zero permission at each **vertex**. A partition $`A,B`$ of all physical ports is balanced when both sides receive at least $`m/3`$ designations. Either side may know every value on its own input, including absences. A rectangle is the product of any two sets of side inputs. It need only exclude the required positives **inside** the test. It may contain other words at other weights.

Write $h$ for a fixed positive constant such that any balanced vertex cut of $J$ crosses at least $hm$ edges. For each rectangle $R$ as above,

```math
 \mu(R)\le (r+1)2^{-hm/3}.\qquad (1)
```

Group the represented points by their number of selected permissions on side $A$. Within such a group every mixture has exactly $r$ data ones. A conflicting mixture would be a required positive. Therefore every mixture has exactly one permission per position and satisfies every edge equation.

1. If the two ports at a position are split between sides, its bit must be constant in the group. Otherwise one orientation of an exchange produces a double. In particular mixing the $A$ part of point $x$ and the $B$ part of point $y$ uses the vertex bit of $x$ or $y$ according to the side of its designation. The same holds for each edge according to the side of its own zero permission.
2. Take a crossing edge with vertex $i$ designated on $A$ and $j$ on $B$. If the edge zero permission belongs to $A$, the mixed equation gives $`x_i+y_j=x_i+x_j`$. Thus $`y_j=x_j`$ throughout the group. If the edge designation belongs to $B$, the bit at $i$ is fixed instead.
3. Each vertex is charged at most three times. Thus the group fixes at least $`hm/3`$ independent bits of $x$. Its mass is at most $`2^{-hm/3}`$. Sum over at most $`r+1`$ side counts.

The same law works when the partition is chosen **per rectangle**, even after examining all circuits. In particular no bound assumed a fixed placement of the paired input ports on one side.

## Partial failures

Let check $j$ have any collection of rejecting rectangles with such partitions covering its actual rejected points, and let their number be $`R_j`$. They need only be sound rejections of positives on this test. Write $`\beta_j`$ for the mass of negative points rejected by this check. Set $`d=hm/3-\log_2(r+1)`$. Then

```math
 \beta_j\le R_j 2^{-d},\qquad
 \Pr_\mu[\text{some rejection}]\le 2^{-d}\sum_j R_j .\qquad (2)
```

In particular a correct intersection requires $`\sum_j R_j\ge 2^d`$. Under the law conditioned on rejection by $j$, a deterministic rejecting transcript that specifies one such rectangle has maximum probability at most $`2^{-d}/\beta_j`$ when $`\beta_j\gt0`$. Its min-entropy is at least $`d+\log_2\beta_j`$. The same conclusion applies to any specified subset of the failures of known mass. These estimates do not require one check to reject all negatives, any hypothesis on the frequency of high NOT words, or an observed projection. The size of a rectangle cover is a restriction on the form of a decision and is not a count of gates.
