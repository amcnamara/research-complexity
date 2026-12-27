# Which pairs of columns can be exchanged?

Fix one admissible profile as in [the parent comparison](../sb-residues/faces.md#from-a-supplier-partition-to-permitted-types). In one axis a column is a symbol, with type the set of labels using it. Every tuple of types in the **other** axes gives a demand $W$ equal to their intersection. Every allowed column must hit every demand. Work with the full set of demands including any types retained only for future use. The operation below changes the allowed profile while preserving all its old choices in all axes.

## Exact two-column rule

Choose columns of types $S,T$. Preserve their combined load at every label. Labels in both or neither are fixed. Color $S\setminus T$ red and $T\setminus S$ blue. Ignore demands already meeting $S\cap T$. For each remaining demand choose a single red and a single blue label in it and join them. Include isolated vertices on both colors. **Flip any union of connected components** of this graph. Keep the new types in the profile together with the old ones. Both new columns hit every demand, since each selected pair still has opposite colors.

This describes **all** feasible reallocations of those two columns preserving the loads, as the choices of pairs vary. Indeed each remaining demand must contain both colors before and after the exchange. The two-by-two table of old and new colors occurring there has no empty row or column. It contains either both diagonal cells or both off-diagonal cells. Pick representatives from those two cells. They have opposite colors both times and the same flip decision. Do this in every demand, giving a graph for which the exchange is a union of components. The proof also allows arbitrarily many labels to change together. Operations on different axes must be made in sequence with the enlarged profile included in the later demands.

## Two necessary conditions on a persistent gap

Fix $q=2^b$ and a sufficiently large size in the [finite comparison](../sb-residues/faces.md#the-finite-comparison), with its threshold unchanged. Start with **any** actual layout minimizing width at that size. Enlarge its occurring profile to an inclusion-maximal admissible one by inserting allowed types until none can be added. This preserves the old layout. The enlarged profile is continuously optimal by the parent vertex separation argument, and still supports the minimum discrete width. Its families now contain every transversal of their respective demands. No uniqueness of this enlargement is used.

In a binding axis, a scalable type can carry positive mass at some local minimum. A tight group $C$ consists of labels attaining the common maximum throughout the optimal face and agreeing on every scalable type. Call a group large if $`|C|\ge2q+2`$.

**Scalable columns.** For any two scalable types disagreeing on a tight group, every witness graph above must put the entire group in one component. Indeed the two types have simultaneous positive mass by averaging. Reallocating an equal small mass of each by the flip preserves the optimum, so both new types are scalable. Splitting the group would contradict its definition. In particular a component that splits a group seen only at one vertex is an actual remedy for that coincidence. Equal whole copies of the two columns can be replaced when building the large blocks, or one can use the enlarged optimal face directly. This does not assert that one swap fixes every finite decoder.

**Exceptional columns.** In each binding coordinate take a bounded base list $B$ from the parent decomposition of the layout. Keep its length and all label loads on that list. Among lists with those data in the enlarged family, maximize

```math
\Phi(B)=\sum_{S\in B}\sum_{C\text{ large}} |S\cap C|^2 ,
```

counting occurrences. For every pair $S,T$ in the resulting list, every choice of witness pairs and every union $U$ of components, define

```math
D_C=|S\cap C|-|T\cap C|,\qquad
v_C=|U\cap C\cap(S\setminus T)|-|U\cap C\cap(T\setminus S)| .
```

Then necessarily

```math
\sum_{C\text{ large}}v_C(D_C-v_C)\ge0 . \qquad (1)
```

Indeed the flip lowers the first trace size by $v_C$ and raises the second by $v_C$, so the change of $\Phi$ is minus twice the sum. Every violation gives a strict improvement at unchanged width, and repeated improvements terminate by integrality. A local maximum under just these flips also suffices for (1). There is no assumption of connectivity of the set of all lists. The choice of the sum over groups avoids spending one group's gain by quietly dispersing another group.

## The residual test

If $Q\gt bK$, every such enlarged profile and choice of maximizing lists must still have a binding axis and a large group where the [parent trace condition](../sb-residues/traces.md) fails. Otherwise the parent lift combines the separate group arrays at width price, with no additional message. Thus there are at least $q+2$ incomparable traces on one group, each containing and excluding more than $q$ labels in the group. These traces all come from nonscalable types, and **every pair of the columns must pass (1)**. This is a necessary conjunction. It does not say that a blocked pair costs an extra bit.

For example, if the trace sizes agree in every large group for a pair, then each connected component is balanced separately on **each** large group, in every permitted witness graph. If only one group is large and the first trace there is smaller, a component with more red than blue there would improve $\Phi$. For a single large group of size six in the binary control, every intermediate trace has size three. Any four incomparable intermediate traces must therefore pass the component balance test on all six pairs. In particular a witness graph with a component containing just one distinguished label of the symmetric difference suffices to disprove this obstruction.

The threshold on incomparable traces uses [Vontobel and Ganesan, v1, Proposition 9](https://arxiv.org/pdf/cs/0508098v1#page=6). The parent partitions intermediate traces into inclusion chains. Missing positions on each chain are prefixes, and the ordered matrices supply simultaneous independence for up to $q+1$ chains. That result by itself leaves the sets of columns fixed. Here one can first change two columns using the actual other-coordinate demands, with the same load and the same residue. Similarly [Kopparty and Sha, v1, Theorem 3.6](https://arxiv.org/pdf/2410.22040v1#page=8) gives the iterated slice count used in [the price bounds](prices.md). A lower bound on demand size alone cannot replace the chosen pairs. Only their incidence decides the permissible cuts.

## Three adverse tests

* In the [two-index switch](../sb-residues/faces.md#why-a-single-optimal-vertex-can-mislead) each demand from the other three axes consists of the two labels of one block. The common left and right columns can therefore trade independently in any subset of blocks. This splits the apparent group and allows exactly the parent's choice of the two designated indices. The full optimal face records that freedom.
* In the [routing restriction](../sb-residues/restriction.md#which-omissions-can-occur), use the designated tests as demands. For a column omitting $C$ and one omitting a regular subset of $G_i$, take a nondistinguished label of that subset. Its pair with each label of $C$ is a required test. The whole group must move together. For two columns omitting $H_i,H_j$, the pair of distinguished labels $v_i,v_j$ is required, as is the pair of $v_i$ with each tag containing $i$ but missing $j$, and symmetrically for $v_j$. These forced edges connect the whole difference. The test detects both kinds of failure. Redesigning the other coordinate in the unrestricted square removes the restrictions.
* In [the 32-label control at four letters](locked.md) all six comparisons between distinct stars are forced. For stars at $i,j$, the other two stars give a red-blue pair each, and the two matchings missing the edge $ij$ give the two crossed pairs. Even arbitrary changes of the entire first axis fail with the other projections fixed. The product redesign succeeds.

[Recolor.lean](Recolor.lean) checks the two-color witness argument, the potential inequality and its zero-difference consequence. All three use `propext`, `Classical.choice` and `Quot.sound`. Run `python3 -B recolor.py` for [10,240 four-label tests](recolor.py), the forced binary restriction comparisons, six star comparisons and all 256 block choices. Connected components, the maximal profile construction and transfer through the parent face and array theorems are hand deductions.
