# A different positive decision on the coupled examples

**PRIOR · compare · candidate.** The [cut obstruction](cuts.md) holds even when each routed tuple can be used on its own. A decision can instead impose the guaranteed **directions** together before testing the still unknown shifts. Arbitrarily many boundary constraints can remain. The following construction has no dependence on any surviving cut dimension or even on the dimension of the space from which samples are taken.

Use [the same cells, pins and costs](states.md#model-and-local-tables). Fix arbitrary lower direction spaces $`D_i^0`$ at the cells, with no offsets. Form the one fixed linear space

```math
 K=\{z\in\mathbb F_2^E:\ z_i\cdot d=0\ \text{for all }d\in D_i^0,\ \text{all }i\}.
```

One can use positive circuits to certify that the enabled direction spaces contain all the prescribed ones. For instance each required direction needs two available affine points with that difference. More generally let $C$ be any positive guard ensuring that every odd witness in (1) of [the dual calculation](states.md#model-and-local-tables) lies in $K$ whenever the guard holds. Include nonemptiness and the pins.

For each cell put $`e_i=\dim(D_i|_K)`$, the rank of the functionals on $K$ given by its actual directions. This is at most $`d_i-\dim D_i^0`$ under the local containment test. Require

```math
 |x|-\sum_i e_i\ge T-s .                                    \qquad (1)
```

This has positive unary tables by the [same one-step bound](states.md#guard-implementation), since the image in the fixed dual of $K$ increases by at most one dimension on a single addition. Tables for computing these thresholds use the fixed ranks of all local subsets of the bounded lists. No negative test of dimension is assumed.

On any input in the interval passing (1), the rank of $B$ on $K$ is at most $s$. One further form fixes the total constant. Therefore whenever an odd witness exists under these guards, at least a $`2^{-s-1}`$ fraction of $K$ are such witnesses. Fix $`O(P2^s)`$ independent uniform samples simultaneously catching every such failure by the union bound over all masks, exactly as in [the shift argument](states.md#matching-exterior-labels). The existence argument precedes evaluation. A basis for the **fixed** space is ordinary nonuniform preprocessing. Only the chosen constant slope bits are used in the circuit.

For each listed $z$ use two flags per cell. Flag each constant value actually obtained by the dot product with some available point. Pass the sample when these flags admit an even sum, computed by a two-state OR of ANDs table. On nonempty lists a failed sample is exactly an odd witness, since variation at any cell would permit both sums. AND the samples with all guards. The physical price is

```math
 |C|+O(P^2+P^2 2^s)
```

including the count, the separate parity computations and the final combination. There is zero error, no NOT and no charge per possible solution. On the guarded band the decision is exact for compatible affine choices. Every physical negative in the interval is rejected regardless of the guards.

## Apply it with unrelated shifts

Take the [coupled network](cuts.md#actual-residual-tests-and-shifts) at bottom weight $a$. Use every binary permission, one cell per socket. Hardwire just the local directions of the initial lists, including the common padding at unused sockets. These directions are the same for all choices of the wire shifts. Every initial mask has $`e_i=0`$ everywhere. Use the local containment guard and $`s=w-1`$. At the initial masks (1) holds with equality, and all the positive guards persist. One circuit therefore gives the correct answer on **every** required short-path extension of **every** such mask and rejects all negatives in the interval. This includes new binary labels on previously unused incidences, new connections through padding and repairs of originally inconsistent signs. No recognition of the initial mask is needed.

For $`w\le\lfloor\ell\rfloor`$ the size is $`O(P^3)`$. In particular this covers width $`\Theta(\sqrt\ell)`$ and $`\Theta(\ell)`$ at the same fixed degree. For $`w\le c\ell`$ with any fixed $`c\gt0`$ it costs $`O(P^{2+c})`$. At the smallest width this still uses one decision on both signs. The fixed lower directions can vary across polynomially many choices by paying for an OR of their tests. This does not give a polynomial bank covering **arbitrary** unknown directions at the same price.

The [propagation test](states.md) pays for live dual states while traversing a tree. This one first uses the guaranteed directions everywhere to restrict the *global* dual choices. In (2) of [the cut calculation](cuts.md#dimension-lower-bound), replacing the full slope universe by $K$ can incur large exterior rank loss. Here that replacement is justified directly by the positive guard. It is exactly the step that escapes the lower bound.
