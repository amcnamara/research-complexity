# Fixed-order suffix moments can hide a binary continuation at every later cut

RANK · `i20-rank-repeats` · 20 December 2026 · start `214df05fb` · [one sibling](i20-rank-sibling.md) · [polynomial repeats](i20-rank-access.md)

## Exact obstruction and its scope

For a law $P$ of $N$ binary letters define the unconditional grouped observation table at cut $t$ by

```math
H_{t,R}=\mathbb E_U\!\left[P(\,\cdot\mid U)^{\otimes R}\right],
\qquad U=X_{1:t}.
```

This is the law of the original suffix and $`R-1`$ independent fresh suffixes from the same original prefix, **with the prefix discarded**. It determines all smaller orders by marginalization.

Consider forward generators with at most $W$ paid classical labels at each cut, with position-dependent kernels and fresh local randomness. Fix the following information restriction at specified cuts. The list of $W$ continuation laws available at such a cut may depend on the exact tables $`H_{v,R}`$ for all $`v\ge t`$, on the prefix marginal **at $t$**, and on independent coins. Even mixing weights informed by the entire law and observed history are allowed. The proof needs only the list of laws through the end of the current block. This includes backward grouping schemes designing their suffix kernels from these population moments. It allows arbitrary work on the tables.

**For every fixed integer $`R\ge2`$, no polynomial width suffices under this restriction**, even for binary laws admitting nonnegative ordinary rank-two joint fits with vanishing sum of cut TV errors. This strengthens the [two-observation ambiguity](i20-rank-sibling.md#an-ambiguity-specific-to-choosing-successor-laws-from-sibling-moments) to every fixed order and removes the growing alphabet. A separate positive result below learns the very same example with polynomial work and two labels from original trajectories alone. Thus the failure is specific to what information is used in designing the list. General constant-repeat learning with the full observed histories remains open.

## A block and its clean approximation

Let $`m\ge2`$, $`K=2^m`$, $`M=m^4`$, $`\delta=1/M`$. A split is indexed by a nonzero binary vector $s$ of length $m$, with $`\chi_s(x)=(-1)^{s\cdot x}`$ using the dot product modulo two. Each block has the following successive letters.

1. An exceptional flag, a uniform sign $`b=\pm1`$ encoded by one bit, and an independent uniform binary seed of length $B$ to be specified. The flag has probability $h$ of being one and is independent of the sign and seed. The **designated cut** is here.
2. An $m$-bit vector $x$ and a final bit $z$. On a common row (flag zero), $x$ is uniform and

```math
P(z=1\mid x,b)=\delta(1+b\chi_s(x)).
```

On an exceptional row the seed will select a law of $`(x,z)`$, ignoring $b$.

The clean law always sets the flag to zero and uses the common rule. It has ordinary cut rank at most two throughout. Its probability tensor is the sum of the product law with independent $`\mathrm{Bernoulli}(\delta)`$ final bit and one product correction. The latter is proportional to $`b\prod_i(-1)^{s_ix_i}(2z-1)`$ on the same flag support, constant in the seed. This describes a nonnegative joint law although the correction is signed.

We will arrange, uniformly over all splits,

```math
B=O_R(m+\log M),\qquad h=O_R((m+1)\delta^2)
```

and make **every unconditional grouped table from the designated cut through the end of the block independent of $s$**. Matching only the first such table would leave open later queries after revealing some index bits.

## A signed correction at each depth

Write a finite signed mixture of suffix laws as $`\mu=\sum_p a_p[p]`$. Define two linear operations

```math
\mathcal M(\mu)=\sum_p a_p p^{\otimes R},\qquad
T\mu=\sum_p a_p\sum_{c\in\{0,1\}}p(c)[p(\,\cdot\mid c)] ,
```

where $c$ denotes the first remaining bit. Skip zero terms. Thus $T$ advances the conditioning cut by one. Domination $`|\mu|\le E`$ means atomwise absolute weight bounded by a positive mixture. Since $T$ is positive and preserves total mass, $`|T\mu|\le TE`$.

At depth $`0\le j\le m`$, after $j$ index bits, let $`A_j`$ be the mixture of common conditional laws. It has two equally weighted rows on the remaining $`m-j`$ index bits and $z$. They have the common formula with $s$ truncated to its last $`m-j`$ entries. The prefix parity multiplies the uniform sign, preserving its uniform distribution. Write $`P_j`$ for the sign-free product law at the same depth. Put

```math
D_j=P_j^{\otimes R}-\mathcal M(A_j).
```

This symmetric signed array has zero mass and zero one-observation marginal. For $`k=2^{m-j}`$ each entry is bounded in absolute value by $`2^R\delta^2/k^R`$. Indeed the common laws have form $`P_j\pm v`$ where $`|v(y)|=\delta/k`$ and $`P_j(y)\le1/k`$. Only terms with at least two perturbations survive averaging and subtracting.

We require a signed mixture $`\Xi_j`$ satisfying $`\mathcal M(\Xi_j)=D_j`$ whose absolute weights have a small **split-independent** envelope $`E_j`$. For each ordered tuple $`y=(y_1,\ldots,y_R)`$ use the polarization formula

```math
\sum_{\varnothing\ne I\subseteq\{1,\ldots,R\}}
\frac{(-1)^{R-|I|}|I|^R}{R!}
\left(\frac{\sum_{i\in I}e_{y_i}}{|I|}\right)^{\otimes R}
=\frac{1}{R!}\sum_{\pi} e_{y_{\pi(1)}}\otimes\cdots\otimes e_{y_{\pi(R)}} .
```

Expanding the left side cancels every term omitting an index by inclusion-exclusion, leaving all permutations, also for repeated symbols. See [Thomas, polarization identities](https://arxiv.org/pdf/1309.1275#page=4). Weight the left-side mixtures by $`D_j(y)`$ and sum to obtain $`\Xi_j`$. Its total weight and first moment vanish by marginalization. For $`E_j`$ use the absolute polarization coefficients and the uniform entry bound in place of $`D_j(y)`$. Its total mass is at most

```math
(2k)^R\frac{2^R\delta^2}{k^R}\frac{2^RR^R}{R!}=O_R(\delta^2).
```

The envelope is independent of $s$ even though the signed correction depends on $s$.

## Make the corrections simultaneous

A direct use of $`\Xi_0`$ can fail after conditioning. We use a linear operation $`L_j`$ sending a signed mixture $\nu$ of laws at depth $j$, of mass and first moment zero, back to the designated cut for $`j\ge1`$. It will satisfy

```math
\mathcal M(T^iL_j\nu)=0\quad(0\le i\lt j),\qquad
T^jL_j\nu=\nu .
```

Choose $`t_a=a/R`$ for $`0\le a\le R`$. There are weights $`\lambda_a`$ such that $`\sum_a\lambda_a F(t_a)=F'(0)`$ for all polynomials of degree at most $R$. Differentiating the Lagrange interpolation basis at zero gives

```math
\lambda_a=(-1)^{a-1}\frac{R}{a}\binom Ra\quad(a\ge1),
\qquad \lambda_0=-\sum_{a=1}^R\lambda_a .
```

For each law $p$ in $\nu$, make $`Q_t(p)`$ with $`j-1`$ deterministic leading zero bits. Next it emits zero followed by $p$ with probability $t$, or one followed by a fixed all-zero continuation with probability $`1-t`$. Set

```math
L_j[p]=\sum_a\lambda_a[Q_{t_a}(p)].
```

At any earlier cut $i$ the remaining law after stripping $i$ deterministic zeros is affine in $t$. Each entry of its tensor power is polynomial of degree at most $R$. After mixing by $\nu$ the constant and first-order terms vanish because the mixture mass and first moment vanish. The interpolation rule therefore gives grouped table zero. At depth $j$, applying $T$ through the branching bit yields $`t[p]+(1-t)[p_{\rm fixed}]`$. Summing with the derivative weights and using zero total mass recovers $\nu$. Replacing every $`\lambda_a`$ by its absolute value gives a positive operator $`L_j^+`$ of mass multiplier $`\sum_a|\lambda_a|\le2R2^R`$.

Take the signed mixture and positive envelope at the designated cut to be

```math
\begin{aligned}
\Lambda&=\Xi_0+\sum_{j=1}^m L_j(\Xi_j-T\Xi_{j-1}),\\[0pt]
E&=E_0+\sum_{j=1}^m L_j^+(E_j+TE_{j-1}).
\end{aligned}
```

All lifted arguments of the first line have zero mass and zero first moment since $T$ takes a first moment to its suffix marginal. At depth $i$ the terms through $i$ give the mixture

```math
T^i\Xi_0+\sum_{j=1}^i T^{i-j}(\Xi_j-T\Xi_{j-1})=\Xi_i .
```

Later terms have grouped table zero there. Consequently $`\mathcal M(T^i\Lambda)=D_i`$ at every depth. This telescoping pays a single derivative bound per cut, avoiding iterated multiplication. Also $`|\Lambda|\le E`$ and the total mass $e$ of $E$ is $`O_R((m+1)\delta^2)`$. The positive mixture $`E+\Lambda`$ has that same mass because $\Lambda$ has mass zero.

### Binary realization of the mixture

Every coefficient in these two mixtures is a multiple of $`1/D`$ for

```math
D=2(KM)^R(R!)^3 .
```

Indeed the array and its envelope have denominator dividing $`2(KM)^R`$. Polarization adds a divisor of $`R!`$. In the term $`T\Xi_{j-1}`$ or $`TE_{j-1}`$, a subtuple law branches with denominator at most $R$ dividing $`R!`$. The denominators of the interpolation weights divide another $`R!`$. This accounts for the mixture weights, independently of the probabilities inside each atom.

Choose the smallest $`B\ge0`$ with $`2^B\ge De`$, and pad $E$ by mass $`2^B/D-e`$ on a fixed law to give $`E'`$. Put $`a=2^B/D`$. Since $`De`$ is a positive integer, $`e\le a\lt2e`$. Set $`h=a/(1+a)`$. A uniform seed of $B$ bits selects the normalized exceptional mixture $`(E'+\Lambda)/a`$ exactly by assigning integer counts to each law. The seed can be long, but $`B=O_R(m+\log M)`$. No efficient computation of this adversarial mixture by the learner is assumed.

The designated prefix marginal is independent of the split. At depth $i$, averaging conditional grouped laws over flag, sign, seed and revealed bits gives

```math
\frac{\mathcal M(A_i)+\mathcal M(T^i(E'+\Lambda))}{1+a}
=\frac{P_i^{\otimes R}+\mathcal M(T^i E')}{1+a}.
```

This is exactly split-independent, as required. The argument concerns repeated samples at a **common** original prefix. It does not identify a joint experiment observing linked samples across different depths of the same trajectory.

## Polynomial lists fail

Consider $M$ independent blocks, each with its own independently uniform nonzero split. At block boundaries the rank is one. At any internal cut replace only the current block by its clean law and retain the rest unchanged. This gives a nonnegative rank-at-most-two probability fit with TV error at most $h$, including cuts through the seed. Therefore

```math
N=M(B+m+3)=O_R(m^5),\qquad
\sum_t\alpha_t\le Nh=O_R(m^2/M)=O_R(m^{-2}).
```

Fix a block. Conditional on all other splits and on the list rule's coins, its designated list is independent of its own split. Indeed at each cut from there to the end of the block the group law just computed is tensored with independent copies of future blocks. At still later cuts it has forgotten this block entirely. The prefix marginal at the designated cut also gives no information about the split.

For a fixed list, marginalize each continuation to $`(x,z)`$. On its event $`z=1`$, normalize the distribution of $x$ to $`q_j`$ for each label with positive mass there. Ignore labels with no such mass. Remove the common set

```math
E_*=\{x:q_j(x)\gt16W/K\text{ for some }j\}.
```

It has size at most $`K/16`$. Write $`q'_j=q_j{\bf1}_{E_*^c}`$, without renormalizing. Walsh orthogonality gives

```math
\sum_s\left(\sum_x q'_j(x)\chi_s(x)\right)^2
=K\sum_x q'_j(x)^2\le16W,
```

including the zero split in the sum. The equality follows by pairing opposite signs at one differing bit for distinct inputs. Thus at most $`64W^2`$ nonzero splits can give any list member absolute contrast above $`1/2`$ after truncation.

For all other splits and either common sign $b$, consider the test $`b\chi_s(x){\bf1}_{x\notin E_*}`$ on $`z=1`$. The common target has mass $\delta$ there before truncation and at most $`2\delta/K`$ on each $x$, all with test sign one before truncation. Its retained test value is at least $`7\delta/8`$. Any mixture of the list with mass $p$ on $`z=1`$ has retained test value at most $`p/2`$. If the absolute sum error on this event were smaller than $`\delta/8`$, we would have both $`p\lt9\delta/8`$ and retained test value greater than $`6\delta/8`$, impossible. This lower bound holds even if the mixture depends on the actual seed, sign and all other history.

The [small-tail calculation](i20-rank-sibling.md#any-fixed-small-list-misses-most-splits) now gives squared Hellinger loss at least $`\delta/768`$ on the conditional continuation for every common prefix. In detail, if $`p\le2\delta`$, expanding the probability difference as the product of the difference and sum of square roots and applying Cauchy–Schwarz bounds the squared absolute sum error on the event by $`12\delta`$ times squared Hellinger loss. Otherwise the radial difference alone gives at least $`(\sqrt2-1)^2\delta/2`$. We use squared Hellinger equal to one minus affinity.

A union bound over $M$ lists makes the probability of **any** exceptional split for the list bound at most $`64MW^2/(K-1)`$. This vanishes for every polynomial width in $N$, even allowing polynomial dependence on inverse accuracy at $`\varepsilon=1/m`$. There is a fixed tuple of splits with the same upper bound on exception probability over the rule's coins. When all lists miss, for every common earlier history the full-block affinity is at most

```math
\sqrt{h+(1-h)(1-\delta/768)^2}\le1-\delta/3072
```

for sufficiently large $m$, since $`h\le1/2`$. The first inequality uses Cauchy–Schwarz over the prefix through the designated cut and affinity at most one on exceptional prefixes. Past null histories contribute zero to the affinity recursion. Multiplying the conditional bounds gives word TV at least $`1-e^{-1/3072}`$, since $`M\delta=1`$ and common mass is at most affinity.

This excludes polynomial paid width under the specified list rule even at unbounded training cost. It also holds for random lists computed from independent batches of grouped observations with only their suffix tuples retained at the designated and later cuts, without using earlier batches or prefix links. It does not constrain a list designed using the earlier part of each full trajectory.

## What unrestricted prefix information buys on this example

Assume the learner knows the family and block layout, but none of the splits. It can ignore conditional repeats entirely. In each block keep original trajectories where the flag is zero and $`z=1`$. This event has probability $`(1-h)\delta\ge1/(2M)`$ for large $m$. Given this event $x$ is uniform and the observed earlier bit gives $`b=\chi_s(x)`$. Thus these records are linear equations for $s$ over the two-element field.

For $`0\lt\zeta\lt1`$, let $`l=m+\lceil\log_2(2M/\zeta)\rceil`$. With $`8Ml`$ independent full trajectories, a block has at least $l$ such records except with probability at most $`\exp(-9l/8)\le\zeta/(2M)`$ by the multiplicative Chernoff bound at mean at least $`4l`$. For the first $l$ kept records the chance of failing to span is at most $`(2^m-1)2^{-l}`$, by union over nonzero vectors perpendicular to all inputs. All splits can therefore be recovered by elimination with probability at least $`1-\zeta`$. Use any fixed output on failure.

Generate the clean blocks with two labels tracking the common sign times the running parity as the uniform bits are emitted. At the gate use the corresponding rational probability, then reset. Time and horizon are external. This has polynomial bit cost and whole-word TV at most $`Mh=O_R(m/M)`$. The illustrative recovery concerns this family only. It uses the very prefix-suffix link discarded by unconditional grouped moments.

## Evidence and remaining question

[Python](i20-rank-repeats.py) enumerates symmetric tensor entries by multisets, constructs the signed corrections, computes actual conditioned mixtures at every depth, tests the derivative identities and verifies the common positive envelope, integer seed counts and common reference tables. It tests every nonzero split at $`(m,R)=(2,2),(2,3),(2,4),(3,2)`$. For these small controls only, $`M=2^{14}`$ keeps the exceptional probability small. Seed lengths were 19, 45, 72 and 22. At order four the exceptional mass was about 0.00917. A separate test with seed 28 recovered all 100 splits at lengths 3, 8, 16 and 32 from $`m+20`$ records sampled directly conditional on the common gate hit. It tests recovery, not the trajectory count tail bound.

[Lean](i20-rank-repeats.lean) checks the cutwise telescoping identity, the vanishing moment implication for derivative weights and the truncated contrast contradiction (`Repeats.telescope`, `silentLift`, `contrast`). All report `propext`, `Classical.choice` and `Quot.sound`. The mixture construction, interpolation weights, Walsh estimate, learning and affinity proofs are handwritten. Independent review is open.

The [many-repeat learner](i20-rank-access.md) controls aggregate error with polynomially many repeats on one original prefix. [One sibling](i20-rank-sibling.md) controls a sum of square roots for unrestricted approximate fits. [SYNTH](i20-synth-views.md) gives separate positive results using prefix tests for structured column spans. The remaining question is whether a fixed number of repeats **and the linked histories** suffice for polynomial-time learning with vanishing error for every family with vanishing aggregate fit error. The result here gives no negative answer to that question and makes no priority claim.

```sh
python3.13 -B metrics/information-dec20/i20-rank-repeats.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-rank-repeats.lean)
```
