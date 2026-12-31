# The exact coloring on a derivative

Fix a minimum graph as in [the brief](../../../../SPRINT.md), with $`M=G(m)`$ physical binary maxima, arbitrary depth, real signed affine maps, bypasses and sharing. It computes the maximum $`h_m`$ of the scores $`w\cdot p_m(x)`$ of all Boolean words, using all $`D_m=m(m+1)/2`$ singles and unordered pair coordinates. Bounded absolute error on *all* real prices suffices. Divide at $`tw`$ by $`t\gt0`$ and let $`t\to\infty`$. Every bias vanishes gate by gate. Use this exact homogeneous graph. The arguments through the witness transport do not need minimality.

**Claim.** For a genuine prefix and a generic ordinary bit fixing, use its **parent** table of globally dominated readings. Keep just the contact requirements of the full cells incident to the exposing price. The resulting compatibility hypergraph, including higher-order obstructions, gives exactly the child coloring. A child reading can be extended to a globally dominated parent reading using only the original prefix, including its strict gates. This is stronger than restricting a parent cover to get an upper bound. There is a version for arbitrary projections and orders below.

## The table and its invariance

Normalize maxima by linear bypasses to hinges $`y_i=[g_i]_+`$, each gap linear in prices and earlier hinges. Keep a downward closed prefix $H$ in any topological order. Include **all** raw linear readings. Use the [compatibility test (5)–(7)](../ir-simplify/child.md) at `b625ef5ca2cde3810d51a09794b83cf676cd1aaa`. For a target $h$ and vector of available features $`\phi`$ a reading is $`a\cdot\phi`$. Require it to be at most $h$ everywhere. A set of closed full-dimensional cells is compatible if one such reading equals $h$ throughout the set. Use a finite pointed common fan of linearity, adding orthants if needed. The ambient space below can also be a linear slice, with dimension and domination taken there.

On each full cell record the **pair of linear maps** for $`(\phi,h)`$. Call this its type. Agreement on one open subset is equivalent to agreement on every cell of that type by linearity. Any two choices of fan have a common refinement. An open subset of a full cell meets an open cell there, so the set of types is invariant. The same holds for types with some incident cell at a fixed price $q$. Indeed a closed cell containing $q$ is the union of its closed full-dimensional pieces, one of which must contain $q$.

The minimum number $`\tau`$ of compatible groups covering the types equals the chromatic number for inclusion-minimal incompatible subsets. It also equals the least number of readings with maximum $h$ globally. In any exact list all readings are dominated, and equality at an interior point forces a whole cell by linearity and domination. Raw vertex scores always suffice. Covering only a prescribed subfamily keeps the same global domination constraints.

**Subdivision test.** Before passing to types, any one minimal incompatible set can give arbitrarily many disjoint copies when the price dimension is at least two. Split each member into at least $N$ full pieces, for instance with hyperplanes through the origin meeting its interior, taking a common refinement. Each copy takes a different piece from every member. Each is still minimal by the type argument. Neither $`\tau`$ nor any gate count has changed. Even with one fixed parent circuit and price, choose an ordinary proper prefix in a minimum parent. It has $`\tau\ge M-|H|+1\ge2`$ by the maximum tree replacement. Thus this problem with the disjoint-edge test occurs on genuine cuts.

## What to keep at the center

Expose a face $F$ at $q$ and take a linear projection with $`P(F)=C_n`$, $`n=m-k`$. Put $`T=P^\top`$. For any signal $f$ write $`\dot f(z)=D_q f(z)`$ for the one-sided directional derivative. On the original price space, strict hinges pass the winning derivative and tied ones take a hinge. This follows by induction at each fixed direction, with the same graph for all directions. In particular $`\dot h_m=h_F`$ and $`h_F(Tu)=h_n(u)`$. Use just the following ambient space $U$ and decomposition $`z=e+Tu`$.

