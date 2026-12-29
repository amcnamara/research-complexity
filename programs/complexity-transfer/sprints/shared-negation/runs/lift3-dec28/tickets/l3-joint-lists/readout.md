# A signed decision for the whole mixed family

**Restricted upper.** Take the union $Q$ of **all** [mixed placements](banks.md) with the [reviewed size range](../l3-projected-budget/budget.md) for the data, series and parallel pieces, arbitrary compatible locations, any permitted $`D,J,e_0`$, any spanning trees there and any permitted guest tree on $K$. Include the original version with no parallel or series additions. Nothing about the number of unknown free edges or the simultaneous mask family is needed by the circuit. Define

```math
 U_Q=\uparrow(Q\cap U),\qquad V_Q=\downarrow(Q\cap V).
```

There is **one** raw decision $`G_Q`$ on $`(U_Q,V_Q)`$ with $`O(P^{7/2})`$ total gates and $`\ell-L+O(1)`$ NOTs. These are closures on all $P$ ports, including all possible extra permissions on every core and guest vertex on the positive side. They do not exhaust $`(U,V)`$. In particular, the [signed comparison](dense.md) cannot by itself force the midpoint by using only these two restricted obligations. The construction reads **no core ports** for its logic. The common rank implementation may count them. It receives no locations or flags as inputs.

## Two observations about an anchor

The guest here is the original subcubic tuple and tree graph. A physical anchor $a$ has one guest edge to its unit tree. Each of its other incident edges is a request to the core. Write $u$ for the guest incidence. All unused incidences in a specified star below are zero. Use every anchor, not just the selected ones.

**A second leaf.** Retain a guest edge in a graph if both its ends have some enabled star using that edge. The stars need not agree on anything else. Mark any vertex having an enabled star with exactly one one, on a guest edge. Define $`T_a`$ to hold if another marked vertex is reachable from $a$ in this graph. All of this is positive in the raw ports.

If a forced guest tree on $K$ uses an anchor, that anchor is a leaf. It can reach another leaf by the edges of this tree, so $`T_a=1`$, for an arbitrary unknown tree of any allowed size. Only the second leaf is needed. The same proof would work with an extra subgraph containing a second reachable mark for each of its used anchors.

In contrast take a **selected series or data anchor** in a base word. Its reachable guest vertices stay within its own piece, since no used guest edge crosses the piece. Unused slots, including omitted links, remain zero. Tuple vertices have zero or at least two active guest incidences by the two cycle coordinates. Tree interiors have even active degree. Other unit anchors of this piece have zero only. Thus the selected anchor itself is the only possible mark there. This proves $`T_a=0`$ even on every subword of that word. This proof would fail if a second unit activation with a lone guest edge were installed in the same active piece.

**Two types of unit demand.** Let $`D_v(x)`$ denote the binary span of differences of enabled stars at $v$, taking the span of an empty family to be zero. For each anchor ask whether in some region containing it there is an edge assignment with the following properties.

* At $a$ the assignment is the single unit edge one and no other edge one.
* At every other vertex in the region, the star belongs to $`D_v(x)`$.
* The assignment is zero off the region's internal **guest** edges.

