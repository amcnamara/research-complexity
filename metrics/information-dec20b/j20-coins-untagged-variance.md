# Conditional variance of an adaptively selected score

**COINS · j20-coins-untagged · 20 December 2026.** This is the variance step in [the panel criterion](j20-coins-untagged-panel.md). A bounded array of scores, centered given either party's letter, may be selected **after arbitrary sublinear interaction**, from a subexponential menu. When its sum plus a transcript-dependent offset has bounded second moment, almost all of its reference variance must still be present conditional on the input and transcript. We allow removal of a vanishing probability mass first. That provision is needed for whole-word TV.

The [selected-direction result](j20-synth-directions.md) at `982cda858` gives more for selection by one party before discussion. Its interactive examples show why a conditional mean claim without a variance budget would fail. The [first derivative proof](j20-coins-untagged-derivative.md) at `0720b6bf7` uses weak independent flags before testing a fixed sum. Here we keep the flags as conditioning data, estimate a conditional covariance and remove one flag at a time. We do not apply the one-party selection theorem to an interactive choice.

## Setup and conclusion

On a deterministic set $H$ of at most $n$ sites, take independent pairs $`(X_i,Y_i)`$ of fair signs and positive ternary observation rows $`p_x(y)`$ given the sign. The two rows are fixed with length. Allow independent parameters $L$ hardwired in the protocol, including all random tapes and outside data independent of these pairs. A deterministic binary conversation given $L$ has $`\exp(o(n))`$ possible transcripts $T$, uniformly. Thus at fixed parameters each leaf is a rectangle, an input set times an observation set. Additional public messages are part of the transcript. Work under the original law $P$ and also a pruned law $Q$ obtained by retaining a fraction in $`[0,1]`$ at each outcome and normalizing by retained mass $`1-o(1)`$. Pruning need not respect the rectangles.

Choose functions $`v_i(y)`$ from $`X,L,T`$ with a fixed uniform bound, satisfying $`\sum_y p_{X_i}(y)v_i(y)=0`$. Write

```math
V=\frac1{\sqrt n}\sum_{i\in H}v_i(Y_i),\qquad D=\frac1n\sum_{i\in H}\sum_y p_{X_i}(y)v_i(y)^2,\qquad W=V+b(X,L,T) .
```

Assume $`\mathbb E_Q W^2=O(1)`$. We will show

```math
\mathbb E_Q\,\mathrm{Var}_Q(W\mid X,L,T)\ \ge\ \mathbb E_Q D-o(1) .\qquad (1)
```

One sufficient hypothesis is that $`v_i(y)=u_{i,j}(X_i,y)`$ for an index $j$ chosen using $`X,L,T`$ from $`\exp(o(n))`$ arrays given $L$, with common bounds and **each entry centered given either letter**,

```math
\sum_y p_x(y)u_{i,j}(x,y)=0,\qquad \sum_x p_x(y)u_{i,j}(x,y)=0 .\qquad (2)
```

We give a more general hypothesis (4) below for the second application. The distinction between the actual selected variance $D$ and a deterministic variance is deliberate.

## Flags, disclosures and a sufficient orthogonality condition

Use the uniform ternary law $`\nu`$ and choose small fixed $`\delta\gt0`$. Append flags $I$ independently across sites given the original pairs, with probabilities $`\delta l_i(Y_i)`$ where $`l_i(y)=\nu(y)/p_{X_i}(y)`$. Take the same conditional flags after pruning. Under $P$ the flags are independent of $X,L$, with probability $`\delta`$ each. Given flags the observation rows are $`\nu`$ on flagged sites and $`(p_x-\delta\nu)/(1-\delta)`$ elsewhere. All these rows have a fixed positive floor for small enough $`\delta`$.

Independently choose $t$ uniformly on $`[a,2a]`$ for fixed $`0\lt a\lt1/4`$, then disclose a set $R$ by independent site indicators of probability $t$. These are conditioning operations for the proof. The conversation, pruning and score choices ignore both new experiments. Put

```math
J=I\setminus R,\quad F=(X,L,T,I,t,R,Y_R),\quad F^-=(X_{H\setminus J},L,T,I,t,R,Y_R),\quad S=\frac1{\delta\sqrt n}\sum_{i\in I}\frac{v_i(Y_i)}{l_i(Y_i)} .\qquad (3)
```

The following condition suffices. For every fixed choice of $`a,\delta`$ above and every vector $`c=(c_i(y):i\in J,y\in\{0,\pm1\})`$ given $`F^-`$ of Euclidean norm at most one, require

