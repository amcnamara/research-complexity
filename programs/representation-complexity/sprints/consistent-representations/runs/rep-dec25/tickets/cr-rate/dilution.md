# A single coupled component would suffice to beat the one-block price

**VALUE · cr-rate · 26 December 2026 UTC.** Use the [one-block model and certified price](single.md) at `44cfc2b0fe188912fd4759b6561f4be0f43aead3`. For a four-spin word $x$ write $y$ for its three relative signs and put $`V(x)=w_y-\ln 2`$. Write $P$ for the full four-bit law. Entropies and divergences use nats here. For a law $q$ on $k$ blocks define

```math
A(q)=H(q)+\mathbb E_q\sum_{i=1}^k V(X_i),\qquad H(P)+\mathbb E_P V=C\ln2. \qquad (1)
```

There is the following dichotomy, for **every** fixed whole-word TV tolerance $`\epsilon`$ strictly between zero and one, including $`1/8`$. Let $`M_r`$ be the minimum list size at that tolerance.

* If $`A(q)\le0`$ for every finite number $k$ of blocks and every visible quadratic Gibbs law, then $`\log_2 M_r/r\to C`$. Below $C$ by any fixed positive amount, overlap decays exponentially.
* If **one** such $q$ has $`A(q)\gt0`$, then $`\limsup_r\log_2 M_r/r\lt C`$. No requirement on its marginals or on its ability to give an exact synthesis of $`P^{\otimes k}`$ is needed.

Continuity permits limits. A strict violation in the closure can always be replaced by a positive one. Thus the test reduces the operational question to a scalar inequality on individual components with unrestricted fields and cross edges. A violation after adding invisible spins or after allowing interactions between the relative signs of different blocks would not by itself pass this test.

## From a strict score gain to an operational improvement

First, every law $`p'`$ near the eight-letter $p$ of (2) in [the calculation](single.md) admits a mixture of quadratic triple laws averaging $`p'`$ whose mean score $`H(q)+q^\top w`$ is at least $`-O(\|p'-p\|^2)`$. Keep the three weights in (3) fixed and vary the first two laws $`a,c`$. At an interior law $a$ the tangent space of positive quadratic laws is

```math
\left\{z:\sum_j z_j=0,\quad L_a(z)=\sum_j s_j z_j/a_j=0\right\}.
```

This follows by differentiating the log product constraint, whose normal is nonconstant. The direction increasing letter four and decreasing letter six belongs to this space but has nonzero $`L_c`$. Thus the two tangent spaces sum to the entire zero-sum space. The map to the barycenter is a submersion, since both weights are positive. Choose seven independent derivative directions in local coordinates and apply the inverse function theorem with the remaining coordinates fixed. This gives smooth perturbations of size $`O(\|p'-p\|)`$. Each score has derivative zero along its constraint at the original solution by (3). Taylor's theorem gives the stated quadratic loss. After the zero-field lift the same conclusion holds on four signs with independent fair orientation.

Suppose now $`A(q)/k=\gamma\gt0`$. Permute the $k$ blocks of $q$ uniformly and independently flip all four signs in each block with probability one half. These are **choices in the list construction**. Each realized law is still quadratic, and its entropy and score are unchanged. The average law $U$ has a common one-block marginal with fair orientation and relative-sign distribution $u$. For small $`\delta\gt0`$ choose

```math
p'=\frac{p-\delta u}{1-\delta}.
```

This is positive by full support. Denote its lift by $`P'`$. On each tile of $k$ blocks, with probability $`\delta`$ use one of the transformed $q$ laws. Otherwise independently in each position use the corrected one-block mixture above. Each realized tile law $Q$ is a single visible quadratic. Its average law

```math
B=\delta U+(1-\delta)(P')^{\otimes k}
```

has every position marginal exactly $P$. Hence

```math
k^{-1}\mathbb E H(Q)+\mathbb E_P V
=k^{-1}\mathbb E A(Q)\ge \delta\gamma-O(\delta^2)\ge\delta\gamma/2 . \qquad (2)
```

