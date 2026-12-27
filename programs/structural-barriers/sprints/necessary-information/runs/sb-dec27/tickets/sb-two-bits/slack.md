# Slack in the four-value argument

The [two-bit conclusion](https://github.com/amcnamara/research-complexity/blob/734ece42794c8ff009d05d7b5554677a3df28e31/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/proof.md) actually survives a fifth first label. This is a sensitivity check on that proof, with the same separate error, exact second bit, factored domain and public-coin order. It does not give an upper bound at three unrestricted binary bits. Five labels require three bits of storage.

Use five coordinates in the Hilbert space. The first vectors still have norm one. Test directions have norm $`\sqrt5`$. Keep the refinement and the parameters in (2) and (3) unchanged. Here are all numerical modifications.

* Center the five label indicators by the uniform vector. The squared norm is $4/5$, hence (2) of the [resampling note](resampling.md#later-steps) gives at most $`2/25`$. Require consecutive changes in the supplier set $D$ to have norm below $`29/100`$. Then $`\Pr[D]\ge1-(2/25)/(29/100)^2\ge1/21`$ and $`\sqrt5\cdot29/100\lt2(13/40)`$.
* Select opposite estimated scores with both magnitudes at least $`0.324`$. With $`0.001`$ accuracy this catches reversals at $`13/40`$. The change of first resampling scores after appending the block alone exceeds $`0.001`$ with probability at most $`5\cdot10^{-6}`$. So the total conditional error on $D$ for the test is at most $`315\cdot10^{-6}`$. On an accurate selection the two relevant signed margins have magnitude at least $`0.322`$ with opposite signs, giving score at least $`(7\cdot0.322-1)/6=0.209`$.
* If the selection probability given $D$ were at least $`0.99`$, the conditional score would exceed the five-label bound in (1) of the resampling note. Indeed

```math
0.209(0.99-0.000315)-(4/3)0.000315
\gt (2.237-1)/6
\gt (\sqrt5-1)/6.
```

Thus the proceed event has mass at least $`1/2100`$.

* The fine score deviation bound at $`0.004`$ is now $`5\eta/16`$ per tile. Two such failures still have mass below $`\eta`$. The resulting coarse magnitude is at least $`1/3-0.004-0.001\sqrt5\gt13/40`$.
* Require $`\|h-g\|\le0.004`$. This fails with probability at most $`1/((2K+1)(0.004)^2)\lt4\cdot10^{-6}`$. The score and conflict changes are below $`0.01`$ so all graph thresholds still work.

All five names can be transmitted in fixed three-bit probe blocks. The total loss in the distributional success estimate remains below $`10^{-4}`$, yielding advantage at least $`1/4200-10^{-4}\gt1/10000`$. Use a correspondingly larger constant number of repetitions. The remainder of the uniform argument is unchanged.

The same calculation has a genuine numerical boundary. At exactly $1/3$ margin the comparison of opposite signs guarantees a score of $`2/9`$ on accurate selections. For six values (1) gives only $`(\sqrt6-1)/6\gt2/9`$. That inequality alone cannot force a positive probability of no selection. This is a limitation of the estimate. The [six-value protocol for independent erasures](https://github.com/amcnamara/research-complexity/blob/90fd425e508c4a8a246947570935548d04c86dc7/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/six_values.md) has a different hypothesis from the dependent hyperplanes of the linear lower-bound example.

The [exact arithmetic replay](replay.py) checks both sets of scalar bounds. The substitution in the proof is by hand. This corollary is outside the four-coordinate Lean declarations and awaits independent review.
