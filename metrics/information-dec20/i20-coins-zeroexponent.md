# Zero exponent versus vanishing TV, current boundary

**COINS · i20-coins-zeroexponent · partial handback · 20 December 2026.** General equality remains open for one fixed iid prior above minimum wire with decoder-only observations. No counterexample in this record separates the unrestricted rates.

Alice has the input, one fixed-length message and a shared seed at limiting rates $`R,S`$. Bob has the actual product observation. Private coins are allowed. Test the input and reusable report against the iid pair law after averaging observations. The unconditional implications at these budgets are

```math
\text{vanishing TV}\quad\Longrightarrow\ \text{positive lower limit of overlap}\quad\Longrightarrow\ \text{zero overlap exponent}.
```

The [tilted characterization (8)](i20-coins-tiltexponent.md#comparisons-and-the-zero-exponent-boundary) at `046d6e073` and [exactification](i20-coins-zeroexponent-defect.md) at `2c59b4fe8` put the outer tests on one domain of exact iid pair margins with a legal encoder. With $`X,Y,Z`$ whole words and $U$ the auxiliary, both tests use $`I(X;U\mid Y)`$ for wire and $`I(X;U\mid Y)+I(Z;U\mid X)`$ for the sum. Zero exponent means witnesses with $`I(X;Z\mid U,Y)=o(n)`$. Vanishing TV means witnesses at all sufficiently large lengths with $`\mathrm{TV}(q,q_{XUY}q_{Z\mid UY})\to0`$. They need not use the same witnesses.

## What the repairs decide

- [Ordered extraction](i20-coins-zeroexponent-order.md) at `22bc87a13` can remove decoder dependence on a shorter block. It identifies the extra report information after preserving the wire charge. A separation requires a positive excess for every such extraction at infinitely many block sizes. The six-state construction loses over $`0.0048249`$ bits per site under singleton extraction, but retaining the pairs resolves that loss.
- SYNTH's [expander control](i20-synth-boundary.md) at `5b01bd4a5` uses one copy of this pair construction on every edge. Its [postprocessing estimate](i20-synth-postprocess.md) at `8f20855e5` rules out removing the loss by changing the mixed history at a sublinear information cost on each extracted block. This rules out that repair even though a different grouping on the underlying independent factors achieves the rates.
- [Conditional Gaussian test](i20-coins-zeroexponent-gaussian.md) at `3c328cb87` shows that every redesign retaining almost all parity relations on transcript-selected pairs can have TV bounded away from zero even when fixed positive overlap is possible. The optimal constrained limiting TV at half a bit for each resource is about $`0.166064075`$. Without the parity condition both rates can be zero.
- [Projected covariance](i20-coins-zeroexponent-projection.md) at `5e7c31df4` supplies fixed positive overlap from a single finite, legal, mean-correct block design. Under the projected covariance bound, vanishing TV follows at the same limiting rates. The bound is necessary for the stated class of additive corrections retaining the product core. The operator estimate is for a fixed finite design, with no claimed uniformity as alphabets grow.

## Reopening test

A sufficient positive resolution would construct, from any sequence of exact-margin witnesses with sublinear decoder dependence, **new finite legal designs** with correct mean counts, projected covariance bounded by target and arbitrarily small slack in the two budgets (2) of the projected test. The size may grow with the slack. Alternatively it suffices to remove the directed loss in (3) of the ordered test **after redesign**. For a negative resolution, exhibit a finite channel and budgets satisfying the sublinear dependence criterion and force an obstruction for **all** legal vanishing-error protocols at those budgets. A Gaussian argument would need to derive its conditional entropy or structural hypotheses from the channel and budgets, rather than prescribing pair coordination. The [minimum-wire theorem](i20-coins-endpoint-overlap.md) and the [positive observation rectangle theorem](i20-coins-rectangle.md) already handle their respective classes.

The linked notes contain the proof details, scope and Python and Lean checks. Their full probabilistic conclusions await independent review. No priority claim.
