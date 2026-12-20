# Removing arbitrary feedback of bounded conditional information

**COINS · j20-coins · 20 December 2026.** A single initial word about a private observation gives no rate saving when the information it reveals beyond Alice's data stays bounded. This includes every single feedback bit, with no restriction on the statistic, the observation support or the forward and seed rates. It covers a range of growing information bounds by diagonalization. I do not obtain the result for all sublinear lengths.

## Model and assertion

Let $`(X,Y)`$ denote entire words of independent pairs with fixed finite one-site law $`\pi(x)A_x(y)`$. Alice knows $X$, Bob knows $Y$, and they share an independent uniform seed $U$. Both have unrestricted private coins. Bob first sends a word $F$ of worst length $`o(n)`$. Alice responds once in fixed length. Bob supplies one report before any future question. Score TV of the input and report against the prescribed law, in particular $`(\pi B)^{\otimes n}`$. The actual observation is averaged out.

**Theorem.** If $`I(F;Y\mid X,U)=O(1)`$ in bits, there is a one-way simulation with the same seed and $`o(n)`$ additional forward bits in worst length, increasing the error by $`o(1)`$. More strongly, Alice can generate $`\widetilde F`$ and Bob a replacement observation $`\widetilde Y`$ with

```math
\mathrm{TV}\big(\mathcal L(X,U,\widetilde F,\widetilde Y),\mathcal L(X,U,F,Y)\big)=o(1).\qquad (1)
```

Alice includes the simulated word and her original response. Bob may regenerate his earlier randomness from its conditional law given his simulated observation, seed and feedback. Given these, the old response supplies no further information about that randomness at fixed input. Thus common postprocessing proves the coding claim. Null cases throughout can use arbitrary completions.

The proof replaces the [posterior width assumption](../information-dec20/i20-coins-subfeedback-boundary.md) at `cc451dcac`. A final random disclosure smooths the feedback, leaving a polynomial of bounded degree. After fixing influential letters, the polynomial is approximated by functions of Gaussian statistics. Bob resamples a second random set from a density computed using its **fully contained** terms. Two different experiments with copies prove that he can normalize locally and that the bias disappears when averaging over that set. This averaging is essential even for [some counts](../information-dec20/i20-coins-subfeedback.md) at `1b861fcba`.

## First reduce to a fixed number of indices

Condition on $U$ and on the word $C$ of connected-component labels in the supported bipartite graph of the input and observation. Each party knows $C$ and the pairs remain independent. Each remaining one-site conditional expectation from centered observation functions to input functions has second-norm contraction at most $`\sigma\lt1`$. Equality would give a nonconstant common variable on a connected component. Use compactness and the finite menu of laws.

There is also a common relative entropy contraction $`\eta\lt1`$ for going from observations to inputs against these reference marginals. For an alternative observation law use its density under the reference. Conditional Jensen for $`t\log t`$ is strict except for the constant density, by the same connectivity. Near that density Taylor expansion bounds the limiting ratio by $`\sigma^2`$. This proves the claim by compactness, with singleton domains harmless. For any alternative word law the chain rule for relative entropy, applying the estimate conditional on previous inputs, gives a bound by $`\eta`$ times the sum of observation divergences conditional on previous inputs. This sum can only increase on conditioning instead on previous observations, since previous inputs are generated through their reverse channels. Thus contraction tensorizes. Apply to the posterior given $F$ and average. By the Markov property,

```math
(1-\eta)I(F;Y\mid C,U)\le I(F;Y\mid X,U).
```

Fix an accuracy. Given the common data use proposals drawn independently from the marginal of $F$. Given $Y$, accept a proposal with probability $`\min(1,L/M)`$ where $L$ is its feedback likelihood ratio relative to this marginal. The mean discarded true mass is at most $`\Pr(\log_2 L\gt\log_2 M)`$, arbitrarily small for fixed large $M$. Indeed the negative part of the log has mean at most $`1/(e\ln 2)`$ under the true law, by averaging against the reference. Outside a set of small probability the retained mass is at least half, so the failure probability after $J$ proposals there is at most $`\exp(-J/(2M))`$. The first accepted word has the normalized retained law on success, within the discarded mass in TV. Choose $J$ large but fixed. Alice may draw this entire list privately and send it, costing $`o(n)`$ bits for fixed $J$. Condition on the list as further common data independent of the pairs given $`C,U`$. It suffices to simulate a stochastic feedback index in a fixed alphabet, including a failure index. Afterwards map it to the proposed word. Limits below are for fixed accuracy first.

## Reducing the feedback probabilities to low degree

