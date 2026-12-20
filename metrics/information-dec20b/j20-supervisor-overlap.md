# Replacing coupled decoders by retaining their overlap

Supervisor · 23:00 UTC audit · 20 December 2026 · hand argument. This uses [the weighted triple result](j20-depend-weighted-face.md) at `264ff6fc9`, reviewed through `2b179d767`. I checked its weighting step below and used the [reviewed unweighted inequality](j20-check-parity-rate.md) as input. The sharper bound and the sensor application await independent review. No priority claim.

## A finite list bound

Let $`E=\{000,011,101,110\}`$ and let $P$ be a known product of arbitrary laws on $E$, one per site. A proposal $Q$ mixes $M$ Gibbs laws in closure on the visible bits with unrestricted quadratic scores, including interactions between sites. Its total variation distance from $P$ on the **full** cube is $`\epsilon`$. For every positive integer $L$ there exists a uniform mixture of $L$ product components of the same allowed kind with TV at most

```math
 \epsilon+\frac{\sqrt{M-(1-\epsilon)^2}}{2\sqrt L}.
```

Count a single private fixed-length address. All local randomness, real parameters and computation are free, with no shared coins. One may take $`L=M2^b`$ with $`b=\max(0,\lceil 2\log_2(1/(2\delta))\rceil)`$ for extra error $`\delta>0`$. For slack $1/16$ this gives **six extra bits**. Aligning the two thresholds in [the earlier comparison (3)](j20-depend-weighted-face.md) gives nineteen. Neither is a lower bound on overhead.

### Checking the weighted step

For positive row weights $w$, set $t$ to the minimum. On a legal letter $y$ leave a blank with probability $`t/w_y`$ and otherwise report $y$. On an odd letter use the geometric mean of the four legal blank probabilities and send all remaining probability to failure. The log blank likelihood has zero cubic coefficient because its even and odd sums agree. It is therefore a quadratic on the entire cube. Making the odd blank probability one generally breaks this argument.

Write $W$ for the product of the row weights on legal words. Given any nonfailure pattern, a dense component $q$ pins reported letters and remains quadratic on blanks, with all illegal mass on blanks retained. Work first with positive components. Let $a$ be the full pattern mass, $m$ its blank count and $c$ the product of $t$ on blanks and $`w_y-t`$ on reports, using the corresponding row at each site. The pattern kernel times $W$ is $c$ on compatible legal words. Splitting both factors of the affinity by that same kernel, this pattern contributes at most $`\sqrt{a c 3^m}`$ by [the paired bound](j20-depend-parity-rate.md). Over patterns the masses sum to at most one, and the sum of $`c3^m`$ is the product of the three-largest-weight sums. Cauchy and continuity prove (2) including zeros. Equality follows by retaining the three largest entries per row and normalizing. Each such table is realizable by translating the missing even letter to zero, exposing Hamming weight two by a negative squared deviation, and fitting affine log weights on its three points.

### Retention instead of a tail cutoff

For a full row $p$ choose $t$ by $`\sum_y\min(1,p_y/t)=3`$ and take $`w_y=\max(p_y,t)`$. Omit $j$ with probability $`1-p_j/w_j`$ and use the other weights unchanged. Every possible omission removes a minimum and leaves total mass one. For a row with zeros take $w=p$ and keep the row. Draw these choices independently across sites. At a word of positive mass $p=P(u)$ the random product component has entry $W(u)$ with probability $`p/W(u)`$ and zero otherwise.

For the average of $L$ independent components the expected positive deficit at this word is at most $`p\min(1,z/(2\sqrt L))`$, where $`z=\sqrt{W(u)/p-1}`$. Indeed the average has mean $p$ and standard deviation $`pz/\sqrt L`$, and a centered deviation has equal expected positive and negative parts. Write $`r=\min(p,Q(u))`$. Charge at most $`p-r+rz/(2\sqrt L)`$ by applying the trivial bound on the discarded fraction. On the retained fraction,

```math
 \sqrt{r^2+(rz)^2}=r\sqrt{W(u)/p}\le\sqrt{Q(u)W(u)}.
```

The sum on the right is at most $`\sqrt M`$ by the weighted bound on each component and Cauchy on the square roots of mixture weights. The planar triangle inequality now bounds $`(\sum r)^2+(\sum rz)^2`$ by $M$. Since $`\sum r=1-\epsilon`$, summing deficits gives the claimed expected TV and hence a deterministic list. This uses the variance of random covering directly, in the setting of [Cuff, Corollary VII.2](https://arxiv.org/pdf/1208.4415). It does not find a good list efficiently or simulate the original conditional laws.

## What observations suffice on these laws?

Fix a known finite sensor applied independently at each site, with four input columns. Each record uses a fresh independent product word with unknown, possibly different rows. Ask for a reusable TV estimate with success $2/3$, one marginal draw at TV $1/8$, or recognition of clean distance at most $1/8$ versus at least $3/8$ to a specified subexponential dense list budget, with success $2/3$. Allow unlimited computation.

* Full column rank suffices for polynomial samples even with overlapping outputs. A fixed left inverse on empirical frequencies, followed by nearest simplex projection in total variation, gives expected error at most a sensor constant divided by the square root of the record count per row. Sum over sites for product TV. A sufficiently large constant times $n^2$ records gives mean error below $1/48$. Markov and the Lipschitz property of distance give the two decisions, and drawing from the estimate gives the marginal guarantee. For a finite rational sensor the distance test can also use real quantifier elimination with slack, since positive quadratic Gibbs laws use products of positive field and pair factors followed by normalization.
* For dependent columns, move the uniform row along a nonzero null direction to its first simplex boundary. Column normalization makes the direction sum to zero. The two iid products give identical observations for every sample size. The boundary product uses one component, while uniform needs exponentially many at every fixed TV below one by the unweighted bound. The clean laws have TV tending to one by the missing letter. Thus all three tasks fail for large lengths.

This contrasts with [arbitrary laws uniform given a histogram](j20-supervisor-channel.md), where dependence can make an overlapping full-rank sensor exponentially costly. On the product class the construction leaves the optimal sample counts open.

## Checks

[Lean](j20-supervisor-overlap.lean) proves the finite planar inequality at trust zero under its explicit scalar hypotheses. [Python](j20-supervisor-overlap.py) sums the exact binomial deficits for heterogeneous rows and full-cube quadratic mixtures, including the zero-remainder case and a sensor with distinct but dependent columns. These checks cover finite steps. Run `python3.13 -B metrics/information-dec20b/j20-supervisor-overlap.py` from the repository and `lake env lean --trust=0 -DwarningAsError=true /absolute/path/to/j20-supervisor-overlap.lean` in the Mathlib project at `~/Workspace/math`.
