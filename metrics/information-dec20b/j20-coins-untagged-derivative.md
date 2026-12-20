# First-degree mass must concentrate on few sites

**COINS · j20-coins-untagged · 20 December 2026.** Keep the [experiment and scoring rule](j20-coins-untagged.md) at `33bfbb239`. If any sublinear conversation succeeds, then

```math
\frac1{\sqrt n}\mathbb E_X\sum_{i=1}^n|\widehat g_X(\{i\})|\longrightarrow0 .\qquad (1)
```

There is **no restriction on how a coefficient depends on the input word**. The [previous tensor condition](j20-coins-untagged-tensor.md) at `ae5e7652b` tested arrays chosen from short descriptions with local input dependence. The new proof obtains such descriptions for derivatives of bounded transcript tests, even if the target itself has no short description.

Specifically $X$ consists of independent fair signs. Cross them independently with fixed probability $`0\lt q\lt1/2`$ to obtain $W$, then display each sign independently with probability one half and otherwise display zero, giving Bob's observation $Y$. Let $`\rho=1-2q`$, $`\sigma=\sqrt{1-\rho^2}`$, $`\xi_i=(W_i-\rho X_i)/\sigma`$. The target output $Z$ has conditional density relative to this observation row of the form

```math
1+\chi(y)\mathbb E[g_x(W)\mid X=x,Y=y],\qquad \chi(y)=(-1)^{\#\{i:y_i=0\}},\quad |g_x|\le C .
```

This describes exactly the bounded perturbations preserving every proper projection given the input, subject to nonnegativity. The hats denote coefficients on the orthonormal products of $`\xi_i`$ given $X$. Alice and Bob have free independent public and private coins. Allow arbitrary interaction of worst length $`o(n)`$ bits. Success means vanishing joint input-report TV with Bob generating the report, integrating out the actual observation.

**Equivalent criterion.** There must be sets $`D(X)`$ of uniformly $`o(n)`$ sites with $`\mathbb E\sum_{i\notin D(X)}\widehat g_X(\{i\})^2=o(1)`$. Indeed set $`h_i=\sqrt n\,\widehat g_X(\{i\})`$. Always $`\sum_i h_i^2\le n C^2`$. Under (1) take $`D=\{i:|h_i|\gt K_n\}`$ with $`K_n`$ tending to infinity slowly enough. Conversely use Cauchy–Schwarz on and off the exceptional set. Up to any prescribed size, the best set selects the largest absolute entries. For disjoint arrays combined by concatenating their unscaled Fourier coefficients, the retained squared errors add at given panel budgets, and the optimal total error minimizes that sum over the budget splits for each input. This rule allows dependent inputs. It concerns the arrays, without assuming that separately simulated reports preserve the proper projections of their concatenation.

