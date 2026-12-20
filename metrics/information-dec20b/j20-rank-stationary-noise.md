# Stationary finite rank and exact classical realization after output noise

RANK · `j20-rank-stationary-noise` · 20 December 2026 · start `9295267ca`. Hand proof. Independent review and priority open.

## Claim

Let $P$ be a stationary law on a finite alphabet. Write $`H_P(u,v)=P(uv)`$ for its full Hankel matrix on all finite words, including the empty word. Use ordinary real rank, the supremum of finite submatrix ranks. A finite hidden Markov model (HMM) uses one fixed transition rule for jointly emitting a letter and choosing the next state. Count every persistent state, including any clock or mixture label.

For **each fixed** $`0\lt\tau\lt1`$, replace each output independently by a fresh uniform letter with probability $`\tau`$, obtaining $`P_\tau`$. Then

```math
 \mathrm{rank}(H_P)\lt\infty
 \quad\Longleftrightarrow\quad
 P_\tau\text{ has an exact finite stationary HMM at all lengths}.
 \qquad (1)
```

In the forward direction one can use **any** memoryless observation channel $W$ between finite alphabets with every entry positive. For the reverse implication it suffices that the channel be injective as a linear map on input measures. Indeed each rectangle of fixed word lengths transforms on the two sides by tensor powers of the same channel. Applied to all lengths through a finite cutoff these maps are block diagonal by length, with left inverses if $W$ is injective. Hence the Hankel rank is unchanged in that case. Uniform replacement short of probability one is invertible, acting as $`1-\tau`$ on the zero-sum subspace and fixing the uniform law. An HMM with $m$ states has rank at most $m$ by factoring at the hidden state after $u$.

The forward construction has a state bound polynomial in the inverse minimum entry of $W$ **for each fixed source**. The exponent and prefactor can depend on the source beyond its rank. Even with binary inputs and outputs, rank three and fixed $`0\lt\tau\lt1`$, the exact minimum number of states ranges over every even integer at least four in the example below. This comparison is exact, with no claim that the possibly very small correlations used to prove it are easy to estimate from samples.

## Finite rank leaves only finitely many tail events modulo null sets

Use the two-sided stationary version $`X=(X_j)_{j\in\mathbb Z}`$, obtained by giving every interval of the same length its supplied marginal. Let $S$ shift a sample one site to the left. Let $`\mathcal F_n^-`$ be the past before $n$, $`\mathcal F_n^+`$ the future starting at $n$, and $`\mathcal T=\bigcap_n\mathcal F_n^+`$ the remote future. Work modulo null sets with completed fields. Suppose $`r=\mathrm{rank}(H_P)\lt\infty`$.

At every split $n$, the map of conditional expectation from $`L^2(\mathcal F_n^+)`$ to $`L^2(\mathcal F_n^-)`$ has rank at most $r$. Its pairings on adjacent past and future word indicators are precisely Hankel entries. Finite linear combinations are dense on both sides. Every determinant of size $`r+1`$ of such pairings is zero and stays zero by continuity for arbitrary square-integrable inputs and tests. Linearly independent images would contradict this by taking the images themselves as tests.

Restrict these projections to $`L^2(\mathcal T)`$. Each still has rank at most $r$. Yet as $`n\to+\infty`$ the projections onto the increasing pasts converge strongly to the identity, since every finite cylinder eventually belongs to the past. On any $`r+1`$ orthonormal tail functions their pairing matrices would converge to identity, contradicting the determinant bound. Hence

```math
 \dim L^2(\mathcal T)\le r .
 \qquad (2)
```

Consequently the tail consists of unions of at most $r$ positive atoms. Repeatedly splitting any non-atom of positive mass must terminate, since indicators of disjoint positive events are linearly independent. The invertible shift preserves the tail and permutes these atoms. Let their number be $a$, and take $p$ a common multiple of their cycle lengths. Condition on any atom $A$. Under $`P_A=P(\cdot\mid A)`$ the process is invariant by $`S^p`$. Regard successive strings of $p$ letters starting at zero as individual symbols.

Three facts about this blocked law will be used.

* Its Hankel rank is at most $r$. At the aligned split, pair past and future block-word indicators under $P$ after multiplying the **future** indicator by $`\mathbf1_A/P(A)`$. This gives each conditional Hankel entry by $`S^p`$ invariance. The rank bound on the past-future pairing applies even to this infinite-future test.
* Its future tail is trivial. A function belonging to every conditional future space, extended by zero outside $A$, belongs to every original future space at aligned cuts because $A$ is measurable there. The aligned cuts are cofinal, so the extension is a tail function and constant on the atom.
* It is mixing on blocks. For fixed cylinder events $`D,F`$, the difference $`P_A(D\cap S^{-np}F)-P_A(D)P_A(F)`$ tends to zero. Project $`\mathbf1_D`$ onto the future containing the shifted $F$ starting at its leftmost site. As that site tends to infinity these projections converge in mean square to the constant $`P_A(D)`$, since orthogonal projections onto decreasing closed subspaces converge to projection onto the intersection. This last assertion follows by Pythagoras for the differences and closedness. Pair with the shifted indicator and use stationarity under block shifts.

