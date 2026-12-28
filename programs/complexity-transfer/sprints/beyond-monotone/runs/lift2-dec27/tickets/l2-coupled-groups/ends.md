# Counting from both ends allows leaves in the sources

Here is one implementation of [the global weight variant](spread.md) covering all the original group cubes with connected blocks of order at least three. It uses the same price and the same budget. This removes the minimum degree assumption in (1) for the cut obstruction. The stronger joint result on **both generated closures** will still use equal groups of four-regular sources, for which [the overlap proof](overlap.md) applies.

Use the actual [tuple layout](https://github.com/amcnamara/research-complexity/blob/33e9dac33a3c8a444db4a7df096662c8421acf18/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-shared-binary/fit.md#layout) with no change in constants. On a host word, call an incidence marked if it is in an enabled triple, its singleton is enabled, or two different enabled pairs contain it. Start in every marked direction. On arrival along a marked incidence succeed. Continue through enabled pairs as in [the first count](selector.md#counting-connections-from-triples). Let $`T_2`$ count starting directions from which success is reachable. A walk has to traverse at least the starting edge. These are positive tests on host bits at the same $`O_\Delta(v^2)`$ physical cost.

At the top of each group cube let $`A_i`$ be the number of marked incidences. There are at most $5W$ guest vertices, all subcubic. Subdivision interiors supply at most one pair. Thus $`A_i\le15W`$. For $`M_i`$ source ports and any input $x$ to the map,

```math
 T_2(\pi_i(x))=A_i-2M_i+2|x|.                               \qquad (15)
```

To prove this, suppress ordinary pair vertices in the effective graph at the top. Keep all path sites with a triple, all even branches with three pairs, both incidences of every odd degree-two root as separate ends, and singleton ends. A tuple path with just one site has an enabled singleton at the top. In OR with one block the top root supplies one singleton as well. Each unsuppressed incidence at these vertices is marked. Each starts a chain to another marked incidence through unique pairs. A chain cannot enter a separate cycle of pair-only vertices because each such vertex has just two edges. Components without any mark do not contribute. Omitted top links in AND do not attach to any marked start in the effective graph.

Every free bit controls one of these chains. In a path of at least two sites, turning off the bit removes its first pair. In a path of one site it removes the singleton end. Distinct free bits control distinct chains, for the following reason.

* On an incident data label $e=uv$ the number of leaves is $`2^{d_u-1}+2^{d_v-1}\ge3`$. Both ends cannot have degree one in a connected graph of order at least three. From any leaf one hits a branch before reaching another leaf, even if one first passes through the pair at the root.
* A unit tree has at least two leaves. In OR its root with the extra link is a branch. In AND its two singletons stop both directions. Thus two leaves cannot communicate without a mark here either.
* A tuple path of two sites can connect two trees by a single chain, but has just one variable. A longer one has a triple between its ends. A single site has no further path continuation.

Turning off a pair therefore loses two successes. Turning off a singleton loses the start there and the success coming from the other end. No other direction changes. This proves (15). On the single-edge source the two-leaf data tree can instead put two switches on one chain. The finite control in [routes.py](routes.py) detects this exception.

## One network and its consequences

Use $`T_2`$ in (13), with cap $`15W_0`$ in place of $`W_0`$, and compute $w$ with that same cap. No list of layouts is needed. The global interval bound still has order $`g^2`$. On any group cube the score now has slope $2c+1$ per free bit, so the [list comparison](mixed.md) has the same $`O_{D,\ell}(g+\log N)`$ order ceiling. This includes small degrees even when the newly tested binary source differs from the groups. The only size assumption on the layouts for this scale is $`W\le W_0=O(v/g)`$.

For equal four-regular groups (8) holds for $`T_2`$ with the right side of (15). The matched local types in its proof give precisely the same marked starts. Follow each chain to the next mark. At most one pair can be missing before reaching it. The two directions of the propagation argument at that missing pair work from any marked ends, and the score is therefore the one on the lower projection's slots. In (14) replace $B$ by $`A_i-2M_i`$ and use

```math
 a=\left\lfloor\frac{u-t-cB}{2c}\right\rfloor,\qquad
 d=\left\lfloor\frac{u+w-1-t-cB}{2c}\right\rfloor .            \qquad (16)
```

On a positive the true guess $`t=|Z|`$ meets the lower inequality. On a negative with a live lower map, monotonicity gives $`|Z|+c(B+2|x_i|)\le S(Z)`$, so every guessed $`t\le|Z|`$ meets the upper one. The length is at most $`2+\lfloor(w-1)/(2c)\rfloor`$. Thus (9) and the same simultaneous correctness guarantees hold with this single choice of producers. The full-host face from (12) no longer freezes the rank. There is still no claim that this continuation solves the whole host.
