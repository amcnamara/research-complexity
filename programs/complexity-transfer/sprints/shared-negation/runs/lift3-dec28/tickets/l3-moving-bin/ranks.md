# Changing the permissions while keeping only a dimension

Fix the [same full circuit (5)–(7)](order.md#the-physical-implementation) and its [physical model](activation.md#physical-comparison). Here we specify the additional positive slack allowed in (6) **once**, before choosing any shifts. All the raw reversals, the original 127 cuts, the total-count cut, the [compensated grid](order.md#the-old-compensated-grid-on-this-same-circuit) and the [reusable decisions](reuse.md) hold with this choice. On this very same implementation the following extra conclusions hold, with at most 8191 cuts in total.

* At each call it suffices to retain, within a quarter of its capacity, **one** of the free blocks' raw counts, marked counts or local projection counts defined below. Even the choice of which quantity survives can change with the call and input.
* Alternatively require the same of **one** of the intrinsic ranks, marked counts or local projection counts. The raw counts can all be rewritten. There is no requirement of a common permutation, a common circuit for all shifts, or any shared label at equal rank.

In either case the bounds from [the edge argument](order.md#cost-of-simulating-calls-on-that-cube) hold with changed absolute constants. In particular, all directly transported intervals together pack at most 8191, even if every shift chooses its own alternative. Any transport missing all these cuts gives the [sparse-band decision and full receiver](reuse.md#return-with-arbitrary-relabelling-and-linear-changes) at the same asymptotic costs. There is a reason to separate the alternatives. High raw density and low intrinsic rank need not coexist, so the proof does not allow an arbitrary mixture of those two conditions along one run.

## The actual six additional comparisons

For task $B$ take the crossing links of its socket graph between owner groups in the fixed partition. Let $`D_B`$ be their number of **ends**. It is $`\Theta(P)`$. Indeed sum edge expansion over the bounded collections of sockets in each group. Every cycle stays inside one group because owners remain whole. The only crossing cells are those of links. All other crossing incidences internal to the task have zero bits. The [intrinsic projection rank](activation.md#one-installation-many-permissions) $`\rho_B`$ has capacity $`q_*D_B`$, where $`q_*=2^{32784}`$. Compute this from the permission ports alone, ignoring the physical values at the other pins even on arbitrary queries. Its positive implementation uses the bounded local equations with free demand, then adds local dimensions.

Choose a set $`J_B`$ of a sufficiently small fixed linear number of these ends at distinct sockets, avoiding the marked owners. For each end project its group's isolated task space further onto just the $`q_*`$ crossing coordinates at that end. Let $`v_B`$ be the sum of these dimensions, of capacity $`q_*|J_B|`$. This sum charges single-edge marginals. The intrinsic rank charges common realizability in a group. Neither requires the circuit to expose a witness. All six counts are sums of $O(P)$ positive functions of bounded supports. For example enumerate bases of images of feasible local solutions to obtain the individual unary dimension bits. This works even when permissions are taken from a query that is off the physical template.

Use the six half-capacity tests, two per large block, as the binary digits of $J$ in a fixed order. Let $`q_{\rm raw}`$ denote (6) with the explicit pair perturbations, and choose $W=O(P)$ strictly greater than its upper bound. In (6) take

```math
                    q=q_{\rm raw}+WJ .
```

Take $M$ and the suffix offsets of (7) for this enlarged bound. These extra positive gates, including all sum thresholds, cost $`O(P^2)`$. No extra NOT is used beyond the original search rule with its new range. The joint order still has $`\ell+O(1)`$ NOTs and $`O(P^7)`$ total price. Each rectangle deletion in [the raw reversal](order.md#different-comparisons-at-every-shift) preserves the entire projected space, so it preserves both dimensions as well.

In each prefix $c$ add the cuts $`cM+b_c+iW`$ for $`1\le i\le63`$. All lie inside that prefix. There are $`127+128\cdot63=8191`$ cuts. They separate the actual pairs $(C,J)$ in lexicographic order. For arbitrary endpoint labels extend the assignment of $J$ by keeping the first and last values through unused positions at the ends. Equation (8) now uses the pair. At any constant pair its two comparisons require at most 13 threshold tests and constant additional binary gates. This construction uses a genuine prefix of physical NOT inputs for $C$ and intervals of the same physical suffix for $J$.

## Forcing the opposite profiles

The decision can be selected by constants as before. We supply profiles on all free blocks at once for the two challenges, [the parity tree](order.md#one-opposite-profile-contains-a-parity-cube) and [the sparse affine instance](reuse.md#return-with-arbitrary-relabelling-and-linear-changes). Use the following details for both.

At an end in $`J_B`$, for high local projection enable the tuples with that link label arbitrary and both cycle labels zero. The differences of two such coefficients have even total and equal cycle contributions, hence can be added to zero independently of every other socket. Their boundary projections span the even vectors, of dimension $`q_*-1`$. For low projection allow only the zero tuple there, giving dimension at most one. This enforces the prescribed $`v_B`$ extreme, with high above $15/16$ of capacity and low below $1/16$. All those sockets are outside the encoded instance. Keep one extra unselected socket for forcing an inactive block to fail.

For the first alternative use the other sockets to force the original raw and marked extremes independently. For the second alternative give ordinary unused sockets just zero tuples for low intrinsic rank or all tuples for high intrinsic rank. Each ordinary crossing end contributes at most one to the upper bound on the low rank. For the high rank its $`q_*-1`$ differences as above can be realized on that end alone. They therefore give independent directions **in the joint space** across all ordinary ends. In either case at most $1/32$ of the crossing ends and at most $1/32$ of all permission positions need be exceptional. These include the selected ends, the marked sockets, any forced failure and the whole encoded tree or network. This proves the claimed intrinsic and marked extremes simultaneously. Sparse or full unused sockets always supply their zero tuples, so they cannot obstruct a true assignment. They cannot repair an inconsistency on internal used edges.

To justify the fractions, take the selected end fraction small enough first. The deleted vertex count times the bounded degree can be made less than any fixed positive multiple of the socket order. In [the pruning inequality](reuse.md#return-with-arbitrary-relabelling-and-linear-changes), replace the $o(J)$ deletion term there by less than $`\sigma J/32`$, with $J$ there denoting the socket order. The contradiction to expansion remains strict. Then choose the tree fraction sufficiently small, or take the $o(P)$ used sockets of the routed sparse network. Constants can depend on the fixed alphabet and on the partition bound. This leaves a linear tree and the same order of sparse instance. The prescribed extremes hold for **every** completion with the same prefix choices as before. The fixed-activation and rank arguments are unchanged.

## The edge calculation with overlapping inputs

On the parity cube with the directly read variables fixed, let $n$ now count the remaining bits. Each simulated comparison of a new rank to a constant is the threshold of a sum of bounded-support functions. Conditional on a fixed answer history, the inputs are literals or constants. Make a graph on these $n$ bits by joining two whenever they occur together in a summand. Even repeated uses of raw ports give only $O(P)$ edges. No bound on maximum degree is needed.

Here is a direct version of the signed derivative argument. On uniform signs $x$ let $f$ be the sign of a score minus its threshold, taking sign one at zero. For coordinate $i$ let $`a_i`$ be the sign of the difference of the two **scores** at $`x_i=1`$ and $`x_i=-1`$. Set $`s_i=x_i a_i`$. By pairing endpoints,

```math
       {\rm Inf}_i(f)=\mathbb E[f s_i],\qquad
       \sum_i {\rm Inf}_i(f)\le
       \sqrt{\mathbb E[(\sum_i s_i)^2]}\le \sqrt{n+2|E|}.           \qquad (14)
```

Indeed $`a_i`$ depends only on the neighbors of $i$. For a nonedge $(i,j)$, flipping $i$ negates $`s_i`$ and preserves $`s_j`$, so the mixed term vanishes. A diagonal or adjacent term is at most one. The identity uses no independence assumption about the sampled histories. The edge estimate is applied separately to each function with all earlier answers fixed, always on the whole remaining cube.

The same argument works with arbitrary signs $`a_i`$ orienting all bichromatic edges correctly in direction $i$, independent of $`x_i`$. Charge just the pairs in which each orientation can depend on the other's variable. A flip of at least one endpoint cancels every other pair. Thus a linear bound on this **mutual** dependence also suffices, even for scores of high degree.

As $`n=\Theta(P)`$, the fraction of changing edges per test is $`O(P^{-1/2})`$. Substitute this in the first-changing-call proof of (9). Off the guessed cell the replacement comparisons consist of the 13 tests already priced and positive combining gates. Their ordinary cost remains $`O(P^2)`$ per call, even on all unconditioned inputs. Thus both the exclusion and the claimed receiver follow.

For comparison, [Kim, Maldonado and Wellens, Theorem 1.3 and proof](https://arxiv.org/pdf/1709.06650#page=8) use the signed derivative for quadratic thresholds with a graph of monomials. The [2026 average-sensitivity result](https://github.com/openai/math/blob/main/lean/docs/127.md) reports $`8d\sqrt n`$ for degree $d$, which would suffice for the bounded scopes here by multilinear expansion. Equation (14) is an elementary sparse estimate supplied in full, with no such external input. [Local.lean](Local.lean) checks nonedge cancellation and the second-moment bound given the indicated correlation budgets. The pairing and orientation calculation is in [Edges.lean](Edges.lean).
