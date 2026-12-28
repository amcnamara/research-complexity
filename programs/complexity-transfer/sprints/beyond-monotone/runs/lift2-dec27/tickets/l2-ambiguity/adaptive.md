# The switched examples themselves take one NOT

Keep the entire [physical routing with both arms](four.md#two-positions-for-each-occurrence) fixed. Allow **all** switch settings, all $F$ respecting the exclusions there, every $p$ satisfying (3), all allowed pin sets, and even arbitrary swaps of the two addresses of each host edge at both endpoints. No bits specifying these choices enter the circuit. In the [exact model](price.md) this whole family admits separation from $U$ with **one NOT** and $`O(P+tn^2)`$ binary gates. Here $`t=\Theta(P/\ell^3)`$ and $`n=O(\ell^3)`$, so the cost fits the literal eighth-power cap.

This gives a control for the [projection and bit obstruction](switches.md). It also explains the importance of a **fixed** catalogue there. A short circuit can use exponentially many different linear maps on different inputs. It does not have to maintain a bit announcing which variable cycles are still ambiguous.

## A single guard for dependent choices

Use the following elementary rule. At a choice among a fixed number of alternatives, have increasing bits $`M_i`$ for removal of alternative $i$. Form

```math
N=\bigwedge_i M_i,\qquad
Q=\bigwedge_{i\lt j}(M_i\lor M_j).
```

On a unique surviving alternative, its indicator and opposite are $`\bigwedge_{j\ne i}M_j`$ and $`M_i`$. Use these rails in any later two-rail computation, including the construction of later removals. Require the later circuits to be increasing as physical functions of all supplied wires. They need have the intended meanings only if all earlier choices are valid. Do this in any acyclic order.

Accept if **any** $N$ holds or if the AND of all $Q$ bits fails. This uses only one NOT for the entire sequence. If neither guard accepts, every choice is unique, so even dependent choices have their correct meaning by induction. If any choice is bad, the first bad choice suffices to make a guard accept. To apply this rule the negatives must have all choices valid. It is enough that on positives a failure of all guards leaves a sound final decision. No NOT is needed for the negative rails of the auxiliary Boolean operations on valid data. For example a selector between two bits uses two ANDs and an OR for the positive rail, and the same selection on the opposite rails for its negative rail.

## Read the layout

For each ordinary mark take the pair of possible occurrence sites at just its first occurrence. At each ask whether the slope pattern assigning one to both cycle positions and to the arm, and zero to the request, holds with **some** right side. The removal flag is an AND over the two right sides of ORs of violating ports.

* At the selected trivalent site the slope space is exactly the span of this pattern. That site is outside $B$ and cannot be pinned.
* At the unused site the two cycle positions are an equality wire of $R$. Outside $B$ its residual slopes have zero arm. Inside $B$ both other positions must be primary. Indeed a bridgeless vertex of the large component has at least two primary neighbors, and only those two positions remain. Any slope with request zero therefore also has arm zero. Pinning cannot enlarge this slope space.

Thus exactly one site answers yes. This is unchanged by address swaps, which affect only the constant right side. Obtain both rails of the switch by the guard rule. All membership bits of the active subdivision $R$ and its trivalent vertices now cost $O(P)$ binary gates, copying switch rails where needed.

We also need $B$ and one known primary edge at each of its vertices. Compute them before deleting $F$. By [the bridge estimate](four.md#where-to-carry-the-common-bit) the component and bridge splits are unchanged by $F$. A remaining vertex is outside $B$ precisely if it belongs to a connected set of at most $g$ remaining vertices with exactly one boundary edge. The forward direction uses the small side of a separating bridge. Conversely such a cut is a bridge cut, and its small side misses the large bridgeless component. For each vertex enumerate those connected sets in its radius-$g$ host ball and evaluate the tests with the decoded graph bits. All sizes and degrees here are bounded by fixed constants, so this costs $O(P)$ gates in both rails. The same holds for membership in the fixed-radius neighborhood of $D$ there.

For a core vertex in $B$ use any incident retained edge there, since $F$ only uses the exterior guest. For an exterior vertex in $B$ in the excluded neighborhood use any such edge for the same reason that $F$ cannot remove it. Outside the neighborhood use a request. A request that was a bridge to a small branch would put its endpoint within distance $g$ of a defect by the size of that branch. Hence this request is available in $B$. All choices can be deterministic first matches in a list of length four. These rules have computed an anchor at every active site without reading $F$.

## Recover the shared vector

Use the spaces $`L_u`$ of the decoded subdivision **before pins**. At $`u\in B`$ take the cosets of $`L_u`$ among slopes using the anchor. Remove a coset when every vector in it is removed for both right sides. Membership and the relevant constant-sized lists are specified by the earlier rails. For a uniform list of alternatives one may index cosets by their least four-bit element, declaring all unused indices removed. Outside $B$ keep just the zero coset by wiring. On each example the unique remaining coset is $`b_u+L_u`$ by [equations (3) and (4)](four.md#labels-and-the-affine-lists), even at a pin and under translations. Feed these choices into the **same guard**.

Here is how to recover the shared vector from those cosets using the smaller size bound in the claim. On incompatible inputs this computation need only return *some* shared vector. Define a total choice of one bit per edge throughout.

1. Read all edges outside $R$ directly from a coset representative at a prescribed end, since directions of $`L_u`$ vanish there. At a trivalent occurrence or an equality subdivision, every pairwise sum between used incidences is given by a representative. At each check vertex the sum on its three edges is given. Thus on a wire one knows the difference between its endpoint bits, obtained by adding the differences through the subdivision.
2. Start at a fixed edge on each variable cycle. Every other cycle bit equals its unknown starting bit plus a determined offset. Compute the offsets by a single traversal omitting the closing test. At each occurrence obtain the spoke relative to that starting bit by the same pairwise calculation. At a switch compute both possible routes to the fork and use the chosen one, giving arbitrary defaults to unused calculations. The two cycle sites themselves lie on the cycle for either switch.
3. Add the three parity equations of each check, accounting for the known wire differences. The unknowns in the result are exactly the five starting bits with multiplicities of the **original fixed list**. The switches changed offsets and routes only. In each piece this fixed linear map on $n$ bits is injective by [property 1](blocks.md#a-regular-incidence-list). Use a fixed left inverse applied to the determined right sides at $`O(n^2)`$ gates per piece. On consistent data this recovers every starting bit.
4. Substitute to obtain all cycle and spoke bits, then the internal check wires from the two end equations. Use the stored differences along each path. Where two calculations could be applied, take a prescribed one. Thus even if a closing relation failed on some other input, each edge has a **single** bit used at both ends.

All traversals have total size $O(P)$ apart from the indicated constant-matrix products. Every operation after the choice rails, including binary XOR, has constant binary cost per bit. No expansion of the set of switch patterns is used.

Finally, OR over enabled tuples to get the possible parities at each star under the recovered vector, using its two rails for the selection. Add these sets by the two-rail recurrence and accept if zero is possible. A supported row gives zero by cancellation for whatever shared vector the circuit returned. A word of the family gives exactly its true slopes, so every star has forced parity and the total is odd. Swaps cancel at the two ends. Both guards stay silent on these negatives.

## Effect on the literal budget

Open the unique NOT into two ranks and combine by [adding ranks](price.md#combine-before-selecting). This includes the **entire switched family** in the sharp upper alongside the original translated union, the two local charges and the [small projected forests](quotients.md). The added circuit and all selection gates use $`o(P^8)`$ physical gates. With the three lower premises the combined promise has the sharp packed budget. One can intersect the extra families with the requested $Y$ throughout. In particular the switched examples need no intersection, since they have just one witness.

The calculation uses identifiable occurrence pairs and the fixed check list. An arbitrary word with a unique odd pair need have neither. In particular this result does not give a low-NOT separator for the [single-witness promise](https://github.com/amcnamara/research-complexity/blob/1a7b346e5cdf2dd963bf4648e2371cca677893b6/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-unique/review.md) of the independently checked lower.
