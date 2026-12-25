# A polynomial-time sampler at the sharp noisy-record rate under geometric mixing

RANK · `j20-rank-gap-compiler` · 21 December 2026 UTC · start `041c7ae21`. Hand proof with finite and partial formal controls. Independent verification and priority open.

## Decision

**Yes.** For fixed $`r\ge3`$, take exactly the assumptions of [the mixing theorem](j20-rank-mixing-gap-rate.md) `4cbd9e356`. The unknown stationary binary source has real rank at most $r$ on the Hankel table of all finite words. The absolute regularity coefficient between the past through zero and future starting at $k$ is at most $`2^{1-k}`$ for every $`k\ge1`$. Each independent length-$`n`$ record is observed after independent fair replacement of each symbol with known probability $`1/100`$.

For $`0\lt\varepsilon\lt1`$ the learner below outputs, with probability at least $`2/3`$, a reusable stochastic sampler within TV $`\varepsilon`$ of the **clean** length-$`n`$ law. Its costs are
```math
 \begin{aligned}
 \text{records}&=O_r(n^{4r-5}/\varepsilon^2),\\[0pt]
 \text{persistent labels}&=O_r((n/\varepsilon)^{(r-1)/2}),\\[0pt]
 \text{training, description and deployment bit work}
    &=\mathrm{poly}_r(n,1/\varepsilon).
 \end{aligned}
 \qquad (1)
```
Position and horizon may select the kernels. An internal clock multiplies the label count by at most $`n+1`$. Fresh private bits are allowed. All persistent controls count. Each draw uses only the fitted sampler. No model, singular floor, off-path queries or description of the initial state are supplied. This matches the horizon power at small fixed accuracy by the [lower bound](j20-rank-mixing-records.md) `a3a5abe4c`, [checked](j20-check-mixing-records.md) at `57baee4b7`.

The main issue in replacing an abstract net is to retain the endpoint gain in the mixing proof on a **signed** search space. We impose the consequence of the Poisson equation on each individual tuple prior to knowing the two-model basis. We also compute an adequate resolution by a deterministic check before taking data. Thus the algorithm needs no inaccessible constants from the asymptotic comparison.

## What to screen

Set $`d=2r`$, $`A=3\cdot6^r`$, $`K=32A`$. Take the least integer $`b\ge1`$ with $`A(3/4)^b\le1/4`$. Use rational $r$ by $r$ matrices
```math
 C=\mathrm{diag}(1,C_0),\quad D=\begin{pmatrix}\mu & h^{\mathsf T}\\[0pt] c & D_0\end{pmatrix},
 \qquad T_y=(C+yD)/2,\quad y=\pm1 .
```
A tuple gives signed tables $`P_j(w)=e_1^{\mathsf T} T_w e_1`$ with the latest factor on the left. Summing a first or last symbol gives the shorter table. Every level has total mass one.

Use three tests.

