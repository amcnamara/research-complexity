# If the observer learns the index first

Let $`s=2B-1`$, $`L_s=\log_3 s`$, $`D_s=\sqrt{(3/2)L_s\ln L_s}`$ and $`c=\log_3(2/\sqrt3)`$. Whenever a report bit fits, the worst early-question cap **divided by** $s$ is

```math
\frac{L_s-\tfrac12\log_3 L_s}{c}+O(1)
\quad\text{in one list},\qquad
2L_s+(2+o(1))D_s
\quad\text{in at most two}.
```

These costs are independent of the number of grids. For comparison the [fully adaptive early cap](https://github.com/amcnamara/research-complexity/blob/162aab31a37ce8dcaa117da2d7314da742eca4ae/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-square-reads/converse.md#if-the-index-is-known-in-advance) divided by $s$ is $`2L_s+O(1)`$.

## Path upper bounds

Read the anchor and the successive edge parities on a shortest path to the site, at most $s$ measurements before repetitions. Send one bit, their estimated XOR. With one list use the stated one-list expression rounded up for repetitions per measurement, choosing the additive constant so that [(2)](batch.md#fixed-counts) gives error at most $`1/(12s)`$ each.

With two lists use $`k=\lceil2L_s+2(1+\xi)D_s\rceil`$ repetitions per measurement first, for any fixed $`\xi\gt0`$. Request fresh majorities of $`\lceil\log_3(12s)/c\rceil`$ replies each for measurements whose absolute first margin is below $`\log_3(12s)`$. Other decisions keep the first majority. By the likelihood identity and fixed-count tail bound, total error without a cap is at most $1/6$. The request probability $u$ is $`o(D_s/L_s)`$ by [(4)](batch.md#moderate-deviations-of-the-first-count). Abort to a default bit if more than $`\lceil su+s/L_s\rceil`$ requests are needed. Independence across the path and Chebyshev give probability at most $`L_s^2/s=o(1)`$. The second cap costs $`o(sD_s)`$. Let $`\xi`$ decrease to zero.

## Lower bounds for parity

Ask for the opposite corner in a fixed grid. Use the earlier diagonal experiment. Make the bits constant on each diagonal of fixed row plus column, and put zeros on all other grids. Choose the anchor and the successive differences of the diagonal values as $s$ independent fair bits. Every useful read is a noisy copy of exactly one of those bits, and the answer is their parity. Grant the reader the entire transcript and all tapes.

At a leaf the posterior factors. The best possible absolute bias for the parity is the product of the individual absolute biases by independence. For one list of counts $`k_i`$, the expected bias conditional on the design is $`\prod_i(1-2p_{k_i})`$, with $`p_k`$ the single-bit Bayes error. There must be a design of bias at least $1/3$, whence $`\sum_i p_{k_i}\le(\ln3)/2`$. The fixed-count part of (1) applied to a uniform bit with $`\eta=1/s`$ proves the lower bound.

For two lists, condition on the first history and all tapes. Let $`G_i`$ be the conditional expected final Bayes error of bit $i$ given its first margin and assigned second count. Under this conditioning the bits still factor and so do their fresh second replies. The expected absolute parity bias is $`\prod_i(1-2G_i)\le e^{-2\sum_iG_i}`$. Its unconditional mean must be at least $1/3$. Hence the event $`\sum_i G_i\le1`$ has probability bounded below by a positive constant. This need not imply a small unconditional mean of the sum.

Use the [charges in the batch lemma](batch.md#averaging-over-all-initial-designs) with $`L=L_s`$, $`D=D_s`$ and fixed $`0\lt\xi\lt1`$. For clarity, given the first counts $k_i$, assign random additional charges depending **only** on the first margins $V_i$.

* If $`k_i\le1.9L`$, put $`d_i=L-k_i/2`$. Charge $`3d_i`$ when $`V_i\le k_i/2+d_i/4`$.
* For $`1.9L\lt k_i\lt k_*`$, charge $L/3$ when $`V_i\le L-w`$.
* Use zero additional charge in all other cases.

Conditional on any first design these charges are independent, bounded by $3L$, and the summed mean including first counts is at least $`s(k_*-o(1))`$ uniformly by the first-margin estimates for (1). The actual sum falls below this by more than $s$ with probability at most $`9L^2/s=o(1)`$.

On $`\sum_iG_i\le1`$, any first-range additional charge exceeding its actual second count forces $`G_i\ge a'3^{-L+(3/4-3c)L/20}/\sqrt{3L+1}`$ by the near-tie bound. Thus the total lost charge there is $`o(s)`$. In the second range each violation forces $`G_i\ge 3^{-L+w}/2`$, so the lost charge is $`O(s/L^3)`$. These estimates hold simultaneously, regardless of dependencies between the assigned second counts. Intersect this positive-probability event with the concentration event. Some path therefore costs at least $`s(k_*-O(1))`$. Letting $`\xi`$ decrease to zero proves the two-list assertion.