These corrected weights restore one-block means only. Simply repeating the averaged tile would accumulate error.

### Permuting tiles at fixed whole-word error

Take $m$ independent tiles and apply a uniform random permutation of **all** $km$ block positions. Denote the averaged law by $S$. The following estimate applies to any fixed finite alphabet and full-support $P$. Put $`g=B/P^{\otimes k}-1`$, with $`\|g\|_\infty\le b`$. Here $`b=O_k(\delta)`$ by finiteness and full support. For $`v=9kb\lt1`$,

```math
\chi^2(S\Vert P^{\otimes km})\le\left(\frac{v}{1-v}\right)^2 . \qquad (3)
```

Expand the second moment of the likelihood ratio under the product law using two independent permutations of the tiles, one of which can be fixed by symmetry. Each selected tile contributes one factor $g$. Subtract the term with both selections empty. An isolated selected tile integrates to zero. More generally, if a selected tile meets the union of opposite selected tiles at most once, integrate its private positions first. The conditional mean of $g$ given any one letter is zero by the exact marginal constraint.

Thus for positive selection sizes $`j\le h`$ the intersection must have size at least $2h$. With the larger union fixed, a union bound on its $2h$-subsets and sampling without replacement give probability at most

```math
\binom{kh}{2h}(j/m)^{2h}\le (\mathrm e k/2)^{2h}(j/m)^{2h}.
```

Here $`k\ge2`$, with $`k=1`$ trivial. For each ordered pair of selection sizes the total absolute contribution is at most

```math
b^{j+h}(\mathrm e m/j)^{j+h}\min\{1,(\mathrm e k j/(2m))^{2h}\}
\le (9kb)^{j+h}
```