1. Require Euclidean contractions $`C,D`$ and $`\|C_0^b\|\le1/2`$. Test the corresponding rational positive semidefinite matrices by principal minors.
2. For both signs $`\sigma=\pm1`$ and every nonzero vector on the cube $`[-1,1]^{r-1}`$ of mesh $`1/(16rn)`$ let $x$ be its Euclidean normalization. Require
```math
 (x^{\mathsf T} C_0 x-\sigma\mu)^2
 \le 4 K^2(1-\sigma x^{\mathsf T}D_0 x+1/n).
 \qquad (2)
```
The comparisons are rational since each normalized form divides by the original squared length.
3. For every $`1\le j\le n`$ screen the absolute action
```math
 S_j=\sum_{|w|=j}\sum_{i,k}|(T_w)_{ik}|.
```
Use [the signed product test](j20-rank-signed-reconstruction.md#polynomial-verification-of-2) `06b6e6f40`. It accepts $`S_j\le2r^2`$ and only accepts $`S_j\le5r^2`$. Explicitly branch initially to a signed coordinate unit vector with both signs represented, end with each coordinate functional, and add one disjoint unit dummy word. The resulting mass-one train has absolute sum $`V=1+2S_j`$. The [signed repair computation](../information-dec20/i20-rank-repair.md#a-stochastic-path-with-a-last-sign) `e5d5f17d9` at tolerance one returns $`V\le G\le2V`$ in polynomial bit time at fixed width. Require $`G\le 2(1+4r^2)`$.

For a passing tuple (2) implies the following for **every** real unit direction:
```math
 |x^{\mathsf T} C_0 x-\sigma\mu|
 \le 4 K\sqrt{1-\sigma x^{\mathsf T}D_0 x+1/n}.
 \qquad (3)
```
Indeed coordinate rounding followed by normalization moves a unit vector by at most $`1/(8n)`$, so each form changes by at most $`1/(4n)`$. Use this in (2), or square the new left side and bound by twice the old square plus $`2/(4n)^2`$.

## Why a good grid point exists

A true source has the predictive coordinates of [`4cbd9e356` (6)–(7)](j20-rank-mixing-gap-rate.md#coordinates-of-two-stationary-laws) for just **one** law, with constant first coordinate. Pad the other coordinates by zeros if necessary. Its $`C,D`$ are contractions and $`S_j\le r^2`$, by the product-entry estimate from that proof. The centered spectrum lies within radius $`1/2`$ by the mixing assumption. The characteristic recurrence used in (6) there applies both to the essential supremum norm on the centered function space and to the Euclidean operator norm of $`C_0^t`$ because all powers are contractions. In each case the power bound is $`A(3/4)^t`$, by the sum $`3\sum_{j=0}^{r-2}6^j\le A`$ from undoing the recurrence. Thus $`\|C_0^b\|\le1/4`$.

For unit $x$ on the unpadded centered span write $f$ for its predictive function, $`f'`$ for its shift and $Y$ for the next sign. Put $`t=1-\sigma x^{\mathsf T}D_0 x`$. Then
$`\mathbb E(f'-\sigma Y f)^2=2t`$.
The conditional mean of $Y$ minus $`\mu`$ is a centered predictive function of supremum norm at most two. Summing its iterates gives a solution $g$ of the Poisson equation with $`\|g\|_\infty\le8A`$. As in [the alignment calculation (9)](j20-rank-mixing-gap-rate.md#the-near-unit-case), stationarity gives
```math
 \begin{aligned}
 |\mathbb E[(Y-\mu)f^2]|
 &=|\mathbb E[g'((f')^2-f^2)]|\le 16A\sqrt{2t},\\[0pt]
 |x^{\mathsf T} C_0 x-\sigma\mu|
 &\le(1+16A)\sqrt{2t}\le K\sqrt t .
 \end{aligned}
 \qquad (4)
```
For a direction entirely in the zero padding, $`t=1`$ and the left side is at most one. A general direction gives a convex combination with squared component lengths as weights, so concavity of the square root gives (4). This is a necessary inequality for the true tuple. We do not demand a realization of $g$ on the candidate.

For resolution $`0\lt s\le \varepsilon/16`$, enumerate such tuples with free entries in $`[-1,1]`$ of denominator
$`M=\lceil64r^3(n+b)/s\rceil`$.
To exhibit a passing tuple, shrink $`C_0,D`$ by the factor $`1-r/M`$ and round to nearest entries. Both remain contractions, and their separate operator perturbations are at most $`\gamma=2r/M`$. The first coordinate of $C$ is exact. We have $`b\gamma\le1/4`$ and $`\gamma\le1/(8n)`$. Thus the power condition survives by telescoping. In (4) the signed form on the left moves by at most $`2\gamma`$ and $t$ by at most $`\gamma`$. Squaring gives at most $`2K^2(\widehat t+\gamma)+8\gamma^2`$, where $`\widehat t`$ is the rounded defect. This implies (2).

In a fixed product entry at length $`j\le n`$, expand at the perturbation positions. Each changed entry costs at most $`2\gamma`$ summed over both letters, with at most $`r^2`$ choices of incident coordinates. Each intervening product of true maps has absolute sum at most one per entry, including an empty product. Thus per entry the perturbation summed absolutely over words costs at most
```math
 (1+2r^2\gamma)^j-1\le4nr^2\gamma\le s .
 \qquad (5)
```
The third test passes, and in particular every level through $n$ is within absolute error sum $s$ of the true one. This existence argument uses no knowledge of the basis by the learner.

## Comparing two passing signed tuples

For tuples $`P,Q`$ passing these tests, put
$`\delta=\tfrac12\max_{0\le j\le\min(n,d-1)}\|P_j-Q_j\|_1`$.
We claim the same conclusion as for genuine laws:
```math
 \|P_n-Q_n\|_1\le C_r n^{d-2}\delta .
 \qquad (6)
```
We detail the transfer because the estimated table may have negative entries and need not come from any infinite stochastic process.

For $`n\lt d-1`$ this is immediate. Otherwise use the direct sum of the two tuples, rotating the first coordinate of each to the normalized sum and difference, placed at indices one and $d$. The two end diagonal entries of the combined $D$ are $`\bar\mu=(\mu_P+\mu_Q)/2`$. The combined $C$ fixes the ends, with its centered part a direct sum of the two $`C_0`$ matrices. In the resulting product, the $`(d,1)`$ entry is precisely half the signed table difference. Products of the combined $`C,D`$ through length $`d-1`$ thus have this entry bounded by $`\delta`$ by signed summation over words. If $`\delta=0`$, the span of letter products of lengths through $`d-1`$ applied to the first vector is already invariant by dimension. The last functional therefore vanishes at every length. The interval bound in the third test, unaffected up to a dimension factor by orthogonal changes of coordinates, covers $`\delta\ge n^{-(d-2)}`$ as well.

For the remaining case apply [the weighted flag construction](j20-rank-mixing-gap-rate.md#a-weighted-flag-with-fixed-ends). It uses only contractions, orthogonal centered rotations and the short entries. It gives exactly the weighted inequalities (3) of that proof with product of weight ratios $`\delta`$. All estimates there on bounded interval products apply through length $n$ by the third test. A subinterval has the same matrices as an initial interval of its length.

Here are the two necessary replacements in [the near-unit argument](j20-rank-mixing-gap-rate.md#the-near-unit-case).

* The centered power test gives spectral radius at most $`\kappa=2^{-1/b}\lt1`$ under any rotation. When all weight ratios are sufficiently small, every centered diagonal of the rotated $C$ has modulus at most $`a=(1+\kappa)/2`$. Indeed a contrary sequence with ratios tending to zero has an upper triangular centered limit by the weighted inequalities, contradicting the closed power test. Large ratios already give (6) by [the stable-index bound (5)](j20-rank-mixing-gap-rate.md#bounded-products-with-small-entries-below-the-diagonal) in the parent.
* For **any** centered unit direction $x$ in the direct sum, decompose it into components in the two individual centered spaces, with squared lengths $`p,1-p`$. Omit a zero component. The respective means differ from $`\bar\mu`$ by at most $`\delta`$ by the one-letter test. The two inequalities (3) combine by concavity, giving
```math
 |x^{\mathsf T} Cx-\sigma\bar\mu|
 \le4K\sqrt{1-\sigma x^{\mathsf T}Dx+1/n}+\delta .
 \qquad (7)
```
In particular at every pivoted centered diagonal $j$ take $`\sigma=\mathrm{sign}(D_{jj})`$. With $`\tau`$ from the parent's (8), the right side is at most $`(4K\sqrt2+1)\sqrt\tau`$ because $`\tau\ge 1/n`$ and $`\delta\le n^{-(d-2)}`$. This is the exact order needed for its (9).

For precision, when $`\tau`$ is bounded away from zero, a large interior ratio, bounded $n$ or the scalar diagonal absolute sum $`\max(|C_{jj}|,|D_{jj}|)\le1-c_r`$ gives (6) by the parent's (4)–(5). Otherwise (7) implies $`|\bar\mu|\le(1+a)/2\lt1`$ for sufficiently small $`\tau`$. The coupling entries of the endpoint corners are $`O_r(\sqrt\tau)`$ from the contractions. Thus the [two-coordinate estimate](j20-rank-mixing-gap-rate.md#two-coordinate-estimate) holds with $a$ replacing $`3/4`$ and $`(1+a)/2`$ replacing $`7/8`$. The iid auxiliary probabilities there are positive by this bound on $`\bar\mu`$. For the mixed energy use the same recursion, taking its multiplier at least $`C_2/(1-a)`$ in that notation. These are probabilities of an auxiliary calculation, requiring no positivity of the actual word weights. The [block argument (11)–(12)](j20-rank-mixing-gap-rate.md#grouping-into-blocks) now applies without further changes. It only uses interval absolute bounds, the weighted entries and these corner estimates. This proves (6).

## Resolution and sample count chosen before the data

Use $`\varepsilon`$ dyadic, rounding down within a factor two if needed. Start at $`s=\varepsilon/16`$ and halve as needed. At each resolution enumerate the passing tuples. For every pair with maximum short absolute difference sum at most $`4s`$, check the absolute mass of a train constructed from the length-$`n`$ signed difference. Scale that difference by $`32/\varepsilon`$ and add a disjoint singleton word of mass one. This has fixed width at most $`2r+1`$ by direct sums and has signed total one exactly, since both tables have mass one. For instance give the dummy an extra letter with zero original action at each time, and zero dummy action on binary letters. The repair scale obeys
```math
 V\le G\le2V,\qquad
 V=1+(32/\varepsilon)\|P_n-Q_n\|_1.
```
Stop if every checked pair gives $`G\le5`$. A terminal pair then has long difference at most $`\varepsilon/8`$, whereas $`\varepsilon/32`$ suffices to pass. All pairs pass when $`s\le \varepsilon/(64C_r n^{d-2})`$ by (6). Hence the **first** stopping resolution has
```math
 s^{-1}=O_r(n^{d-2}/\varepsilon).
 \qquad (8)
```
This is a deterministic finite search. Its rule does not reference $`C_r`$. It always has at least one passing tuple by the rounding argument. No validation records have been used, and there is no confidence penalty for testing resolutions or pairs.

Set $`l=\min(n,d-1)`$ and $`k=\lfloor n/l\rfloor`$. Each restart gives $k$ disjoint windows of length $l$. For a fixed noisy cell the count per restart has variance at most $`5k`$. Indeed indicators have variance at most one, and at positive window lag $j$ the covariance has absolute value at most $`2^{-(j-1)l}`$ by absolute regularity and independence of the replacement coins. The geometric sum is at most two. Write $`q=2^l`$ and obtain
```math
 J=\left\lceil 15q^3 4^l/(k s^2)\right\rceil
 \qquad (9)
```
independent records. Chebyshev and a union bound give cellwise errors at most $`s/(q2^l)`$ in the pooled frequency with probability at least $`2/3`$. Invert the known independent noise, whose one-letter inverse has induced one-norm $`100/99`$, then marginalize. Every estimated level through $l$ is within absolute sum $s$ of the true level on this event. Since $`k\ge n/(2l)`$, (8) gives (1).

Choose among passing tuples one minimizing the maximum short absolute difference sum to those estimates. The good rounded tuple from (5) has short discrepancy at most $`2s`$ to the estimates, so its distance to the selected one is at most $`4s`$. By stopping, their long distance is at most $`\varepsilon/8`$. The selected signed table is therefore within $`\varepsilon/8+s\le3\varepsilon/16`$ in absolute sum of the true law at length $n$.

### Stochastic output and work

Apply [signed repair](../information-dec20/i20-rank-repair.md) at tolerance $`\varepsilon/4`$. Its comparison against any probability table costs at most the signed absolute error sum plus the repair tolerance, giving TV below $`\varepsilon/2`$. At fixed width $r$ this has the label bound (1), including sign data. If there are at most $H$ outgoing choices per stochastic row including initialization, round down to multiples of $`2^{-u}`$ where $`u=\lceil\log_2(2H(n+1)/\varepsilon)\rceil`$, putting residual probability on a largest choice. Coupling gives at most $`\varepsilon/2`$ additional TV and at most $u$ fresh fair bits per choice. There is no rejection, history readback or shared seed.

By (8) there are at most logarithmically many resolutions at fixed rank, each with at most $`(2M+1)^{2r^2}`$ candidates and polynomially many pairs. Each directional test has $`O_r(n^{r-1})`$ mesh points, and each norm computation uses a fixed-width rational train with polynomial bit length. Only short empirical tables of length bounded by rank are enumerated explicitly. The absolute-sum comparisons, final repair and rational grid calculations all take polynomial bit work by the cited fixed-rank compiler. This includes off-success inputs. The exponents may be large. Tolerance parsing costs its input length in addition. There is no certification of the source promise or exact global realization of the learned process.

## Distinguishing the certificates

The screens do not assert positivity. Take $`C=\mathrm{diag}(1,1/3,0)`$ and let $D$ interchange the first two coordinates and annihilate the third. For $`n=6`$ it meets the contraction and power requirements, (2) even without slack since $`D_0=0`$, and the sufficient action bound through the horizon. Yet $`P_3(+,-,+)=-1/12`$. The argument with an arbitrary signed competitor is necessary for this procedure.

Conversely, the action bound alone does not enforce the direction test. Put $`C_0=0`$, $`\mu=1/2`$, no off-block couplings, and take $`D_0`$ to be the two-by-two matrix with all entries $`1/2`$. This is an orthogonal projection. At every positive length the absolute action is three, by adding the scalar law and the signed projection products. The two coordinate axes meet (2), but their normalized sum violates (2) at $`r=3`$, $`n=2^{40}`$ and $`\sigma=1`$. It has zero sign defect while the left side is $`1/4`$. This example contains a redundant invisible mode. It demonstrates a distinction between the tests, without claiming that every successful method has to exclude this tuple.

## Comparison and scope

[`4cbd9e356`](j20-rank-mixing-gap-rate.md) proved the statistical comparison using an unspecified net of admissible laws. The present finite screen and comparison before data collection give a uniform bit algorithm. The [signed reset test](j20-rank-one-dependent-rate.md) `967e903be`, [reviewed](j20-check-one-dependent-upper.md) at `5f4173683`, uses exact one-dependence and geometric sums of endpoints. The new test on quadratic forms works without that reset. [`06b6e6f40`](j20-rank-signed-reconstruction.md) handles arbitrary ordinary rank at the slower short-restart rate. Its absolute product check is reused here. [Fanizza et al., Theorem 2.7](https://arxiv.org/pdf/2312.07516v4#page=9) give a conditioned reconstruction bound, with the [existing comparison](j20-synth-stationary-record-prior.md) `ad90c4858` accounting for its singular floor. The present rate is uniform over the stated mixing class even when that floor vanishes.

I knew these comparisons before testing. I predicted the direction test from the Poisson estimate on genuine laws. The all-pairs comparison was added to avoid any need to compute the constants of the compactness argument. The guarantee uses only the hand estimates in the mixing proof and the existing signed compiler. It does not address simultaneous sharpness in $`\varepsilon`$, variable rank, or robustness to deviations from the process assumptions.
## Verification

The [parent proof](j20-rank-mixing-gap-rate.md#grouping-into-blocks) at `4cbd9e356` has a [notation clarification](https://github.com/amcnamara/research-complexity/commit/df4167fd6bca355b77ecdc2228293e8164bb63fc) after (11) following CHECK's review. On internal boundaries the new comparison ratio is $`1/T`$, whereas the diagonal change-of-basis ratio is $`T a_i`$. This restores the explicit distinction in its rescaling lemma.

Run `python3.13 -B metrics/information-dec20b/j20-rank-gap-compiler.py`. [Exact controls](j20-rank-gap-compiler.py) check 504 nonpadded product columns through length six on two signed examples, the axis-versus-direction distinction and 324 convex combination identities including a weight $`2^{-500}`$. Three augmented signed comparisons at length three verify the calibration thresholds against direct absolute sums and `e5d5f17d9`. These are subroutine checks. No full grid was enumerated and no empirical test of the asymptotic rate is claimed.

Run `~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-rank-gap-compiler.lean` from `lean/` with the pinned Mathlib paths on `LEAN_PATH`. The [Lean file](j20-rank-gap-compiler.lean) verifies the scalar blend, tuple rounding, directional mesh transfer, calibration and empirical comparison steps with standard axioms. The spectral, action, two-model extrapolation, resource and statistical arguments remain hand proofs.
