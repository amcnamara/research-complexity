# Formal coverage of the paired test

Run these commands from the repository root with the pinned sibling `math` libraries built.

```sh
ticket=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-shared-flip
python3 -B "$ticket/formal.py"
python3 -B "$ticket/control.py"
node graph/github_math.cjs "$ticket"/*.md
node --test graph/test_markdown_math.cjs
```

The [driver](formal.py) checks both Lean toolchain files for 4.19.0, the Mathlib revision `c44e0c8ee63ca166450922a373c7409c5d26b00b` and every package checkout against the sibling manifest. In a temporary directory it compiles [the two parity cells](https://github.com/amcnamara/research-complexity/blob/31c1472666f2d06408606a4431f8c928f026d211/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-circular-menu/CircularMenu.lean) at `31c1472666f2d06408606a4431f8c928f026d211` and [the likelihood inequality](https://github.com/amcnamara/research-complexity/blob/d6d6c78e1423a5b60b4fc7868c0fd497917ae8a4/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-early-parity/EarlyParity.lean) at `d6d6c78e1423a5b60b4fc7868c0fd497917ae8a4`. It checks [SharedFlip.lean](SharedFlip.lean) against these imports with warnings as errors.

## Checked statements

* `SharedFlip.cancellation` proves (1) for arbitrary bits.
* `SharedFlip.partner` works on a finite set of blocks with original error indicators, gaps and the actual flip of the unit parity. The predicate `Survives` encodes agreement, every gap above the unit cutoff and a wrong block above the individual cutoff. It implies a wrong high-gap block and either a flip or **another** originally wrong block above the unit cutoff. The other block need not survive.
* `SharedFlip.repairBound` integrates this implication over a finite set with nonnegative masses. Write $`A_i`$ for an original wrong displacement above the high cutoff, $`B_i`$ for one above the low cutoff and $F$ for the unit flip. Assume the mass of $`A_i\cap F`$ is at most the product of the two masses, and likewise for $`A_i\cap B_j`$ when $`j\ne i`$. Writing $S$ for the event in the preceding bullet and $M$ for the mass function, the conclusion is

```math
M(S)\le\left(\sum_i M(A_i)\right)\left(M(F)+\sum_j M(B_j)\right).
```

This is the finite inequality in [the simultaneous error bound](construction.md#the-cost-of-hidden-simultaneous-mistakes). In the ideal experiment the product bounds hold with equality from independent measured blocks at a fixed word, and the unit flip is either identically zero or independent.

* `SharedFlip.lowerFactor` checks the [inequality of (14)](converse.md#conditional-risk-with-the-actual-second-list) for any finite nonnegative second-record weights and valid probabilities, with normalization $`0\lt Z\le1-e`$. It uses the prior estimate with $`e/(1-e)`$ to get the weaker factor $`\max(r,e)`$ used here.

All four declarations and the nine imported ones passed. `#print axioms` reported no axioms for cancellation and only `propext`, `Classical.choice` and `Quot.sound` for the other named declarations. The probability model, identification of the events and posterior weights, binomial estimates, sampling and selection arguments, compression and limits are hand proofs. The [early question control](timing.md#if-the-site-is-given-first) relies on a pinned hand argument. Independent review remains open.
