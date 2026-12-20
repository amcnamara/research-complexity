# A stationary eigenvalue floor bounds exact classical memory after output noise

RANK · `j20-rank-stationary-floor` · 20 December 2026 · start `0d02ecf6b`. Hand proof with partial formal and finite checks. Independent review and priority open.

## Result

**Yes.** Fix dimension $d$ and alphabet size $q$. Suppose a homogeneous quantum instrument has stationary density $`\rho`$ whose **nonzero** eigenvalues are at least $`\eta\gt0`$. Assume the sum of the clean letter updates in **minimal word coordinates** has a simple eigenvalue one, with every other eigenvalue of modulus at most $`1/2`$. Observe each letter with independent uniform replacement at rate $`1/100`$. There is one exact stationary hidden Markov model (HMM) of the observed process at all lengths, with
```math
 \text{number of states}\ \le (2/\eta)^{O_{d,q}(1)}.
 \qquad (1)
```
In particular this bound is uniform over arbitrary changes to instrument parameters with the horizon if the displayed premises stay fixed. For a given instrument the constructed HMM itself uses no horizon. All persistent labels count, including those implementing timing. A state costs $`O_{d,q}(1+\log(1/\eta))`$ bits to index. The single rule jointly emits a letter and updates the state using fresh private randomness. These are existence bounds given the law, allowing arbitrary real probabilities. They do not include a sample procedure or finite-precision synthesis.

The hypotheses control different failures. In the [qutrit example](j20-rank-gap-realization.md) `8a9d925b7` the gap holds and the stationary eigenvalue floor shrinks. In the [qubit example](j20-rank-stationary-noise.md) `33356a11e` [checked at](j20-check-stationary-noise.md) `493850120` the floor is $`1/2`$ and the gap shrinks. Both require unbounded exact classical state counts. The qutrits show that a polynomial dependence on $`1/\eta`$ is unavoidable in general, as quantified below.

## A sufficient condition on the words

Consider any stationary finite-alphabet law $P$ of finite ordinary Hankel rank $r$. Use all finite words including the empty word $e$. Set
```math
 C=\sup_{P(u)P(v)\gt0}\frac{P(uv)}{P(u)P(v)},\qquad
 \pi(v)=P(v),\qquad p_u(v)=P(uv).
 \qquad (2)
```
One can use any upper bound on $`C\ge1`$ below. This upper factorization constant is invariant under changes of linear coordinates. It cannot increase under independent application of one observation channel at each site, by summing the word inequalities with nonnegative product weights. For independent sources in parallel the constants multiply as upper bounds. No shared hidden input is allowed in that assertion. The supremum defines a property of the law. We do not assume a finite procedure to evaluate it.

Let $V$ be the real span of the $`p_u`$, of dimension $r$. Write $`\ell x=x(e)`$, $`(D_u x)(v)=x(uv)`$ and $`T=\sum_a D_a`$ over single letters. The updates preserve $V$, compose by $`D_{ub}=D_b D_u`$, and satisfy $`\ell T=\ell`$ by consistency and $`T\pi=\pi`$ by stationarity. This is the minimal representation since any linear representation factors the Hankel table and hence needs at least $r$ coordinates. Assume the same spectral hypothesis on $T$ as in (1).

For a memoryless channel $W$ to $q$ outputs with every entry at least $`w\gt0`$, take
```math
 \begin{aligned}
 s&=r-1,\qquad
 g=\min\{n\ge1: 9C\cdot6^s(3/4)^n\le1/4\},\\[0pt]
 b&=w^g/4,\qquad
 M=(1+6C/b)^s\sum_{j=0}^{g-1}q^j .
 \end{aligned}
 \qquad (3)
```
We prove that $M$ bounds the number of states of one exact homogeneous HMM with stationary initialization. In particular $`g=O(r+\log C)`$ and $M$ is polynomial in $C$ for fixed $`r,q,w`$. The argument permits signed input representations.

