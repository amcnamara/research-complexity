# The original common subgraph already has room

The proof of [capacity by balancing (10)](local.md#capacity-inside-the-old-common-set) allows arbitrary low internal rows subject to an average. Here is a shorter proof specific to [the actual rows](https://github.com/amcnamara/research-complexity/blob/fde986beaa9a3b7d6ae1824e2b8c05c4417a69c0/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-induced/graphs.md#core-and-helpers). It leaves the entire graph on $L$ unchanged.

Work in the active set. Recall that $a$ is a fresh central main, $b$ is the other endpoint of the deletion and $D$ is their old degree. The set $L$ lies in $`N_X(a)\setminus\{b\}`$. For every low member $u$ of $L$,

```math
|N_X(u)\cap L|\le D-11 .
\qquad (14)
```

* Every helper misses a whole group of $`16d`$ remainder vertices in $`N_X(a)`$. This bound uses the larger row, so it does not matter which of these labels actually occur in $L$.
* For a low main $u$, the two different labels $u,b$ in $`N_X(a)`$ cannot contribute to $`N_X(u)\cap L`$. The former has no loop, the latter is excluded from $L$. There are also nine distinct missing cyclic neighbors of $a$. An opposite main sees none of them. For a main on the same side use the following argument.

A low main has not advanced during this block. Its cyclic interval in each list starts at a slot $`q\ne p`$, where $p$ is the central slot of $a$. Both intervals have length $r$. The indices $p$ and $`p+r-1`$ are between $r$ and $`d-1`$. An index reached by wrapping modulo $d$ in the interval starting at $q$ is strictly below $r$. To contain both indices without wrapping would require $`q\le p`$ and $`q+r-1\ge p+r-1`$, impossible. The same omitted index works in all nine lists. This proves (14), since every remainder vertex is high.

Each low vertex can therefore accommodate both observation edges and all eight new rows even in the largest case of [the incidence split](local.md#splitting-the-incidences). No internal edge moves are needed. The spare edges still supply the prescribed degrees. Keeping this subgraph fixes every old minimum contributed inside $L$. The row split and the arguments for the other observations are unchanged.
