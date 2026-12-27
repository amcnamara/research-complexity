# Periodic patches defeat every fixed product of the previous kind

Use the [finite window test](https://github.com/amcnamara/research-complexity/blob/b4173980cd93c3cbe330ade64c3b9e4a1fb37823/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-slack/windows.md) and [product rule](https://github.com/amcnamara/research-complexity/blob/b4173980cd93c3cbe330ade64c3b9e4a1fb37823/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-slack/packing.md) with any fixed positive even number $d$ of directions. The port encoding costs $2B$ vertices per bundle, up to $B$ true starts. The [independent verdict](https://github.com/amcnamara/research-complexity/blob/43c2bfe688e7d83df62f2b623a7569ebb86c2e78/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-slack/review.md) covers square-root slack. The following test changes the allowance.

Use a blank machine with a running state that on blank stays put, writes blank and loops. It never enters the accepting halt. For every side $w$ take a matching $w$ by $w$ tile patch. Such patches exist by iterating the injection in [Durand, Romashchenko and Shen, Theorem 2](https://arxiv.org/pdf/0910.2415v7#page=6) and restricting. Copy the patch to each plane of a $d$-dimensional torus of side $w$ by projection. All permutations, their commutations and the copying constraints are exact.

Use no cut marks, constant positive signs, the loop instruction everywhere, blank tape symbols and **no heads**. No first-row condition fires. The state, head arrivals, tape updates, sign transitions and all interior matches pass. Only comparisons on edges across the seams can fail. In particular a finite nonperiodic tile set need never tile the entire torus correctly. This also works for a timed empty source compiled with an extra unreachable loop state. Lack of a genuine accepting time is unchanged.

The written rule checks outgoing tile matches. There are at most $`dw^{d-1}`$ origins of wraparound edges. Both endpoints could be checked instead with just a factor two. The enclosing port checks of neighboring bundles all pass structurally. The torus and its encoding are connected. In the original convention, writing $`L=\lceil\log_2(n+1)\rceil`$,

```math
 n=2Bw^d,\qquad B(w^d-dw^{d-1})\le b\le n/2 .
```

For $`w\gt d`$ there are true votes. The integer shortfall bound $`Bdw^{d-1}`$ fits $`\lfloor n/L\rfloor`$ exactly when $`dL\le2w`$. For example at $`w=2^j`$, $`L=dj+\lfloor\log_2(2B)\rfloor+1`$. Thus this single empty source gives unbounded false positives for each fixed product. A rule requiring a fixed wider neighborhood of the same checks still loses only a constant multiple of the seam fraction.

## Resource limit of this repair

Suppose for comparison that the dimension or bundle size could depend on $w$, but the construction still realizes the full product and uses those same comparisons. To have this example fail at large $w$ one needs $`dL\gt2w`$. Merely keeping $`2Bw^d`$ polynomial in $w$ forces bounded $d$ and $`L=O(\log w)`$, so it cannot suffice. In fact $`d\log_2 w\le L`$ already implies the necessary $`L^2\gt2w\log_2 w`$ if the seam bound is to be unaffordable. This is a lower bound on the cost of escaping this test **by these parameter changes**. A changing description would also violate the single fixed compilation requirement.

More generally, if one can fold arbitrarily large valid patches into an empty source's graph, with half votes away from $`o(n/\log n)`$ damaged starts, a graph of that family eventually passes. This bears on the [receiver's sparse failure test](https://github.com/amcnamara/research-complexity/blob/50ad449ea516c226369b328e282ff2c7c355513c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-probability/defects.md) only through the available margin. Its contracting signed counts limit rounding surplus by roots and failures. A flat budget of order $`n/\log n`$ without such an additional constraint can pay for whole seams. The [new construction](graph.md) uses most of the budget even on correct instances.