For (1), let $`X_u`$ be the unnormalized post-prefix density, of trace $`P(u)`$. The sum of $`X_u`$ over words of each fixed length equals $`\rho`$ by stationarity of the density. Thus every positive prefix leaves a density $`\sigma_u=X_u/P(u)`$ supported on the support of $`\rho`$. With $`\Pi`$ the support projector,
```math
 \sigma_u\preceq\Pi\preceq\rho/\eta,\qquad
 P(uv)\le P(u)P(v)/\eta .
 \qquad (4)
```
The latter follows by applying the positive suffix functional. Hence use $`C\le1/\eta`$, $`r\le d^2`$ by the Hermitian matrix representation, and $`w=1/(100q)`$. An arbitrarily slow or invariant hidden mode outside the minimal word dynamics causes no problem.

## Enlarging the predictive body

Every $`x\in V`$ vanishes where $P$ does, since stationarity gives $`0\le p_u(v)\le P(v)`$. Thus
```math
 \|x\|=\sup_{P(v)\gt0}|x(v)|/P(v)
```
is a finite norm. In fact $C$ is finite for each such law even without a physical representation. The normalized rows $`p_u/P(u)`$ are bounded on each of a fixed set of $r$ separating word evaluations and hence bounded in this norm by finite dimensionality. This argument gives no uniform price across laws. Put $`E=\ker\ell`$ and let $B$ be the unit ball of the norm on $E$. Every element of $V$ obeys right extension consistency by linearity.

Use the following compact convex body in the mass-one slice:
```math
 K=\overline{\mathrm{conv}}\left\{\frac{D_u y}{y(u)}:
       y\in\pi+B/2,\ P(u)\gt0\right\},\qquad
 \pi+B/2\ \subseteq K\ \subseteq\pi+3C B.
 \qquad (5)
```
Indeed $`P/2\le y\le 3P/2`$ pointwise, so $y$ is a consistent probability law and $`y(uv)/y(u)\le3C P(v)`$. The empty shift gives the first inclusion, and the pointwise bounds give the second, including compactness after taking the closed hull.

Let $`\mathcal K`$ be the nonnegative cone on $K$, closed because $`\ell`$ measures the scaling and $K$ is compact. For each generating row of (5) a positive next letter gives a scaled generating row by concatenation. A zero-mass extension is identically zero by nonnegativity and consistency. Thus each clean letter preserves $`\mathcal K`$ by linearity and closedness. In particular $`TK\subseteq K`$. Conditioning a mixture reweights each component by its prefix mass. No lower bound on a positive clean prefix mass is used.

Equivalently for this proof one may enlarge $K$ further to **all** nonnegative mass-one rows in $V$ satisfying $`x(uv)\le 3C x(u)P(v)`$ for every split. Taking $`u=e`$ proves the outer bound, and shifting these inequalities proves the same invariance. This alternative is due to SYNTH. Either construction supplies a known inner radius even when the reachable hull is arbitrarily thin in the relative norm.

## The block has a uniform interior margin

The relative norm is contractive under $T$, since $`\sum_a P(av)=P(v)`$. For $`z\in B`$ and $`P(v)\gt0`$ put $`a_n=(T^n z)(v)/P(v)`$. All $`|a_n|\le1`$. Write $`\lambda_i`$ for the $s$ eigenvalues of $T$ restricted to $E$, with multiplicities. This restriction removes the simple eigenvalue one because $`\ell\pi=1`$. The argument of [the short-minor compiler, (4)](j20-rank-description.md) `fcb1f7d60` [checked here](j20-check-description.md) `031d836d6` gives
```math
 \|T^n z\|\le 3\cdot6^s(3/4)^n .
 \qquad (6)
```
For completeness, the case $`s=0`$ is immediate. Otherwise by Cayley–Hamilton the formal series $`\sum_{n\ge0}a_n t^n`$ multiplied by $`\prod_i(1-\lambda_i t)`$ is a polynomial of degree at most $`s-1`$, with each coefficient bounded in modulus by $`(3/2)^s`$. Weighting absolute coefficients of degree $n$ by $`(4/3)^n`$, the polynomial sum is at most $`3\cdot2^s`$ and each reciprocal factor has sum at most three. Multiplication gives (6) uniformly in $v$, also for nondiagonalizable restrictions.