Write $`I_a`$ for this OR of regional tests. The fixed unit at $a$ is imposed independently of its allowed stars. Check its support separately. Each test is monotone. For the regions one may intersect [the physical list](../l3-projected-budget/budget.md#two-outputs-for-the-whole-list) at `812d6c58bf954295bbc902deddfc45780f44b82a` with the guest, retaining singletons.

At any selected anchor on a base word, $`I_a`$ is precisely success of its task. A successful assignment is contained in a covering region. The other vertices of the piece have linear lists containing zero, so their directions contain their stars. Extend by zero even at unrelated nonempty or empty lists. Conversely any response restricts to that piece. For vertices outside its region use zero. Every crossing bit is zero at the piece, forced by its unused coordinates, and all vertices except the selected anchor obey the original linear lists. Thus the unit demand has a solution. In the parallel case the local equation $`u=h_i`$ at the selected anchor will be taken care of by its port test. Neither an external solution nor an unrelated direction can repair an internal failure.

## One output

Denote by $`z_a`$ the zero port, by $`l_a`$ the port on $u$ alone, and by $`p_a`$ the OR of ports on $u$ and exactly one request together. Take

```math
 G_Q=
 \left(\bigwedge_a(z_a\lor T_a\lor(l_a\land I_a))\right)
 \ \lor
 \bigvee_a (z_a\land p_a\land I_a).                              \qquad (9)
```

On a base word the second term holds exactly for a successful parallel choice. Only parallel anchors have a star counted by $`p_a`$, and they have zero as well. At a series or data anchor $`z_a=T_a=0`$ and $`l_a=1`$. The other anchors either have zero or are covered by the second-leaf proof. The first term therefore holds exactly for joint success of data and series. Equation (4) proves correctness. The output function is monotone, so every enlargement of a positive and every deletion from a negative is covered, regardless of which placement supplied it. This is also why overlaps of regions and of generated closures cause no ambiguity. No tree detector is trusted on arbitrary words of the full promise.

There are $`O(P^3)`$ binary gates for the transitive closure and all leaf tests. The $`I_a`$ queries have the same affine equations with fixed boundary conditions as the [reviewed regional tests](../l3-review-projections/review.md) at `e19221cea2f5b9a84a12e56f9555f32cd008740c`. Omitting equations at the anchor and fixing individual edge values changes neither their monotonicity nor the cubic signed bound on $`O(\ell)`$ ports. There are $`O(P^{5/4}(1+\ell))\le P^{3/2}`$ tests eventually up to constants. Use [the common count](../l3-projected-budget/budget.md#physical-circuit-cost), with local recursions, unary corrections and one flag tree, to obtain all those **answers**, not any chosen witnesses, at $`O(P^{7/2})`$ gates and the stated NOT count. The remaining ORs and ANDs fit that price. It is $`o(P^8/L)`$. If built with [the earlier pair](price.md#transfer-to-the-actual-residual) one includes these queries before decoding the same sum of ranks, keeping $`O(P^7)`$ total. A standalone circuit requires no value of that sum from outside.

This upper matches the restricted lower up to an additive constant. Fix one [mixed placement](banks.md), set all parallel permissions to bottom and all series permissions to top. The $s$ independent data tasks are the only variables. A signed separator at the cap needs $`2^k\ge s+1`$ by the ordinary successive task comparisons with the [shared guard](signed.md#proof). All comparison columns and rows belong to the two generated closures, even inside $`Z^\dagger`$.

## Two adverse tests in the actual disagreement

Here are explicit reasons that (9) cannot simply replace $G$ in the full receiver. Both examples can also keep the [joint choices](joint.md). Use a tree $K$ of at least three guest vertices avoiding anchors, and a distinguished unused anchor $a$. Such trees may grow linearly, since guest anchors are leaves and the guest has linearly many nonleaves. Elsewhere unused allow just zero.

* **Missed positive.** Set a single request from $a$ to one at both ends, keeping just the corresponding singleton stars and the coherent tree on $K$. This is a row. The anchor has no unit edge in use, no zero and no path to a second mark. No anchor has a star with both its unit and a request one. Thus (9) is zero. The row witnesses every primal test, and the homogeneous obstruction on $K$ gives $`A^\dagger=0`$.
* **Passed negative.** On the cubic core count all internal edges except a hidden set $J$ chosen by [the crossing argument](joint.md#one-choice-of-free-edges-against-all-systems). Allow the omitted bits freely, keep every request zero, and require even counted parity except for one odd vertex in the counted giant. Leave the tree on $K$ and put zero at the anchors. Summation is inconsistent and the affine offset argument gives a word of $V$. Every $`z_a`$ holds. The moving-defect proof is unchanged with $D$ empty, no attachment or request and the odd vertex as source. Here one need not find an edge to $D$. The large components and mask estimate use fewer deletions. Thus the word survives the primal and joint tests, and the same tree prevents a positive certificate.

In particular the first failed implication is that success or failure of the anchor test decides a general residual word. Neither implication holds. It is the **use of the two kinds of anchor in (4)** that makes this restricted decision possible.
