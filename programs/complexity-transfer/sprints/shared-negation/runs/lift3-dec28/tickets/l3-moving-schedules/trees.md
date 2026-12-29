# Identifying the variables without knowing their sites or the port weight

**SPREAD · candidate for reuse.** Take the [host and costs](fusion.md) at `d0d9a4dd08e764bf50db06a1d90981dd4a2d43a0`. Use exactly the [physical wiring of the independent switches](../l3-observation-height/installation.md#on-the-actual-tuple-vertices) at `8c2d4153be33dd8b698a969d387994443207328f` inside a piece of the [coupled sweeps](../l3-many-levels/switches.md) at `6019a442661ab3bfafdf0c42a2b4e06ecddbceee`. Retain arbitrary simultaneous address translations, including the uniform translations used to couple the initial rows. Assume the specified minimal copying subtrees, single free internal endpoint for a one-leaf copy, three-incidence parity interiors, and singleton data off the active system.

Count a used equality cell tree once, including a channel, bridge or single copy. Count a used equation tree twice. Call their sum $a$. It ignores path lengths within the individual trees, the number of coefficient leaves, and the raw enabled port weight. Given **only the piece and this sum** one positive flag of cost $O(P^3)$ changes on every moving deletion and no fixed deletion there. In particular assignment of labels to banks, switch sites, the orientations, shapes, spaces and active nonswitch weights may change after the circuit is given, subject to that sum. No layout identifier is a runtime input.

This gives a simultaneous obstruction for a collection of piece and sum pairs even if candidate pieces overlap. For $`h\in\{\ell,\sqrt\ell\}`$ a single scalar of height $`\Theta(P/h)`$ and positive cost $`O(P^4/h)`$ handles $`O(P/h)`$ pairs. If a linear number of times are assigned to covered pairs, the summed positive discrepancies are linear in **every** such schedule. Its actual grid loss is **zero**, and a full decision including production fits $P^8$. The counting condition on pairs is substantive.

## Why a cell tree can be read on this slice

Keep the actual fixed [trivalent trees and labels](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#split-the-degree-once) and [split links](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/review.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`. A cell tree has bounded size independent of $P$. Use only its private interiors for this calculation. Set missing interiors outside the piece to fixed zero singletons. Active wiring needs all nonconstant interiors inside the piece. Sum two positive flags on each tree.

1. Some interior has at least two ports.
2. Some interior has at least three ports.

On the allowed tests this is zero on an unused tree, one on a copying or transmission tree and two on a parity tree. The count is independent of switch settings and translation. On other inputs it is still monotone. At equality of the total with the proposed $a$, every individual flag has its other sign available by taking threshold $a$ on all flags except itself.

**At each of the three states the full allowed interior configurations form an antichain.** For zero and two every interior has a prescribed list size, respectively one and four. In state one each nonconstant interior has a pair of tuples. Their difference gives exactly the incident edges of the copying subtree at this interior. This includes a single varying incidence for the free endpoint of an isolated copy. At any interior with two ports, passing to an allowed larger configuration of the same state must preserve both tuples, hence this set of edges. A connected larger copying subtree cannot reach any extra edge. Start at an old varying interior and follow its path to any proposed new edge. The first new edge would have to leave a vertex already touched, with no change possible there. Leaves are terminal. Every remaining interior has one port on both words. This proves equality. The argument uses neither a predetermined bank assignment nor uniqueness of the roles on inactive labels.

At each state enumerate the allowed interior tables and match by AND of present inputs, gated by the two signed state flags. The antichain makes this an exact match on the tests. For each desired bit and its opposite take the OR of matches giving that value. Even the inefficient enumeration has a constant price per tree on the fixed host. Separate states one and two are essential for this argument. A two-edge copying pair can be contained in a parity class.

## Reading the tuple leaves

Use tuples indexing physical vertices, with zero reserved as the dummy label. From the interior tables mark every leaf at which a **state-one** tree varies towards the leaf. This uses the actual incidence at its trivalent neighbor. In the parent wiring the marked leaves are exactly the following.

* A switch leaf has one nonzero label, the private variable index on the preceding cycle edge. Its copying tree also reaches its coefficient leaf.
* All other designated leaves have at least two nonzero labels and equate two varying incidences. These include a coefficient leaf, since the variable side is a copy even though the equation side is a parity tree. Channel paths and their bridges also have this property.

Every remaining tuple list is a singleton. In particular an unused leaf of a parity tree can have variation towards it from a parity interior alone, which is why the state-one qualification matters. The switch site and its variable incidence are now known. For every nonswitch tuple in the piece the exact list size, one or two, is known. To supply the opposite of a port test at known size $s$, take threshold $s$ on the other ports. Use the signed marks to select the proper tests. Translations preserve every classification.

On the piece ignore every switch list for now. Require the nonswitch affine constraints and project to the variable incidences at the switch leaves. It suffices to retain the cell-tree interiors and tuple leaves, with other incident edges free. Active equations and transmissions are entirely internal to that network. Extra pinned incidences can be satisfied by the translated baseline. This calculation reads **no core ports**. At a singleton projection, check that each projected bit occurs in some raw port at the corresponding switch, by a positive conjunction of disjunctions. In other cases return zero.

As in [the fixed-weight construction](../l3-many-levels/fixed.md) at `0af05d21e09a119396d1f5d0770c8e9510e2c4b9`, the unconstrained projection in untranslated coordinates obeys

```math
 y+\sum_i z_i e_i\in U_{\rm par}.
```

Here $`U_{\rm par}`$ is the contribution space, distinct from the positive closure $U$. Independence modulo this space gives a unique vector in both experiments. On the moving coset it is the indicator of the enabled switch set. Deleting the chosen enabled bit makes the conjunction fail. On the fixed positive space the zero vector passes before and after the deletion. Uniform translation relabels the forced addresses and their port tests together. This uses the [forced projection argument](../l3-observation-height/escape.md) at `3a60baa0cb214d27c2014763f1ae555378cd8f70`. The new recovery step avoids buying every individual data weight.

Let $A$ be the actual sum of the tree flags. Clip the computed conjunction $J$ to

```math
 [A\ge a+1]\ \lor\ ([A\ge a]\land J) . \qquad (6)
```

All circuit gates are physically positive. Both polarities in the interior computation are outputs of the stated positive tests. Use dual rails for indicator selection and elimination. The signed data determine the coefficients and all projection tests, and only positive inputs from the switch lists are used in the final check. No behavior is required on malformed certificates. For a piece on $n$ vertices, bounded cell sizes give $O(n)$ relevant trees. Computing all omitted-flag counts separately costs $`O(n^3)`$. Reconstructing the tables, signed local incidence data and positive switch checks costs $O(n)$, with the fixed alphabet constants. Row reduction retaining one solution and coefficients of free variables costs $`O(n^3)`$ using the same signed gates on the data. A projected coordinate is forced just when all its free coefficients vanish. This includes ordinary pivots, selection and fan-out. There is one flag per proposed pair, independent of how many layouts it covers.

## All covered times for one producer

Let $\mathcal C$ be the list of candidate pairs. Choose $`h=\ell`$ or $`h=\sqrt\ell`$, and $`|\mathcal C|=O(P/h)`$. At the [fixed seven-rank selector](../l3-many-levels/paths.md#fixed-comparison), use the scalar

```math
 B=\lfloor R/\lceil h\rceil\rfloor+\sum_{c\in\mathcal C} J_c ,
```

where $J_c$ means (6), $R$ is the exact sum of group dimensions, and $D$ is the number of crossing incidences. Every flag is monotone, so whenever one flag drops on a deletion the scalar must drop too. In a coupled schedule let $I$ be the set of times where the active piece and sum are in $\mathcal C$. The moving probability is one at these times. Even if a different overlapping flag changes on a fixed trial, equation (13) of [the two-chain calculation](../l3-many-levels/switches.md#two-chains-pay-for-all-scales) bounds the **whole** fixed expenditure. Thus

```math
 |I|-2C(H-1)\le \sum_{q\lt T}\Delta_q\le T , \qquad (7)
```

where $C$ bounds times per switch, $T$ is the exterior length and $H$ counts distinct values on a positive chain. This works for every schedule after seeing the circuit subject to the indicated coverage. In particular covering just the peak piece for every permitted choice suffices in the parent timing, since it is assigned all spare times, at least a constant fraction of $T$. The argument works unchanged with the [residual pin](fusion.md#a-sweep-wholly-inside-the-remaining-promise).

The full range is $O(P/h)$, and a positive sweep releasing all crossing incidences gives $`H=\Theta(P/h)`$. All thresholds are produced together in $`O(P^4/h)`$ gates by the flag prices and the quadratic unary counts including rank. For exact grid loss choose a crossing **core** edge. Such an edge exists since the cubic core is connected and of unbounded order while rank groups have bounded order. Use a positive with both ends pinned zero, a negative with opposite pins, internal addresses free, and all other crossing pins identical, released one at a time. The usual slope on this edge and the path offsets give the negative column. Both ranks agree, and no flag reads either endpoint. Thus $`F=F_0=\lceil(D-1)/7\rceil`$, even with optional rank postprocessing, by the nested positive representatives at every rank through $D-2$. The full decoder with $B$ supplied costs $`O(P^7)`$ jointly by [the grid price](../l3-grid-order/scalar.md#pay-for-the-supplied-code) at `e9c4e3a6bb7b548d62e651b4ce9a44e35429b736`. For the modified sweep the count $F$ here still refers to the full closures.

**Limit.** A bound on possible port weights is unnecessary. A bound on the number of pairs in this construction is still needed for the height guarantee. A linear family of distinct tree sums can defeat that particular budget. One must address unknown tree use itself, or find another means of combining the flags. Large discrepancies on a menu have no implication of a real saving for the unrestricted decision.

[Trees.lean](Trees.lean) checks comparable equal totals, propagation in a connected support and the opposite test at known cardinality. [trees.py](trees.py) checks 47,660 translated interior patterns and 340,908 comparisons on small trivalent trees. These include 13,696 strict transitions from copy into parity. A single copy state on the four-interior example permits interior weights five through eight. The tests allow independent local translations, a superset of the common ones. The physical installation and coverage claims are hand proofs.