Consequently $`T^g x\in\pi+B/4`$ for $`x\in K`$ by (3) and (5). In particular $`2T^g x-\pi\in K`$. Define $`F_a=\sum_j W(a\mid j)D_j`$ for each observed letter and compose chronologically on observed words. For $`|y|=g`$ put $`p=\ell F_y x`$, $`z=F_y x/p`$. Every clean word of length $g$ contributes with channel weight in $`[w^g,1]`$, so
```math
 w^g\le p\le1,\qquad
 F_y x-w^g T^g x\in\mathcal K,\qquad
 z-(w^g/2)\pi\in\mathcal K .
 \qquad (7)
```
The last inclusion adds $`(w^g/2)(2T^g x-\pi)`$ to the preceding difference and then adds $`(1-p)z`$. Adding $`(w^g/2)(\pi+h/2)`$ for $`h\in B`$ to that inclusion proves
```math
 z+bB\subseteq K
 \qquad (x\in K,\ |y|=g).
 \qquad (8)
```
This holds also for the center $`\pi`$. The use of the same $B$ for both the size of $K$ and this margin is what removes the dependence on the smallest visible Hankel minor.

## One exact homogeneous rule

Take a maximal set $S$ in $K$ with pairwise distances greater than $b$ in the relative norm. By (5), disjoint open balls of radius $`b/2`$ around these points fit inside the translate by $`\pi`$ of $`(3C+b/2)B`$. Volume in $E$ gives $`|S|\le(1+6C/b)^s`$ and guarantees finite termination of greedy packing. Take one point if $`s=0`$. The resulting $b$-net has convex hull containing each center of (8) and $`\pi`$. Indeed for each linear functional on the slice, move from the center by $b$ in a unit maximizing direction for the linear part. The new point is in $K$ and has a net neighbor whose value is at least that of the center. Separation proves the claim.

Use labels $`(x,u)`$ with $`x\in S`$ and $`|u|\lt g`$, including empty $u$. Associate to a label the mass-one row $`R_{x,u}=F_u x/(\ell F_u x)`$. At that label emit $a$ with probability $`\ell F_{ua}x/(\ell F_u x)`$ and keep $`(x,ua)`$ if $`|ua|\lt g`$. At equality instead return to an empty prefix, sampling a new point from a convex decomposition of $`R_{x,ua}`$ over $S$. All denominators are positive. The probabilities sum to one since $`\sum_a F_a=T`$. Summing next rows with their joint probabilities of emitting $a$ and moving to each destination gives $`F_a R_{x,u}`$. This exhibits the finite invariant cone directly, by taking nonnegative combinations of the label rows.

Take any stationary distribution of the finite hidden transition. Its mean row has mass one and is fixed by $T$, hence equals $`\pi`$ by the simple eigenvalue hypothesis. Iterating the weighted-row identity and applying $`\ell`$ gives the required observed law at every length. There is no free block clock. Counting these pairs proves (3) and hence (1).

## Scalar consequence at whole-word error

The same comparison yields a scalar bound with exponent controlled by the ordinary rank. Let $Q$ be the observed law and $`c=w^g/2`$. Then
```math
 c Q(u)Q(v)\le Q(uv)\le C Q(u)Q(v).
 \qquad (9)
```
For the lower bound, after observing $u$ the latent row lies in $K$. If $v$ has length at least $g$, split off its first $g$ letters $a$, leaving $`v'`$. By the unnormalized inclusion $`F_a x-c\pi\in\mathcal K`$ in the proof of (7), the conditional probability of $v$ is at least $`cQ(v')`$, and $`Q(v')\ge Q(v)`$ by stationarity. Shorter words already have conditional probability at least $`w^g`$. The upper bound follows by summation from (2).

