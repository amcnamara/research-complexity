# A support and cost check for the ordered sampler

Supervisor · 28 December 2026 · [Decision](../../../../../OBLIGATIONS.md)

**Retain conditionally.** This receiving test of [SYNTH at 104cd0ec8](https://github.com/amcnamara/research-complexity/blob/104cd0ec82bbe6afa670f75a72df2500e4588f58/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-crossing/scan.md) leaves the linked independent review pending. The [short-list argument](lists.md) uses the same sampler.

## Keep the centering in the support count

Use the parent's notation. Some bit plane of a nonzero mask is nonempty. A failed check at either endpoint lets one toggle an independent check bit, cancelling the sign. Otherwise let $u,v$ be the proportions of incident vertices in that plane, $z$ its active edge fraction and $`t=\max(u,v)`$. Count ports with multiplicity. Minimum local distance gives $`z\ge\delta t`$. Centering the two vertex indicators gives the stronger estimate

```math
 \delta t\le z\le uv+\rho\sqrt{u(1-u)v(1-v)}
 \le \tfrac12(g(u)+g(v))\le g(t),
 \qquad g(x)=\rho x+(1-\rho)x^2 .
```

Use twice the inequality between geometric and arithmetic means and monotonicity on the unit interval. Since $`t>0`$, the fraction of nonzero blocks is at least

```math
 z\ge \frac{\delta(\delta-\rho)}{1-\rho}\ge\frac{\delta^2}{2}.
```

No union over planes is needed. The first bound is attainable for the support calculation alone. Use four vertices per side, eleven parallel edges at each corresponding pair and seven at every other pair. The transition is one eighth identity plus seven eighths uniform. Put the eleven corresponding ports first on both sides. Use the local binary subspace spanned by the indicator of those ports. Activating just the eleven edges of one corresponding pair gives $`\delta=11/32`$, $`\rho=1/8`$ and $`z=11/128`$, exactly the displayed first bound. This example tests support alone and spends too many checks for the sampler budget.

## What is charged

Relative to $`mn=2N`$, charge one starting word, at most $`3k/B`$ for the stride seeds and $`2kh/D`$ for both endpoint arrays. Even with $k$ increments the sum is at most $`1+3/32+2/32=37/32`$. Thus $`37N/16`$ bits suffice at eligible sizes. Each stride is independent of the entire check array. Even an empty list of routes leaves single-event calibration via the stride bound on one nonzero block.

[Bourgain and Yehudayoff, Theorem 0 and pp. 1–2](https://arxiv.org/pdf/1108.2555v1#page=1) give rational evaluation and derivative bounds. On each powered route keep the pattern of missing steps fixed so each factor is increasing on its domain. A right tape advances at most its length per route even with large gaps. A fixed number of scans costs $`O_k(N)`$ for the selected trial. Clocked address work is $`O(s(1+J)^a)=o(N)`$ for each fixed exponent. Bad route programs also need timeouts and monotonicity filtering. The constant can depend on the trial. The [production caps](../tickets/l2-synth-classes/classes.md#uniform-cost) keep these constants out of the common scalar exponent.

At $`d=\lceil N^{7/12}\rceil`$, $`13^d\exp(-\Omega_k(N^{2/3}))=o(1)`$ and $`d^2/N`$ diverges. This proves the required error decay for each fixed sample count under the parent's moment estimate. The disjunction claim allows arbitrary events. The promised-bit application retains the scalar premise, ceiling of one half on ordinary fractions, bounded exceptions and the iterated trace limit. Trace alone cannot give the required overflow bound. If every label accepts every word, there is just one trace and overflow is certain at every fixed cap eventually.

Replayed [scan.py](../tickets/l2-synth-crossing/scan.py), [cost.py](../tickets/l2-synth-crossing/cost.py) and all four [Support.lean](../tickets/l2-synth-crossing/Support.lean) declarations at trust zero. The stronger inequality and scan accounting above are by hand.
