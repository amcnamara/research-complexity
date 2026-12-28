# Scattered certificates and identical tasks

Use the [product, constants and lower inputs](product.md) at `86682b0a0c758623998ecc4f32f4378a58c4789a`. The fixed graph, singleton charge, two closures, zero error and physical gate cap $`P^8`$ stay unchanged. This note gives two refinements. The first recovers blocks after compatible partial assignments. The second allows identical partial tasks without assuming that socket layouts are isomorphic.

## CERT can charge touched sockets

Take $`T_0\le T\le n`$, $M$ packed blocks and the total permission functions of the direct installation. A pin fixes a permission bit to zero or one. Require all pins together to admit an all-positive completion. A touched socket has at least one pin. If several certificates use the same socket, count it once. For block $i$ let $`r_i`$ count touched sockets and put

```math
 Q_T=\left\lceil\min\left\{\frac{\lambda T}{3},
                     \frac{\lambda T-B_P}{2}\right\}\right\rceil,
 \qquad r=\sum_i r_i .
```

There is one further positive wire substitution respecting every pin and retaining at least

```math
 m=\#\{i:r_i\lt Q_T\}
 \ \ge\ M-\left\lfloor\frac{r}{Q_T}\right\rfloor
 \qquad (2)
```

independent hard blocks. This map works on **all** remaining words and preserves the exact conjunction. The new blocks are total permission functions on smaller graphs. Their positives map into the pinned positives. For $`T=2T_0`$, $`Q_T\gt\lambda T/4`$, so the loss is $`O(r/\ell)`$ even if every block is touched. There is no distributional assumption on the pins.

### Keep a large middle boundary