```math
\mathbb E_Q\left|\frac1{\sqrt n}\sum_{i\in J,y}c_i(y)p_{X_i}(y)v_i(y)\right|\to0 .\qquad (4)
```

The expectation can also take a maximum over uniformly subexponential lists of such vectors. In what follows we require **this maximum version**. All parameters of the list must be available from $`F^-`$. Nets for any subspace of uniformly $`o(n)`$ dimension are allowed at each fixed accuracy. Under (2), even without conditioning on a rare transcript, (4) follows by union bounds. Fix $`I,t,R,Y_R,X_{H\setminus J},L`$ under $P$. The remaining signs are independent fair. Try each transcript and array without enforcing the leaf. Each sum is centered, and the squared ranges of its independent summands total $`O(1/n)`$ by the norm bound. Hoeffding and the list sizes suffice. The maximum is uniformly bounded so transferring to $Q$ is valid.

## Observation covariance under rare pruning

We use the following fact for a product law $`\pi`$ on at most $n$ ternary letters with uniform positive atom floor. At each site choose an orthonormal basis of the two centered functions of that letter. Concatenate the evaluations into a vector $U$ of length at most $`2n`$, so $`\mathbb E_\pi U=0`$, $`\mathrm{Cov}_\pi U=1`$ in matrix notation and $`\|U\|^2\le Cn`$. Let $`D_{\mathrm{KL}}(\mu\|\pi)=o(n)`$.

**Large subspace.** For every fixed $`\eta\in(0,1)`$ there is a constant $`\alpha\gt0`$ and a subspace $P_0$ of codimension $`o(n)`$, determined before any pruning of $`\mu`$, such that for every unit vector $h$ in it,

```math
\mathbb E_\mu h^\top U=0,\qquad |\mathbb E_\mu(h^\top U)^2-1|\le\eta,\qquad \mathbb E_\mu (h^\top U)^2\mathbf1_B\le\eta\quad(\mu(B)\le\alpha) .\qquad (5)
```