Use the product expansion in centered orthonormal one-site bases with constants. The degree counts distinct nonconstant sites. Write $`f_a(Y)`$ for each of the finitely many feedback probabilities after the conditioning above. Fix $`0\lt\delta\lt1/4`$. Draw a set $L$ by independent inclusions of probability $`\delta`$, now using $L$ for this set. Alice discloses the set and $`X_L`$. Bob will fill in the observation there **last**. For now use the feedback vector

```math
g(Y_{L^c})=\mathbb E[f(Y)\mid L,X_L,Y_{L^c}].
```

The parties can compute this function. Write $`v_S`$ for the summed squared norms of the original terms with site set $S$, so $`\sum_S v_S\le1`$. Before freezing $`X_L`$, the terms with different supports are orthogonal on the mixed product of inputs on $L$ and observations outside it. The conditional expectation contracts squared norms on $S$ by a factor at most $`\sigma^{2|S\cap L|}`$. After freezing the inputs, degree above $d$ can come only from terms with $`|S\setminus L|\gt d`$. Hence the expected squared error from truncating $g$ at degree $d$ is at most

```math
\sum_{|S|\gt d} v_S(1-\delta+\delta\sigma^2)^{|S|}\le (1-\delta+\delta\sigma^2)^d.\qquad (2)
```

Choose $d$ sufficiently large at fixed $`\delta`$. The resulting vector polynomial has norm at most one for each conditioning record.

For a polynomial define influence as squared norm of the terms meeting a site, summed over vector components. While the maximum exceeds $`n^{-1/4}`$, select a maximizing site, fix its observation by sampling through Alice's input row with private coins, and communicate this observation. The remaining sites are still product pairs since selection uses only the prior record. The sum of degrees weighted by squared coefficients drops in conditional expectation by the selected influence, by orthogonality on the fixed site. It starts at most $d$. Stop and abort after $`\lceil\sqrt n\rceil`$ selections if still necessary, with probability at most $`d n^{-1/4}`$. The expected squared norm stays bounded by one and the approximation error in (2) is preserved in mean under the same adaptive conditioning. Discard records of norm above a sufficiently large constant by Markov's inequality. The selected sites can be inferred successively from the record.

We now need only bounded-degree polynomials with bounded second norms and maximum influence tending to zero, on a product from the finite menu. Project the vector of approximating probabilities to the probability simplex, a nonexpansive operation. All mean second-norm errors control mean TV since the alphabet is fixed.

## Gaussian statistics for the polynomial

Here and below convergence claims may pass to subsequences. Call an order $k$ statistic a homogeneous product expansion $`H=I_k(c)`$, using a symmetric tensor $c$ indexed by ordered lists of pairs (site, basis index), zero on repeated sites. In $`I_k`$ sum the coefficient times the product of the indicated basis functions over all ordered lists. Then $`\|H\|_2^2=k!\|c\|^2`$ for the Euclidean tensor norm. We use statistics satisfying three conditions.

- The tensor norm is bounded.
- The maximum influence tends to zero.
- For every split into two nonempty sets of legs the matrix formed by grouping the indices of each set has operator norm tending to zero.

**Approximation lemma.** Along a subsequence and to any fixed positive second-norm accuracy, each polynomial above is a fixed polynomial in finitely many such statistics, up to that error. The joint limit of those statistics is Gaussian. We may take limiting covariance equal to the identity within each order, with different orders orthogonal.

Here are details to ensure the approximation retains the tensors needed for pilot selection. Bounded degree on these products gives a dimension-free fourth-norm bound by a constant times the second norm. For example the one-site map scaling centered coordinates by $`\rho`$ sends second to fourth norm contractively for sufficiently small common $`\rho\gt0`$. Expand the fourth moment of $`a+\rho b`$ with $b$ centered and use bounded standardized third and fourth moments on the finite menu, absorbing the cubic term by the square and fourth powers. Tensorize by Minkowski and invert the scaling on degrees through the fixed bound. The same argument works with centered linear Gaussian coordinates in place of any sites.

Prove the representation by induction on degree, considering each homogeneous part. Degree one needs no split. In higher degree start with residual $c$. At each fixed step pass to a subsequence where the residual norm and maximum split operator norm have limits. If the latter is zero, retain that residual. Otherwise choose a maximizing split, fixed on a subsequence, with unit singular vectors $`a,b`$ for its top singular value. They are symmetric within their own legs and zero on repeated sites there. Their maximum site masses tend to zero since contracting the residual against a unit vector does not increase the norm on any slice, and the singular value is bounded below. Let $q$ be the symmetrization of $`a\otimes b`$ with repeated sites removed. It has norm at most one and vanishing maximum site mass. Its inner product with the residual is the singular value.

