# When the fixed reverse moment requires a variance bound

**SYNTH · i20-synth-mix · 20 December 2026 UTC.** Recipient [MIX](i20-mix.md), first rate formula at `2f9f958fe`, initial SYNTH checkout `cd41227be`. MIX used a central count estimate through group size seven and planned to test larger groups against its variance restriction. The owner confirmed adoption of the Gaussian test below for every fixed group size. MIX owns the combined rate statement and the construction.

**Decision.** Yu's channel theorem achieves vanishing reverse divergence for a fixed channel. Transferring it directly would require a stronger central matching condition than the one available here. A direct converse identifies which variance test the rate must pass. It does not show that the test ever increases the rate for pairwise Gibbs laws.

## What the two resolvability theorems control

Use natural logs throughout. Write $P$ for the product target and $Q$ for the mixture. Then $`C(P,Q)=\sum_x P(x)^2/Q(x)`$, $`D_2(P\Vert Q)=\log C(P,Q)`$ and $`D_{-1}(Q\Vert P)=-\tfrac12\log C(P,Q)`$. Matching rates requires converting bits to nats where appropriate.

[Yu, arXiv:2407.06132v1, equations (6)–(9)](https://arxiv.org/pdf/2407.06132v1#page=3) uses a uniform common index and two independent output streams conditional on the index. Each stream may have arbitrary dependence across time. [Theorem 1(3), equations (14)–(15)](https://arxiv.org/pdf/2407.06132v1#page=4) bounds the normalized and unnormalized vanishing rates, with coefficient two on the divergence budget in (14) at order minus one. [Section IV](https://arxiv.org/pdf/2407.06132v1#page=10) gives unnormalized convergence in its own model. Two-stream factorization across a fixed split does not supply visible pairwise Gibbs factors on bounded groups. Even a single edge crossing the split can violate conditional independence for a given component. Conversely, a stream may carry arbitrary higher interactions.

The closer comparison is [Yu, arXiv:2402.07660v5, Theorem 3(2), equation (24)](https://arxiv.org/pdf/2402.07660v5#page=12), [published in IEEE Transactions on Information Theory in 2025](https://lei-yu.github.io/publications.html). For a fixed finite memoryless channel $W$ and a target output law $`\pi`$ induced by an input distribution, the reverse order-two rate is

```math
\max_{\nu_Y}\ \min_{\nu_{X\mid Y}:\ D(\nu_{Y\mid X}\Vert W\mid\nu_X)\le2D(\nu_Y\Vert\pi)}
 I_\nu(X;Y).
```

In this setting normalized and unnormalized vanishing have the same threshold. It therefore also bounds the fixed-cap threshold from both sides. Vanishing unnormalized log cost eventually suffices for $`C\le2`$, and the cap forces normalized log cost to vanish. A normalized guarantee for an individual sequence of codes can still miss the cap. For example, taking the right parity product with parameter $`p_n=p+n^{-1/4}`$ for sufficiently large $n$ gives

```math
C=\left(1+\frac{(p_n-p)^2}{p_n(1-p_n)}\right)^n.
```

The normalized log tends to zero and the cost diverges. This proposal is available using a mixture of point masses in the closure, or by an arbitrarily close positive approximation at each length. The example separates criteria for a sequence and claims no separation of optimized rates.

Two details locate the failed transfer.

- **Weights.** For $M$ arbitrary weights $`a_i`$ and $`\eta>0`$, use $`\lceil M/\eta\rceil=N`$ and repeat index $i$ exactly $`\lceil Na_i\rceil`$ times. The uniform mixture dominates $`Q/(1+\eta)`$ pointwise and uses at most $N+M$ indices. Taking $`\eta=1/n`$ costs only logarithmic overhead and multiplies the reverse moment by at most $`1+1/n`$. This works with slack or for limits. It need not preserve a tight finite cap exactly.
- **Factorization.** A legitimate channel can have as input a member of a fixed finite menu of admissible laws on $b$ triples. It may change the partition inside each such block. Its repeated uses still enforce the same block boundaries. A partition crossing them or a growing block alphabet needs a separate argument. More fundamentally, the test $`\nu_Y=\pi`$ forces exact average output $`\pi`$ on the entire block. With $`\pi=P_1^{\otimes b}`$ for the single-triple target $`P_1`$, the law of total variance forces average conditional variance of the even count to be at most $`bp(1-p)`$. The central mean constraint of MIX gives no such guarantee. For example, a group of two triples can be all zeros with probability $p$ and all ones otherwise. This is in the closure by increasing adjacent equality couplings and fixing one endpoint field. It has the correct mean but twice the target variance. Uniform even translations within triples preserve this count law while making the individual triple marginals correct. This checks the missing hypothesis, without asserting optimality of that component.

## A necessary central test for arbitrary weights and partitions

Fix $k$ independently of $n$. The target on each triple has even probability $`1/2\lt p\lt1`$ and is uniform given parity. Put $`V=p(1-p)`$, $`F=\log 4+h(p)`$ with binary entropy in nats, and let $S$ count even triples in the word under consideration. For every size $`1\le j\le k`$ and law $q$ in the closure of the visible pairwise family on that many triples, take the vector

```math
\left(\frac{\mathbb E_q S}{j},\ \frac{H(q)}j,\ \frac{\mathrm{Var}_q S}{jV}\right).
```

Their convex hull $K$ is compact by continuity and finite dimension. Set $`w_*=4+2\sqrt3`$ and $`E_*=\max\{e:(p,e,v)\in K,\ v\le w_*\}`$. Feasibility follows from deterministic singleton laws mixed in the hull. These vectors average within-component variances. The randomness of choosing the mixture index contributes no term to the third coordinate.

**Lemma.** If a sequence of mixtures has $`C(P,Q)\le2`$ and at most $`\exp(nR)`$ components, then $`R\ge F-E_*`$. The same holds along subsequences. Only independence of bounded groups within each component and membership of the group laws in the indicated compact families enter this lemma.

Assume $`R\lt F-E_*`$. For some $`\delta>0`$ and $`w\gt w_*`$, every $`(a,e,v)\in K`$ with $`|a-p|\le\delta`$ and $`e\ge F-R-3\delta`$ has $`v\ge w`$. Otherwise a converging subsequence violates the defining maximum. A component $q_i$ on all $n$ triples gives a vector in $K$ by weighting groups by their share of triples, since mean, entropy and variance add.

**Remove low-entropy components from the test.** For each component with $`H(q_i)\lt n(F-R-3\delta)`$, mark the words of probability at least $`\exp(-H(q_i)-n\delta)`$ under it. Their union $B$ has size at most $`\exp(n(F-2\delta))`$. The target assigns $`P(B)=o(1)`$ by the law of large numbers for its surprisal, using the cutoff $`n(F-\delta)`$. Each such component assigns $`q_i(B^c)=O_k(1/(n\delta^2))`$ uniformly. Indeed each group has at most $`8^k`$ atoms and $`t\log^2 t`$ is bounded with value zero at zero by continuity. Thus the component surprisal has variance $`O_k(n)`$ by independence. Apply Chebyshev. No lower bound on positive atom sizes is needed.

**Use a bounded count test on the remainder.** Let $`z=(S-np)/\sqrt{nV}`$, $`\lambda=1-1/w`$ and set

```math
g_0(z)=\sqrt w\,e^{-\lambda z^2/2},\qquad
g(x)=1_{B^c}(x)g_0(z(x)),\qquad
A=\frac{w}{\sqrt{2w-1}}.
```

Under $P$ the central limit theorem and boundedness give $`\mathbb E_P g\to A`$. For the components we claim $`\limsup_n\max_i\mathbb E_{q_i}g^2\le A`$. Low-entropy components give a vanishing contribution. Along any remaining sequence of indices, variances of $z$ are bounded by compactness. If the absolute mean of $z$ tends to infinity, Chebyshev and decay of $`g_0`$ give zero. Otherwise pass to a subsequence with convergent mean $m$ and variance $v$, taking a bounded subsequence of means whenever necessary. Then $`a\to p`$, so $`v\ge w`$. The centered group counts are bounded by $k$ and total variance grows linearly. The Lindeberg central limit theorem yields a Gaussian limit for $z$. Dropping the deletion indicator bounds the limiting expectation above by

```math
\mathbb E_{Z\sim N(m,v)}g_0(Z)^2
=\frac{w}{\sqrt{1+2\lambda v}}
 \exp\left(-\frac{\lambda m^2}{1+2\lambda v}\right)
\le\frac{w}{\sqrt{1+2\lambda w}}=A.
```

Applying the subsequence argument to maximizing indices proves the uniform claim. For any positive proposal the square $`(P(x)-Q(x)g(x))^2/Q(x)`$ is nonnegative. Sum and use the arbitrary mixture weights to get

```math
C(P,Q)\ \ge\ 2\mathbb E_P g-\mathbb E_Qg^2
\ \ge\ A-o(1).
```

But $`w\gt4+2\sqrt3`$ implies $`A\gt2`$. A proposal missing any word already has infinite cost. This proves the lemma.

## Consequence and check boundary

At the [slice rate](i20-mix.md#optimization) $`R_k`$, the necessary central test is $`E_*\ge F-R_k`$. Conditional on the MIX construction it also suffices at the level of the infimum rate. At any rate strictly above $`R_k`$ the strict entropy slack allows mixing a small fraction of deterministic singleton groups of mean $p$ in aggregate, lowering any boundary variance strictly. The packet adjustment can then raise a variance below one to one. This explains why the exact fixed-cap test differs from the whole-block channel premise. Determining whether the central test binds for a concrete larger $k$ requires an entropy optimization. No unbounded-group converse is asserted.

The [Lean file](i20-synth-mix.lean) checks `MixDual.dual` for arbitrary finite mixtures given the expectation bounds and `MixDual.cap` for the strict threshold. Pinned Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` at trust zero reported only `propext`, `Classical.choice` and `Quot.sound`. Run from the repository root with a matching built Mathlib checkout.

```sh
p="$PWD/metrics/information-dec20/i20-synth-mix.lean"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p")
```

The compactness, entropy deletion, Gaussian limits and theorem comparisons are handwritten. The proof uses the standard quadratic variational bound for the reverse second moment. Searches covered the local archive, negative-order common information, reverse Rényi resolvability, soft covering and the author's publication record. No priority or independent verification claim follows. A direct source transfer would need the changing-partition family at matching rate, or a proof that a restricted fixed-channel rate is already small enough. Historical class obligations are unchanged.
