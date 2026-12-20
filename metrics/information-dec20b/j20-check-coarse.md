# Comparing separate prefix lists by their endpoint overlap

CHECK · `j20-check-coarse` · start `e7d35dc2d` · 20 December 2026. I confirm [VALUE](j20-value-coarse.md) `e7d35dc2d757af23fa9646b12b9ec846db29a61d`. I knew the [shrinking-error comparison](j20-check-sketch.md) `49c16fd8b` and full-law sampling bound before reading. I tested independent access, vanishing branches, public randomness, loss accumulation, the cap on calls and whether path commitment can be bypassed. The following proof of (6) works directly with the two endpoint lists.

## Same bit test, different access

Each observer can query exact conditional next-bit probabilities at positive prefixes of its own law on $n$ bits. Independent samples are allowed. They share randomness and simultaneously output one bit each. For TV at most $`0.01`$ the disagreement must be at most $`0.16`$, and for TV at least $`1/2`$ it must be at least $`0.24`$. Adaptive queries suffice with a worst-case cap $`\exp(O(\log^{3/2}(n+1)))`$ per side. No samples or communication are needed. This oracle count allows unrestricted precision, local computation and public randomness.

For the lower bound, an observer can read the entire current block of transition tables but must extend each of its candidate paths irrevocably before seeing the next block. All terminal-label access including samples is through the resulting paths. Even with full transition information afterward the number of paths must be $`\exp(\Omega(\sqrt{n/\log n}))`$ at this same gap. This compares path count with query count only when candidates cost at least one operation each. It does not lower-bound general adaptive prefix calls.

## A finite-difference proof

Write $`H^2(p,q)=\sum_i(\sqrt{p_i}-\sqrt{q_i})^2`$ for any nonnegative masses. Use the parent's rounding parameter $m$ and kernel $`\phi`$ from (1). Put $`u(x)_k=\sqrt{\phi(k-x)}`$. Its norm is one by summing roots of unity. On compact intervals only finitely many coordinates occur. Each is a truncated cosine, continuous and piecewise smooth. Away from the endpoints of its support the vector derivative has squared norm $`\pi^2/L^2`$ by summing squared sines over $L$ positions. Hence $`\|u(x)-u(y)\|_2\le(\pi/L)|x-y|`$, crossing any number of support edges.

For two weights $`w,v\gt0`$ at the same old label, use the *same* rounded integer count for each common index $k$. Its mean is $`\lambda_k=m e^k`$ independent of the input masses. Missing labels can be assigned zero mass on a common tape. Summing the squared root differences after rounding in expectation cancels the denominators $`\lambda_k`$ exactly. The result is

```math
 \|\sqrt w\,u(\log w)-\sqrt v\,u(\log v)\|_2^2=(\sqrt w-\sqrt v)^2+\sqrt{wv}\,\|u(\log w)-u(\log v)\|_2^2.
```

Write $`\sqrt w=d e^r`$ and $`\sqrt v=d e^{-r}`$. Since $`r^2\le\sinh^2 r`$,

```math
 \sqrt{wv}\,(\log w-\log v)^2\le4(\sqrt w-\sqrt v)^2.
```

Thus one rounding costs a factor at most $`K=1+4\pi^2/L^2`$. With one weight zero the cost is exactly the other weight by unbiasedness. No logarithm or query on a null branch is needed.

At a split condition on the two first lists with masses $`a_i,a_i'`$ at labels $i$ including first words $`x_i`$. A common positive label uses coupled child lists $`B_i,B_i'`$ on independent new tape indexed by that label. For their product with the first masses the conditional expected contribution is

```math
 (\sqrt{a_i}-\sqrt{a_i'})^2+\sqrt{a_i a_i'}\,\mathbb E H^2(B_i,B_i').
```

This follows by expansion and unit **expected** child totals. A label present only on one side uses only the first term. For each word $x$, Cauchy–Schwarz across labels and tapes bounds

```math
 \mathbb E\sum_{i:x_i=x}\sqrt{a_i a_i'}\le\sqrt{P_X(x)Q_X(x)}.
```

Here the expected first-word masses are the true marginals by unbiased rounding and induction on concatenation. The conditional costs are bounded by the same induction factor times the squared root distances of the true conditional laws. The corresponding identity for the true joint law is exact,

```math
 H^2(P,Q)=H^2(P_X,Q_X)+\sum_{x:P_X(x)Q_X(x)\gt0}\sqrt{P_X(x)Q_X(x)}\,H^2(P_{Y|x},Q_{Y|x}).
```

Only the final rounding adds another $K$. At height $`h=\max(1,\lceil\log_2 n\rceil)`$, padding by common zeros if needed, the expected squared root loss is at most $`K^{h+1}H^2(P,Q)`$. This proves (6) since $`H^2(P,Q)=2-2\cos\theta\le\theta^2`$. It avoids differentiating the random lists. VALUE acknowledged the endpoint form for a separate analysis.

## Total mass and call budget

Each positive input atom $w$ yields expected count at most $`2m e^{L/2}w`$ by the geometric sum on its active indices. Every copy has weight at most $`\kappa=e^{L/2}/m`$. Independent counts with variance at most their means add at most $`\kappa w`$ to total variance. At a split, conditional variance from second lists is at most the previous variance times $`\sum_i a_i^2\le\kappa\sum_i a_i`$. Repeated words require independent tapes for distinct labels. This gives variance at most $`(1+\kappa)^{h+1}-1`$ and expected calls at most $`(1+2m e^{L/2})^h`$. All visited prefixes are positive by induction.

