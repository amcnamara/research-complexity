# Fixing exceptional edges versus avoiding them at one input

There are several distinct operations here. The [unrestricted occurrence bound](chains.md) needs no exceptional sets at all when the original features have fixed arity. Here we compare specific avoidance methods and give two extensions where **only the features remaining after fixing exceptional bits** need have fixed arity.

Use the [native model](plant.md#model). For an original comparison let $H$ be the exceptional edge set. Bounding occurrences off $H$ counts also the occurrences in terms meeting $H$. If the bound $D$ is known only after *every* substitution on $H$, with inessential inputs removed and with original occurrences counted separately, then before substitution each nonexceptional edge is in at most $`2^rD`$ essential supports of original arity at most $r$. Indeed choose unbiased independent values on $H$. Each such occurrence remains sensitive with probability at least $`2^{-r}`$, by fixing the exceptional bits of a sensitivity witness. Take expectations. For higher original arity or redescriptions after substitution, use the separate arguments below.

Deleting every **term** meeting $H$ from the description is weaker. One hub $z$ can occur in every term $`z\land g_j`$. Throwing those terms away sees zero occurrences everywhere. Fixing $`z=1`$ restores an arbitrary sum of the $`g_j`$. Thus a bound based only on discarding terms gives no bound on residual occurrences. In particular a concentration of incidences on one edge by itself does not certify that the comparison becomes simple at every setting.

## What can one embedding avoid?

If $H$ is common and $`|H|=t`$, a data set of at least $`v^2/(v+2t)`$ vertices can avoid $H$ internally. Order vertices randomly and retain each vertex preceding all its neighbors in the graph of exceptional edges. The expected size is the sum of reciprocal closed degrees, giving this bound by Cauchy–Schwarz. Use a retained subset of size $u$ of the same parity as $v$, losing at most one vertex. Join it to a clique of $`(v-u)/2`$ vertices and isolate the rest. All exceptional edges are now fixed and the live graph represents ordinary native HC at order $u$. The clique threshold shifts by exactly the size of the added clique.

For $`t=O(v)`$ this gives linear order and therefore quadratically many data edges. The worst-case guarantee cannot stay linear when $`t/v`$ grows. A union of equal disjoint cliques of growing size $s$ on the exceptional edges, with $s$ dividing $v$, has $`t=v(s-1)/2`$ and permits at most $`v/s`$ vertices. This example attains the bound even for $`t=o(n)`$ at suitable sizes.

With different sets, a fixed data subset avoiding their union may have only one vertex. The $v$ center stars already cover every edge. By contrast if $`b-1`$ selected comparisons use at most $t$ exceptions each, at most $`(b-1)t`$ edges are excluded by their union at **this** certificate. It suffices in [the light-edge proof](plant.md) to have any fixed fraction $`\beta n`$ left jointly, even for overlapping sets whose sizes sum to more than $n$. One cannot simply choose a fresh embedding after the certificate is selected. That selection depends on the graph itself.

## A single fixing with a dense complement

**Claim.** Let one common set $H$ leave an edge set $F$ of size at least $`\beta n`$ for a fixed $`\beta\gt0`$. On the whole native cube take the [rank certificate condition](chains.md#precise-scheduled-form) for arbitrary heavier no inputs. Suppose that after fixing $H$, each comparison can be represented as a threshold of the [local scores](packing.md) on the remaining bits, at fixed arity $r$. The representation can vary with the fixing. It suffices to have this for the single fixing constructed below, which depends only on $F$. Then the same conclusion $`Kb=\Omega_{r,\beta}(n)`$ holds for $`b\le n^\xi`$ with the exponent in [the packing argument](packing.md). This permits arbitrary joint dependence on the common exceptional bits, subject to the original circuit charges.

Here is the construction, which preserves an adverse family of inputs while allowing a partial graph on the free edges. Take an $h$-vertex set with at least $`\beta\binom h2`$ free edges by averaging. Put $`\Delta=\lfloor\beta v/32\rfloor`$. Repeatedly delete vertices of free degree below $`\Delta`$. At most $`h\Delta\lt\beta\binom h2`$ free edges can be lost, so the resulting set $V$ of size $m$ is nonempty and has minimum free degree at least $`\Delta`$. Put $`t=\lfloor\Delta/8\rfloor`$. Use $`h-m+t`$ universal clique vertices adjacent to all of $V$, and isolate the other $`v-h-t`$ vertices. Inside $V$ force **all exceptional edges to one**. These prescriptions fix every bit in $H$ before choosing a hidden set. The only possible changes will be on $F$ internal to $V$.

Choose $`m-t`$ core vertices in $V$ and make their free edges present. Mark the other free edges within $V$ as in [the planted construction](plant.md#a-random-graph-with-room-for-cross-edges). Independently choosing each vertex of $V$ for the exterior with probability $`t/m`$ and conditioning on exactly $t$ gives the required law. The conditioning event has probability at least $`1/(m+1)`$. Each exterior vertex has at least $`\Delta-t`$ free neighbors in the core, so with probability tending to one it has **more than** $t$ permanently absent edges to the core, simultaneously for all exterior vertices. This follows by binomial concentration, since the mean is at least $`(\Delta-t)/3`$ and $`t\le\Delta/8`$. An $h$-clique meeting the exterior could add at most $t$ exterior vertices and would have to omit more than $t$ from the planted clique, impossible.

There are at least $`(m-t)(\Delta-t)/2`$ free core edges and at least $`t(\Delta-t)`$ free cross edges. With probability tending to one at least one sixth of the latter are optional. Thus free core and optional edge counts are each at least $`\rho n`$ for some $`\rho=\rho(\beta)\gt0`$. Choose $`\rho\le1/12`$. For the rest of the argument make the following substitutions.

* In [the packing tree](packing.md#rounding-and-allocating-weight) use only free edges inside $V$ after substitution, with $`p=\lfloor\rho n/(4b)\rfloor`$. Keep $n$ in the vertex capacities. The witness probability in (3) is at least $`(t/m)^{2r}3^{-r}`$, bounded below by a positive constant. No mark of a fixed edge is needed.
* In [the assignment](chains.md#an-exact-hit) there remain at least $`\rho n/2`$ eligible core edges. The dummy set has size at least $`\rho n`$. The inclusion bound changes only by a constant factor depending on $`\rho`$. Therefore the potential proof still permits $`\Omega_{r,\beta}(n/b)`$ steps. Start at the actual planted weight, which may vary with the core and marks.

This gives one common fixing of all the exceptional bits throughout the argument. It applies to global covers. The fixed-weight omission claim used the separate graph in [the scheduled theorem](chains.md).

## Private exceptional bits when only the residual scores are local

Now give each comparison its own set $`H_a`$ of at most $t$ exceptional bits. The original comparison must be increasing, and fixing any pattern on its exceptional bits must give a threshold of a local score on the remaining bits. There need be no common fixing. Two useful sufficient bounds are as follows.

**Unrestricted residual reuse.** In [the scheduled theorem](chains.md) one can allow $`t\le n^\xi`$. To see this, enlarge the analytical pool to include at most $`2^t`$ residual scores per original comparison. Replace $`Q_i`$ in [the packing argument](packing.md) by

```math
Q_i'=\left(b(t+1)\lceil\log_2 n\rceil^2\right)^{3^i}.
```

Now $`Q_d'\le n^{1/8+o(1)}`$. The root exponent $`Q_0'/b`$ dominates $`t+\log n`$, and later exponents still dominate $`(Q_{i-1}')^2`$. The logarithmic record count remains $`o(n/b^2)`$, and $`b Q_d'v\log n=o(n)`$. Thus both the concentration and exclusions still fit. After choosing the comparisons at the current yes $x$, use the specialization given by $x$ in each one. Exclude from deletion every edge in their selected sets $`H_a`$, at most $`bt=o(n)`$ edges. The comparison on the changed graph still passes. Indeed its specialized test passes, and the exceptional bits have only increased from their values in $x$. This last implication uses monotonicity of the original comparison. It uses no comparisons on branches that were not selected.

**Bounded residual occurrence.** Suppose also that after fixing, each residual edge occurs at most $D$ times per comparison, with $`bD=o(v/\log n)`$. A larger allowance here is $`t\le c_r v/(bD)`$ for a sufficiently small positive constant $`c_r`$. This bound uses the [original prefix proof](https://github.com/amcnamara/research-complexity/blob/83b013d98e1c1963e6bd3293fcd0208432484bdb/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-covers/features.md#many-fresh-occurrences) and its [unshifted schedule](https://github.com/amcnamara/research-complexity/blob/83b013d98e1c1963e6bd3293fcd0208432484bdb/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-covers/slices.md). The conclusion in this case is $`KbD=\Omega_r(n)`$.

Indeed, the first $`p_0=\lfloor n/(64rb)\rfloor`$ supports per comparison are excluded as in the parent. For each longer prefix of length $l$ the parent's vertex-disjoint batches have size $`\lfloor l/(8rDv)\rfloor=\Omega_r(v/(bD))`$ or larger. Its per-batch failure probability is at most $`\exp(-c'_r v/(bD))`$ for some $`c'_r\gt0`$. There are at most $`2^t n^{O(1)}`$ batches. Taking $`c_r\log_e 2\lt c'_r/2`$ leaves vanishing failure even after conditioning on the clique size. The logarithm of the number of prefixes is $`O_r(v/(bD)+\log n)`$, negligible compared to the parent's potential parameter $`\Omega_r(n/(bD)^2)`$. At each hit the extra deletion exclusions cost at most $`bt=O_r(v/D)=o(n)`$. Apply the same monotonicity argument on the selected exceptional bits. These are the only changes needed in the count, and the fill on omitted steps is unchanged.

For fixed arity **before** specialization there is no need to pay either enumeration bound in the proof of (4). Even the cases where per-comparison exceptional sets cover every edge of a particular certificate are included there.

## A diagnostic star example

Concentration really can defeat the **old graph test**. Take the [disjoint-core family](https://github.com/amcnamara/research-complexity/blob/83b013d98e1c1963e6bd3293fcd0208432484bdb/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-covers/scores.md#a-necessary-condition-on-any-rank), with no cross edges and all optionals on at most $`v-h-1`$ outside vertices. For each vertex $p$ count its incident triangles

```math
H_p=\sum_{a\lt b,\ a,b\ne p} x_{pa}x_{pb}x_{ab}.
```

The edges meeting $p$ are the only hubs in this comparison. Every other edge occurs once. Use a two-level rank that is one when some $`H_p\ge\binom{h-1}2`$. In the full core every core vertex attains the level. With one edge missing, the endpoints lose neighbors and each other core vertex loses a triangle, while the exterior cannot attain it. This holds for $`h\ge3`$. An empty conjunction with name zero at rank one suffices on this family. Counting by binary AND and OR costs $`O(v^5)`$ gates for the entire pool using separate quadratic count tables on the $`O(v^2)`$ terms per vertex. A true rank needs one comparison.

On the native cube this very rank accepts a graph with one universal vertex joined to a complete bipartite graph with parts as equal as possible. It has no clique larger than three, but the universal vertex sees $`\lfloor(v-1)^2/4\rfloor`$ triangles. Thus the rank-one name fails the global condition for $`h\ge4`$. More generally (4) rules out every redesign with bounded certificates of the stated local type. This is why the new proof needs a supply of cross edges and does not claim the same result on the old disjoint examples.

## Checks

[avoid.py](avoid.py) checks the star rank on 18,278 full and deleted inputs on the disjoint test, up to relabeling with every optional subset for orders six through twelve. Its universal-vertex examples for all orders seven through 52 pass the star threshold. In 100 seeded tests with a fixed 128-vertex pool whose free graph is complete bipartite, the minimum missing count per exterior vertex was ten with exterior size five, and the minimum optional count was 84. These are checks of the graph inequalities at the sampled sizes. The asymptotic fixing, counting and specialization arguments are by hand.