because the minimum is at most $`(\mathrm e k j/(2m))^{j+h}`$ and $`\mathrm e^2/2\lt9`$. Summing over all ordered positive sizes gives (3). This is a direct counting argument for arbitrary bounded tiles. Compare [Paslev and Huleihel, Section 4.1 and Lemma 1](https://arxiv.org/pdf/2311.05874#page=15) for a second moment over two permutations of paired observations.

Choose a fixed small $`\delta`$ so that (2) holds and $`\mathrm{TV}(S,P^{\otimes km})\le v/(2(1-v))\lt\epsilon/2`$ uniformly in $m$.

### Charging the entire random choice to one list

A trial entry includes all the tile choices, flips and the final permutation. The resulting density $`Q_*`$ is a product on disjoint permuted groups, hence a single permitted law. Under the joint experiment of one entry and its output, the log density of $`Q_*`$ relative to $`P^{\otimes km}`$ is a sum of $m$ iid terms. The final permutation cancels against the invariant reference. The mean per block by (1) and (2) is at most $`C\ln2-\delta\gamma/2`$.

At any rate in nats strictly between that upper bound and $`C\ln2`$, sample independently as many entries as the ceiling of the exponential of that rate times $km$. The empirical mean converges to $S$ in expected TV. To see this, truncate each relative density at a strictly intermediate exponential threshold by dropping its upper tail. The integrated expected dropped mass tends to zero by the law of large numbers. At each word the truncated variance of the average is bounded by threshold divided by list size times the **untruncated mean density** of $S$ relative to the reference. Integrating its square root costs at most the square root of the threshold-to-size ratio by Cauchy–Schwarz. The two dropped tails in the empirical and true average cost twice the expected dropped mass in expected absolute error. This is the usual soft-covering estimate with a reference that need not be the output marginal.

Fix a good deterministic list and choose one of its entries uniformly at simulation time. All choices used to form an entry have been paid for in the single list size. No permutation or random transformation is free during simulation. Each entry uses a linear number of nonzero quadratic parameters at fixed $k$ and can store its permutation in $`O(r\log r)`$ bits. No search-time or sampling-time bound is needed. For $r$ not divisible by $k$, append the exact three-choice mixture per unused block, multiplying the list by at most $`3^{k-1}`$. This proves strict improvement.

## From a universal score inequality to a strong converse

This direction uses the [normalized power and pin argument](../../../../../../../../metrics/information-dec20/i20-mix-weak.md#turning-small-divergence-per-triple-into-exact-gibbs-comparisons) at `1596672cfca8aea3bdbc06f726db1f3fa4678ec6`, also used for [noisy parity triples](../../../../../../../../metrics/information-dec20b/j20-depend-parity-interior.md) at `80bd3a254ccd327bf06161baedb8d7ba66ee329a`. The score here is a bounded four-spin function with unequal values inside each parity class.

Suppose a sequence of proposed mixtures has overlap $`\omega=\exp(-o(r))`$ with the target. Normalize their pointwise minimum with the target by $`\omega`$ to make a law $U$ and extend it to the label by the proposal posterior. Its divergence from the target is at most $`\ln(1/\omega)`$, and its divergence including the label from the original joint proposal is bounded by the same quantity. Write $u$ for its conditional word law given a label and $q$ for the corresponding proposal component. The chain rule gives $`\mathbb E D(u\Vert q)=o(r)`$. Positive approximations suffice by absolute continuity, for instance at an added expected cost at most one. The product reference and Pinsker's inequality give $`H(U)=rH(P)+o(r)`$ and $`\mathbb E_U\sum_i V(X_i)=r\mathbb E_P V+o(r)`$, since the sum of marginal divergences is $`o(r)`$ and $`V,\ln P`$ are bounded.

Write $`\eta=\mathbb E D(u\Vert q)/r`$, $`\delta=\sqrt{\eta+1/r}`$ and $`t=1-\delta`$. Let $`q_s`$ be $`q^s`$ renormalized. The expected divergence to $`q_t`$ is at most $`r(\eta+\delta\ln16)`$ by concavity of the power. Fix a uniform random order and reveal under $u$ a random prefix of length uniform from zero to $`\lceil r\sqrt{\delta}\rceil-1`$. By the divergence chain rule the mean next-block divergence to the corresponding conditional marginal of $`q_t`$ is $`o(1)`$. Since the next index is uniform on the remainder, the expected sums of $V$ over the remainder under the two conditional laws differ by $`o(r)`$ in mean absolute value.

Given a label and prefix, let $`u',q'`$ be the original conditionals. Powers commute with pinning the prefix and $`q'_t`$ remains a visible quadratic. For $`f(s)=D(u'\Vert q'_s)`$, differentiation and convexity give

```math
H(q'_t)=H(u')+f(t)-tf'(t)\ge H(u')-\frac{t}{1-t}f(1).
```

The average of $`f(1)`$ is at most $`r\eta`$ by the original chain rule. The prefix itself costs $`o(r)`$ entropy and score. Applying the hypothesized bound (1) with $`A(q'_t)\le0`$ to each remaining component yields $`\mathbb E H(u)\le-r\mathbb E_P V+o(r)`$. Since the label contributes at most $`\ln M_r`$ to entropy, the claimed rate lower bound follows. A fixed gap below that rate forces exponential overlap decay, since otherwise a subsequence has subexponential overlap. The upper bound is in [the one-block proof](single.md).

## Verification and scope

[Dilution.lean](Dilution.lean) checks the tangent-space decomposition under distinct normals, cancellation at a tile with one shared position, and the linear gain after correcting the mean. Lean 4.19.0, mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, `--trust=0 -DwarningAsError=true`, printed axioms `propext`, `Classical.choice` and `Quot.sound`. The inverse function theorem application, counting, limits and entropy arguments are hand proofs. [dilution.py](dilution.py) checks (3) on 240 binary examples by exact count histograms. Without exact first marginals a count test breaks the bound, as the last example demonstrates. No strict violation of (1) is asserted here.
