# Two finite steps in Lean

The [Lean file](LadderMenu.lean) checks the pairing of mistakes used in [equation (11)](construction.md#pairing-the-fitted-errors) and the deterministic clipping and summation step used in [equation (7)](converse.md#keeping-the-whole-length-in-the-bound).

## Horizontal mistakes

Represent a horizontal mistake by its crossing position, with two entries at the same position if both rows are wrong. Under correct end rungs the face equations make this a nondecreasing list of even length when sorted. The function `pairs` groups consecutive entries.

* `unpack` gives the original list exactly on concatenating those pairs, including multiplicity and order.
* `rung` says the **number** of pair intervals $`(a,b]`$ containing a given rung $j$ equals the number of horizontal mistakes at positions strictly below $j$ reduced modulo two. The intervals therefore never overlap at a rung. Using the face equations, these are exactly the wrong rungs. The theorem allows any number of repeated positions.

The parity rule obtained from the face equations and the interpretation as feasible moves are by hand. The [exact test](experiments.md#exhausting-the-local-moves) also checks the full edge masks including the two different rows.

## Accumulated conditional risk

For a sequence $g$ of real values, `total g n` sums entries at indices zero up to but excluding $n$. Apply this with $`n=B-1`$ and entry $`i-1`$ equal to the conditional expected crossing error at crossing $i$. The definition `kept` includes an entry only when the inclusive prefix sum is at most one.

* `nextTotal` expands a prefix by one entry. `clipped` bounds each retained prefix by the minimum of one and the original prefix sum.
* `parts` proves summation by parts. `weighted` bounds the retained weighted sum for decreasing weights ending at zero by the sum of first differences times the corresponding clipped prefixes. Use weights $`((B-i)/B)^2`$ at zero-based indices $`i-1`$, including zero at $`i=B`$.

The conversion of the report guarantee into conditional errors, likelihood and information estimates, overflow budget, probability bounds, concentration, compression and limits are hand deductions. The [earlier margin check](https://github.com/amcnamara/research-complexity/blob/c5a1026cb78cc7ff5ece3a17f7dbf5fe66edfc28/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-grid-rounds/verification.md#the-last-opportunity-to-change-a-decision) treats the short second batch. No independent verification is implied.

## Reproduce

From the repository root with dependencies built in the sibling `math` checkout, run

```sh
ticket=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-ladder-menu
python3 -B "$ticket/formal.py"
python3 -B "$ticket/control.py"
node graph/github_math.cjs "$ticket"/*.md
node --test graph/test_markdown_math.cjs
```

The [driver](formal.py) follows the [square build](https://github.com/amcnamara/research-complexity/blob/0257b263b3d20640402f86dcdaf5fa6d5c2a42c7/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-grid-menu/formal.py). It checks both toolchain files for Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and the revision of every package in the sibling manifest. Warnings were treated as errors. All six declarations passed. `#print axioms` listed `propext` and `Quot.sound` for `unpack` and additionally `Classical.choice` for the other five.
