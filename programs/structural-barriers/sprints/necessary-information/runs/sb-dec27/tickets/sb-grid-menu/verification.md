# Checking the overlapping stars

The [Lean file](GridMenu.lean) proves the joint probability bound in [equation (14)](construction.md#when-an-unrequested-star-can-still-fail) in a finite rational model. This step is needed because the first fit can hide a tie from the second list, as the [exact history](experiments.md#two-neighboring-errors-really-can-interact) shows.

For scores $x,y$ start with $p$ pairs of independent signs, one per star in each pair. Then add $j$ common signs, each moving both scores in the same direction. Each fresh sign is positive with probability $`3/4`$. The event is that both final scores are nonpositive. The function `shared` uses the two common outcomes with weights $`3,1`$ over four. The function `both` uses the four paired outcomes with weights $`9,3,3,1`$ over sixteen before those common steps.

* `shared_le` bounds the common part by $`3^z`$ when $`x+y+2z=0`$ for integer $z$. In the induction, the two possible changes of the exponent cancel in expectation.
* `both_le` gives $`(3/4)^p3^z`$ with both kinds of signs present.
* `adjacent` starts at zero with $`p=3t`$ and $`j=t`$. The two stars have three exclusive edges each and one common edge, each read $t$ times. The bound is $`(3/4)^{3t}=3^{-6ct}`$.
* `one_reply` gives the exact joint value $`1669/16384`$ for $`t=1`$, which exceeds $`(67/256)^2`$. The single-star nonpositive probability is $`(1+12+54)/256`$ by counting zero, one or two successes. Multiplying two marginal probabilities would underestimate the risk.

The identification of the fixed-edge noise model with the recurrence is by hand. The joint bound is applied to fixed pairs before data-dependent selection. The [earlier margin theorem](https://github.com/amcnamara/research-complexity/blob/c5a1026cb78cc7ff5ece3a17f7dbf5fe66edfc28/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-grid-rounds/verification.md#the-last-opportunity-to-change-a-decision) checks the short final batch fact used in the converse. The information inequalities, binomial estimates, geometric reduction to cycles, choice of list, compression and asymptotic optimality remain hand arguments. This is author verification only.

## Replay

From the repository root with the built sibling `math` checkout use

```sh
ticket=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-grid-menu
python3 -B "$ticket/formal.py"
python3 -B "$ticket/control.py"
node graph/github_math.cjs "$ticket"/*.md
node --test graph/test_markdown_math.cjs
```

The [driver](formal.py) adapts the [pinned round check](https://github.com/amcnamara/research-complexity/blob/c5a1026cb78cc7ff5ece3a17f7dbf5fe66edfc28/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-grid-rounds/formal.py). Both toolchain files must select Lean 4.19.0. It checks Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and each dependency's checked-out revision against the sibling manifest. Lean passed with warnings treated as errors. For each of the four theorems `#print axioms` listed `propext`, `Classical.choice` and `Quot.sound`.