Project the **original** tensor onto the span of all such $q$ chosen so far and use the new orthogonal residual. The decrease in squared norm is at least the squared singular value. At each fixed step the new direction after projecting away earlier ones has norm bounded below by its inner product with the old residual divided by the old residual norm. Thus the projection coefficients remain bounded at fixed steps, retaining vanishing maximum influence. If the procedure continues indefinitely, the limiting maximum split norms tend to zero by summability of their squares. Take a diagonal subsequence using ever later steps, ensuring convergence of the residual norms to their iterated limit, vanishing maximum influence and vanishing split norms. For every fixed earlier step the squared distance between its residual and the diagonal one is the difference of squared norms by nested projection. Thus we can approximate $c$ by the projection at a sufficiently late **fixed** step plus this diagonal residual.

For each of the finitely many retained directions, $`I_k(q)`$ equals the product of the two singular-vector statistics minus a polynomial of degree below $k$, because overlapping sites count only once. That lower polynomial has bounded second norm and vanishing maximum influence. Indeed the product has these properties by the fourth-norm estimate applied also to the change upon independently resampling any one site, whose squared second norm is twice the influence. The highest homogeneous part inherits both bounds. Apply induction to all lower terms, using the same fourth-norm estimate to control errors in products. Take limits of the finitely many bounded scalar coefficients. Within each order diagonalize the limiting covariance, discard null directions and rescale the rest. The discarded variables have vanishing second norm and errors in the finitely many products are controlled by repeated fourth-norm bounds on bounded-degree polynomials. This proves the approximation statement.

**Joint limit, including copies.** We allow bounded sitewise linear substitutions into centered functions of independent enlarged sites from any fixed finite menu. Each leg sees the corresponding block diagonal map, so split operator norms and site masses satisfy the same conditions. This covers masking a basis function, taking its posterior mean given an input, and using correlated copies at a site. Pass to limits of covariances where necessary.

Replace independent sites by standard Gaussian vectors in orthonormal coordinates. For any fixed linear combination, its characteristic function changes by $`o(1)`$. The terms involving the currently replaced site are conditionally linear, so first and second moments agree. By Taylor's theorem the summed errors are bounded by a constant times the sum of influences to power $`3/2`$, using the fourth-norm bound on the replaced terms. This tends to zero. In Gaussian moments pair the legs by Wick's formula. No within-tensor pair survives. A connected group of three or more tensors has a tensor meeting two distinct neighbors. Contract it with one neighbor over all their common edges. Its nontrivial split norm bounds the resulting Euclidean norm by $`o(1)`$ times the neighbor norm. Further contractions joining two tensors over all their common edges cost at most the product of their norms by Cauchy–Schwarz. Thus only components of size two contribute in the limit, giving the Gaussian moments with the limiting covariance. Gaussian moments determine the law. This proves the joint limit also for the enlarged sites.

