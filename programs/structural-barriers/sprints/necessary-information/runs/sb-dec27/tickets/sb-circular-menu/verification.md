# Machine coverage of the conditional parity step

The [Lean file](CircularMenu.lean) concerns [inequality (9)](parity.md#a-lower-bound-at-the-selection-time) and the [late revelation control](timing.md#exact-closing-parities-after-selection). It works with exact reals.

| Declaration in `CircularMenu` | Meaning |
|---|---|
| `twoCells` | The sum of two lesser joint masses equals the smaller of the two individual parity risks. This is the equality in (20). |
| `weighted` | If the complement has first even probability $w$, paying each cell with its appropriate weight retains at least $`\min(w,1-w)`$ times that sum. |
| `integrated` | Sum over the two groups' second replies with arbitrary nonnegative masses. The same lower bound holds after division by any normalization in $`(0,1]`$. |
| `slope` | In the two path sums the request and error exponents both change by $`-(\lambda_y-\lambda_x)d`$ before rounding. |

For `integrated`, take $i$ to be the pair of second reply records in the two groups and $`a_i`$ its probability under the independent product law. The parameters $`p_i,q_i`$ are the posterior odd probabilities in this law. Use $w$ for the first probability of even parity in the complement and the normalization for the probability of the imposed parity at the first record. These identifications and why the stated average is the Bayes risk are hand deductions. The algebra permits zero weights and ties.

The [open verification](https://github.com/amcnamara/research-complexity/blob/a9d740bec439c4fb971e64123040d2c3f85c67df/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-ladder-menu/verification.md) covers the ordered pairing within a path. The reduction to a product conditioned on one parity, interval votes, information budget, density argument, estimates with noise, displacement tests, caps, report and limits here are by hand. Machine checks of the displayed algebra do not certify those deductions or supply an independent review.

## Replay

With the sibling `math` packages already built, from the repository root run

```sh
ticket=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-circular-menu
python3 -B "$ticket/formal.py"
python3 -B "$ticket/control.py"
node graph/github_math.cjs "$ticket"/*.md
node --test graph/test_markdown_math.cjs
```

The [driver](formal.py) follows the [open replay](https://github.com/amcnamara/research-complexity/blob/a9d740bec439c4fb971e64123040d2c3f85c67df/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-ladder-menu/formal.py). It checks the two Lean 4.19.0 toolchain pins, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and all sibling package revisions against the manifest. With warnings as errors, all four declarations passed. `#print axioms` listed `propext`, `Classical.choice` and `Quot.sound` for each.
