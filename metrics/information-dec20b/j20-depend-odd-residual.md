# Testing the contrast left after a collective potential

DEPEND · Family 442 · 20 December 2026 · Structural test within j20-depend-odd. After [integer shifts](j20-depend-odd-aggregate.md) at `78cfac8db`, [centered counts](j20-depend.md) at `4b31116fe` and the [retinal model comparison](../2026-12-20-information-literature.md#depend--population-counts-and-k-pairwise-models-in-retinal-neuroscience) at `9118a5a68`. This is a sufficient obstruction. Independent review and priority open. Class obligations unchanged.

## Two distinct costs

The population activity term in [Tkačik et al. (2014), equation (20)](https://doi.org/10.1371/journal.pcbi.1003408) is a function of the number of active neurons in addition to a pairwise model. This is a motivation for separating a visible collective potential from a residual interaction. No inference about neural data follows. The earlier count example has large raw contrasts but zero residual if its count penalty is taken out. We ask when a remaining contrast certifies a representation cost. The cost of implementing a level set of the statistic is a separate upper-bound problem.

Let $K$ count rival components. Let $P$ be positive on $n$ visible bits with $`r\ge\alpha n`$ fixed disjoint blocks of size $`d\ge2`$, where $d$ and $`\alpha\gt 0`$ are fixed. Pick one distinguished bit in each block. Write its letter as $`(a,y)`$ with $a$ that bit. Suppose

```math
\log P(X)=G(\theta(X))+B(X). \qquad (1)
```

Allow additive constants in $B$. For now flipping the distinguished bit from zero to one changes $`\theta`$ by a fixed vector $`v_i`$, independently of all other bits. The other bits may enter $`\theta`$ in any way. Write $`D_i(y)`$ for the log weight increment in $B$ at that edge, which uses the exterior of the block. Write

```math
\delta_i=\sum_y(-1)^{d-1-|y|}D_i(y).
```

There is no assumption that $G$ or $B$ has low degree. Define two requirements. A uniform mask leaves $m$ blocks free and pins all other sites. Draw the true word and work at a uniform free index. Use every sequence $`m\to\infty`$ with $`m=o(r)`$.

1. **Residual prediction from pins.** For each $y$, estimates $`b_i(y)`$ from the mask, pins and index alone satisfy $`b_i(y)-D_i(y)\to0`$ in probability. This is exact for sums of local block tables, and holds for bounded mean block degree even with unbounded strengths.
2. **Cost of recording collective increments.** Write $`\sigma(t)=1/(1+e^{-t})`$ and set
```math
A_i^+(X)=\sigma(G(\theta(X)+v_i)-G(\theta(X))+b_i(0)),\qquad A_i^-(X)=\sigma(G(\theta(X)-v_i)-G(\theta(X))-b_i(0)). \qquad (2)
```

An encoder seeing the mask, pins and word, **before** the query, sends one common record. Given the mask and pins its entropy is at most $`\kappa_n=o(n)`$ on average, uniformly over these sizes. For the harmonic argument below, if $`\log K=o(n)`$, it suffices to have a choice of size interval with diverging endpoint ratio, lower endpoint dominating $`1+\kappa_n+\log K`$, upper endpoint $`o(r)`$, and uniform vanishing mean absolute error there. The record must predict both numbers to vanishing mean absolute error at the random index using also the mask and pins, without reading its letter. Extend $G$ arbitrarily at off-domain arguments when defining the test. Only the correctly directed increment is used in the balance equation.

These are analytical assumptions on the target, with no computation charge. For example, if $`\theta`$ has $`\exp(o(n))`$ possible values it can be sent exactly. If $`\theta`$ is continuous valued it suffices to cover the vectors in (2) on typical words, even if the statistic itself identifies the word. If $G$ is polynomial of bounded degree on $`k=o(n)`$ real coordinates, clipping and binning (2) requires only $`O((k+1)\log(2n/((k+1)\eta)))`$ nats for mesh $`\eta`$ by the [strict sign comparison](j20-depend-odd-aggregate.md#cheap-comparison-records). Indeed the sigmoid is increasing and the offsets are known after the pins. Take $`\eta\to0`$ slowly. More generally, a scalar range of polynomial length and uniform polynomial Lipschitz bounds on the two increments allow a polynomial grid at vanishing error.

Call an index active at $X$ when its entire conditional row under $P$ given its exterior has floor at least $`s\gt 0`$ and $`|\delta_i|\ge b\gt 0`$. Suppose with probability at least $`\beta`$ a fraction at least $`\gamma`$ of the matching is active, with all constants fixed and positive. Then for every fixed $`\epsilon\lt \beta`$,

```math
\mathrm{TV}(P,Q)\le\epsilon\quad\Longrightarrow\quad\log K=\Omega(n) \qquad (3)
```

for mixtures of $K$ visible Gibbs laws of order at most $`d-1`$. All cross edges, strengths and mixing probabilities are allowed. The label is the only hidden variable. Sampling randomness is free. Limits follow by positive approximation at any slightly larger tolerance below $`\beta`$.

In the mean-logit setting a fixed lower bound on the residual contrast throughout a linear matching suffices at **every** fixed positive overlap. Indeed remove the blocks whose sum of expected absolute singleton logits exceeds a large fixed threshold. A linear number remain. At each such block the entire conditional row has a fixed floor with arbitrarily high probability by the finite path argument [preceding (7)](j20-depend-odd-aggregate.md#transferring-arbitrary-integer-shifts). To spell this out, for each starting letter transport its word to each other letter by at most $d$ bit flips, charging the first excessive logit to the true measure at the intermediate point. The transport is injective for a fixed start and path, and the density loss is bounded by the exponential of the sum of previous thresholds. Choose the successive thresholds by Markov, then union bound over the fixed number of paths. Bounded log ratios give the floor. Markov on the fraction of failures gives $`\beta`$ arbitrarily close to one.

## Keeping the active mass

Suppose $`\log K=o(n)`$. Take the harmonic pins from [equation (2) of the odd test](j20-depend-odd-aggregate.md#reduce-to-a-near-product) on a size interval as above. Let $z$ denote mask and pins, $`P_*,Q_*`$ the conditional laws, $`U=\bigotimes_i u_i`$ the product of free block marginals of $`P_*`$. Use unnormalized common mass $`M=\min(P,Q)`$ and $`a_z=M(z)/P(z)`$, where these masses sum over all completions of the pins. When $`a_z\gt 0`$, put $`\mu_*=M(\cdot\mid z)`$. For a sampled word let $f$ be the fraction of free indices active. Averaging the mask and word under $M$ gives

```math
\mathbb E_{z\sim P} a_z\mathbb E_{\mu_*} f\ge\gamma(\beta-\epsilon)=c .
```

Null terms cost zero. The pins with $`a_z\lt c/2`$ contribute at most $`c/2`$. On the others, $`P_*\ge a_z\mu_*`$. Hence there is a set of pin probability bounded below on which $`a_z\ge c/2`$ and $`\mathbb E_{P_*}f\ge c/4`$.

On this set choose pins with all three divergences $`D(P_*\Vert U)`$, $`D(\mu_*\Vert U)`$, $`D(\mu_*\Vert Q_*)`$ sublinear in $m$, with both prediction errors vanishing in capped mean and record entropy $`o(m)`$. Indeed the harmonic identity gives the first divergence in mean, and splitting by the common mass gives the second with loss at most $`\log 2`$ before division by $`a_z`$. The third is bounded by $`\log(Q(z)/M(z))`$, which on these pins is bounded in probability since $`\mathbb E_{z\sim P}Q(z)/P(z)=1`$. Markov applies to the errors and the entropy separately.

A fixed positive fraction of free indices have active probability under $`P_*`$ bounded below by a common $`\rho\gt 0`$. Thus $`\min_t u_i(t)\ge\rho s`$ there. By the [product bound](../information-dec20/i20-mix-order.md#product-lemma), checked at `2fb479df9`, we may also require $`|\Delta_i|=o(1)`$ on a fixed positive fraction, where $`\Delta_i`$ is the alternating log contrast of $`u_i`$. Indeed the two common-law divergences bound the negative log affinity of $`U,Q_*`$ by $`o(m)`$ and the conditional proposal uses at most $K$ components. This is the same deduction as in the odd test.

## One edge at a time

Use $`\mathbb E`$ for the conditional target expectation. By product reference the sum of expected divergences of the letter laws given the common record from $`u_i`$ is at most $`D(P_*\Vert U)`$ plus the record entropy. Thus on all but a vanishing fraction of indices, for every letter $t$ and both signs,

```math
\mathbb E[\mathbf1_{\{X_i=t\}} A_i^\pm(X)]
=u_i(t)\mathbb E A_i^\pm(X)+o(1). \qquad (4)
```

Use Pinsker, replacing each score by its record estimate and back. Choose a sequence of indices satisfying all conclusions above and with vanishing individual prediction errors. Write $`a_i^\pm=\mathbb E A_i^\pm(X)`$ and $`q_y=\sigma(b_i(y)-b_i(0))`$.

At a fixed exterior compare words with letter $`(0,y)`$ and $`(1,y)`$. Let $`r_0`$ be the exponential of the forward argument in (2) at the first word, $`p_0,p_1`$ their true masses, and $`s_y=\exp(D_i(y)-b_i(0))`$. Then $`p_1=r_0 s_y p_0`$. The forward and reverse scores at these words are $`r_0/(1+r_0)`$ and $`1/(1+r_0)`$. Consequently

```math
\frac{s_y}{1+s_y}p_0\frac{r_0}{1+r_0} =\frac{1}{1+s_y}p_1\frac{1}{1+r_0}.
```

Replace $`s_y/(1+s_y)`$ by $`q_y`$ at vanishing mean cost using the bounded Lipschitz sigmoid. Sum over exteriors and apply (4) to get

```math
q_y u_i(0,y)a_i^+=(1-q_y)u_i(1,y)a_i^-+o(1). \qquad (5)
```

No large likelihood is multiplied by an estimation error.

Pass to a subsequence of limits of all probabilities here. The forward mean stays positive. Indeed on active exteriors the true forward log odds at context zero are bounded by $`\log(1/s)`$ in absolute value. With probability at least $`\rho-o(1)`$ these exteriors also have $`|D_i(0)-b_i(0)|\le1`$. There the letter $`(0,0)`$ has conditional probability at least $s$ and the forward score at that letter is at least $`\sigma(-\log(1/s)-1)`$. Since $`q_0=1/2`$, (5) gives a positive reverse limit. Therefore all $`q_y`$ have limits strictly between zero and one. Taking log odds in (5) yields

```math
b_i(y)-b_i(0)=\log\frac{u_i(1,y)}{u_i(0,y)}+\log\frac{a_i^-}{a_i^+}+o(1).
```

Alternating over $y$ removes both common terms. Hence $`\delta_i=\Delta_i+o(1)`$ in conditional probability. This contradicts the simultaneous active probability and vanishing coarse contrast, proving (3).

## When a toggle depends on the block context

Here is a second version under bounded mean absolute singleton log odds and a fixed residual gap at all exteriors. Suppose $`\theta=\sum_i A_i\phi(x_i)`$ up to a pinned offset, where $`\phi(t)`$ lists the nonempty squarefree monomials on a letter as in the [integer shift proof](j20-depend-odd-aggregate.md#a-polynomial-for-fictitious-moves). Suppose every $`A_i`$ has zero column on $`S=[d]`$. Use prediction from pins of the whole residual odds vector $`B(t,x_{-i})-B(0,x_{-i})`$. Replace (2) by the same common record requirement for clipped increments

```math
G(\theta+A_i g)-G(\theta)
```

at every fixed finite collection of integer $g$. If the increments are unbounded, require estimation to vanishing error **after adding any known pin offsets and then clipping to any fixed range**. Exact knowledge of a finite-range statistic or the polynomial sign test both suffice. Use one extension of $G$ to the shifted arguments. These requirements can be imposed one finite test at a time, taking the size interval and pin errors sufficiently slowly by diagonal selection.

The proof of [equations (3)–(8)](j20-depend-odd-aggregate.md#a-polynomial-for-fictitious-moves) now applies even to nonpolynomial $G$. Indeed the step and translation identities and the capped estimates use only the increments and the linear correction for the residual minus reference odds. No degree bound enters through (8). Choose the two formal displacements $`g=\pm e_{[d]}`$ supported on the full-set feature. Both annihilate $`A_i`$. By subset inversion their corrected values are $`\pm(\delta_i-\Delta_i)`$. To see this, $`e_{[d]}=\sum_t(-1)^{d-|t|}\phi(t)`$. By (7) there the limiting upper expectations of both exponentials capped at two are at most one. Their sum is at least two, with a uniform strict gap for arguments of absolute value bounded below. This forces $`\delta_i-\Delta_i\to0`$ in probability and gives the same contradiction. This second version works in both parities.

## What the statistic must explain

The [level set result](j20-collective.md#the-price-of-a-level-set) at `bb925f909` bounds the cost of realizing an arbitrary potential by the costs of its separate fibers. It gives an upper bound for a quadratic background and a small-range affine statistic. The present lower test uses a different property. The increment of the statistic on a designated edge must agree across the contexts being compared, or satisfy the linear feature relation of the second version. A short list of attainable values alone cannot ensure this.

In particular the [nonlinear obstruction](j20-collective.md#one-statistic-with-few-values-can-still-be-expensive) there has a statistic with only $`2m+1`$ levels. Its increment on toggling $u$ is $`(-1)^{\sum_j z_j}`$, which varies with the other bits in the tested set. If the entire statistic is called collective, neither a fixed toggle nor a zero full-set feature column is available. If only the population count is treated as collective, the local term becomes a residual. Use the matching on $u$ and the $`d-1`$ bits $`z_j`$ per group, always pinning the companion bit $v$. Its residual has gap $`2^{d-1}\lambda`$ and its increments are known from pins. Thus (3) applies in particular to the centered fourth-order example there via its bounded mean. The level-specific proof there also handles hard slices where the floor test here may fail. The present result allows weighted summaries without requiring implementation of individual fibers.

## Weighted example and adverse controls

Take any fixed $`d\ge5`$ and even $n$ divisible by $d$. Use the whole matching. Give each letter local weight $`w(t)=1`$ except for two distinct singleton letters of weights $`3/2`$ and $`1/2`$. Set

```math
\theta(x)=\sum_{j=1}^n (1+2^{-j})x_j,\qquad G(s)=-(s-n/2)^4,\qquad B(x)=\sum_i\log w(x_i)
```

up to normalization. The scalar $`\theta`$ distinguishes **every** word. Yet its range lies in $`[0,n+1]`$, and a grid of mesh $`n^{-5}`$ suffices to predict (2) uniformly by the mean value theorem, with $`O(\log n)`$ nats. The residual gap is $`|\log(3/4)|`$ at every block. For $`d=5`$ this is a quintic law under the original odd test.

Under the product of normalized local weights the integer count is exactly fair binomial because every weight class has unchanged mass. Write $t$ for its centered value. The fractional perturbation to the count lies in $`[0,1)`$. The central level alone gives a normalizer at least $`e^{-1}`$ times its product probability. Consequently the true probability of $`t=j`$ is bounded by $`e\exp(-(\max(0,|j|-1))^4)`$, uniformly in $n$. Singleton log odds grow at most cubically in $`1+|j|`$. Thus the mean bound holds and (3) applies at every fixed positive overlap. The collective term can change the law substantially even when its shifts have a short description.

Two controls distinguish the assumptions.

* Keep $`\theta`$ injective, but set $`G(\theta(x))=-B(x)`$ by a lookup table. The target is uniform and the local residual is still perfectly predictable and strong. Thus scalar dimension alone cannot ensure the short record in (2).
* Take the untwisted integer count, $`G(s)=-(s-n/2)^d`$ and $`B=-G(\theta)`$ with $`d\ge3`$. The target is again uniform and $`O(\log n)`$ nats send the count exactly. The residual contrast has magnitude $`d!`$, but its edge odds are a nonconstant polynomial in the remaining count of degree $`d-1`$. At a fixed tested context the other free sites contribute an independent fair binomial of diverging size. Each integer value of the polynomial has at most $`d-1`$ preimages, so the maximal atom vanishes and prediction within $`1/3`$ fails. In [the even example](j20-depend.md) taking the count term as the collective potential leaves no residual at all.

## Reproduction

[Lean](j20-depend-odd-residual.lean) verifies the bounded balance identity and two limiting positivity steps with Lean 4.19.0 at trust zero and standard axioms. [Exact checks](j20-depend-odd-residual.py) cover 216 edge identities, 84 context balances with offsets through 500 binary exponents, and 1,024 distinct weighted sums in 36 coarse cells. The entropy selection, record comparison, integer-shift application and asymptotics are handwritten. This leaves unrestricted odd interactions open when neither kind of decomposition is available.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20b/j20-depend-odd-residual.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-odd-residual.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
