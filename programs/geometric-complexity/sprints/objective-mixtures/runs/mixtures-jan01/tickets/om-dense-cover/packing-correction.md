# Correction to the common slack test in the packing bound

DENSE · [faces](../../../../../../OBLIGATIONS.md). This correction supersedes the inference from (5) to (6) and the test choice in section 3 of [packing.md](packing.md) at `1d09588f1d15698c39936d059a8f7f4de8d16ee7`. The pinned text remains unchanged. Credit for the failed inference, the adverse example and the proposed doubled-background repair goes to CHECK, [background.py](../om-check-packing/background.py) at `d932fa46f1eb2f64572ec492b377f9848c3b1ea3` and [Background.lean](../om-check-packing/Background.lean) at `773f1e816f5305f9acc865812c3290d37516c39f`.

## What fails

With the notation there, for a point $q$ and unit law $`\mu`$ the sum of residuals is exactly

```math
 r_q(t_0)+\mathbb E_\mu r_q
  = q\cdot W(J+t_0+\mu)-h[J]-\phi(W(t_0+\mu))
                       -\big(h[J]-q\cdot W(J)\big).
```

I omitted the last term. The single-background estimate (5) does not bound that deficit from above. With $`\mu=t_0`$ and $`D_*\gt4M`$, (4) gives $`2r_q(t_0)\le2M-2D_*\lt-2M-D_*`$ for **every** point. The failure also reaches the intended comparison laws. I replayed the cited Python file at its pin. It gives 384 erroneous mixed entries at the zero winner, over 17,296 physical triples tested per coloring, and checks 512 entries at a different winner. The full prefix gain is 524,288.

This breaks the proof of (2) in the positive-discrepancy blocks, hence also (8), (9) and the three headline consequences on marks, direction covers and segments as originally justified. The [earlier tests](packing-checks.md) checked particular successful columns and arithmetic conditional on the sum bound. They did not establish the missing bound for a winner selected by the single-background price. The [original single-block dichotomy](cells.md) uses a different argument, with a divisor allowed to depend on its column. That proof, [the earlier local test](local.md) and [the tree construction](trees.md) do not use the broken step.

## Corrected argument using the review's test

Use only the [comparison laws](cells.md#5-a-slack-table-close-in-mean-to-monochromatic-triples) $`\mu_x`$ in the positive-discrepancy blocks. For the associated coloring $x$, the distinguished triple $`t_0`$ is monochromatic and every atom of $`\mu_x`$ is mixed. In sections 2 and 3 take the support test

```math
                  W(2J+t_0+\mu_x) .
```

Leave $`r_q(t)`$ and (4) exactly as before, with **one** copy of $J$ in each residual. For this restricted family the replacement for (5) is

```math
 h(W(2J+t_0+\mu_x))\ge 2h[J]+\phi(W(t_0+\mu_x))-2M-D_* .             \qquad (5')
```

Indeed remove the steps in reverse order in any pure decomposition. Each fresh pair margin formerly equal to one is now two. Consequently the three noninput even corners have weights $`2-z_i`$, and each odd one has weight $`z_i`$, initially only bounded by $`0\le z_i\le2`$. Replace them by two copies of the three fixed atoms and $`z_i`$ units of input. Set the fixed atoms aside. The price is preserved by parity and the cost increase remains $`z_i d_i`$. Since the inserted input was the previous odd output, $`z_{i-1}\ge z_i`$.

The restored old decomposition of $`W(t_0+\mu_x)`$ includes at least $`z_1`$ mass on $`t_0`$. Its monochromatic mass is exactly one. This is a linear reading of the edge price, since each mixed triple cuts two edges and the total atom mass is a third of the edge sum. All masses are nonnegative, hence $`z_1\le1`$. The prefix estimate therefore applies with the original $`D_*`$. The two units of old mass lose at most $`2M`$ relative to $`\phi`$, proving (5') by pure interpolation. The bound on $`z_1`$ would be unjustified for arbitrary unit laws.

Now choose any winner on the doubled test. The sum of the two residuals subtracts exactly $`2h[J]+\phi(W(t_0+\mu_x))`$ from this attained support, so (5') gives the first line of (6). Each upper bound in (4) still holds independently. Thus $`\mathbb E_{\mu_x}r_q\ge-3M`$, $`\mathbb E_{\mu_x}|r_q|\le5M`$ and $`D_*\le M-r_q(t_0)\le D_*+4M`$. In section 3 use (3) on the **sum of the doubled tests**, one per block. It gives the required joint winner for these tests, and the divisor remains fixed per block. The mean error estimate and subsequent packing and conditional arguments then apply with the same constants.

This is the author's application of the review's proposed repair. The claims rely on this replacement, with the original unrestricted statement of (6) withdrawn. This note makes no independent review decision.