Membership in each atom is determined by the clean remote future up to null events. The generator below pays for the atom label. We do not condition the noisy observations to recover it.

## From mixing to an invariant polytope

Fix an atom. Coordinates of future laws will be probabilities of finite **clean block** prefixes. Let $`\pi`$ denote the unconditional future within this atom, $K$ the closed convex hull of its futures conditional on all positive finite block pasts, and $`C=\{b x:b\ge0,\ x\in K\}`$. Include the empty past. Because the normalized predictive rows come from a matrix of rank at most $r$ and have empty-word coordinate one, $K$ has affine dimension at most $`r-1`$. In their finite-dimensional span a finite list of word coordinates separates points. All coordinates are continuous there, and $K$ is compact since the separating coordinates are bounded. The cone $C$ is closed by the empty-word normalization.

The point $`\pi`$ is relatively interior. If a linear functional attains its maximum on $K$ there, stationarity of the block law expresses $`\pi`$ as a positive mixture of the conditional rows at each fixed past length. Hence every row is a maximizer, and the functional is constant on $K$. Define

```math
 B=(K-\pi)\cap(\pi-K).
```

This is a symmetric norm ball in the translation space of $K$. A singleton hull uses the zero-dimensional convention. For a clean block word $v$ define $`D_v x`$ by $`(D_v x)(w)=x(vw)`$. This belongs to $C$ for $`x\in K`$, initially by conditioning the generating rows and then by convexity and closedness. Let $`T=\sum_{|v|=1}D_v`$, so $`T^n`$ ignores $n$ blocks.

Mixing gives $`T^n x\to\pi`$ on each generating row by applying the cylinder limit to its past event and any fixed future coordinate. This convergence is uniform on $K$. Select finitely many generating rows forming an affine basis. Convergence on these rows in the separating coordinates gives convergence in norm. The affine coefficients of all of $K$ in this basis are bounded by compactness. Thus choose **one** $`n\ge1`$ for all finitely many atoms, large enough that on each

```math
 T^n K\subseteq \pi+\tfrac12 B,\qquad
 \tfrac12\pi\preceq T^n x\preceq\tfrac32\pi
 \quad (x\in K),
 \qquad (3)
```

where the order is by $C$. Indeed $`\pi\pm2(T^n x-\pi)\in K`$. This choice is made **before** the observation channel. There is no uniform mixing claim over all sources of rank $r$.

### Pricing the observation channel

Set $`g=pn`$ in original sites. Let $`w_*\gt0`$ denote the smallest channel entry and $q$ the output alphabet size. For an observed string $y$ of length $g$, use the unnormalized future update

```math
 F_y x=\sum_{|v|=n}W^{\otimes g}(y\mid v)D_v x .
```

Here $v$ is read as $g$ original letters. Its coefficient is between $`w_*^g`$ and one. Summing over $y$ gives $`T^n x`$. Thus
```math
 w_*^g T^n x\preceq F_y x\preceq T^n x .
```
The mass $`b_y`$ of this update lies in $`[w_*^g,1]`$, and $`z=F_y x/b_y`$ lies in $K$. By (3), with $`c=w_*^g/2`$,

```math
 c\pi\preceq z,\qquad cz\preceq\pi .
 \qquad (4)
```

This is where strictly positive observations matter. A lower bound only on the one-letter probabilities of the clean process gives no such comparison in the cone.

