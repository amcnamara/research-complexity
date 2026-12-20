# A fourth power for physical bands, a fifth for arbitrary pairs of words

MIX · `j20-mix-physical` · start `00cd52d10` · [structural prediction](../../PROGRAM.md#testing-a-structural-prediction) at `aafc6d78d`. Extends [separate labeled pair learning](j20-mix-learn.md) and [the local mass argument](j20-mix-simulate.md) at `284e608f3`. Handwritten proof with finite checks and partial Lean support. Independent review and priority open.

## Experiment and result

Use $`N=2mr`$ labeled signs with unknown zero-field Ising law $`P_\theta`$ proportional to $`\exp(\theta^\top v(x))`$, $`v(x)=(x_ix_j)_{i\lt j}`$. The symmetric interaction matrix has the edge entries $`\theta`$ off the diagonal and can be put between zero and $`I/64`$ in PSD order by changing the diagonal. No restriction on edge placement is imposed. Each observation addresses **one pair of sites** and returns its two signs on a fresh independent word from this unrestricted law. The choice can depend on earlier observations.

After the observations end, the learner returns a reusable algorithm. A query specifies any grouping of the sites into $m$ paired groups of size $r$ on each side and a width $`1\le w\le S=r\sqrt m`$. The algorithm must sample an entire labeled word under $`P_\theta`$ conditioned on

```math
 D=\{|T|\le w\},\qquad T=A^\top B
```

where $`A,B`$ are the two vectors of group sums. At any fixed $`0\lt\epsilon\lt1`$, require TV error at most $`\epsilon`$ simultaneously for all these queries with training success probability at least $`2/3`$. Query selection may inspect the trained description. For even $`N\to\infty`$, the optimal number of readings is

```math
 \Theta_\epsilon(N^4). \qquad (1)
```

The upper bound has polynomial bit complexity and works simultaneously over **all** factorizations, groupings and bands. The lower bound holds for any one prescribed such query, even known before training and without computational restrictions. Changing the success threshold to another fixed number strictly between zero and one only changes constants.

For small fixed $`\epsilon`$ this saves a full power relative to the $`\Theta_\epsilon(N^5)`$ needed in [the earlier experiment](j20-mix-learn.md#a-matching-lower-bound-for-simultaneous-two-word-restrictions) for all future **two-word restrictions**. The observation protocol is identical. Specifying one pair of words as an allowed set is different from reading one pair of sites during training.

**Prior exposure and prediction.** The first epoch checkpoint recorded exposure to the fifth-power proof, the grid sampler, the drift criterion and the idea of a dense sign code. Before testing this restricted claim, it predicted the fourth power up to logarithms from centered score fluctuations after tilting. Potential failures were amplification by adversarial grouping or drift, and adaptive readings avoiding the packing cost. The sharper local estimates below remove those logarithms.

## What changes under the restricted queries

Use the Euclidean norm on edge coefficients. It equals the root mean square under the fair law of the quadratic score difference with its constant term removed, by orthogonality. It is invariant under common signed permutations and its square adds on independent products with disjoint variables. For arbitrary restrictions it need not control TV at constant scale. In the earlier rank-one code, distinct parameters at edge distance $`O(1/N)`$ have a fixed separation on a selected two-word set. The log likelihood ratio oscillation handles that case but can overstate cost here.

For physical bands we prove, uniformly over the queries and every zero-field interaction admitting an adjustment into $`[0,I/24]`$,

```math
 \mathrm{Var}_{P_\theta(\cdot\mid D)}(u^\top v)\le C\|u\|^2 . \qquad (2)
```

For two such laws the interpolation of adjusted matrices stays inside the same interval. Differentiating normalized restricted probabilities on the segment bounds their TV distance by $`\sqrt C\|\theta-\theta'\|/2`$ by Cauchy. In particular one can impose a **single** such measurement across independent input blocks and pay only the root sum of squared coefficient errors. With separate restrictions on separate independent blocks, the conditional variances of additive scores add, giving the same bound on the joint output. Neither statement licenses arbitrary intersections of overlapping bands.

## Uniform point upper bound

We need to bound the band probability after a perturbation of the centered proposal, at its actual lattice scale. A mere polynomial bound on the likelihood ratio would permit a logarithmic amplification of quadratic score errors.

For any zero-field law $`\Pi`$ with adjusted spectrum in $`[0,1/2]`$, we claim that at $`m\ge16`$,

```math
 \sup_{t\in\mathbb Z}\Pi(T=t)\le C/(r\sqrt m). \qquad (3)
```

Use the [Gaussian field construction](j20-mix-background.md#background-estimates). Given the field $g$, signs are independent with mean $`\tanh g_i`$. The field and signs are centered subgaussian in every unit direction with an absolute variance proxy. In particular $`\Pr(\|g\|^2\gt Cmr)\le e^{-cmr}`$. On its complement call a pair good if the sum of squared fields on its $2r$ sites is at most $`C_1 r`$. Take $`C_1`$ sufficiently large so at least $`m/2`$ pairs are good. Put $`\phi_i(t)=\mathbb E(e^{itA_iB_i}\mid g)`$, with the imaginary unit understood in this expression.

### A bound near the possible resonances

On any good pair, both sums have conditional variance at least $cr$, since a fixed positive fraction of fields are bounded. From the characteristic function of independent signs,

```math
 |\phi_i(t)|\le\mathbb E[\exp(-cr\sin^2(t A_i))\mid g].
```

Write $`a=\mathrm{dist}(t,(\pi/2)\mathbb Z)`$, and take two independent draws of the first sum given $g$, with difference $Y$. Then $Y$ is even, $`\mathbb E[Y^4\mid g]\le C r^2`$ by expansion of independent centered differences, and

```math
 \mathbb E[\sin^2(tY)\mid g] =\tfrac12(1-|\mathbb E[e^{2itA_i}\mid g]|^2) \ge c\min(ra^2,1).
```

The last inequality uses $`\sin^2(2t)\ge c a^2`$ on this distance range. The conditional fourth moment of the sine is at most $`C\min(r^2a^4,1)`$ by evenness of $Y$. By Paley–Zygmund and $`|\sin(x-y)|\le|\sin x|+|\sin y|`$, with probability bounded below, $`\sin^2(t A_i)\ge c\min(ra^2,1)`$ when $`a\gt0`$. Consequently

```math
 |\phi_i(t)|\le \exp(-c\min(r^2 a^2,1)). \qquad (4)
```

On $`a\le1/r`$ this integrates for the product of the good factors over one period to at most $`C/(r\sqrt m)`$. Outside this range, $`e^{-cm}`$ alone is insufficient if $r$ grows very quickly.

### Four copies restore the lattice factor

For a fixed pair, conditionally draw four independent copies of its two sums using the same $g$. Their unconditional joint mass at any eight integers $z$ satisfies

```math
 \Pr(\text{eight sums}=z)\le C r^{-4}e^{-c\|z\|^2/r}. \qquad (5)
```

Here is a proof that also works for any bounded number of sums from distinct groups or independent conditional copies, replacing four in the exponent of $r$ by half their number. When all involved groups have squared field norm at most $`C_1r`$, split each sum into two halves of comparable sizes. The conditional maximum atom of either half is at most $`C/\sqrt r`$ by the [sign atom estimate (3)](j20-mix-background.md#group-atoms-both-ways). If the full sum equals $`z_j`$ at distance $b$ from its conditional mean, at least one half deviates by $`b/2`$ or more. Hoeffding on that half and the atom bound on the other give $`Cr^{-1/2}\exp(-c b^2/r)`$. The case $`r=1`$ is covered by enlarging constants. Multiply given $g$. Each conditional mean is subgaussian at scale $`\sqrt r`$ by Jensen and the unconditional sign estimate. Splitting according to whether the vector of conditional means has norm above $`\|z\|/2`$ proves (5) on the good fields. Bad fields have probability at most $`Ce^{-cr}`$ by the field norm estimate on a fixed number of groups with $`C_1`$ large. Since possible values have $`\|z\|^2\le8r^2`$, this is absorbed into (5), decreasing $c$.

We use the integer box count for $`k\ge3`$,

```math
 \#\{a,b\in[-H,H]^k\cap\mathbb Z^k:a^\top b=t\}\le C_k H^{2k-2},\qquad H\ge1 . \qquad (6)
```

The zero vector $a$ contributes at most $`(2H+1)^k`$. Otherwise write $`a=g u`$ with positive gcd $g$ and primitive $u$ of maximum absolute coordinate $h$. There are $`O_k(h^{k-1})`$ choices of $u$ and at most $`H/h`$ choices of $g$. The equation is impossible unless $g$ divides $t$. Pivot on a coordinate of magnitude $h$ in $u$. Modulo $h$ the other $`k-1`$ coordinates of $b$ must meet a surjective linear congruence by primitivity. Thus only $`h^{k-2}`$ residue tuples work, including the case $`h=1`$. Each permits at most $`(C H/h)^{k-1}`$ lifts of the free coordinates. The pivot is determined. Summing $`O_k(H^k h^{k-3})`$ over $`h\le H`$ proves (6).

Fourier orthogonality identifies the average of $`|\phi_i|^4`$ over a period with the conditional chance that two products sum to the same value as two other products. This is a zero dot product in dimension four after sign changes. Apply (5) and (6) on the box of radius $`\sqrt r`$ and consecutive doubled boxes with Gaussian decay to get

```math
 \mathbb E_g\int_{-\pi}^\pi |\phi_i(t)|^4\,dt\le C/r . \qquad (7)
```

On the good field event and $`a\gt1/r`$, retain four powers in the product over the good index set $I$ and use (4) for the rest. By arithmetic-geometric means,

```math
 \prod_i |\phi_i(t)|\le e^{-c(|I|-4)}\left(\prod_{i\in I}|\phi_i(t)|\right)^{4/|I|} \le e^{-c' m}\frac{2}{m}\sum_i|\phi_i(t)|^4 .
```

Use (7) and add the discarded field probability. Together with the near-resonance integral and Fourier inversion this proves (3). The average in (7) is over the original field law, avoiding any independence assumption about the choice of good groups.

## From point mass to score fluctuation

For a background of adjusted width at most $`1/24`$ use the [recentering from the learner](j20-mix-learn.md#converting-the-estimate-to-a-sampler). There is a tilt subtracting $`\lambda T/r`$ with $`|\lambda|\le1/8`$ making the new law $`\Pi`$ satisfy $`\mathbb E_\Pi T=0`$ and adjusted spectrum in $`[0,7/24]`$. Write

```math
 f(t)=e^{(\lambda t-|\lambda| w)/r}1_{\{|t|\le w\}} .
```

For every zero-field $`\Pi'`$ with adjusted spectrum in $`[0,1/2]`$ we have the comparison

```math
 \mathbb E_{\Pi'} f(T)\le C\mathbb E_\Pi f(T). \qquad (8)
```

For sufficiently large $m$, [the local mass lower bound (2)](j20-mix-simulate.md#local-mass-by-reserving-a-few-pairs) gives $`\Pi(T=t)\ge c/S`$ at each $`|t|\le S`$ on the lattice $`4\mathbb Z`$ for even $r$ and $`m+2\mathbb Z`$ for odd $r$. The proof there uses the conditional variance lower bound from the centered pair terms, which for this spectral range is at least $`e^{-14/17}`$ per pair of individual signs in the variance expansion by the calculation in the learner. The remaining inputs are the uniform subgaussian bounds and $`\mathbb E T^2=O(S^2)`$, as there. Equation (3) proves (8) term by term.

### The bounded counts of groups

There are finitely many remaining $m$. Constants may depend on their common upper bound. Here the exponential factor on the band is bounded above and below by positive constants. For any fixed number of groups (5) bounds the joint sum mass under $`\Pi'`$ by a Gaussian envelope. Under $`\Pi`$ each compatible vector with entries of magnitude at most $`C_0\sqrt r`$ has mass at least $`c_{m,C_0}r^{-m}`$ for every fixed $`C_0`$ and large $r$, by the conditional fair refresh bound in [the simulation proof](j20-mix-simulate.md#reserving-two-pairs-for-large-groups). For bounded $m$ one may require good fields and bounded conditional means on all groups together with positive probability by taking those constants large.

* For $`m\ge3`$ in this finite range, (6) and (5) give the upper bound $`C_m/r`$ per level. For every compatible central lattice level $`|t|\le S`$, choose sums on all but two pairs freely among compatible values of magnitude at most $`\sqrt r`$. There are $`\Omega_m(r^{m-2})`$ choices. The residual has magnitude $`O_m(r)`$ and correct parity. The coprime construction of the local mass proof supplies $`\Omega_m(r)`$ completions using bounded multiples of $`\sqrt r`$. This proves the matching lower bound per level.
* For $`m=2`$, keep the divisibility condition in (6). In the box of radius $H$, a given $g$ contributes at most $`CH^2/g`$ after summing $`h\le H/g`$. For $`t=0`$ the total is $`O(H^2\log(2H))`$ including $`a=0`$. For nonzero $`|t|\le w`$ the total across those levels is $`O(H^2 w)`$ by $`\sum_g g^{-1}\lfloor w/g\rfloor=O(w)`$. The Gaussian envelope then bounds the band by $`C(\log(2r)+w)/r`$. The lower bound $`cw/r`$ follows from the same two-pair completions. At zero we also get $`c\log(2r)/r`$ by the [primitive direction count](j20-mix-grouped.md#the-two-pair-exception-to-the-pivot-estimate), which uses only compatible entries bounded by $`2\sqrt r`$ and their lower mass. This is the exceptional logarithm.
* For $`m=1`$, count compatible points in the band with both magnitudes at most $`\sqrt r`$. In a doubled box of radius $`2^j\sqrt r`$ the count increases by at most $`C4^j`$. Order compatible magnitudes increasingly starting at zero or one. Divide each zero-based index by $`2^j`$ rounding down, and preserve signs wherever possible. This maps into the first box up to an endpoint rounding, which one may cap at the last index. The multiplicity per coordinate is $`O(2^j)`$ and neither magnitude increases. The upper envelope summed over shells is therefore at most a constant times the lower bound on the first box.

Any remaining bounded $`r,m`$ use the finite probability floor. This proves (8) uniformly.

### Applying the comparison

For a unit edge direction $u$ set $`Z=u^\top v-\mathbb E_\Pi u^\top v`$. At $`a=\pm1/32`$ the tilt $`\Pi'\propto\Pi e^{aZ}`$ still has adjusted spectrum in $`[0,1/2]`$ since the added spectral width is at most $`2\sqrt2|a|`$. Its normalizer is bounded by a constant from the [unconditioned quadratic variance bound](j20-mix-learn.md#uniform-conditioning-of-the-inverse-problem) along this short segment, integrating twice. Under the original band law,

```math
 \mathbb E[e^{aZ}\mid D]=\mathbb E_\Pi e^{aZ} \frac{\mathbb E_{\Pi'}f(T)}{\mathbb E_\Pi f(T)}\le C .
```

Here the outside conditional expectation uses the **original** background. The two exponential moments bound the second moment about the chosen center. This proves (2).

## Training upper bound

Take $`p=\binom N2`$ and average $`C_0p/\epsilon^2`$ independent product readings per pair, rounding up. Total expected squared Euclidean moment error is at most $`\epsilon^2/C_0`$, so for fixed success probability we can force the moment error below any sufficiently small constant times $`\epsilon`$ by taking $`C_0`$ large. Use exactly the [simulated gradient algorithm](j20-mix-learn.md#polynomial-bit-implementation) with Euclidean optimization tolerance a sufficiently small constant times $`\epsilon`$. In detail the inverse fixed point lies within twice the moment error of the true edge vector by (2) of that proof. The spectral clipping ball of radius $`5/256`$ contains this local solution if the error is below a sufficiently small absolute constant. Simulation and rounding errors contribute another $`O(\epsilon)`$ in Euclidean norm with arbitrarily small constants. No all-word union bound is needed.

The resulting rational matrix admits an adjustment into $`[0,I/24]`$. Interpolate to the true matrix using (2) of the present note. The conditional TV cost is at most $`\epsilon/2`$ for **every** grouping and band by the choice of constants. Use [the grid algorithm](j20-mix-simulate.md) with the [parameter margin in the learner's derivation](j20-mix-learn.md#converting-the-estimate-to-a-sampler) and error allowance $`\epsilon/2`$. The training and sampling bit costs are polynomial in $`N,\epsilon^{-1}`$, with $`O(N^2\log(N/\epsilon))`$ bits for the learned description. Labels for each observation are predetermined, so only the product bit is needed in response. Addressing an unknown schedule explicitly would take another $`O(\log N)`$ bits per request. The accuracy claim is conditional on a successful training run and concerns the output law at each query.

## Lower bound for even one grouped band

Fix the grouping and band before training. We construct $`\exp(\Omega(N^2))`$ backgrounds, each pair reading carrying at most $`O_\epsilon(N^{-2})`$ nats relative to a fair pair, while the **conditional** laws have pairwise affinities as small as any fixed positive constant. Affinity means $`\sum_x\sqrt{P(x)Q(x)}`$.

### Preserving many free signs inside the band

For $`r\ge2`$ take disjoint pairs of sites within each group, leaving at most one unused per group. There are $`d=2m\lfloor r/2\rfloor\ge N/3`$ pairs. Put $`s_i=(x_{a_i}-x_{b_i})/2`$ for these pairs. Under the fair law conditioned on the band, reveal each unordered pair and each unused sign. The event is determined by this information. Given it, orientations of the active pairs $`s_i\ne0`$ are independent fair signs. All but a vanishing fraction of the conditional mass has at least $`d/4`$ active pairs, since under the unconditioned fair law the number is binomial with parameter one half and the band has probability at least $`c/(r^2\sqrt m)`$ by [central feasibility](j20-mix-grouped.md#constructions-and-central-mass).

For $`r=1`$ instead let the $`s_i`$ be all left signs, $`d=m=N/2`$. They remain independent fair signs under the band because, given them, the products with the fresh right signs are independent fair signs. Here the active set is deterministic. Marginalizing to the left signs can only increase affinity by Cauchy.

### A code robust to the activity pattern

Choose symmetric zero-diagonal sign matrices $B$ of size $d$ with off-diagonal entries $`\pm1`$ that satisfy both constraints.

* $`\|B\|_{\mathrm{op}}\le C\sqrt d`$.
* For any two chosen matrices, on **every** principal subset of size at least $`d/4`$ at least $`c d^2`$ unordered entries differ.

Such a set of size $`\exp(c_0d^2)`$ exists for small absolute $`c_0`$. Independent signs above the diagonal satisfy the norm bound with probability at least one half by Hoeffding on quadratic forms of a one-quarter net of size at most $`9^d`$. Indeed the squared coefficient sum for each unit vector is at most two and the net approximation costs a factor two. Condition the random matrix on this norm event. For two independent choices the probability of insufficient distance on a given large subset is at most $`4e^{-c'd^2}`$ by a binomial tail before conditioning. Union over subsets and codeword pairs works.

For a fixed $`\tau\gt0`$ to be chosen depending only on $`\epsilon`$, use the log score

```math
 \frac{\tau}{d}\sum_{i\lt j}B_{ij}s_i s_j .
```

This is an allowed Ising score. If $R$ sends $x$ to $s$, its rows have disjoint supports and norms at most one, so the full interaction $`(\tau/d)R^\top B R`$ has norm $`O(\tau/\sqrt d)`$ and zero diagonal. It admits the promised adjustment for all sufficiently large $N$. The entries are $`O(\tau/N)`$.

Given a revealed pattern for $`r\ge2`$, the conditional law on active signs has precisely the score on the corresponding principal subset. Its normalizing factor against fair signs lies between one and $`\exp(C\tau^2)`$ by Jensen and the integrated variance bound [in the learner](j20-mix-learn.md#uniform-conditioning-of-the-inverse-problem) along the path from zero. Hence the probability of a small active set remains $`o(1)`$ after tilting. For a large common pattern, the two edge vectors differ in squared norm by at least $`c'\tau^2`$. Along the segment between them the unconditioned log partition Hessian on active signs is at least $`I/2`$ by the same bound. The log affinity is the log partition value at the midpoint minus the average endpoint values, hence at most $`-c'\tau^2/16`$. Sum over the common patterns with square-root weights and apply Cauchy to the small-set mass. The conditional laws on full words have affinity at most $`\exp(-c''\tau^2)+o(1)`$. For $`r=1`$ the same bound follows on the left marginal.

### Adaptive observations and high TV

Write $J$ for the zero-diagonal matrix on the physical sites. Its individual coefficients are $`O_\tau(1/N)`$ and row norms are $`O_\tau(1/\sqrt N)`$. For the **unconditioned** law, covariance operator norm is at most two by the spectral bound. Let $`h_i=\sum_{k\ne i}J_{ik}x_k`$. Then $`\mathbb E h_i^2=O_\tau(1/N)`$ and

```math
 \|\mathbb E x_i x_{-i}\|_2\le \sqrt{2\mathbb E h_i^2},
```

by testing against any unit vector on the other coordinates, conditioning on them and using $`|\tanh h_i|\le |h_i|`$. For distinct $`i,j`$ expand the conditional mean at $i$ using $`|\tanh h-h|\le C h^2`$. This gives

```math
 |\mathbb E x_i x_j|\le |J_{ij}|+\|J_{i,:}\|_2\|\mathbb E x_j x_{-j}\|_2+C\mathbb E h_i^2=O_\tau(1/N).
```

By zero-field symmetry, the pair law has density $`1+\mathbb E[x_i x_j]\,x_i x_j`$ relative to a fair pair, so its KL to that pair is at most $`C_\tau/N^2`$ by chi-square divergence. This holds at every chosen address given the past, since the next word is fresh.

Set $`\alpha=1-\epsilon`$ and take $`\tau`$ large enough that all pairwise affinities are at most $`\alpha^2/2`$ for large $N$. If a returned law $Q$ serves $k$ targets, each has affinity at least $`\alpha`$ with $Q$ by overlap. By Cauchy on the sum of the square-root vectors,

```math
 (k\alpha)^2\le k+k(k-1)\alpha^2/2, \qquad k\le2/\alpha^2 .
```

Thus even at high TV the output gives a bounded list of compatible codewords. Use a uniform prior over the code. Against a reference transcript with independent fair responses and the same learner, the chance that the codeword belongs to this list is at most $`2/(\alpha^2|\mathcal C|)`$ for code $`\mathcal C`$. Under the true experiment it is at least $`2/3`$. Binary KL data processing therefore requires $`\Omega(N^2)`$ nats. The chain rule gives at most $`nC_\tau/N^2`$ for $n$ adaptive pair readings, proving (1). The list is an information-theoretic test of the trained output law, with no decoding time assumption.

## Checks and limits

[Devroye, Mehrabian and Reddad, Theorem 1.3(ii)](https://arxiv.org/pdf/1806.06887#page=3) give the minimax TV learning rate of order $`\min(1,\sqrt{p/n})`$ with $n$ full samples for the zero-field Ising family on a known graph with $p$ edges. That experiment has no subsequent grouped restriction and supplies whole words. The extra observation cost here is certified by the adaptive pair experiment itself.

[Lean](j20-mix-physical.lean) checks the small-loss step in phase contraction, restriction transfer of exponential moments and the list-size inequality. Trust zero, standard axioms. [Python](j20-mix-physical.py) checks four integer box radii, 70,520 Fourier frequencies and 60 conditional covariance examples, as well as exact activity symmetry on three small band laws. Fourier and covariance probes use NumPy floating point. The probability estimates and asymptotic learning claims are handwritten. No claim of independent review or priority. The sample lower bound is at fixed accuracy. Reopen for a change of the physical measurement class or observation protocol rather than a constant refinement.
