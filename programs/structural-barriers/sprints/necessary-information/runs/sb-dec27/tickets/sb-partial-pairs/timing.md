# What changes if the label arrives before the first design?

This control explains why the [initial numerical forecast](prediction.md) failed. Keep the matching-only channel, total worst path charge, second menu fixed by public tape, report cap and error requirement. Give the observer the label before choosing the first list and let that list depend on the label. This is a change to the experiment. The reader still gets no matching side information.

In this earlier experiment the optimal leading coefficient, over arbitrary labels or for direct disclosure, is

```math
\frac{a_V+a_I}{4}=4.1360547720\ldots . \qquad (22)
```

To prove the lower bound, keep the original label inside the refinement. Couple the residual first records after fixing the refined cell and the original tape. The first design is now a function of these data, so the conditional transport argument of [equation (8)](refinement.md#using-1-without-changing-the-first-design) still works. It only needs a fixed first list at the chosen cell. In [equation (9)](charges.md) classes were defined conditional on the design and cell. Independence of the paid noises and the global menu information bound survive. The use of independent first design and matching comes later in [the incidence step](optimum.md#arbitrary-labels), which we omit in this control.

Each marked ladder can save at most $`dL`$ per crossing by (16), and an unmarked one cannot save anything. By (1) the expected marked fraction is at most $`1/2+2\eta^2`$. Consequently the cost per crossing is at least $`(a_I-d/2)L-o(L)`$. Dividing by two sites per column gives the lower side of (22).

Conversely, direct disclosure always identifies exactly half the ladders. Give them $`t_V`$ votes per horizontal edge and use $`t_I`$ on all other ladders, with the same anchor and rung votes as in [equation (20)](optimum.md#a-fixed-first-list-for-the-direct-label). No coverage abort is needed. The universal subset menu, independent contributions across true pairs conditional on the matching, caps and single report in (21) apply unchanged. The worst first cost is constant across labels since the two group sizes are fixed. This proves (22). The timing penalty for making the first design before the label is therefore $`(a_I-a_V)(1/\sqrt2-1/2)/2\gt0`$. The original forecast priced this earlier experiment.

## Precision of the leading comparison

For either assigned optimum $T$, the following form of [equation (15)](optimum.md) makes the order of quantifiers explicit. There is an absolute $K$ such that for every sufficiently small $`\eta`$ there is $`n_0(\eta)`$ with

```math
\left|\frac{T}{m}-CL\right|\le K\log_3 L
\qquad(n\ge n_0(\eta),\ 4\mid n). \qquad (23)
```

In [the proof of the extra charge](charges.md#a-deficient-class-has-simultaneous-survivors) take $`\tau=8000\log_3 L/L`$ for large $L$. Every proposed deficient class then has $`\Delta\ge4000\log_3 L`$. The divergence bound on hits is $`O(L^{5/2}3^{-0.055\Delta})=o(L^{-2})`$, so the baseline $`\tau/9`$ still leaves probability at least $`1/L`$. The marked reserve mean on eligible designs is at least of order $`L^{-7/2}3^{0.10\Delta}`$. The simultaneous group and second score estimates are otherwise unchanged. The contradiction uses $`3^{0.005\Delta}\ge L^{20}`$ against the required $`O(L^{14})`$. The average loss in (9) is thus $`O(\log L)`$. The $`\eta^2`$ loss in (17) and dropping a single crossing per ladder cost $`o(1)`$ per site. For the upper bound take $`\beta=1/L`$, which is fixed for the inner growth in $n$. The difference from the limiting prefix size costs $`O(1)`$ per site, in addition to the explicit $`O(\log L)`$ in (21).

Hence the limits as $`\eta\downarrow0`$ of the inner lower and upper limits of $`T/(mL)`$ both exist and equal $C$. This decides the leading comparison even in the presence of finite-size oscillations. It leaves open convergence of the unscaled per-site optimum at an individual fixed slack. In particular one cannot infer subadditivity by concatenating direct labels on disjoint sets of ladders. A uniform matching can pair vertices across those sets. The proof imposes no quantitative joint growth regime for $n$ and $`1/\eta`$.

## If the site arrives before all reads

For this separate control allow the first list to depend on the requested site. The best worst total reads are asymptotic to $`B\log_3 B`$ with either label rule. The [two-list parity control](https://github.com/amcnamara/research-complexity/blob/c5a1026cb78cc7ff5ece3a17f7dbf5fe66edfc28/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-grid-rounds/early.md) uses $`2s\log_3 s\,(1+o(1))`$ reads on $s$ independent noisy signs. As in [the earlier ladder reduction](https://github.com/amcnamara/research-complexity/blob/15b4630b3f43ce363f7a0a2f74e4962d93e08242/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-shared-flip/timing.md#if-the-site-is-given-first), take $`s=\lfloor(B-1)/2\rfloor+2`$. The upper bound uses the shorter top path, the anchor and possibly a rung, adjusting by the exact late top parity for the right path. The $`m2^s`$ possible lists fit for sufficiently large $n$ at each slack and one report bit suffices.

For the farthest bottom query, assign equal bits within levels $`i+\min(j-1,B-j)`$ with row $`i=0,1`$ and column $`1\le j\le B`$, all other ladders zero. Take the level zero bit and successive differences independent fair. Every useful read sees just one of the $s$ signs. Both endpoint parities are constant, and all matching labels, the entire matching and all early flips together are independent of these signs. They can be included in free randomness in the lower test. Thus this control removes the need for a common report supporting every possible question.
