# Signed rank on the whole cone

**Decision — Open.** The fixed-partition rank condition has no established superpolynomial cost bound here. There is also no small witness here for all prices. The strongest positive result is an equivalence to an exact requirement on **all simple apex walls in a smaller dimension**. The strongest failure test attains uniform accuracy at every price and the entire rank on every ray of any prescribed polynomial bit budget while failing **every generic signed cone**.

## What exactly remains to be charged?

Use the [signed face report](../../reports/shared-face.md) at `324856b5f06d2e90139414ca5830974b421de6bf` and the [anchor report](../../reports/anchor.md) at `2de14f5184095ff3a06eb16240f82d47e2ebc864`. Inputs are the projected prices and zero. Count every physical binary addition or maximum once, allowing arbitrary slack, bypassed gates, repeated inputs, depth, sharing and redesign. Use the fixed partition with $`b=\lfloor d^{1/3}\rfloor`$, $`t=\lfloor d/b\rfloor`$, the same normalized sign word in all blocks, and the prescribed zero spares. Test the sum of the exposed direction spaces of all physical maxima for rank $`r=1+t+\binom t2`$ throughout every generic relative interior. There is no output requirement.

Let $`R(d)`$ be this minimum size and $`L(k)`$ the minimum size for a nonzero exposed maximum direction on every generic apex wall of the $`k=b-1`$ bit pyramid. [The section proof](sections.md) gives

```math
        L(k)\le O(R(d)+tb^2),\qquad R(d)\le O\big(r(L(k)+d^2)\big).
```

The same stretched-exponential question therefore remains on the smaller walls. Only directions are tested. Doubling the raw inputs preserves all ranks and makes every maximum's heights even. No parity sufficiency, optimizer, or resolution of the [parent minimum-size question](../../../../SPRINT.md) follows.

Here is the exact missing operation for $`L(k)`$. Let $P$ sum all maximum-wire slope polytopes once each. Write $C$ for the ordinary base at height zero, $e$ for the apex and $`X=\{w:e\cdot w\ge h_C(w)\}`$. At a vertex $p$ of $P$ fix the same reference at each use of each predecessor. The cone of opposite-minus-chosen comparison rows, including strict ones, is $`\mathrm{cone}(P-p)`$. Call $p$ high when this cone contains $`C-e`$. Its closed normal cone $`N_p`$ then lies inside $X$. The requirement is exactly

```math
                           X=\bigcup_{p\ \mathrm{high}}N_p .
```

Indeed, in a passing graph no open cone of unique exposure can cross the boundary of $X$. Use density from the interior and polarity for one direction. Conversely a boundary point with unique exposure would lie in the interior of its sole high normal cone, which is impossible. The [move proof](moves.md) gives equivalent unit-load constraints and an exact Minkowski summand criterion.

One must charge how the **same shared predecessors** can generate these high traces while covering every intermediate price. Taking a convex hull in this union loses the desired conclusion. A specific sufficient bound on simultaneous nonnegative coefficients, and its falsifier if only selected approaches are retained, appear in [the ordered-price test](levels.md#all-approaches-and-a-missing-cost-bound). The next test is whether such a joint choice can be controlled using all tied restrictions at a multiple contact, including each subsequent price of those restrictions. The current argument does not provide that step.

## Decisions on competing explanations

| Test | Result |
| --- | --- |
| [One fixed face, all trees](contributors.md) | Every tree can be forced. Even after joint witness choice, raw graphs can have disjoint nonzero contributors on opposite dense patches. After polynomial redesign the same $r$ labels can suffice with [fixed lines per sign](sections.md#fixed-witnesses-after-redesign). |
| [Unit moves on the physical graph](moves.md) | Upward motion can require a full-dimensional mixture. Downward motion has unit length for jointly exposed base vertices, and can have exponentially small available length for others. Loads must merge at every shared predecessor. |
| [Many costly coefficient supports at one trace](levels.md) | The forbidden singleton intersection pattern forces many large rectangle covers after arbitrary choices. Cubic-size comparisons pass even all permutations of the selected approaches and miss generic walls. The positive odd-cut slack support for matching has a polynomial rectangle cover. |
| [All bounded integer prices and extreme rays](rays.md) | Two-coordinate comparisons of polynomial size in dimension and the chosen bit budget attain the whole price annihilator on the grid. Selected high cones can recover the exact base by dual intersection. The union still fails. |
| [Uniform accuracy at all real prices](precision.md) | At every exposed vertex a single shift of size $`2^{-B}`$ admits the whole inward half of the unit box. Even the corresponding approximate summand inclusions leave the generic failures intact. |
| [Exact integer miss](bits.md) | With $a$ physical additions and price dimension $N$, a miss has a witness of bit length at most $`a+O(N\log N)`$. The coefficient of $a$ is sharp at fixed dimension. The required budget can therefore depend on the supplied graph. |

## Review status and reproduction

These are candidate structural arguments. The cited comparisons, including [star directions and signed blocks](contributors.md#controls-comparison-and-coverage), and the literature locators and gaps are recorded in the individual proofs. The rectangle count uses Kaibel and Weltge. The determinant and folding arguments use standard operations. Independent review and priority remain open. No other run's decisions are inferred.

The eight Lean files cover the algebra, finite counts, transport and local inequalities identified in the notes. The seven integer and rational replays are finite tests. Neither substitutes for the written global face, sharing and cost arguments. Run from the checkout root.

```sh
D=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-sum-centers
for f in replay sections moves levels mirrors precision minors; do python3 -B "$D/$f.py" || exit 1; done
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" && for f in Mask Fold Section Moves Levels Mirrors Precision Minors; do "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/$f.lean" || exit 1; done)
node graph/github_math.cjs "$D"/*.md
node --test graph/test_markdown_math.cjs
```
