# Conditional smoothing for the type test

CHECK · `j20-check-sharing` · 20 December 2026 · start `6b9235ea9` · family 442

**Confirmed** [DEPEND (1)](j20-depend-sharing.md) at `33bdc1065`. For disjoint blocks of fixed size $`d\ge3`$, any histogram of the number of all-one blocks and uniform words given that count, the LP with $`o(n)`$ exceptions characterizes whole-word TV achievable up to additive $`o(1)`$ with $`\exp(o(n))`$ visible quadratic components. For $`d=2`$ keep the hypothesis of concentration of the all-one frequency near $`\{1/4,1\}`$. The graph and strengths may vary by label, including limits. Only the label count is charged. I reviewed the matched and clipped comparisons and level sharing inequalities before this assignment. I froze the risks of high-frequency aliases, dependence after selection, count-only fits and oscillating errors. The independent checks below use random coloring and an affinity bound at every branch.

The [pair result](j20-mix-fluctuation.md) at `1aefabac7` controls weak limits. The [profile comparison](j20-mix-profile.md) at `f9abf67f5` assumes a fixed regular profile. Neither alone tests an arbitrary subset of the lattice, such as even counts.

## Spending the overlap once

Let $`a=2^d`$, $`p=1/a`$ and $U$ be the uniform word law. If overlap away from frequencies $`p,1`$ stays positive, one such level with frequency $f$ has common submass at least $`\rho/(n+1)`$ for some fixed $`\rho\gt0`$. Normalize and lift with the actual proposal posterior. The average divergence to the original components is at most $`\log((n+1)/\rho)`$ by domination on the lifted space. The divergence averaged over labels to the independent block law assigning $f$ to all ones and $`z=(1-f)/(a-1)`$ elsewhere is at most this plus $`\log(n+1)+\log K`$. Indeed the level is the conditional product at a mode, and conditioning on the label pays its entropy.

Double independently within retained labels. Conditional on label and disagreement mask the original proposal copies split the first word into independent agreeing and disagreeing sides, by quadratic cancellation. This persists in closure on positive histories. Thus the retained conditional mutual information is at most twice the first divergence bound. But the four entropies for this same quantity differ by $`o(n)`$ each from their independent-block values. For each projection the second divergence bound doubled controls total correlation and summed one-block divergences, so average entropy errors vanish by Pinsker and finite-alphabet continuity. At the mask flipping only bits two and three, fix all later bits to one. For bit one versus differing bits $`00,01`$ the unnormalized weights form rows $`(z^2,z^2),(fz,z^2)`$. The determinant stays nonzero on compact sets avoiding $`p,1`$, even at zero. Hence the information is uniformly positive per block, a contradiction. This step needs $`d\ge3`$.

Choose shrinking central and endpoint windows $W,E$ slowly enough to miss only $`o(1)`$ overlap. Then $`A_n=1+\log K+\sup_W\log^+(P/U)=o(n)`$ by the binomial mode bound. Put $`\delta=(nA_n)^{-1/2}`$ and retain $`R=\sum_j\pi_j q_j^{1-\delta} U^\delta`$ with the original weights. The common mass on $W$ drops by at most $`\delta A_n`$. For posterior share $`v_j\le\pi_j q_j`$ the pointwise new share available is at least $`v_j(\pi_j U/v_j)^\delta`$ on positive cells. Use $`v_j\le P`$ and $`\sum_x v_j(x)\le\pi_j`$ for the charge. Also

```math
R(E)\le U(E)^\delta=o(1),\qquad R(E^c)\le (1-\delta)Q(E^c)+\delta.
```

Thus the missing mass covers the old endpoint overlap up to $`o(1)`$. Use its type projection, scaled down if needed, as deterministic endpoint columns. For each summand of mass $`\pi_j z_j`$ the normalized law stays quadratic in closure. Its divergence to uniform times $`\delta z_j`$ is at most $`-z_j\log z_j`$ by expanding the two weighted divergences. One can fill the deficit of $R$ **temporarily with a marked uniform label**. This gives average deficit $`o(n)`$ even for oscillating retained masses. In the approximation below keep the label in the record and delete the marked contribution afterwards. This avoids any division by the retained mass.

## A central comparison by random coloring

Starting with this high-entropy mixture, condition on label. Successively draw a conditional copy and expose the disagreement mask. Each group splits independently into two groups. If the initial mean deficit is $`D_0`$, the joint deficit of first word and all masks given the label versus independent fair bits is at most $`gD_0`$ after $`\log_2 g`$ rounds. Indeed each new mask adds the current conditional deficit by the copy bijection, at most the previous joint deficit. Take a diverging power of two $g$ with $`g(D_0+\log(n+1))=o(n)`$. Freeze blocks with repeated groups. Their number has mean $`o(n)`$ by the exponentially small fair probability of any fixed positive fraction and binary divergence. Conditioning on their bits and on each group’s sums by position adds $`o(n)`$ expected deficit. The affine margins $A$ are now fixed.

