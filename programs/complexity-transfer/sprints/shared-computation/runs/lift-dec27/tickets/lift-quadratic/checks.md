# Checks and provenance of the adaptive barrier

The [main calculation](barrier.md) builds on [the mask inequality](../lift-masks/proof.md) and [the designated-coordinate comparison](../lift-masks/rate.md). Both parent files were checked at `55fb30d1931791936b93a5bb50ffe35de5e3cae6`. The first delivery of the adaptive barrier is `c868e457f6b7d2df91be47a9654b24d57e71d337`. The [extension](weights.md) also lets the two densities carry unequal powers.

## Formal coverage

[Barrier.lean](Barrier.lean) proves three implications over the concrete two-address table representation and the real numbers.

* `AdaptiveMasks.forced` proves (5) for **any** realization meeting the two defect budgets and having the stated saturation on the other blocks. A block with two equal constants would also be safe at cost one for this implication. The construction excludes it to obtain the saturated coupling.
* `AdaptiveMasks.fixed` proves the fixed score bound from the marginal inequality for the two retained fractions.
* `AdaptiveMasks.free` takes the squared covariance inequality at zero joint retention with $`1+d=\rho^{-2}`$. It proves the free score bound used in (8), including zero-probability events.

[Weights.lean](Weights.lean) proves `AdaptiveMasks.weighted`. It assumes $`uf=vg=a`$, $`f+g\le1/2`$, $`d\ge0`$ and $`1-x-y\ge dxy`$ with the stated ranges on the inputs. It verifies the explicit inequality leading to (13), using the Mathlib remainder bound for the logarithm.

Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` report exactly `propext`, `Classical.choice` and `Quot.sound` for each of the four printed theorems. Warnings were treated as errors. The existence and marginals of the coupling in general, the spectral proof, the passage to limiting masses, the very small power estimate and rate optimization remain hand arguments.

## Exact finite tests

[coupling.py](coupling.py) uses only the Python standard library. It checks the rigid tails at $`p=1/16`$ and $`p=1/41`$. The first three shapes also enumerate actual parents, every deleted position's section masses, and the full output image. For each coupled pair of other blocks and each choice of mate signs, the script checks in the image itself that exactly the claimed prefix occurs.

| $`(\ell,K,J)`$ | Coupled pairs before adding mate signs | Image size if enumerated | Bound on squared correlation at the two biases |
|---|---:|---:|---|
| $`(2,1,1)`$ | 128 | 56 | $1$, $1$ |
| $`(3,1,1)`$ | 1,536 | 176 | $`1/4`$, $`1/4`$ |
| $`(3,1,2)`$ | 3,072 | 240 | $1$, $1$ |
| $`(4,1,1)`$ | 12,288 | — | $`30/143`$, $`1/9`$ |
| $`(4,1,2)`$ | 49,152 | — | $`1/3`$, $`1/3`$ |
| $`(4,2,1)`$ | 12,288 | — | $`1/3`$, $`1/3`$ |

The exact finite bound uses $`K/\ell,J/\ell`$ in (7). The cases with $`K+J=\ell`$ check the boundary, where the set walk alone gives no strict gain. The fourth shape exercises both terms in the maximum.

For each column with $h$ singly masked blocks in its defect set, the row coupling enforces disjointness and the prescribed repeated row bits at those blocks. Each surviving row gets a factor $`2^h`$ against the column's product weight. The number of such rows times that factor is $`\binom{\ell-J}{K}2^\ell`$, independent of the column. The script checks this and the uniform row sums. It forms the row to column to row transition matrix $G$ by summing outer products, then checks $`\rho^2(I-\Pi)-(G-\Pi)`$ for positive semidefiniteness by rational symmetric elimination, with $`\Pi`$ the uniform averaging matrix. The independently fair mate signs add no correlation.

For a check that the two operations really differ, take $`K=J=1`$. Off the deleted block put the same single one on each side, with all tables mixed and zero mate bits. Both tails are rigid. The particular pair must prefix to output zero. Its decoded tail is all zeros, and **either** prefix occurs in the full image. Replacing representatives is therefore strictly more permissive on this example. The script tests these sections and both image memberships. Twelve further rational parameter checks cover the two branches of the free score estimate. All checks passed.

## Replay

Use the repository root and the adjacent pinned Lean checkout.

```sh
d="$PWD"/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-quadratic
python3 -B "$d/coupling.py"
(cd ../math && lake env lean -j 1 -DwarningAsError=true "$d/Barrier.lean")
(cd ../math && lake env lean -j 1 -DwarningAsError=true "$d/Weights.lean")
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

For the set-walk comparison, searches under both `arxiv:1907.07833` and `doi:10.1109/focs.2019.00021` in the snapshots described in the main proof found the same 49 S2AG citations and no indexed references. The comparison uses the preprint version identified there. The conference text was not separately verified. The one-swap proof is self-contained. Priority and independent review remain open.
