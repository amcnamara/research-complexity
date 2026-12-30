# Which product readings preserve the cubic face?

On this [mixed dictionary](fibers.md), keeping all the bits, matching indicators and exits keeps every configuration distinct. That property determines neither faciality nor the cost of preserving a particular set of tied classes. For the cubic tests, **deletion of a single port product can destroy the face, but one sum of all port products preserves every one of the faces at once**. Here “at once” refers to one fixed observation map. Each graph and pinning has its own exposing direction.

## Faces and observations

Take the simple cubic graph and center assignment of [the original cubic face](fibers.md#a-cubic-face-and-all-its-completions). First set the forbidden matching and exit indicators to zero. This restriction is exposed using base coordinates alone. On it the variables are independent binary bits $`x_i`$ and one independent binary exit flag $`f_e`$ for the first end of each edge $e=(u,v)$. The other end has flag $`1-f_e`$. All other matching and exit coordinates are affine in the flags. Write

```math
 r_e=x_u f_e,\qquad s_e=x_v(1-f_e),\qquad c_e=x_u x_v
```

for the three relevant products per edge. Keep the base coordinates and **any fixed linear observations** of the mixed products, allowing bit-bit products too. Undesignated cross products are zero on this routing. Nonedge bit-bit products may be present and must be accounted for. Using XOR instead of product before measurement gives the same observation space modulo the retained singles by the [score formulas](fibers.md#exact-dictionary).

On every edge require $`x_u\le f_e`$ and $`x_v\le1-f_e`$. Optionally pin any subset of the edges by $`f_e=x_u`$, choosing the first end separately on each. Call the pinned edge set $A$. This defines a face before deletion. With $S$ a stable set, the number of complete classes over its indicator is

```math
 2^{|\{e\in E(G)\setminus A : e\cap S=\varnothing\}|}.
```

Use unordered endpoints in the intersection. Exactly those free edges have two possible exits, independently. For an additional score linear in the retained observations, at fixed $S$ expand it in these free flags. Only zero coefficients keep both choices. Sum the resulting counts over the stable sets tied at the top fiber value. This includes any retained bit-bit terms, which are constant at that $S$. Full discrete readings and the convex sets of ties follow as in [the fiber calculation](fibers.md). In particular there is one class per stable set exactly when every edge is pinned, as witnessed already at $S=\varnothing$.

## The coefficient test

Use minimization and zero for the desired score on the face. The image of the face is exposed **if and only if** there is a single linear combination of the observed products with these properties on the routed restriction.

1. Its coefficients on all bit-bit products of nonadjacent vertices vanish.
2. Write its coefficients on $`r_e,s_e,c_e`$ as $-a,-b,z$, respectively, with $a,b,z$ depending on the edge. Each edge satisfies its corresponding row for some free linear coefficient $t$ on that edge.

| Edge | Required coefficients |
|---|---|
| Unpinned | $t=0$ and $\min(a,b,a+z,b+z)\gt0$ |
| Pinned to first end | $\max(0,-b)\lt t\lt\min(a,a+z)$ and $b+z\gt0$ |

All base prices can be set separately. A choice of coefficients from different linear combinations for different edges would not suffice.

**Normalization.** Since bits and exits are retained, a binary configuration outside the prescribed list cannot be a convex combination of the listed ones with the same base vector. Thus a face exposing the image must be constant on all allowed configurations and strictly worse on every excluded one. On the routed restriction, modulo linear terms, the score is a sum of the product contributions just described. On allowed configurations, $`r_e=x_u`$, $`s_e=x_v`$, $`c_e=0`$. Every unpinned flag can vary by itself at the empty set, forcing its linear coefficient to be zero. On a pinned edge replace $`t f_e`$ by $`t(f_e-x_u)`$ and incorporate the difference into the free bit prices. Likewise use $`a(x_u-r_e)`$ and $`b(x_v-s_e)`$ for the two port contributions. The remaining constant and linear bit coefficients must vanish by testing the empty set and singletons. Each remaining nonedge coefficient vanishes by testing its two-element stable set. Thus exactly the following edge penalties remain, with $`x=x_u`$, $`y=x_v`$ and $`f=f_e`$.

```math
 a x(1-f)+b y f+zxy+t(f-x).
```

**Strictness.** Any one of the eight local states can be tested with all other edges valid. Set all other bits to zero and obey the other pins, choosing exits accordingly. This uses simplicity of the graph. If the local state is forbidden its penalty must therefore be strictly positive. For an unpinned edge the four violations give $a,b,a+z,b+z$. For a pinned edge the five give $t,a-t,b+t,a+z-t,b+z$. These are exactly the two rows. Conversely the same penalties have zero on every allowed state and positive value on every other state. Their sum exposes the desired set within the routing face. A face of a face is a face, or a sufficiently large multiple of the routing mask can be added on the ambient finite configuration list. This proves both directions, including ties. The test does not require an affine inverse on discarded nonedge products.

## Literal deletion

When the observations are a subset of the original product coordinates, the table simplifies.

* An unpinned edge needs **both** port products. The endpoint bit product cannot replace either.
* A pinned edge needs the first port product, and **either** the second port product **or** the endpoint bit product. With only the latter substitute take $a=2,b=0,z=1,t=1$. With both ports take $a=b=2,z=0,t=1$.

The following midpoint certificates give sharp failures even if every coordinate outside the indicated deletion is retained.

* For a missing port on a free edge, or a missing first port on a pinned edge, call that endpoint $u$ and write its own flag as $f$. Use the empty set with $f=0$ and the singleton $u$ with $f=1$. Complete all other edges legally for each support. Interchange just the two choices on this edge between the two configurations, including their row matchings. All coordinate sums agree except for the deleted product. The singleton now violates its port requirement.
* For a pinned edge missing both the second port product and the bit pair, compare the two singleton supports $u,v$ with the empty support and the adjacent pair. Complete **every** edge with flag equal to its first bit, also on the invalid pair. Every flag and row pair is then affine in the bits. Products on other edges depend on at most one changing bit, since no other edge joins $u$ and $v$. Only the second port product and the bit pair distinguish the sums. The adjacent pair is outside the desired image.

In each case a midpoint in the projected face candidate also has a decomposition using a vertex outside it. The same witnesses work after any further product deletions. In particular dropping the third products in the experiment destroys faciality **for all partial and full pinnings**, despite the affine inverse on the restricted three-port face where all designated products equal their bits. This extends the [unpinned witness](fibers.md#a-cubic-face-and-all-its-completions) with pins treated separately. On the pullback with all bit-bit products retained the second case can instead be repaired. Identifying the two ambient dictionaries would give an incorrect conclusion.

Literal coordinate retention therefore costs at least $`2|E(G)|=3m`$ distinct products for even one prescribed face in this family. The original list attains the count. This pricing concerns deletion with no mixing.

## One common linear observation

Take just

```math
 U=\sum_e(r_e+s_e)=\sum_{i=1}^m\sum_{j\text{ a port of }i}x_i y_{ji}.
```

Use the final expression on the entire ambient mixed hull. The first equality with the complementary flags holds on the routing face. The final expression uses the public port list, independent of the graph, center permutation, endpoint orders and pins. Use $a=b=2,z=0$ everywhere and $t=1$ exactly on the pinned edges. This works because the product part is simply $-2U$. The base part is $`6\sum_i x_i+\sum_{e\in A}(f_e-x_u)`$. These coefficients give a unit gap within the routing face. Indeed the whole penalty is nonnegative even off that face, by assigning two units of the own-port slack to each incidence and using one of them to absorb any negative pin term. Hence the unit routing mask can be added directly. With the two-port dictionary already available, just the **sum of the third products** is enough.

On every exposed face all designated products recover as the corresponding bits, and $`U=3\sum_i x_i`$. Thus the reduced observation map has an affine inverse onto the original three-port face, preserving all tied readings there, with or without pins. At least one product observation is necessary by the table. If the only nonlinear observation is one arbitrary linear combination and $m\ge8$ is divisible by four, universality over all the unpinned tests forces all designated coefficients to be nonzero of the same sign, and all bit-bit coefficients to vanish. Any pair can be made a nonedge by putting its labels in different four-cliques. On that graph a nonzero multiple of the observation is needed. Conversely same-sign coefficients with no bit-bit terms work for every pinning after choosing the sign and suitably small positive $t$ on each pin. Products identically zero on each routed restriction are immaterial.

The observation has $3m$ unit terms, range $0,\ldots,3m$, $O(m\log m)$ indexed bits and $O(m)$ additions on the full list, or $m$ terms for the supplement to two ports. The cost is for a fixed linear reading. A single loop does not report this sum. All physical readings and their [locality costs](geometry.md) are unchanged. No approximation, randomization or coefficient coding is used.

The [rank](rank.md) and [stretched direction](stretch.md) arguments still apply to the hull retaining the base and $U$. On stretched sections fix inactive bits to zero first, so those terms vanish. The bit pins and private matching coordinates are retained, the same affine sections are exposed, and the sets of cover classes over them are unchanged. The common bipartite addition projects linearly to this hull's ambient space with the same polynomial bound. For any normal exposing exactly a displayed section there, the pullback exposes exactly the original section because all binary configurations remain distinct and identifiable by base coordinates. Thus the tied parallelotope test still passes for the projected addition. This transfers a necessary condition and its adverse example. It gives no upper bound on representing the full hull or its support difference.

The aggregate does lose information away from these faces. On two independent fair bits let their third flags equal the first bit and the complement of the second. Compare with complementing the first instead. Use an idle third label for every alternative exit and all unused rows. The two mixtures have identical two-port means and identical total third product, but the two separate third-product means exchange $1/2$ and zero. Even all bit-bit means agree. This is consistent with [COMMON's lower bound for arbitrary label prices](../one-host/width.md). The sum in the unpinned case follows directly from the slack in [the experiment](../../../../EXPERIMENT.md#three-interactions-per-bit). The exposed-image criterion and partial-pinning comparison specify its limits.

## Verification

[Ports.lean](Ports.lean) proves the two local coefficient equivalences for arbitrary real coefficients and the common choice. All three declarations use `propext`, `Classical.choice` and `Quot.sound` under the [pinned Lean command](rank.md#verification) with `Ports.lean`. Global normalization, the routing hypotheses and geometric transfers are hand proofs.

Run `python3 -B programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/local-classes/deletion.py`. The [check](deletion.py) tests the $1024$ routed configurations on four labels and all $729$ patterns of free and oriented pinned edges. It compares literal, endpoint-pair and aggregate penalties, checks every completion count and verifies $2916$ midpoint witnesses of each of the three types. It also checks $4802$ coefficient patterns and the two colliding mixtures.
