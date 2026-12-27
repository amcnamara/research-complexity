# The transmitting tree can itself be unknown

Use the [original host and witness model](tree.md#fixed-comparison). There is a single monotone preprocessing of all $P$ ports that does not use any transmitting tree, choice of source graph, packing, or address labeling. It preserves the exact global **affine** feasibility question, including on inputs off the separation promise. It turns each negative in the specified union into a word with a local odd component. The [region count](nets.md) removes the need to specify its location in advance.

## Affine lists and local support

Given $y$, take the binary affine hull of each enabled list. Keep an empty hull empty. This costs $O(P)$ monotone gates, for example by an OR over all odd subsets summing to each desired tuple, each term an AND of at most sixteen ports. Denote the result by $`\bar y`$.

A **global affine solution** is a common address using these hulls. Such an address exists exactly when $`y\notin V`$. A witness extends to the hulls and contradicts the address by summing. Conversely, if a hull is empty there is already an isolated odd component. Otherwise represent the hulls by affine equations. When they admit no common solution, combine equations to get zero left side and right side one, by separating the right-side vector from the column space. At each vertex sum its selected equations. The resulting coefficients of each edge must match at its endpoints, giving shared slopes, with odd total right sides. The [witness calculation](https://github.com/amcnamara/research-complexity/blob/17a9fb58ded087884bb27097a467809a4fcc1828/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/host.md#exact-negative-scope) also works on a region with the lists projected to its internal edges.

Starting from $`\bar y`$, delete tuples lacking a matching value at the other end of some incidence. Iterate in parallel to a fixed point. This is [arc consistency](https://www.cs.ubc.ca/~mack/Publications/AI77.pdf#page=8) with vertices as variables and agreement on a common edge as the binary constraint. Each update takes the old port ANDed with the matching ORs at its four neighbors. Every global affine solution survives. At each step a list is intersected with unary restrictions on binary coordinates, so it remains affine. The map is monotone as a function of the input. With at most $P$ deletion rounds the price is $`O(P^2)`$, using a fresh layer of gates per round.

### Optional long parity checks

One can strengthen the same iteration with a prescribed list of $q$ incidence masks. A mask selects a subset of incidences at each vertex. On adding the selected address sums there is either one uncancelled edge $e$, or no uncancelled edge. For a current list at each vertex form both possible parity indicators of its selected positions, by OR of the tuple bits of each parity. Sum these sets of bits across all vertices. For two partial results the indicator at $b$ is

```math
(a_0\land c_b)\lor (a_1\land c_{1-b}).
```

An empty set propagates emptiness. If $e$ is left over, allow at both ends of $e$ only the values in the computed set. With no edge left over, require zero in the set or discard every tuple. All actual common addresses survive by cancellation. These operations are monotone and intersect the lists only with unary constraints or emptiness. Include the checks in each round for $`O(P^2(1+q))`$ binary gates in total, counting the ANDs that combine all checks as well. The list of masks is fixed before the input, and no right sides or true labels are supplied. We allow $`q\le P^5`$ at the cap in question.

Write $A$ for the final operator with any such list, possibly empty. The proof gives

```math
A^2=A,\qquad A(U)\subseteq U,\qquad A(y)\in V\ \Longleftrightarrow\ y\in V.
```

Indeed the surviving lists are affine, still below the initial hulls and contain every global affine solution. Applying $A$ again starts from the same affine lists. The operator commutes with every edge translation, including for the optional checks. At each vertex the possible bits are translated by the sum of the selected swaps. Across vertices these translations cancel except for the swap of the one output edge if present.

## Why a whole part is sufficient

Fix **any** one of the original layouts for this argument only. In the original logical coordinates suppose $`D(y)\in B_\Pi`$. Aim to find an odd component in the preprocessed word using no slopes outside a single part.

The original mark at a transmitting site is computed on $y$. On an unmarked route every enabled root tuple has outgoing flag one, and every enabled tuple at each successive site equates the two relevant flags. These affine identities hold on the local hulls too. At a fixed point of the support deletions, any surviving tuple at the end of this route has matches all the way back, so its attachment value is one. Empty intermediate supports can only delete more tuples.

At a source leaf $u$ with $`D(y)_u`$ full there is nothing to check. Otherwise the route is unmarked and every enabled flag-zero tuple at $u$ projects to the zero source tuple. A flag-one tuple in its affine hull is an odd sum of enabled tuples, an **odd number** of which have flag one. Its source projection is consequently in the affine hull of $`D(y)_u`$. This proves for every leaf that

```math
\mathop{\mathrm{proj}}\nolimits_{E(H)} A(y)_u\ \subseteq\ \mathop{\mathrm{aff}}\nolimits D(y)_u. \qquad (1)
```

Take an odd component of the witnessing source slopes inside a part $S$. Its equations have no nonzero slope leaving the component and remain valid on its local hulls. Retain the slopes and right sides just there, putting zero elsewhere. By (1) this is a valid witness of $A(y)$ with odd component in $S$ on the host. The proof permits extra internal edges of the host, which simply get slope zero.

For any swap apply the same argument in the corresponding coordinates. Thus the conclusion holds on $`Z_G`$. It also holds for the larger union with **arbitrary** transmitting trees, attachments and sources on the fixed host, whenever they satisfy the same local decoder conditions and their relevant part fits the tested regions. One needs neither remoteness nor a specified original witness in this upper argument. The optional masks can all be omitted for these layouts.

For the [parity carrier variant](https://github.com/amcnamara/research-complexity/blob/ded5c640b9b81e1f0e050a75ca735938c3a088cb/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-remote/carrier.md#force-the-bit-only-after-adding-all-carrier-equations) include the one mask selecting both incidences of every internal carrier edge and the carrier end of the first request. Its check returns precisely the required flag, or emptiness, when all original carrier lists obey their indicated equations. Some violated carrier equation would have set the starting mark, yielding an entirely full decoded word, impossible here. The same propagation and projection proof now works after all swaps, even though plain matching need not recover the flag. A single list can incorporate up to $`P^5`$ different carriers along with any number of possible subsequent distribution trees. This extension uses the charged checks described above.

## Strict enlargements

The sets [with and without translation](tree.md#fixed-comparison) can be distinguished even on remote words.

* The word $`y^u`$ from [the sensitivity proof](price.md#a-family-of-sensitive-neighbors) flipped on the whole tree is in $`Z_2`$ but misses $Z$ since the original root alarm makes every list full. Flipping only the first tree edge instead gives a word in $`Z_T`$ outside $`Z_2`$. Applying the global flip to it restores the root but gives a disagreement at the next path site on every route.
* Take $u$ incident to a source edge and flip just that edge in $`y^u`$. Now the original flag-zero tuple at $u$ has a nonzero source projection. For any additional tree swap, keeping the route to $u$ unmarked requires the root edge unflipped and then every successive edge on the route unflipped, by equality. In that case the flag-zero guard makes the list full anyway. Every other source star is full. This is in $`Z_G`$ outside $`Z_T`$.
* Start the flag of $`y^u`$ **one vertex later**, making the original root full and requiring only outgoing one at the next vertex. Keep subsequent equalities and the same leaf rules. The shortened route to $u$ is a slope-one witness, with right side one just at the new start. A switch at each remaining path vertex satisfies all other stars, so every odd component uses a linear number of sites. The word is remote. Every translate of the original decoder marks the full old root. Yet the matching iteration removes every tuple at $u$, exposing a singleton obstruction.

All three comparisons use full host positives and the base definition of $Z$. The last word shows a proper enlargement even within $`Y_*`$. The [failure on the full closures](limit.md) is different from an off-promise error.