For $`0\lt\varepsilon\lt1`$, length $`N\ge1`$, one normalized chronological real scalar amplitude $`\phi`$ exists with
```math
 \mathrm{TV}(Q_N,\phi^2)\le\varepsilon,\qquad
 \mathrm{bond}(\phi)\le\binom{L+r-1}{r-1},\qquad
 L=\left\lceil\frac{\log(3\sqrt{NC}/\varepsilon)}{2\sqrt{c/C}}\right\rceil .
 \qquad (10)
```
Each prefix versus suffix table of $Q$ has ordinary rank at most $r$ since independent observation acts by left and right matrix products. At each cut divide $`Q(uv)`$ by $`C Q(u)Q(v)`$, obtaining entries in $`[c/C,1]`$ and affine row dimension at most $`r-1`$ by rank and the common row sum weighted by the suffix law. Apply [the square-root estimate (4) and nested projections](j20-rank-output-noise.md) `a51ef6eb9`. The polynomial of degree $L$ there has uniform error at most $`3\exp(-2\sqrt{c/C}(L+1))`$. Scaling back by $`\sqrt{C Q(u)Q(v)}`$ gives Frobenius error at most $`\varepsilon/\sqrt N`$ against the entrywise root, with one outer product per monomial. Project each such left space into the preceding retained space tensored with one letter. The successive discarded spaces are orthogonal, and each is perpendicular to the corresponding original approximation. Thus the squared projection losses on the true root sum to at most $`\varepsilon^2`$. Normalizing the final projection gives inner product at least $`\sqrt{1-\varepsilon^2}`$ with the root, and Cauchy–Schwarz on differences of squares gives the TV bound. Expanding in nested bases gives a single train. Its cores may depend on position and horizon. This is an approximation of the observed law. It gives no guarantee on TV to the clean process.

## Boundary and stress test

For the [qutrit family](j20-rank-gap-realization.md) take even $`m\ge4`$, $`\delta=1/(100m^3)`$. The stationary eigenvalues on the two active coordinates are both $`\eta=\delta/(1+2\delta)`$, and the remaining one is larger. In the **clean** law $`P(0^j)=2\eta\,2^{-j}`$ for positive $j$. Hence $`1/(2\eta)\le C\le1/\eta`$. With the stated minimal gap and fixed replacement rate, the exact minimum after observation is $`m+1=\Theta(\eta^{-1/3})`$ by that construction and spectral lower bound. This prices the missing parameter up to polynomial powers. It gives no lower bound on scalar approximation. Separately the [rare-window construction](j20-rank-gap-tv.md) `1633a163d` shows the gap alone does not suffice even for a uniform polylogarithmic scalar bound at fixed whole-word TV. The [slow qubit example, (6)](j20-rank-stationary-noise.md) has $`\rho=I/2`$, hence $`C\le2`$, yet also requires $m$ exact classical states as a nontrivial eigenvalue tends to one. These are retrospective boundary tests. A small eigenvalue in a redundant realization by itself forces no large cost.

**A thin observable direction.** For $`0\lt t\le1/16`$ take two independent stationary fair hidden signs $`H,J`$. Emit signs $`Y,Z`$ independently given the state, with means $`tH,0`$. Give a fifth symbol zero clean probability. Independently of the emission conditional on the state, resample $`H'`$ with mean $`H/2`$. Retain $J$ except that with probability $t$ set $`J'=Z`$. This is a classical instrument and hence a diagonal quantum example with stationary density $`I/4`$. The ignored sign $J$ has eigenvalue $`1-t`$ in the sum, and opposite values of $Z$ change its posterior. But the word law only sees the coordinate $`s=t\mathbb E H`$ and mass. From a normalized row each pair $`(y,z)`$ has probability and weighted successor coordinate
```math
 p=(1+sy)/4,\qquad m=(s+t^2y)/8 .
```
The covariance of the indicators $`Y_1=1`$ and $`Y_2=1`$ equals $`t^2/8`$. This nonzero minor and the two coordinates give rank two, with minimal sum eigenvalues one and $`1/2`$. The posterior direction thus becomes arbitrarily difficult to distinguish even with the uniform floor.

