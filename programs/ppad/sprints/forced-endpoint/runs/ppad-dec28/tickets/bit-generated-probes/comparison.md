# What the read bound buys for an ordinary separator

Use the [constant-probe rule](law.md) on the full ordered print. Let $`C_N`$ be minimum ordinary separator size and $`H_N`$ minimum directed cost, with free choice of **every** mixed answer. Each counts one rooted AND, OR, NOT DAG, arbitrary fan-out, exact free constants and raw terminals. The choices are nonuniform and can differ at each length. Then for $`m=8m_0`$ at sufficiently large powers of two,

```math
C_{N_0}\le H_N\le C_N\le(10+o(1))H_N,\qquad H_N\ge(2-o(1))N . \qquad (3)
```

Use the [directed convention](https://github.com/amcnamara/research-complexity/blob/7e595592ac8f3ae760acfc939a8a265b3f60adaa/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-models/replay.md#domain-witness-and-price). For each row and topological order, start with the ordinary computation. Freeze one physical gate at a time to its approximate bit. Evaluate all unfrozen gates exactly after each change. If the final root is wrong, some step must flip the root from correct to wrong. One DAG must pass for all promised prints and all orders. Only approximate operands of earlier gates enter an approximation, so the generated-pair guarantee covers these calls even with repeated parents. No probe is used for ordinary recomputation.

Every ordinary separator passes. Conversely a row with no local errors sees the ordinary output throughout, so any passing circuit is ordinarily correct on such a row. This second implication would survive choosing the order per row.

## A single guard and the same-length bound

Use the region $G$ where every predecessor table is zero or every successor record is nullary. It contains both address families $T,W$. On promised rows in the first slice every mutual tail is zero. In the second slice every head is the same and therefore its predecessor is zero by source validity. In either case the first truth entry of the colour successor gives the answer. Checking all $`4m`$ predecessor truth bits and all $`2m`$ successor arity bits and selecting that entry takes $`O(m)`$ ordinary gates. The guard covers the entire large address family without enumerating any pattern.

Off $G$ the ordinary answer of a size $s$ directed witness may be wrong on at most $`\lfloor s/(m+1)\rfloor`$ words, by the **physical** count in [the construction](law.md#reachability-and-physical-cost). Thus the [earlier correction argument](https://github.com/amcnamara/research-complexity/blob/166f70161083fa02389c381a32c7529a979a3090/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-intrinsic-errors/cost.md#correcting-the-exceptional-rows) applies. To see the price, group the exceptional words in batches of at most $`b=\lfloor\log_2 N-2\log_2\log_2 N\rfloor`$. Group input positions by their bit pattern on one batch. Make one all-zero and one all-one test per group. Every point indicator is an AND of the appropriate shared tests and its overwrite costs at most two more gates. Combined this costs at most $`2N+(b+1)2^b+2b=(2+o(1))N`$ per batch. Only the selected words and labels enter as nonuniform constants. Correct them and apply the guard, obtaining

```math
C_N\le s+(2+o(1))N\left(1+\frac{s}{b(m+1)}\right)+O(m)
\le (9+o(1))s+(2+o(1))N .
```

We check that enlarging the guard leaves the [sensitivity and elimination proof](https://github.com/amcnamara/research-complexity/blob/166f70161083fa02389c381a32c7529a979a3090/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-intrinsic-errors/cost.md#why-a-passing-circuit-still-pays-twice-the-printed-length) intact. For $`s\lt2N`$ there are at most $`O(w)`$ exceptional words off $G$.

* For every name bit the opposite-label pairs varying that bit in the predecessor have a nonzero predecessor predicate and a copying successor. Pairs varying the successor have a copying predecessor and a nonconstant successor predicate. Varying the auxiliary copy gives $`m-O(1)`$ disjoint pairs per bit. Thus some clean pair witnesses each of the $`4mw`$ necessary input wires.
* The parity restriction has a nonzero phase predecessor and a nonconstant colour successor. With $`r=w-\lceil\log_2 w\rceil-1`$, $`q=2^r`$ and $`p=m-2-q`$, the first frozen pair gives $`q^2/2`$ disjoint choices of a subcube, so one is clean. Its $`a=2(p-1)`$ blocks have $`d=ar`$ free bits. The [block elimination proof](https://github.com/amcnamara/research-complexity/blob/19540bf22b62739b79a662feea7b8b984505c299/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-observable/wiring.md#restrict-any-separator-and-eliminate-physical-gates) needs at least $`3d-2a-1`$ remaining binary gates with free negations. Mark fixed terminals in the output cone, propagating through gates with both inputs marked. Counting marked input ports cancels the marked gates and leaves at least $`4mw-d`$ gates with a marked parent, all removed on restriction.

So $`s\ge4mw+2d-2a-1=(2-o(1))N`$. Inserting this in the correction price proves the same-length part of (3). This imports the specified earlier hand arguments, without independent review.

## Smaller printed length

For clarity use a projection missing **both** parts of $G$. Keep the old coordinates first and zero-extend their names. On $`7m_0-1`$ fresh coordinates use a unary successor chain in any order, with its first coordinate copying itself and each subsequent one copying the one before it. All corresponding predecessors are zero. On one last coordinate take successor zero and predecessor copying itself. Thus the successor is nonconstant and the predecessor nonzero.

Every mutual edge has all added tail and head bits zero, and every old edge lifts with those zeros. The distinguished source, both colours, the endpoint tests and mixed cases are preserved. Reading the chain recovers the order. These $`(7m_0-1)!`$ disjoint copies are projections by constants and raw bits. Their count exceeds $`3N_0\,2^{N_0}\ge C_{N_0}`$ eventually since the leading logarithmic coefficients in units of $`m_0\log_2 m_0`$ are seven and four. The last size bound uses a disjunction of point indicators. A directed witness smaller than the number of copies misses one whole copy with its outside errors. Restrict its ordinary circuit to that single copy for every smaller input. This proves the remaining inequality, including the case of a larger witness.

## First failed implication under redesign

There is no duty for an ordinary separator to generate rare outside errors or even to produce a single live matching pattern. In fact **any** ordinary circuit can be made free of all errors off the polynomial-size $T$ while retaining its full truth table at additive cost at most $`m+1`$.

Take the [eligible raw positions](law.md#why-the-short-implementation-works). For every one used, insert one OR of the raw signal with itself and redirect every original use to this single new gate, including a terminal output if necessary. Each copy consumes raw operands, so it resets and has no errors off $T$. In ordinary evaluation it is an identity on every string. In approximate evaluation it is a positive binary state. Even after any number of NOTs it cannot be a token. Every remaining original port now receives either a signed binary result or a signed ineligible terminal. No instruction can pass. All original binary gates therefore reset. Both match and outside rows keep their ordinary values throughout. A copy feeding a shared subgraph costs one gate, regardless of the number of consumers or paths. Mixed answers remain exactly as chosen by the original circuit.

Writing $`C_N^{\rm clean}`$ for ordinary size subject to no hit outside $T$, we have

```math
C_N\le C_N^{\rm clean}\le C_N+m+1=(1+o(1))C_N .
```

The last equality uses (3). This redesign need not preserve a directed witness whose ordinary answer was wrong. For an easy example, the [two large one-edge families](https://github.com/amcnamara/research-complexity/blob/166f70161083fa02389c381a32c7529a979a3090/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-intrinsic-errors/support.md#a-set-of-easy-rows-large-enough-for-counting) have a nonconstant successor and nonzero predecessor for large $m$. They lie outside $G$. A single raw truth bit answers both families. Forcing hits on their union would cost at least $`2(m+1)((m-3)!(m-4)!)^2`$ gates by (1)'s outside count. On the full problem the missing step is to force high cost for **answering** the actual labels, uniformly over all shared redesigns and free mixed completions. The probe and coverage costs cannot supply that step alone.
