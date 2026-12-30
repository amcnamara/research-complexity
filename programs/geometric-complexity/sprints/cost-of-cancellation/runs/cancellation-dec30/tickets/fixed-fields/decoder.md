# If the decoder sees only the winning configurations

**SPIN · transfer · candidate.** Changing the readout can escape the [hull criterion](threshold.md). There is still an exponential cost in the number of distinct linear field directions for an arbitrary fixed decoder of winning configurations. This statement concerns access to the optimizers. [Scalar values](projection.md) have a different obstruction.

## Claim

Fix a finite collection of unconstrained spin cubes. Each cube carries any finite internal energy, fixed before the score $w$ arrives. On each maximize

```math
\sum_j \sigma_j(u_j\cdot w)-c(\sigma),\qquad \sigma_j\in\{-1,1\}.
```

Biases may be absorbed into $c$. A fixed decoder gets **all sets of winning configurations**, including every hidden spin and every tie. It has no other access to $w$, the numerical energies or the values. Allow it to return any feasible target point with additive score loss at most a fixed finite $E$ at every real price. Recovery of the complete maximizing face would suffice, by selecting any point from each output face.

For target $`C_n`$, $`n\ge2`$, there must be at least

```math
\binom{2^n}{2}
```

distinct nonzero field lines $`\mathbb R u_j`$, counted jointly over all cubes. In particular a system with a single literal price per coordinate and arbitrary fixed auxiliary interactions fails. The same bound holds for any polytope $P$ with a face $`F_P(A)`$ projecting linearly by $`\pi`$ onto $`C_n`$. There one needs at least this many distinct **projected** lines $`\mathbb R\pi u_j`$ among fields with $`A\cdot u_j=0`$. This includes the [sparse target with the aggregate](threshold.md#the-sparse-threshold-and-its-asymmetric-perturbation). No decoder needs to reconstruct its erased coordinates for the argument.

## Why the lines are necessary

1. Along a ray $tw$ with $t$ sufficiently large and positive, each priced spin with $`u_j\cdot w\ne0`$ is forced to its preferred sign. A flip toward it gains $`2t|u_j\cdot w|`$ against at most the fixed cost range. The remaining ties minimize $c$ on exactly that subcube. Thus the whole eventual message depends only on the sign vector, zeros included. Two directions with that same sign vector get the same eventual output. Dividing the loss bound by $t$ shows this output must maximize both directions exactly. This works separately on each ray, including when zero fields leave many optimal completions.
2. For the projected face use directions $`A+\pi^\top z`$ with $z$ in a sufficiently small open ball around zero. Finiteness of the vertices and strict primary loss outside the face keep every winner on the face. Their projections are precisely $`F_{C_n}(z)`$. For the original target use $`A=0`$ and $`\pi`$ the identity. The sign tests in the ball are affine forms $`A\cdot u_j+z\cdot\pi u_j`$. Forms identically zero on the ball never change a message.
3. For distinct binary inputs $`x,y`$, the function $`-d(x,b)d(y,b)`$ of a binary word $b$, with $d$ Hamming distance, is quadratic because each distance is affine. After removing a constant and expanding it in singles and pairs, it exposes exactly the two inputs. By positive scaling and strict inequalities against the other words, a relatively open patch of the hyperplane orthogonal to $`p(x)-p(y)`$ in the ball ties exactly these two vertices. On opposite sides near any point of the patch the unique winners are different. Here $p$ records singles and pairs.
4. If a point of this patch avoided all the nonconstant test zeros, its neighborhood would give the same sign vector on both sides. The projected output would have to equal two different vertices. Finitely many proper affine subspaces of the patch hyperplane cannot cover a relatively open set in it. Thus some test vanishes on that whole hyperplane and is nonconstant in the ball. Its constant term is zero and its normal is parallel to the required difference.
5. No two unordered pairs give the same line. Nonzero entries of these difference vectors are signs. Choose an orientation for which a changed single $i$ has difference one. Then $`x_i=1`$ and $`y_i=0`$. The pair differences at $ij$ give every $`x_j`$ for $`j\ne i`$, and the singles recover $y$. This proves the count.

In the original coordinates the necessary field rows, if listed directly, have at least $`n\,2^{2n-2}+3\binom n2 2^{2n-4}`$ nonzero occurrences. A single coordinate separates half the words from the other half, and a pair product separates a quarter from three quarters. Multiply these class sizes and sum. This counts coefficients in explicit rows, with no inference to the cost of shared linear preprocessing.

**If pair prices can vary.** In the [pair model](projection.md#transfer-to-a-face-and-to-interacting-spins) let $`s_i`$ denote the sizes of connected components joined by price-dependent pair couplings, across all responses. At infinity the leading score splits over these components. The eventual winning sets are the cost minimizers on the product of leading winner sets. Within each component the signs of score differences for all pairs of configurations determine those sets. Apply the same patch argument to these linear differences. Necessarily

```math
\sum_i \binom{2^{s_i}}{2}\ \ge\ \binom{2^n}{2}.
```

For $L$ components this forces $`\max_i s_i\ge n-\tfrac12\log_2(2L)`$ since $`4^n-2^n\ge4^n/2`$. It gives no cost for evaluating a large component. Passing the actual price to the decoder, or even returning numerical values that vary inside a sign chamber, breaks step 1.

## Matching control and checks

For matchings in a star with two edges, compare the three scores $`0,x,y`$ using three independent sign spins with fields $`x,y,x-y`$ and zero costs. Each winning configuration orders the three scores pairwise, breaking ties freely. Decode the highest when transitive and choose the empty matching on a cycle. A cycle is possible only at the triple tie. Every maximal score can be placed first by a consistent tie break, and every decoded winner is valid. Thus this decoder gives every face with three lines. The raw value $`|x|+|y|+|x-y|`$ differs from the matching support. This tests why the two models must be separated.

Complete adjacency is classical. See [Barahona and Mahjoub (1986)](https://doi.org/10.1007/BF02592023) as stated in [Nikolaev, v1, February 2024, Corollary 1](https://arxiv.org/pdf/2402.13591v1#page=4) for the cut polytope of the complete graph. The correspondence sends singles to cut coordinates at a reference vertex and sends the remaining pairs to $`x_i+x_j-2x_ix_j`$. The [earlier direction test](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/directions.md) at `3fd99ebb189017c28d3c74b81a08be85f2eaead3` concerns directions on a supplied summand. Here the charge is on physical field lines under arbitrary decoding of optimal configurations. The adjacency and hyperplane arguments are baseline geometry. The proposed application is the eventual message restriction, including the zero primary coefficients in the projected test.

[sweep.py](sweep.py) checks the direction and incidence counts through six labels and all 25 integer pairs between minus two and two for the star, including the full triple tie. The proof is by hand. The preprint and [chapter DOI](https://doi.org/10.1007/978-3-031-62792-7_10) for the adjacency comparison lacked a resolved local S2AG identifier. The earlier paper had 45 incoming and zero outgoing records in that subset. Attribution remains open.