In each group reveal rounded centered projections of variance $`t^2\gt64`$ along unit vectors until none remain. The reveal has entropy at most $`2+t`$ nats by comparison with the two-sided geometric law. Squared mean grows in expectation by at least $`t^2-1/4`$ since the projection is recovered within a half. This gain exceeds four times the entropy charge. The final expected squared mean is bounded by twice the starting deficit plus twice all charges. Thus the charges cost at most the starting deficit. The procedure terminates on each finite support by strict splitting. All these records act separately on independent groups once the masks are fixed.

Given the record, couple the remaining signs with independent fair signs $F$ by sequential maximal coupling within each group. Write the original vector as $`m+V`$ with conditional mean $m$. Summing the squared conditional means in the sequential generation costs at most twice the mean deficit. Summing absolute means via Cauchy bounds the expected mismatch count by $`o(n)`$. Hence

```math
\mathbb E\|m\|^2+\mathbb E\|V-F\|^2=o(n).
```

In a centered sign monomial sum of degree at least two, expand around $m$ and telescope the all-centered terms against $F$. Every error sum has one small factor $m$ or $`V-F`$ and a different marked centered factor $V$ or $F$. Suppose there are $r$ random centered positions, including the difference if present. Color each group independently uniformly in $`[r]`$ and retain a term if every centered position lands in its designated color. Each survives with probability $`r^{-r}`$. For fixed coloring reveal all coupled groups except the marked color. The coefficients of the remaining linear form are now known, bounded by a constant times their small factors. The marked coordinates are distinct by disjointness. Their covariance norm is at most 64 by group independence. Jensen over coloring therefore bounds the original second moment by $`64r^{2r}`$ times the expected sum of squared coefficient bounds, which is $`o(n)`$. This works even if the same group supports different positions across blocks.

Consequently for the nonsingleton monomial counts $B$ of the original bits, centered at their record mean $c$, the rescaled fluctuation is within $`o_{L^2}(1)`$ of the sum of the fair nonsingleton sign products transformed by $`M_{S,J}=2^{-|S|}\mathbf1_{J\subseteq S}`$ and scaled by $`n^{-1/2}`$. Singleton terms are fixed by the record. The remaining fair block vectors are conditionally iid with identity covariance before transformation and number $`n-o_{\Pr}(n)`$. Thus at each fixed rescaled frequency the conditional transforms converge in mean absolute error to the centered Gaussian transform with covariance $`MM^\top`$. This comparison also bounds the expected conditional variance by $`O(n)`$.

## A uniform branch estimate

For independent strings $X,Y$ of bits with respective density bounds $`e^{L_X},e^{L_Y}`$ relative to fair strings, consider the phase

```math
H=\sum_j(\alpha_j X_j+\gamma_j Y_j+\beta_j X_jY_j).
```

Mark $k$ coordinates with $`\sin^2(\beta_j/2)\ge4u`$, $`0\lt u\le1/4`$. I get the following direct bound.

```math
|\mathbb E e^{iH}|^2\le\left[e^{L_X+L_Y/2}(15/16)^k\right]^u .
```