* Always valid is $`U=\mathbb R q+\mathrm{im}\,T`$ with $`e\in\mathbb R q`$. A vector $`Tu`$ constant on $F$ has $`u=0`$ since $`C_n`$ is full dimensional. So the sum is direct.
* If $`\dim F=D_n`$ and $q$ is generic in the relative interior of its normal cone, use **the full parent space**. Take $`e\in E=\mathrm{lin}(F-F)^\perp`$. Again the intersection is zero and dimensions add. Generic means avoiding zeros of all formally resolved gap rows nonzero on $E$, as in [the brief](../../../../SPRINT.md#expose-a-smaller-problem-and-eliminate-strict-comparisons). Fixing any specified bits leaves a face of this dimension because the omitted coordinates are affine functions of the retained coordinates.

In either case with $`v\in F`$ fixed, there are linear maps $`b_j`$ such that

```math
 h_F(e+Tu)=v\cdot e+h_n(u),\qquad
 \dot y_j(e+Tu)=b_j(e)+\dot y_j(Tu).                                  \qquad (1)
```

For the hinges, a tied gap has zero row on the space of $e$ under every resolution respecting strict choices. Indeed evaluating its resolved row at $q$ gives zero, and in the full-space case use genericity. Induct through the graph. Raw rows split linearly. A gap's shift on $e$ comes from the raw and earlier shifts. At a tie that shift vanishes by the resolved-row property, so the hinge contributes zero shift. At a strict choice the shift passes linearly or is zero. This verifies (1) even at persistent ties.

Use the original prefix features on $U$ for the parent table. The **star** consists of its types with a full cell containing $q$. On the child, use the raw readings and $`\dot y_j(Tu)`$ for $`j\in H`$. Strict derivatives need no new gate. The two tables have a natural correspondence between star types and child types. Locally one has

```math
            f(q+z)=f(q)+\dot f(z)
```

for all sufficiently small $z$ simultaneously, since the finitely many strict signs persist there. The full directional types are therefore exactly the incident types, with the same linear parts. Equation (1) identifies those directional types with the child types since the extra shifts are independent of the cell. This uses full cells in $U$, even when $U$ is a proper slice.

## Equality of compatibility, with the price of extending a reading

A parent reading dominated on $U$ and tight on a nonempty set of star types is tight at $q$. Its derivative at $`Tu`$ is a dominated child reading agreeing on the associated types. Conversely, take any dominated child reading. By (1), add the free raw correction in $e$ so the corresponding derivative reading $d$ on $U$ equals the child reading at $u$ plus $`v\cdot e`$. Thus $`d\le h_F`$ on $U$. Use exactly the same coefficients on **original** signals and raw readings to get $a$ with $`\dot a=d`$.

For each strict gate of the prefix write $`s_i=1`$ when $`g_i(q)\gt0`$ and zero otherwise. Form the one common nonnegative reading

```math
 B(w)=\sum_{i\in H:\ g_i(q)\ne0}\big(y_i(w)-s_i g_i(w)\big).
```

This charges **zero** additional comparisons. There exists a finite constant $`L\ge0`$ with $`|a(w)-d(w)|\le L B(w)`$ on $U$. Raw inputs have error zero. Linear maps sum bounds weighted by absolute coefficients, tied hinges are 1-Lipschitz, and a strict gate adds at most its own slack to the propagated bound. This covers reconvergent paths with no restriction on how large $L$ is. [Lift.lean](Lift.lean) proves this induction and the penalty implication.

```math
                a-LB\le d\le h_F\le h_m .                               \qquad (2)
```

Near $q$, $`B=0`$ and $`h_F=h_m`$. On any requested incident type the corrected reading agrees there, and hence throughout that type by linearity. This proves equality for every subset and gives

```math
   \tau_{\rm child}=\chi(\text{parent incompatibilities induced on the star}).
                                                                         \qquad (3)
```

Domination on the entire child is essential here. For example, local agreement without domination gives no first inequality against the face support. For a general higher-dimensional completion face, (3) uses the **slice** table. A minimum in the ambient problem need not be a minimum on that slice.

**Orders after substitution.** A genuine parent order induces an order on its ties. A new order after cancellations can keep a set $J$ of ties whose parent ancestors are missing. For (3) use the parent feature list of raw inputs, the $`y_j`$ for $`j\in J`$ and the individual strict slacks of **all** parent gates strict at $q$. Their derivatives are zero, so this does not change child readings. The proof of (2) uses the full graph to bound errors and the sum of those listed slacks to correct them. It works for any $J$. This feature list need not be available for the cost of a parent prefix. Apply parent minimality only to genuine prefixes. Charge the child for computing $J$ in a legal order, with all its inputs. Merely choosing an arbitrary subset does not supply such an order.

## Exact transfer of the obstructing tests

A witness is a finite signed sum $`\mu`$ of point evaluations, positive terms on the requested cells and negative terms anywhere, such that

```math
                          \mu(\phi)=0,\qquad \mu(h)\gt0.                  \qquad (4)
```

Here cells for a type may include their boundaries. The finite ray version is the linear alternative in [the previous proof](../ir-simplify/child.md#a-sufficient-bound-by-incompatible-groups). Decomposing evaluations into nonnegative ray sums in their cells gives that version. Conversely a ray witness is already of this form.

For a child witness, lift each evaluation at $u$ by the same linear rule

```math
        \delta_u\longmapsto \delta_{Rq+Tu}-\delta_{Rq}
```

with $R$ sufficiently large for the finite list. Then every original signal evaluates by its derivative at $`Tu`$, by homogeneity and local linearization. The first point for a positive term lies in the corresponding closed star cell, meaning a cell of the required type, by (1) and local linearization. If on a boundary use limits from its interior. The center belongs to every incident closed cell used, so either sign there is legal. This lifts even a finite family of tests simultaneously and preserves its evaluation matrix on the original gates versus their derivatives.

Conversely take a parent witness on incident cells, choosing the positive support on those cells. If starting with representatives elsewhere of the same types, impose contacts on incident representatives in the finite alternative first. Since $B$ vanishes on the incident cells when the fan also records the relevant strict signs, $`\mu(B)=0`$ and $`B\ge0`$ force it to vanish on the negative support as well. Use such a refinement throughout. All listed signals then coincide with their directional versions on the support by the error bound. On the positive side $`h_m=h_F`$, while on the negative side replacing $`h_m`$ by $`h_F`$ can only increase the discrepancy. Project $`e+Tu\mapsto u`$. The shifts in (1) cancel since the witness annihilates raw inputs. The result is a child witness. No independence on other gates is asserted in this reverse direction.

These are exact tests on one shared network. An incompatibility in some other price region, or in an ambient table with extra constraints outside the required slice, need not obstruct the child.
