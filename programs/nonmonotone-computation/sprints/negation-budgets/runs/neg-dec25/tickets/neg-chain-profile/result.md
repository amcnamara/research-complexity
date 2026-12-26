# A prescribed acceptance profile can force maximal-order guard mass

**CHAIN · [middle](../../../../../../OBLIGATIONS.md) · candidate.** Yes, even for majority. At the requested signed advantage $`\gamma=\Theta(\log_2 N/N)`$ the least possible signed subcube mass of the mean guard, to uniform error $`\gamma/16`$, can be

```math
\Theta(2^N/\sqrt N)
```

over **every one-NOT law preserving the profile**, without a gate bound on the replacements. The upper bound holds for every mean guard. The lower bound has exponential rate one. In particular it exceeds the proposed $`2^{(1/2-\delta)N}`$ allowance for each fixed $`\delta\gt0`$.

## Witness and quantifiers

Use an external input-independent choice among three charged binary circuits, with one NOT each, unrestricted sharing and $`O(N^2)`$ gates per draw. Every bit is essential to the total increasing target. The [profile](profile.md) has three declines on every maximal chain. They sum to one. A fall in an answer requires the guard to rise, so the three declines use the entire possible increase of the mean guard.

* [Exact observations](rigidity.md) on six consecutive layer averages determine even the **distribution of the guard functions**. They must be the three specified thresholds with their original probabilities. Adding the bottom and top acceptance means determines the joint distribution of guard and answer functions. The gate implementations can differ.
* [Noisy observations](mass.md) on these six averages, each within $`1/256`$, still force the same mass order. This holds even for constant signed advantage up to $`1/3`$ and guard approximation error up to $`1/48`$. At the requested scale [two averages suffice](drop.md). A single central decline exceeding $`1/3`$ by a constant forces the full order.
* [The boundary](redesign.md) is sharp for a single observed decline. At $`1/3`$ the exponential rate is still one but the full order can fail. For each fixed smaller positive decline an entire profile permits an exact redesign of rate below one. Below $`1/12`$ this example even admits rate below one half. The optimal rate for smaller declines remains open.

## Decision for simulation

[Changing a law](repair.md) to meet the proposed mass cap can require changing the Boolean answer function on **more than three quarters** of the draws under every coupling. This applies even to replacements permitted to abandon the original success guarantee. A positive fraction of the original draws can still be retained in a successful replacement.

When only the target and advantage matter, a different law of positive draws has guard zero and exactly the required advantage everywhere. The original mean guard itself is constant on every layer, so large mass is also compatible with perfect within-layer agreement. A general implication to the mass test would have to allow substantial changes of law. The universal middle-layer problem remains open.

[Checks](checks.md) cover three Lean files and two Python replays. The full argument is a hand proof awaiting independent review. [Prior work](prior.md) gives a weaker exponential conclusion after a reduction. Priority is unresolved.