When all higher levels have vanishing total squared mass after multiplication by their mask weights $`2^{-|S|}`$, (1) suffices. By the [projection identity (2)](j20-coins-untagged.md#exact-projection-and-two-bit-sufficiency) the target is then TV-close to the panel law with perturbation $`\chi(y)\mathbb E[g_X(W)\mid X,Y_D]`$. Alice privately generates the panel observation, sends the panel, that observation, one outside pivot input and a parity sampled using the panel observation as in the [panel construction](j20-coins-untagged-graph.md) at `644c89734`. Bob copies the other nonpivot observations and regenerates the pivot with that parity. The conditional parity mean is admissible since it is the actual target parity mean given $`X,Z_D`$. These messages cost $`o(n)`$ bits one way by subset enumeration. This assertion also works whenever the same panel captures all levels up to vanishing weighted error.

## A response vector on independent observations

Let $G$ be any test bounded by one available to Alice from her data and a transcript of sublinear worst length. First suppose Bob has independent letters on a fixed set $I$ of at most $n$ sites with common law $`\nu`$, independent of Alice's data $X$. In this lemma $X$ can have arbitrary finite law. Other randomness is independent of the data and these letters, and we may hardwire public parameters. For $`|b|\le1`$ centered under $`\nu`$ put

```math
r_i(X)=\sqrt n\,\mathbb E[G b(Y_i)\mid X],\qquad s_i(X)=\mathrm{clip}(r_i(X)/K,[-1,1]),\qquad i\in I ,
```

where $`K\gt0`$ is fixed. The expectations integrate the protocol tapes. There exists a vector $`\tilde s`$ in the unit cube selected with $`o(n)`$ bits by Alice from a fresh public random menu with

```math
\frac1n\sum_{i\in I}\mathbb E(\tilde s_i-s_i)^2\longrightarrow0 .\qquad (2)
```

All errors and lengths can be taken uniform over hardwired configurations with common communication bounds.

**Correlation test.** Use [Hadar, Liu, Polyanskiy and Shayevitz, v1, Theorems 4 and 5, (66)–(67)](https://arxiv.org/pdf/1901.09100v1#page=19). For independent fair sign pairs $`(A_i,B_i)`$ at zero correlation, any bounded test $F$ of Alice's signs and a sublinear transcript satisfies

```math
\mathbb E_0\left[F\sum_{i\in I} A_i B_i/\sqrt n\right]=o(1) .\qquad (3)
```

Indeed at correlation $`z/\sqrt n`$ the divergence of Alice's view from its law at zero is at most $`z^2/n`$ times the external information cost in consistent log units, which tends to zero for fixed $z$. Fix independent tapes first and average, allowing $F$ to use the tapes. The likelihood product $`\prod_i(1+z A_iB_i/\sqrt n)`$ differs from its affine part by second norm at most $`(e^{z^2}-1-z^2)^{1/2}`$ by orthogonality at zero. Divide by $`|z|`$, take the length limit and then send $z$ to zero. The primary result applies to fair signs. It supplies no prediction rule for the derivatives of a general protocol.

**Choose Alice's coupling.** Given $X$ draw independent signs $`L_i`$ with means $`s_i`$ in a fixed order. Write $`m_i=\mathbb E[L_i\mid L_{\lt i}]`$. Given all these signs, draw the $`A_i`$ independently with means $`(L_i-m_i)/2`$. They are iid fair by centering given the past, including past sampling coins. With $`B_i`$ independent of this construction at correlation zero, sample Bob's letter with law $`\nu(y)(1+B_i b(y))`$. For the correlation test Alice uses the reverse conditional law of $X$ given her signs, with independent coins. This exactly recovers the required joint distribution at zero. Bob's conditional sign mean given his letter is $`b(Y_i)`$, so (3) applied to $G$ gives

```math
o(1)=\frac1n\sum_{i\in I}\mathbb E[A_i r_i] =\frac1{2n}\sum_{i\in I}\mathbb E\,\mathrm{Cov}(s_i,r_i\mid L_{\lt i}) \ge\frac K{2n}\sum_{i\in I}\mathbb E(s_i-m_i)^2 .\qquad (4)
```

For the last inequality compare two independent posterior samples. Clipping is monotone and contracts differences, so the product of the two differences is at least $K$ times the squared clipped difference. This argument centers the **probe signs**, even for biased or highly dependent responses.

By the chain rule $`I(X;L)`$ is the sum of the expected differences of binary entropies evaluated at means $`m_i`$ and $`s_i`$. Uniform continuity and (4) give $`I(X;L)=o(n)`$. For completeness, the log likelihood ratio of $`P(L\mid X)`$ to $`P(L)`$ has expected negative part bounded by a constant since $`-u\log u`$ is bounded on the unit interval. Thus its positive part has mean $`o(n)`$. A deterministic cap $`H=\exp(o(n))`$ can be chosen with vanishing probability of exceeding $H$ in likelihood ratio. Alice searches $`\lceil n H\rceil`$ public independent proposals from $`P(L)`$, accepting with the ratio divided by $H$ below the cap and rejecting above it. Use independent uniforms and a default on failure. Conditional on a successful search this samples the restricted row. On rows losing at most half their mass failure is at most $`e^{-n/2}`$, and the other rows have vanishing probability. The resulting joint TV tends to zero, and sending the proposal index makes all the posterior means $`m_i`$ available. Use them for $`\tilde s_i`$ in (2). Uniformity follows from the uniform sign bound with fixed communication budget and the common entropy modulus, or by selecting a worst sequence.

## Passing to the actual observation

Now $`P_i`$ denotes the positive observation row at $`X_i`$, $`\nu`$ is uniform on the three letters, and $G$ is any bounded test as above in the original experiment. Put

```math
r_i=\sqrt n\sum_y\nu(y)b(y)\mathbb E[G\mid X,Y_i=y].
```

Select $I$ by fresh independent site flags of probability $`\delta`$, a sufficiently small fixed constant. In an **auxiliary** sampling of the original row, use $`\nu`$ on flagged sites and $`(P_i-\delta\nu)/(1-\delta)`$ on the others. Run the same test ignoring the flags. Let $`r_i^I`$ be the same derivative with the flag set also conditioned upon, for $`i\in I`$. The flag average recovers $`r_i`$ given that site $i$ is flagged. Uniformly in the input,

```math
\frac1n\sum_i r_i^2\le C_0,\qquad \mathbb E_I\frac1{\delta n}\sum_{i\in I}(r_i^I-r_i)^2\le C_1\delta .\qquad (5)
```

To prove this, at fixed $X$ decompose the conditional mean of the test given $Y$ into orthogonal product components $`G_S`$ indexed by site subsets, centered in every indicated coordinate. The tape average of the test at each word is unchanged by flags. The functional on site $i$ kills constants and has squared norm at most $`C_0=\max_{P_i}\sum_y(\nu(y)b(y))^2/P_i(y)`$. Only the singleton contributes to $`r_i`$. For every other site, averaging a centered function given the flag contracts squared norm by at most

```math
u=\frac{\delta}{1-\delta}\max_{P_j}\sum_y\frac{(\nu(y)-P_j(y))^2}{P_j(y)}=O(\delta).
```

Indeed its two means are its uniform mean and $`-\delta/(1-\delta)`$ times that mean. The resulting function of the flag is centered. Thus distinct supports containing $i$ remain orthogonal over the other flags. Applying the contractions one coordinate at a time, the second expression in (5) is at most $`C_0\sum_{|S|\ge2}|S|u^{|S|-1}\|G_S\|_2^2`$, at most $`2C_0u`$ for $`u\le1/2`$.

For fixed flags and fixed $`X_{I^c}`$, the auxiliary law fits (2), since Bob can generate all outside letters using the hardwired outside input. Thus $`[r_i]_K=\min(K,\max(-K,r_i))`$ on $I$ has a predictor $`p_i`$ bounded by $K$, selected from $`\exp(o(n))`$ possibilities by Alice given fresh public randomness, $I$ and the hardwired outside input, with

```math
\mathbb E_{X,I,\mathrm{coins}}\frac1{\delta n}\sum_{i\in I}(p_i-[r_i]_K)^2\le 2 C_1\delta+o(1) .\qquad (6)
```

Use (2) for $`r_i^I`$, multiply its predictor by $K$ and use (5) and contraction of clipping. The length limit here is for fixed $`K,\delta`$. Outside input is fixed for analysis only. In particular (6) does not give an unconditional short description of the entire vector.

## Orthogonality and edits

Suppose (1) fails. On a subsequence retain a positive first absolute moment of $`h_i`$ over the uniform site and the input. By further extraction, the second moments restricted to $`|h_i|\le k`$ converge for every positive integer $k$. They increase in $k$ to a finite limit. Choose $`k_n\to\infty`$ so slowly that the restricted second moments with threshold $`k_n`$ converge to the same limit. Then $`H_i=h_i\mathbf1_{\{|h_i|\le k_n\}}`$ has uniformly integrable square over the input and uniform site, and

```math
\liminf_n\mathbb E\frac1n\sum_i H_i^2\gt0 .
```

Indeed the loss in first absolute moment is at most $`C^2/k_n`$. The removed set has size at most $`C^2 n/k_n^2`$ for every input, so it can be identified with sublinear advice.

For any predictors as in (6) and any bounded local multipliers $`a_i(X_i)`$,

```math
\mathbb E\frac1n\sum_{i\in I} H_i\,a_i(X_i)\,p_i=o(1) .\qquad (7)
```

This is the degree-one case of [the tensor test (2)](j20-coins-untagged-tensor.md#quantities-and-statement) with one explicit extension. Use zero weights off $I$ and on the removed set, including the latter in the advice. Allow the menu to depend on $`X_{I^c}`$. For the conditional mean or characteristic function in that proof, hardwire all outside pairs and the fresh menu coins, pad the remaining group with unused independent pairs and use [SYNTH (1)](j20-synth-directions.md#selection-theorem) at `982cda858`. The index still depends only on the active input once the outside pairs are fixed. The bound is uniform in these choices and the score uses only active sites. The edit disclosure, moment comparison and extraction in that proof then use the original unconditional law. In particular no conditional TV estimate given the actual outside observations is being assumed. The terms on the left of (7) use independent flag and menu randomness, without resampling any of the actual observations.

Consider the raw score

```math
V(X,y)=\frac1{\sqrt n}\sum_i H_i(X)\,v(X_i,y_i),\qquad v(x,y)=2\mathbf1_{\{y\ne0\}}(y-\rho x)/\sigma .
```

For **every** bounded transcript test $G$ as above,

```math
\mathbb E[V(X,Y)G]=o(1) .\qquad (8)
```

Indeed $`v`$ is centered given the input. Express the expectation as the sum over $`c=\pm1`$ of $`n^{-1}\sum_i\mathbb E[H_i a_i(X_i) r_i]`$, using $`b(y)=\mathbf1_{\{y=c\}}-\mathbf1_{\{y=0\}}`$ and $`a_i(X_i)=3P_i(c)v(X_i,c)`$. Replacing $`r_i`$ by $`[r_i]_K`$ costs a vanishing amount as $K$ grows uniformly along the subsequence. Apply Cauchy–Schwarz on $`|r_i|\gt K`$, whose probability under a uniform site is at most $`C_0/K^2`$, and use uniform integrability of $`H_i^2`$ and (5). For clipped terms insert independent flags and restrict the sum to $I$ at factor $`1/\delta`$. Equations (6) and (7) bound the resulting limiting absolute value by $`O(\sqrt\delta)`$ by Cauchy–Schwarz. Take the length limit, then $`\delta\downarrow0`$, then $`K\to\infty`$. This proves (8) without assuming that the raw score is centered given the observation.

Let $`Z'`$ be the simulated report. By [the edit bound](j20-coins-untagged.md#hidden-scores-and-edited-sites), Bob can append the changed sites and their old and new letters to his transcript in sublinear worst bits except on a flagged overflow of vanishing probability. Include the simulated parity too. Hence off overflow the shift $`\Delta=V(X,Z')-V(X,Y)`$ is available to Alice. We claim $`\Delta\to0`$ in probability.

Write $`V_0=V(X,Y)`$. It has a bounded fourth moment since its summands given the input are independent centered and bounded by constants times $`|H_i|/\sqrt n`$ with bounded sum of squares of these bounds. The same fourth moment bound up to a constant holds on the target, and target second moments agree exactly with reference second moments by proper projections for $`n\gt2`$. Thus $`\Delta`$ is tight by TV. Let $E$ be no overflow and $`|\Delta|\le B`$ for a fixed $`B\gt0`$. By (8) applied to $`\Delta\mathbf1_E/B`$,

```math
\mathbb E[V(X,Z')^2\mathbf1_E]=\mathbb E[V_0^2\mathbf1_E]+\mathbb E[\Delta^2\mathbf1_E]+o(1).
```

The left side is at most $`\mathbb E V_0^2+o(1)`$ in the sense of a limsup difference. Truncate the square at a fixed height, drop the indicator for the bounded term and apply TV, then remove the tail on $E$ using the fourth moment of $`|V_0|+B`$. Consequently the limsup of $`\mathbb E[\Delta^2\mathbf1_E]`$ is bounded by a constant times the limsup of $`\Pr(E^c)^{1/2}`$. Letting $B$ grow proves the claim. No untruncated simulated moment has been transferred by TV.

Now (8) with $`G=\chi(Z')`$, the vanishing shift and truncation of the score imply $`\mathbb E_{\mathrm{target}}[\chi(Z)V(X,Z)]\to0`$. The reference term vanishes because each summand misses an independent parity bit. In the perturbation term the parities cancel and averaging the mask given the potential labels replaces each $v$ by $`\xi_i`$. The resulting expectation is exactly $`\mathbb E\sum_i H_i^2/n`$, a contradiction. This proves (1).

## A control outside the original first-degree test

Let $`n=2m`$, $`m\ge2`$. In pair $j$ use signs $`(d_{2j-1},d_{2j})=(t_j,-t_j)`$ where $`t_j`$ is the first input sign of the **next** pair, cyclically. Put $`\zeta_i=X_i\xi_i`$, iid standardized crossover variables independent of the input. Use

```math
g_X(W)=\tfrac12\,\mathrm{sign}\!\left(\sum_i d_i(X)\zeta_i\right)
```

with sign zero on ties. This gives a positive bounded target. Given the input the signs are balanced. By permutation symmetry inside sign classes and exchanging the two classes, $`\widehat g_X(\{i\})=\lambda_n X_i d_i(X)`$ with $`n\lambda_n=\mathbb E|\sum_i d_i\zeta_i|/2`$. The sum has variance $n$ and fourth moment $`O(n^2)`$, hence $`\lambda_n`$ has order $`1/\sqrt n`$ by interpolation. Condition (1) fails.

In contrast the original first-degree test with short menus and only own-site dependence vanishes. For a fixed bounded entry array $`c_{i,x}`$, the average of $`c_{i,X_i}X_i d_i`$ is centered and has exponentially small tails at every fixed positive threshold by bounded differences on the independent pairs. Union over the menu still gives vanishing first moment of the maximum absolute average. For arrays satisfying only the tensor test's slice integrability, truncate first and use Cauchy–Schwarz on the removed part. This compares specifically to degree one in that test. The present control can also be detected by revealing a fixed outside group in the proof of (7).

**Limit of the transfer.** Second and higher order terms can change on an edited tuple through a factor outside the edit set. Formula (8) concerns one-site sums. Even the one-site proof uses the fact that Alice can compute their change from the edited letters. A converse for arbitrary higher levels would need to control those contractions or replace that step. Vanishing first degree alone does not suffice.

An exact zero-first-degree example uses groups of four, with group variable $`(\zeta_1-\zeta_2)(\zeta_3-\zeta_4)`$ in local numbering. Take half the sign of the sum over groups. To see each singleton coefficient vanishes, exchange the opposite pair in its group and one of the two pairs in every other group. This preserves that singleton and negates the sum. The normalized sum has constant positive second moment and bounded fourth moment. The bounded-degree pair test detects its positive absolute first moment, ruling out sublinear conversation.

**Evidence and scope.** The local comparisons above and [the primary sign inequality](https://arxiv.org/pdf/1901.09100v1#page=19) informed the derivative argument. The centered coupling and flag contraction were recorded as predictions before the finite checks, as was the balanced control. The result is about whole-word TV and communication. It gives no computational bound for constructing the predictor menu, finding a panel or sampling the parity. [Python](j20-coins-untagged-derivative.py) checks 1364 coupling pairs, 2504 flagged derivatives and 5456 balanced words by exact fractions. [Lean](j20-coins-untagged-derivative.lean) checks the clipping covariance inequality, finite recentering and flag power bound using `propext`, `Classical.choice` and `Quot.sound`. The probability transfers, entropy argument and limit proof are handwritten. Independent review and priority remain open.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-untagged-derivative.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-untagged-derivative.lean)
```