Work on one socket graph with $`N=LT`$, maximum degree three and edge expansion at least $`g=3\lambda/L`$ by [the cycle calculation](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#split-the-degree-once) at `c060812c806717c8acbca153a2de1d39121b3dfc`. Remove just the $`r_i\lt Q_T`$ touched sockets. We have $`3r_i\lt\lambda T=gN/3`$ and $`2r_i\lt\lambda T-B_P`$. More than two thirds remain since $`g\le3`$. Some remaining component $C$ has more than $`2N/3`$ vertices. Otherwise take a component of size in the inclusive middle third, or accumulate smaller components until first reaching $`N/3`$. The union's original boundary is at most $`3r_i`$, impossible.

Write $e$ for the original boundary of $C$. Then $`g(N-|C|)\le e\le3r_i`$. Split $C$ across any inclusive middle cut of $C$ with internal boundary $u$. The smaller part has original boundary at least $`g|C|/3\ge\lambda T-e/3`$. The larger has size between $`N/3`$ and $`2N/3`$, hence original boundary at least $`\lambda T`$. Summing counts every internal crossing twice and every external one once. Therefore

```math
 2u+e\ge 2\lambda T-e/3,\qquad
 u\ge\lambda T-2e/3\ge\lambda T-2r_i\gt B_P .
```

Thus the same two rational inputs apply to $C$ with a singleton at **any** retained socket, even if the old marked socket was removed. The order exceeds four. Minimum degree two is unnecessary for this logical source. The physical graph is never pruned.

### Extend through every crossing

Choose once a feasible permission completion of each original block and witnessing coefficients $a$. At every socket their total is odd. In a discarded block freeze the chosen permission completion. In a retained block freeze all permissions outside $C$ to the chosen values, keeping every pin. For an edge $e$ crossing from $C$ to its complement, the two endpoint marginals of $a$ coincide. Write this common vector as $`b_e`$. Its sum over the $q$ cells is one modulo two. It need not be supported at a single cell.

At a socket in $C$ let $z$ denote internal coordinates and $w$ the crossing coordinates indexed by $J$. From a new permission $`X_z`$ set the old permission at $`(z,w)`$ to

```math
 X_z \prod_{e\in J} b_e(w_e).
```

The product is a fixed bit, so this is either a wire or zero. Repeated occurrences are harmless. Every new feasible coefficient $`a'_z`$ extends by this same rule with $`a'_z`$ in place of $`X_z`$. Summing over $w$ recovers $`a'_z`$ by oddness. Summing over $z$ and all but one crossing coordinate recovers precisely its old marginal since the new total at this socket is odd. This glues to the saved exterior, including the old unit equation wherever it lies.

Conversely any feasible old coefficients after substitution sum over $w$ to supported new coefficients with matching internal cell sums and odd total at each surviving socket. This direction needs no uniqueness of the exterior solution. In particular an unintended alternative solution cannot rescue a negative completion. Applying the single physical installation from [the proof](product.md#the-map-and-constants) then gives both closures. No new tree, path or core match is used for the new unit equation. Its enforcement follows from oddness on the original connected graph.

### Implication for the same circuit

Suppose the pins force the first $j$ actual NOT inputs on **all feasible** completions of this one product. They may come from successive certificates on the reached positive branch provided the final pins are compatible and each forced value holds on every remaining positive. Then (2) gives one prefix with $`W=2^{-j}`$, $`\alpha=1`$ and $`2^k\ge 2^j(m+1)`$. More generally any set of prefixes covering **all** such positives covers the selected sequence, whereas a fraction under a sampling law need not. A certificate only on bare coherent rows does not automatically persist after the marginal substitution.

Conversely the [width-four implementation](product.md#a-circuit-limiting-every-projection) forces **every** such certificate on this direct product to pay

```math
 r\ \ge\ Q_T\max\left\{0,\,
 M-\left\lfloor(2^{k_*-j}-1)/b\right\rfloor\right\} .
```

For $`T=2T_0`$ choose a fixed $`j_0`$ large enough that $`2^{k_*-j_0}/b\le M/2`$ eventually. For example take any constant $C$ with $`T\le C\ell`$ eventually. Since $`n\ge P/(320A)`$, $`2^{k_*}\le P/32768`$ and $`b\ge\ell`$ eventually, $`2^{j_0}\ge 640AC/(32768\rho)`$ suffices. For $`j_0\le j\le k_*`$ this requires $`r\ge Q_T M/2\ge\lambda\rho n/8=\Omega(P)`$. The cost is the number of distinct sockets fixed at least in part. This conclusion does not charge a physical gate once per use or claim a gate lower bound for arbitrary certificate representations.

Compatibility is essential. Zeroing every permission at one socket prevents odd total there, so even discarding that block cannot leave a positive conjunction under those pins.

## Identical partial copies if desired

The main proof uses possibly different total tasks and reads only $`O(T)`$ logical bits per installed block. There is also a literal repeated **partial** task at the same scale of physical copies. For a nonempty family of surviving socket graphs let one abstract block have a separate permission vector per graph. Require yes if all its factors are feasible, no if all are infeasible. Mixed answers are free. On position $i$ read only factor $i$ of an independent such block, through its own installation. All other factors of this block are unused. Thus every all-yes completion and any one no with arbitrary others still have the required images. One logical block can now have $`O(MT)`$ inputs, hence $`O(M^2T)`$ across the product, with only $`O(MT)`$ used before repetitions. This is an explicit change of logical promise and arity, with no change to the physical problem. It does not assert identical total functions.

Here is why the partial task is hard even for a circuit reading **every** factor. Restrict to independent coherent rows in all factors versus independent columns in all factors. A separating circuit of size at most $`P^8`$ gives an Index DAG of at most $`2P^8+1`$ nodes for the relation returning a defective socket of **any** component on disjoint edge coordinates. The [lifting statement](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/RectangleLower.lean#L9-L19) takes arbitrary relations. Apply the connected degree exclusion **separately** to each factor at the resulting degree $d$. A disconnected graph need not have a useful global middle boundary.

For clarity, the needed disjointness rule is a degree version of [Hakoniemi, ICALP 2020, Theorem 3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol168-icalp2020/LIPIcs.ICALP.2020.63/LIPIcs.ICALP.2020.63.pdf#page=5). Check it directly in [the pinned syntax](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/PolySyntax.lean#L56-L72). Let $`U_i`$ be the subspace of rational polynomials derivable on factor $i$ at degree at most $d$. Consider every tensor product of linear functionals on the separate degree-at-most-$d$ spaces, each vanishing on its $`U_i`$. On a monomial split by factors evaluate by multiplying the functional values and extend linearly.

All these products annihilate every joint proof line. A valid literal-product axiom has one answer in a fixed component. Its restriction to just that component's literals is valid there by independent extension, so its local factor belongs to $`U_i`$. Addition, scaling and zero are immediate. For multiplication by a variable of factor $i$, first contract the preceding polynomial against any allowed functionals on all other factors. The result lies in $`U_i`$ since every functional annihilating $`U_i`$ vanishes on it by induction. Its degree is strictly below $d$ since the original line has that property and contraction cannot increase degree. Multiplication now stays in $`U_i`$ by the local rule and commutes with the other contractions. This proves the induction. Since each $`U_i`$ omits one, choose local functionals sending one to one. Their product rules out a joint derivation of one. This uses the original connected premises without any assumption about a disconnected Tseitin degree theorem.