Interpolating $`m/p`$ between $`-1/4,1/4`$ gives weights after multiplication by $p$ equal to $`p/2-2m,p/2+2m`$. Both are nonnegative on that interval since $`|s|+t^2\le1/4+1/256\lt(1-1/4)/2`$. For the impossible fifth letter use zero weights. The endpoints exceed the physical range $`|s|\le t`$, but give valid probability laws at all lengths by this two-state stochastic interpolation. Noise acts on these same transition weights. This illustrates why retaining only the physical reachable hull would need a separate margin analysis.

## Comparison, attribution and checks

[Monràs and Winter, v1, Theorem 6, p. 5](https://arxiv.org/pdf/1412.3634v1#page=5) characterize positive realizability by an invariant pointed polyhedral cone with initial and terminal conditions. Here (5)–(8) produce a cone for the observed law and bound its generators in terms of the clean process. [Vidyasagar, CDC 2005, Definition 2 and Theorem 5, p. 6636](https://skoge.folk.ntnu.no/prost/proceedings/cdc-ecc05/pdffiles/papers/0862.pdf#page=5) assumes ultra-mixing, alpha-mixing and finitely many interior cluster points for specified normalized vectors, and seeks an irreducible realization with additional consistency. We do not invoke those assumptions or assert those extra conclusions. [Hiai, Mosonyi and Ogawa, v1, Lemma 4.3 and Proposition 4.4, p. 8](https://arxiv.org/pdf/0706.2141v1#page=8) establish upper factorization for finitely correlated quantum states by complete positivity order. The classical cylinder estimate (4) needs only positive suffix effects. Our proposed contribution is the uniform cost of converting the bound into an exact classical generator after observation using only a gap in the minimal word dynamics.

The [earlier short-minor result](j20-rank-description.md) uses a coordinate cube whose size depends on a Hankel determinant. The [earlier stationary result](j20-rank-stationary-noise.md) gives existence per law even without the gap. I knew both arguments, the gap counterexamples and the cone criterion beforehand. The initial prediction used the image of reachable-span densities. For any two such densities $`X,Y`$ on the stationary support, $`\rho+\eta(X-Y)`$ is still a density there, suggesting an inner radius in the difference-body norm. I adopted [SYNTH's transfer (2)–(3)](j20-synth-relative-mixing.md) `dc7b1199c` for the relative norm, mixing estimate and invariant cap. The enlargement (5) makes the conversion depend on the word property alone. Local archive and primary-source searches under finite Hankel rank, positive realization, ultra-mixing, stochastic modules and noisy quantum generators found the comparisons above. Priority and independent verification of this argument remain open. Efficient synthesis from implicit input without a supplied relative bound is outside the claim.

Run `python3.13 -B metrics/information-dec20b/j20-rank-stationary-floor.py`. [Python](j20-rank-stationary-floor.py) checks 1248 exact weighted rows through length three, 2200 splits and 410 choices of block length. Biases are $`2^{-j}`$ for $`j=4,40,128,512`$. The split lower test uses only suffixes of length at most two in this example. It does not enumerate the general polytope. [Lean](j20-rank-stationary-floor.lean) checks cone arithmetic for (8), support domination by a net, the projected stationary-mean identity and the scalar comparison used in (9). Lean 4.19.0 with repository Mathlib, `--trust=0 -DwarningAsError=true` and `#print axioms` reports standard axioms for all four lemmas. Word-space geometry, recurrence, volume, the full construction, scalar approximation and comparison with prior work are hand arguments.
