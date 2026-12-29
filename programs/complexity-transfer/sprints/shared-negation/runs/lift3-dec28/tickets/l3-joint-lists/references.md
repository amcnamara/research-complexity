# Joint corrections sound against every covering table

The [anchor output](readout.md) recognizes both generated closures together but can accept an actual negative of the residual. Here is a different use of simultaneous choices. It is **sound on all of** $V$. It covers the mixed successes under an explicit condition on the two trees, still with no locations or membership bits supplied. A [common adverse placement](trees.md) tests the necessity of varying the reference graph. Use the [same fixed comparison](joint.md#model-and-quantified-test) throughout.

## Which corrections are sufficient

For any raw word use the homogeneous equations

```math
 t_v=b\cdot s\quad\text{for every enabled star }s\text{ at }v ,
```

with a single bit $`b_e`$ on each edge, restricting to its four incidences at $v$ in the dot product. Every covering table supplies a solution with odd total of the $`t_v`$ by summing its offsets, as in [the earlier contribution test](../l3-minimal-faces/components.md#relations-sound-without-assuming-inconsistency). A corrected list at $v$ may contain any star $r$ for which we can prove

```math
 t_v=b\cdot r\quad\text{on every solution of the homogeneous equations}.     \qquad (10)
```

If a common edge assignment meets these lists, summing (10) cancels both copies of each edge, ruling out $V$. The assignment need not use enabled stars. This is a sufficient test with **no** assumption that a covering table exists.

One implementation uses the [reviewed regions and rank](../l3-review-projections/review.md). For each region, vertex $v$ in it and star $r$, ask for a binary vector on its internal edges, zero elsewhere. At every other vertex of the region it must belong to the direction space of the enabled stars. At $v$ ask for membership in the affine hull translated by $r$. Call the OR over regions $`C_v(r)`$. Use also the homogeneous version $`E_v(r)`$, translating the direction space by $r$ at $v$ instead of translating the hull. The same sum of dot products shows that $`C_v(r)`$ proves (10) and $`E_v(r)`$ proves $`b\cdot r=0`$. These tests include raw stars and differences of raw stars, using the zero vector. Impossible membership in an empty affine hull is handled as before. The direction space of an empty list is zero.

Join edge indices certified equal by $`E_v`$ at a two-edge star. Join an edge to a zero vertex when certified by $`E_v`$ at its unit star. Compute connectivity. Permit any flips in $`C_v`$ along incidences known to have zero slope. Every resulting star satisfies (10). All these output functions are monotone in the raw word. They are computable with a shared signed circuit. Individual queries use a constant additional factor in [the regional count](../l3-projected-budget/budget.md#physical-circuit-cost) at `812d6c58bf954295bbc902deddfc45780f44b82a`. Connectivity and the extra flips take $`O(P^3)`$ binary gates after the queries.

## Choosing the common reference

Fix a catalogue of graphs $F$ on the physical vertices, using physical edges. Each has arbitrary fixed default bits on edges outside $F$. Allow one common choice of all bits on $F$, requiring the resulting stars to pass the corrected lists. OR over graphs, without assuming an input specifies a choice.

For a supplied decomposition with at most $w$ vertices per bag, assign each vertex a corrected star respecting the default bits and impose literal equality on every edge of $F$. Use one table per bag, one state per joint star assignment, an OR by shared restriction when sending to a parent and an AND with all child messages at the parent. Each constraint is checked in a bag containing its arguments. This is exact by the connected subtrees of shared vertices. With $D$ total bags, vertex occurrences and assigned constraints across all graphs, the additional binary cost is $`O(D16^w)`$, including every attempted choice of graph. The one-bit corrections were computed once. For example $`D\le P^4`$ and $`w\le\lfloor\ell/2\rfloor`$ give total $`O(P^6)`$ and $`\ell-L+O(1)`$ NOTs. We charge the whole tree computation, even if the residual circuit would share part of it. The common rank can be combined with [the original pair](price.md#transfer-to-the-actual-residual) and the extra regional queries in (9) at $`O(P^7)`$ total. The correction circuit alone needs no flags from elsewhere.

## A full-side consequence

Consider a [mixed placement](banks.md) of the reviewed scales. Suppose one zero-default graph in the catalogue contains

* the used guest tree on $K$,
* the broadcast tree on $D$, and
* the active data and series request edges.

There is **no** condition on the location of the parallel requests, the counted paths, the free edges or the internal task wirings. In particular the corrected lists need not be joined on any of those edges. The following proves coverage of every enlargement of a successful word, with the whole negative side retained.

If all data and series tasks succeed, choose only the tree on $K$ to have bit one. At each data and series anchor, the response $`C_v(0)`$ is witnessed by its successful unit assignment inside a covering region, exactly as for [the local demand](readout.md#two-observations-about-an-anchor). All remaining chosen stars are enabled. This includes zero on every parallel anchor.

If one parallel task succeeds, $`E_v(r)`$ at its anchor for $r$ the unit **request** star proves zero slope there. Indeed use its successful guest assignment with the unit edge one and request zero. Adding $r$ at the anchor gives the enabled pair, itself a difference from zero. All other vertices in that task accept the assignment as a direction. There is a path of counted edges from the request to $`e_0`$ through the giant. At each intervening vertex both zero and the star using the two consecutive edges are available. Hence the two slopes are certified equal. This includes the case that the request and attachment meet at one vertex. Therefore $`b_{e_0}=0`$ is certified. No algorithm to select a path was assumed.

Now set the tree on $K$, the broadcast tree and all the data and series requests to one, all else zero. At the $D$ endpoint of $`e_0`$ this differs from the enabled broadcast star only on a certified zero slope. Elsewhere the stars are enabled, including every data or series anchor at $`u=0`$ and every core vertex outside $D$ at the zero star. This proves coverage in the second case. Monotonicity handles **all** additions, including those changing the two candidate trees.

The condition permits, for example, arbitrary supported subtrees of one fixed guest forest avoiding unit anchors and one fixed core tree. Include every anchor's one preselected request as a leaf edge of the latter. This union is a forest. The core traversal in [the placement](joint.md#placement-on-the-original-host) can always use a subtree of that known tree, without exposing which run was used. One may alternatively include all arbitrary connected guest trees of order at most $`\lfloor\ell/16\rfloor`$, one graph per tree, even if they touch anchors. For that alternative, omit the requests of any anchors on the guest tree, since they cannot be selected. A doubled walk gives $`O(P\ell\,4^{2\ell/16})`$ designs, each a forest with $`O(P)`$ bags. Both fit the indicated budget. No restriction on the total number of active edges of the input follows from this condition.

Thus this test may be ORed into $`A^\dagger`$ while retaining soundness everywhere. The [adverse tree](trees.md) shows that even allowing **all true relations** (10) does not let this catalogue method dispose of all mixed placements.