Fix $X$ and expand over $Y$ as in [Rao and Yehudayoff, Lemma 8, PDF page 8](https://homes.cs.washington.edu/~anuprao/pubs/GapHam.pdf#page=8). At branch probabilities $`p,q`$ write $`v=pq`$. The squared magnitude is at most the average child square times $`1-vs`$, where $`s=\sin^2((\phi+\beta_j X_j)/2)`$. Indeed for child magnitudes $`a,b`$, the drop from average square is $`v((a-b)^2+4abs)`$, at least $`vs(a+b)^2`$. The phase offset uses the $Y$ prefix and only future $X$ bits, after factoring out the $X$-only phase. Choose arbitrary arguments for zero children.

At each marked node at least one $X$ bit gives $`s\ge u`$ by sine subtraction. Let $`I_j`$ indicate choosing one designated such bit. Iteration, Jensen over $X$, then concavity of the power $u$ give

```math
|\mathbb E e^{iH}|^2\le \mathbb E\exp(-u\sum_{\rm marked}v_j I_j)\le\left[\mathbb E\exp(-\sum_{\rm marked}v_j I_j)\right]^u.
```

Replace $X$ by fair bits inside the brackets at cost $`e^{L_X}`$. At fixed $Y$, summing the current bit with future bits fixed costs $`(1+e^{-v})/2\le1-v/4`$ per mark, by integrating out the earliest marked bit first. For the $Y$ average pay $`e^{L_Y/2}`$ to replace each path probability by the geometric mean of its actual and fair probabilities. Sum the resulting tree from the leaves. Unmarked nodes contribute at most one. At a mark,

```math
\frac{\sqrt p+\sqrt q}{\sqrt2}(1-v/4)\le (7/8+v/2)(1-v/4)\le15/16 .
```

The first inequality follows from two square tangents, the second from $`0\le v\le1/4`$. This proves the bound including paths with deterministic forks. The small power **also scales the density charge**, which is needed near frequency zero.

## From branches to whole words

On the torus of nonsingleton frequencies $`\theta`$ the distance of some two-bit mixed angle to $`2\pi\mathbb Z`$ is at least $`\|\theta\|_\infty/2^{d-2}`$. Recover the largest coordinate by alternating the mixed angle over its other arguments with unused bits zero, an integer identity valid modulo the period. Partition blocks in advance between all position pairs. Select assigned endpoints on opposite first-mask sides in fixed orientation and remove frozen blocks. Reveal outside these pairs. All outside patterns occur on at least $`\kappa n`$ selected blocks for each assigned pair with probability tending to one for some fixed $`\kappa\gt0`$. This follows **before** the extra revelations from the joint deficit bound against fair masks and words and exponential concentration there.

Conditional on this environment, the endpoint strings are independent. The previous records are separate by group, and the additional bits are coordinate restrictions. Their mean deficit remains $`o(n)`$ by the chain rule. Trim each endpoint law separately above density $`e^{\zeta n/2}`$, dropping environments with poor counts or more than half mass lost on either side. The expected dropped probability is $`o(1)`$ since the negative log-density part has expectation at most $`1/e`$. Renormalize each retained side separately. These choices are frequency-independent and preserve the product. The resulting laws satisfy $`L_X,L_Y\le\zeta n`$. Use $`3\zeta/2\lt\kappa\log(16/15)`$ and $`u=c_d\|\theta\|^2`$ small enough for the face just found. The branch estimate now gives a uniform Gaussian envelope on the rescaled torus.

Average back over additional bits, keeping the earlier record and its **original** center. The modified conditional subprobabilities retain fixed-frequency convergence in mean by the expected TV bound. Extend their centered rescaled transforms by zero outside the rescaled torus. Dominated convergence gives vanishing expected integrated absolute error against the Gaussian transform. Fourier inversion bounds the expected maximum point error by $`o(n^{-h/2})`$ for $`h=a-1-d`$. Sum on balls of radius $`L\sqrt n`$, replacing Gaussian density values by cell integrals using uniform continuity. Outside, the original second moment and Gaussian tails cost $`O(1/L^2)`$. Undo the trim using its total cost, then take $L$ large. This proves the rounded Gaussian assertion (4).

Keep the actual margins and round the center. Inversion to types is integer by inclusion-exclusion. The resulting type $t$ differs from the uniform type by $`o_{\Pr}(n)`$ by concentration and conditional expectation, so negative entries are negligible. Use $`r=a\min_v t_v`$ fair balanced blocks and exceptions $`s=t-(r/a)\mathbf1`$. The fair joint lattice of all nonempty monomial counts contains zero and a unit triangular basis at one block. Its characteristic modulus has no other peak. The same inversion with the iid Taylor expansion gives uniform scaled local errors tending to zero. Divide at the central affine margins by $`(2/(\pi r))^{d/2}(1+o(1))`$. The Gaussian conditional covariance per block is $`MM^\top`$ by orthogonality of sign products. Summing first on bounded scaled balls and using total mass one proves TV convergence. The shift by $s$ recovers the rounded center, and changing the scale from $r$ to $n$ costs vanishing TV by normal density continuity. A deterministic sublinear exception budget covers all but vanishing probability by a diagonal choice.

Delete the marked filler, spend the endpoint budget and fill any deficit. Projection to types can only increase overlap. Conversely, uniform placements of exceptional letters and quadratic penalties on pins and affine margins realize each column in closure, uniformly within each type. Thus word TV equals type TV for this construction. Polynomially many columns and at most $`\sum_{j\le b}\binom nj a^j`$ placements per column suffice. All deductions work along subsequences, so a uniform positive gap for the penalized LP forces a uniform exponential lower bound by diagonal contradiction. This does not resolve exact tolerance at a limiting boundary.

[Exact controls](j20-check-sharing.py) check 6,142 nonzero grid frequencies. For three balanced rows of length 128, choosing the target histogram from their intersection makes the all-one count agree exactly yet gives word TV above 0.9996 against this one column. Conditioning two fair eight-bit strings on even dot product leaves both densities below two but has phase bias one, versus $`769/66049`$ after independent recoupling. This is why joint trimming would be unsafe. [Lean](j20-check-sharing.lean) checks both scalar branch costs at trust zero with standard axioms. Parent replays passed. Conditional structure, inversion and representation costs remain hand proofs.

For [the representation objective](../../PROGRAM.md#general-representation-theorem) this validates a polynomial-size shared-component test from the given histogram for this specified uniform conditional model. It does not identify the partition from samples, estimate arbitrary residual laws, or decide optimal intermediate rates. No biased pair extension or priority claim.