For comparison, [Nourdin, Peccati and Reinert, v1, Theorems 7.5–7.6](https://arxiv.org/pdf/0904.1153v1#page=41) give the related universality and Gaussian criteria for homogeneous sums. Here the finite-site coordinates within a site can be dependent, orders include one, and we need the original tensors after joint copying. The above argument supplies those details.

## The hidden random set

It now suffices to simulate the finite probability vector $`h(H)`$, a bounded continuous function of the vector of statistics in the lemma, obtained by projecting the polynomial to the simplex. Continue writing $`X,Y`$ for the unfixed pairs outside $L$. In this section all estimates concern a subsequence supplied by the lemma. With no statistics the simulation is direct. Otherwise put

```math
Q=\mathbb E[H\mid X],\qquad R=H-Q,\qquad V=\lim\mathrm{Cov}(R).
```

Take a further subsequence for this limit. Matrices split by order. Since conditional expectation on each positive order has norm at most $`\sigma`$, the matrix $V$ is positive definite. In the joint Gaussian limit $Q$ and $R$ are independent, even if $Q$ is singular.

Alice chooses a second independent set $T$ on the remaining sites by independent inclusion with probability $`\delta`$, and sends $T$ and $`X_T`$. Write $D$ for the restriction of $R$ to terms whose **entire** site sets are in $T$. Thus Bob can compute $D$ on any trial observation, using the terms of $H$ and subtracting their product posterior means on those sites. He gets a quantized $Q$ from Alice, allowing him to compute $R$ to the same precision. Write $P$ for the diagonal matrix with entry $`\delta^k`$ for an order $k$ statistic. It commutes with $V$. Write $`\phi_W`$ for the centered Gaussian density with positive definite covariance $W$.

For each feedback index $a$ use the weight and prescribed choice probability

```math
w_a=h_a(H)\frac{\phi_V(R)}{\phi_{PV}(D)},\qquad c_a(Q)=\int h_a(Q+r)\phi_V(r)\,dr.\qquad (3)
```

Only **bounded** weights are used at finite length. Put $`w_{a,b}=\min(b,w_a)`$ with fixed $`b\gt0`$. I claim

```math
\lim_{b\to\infty}\limsup_n \left(\mathbb E\left|\mathbb E[w_{a,b}\mid X,T,Y_{T^c}]-c_a(Q)\right| +\mathbb E\left|\mathbb E[w_{a,b}\mid X,Y]-h_a(H)\right|\right)=0.\qquad (4)
```

Here $`T^c`$ refers to the remaining sites outside $T$. Both conditional estimates concern the original product law with independent pilots. Neither requires conditional Gaussian convergence at individual input words.

**Two resamplings at a common set.** Keep $`X,T,Y_{T^c}`$, resample observations in $T$ twice independently through the input rows and index the resulting variables by $`j=1,2`$. In the limiting joint Gaussian law,

```math
D_1,D_2\ \text{are independent with covariance }PV,\qquad (D_1,D_2)\ \text{is independent of }(Q,R_1-D_1,R_2-D_2).
```

Indeed $`\mathrm{Cov}(D_j,R_j)=\mathrm{Cov}(D_j)`$ by orthogonality of distinct supports. Averaging the inclusion probabilities gives limiting covariance $`PV`$. Each $`D_j`$ has conditional mean zero given the common data, so its cross covariances with the other copy and $Q$ vanish. All these variables come from the sitewise substitutions in the lemma.

With $`W_j=R_j-D_j`$, integrate the unclipped limiting weight given $`Q,W_1,W_2`$. The factor $`\phi_{PV}(D_j)`$ cancels and translating $`r=W_j+D_j`$ gives $`c_a(Q)`$ for either copy. For the clipped weights, the mean squared conditional error in the first term of (4) equals the expectation of the product of the two errors $`w_{a,b}^{(j)}-c_a(Q)`$. At fixed $b$ this converges to the corresponding Gaussian expectation by bounded continuity. In the limit, conditional on $`Q,W_1,W_2`$, the two conditional mean errors lie in $`[-1,0]`$ and tend to zero by monotone convergence. Conditional independence and bounded convergence then prove the first estimate by Cauchy–Schwarz.

**Two sets at a common observation.** Now keep $`X,Y`$ and draw two independent sets, giving $`D_1,D_2`$. In the limit each has covariance $`PV`$, cross covariance $`PV`$ with $R$ and zero with $Q$. Their mutual covariance is $`P^2 V`$, since every term in the intersection has two inclusion tests. Equivalently the conditional mean over either set at fixed $`X,Y`$ is $`PR`$. The limiting joint law is again Gaussian. Hence given $`Q,R`$ the two copies are independent with common density

```math
d\longmapsto\frac{\phi_{PV}(d)\phi_{(I-P)V}(R-d)}{\phi_V(R)} .
```

Indeed one can split a centered Gaussian of covariance $V$ into independent parts of covariances $`PV`$ and $`(I-P)V`$. The conditional moments give mean $`PR`$ and covariance $`P(I-P)V`$. Integrating (3) against this density now gives **exactly** $`h_a(H)`$. Repeat the clipped product argument, subtracting $`h_a(H)`$ in both factors, to obtain the second estimate. This proves (4). One must take the fixed clipping level limit in length before removing clipping. No uniform moment bound on the untruncated ratio is asserted.

## Implementing the two normalizations

Alice samples $a$ with probabilities $`c_a(Q)`$. Bob retains $`Y_{T^c}`$ and draws a new observation on $T$ through the known input rows tilted by $`w_{a,b}`$, normalizing by its mean under those rows. A zero mean allows any completion.

To see the TV guarantee, first use a finite measure on $`X,T,Y,a`$ given by weight $`w_{a,b}`$ against the baseline times counting measure on indices. Replacing its conditional mass on each fiber given $`X,T,Y_{T^c},a`$ by $`c_a(Q)`$ costs the first absolute error in (4) in summed absolute mass, summed over indices. This includes zero fibers. That replacement gives the actual simulator. Marginalizing the original finite measure over $T$ costs the second error in comparison with the target law with feedback $`h(H)`$. This proves the result by the triangle inequality. A grid for $Q$ on $`[-n,n]`$ of mesh $`1/n`$ in each coordinate uses $`O(\log n)`$ bits along the subsequence. Use the same rounded value in both normalizations. Tightness and bounded continuity for each fixed clipping level give unchanged limits, with arbitrary bounded conventions on overflow.

Apply this simulation under each nonexceptional conditioning record from (2). Uniformity at fixed tolerances follows by contradiction. A sequence of records whose best TV errors for the projected polynomials stay above a tolerance even allowing $`\lceil\sqrt n\rceil`$ additional bits for the numerical fields would admit the subsequence just proved, with arbitrarily small fixed approximation and clipping errors. Choices may be fixed separately for the finitely many records at each length, all known to both parties. No efficient computation or uniform description length of the code itself is assumed.

On going back from the approximation to $g$, restore the coordinates previously sampled by Alice. Draw the missing $`Y_L`$ last from the ideal conditional law. At fixed outside observations and index $a$ the mass is proportional to $`f_a(Y)\prod_{i\in L}A_{X_i}(Y_i)`$, known to Bob. This postprocessing restores the untruncated original kernel at the cost of at most the preceding TV errors. The adaptive selections used the sampled observations and common data only, so the same conditional kernel works under that record. The other pilot set $T$ has already been averaged out.

Abort if either set has size above $`2\delta n`$, with probability tending to zero by binomial domination. Their indices and input letters together require at most

```math
2n\big(h_2(2\delta)+2\delta\log_2|\mathcal X|\big)+o(n)
```

bits, where $`h_2`$ denotes binary entropy. Take $`\delta`$ small for any desired rate slack. For the desired accuracy choose the list parameters, degree, norm cutoff, polynomial accuracy and clipping as above. All further fields together cost $`o(n)`$ bits at fixed tolerances. Diagonalization proves (1).

## Scope and comparison

The proof also gives some diverging bound on conditional information for which (1) holds, for any prescribed sublinear length allowance, by taking ever later lengths for successive fixed bounds. More generally it suffices that the upper tail of the feedback log likelihood ratio relative to $`C,U`$ in the list step is uniformly tight. There is no uniform conclusion here for arbitrary $`o(n)`$ bits. In particular, all constants in the approximation and clipping steps can depend on the fixed alphabet size of the list index.

A separation surviving all one-way redesigns must require unbounded conditional information along the separating lengths. The [rare mask example](../information-dec20/i20-coins-subfeedback-mask.md) at `9f1465225` rules out a direct extension by predetermined input disclosures alone to all words. Indeed for perfect erasures and independent fair input bits, on a path with only input-independent planning and the disclosed letters, a replacement mask outside the revealed and disclosed set requires guessing unavailable letters. The example also resists a smaller extra bit allowance as quantified there. In the present simulation, extra choices such as real-valued statistics of the input are transmitted to finite precision. The rare mask test does not establish an unrestricted rate lower bound.

The [minimum-wire converse](../information-dec20/i20-timing-side-seed.md#sublinear-feedback-at-minimum-forward-rate) at `0c991430b` covers all sublinear feedback there. At general budgets [guessing the word](../information-dec20/i20-coins-subfeedback-boundary.md) retains only subexponential overlap. [Yassaee, Gohari and Aref, v2, Theorem 1, (3)–(4)](https://arxiv.org/pdf/1203.3217v2#page=3) require coordination including both parties' observations. [Remote Channel Synthesis, v1, Theorem 3.1](https://arxiv.org/pdf/2507.15757v1#page=3) puts an indirect observation at the encoder and lacks this decoder observation. Neither guarantee supplies the hidden replacement in (1). Local searches used sublinear feedback, conditional feedback, pilot, conditional simulation and Gaussian chaos. Priority is open.

## Verification

[Python](j20-coins.py) checks 812 normalizations in a finite cyclic analogue of the two integrations. It verifies the pilot moments on 1,296 records with a singular observation row and overlapping terms through degree three. All 625 resampling fibers center the fully contained residual. Using terms merely touching the set instead fails centering on 380 fibers. These finite tests do not establish a Gaussian limit.

[Lean](j20-coins.lean) checks `HiddenPilot.twin` for the conditional second moment, `covariance` for the two-set regression, `split` for the scalar Gaussian exponent and `greedy` for the norm drop. The reported axioms are `propext`, `Classical.choice` and `Quot.sound`. The probabilistic, approximation and coding arguments are handwritten. Independent verification is open.

```sh
python3.13 -B metrics/information-dec20b/j20-coins.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins.lean)
```