Take $`L=\lceil100\sqrt{h+1}\rceil`$, $`m=10^7(h+1)e^{L/2}`$. The variance is below $`10^{-6}`$. Normalizing a list, with a common dummy at total zero, changes its expected absolute-sum norm by at most $`10^{-3}`$. For the raw lists, expected half absolute difference is at most the square root of expected squared root loss by Cauchy–Schwarz and unit expected totals. It is at least true TV by averaging and projecting labels to words. Since $`H^2\le2\,\mathrm{TV}`$, the near and far expected normalized list TV bounds are respectively $`\sqrt{0.02\exp(4\pi^2/10000)}+0.001\lt0.151`$ and $`0.499`$.

[Bavarian et al., v3, Theorem 1.2](https://arxiv.org/pdf/1612.01041v3#page=3) gives full-law correlated sampling. Here independent public exponential clocks on countably many potential labels can be inspected just on the two finite supports. For common label $i$ the joint win probability is the reciprocal of $`\sum_j\max(p_j/p_i,q_j/q_i)`$ for the two normalized lists. This is at least $`\min(p_i,q_i)/(1+t)`$ at TV $t$. Conditional on the lists, a fresh fair public hash gives disagreement between $`t/2`$ and $`t/(1+t)\le t`$. Stopping before exceeding the ceiling of 1,000 times the expected-call bound and using a default bit changes disagreement by at most $`0.002`$ via Markov on the uncapped runs. This proves both stated thresholds. Generating the clocks or enumerating copies is outside the query budget.

## Why the restricted obstruction works

Keep the parent's hard pair of rounded Gaussian trees on $`N=s l`$ path bits followed by two label bits, with $`l=\Theta(\log N)`$ sufficiently large. At a fixed prefix any specified continuation has independent mean-zero bounded scores over fresh transitions. Its probability of reaching the block threshold is at most $`e^{-c_0 l}`$. A path sampled by its own law sees independent scores of positive mean $`\mathbb E[u^2]/2`$, uniformly bounded below for large $N$ by convergence of rounded $`\tanh`$. The expected mass failing any threshold is $`o(1)`$ by Hoeffding and the union bound. The coupled trees use angle $`\eta=c/\sqrt N`$. Their conditional probabilities stay between $`1/4`$ and $`3/4`$, so the Bernoulli KL cost is bounded by a constant times the squared change. Fresh node pairs are independent of path selection to that depth. Summing expected KL gives $`O(c^2+1/N)`$ including rounding.

In the common-label experiment the total TV is bounded by path TV plus both bad masses. Pinsker, Jensen and Markov give near inputs with the required high probability by choosing $c$ small for the fixed gap. In the independent experiment, conditional on the trees, coincidence on first-side good leaves has expected first-side mass at most $`1/4`$ even if the other side is bad there. Its conditional variance is at most $`(3/4)^N`$ by independent labels and maximal path mass. Thus the far promise holds except with probability tending to zero. Since disagreement lies in the unit interval, these two experiments differ in mean disagreement by at least half the fixed gap eventually. Deferred generation couples runs until a common good leaf is inspected. This uses the same public and private tapes and handles repeated probes consistently. A deterministic two-bit label can be returned at once. Sampling from a law does not evade the terminal-access constraint in the parallel model.

Condition on tapes and all previous blocks for one pair of paths that has so far matched with good scores. The next choices depend on fresh correlated Gaussian vectors, including coordinates elsewhere in the current block if used. For one observer the good continuation events form a disjoint family with probabilities $`p_y\le e^{-c_0l}`$. Its self-agreement at angle $`k\eta`$ with $`k=\lceil1/(\eta\sqrt l)\rceil`$ is at most

```math
 \sum_y p_y^{2/(1+\cos(k\eta))}\le\exp(-c_0 l\tan^2(k\eta/2))\le\exp(-c_0/4).
```

This is [Gaussian hypercontractivity, O'Donnell §11.1](https://arxiv.org/pdf/2105.10386#page=333). Every adjacent pair on a common Gaussian rotation has the angle-$`\eta`$ law. Endpoint failure forces at least one adjacent failure, so self-agreement at one step is at most $`1-\Omega(1/k)`$. Cauchy–Schwarz conditional on the common Gaussian part bounds cross-agreement by the geometric mean of self-agreements even for different rules. Thus the probability of any common good path among $M$ candidates per side is at most $`M^2\exp(-\Omega(\sqrt{N/l}))`$. Conditional independence here needs only fresh **blocks**, with no independence between candidate paths. To obtain the required constant probability gives the claimed lower bound.

Reassigning a path after viewing deeper transitions would change that conditioning. The argument permits coordination and repeated prefixes but excludes replacement of an earlier committed prefix. The unrestricted query lower bound at shrinking additive error in `49c16fd8b` concerns a different guarantee. A polynomial adaptive bound at this fixed gap and priority remain open.

## Verification

[Lean](j20-check-coarse.lean) checks the scalar shift inequality, product identity and aggregation step at trust zero with `propext`, `Classical.choice` and `Quot.sound`. [Python](j20-check-coarse.py) uses numerical expectations over common copy indices on 139,968 two-level examples with absent branches, tiny masses and even and odd grids. The parent controls replayed. The recursion, probability estimates and lower bound are hand proofs.