**Proof.** For each orthogonal projection $P_1$ of rank $r$, the product probability that $`|\|P_1 U\|^2-r|\gt \epsilon n`$ is exponentially small for fixed $`\epsilon\gt0`$, uniformly. For diagonal site blocks use ordinary bounded differences. For cross-site terms first split by the two component indices. Separate the two site indices by a random cut, retaining ordered pairs from left to right. The conditional mean over the cut is one quarter of the corresponding cross sum. Each cut sum has absolute value at most $`C n`$ by the operator norm. Thus whenever the uncut absolute sum exceeds a fixed fraction of $n$, a fixed positive fraction of cuts have absolute sum at least one eighth of that threshold. For a fixed cut the included scalar components are independent and centered, one per site. Use [Rudelson and Vershynin v3, Theorem 1.1](https://arxiv.org/pdf/1306.2872v3#page=2) with operator norm at most one and squared Frobenius norm at most $`2n`$. This argument allows the two components at one site to be dependent.

Each exponentially small event is negligible under $`\mu`$ by the binary divergence inequality. The bounded squared norm then gives $`\mathbb E_\mu\|P_1 U\|^2=r+o(n)`$ uniformly. Apply this to the spectral subspaces of the second moment matrix above $`1+\eta`$ and below $`1-\eta`$. Both have dimension $`o(n)`$. Remove them and the mean direction.

If the last condition in (5) fails on the remaining subspace, greedily remove an offending unit direction and continue in its orthogonal complement. To see that only $`o(n)`$ removals are needed, use the following sharper bound for **any** orthonormal list $`h_1,\ldots,h_k`$ with $`k\le2n`$. For $`0\lt\beta\lt1/2`$,

```math
\mathbb E_\mu\max_{B\subseteq[k],\,|B|\le\beta k} \sum_{j\in B}(h_j^\top U)^2 \le C'\beta\log(e/\beta) k+o(n) .\qquad (6)
```

Indeed every unit linear form of $U$ has a uniform subgaussian tail under $`\pi`$ by independence across sites and bounded component norms. For fixed $B$ a half-net of the unit sphere in those directions has size at most $`5^{|B|}`$ by disjoint ball volumes. Union over subsets and nets gives tail at most $`2e^{-c s}`$ above the displayed leading term plus $s$, with constants independent of $k$. Apply binary divergence at $`s=\epsilon n`$, then boundedness and $`\epsilon\downarrow0`$. Alternatively the exponential moment and entropy inequality give the same estimate.

Suppose the removed directions have bad sets of mass at most $`\alpha`$ each. The count of active bad sets exceeds $`\beta k`$ with probability at most $`\alpha/\beta`$. **To avoid a loss proportional to the ambient dimension**, on that exceptional event apply the exponential moment bound for the projection onto all $k$ directions. The same net argument gives $`\mathbb E_\mu(\sum_{j\le k}(h_j^\top U)^2-C''k)_+=o(n)`$. Therefore the sum of the bad energies is at most $`C'\beta\log(e/\beta) k+C'' k\alpha/\beta+o(n)`$. Choose $`\beta`$ small and then $`\alpha`$ small relative to $`\eta`$. More than $`\eta k`$ of bad energy forces $`k=o(n)`$. This proves (5). All estimates are uniform given any common sublinear entropy bound.

## Comparing the conditional covariance to the reference

We claim that for fixed $`\delta,a`$,

```math
\mathbb E_Q\mathrm{Cov}_Q(S,W\mid F) =\mathbb E_Q\frac1{\delta n}\sum_{i\in J}\sum_y p_{X_i}(y)v_i(y)^2+o(1) =(1-\mathbb E t)\mathbb E_Q D+o(1) .\qquad (7)
```

For the last equality, under $P$ the flags and disclosure indicators are independent of the input but may be correlated with $T$. Try every possible transcript given $X,L$ before enforcing its leaf. For each possible score vector the squared row norms are bounded, so Hoeffding and the subexponential leaf count compare the indicated average to $`(1-t)D`$. Transfer this bounded estimate to $Q$.

**A bound from disclosures.** With flags fixed, initially condition on $`X,L,T,I`$ under $Q$. The expectation of the posterior variance of $W$ after disclosing $`Y_R`$ at density $t$ is a multilinear polynomial on the diagonal. Its negative derivative is the sum over sites of the expected reductions by disclosing that site, with the other sites disclosed independently at density $t$. These reductions are conditional variances of the one-site regressions of $W$, by the law of total variance. Integrate over $`[a,2a]`$ and average. Thus

```math
\mathbb E_Q\sum_{i\notin R}\mathrm{Var}_Q(\mathbb E_Q[W\mid F,Y_i]\mid F) \le\mathbb E_Q W^2/a .\qquad (8)
```

The sum for the sites still unrevealed has the extra factor $`1-t`$ compared with the derivative. In particular for any uniformly bounded family of one-site functions measurable from $F$ apart from that site, the expected sum of squared conditional covariances with $W$ is bounded by a constant times the right side, by conditional Cauchy–Schwarz.

**Conditional product and pruning.** Given $F$ before pruning, the law $`\mu`$ of the unrevealed letters depends only on $`F^-`$. Indeed before imposing the protocol leaf their law $`\pi`$ is product with uniform rows on $J$ and adjusted rows elsewhere. The rectangle property then restricts that law to Bob's side of the leaf. In particular $`\pi`$ too is known given $`F^-`$. The expected divergence from this product under $P$ is at most the transcript entropy given the other parameters, $`o(n)`$, by conditional mutual information. Thus outside a negligible event it satisfies a common sublinear bound, also under $Q$. The actual conditional law $`\mu'`$ given $F$ under $Q$ is obtained from $`\mu`$ by retaining a fraction $`r(y)\in[0,1]`$, of total mass tending to one in probability. This follows by averaging the conditional deleted mass under $P$. We may work where this loss is at most a fixed sequence tending to zero.

Use the vector $U$ for $`\pi`$. Given $F$, the scores $`S,W`$ equal linear forms $`s^\top U,w^\top U`$ plus constants. Their coefficient norms are bounded at fixed $`\delta`$ by orthonormality and the site bounds. The vector $s$ is supported on $J$, and its inner product with any unit direction given $`F^-`$ has the form (4) up to a fixed factor by the definition of $S$. Put $`b_*=\mathrm{Cov}_{\mu'}(U,W)`$. By (8), $`\mathbb E_Q\|b_*\|^2=O(1/a)`$. It remains to show

```math
\mathbb E_Q |s^\top(b_*-w)|=o(1) .\qquad (9)
```

Indeed the baseline $`s^\top w`$ equals the middle integrand of (7) by centering under the uniform flagged row.

Work on the typical states just described and where $`\|b_*\|,\mathrm{Var}_{\mu'}(W)`$ are bounded by a large constant. The others contribute arbitrarily little to (9) by Cauchy–Schwarz, (8) and the second moment bound. All constants in the next estimates may depend on this cutoff and the fixed $`a,\delta`$. Apply (5) to $`\mu`$ at accuracy $`\eta`$. Write $P_0$ also for orthogonal projection onto that subspace and $`P_1=1-P_0`$. By (4) using a half-net in the exceptional space, $`\|P_1s\|`$ tends to zero in first mean. We can therefore test against $`P_0s`$ only.

On the good subspace the covariance of $U$ under $`\mu'`$ differs from identity by operator norm at most $`O(\eta)+o(1)`$. To check this on every unit direction, split the removed weight $`1-r`$ at the square root of its mean. The higher part lies on a set of mass at most that square root and costs at most $`\eta`$ in second moment by (5). The lower part costs vanishing second moment. Normalization changes the remaining estimates by $`o(1)`$, and the square of the new mean is $`o(1)`$ by Cauchy–Schwarz on removed mass. This proves (9) up to the stated errors for $`P_0 w`$.

For $`P_1 w`$ set $`B=(P_1w)^\top U-\mathbb E_{\mu'}(P_1w)^\top U`$. Its second moment under $`\mu'`$ is bounded, since that of centered $W$ and the good part are bounded. Clip $B$ at a constant $M$ chosen so large that $`\mu'(|B|\gt M)\le\alpha/4`$. For all large lengths $`\mu(|B|\gt M)\le\alpha`$. The change to its inner product with $`(P_0s)^\top U`$ under $`\mu'`$ costs $`O(\sqrt\eta)`$ by (5), domination and Cauchy–Schwarz. Now replace $`\mu'`$ by $`\mu`$ in that inner product. Since the clipped factor is bounded and the good linear form has bounded second moment, the change is $`o(1)`$ for fixed $M$.

All possible clipped factors can be approximated in $`L^2(\mu)`$ at each fixed accuracy by a list of size $`\exp(o(n))`$ known from $`F^-`$. Indeed the intercept has magnitude $`O(\sqrt n)`$ and can be discretized. The uncentered linear forms on $`P_1`$ with bounded coefficient norm make an ellipsoid of dimension $`r_0=o(n)`$ whose squared semiaxes sum to $`O(n)`$ by the trace bound for $U$. A maximal $`\epsilon`$-separated set has log size at most

```math
O(r_0)+\sum_j\log(1+2s_j/\epsilon) \le O(r_0)+r_0\log(1+O(\sqrt{n/r_0})/\epsilon)=o(n)
```

for semiaxes $`s_j`$, with an empty sum in dimension zero. Compare disjoint balls of radius $`\epsilon/2`$ with the enclosing ellipsoid of semiaxes $`2(s_j+\epsilon/2)`$. Clipping is contractive. For each resulting function $f$, the vector $`P_0\mathbb E_\mu[Uf]`$ has bounded norm by (5) and Cauchy–Schwarz. Thus (4) applies to the whole list. Taking the net accuracy to zero and then $`\eta`$ to zero proves (9), after removing the fixed state cutoffs. In particular no small exceptional component was multiplied by an uncontrolled conditional covariance eigenvalue. This finishes (7).

## Removing one flag at a time

Work throughout under $Q$. Given all of $F$ except the flag at $i$, denote conditional moments by a subscript $-$ and put

```math
m_i=\mathbb E_- l_i,\quad c_i=\mathrm{Cov}_-(l_i,W),\quad d_i=\mathrm{Cov}_-(l_i,v_i),\quad r_i=\mathbb E_- v_i .
```

Here the functions are evaluated at $`Y_i`$. The probability of the flag is $`\delta m_i`$. The conditional law when flagged is tilted by $`l_i/m_i`$, so

```math
\mathbb E_-\left[\frac{\mathbf1_{\{i\in I\}}}{\delta}\mathrm{Cov}\left(\frac{v_i}{l_i},W\mid F\right)\right] =\mathrm{Cov}_-(v_i,W)-r_i c_i/m_i .
```

By total covariance the expectation of $`\mathrm{Cov}(v_i,W\mid F)`$ under this same conditioning equals $`\mathrm{Cov}_-(v_i,W)-\delta d_i c_i/(m_i(1-\delta m_i))`$. Both identities include disclosed sites, where the covariances vanish. Subtract and sum. Since $W$ is $V$ plus a known offset given $F$, this yields

```math
\left|\mathbb E\,\mathrm{Cov}(S,W\mid F)-\mathbb E\,\mathrm{Var}(W\mid F)\right| \le C\left(\delta+\sqrt{\frac1n\sum_{i\in H}\mathbb E[\mathbf1_{\{i\notin R\}}r_i^2]}\right) \sqrt{\sum_{i\in H}\mathbb E c_i^2} .\qquad (10)
```

Here and in the next two bounds constants are independent of small $`\delta,a`$. Under the unflagged conditional law the covariance of $`l_i/(1-\delta l_i)`$ with $W$ equals $`c_i/(1-\delta m_i)^2`$ by direct reweighting. This law occurs with probability bounded below. Hence (8) gives $`\sum_i\mathbb E c_i^2=O(1/a)`$.

For the mean term let $`r_{i,0}`$ be the unflagged conditional mean of $`v_i`$. Then $`|r_{i,0}-r_i|=O(\delta)`$ by bounded reweighting. Under the adjusted unflagged row the mean of the same function is also $`O(\delta)`$ by its original centering. Summed over unrevealed sites the expected marginal divergences of the conditional law given $F$ from the auxiliary product $`\pi`$ are $`o(n)`$. Indeed their sum is bounded by the conditional joint divergence from the product. Omitting $T$ from the conditioning gives expected divergence at most $`D_{\mathrm{KL}}(Q\|P)=o(1)`$ by the chain rule, since the auxiliary experiment has the same kernel and $P$ then has the product conditional law. Restoring $T$ costs at most its entropy $`o(n)`$. Pinsker applied on unflagged sites, again using their conditional probability bounded below, gives

```math
\frac1n\sum_i \mathbb E[\mathbf1_{\{i\notin R\}}r_i^2]=O(\delta^2)+o(1).
```

Consequently the limsup error in (10) is $`O(\delta/\sqrt a)`$. Conditioning on the flags and disclosures can only lower the expected variance given $`X,L,T`$. Combine (7) and (10), let the length grow first, then $`\delta`$ decrease to zero and finally $a$ decrease to zero. This proves (1).

## Extension to uniformly integrable squared coefficients

For the version assuming (4) directly, the uniform site bound can be relaxed. Write $`B_i=\max_y|v_i(y)|`$. Suppose $`n^{-1}\sum_i B_i^2\le C`$ pointwise and

```math
\lim_{M\to\infty}\limsup_n\mathbb E_Q\frac1n\sum_i B_i^2\mathbf1_{\{B_i\gt M\}}=0 .\qquad (11)
```

Then (1) still holds. In (7) use the union bound only with the square contributions restricted to $`B_i\le M`$. The remainder is bounded in first mean by (11) times a fixed constant at fixed $`\delta`$. The indicator restriction is made for each possible transcript before checking the leaf. In (9) the two coefficient norms are still bounded by the pointwise energy bound. In (10) replace the uniform bound on $`d_i`$ by $`O(B_i)`$, which costs a constant after averaging squares. For the bound on $`r_i`$, omit the sites with $`B_i\gt M`$ at cost (11) in average square. The row change and reweighting errors are $`O(\delta B_i)`$ pointwise, and the Pinsker term on the retained sites has mean square $`O(M^2)o(1)`$. Thus the same estimate holds by taking the length limit before sending $M$ to infinity. No additional uniformity of the leaf laws is needed.

## Use and limits

Under the additional upper budget $`\mathbb E_Q W^2\le\mathbb E_Q D+o(1)`$, (1) forces $`\mathbb E_Q(\mathbb E_Q[W\mid X,L,T])^2=o(1)`$. The offset may be large and come from a transcript-dependent edit. It must be fixed given that record. The lower bound survives independent parallel groups with a common total sublinear transcript because their concatenation is again a product experiment and squared row norms add before normalization. It does not assert equality of conditional laws or that adaptively selected scores have vanishing unconditional bias without the upper budget.

This argument arose from the transcript-selected failure examples at `982cda858` and the fixed-sum orthogonality at `0720b6bf7`. The attempted transfer and its falsifiers were recorded before the adaptive covariance tests. The earlier [adaptive conditional scores](../information-dec20/i20-depend-menu.md#adaptive-conditional-scores) use bounded mixed differences between fixed blocks, unavailable for arbitrary communication leaves. Here the key cost is entropy of conditioning on a rectangle, and the high covariance directions require the additional disclosure bound. The comparison uses the primary quadratic concentration estimate cited above. Priority and independent verification remain open.

## Verification

[Python](j20-coins-untagged-variance.py) enumerates an interactive three-letter word with a subsequent joint deletion. It verifies four exact disclosure derivatives and 8952 conditional flag cells from 1296 retained records. In 1472 cells the correction for flag removal is nonzero. [Lean](j20-coins-untagged-variance.lean) checks the flagged and unflagged reweighting identities, covariance of the two conditional means, signed subtraction and the last rare-energy step with `propext`, `Classical.choice` and `Quot.sound`. The large-subspace argument, information estimates and limiting proof are handwritten.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-untagged-variance.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-untagged-variance.lean)
```