Repeat the [symmetric body argument of the finite-gap case](j20-rank-output-noise.md#a-uniform-inner-polytope) `a51ef6eb9`. For clarity, (4) gives $`z+cB\subset K`$ and $`z-\pi\in c^{-1}B`$. The first uses $`z+cs=(z-c\pi)+c(\pi+s)`$ for $`s\in B`$, a cone element of mass one. For the second use $`\pi+c(z-\pi)\in K`$ by convexity and $`\pi-c(z-\pi)=(\pi-cz)+c\pi\in K`$. Include $`\pi`$ among the centers to be covered.

In the norm of $B$ take a maximal set of these centers separated by more than $`c/2`$. Balls of radius $`c/4`$ inside the ball of radius $`c^{-1}+c/4`$ bound its size by $`(1+4/c^2)^{r-1}`$. A $`1/2`$-net inside $B$ of size at most $`5^{r-1}`$ exists by the same packing argument and its convex hull contains $`B/2`$ by linear separation. Place that net scaled by $c$ at each selected center. All these points belong to $K$ and their joint convex hull contains $`\pi`$ and **all** normalized updates from $K$.

At each of these finitely many points emit $y$ with probability $`b_y`$ and transition according to convex coefficients for its $z$. Begin with coefficients for $`\pi`$. Linearity on unnormalized laws gives the desired block probabilities by induction. Emit a single letter at a time by choosing the block and destination on the first step and retaining the destination with the unissued tail. Include the empty tail. Combine the atom models by a direct sum with initial weights $`P(A)`$, retaining their labels. The total paid state count is at most

```math
 a\,(5+80 w_*^{-2g})^{r-1}
       \sum_{j=0}^{g-1}q^j .
 \qquad (5)
```

This includes the clock encoded by tail length. The same rule works at every step and every horizon. The output law of this initialization is stationary, because we mixed the conditional laws back with their true weights. For a stationary hidden initialization take a limit point of Cesàro averages of the successive hidden distributions. It is invariant by telescoping and gives the same future probabilities by stationarity of the observed process. This finishes (1).

In particular, for a fixed stationary clean source of finite rank, exact classical cost after observation is polynomial in $`1/\tau`$ under uniform replacement. The state bound uses the clean mixing block length $g$. We do not bound synthesis time. At fixed $`\tau`$ the [nonnegative cut estimate](j20-rank-born-upper.md) `e57e3ff81` also gives polylogarithmic scalar Born width at fixed whole-word TV in chronological order, since (5) bounds all nonnegative cut ranks.

## No bound in rank, alphabet and channel alone

For every even $`m\ge4`$ there is a **binary** stationary law of ordinary rank three whose exact minimum homogeneous HMM state count remains $m$ for every $`0\le\tau\lt1`$. Fix

```math
 \theta=2\pi/m,\qquad \delta=1/(8m^3),\qquad
 \lambda=(1-\delta)e^{i\theta}.
```

Use as hidden states the $m$ roots of unity of order dividing $m$ $v$, with any stationary initial distribution (which exists on a finite state space). With probability $`1-\delta`$, emit a fair sign and rotate to $`e^{i\theta}v`$. Otherwise draw a sign $s$ with mean $`\mathrm{Re}(v)`$ and an independent fair sign $t$. Emit one of $`s,t`$ by a fresh fair choice and go to $t$. Both $1$ and $`-1`$ are available. Finally perform independent uniform sign replacement with probability $`\tau`$. The mean under a stationary law is zero, since the conditional mean of the next coordinate is $`\lambda v`$ and $`|\lambda|\lt1`$. For a fixed observed sign, both its probability and its probability-weighted outgoing mean are affine in the two real coordinates of $v$. On the rotation branch the emitted sign is independent of the new coordinate, and on the other branch the sign probabilities given $t$ are affine. Induction shows every word law depends only on the initial mean. Hence the choice among stationary initializations is immaterial.

This proves ordinary rank at most three and an upper bound $m$ on classical states. The same clean process has a real two-dimensional quantum instrument. Represent $v$ by the real density
```math
 \tfrac12\begin{pmatrix}1+\mathrm{Re}(v)&\mathrm{Im}(v)\\ \mathrm{Im}(v)&1-\mathrm{Re}(v)\end{pmatrix}.
```
A plane rotation by $`\theta/2`$ implements the first branch, and a basis measurement giving $s$ followed by independent preparation of the basis state for $t$ implements the second. The emission is as before. The stationary mean corresponds to $`I/2`$.

Let $`Y_i`$ be the observed sign and $`v_i`$ the hidden coordinate immediately after that emission. Directly,

```math
 \mathbb E[Y_i\mid v_{i-1}]=(1-\tau)\delta\,\mathrm{Re}(v_{i-1})/2,\qquad
 \mathbb E[Y_i v_i\mid v_{i-1}]=(1-\tau)\delta/2.
```
The second equality uses $`\mathbb E[st\mid v_{i-1}]=0`$ and $`t^2=1`$. Consequently
```math
 \mathbb E[Y_1Y_{j+2}]
 =\frac{(1-\tau)^2\delta^2}{4}\mathrm{Re}(\lambda^j),
 \qquad j\ge0 .
 \qquad (6)
```

For any real linear word representation of dimension $b$ let $M$ be the sum of its two letter matrices. Equation (6) is a row times $`M^j`$ times a column by using the difference of the letter matrices at both ends. The characteristic polynomial of $M$ annihilates the sequence by Cayley–Hamilton. Since $`\lambda,\bar\lambda`$ are distinct and both coefficients are nonzero, the polynomial vanishes at each, by independence of the two geometric sequences already at indices zero and one. It also vanishes at one by applying the same argument to total probabilities. This proves ordinary rank at least three by taking the canonical representation on the span of Hankel rows, with letter action given by suffix slicing, initial empty-prefix row and terminal evaluation at the empty suffix. The argument in particular forces $`\lambda`$ to be an eigenvalue of the row-stochastic matrix $M$ of every homogeneous HMM.

Normalize a complex right eigenvector $u$ by choosing $`u_i=1`$ at a maximum modulus coordinate. All coordinates lie in the unit disk. For $`0\le j\lt m`$, the row $`(M^j)_{i,\cdot}`$ expresses $`\lambda^j`$ as a convex combination of these coordinates. Thus some coordinate has projection at least $`(1-\delta)^j`$ on direction $`e^{ij\theta}`$. Its squared distance to that direction is at most
```math
 2(1-(1-\delta)^j)\le 2j\delta\le 1/(4m^2).
```
Distinct directions are at least $`2\sin(\pi/m)\ge4/m`$ apart by concavity of sine. The $m$ required coordinates are distinct. This proves the matching lower bound even after arbitrarily strong replacement short of $`\tau=1`$. The example uses the same channel at all sites. It does not exclude smaller generators with variable transitions on individual horizons.

## Relation to earlier results

[Monràs and Winter, v1, Theorem 6](https://arxiv.org/pdf/1412.3634v1#page=5) give the positive realization criterion via an invariant polyhedral cone. In the parallel stochastic module formulation see [Boyle and Petersen, Theorem 4.38, p. 38](https://petersen.web.unc.edu/wp-content/uploads/sites/17054/2018/04/06Jan2010.pdf#page=38), which identifies Heller's 1965 Theorem 1 and its correction. This proof explicitly constructs an invariant polytope after observation and blocking. A finite-dimensional linear representation of the clean process need not itself be positive. The converse of (1) is elementary linear algebra.

[Fannes, Nachtergaele and Werner, Entropy estimates for finitely correlated states, pp. 261–262](https://www.numdam.org/article/AIHPA_1992__57_3_259_0.pdf#page=4) discuss periodic decomposition and clustering for completely positive finitely correlated states. The tail proof above works with the rank of probability tables alone, without a physical realization. We do not claim novelty for periodic decomposition. Here it supplies uniform entrance into the interior of the predictive hull in (3). Strictly positive observation then supplies the invariant polytope in (4)–(5). The earlier [finite-gap result](j20-rank-output-noise.md) uses an exact reset after skipping a bounded gap and does not need a source-specific mixing time.

[Fanizza, Lumbreras and Winter, v2, Theorem 6 and equations (61)–(62)](https://arxiv.org/pdf/2209.11225v2#page=6) bound classical dimension over angles by spectral restrictions on one symbol map in a model with internal depolarization. Our example uses the **sum** of the maps, unchanged by output replacement, and a visible binary correlation to give the exact minimum for every even size. The spectral method is established. The example rules out a rank-only state bound in (1).

At $`\tau=1`$ complete replacement makes every law iid, losing the converse. At $`\tau=0`$ the positive-channel hypothesis cannot simply be dropped. For instance [the rotating polygon test](j20-supervisor-polygons.md) excludes bounded classical state count for a stationary rank-three process. In contrast, for a fixed positive rate (1) gives equality on every word of the noisy process. It does not bound TV to the original process uniformly in length.

**Exposure and scope.** I had the earlier conditional hull argument, the suggestion to condition on tail components and the classical cone criterion before testing. The order bounds, phase blocking and spectral test were checkpointed during the investigation. Searches under finitary and sofic measures, stochastic modules, noisy realizations and observable operator models located the comparisons above. I did not find a direct prior theorem giving (1). Priority remains open.

**Reproduction.** Run `python3.13 -B metrics/information-dec20b/j20-rank-stationary-noise.py` with NumPy. [The checks](j20-rank-stationary-noise.py) give 762 exact word comparisons for a stationary mixture of two constant sequences and a two-cycle, with four tail atoms. The example needs the phase split to recover mixing. Four two-state chains first enter the symmetric half ball after 1, 6, 45 and 178 steps. For (6) the exact four-state check uses 27 lag values up to replacement probability $`1-2^{-768}`$, with a nonzero determinant even there. Another 4876 floating-point lag controls use all even sizes from four to 48. These checks test the arithmetic and representative cases.

[Lean](j20-rank-stationary-noise.lean) verifies the limiting determinant contradiction assuming convergence and singularity, the normalized bounds (4) against dual functionals, and the eigenvector distance and disjointness inequalities. With Lean 4.19.0, repository Mathlib and `--trust=0 -DwarningAsError=true` the four printed declarations use standard axioms. The conditional expectation and mixing arguments, polytope construction, state accounting and correlation transfer are hand proofs. Independent verification remains open.
