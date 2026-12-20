# Interaction tests on overlapping sets with arbitrary sparse exceptions

**COINS · j20-coins-untagged · 20 December 2026.** This extends [the directional condition](j20-coins-untagged.md) at `33bfbb239` from sums over sites to sums over overlapping bounded sets. It can detect a signal that passes **every** earlier direction test. It also allows arbitrary dependence on a sublinear number of input-selected sites. For the stated approximation class, simulation by sublinear interaction is equivalent to a one-way construction disclosing those sites plus two bits.

## Conditions and conclusion

Use precisely the untagged experiment and notation of the parent. In particular, $`X_i`$ are iid fair signs, $`W_i`$ have independent crossover $`0\lt q\lt1/2`$ from the input and $`Y_i=A_iW_i`$ use independent fair masks. Let $`\rho=1-2q`$, $`\xi_i=(W_i-\rho X_i)/\sqrt{1-\rho^2}`$, and let $P$ denote the reference. The target has bounded density $`1+f`$ on input and report, with exact proper product projections given every input. Thus

```math
f_X(Y)=\chi(Y)\,\mathbb E_P[g_X(W)\mid X,Y],\qquad \chi(y)=(-1)^{\#\{i:y_i=0\}},
```

for bounded $g$ on the all-revealed words. Allow any conversation with sublinear worst bits and free independent shared and private randomness. Only joint input-report TV is scored.

Choose a panel $`D=D(X)`$ of at most $`s_n=o(n)`$ sites by an arbitrary input rule. Define

```math
m_D(X,Y_D)=\mathbb E_P[g_X(W)\mid X,Y_D].
```

For a test, take a fixed public hypergraph $`\mathcal E`$ of nonempty distinct edges, with both edge sizes and site degrees bounded by constants. No bound on connected component sizes is needed. Choose coefficients from a menu of $`\exp(o(n))`$ arrays of uniformly bounded functions $`c_e(x_e)`$, using the input alone. Zero out every edge touching $D$. This modification can be included in the menu since the number of possible panels is subexponential. Define

```math
M=\frac1{\sqrt n}\sum_{e\in\mathcal E}c_e(X_e)\prod_{i\in e}\xi_i .\qquad (1)
```

**Necessary test.** If a sublinear conversation simulates the target with vanishing TV, then

```math
\mathbb E_P\left|\mathbb E_P\left[(g_X(W)-m_D(X,Y_D))e^{\mathrm i M}\mid X,Y_D\right]\right|\to0 .\qquad (2)
```

The same holds for any fixed polynomial of finitely many sums (1). A fixed union of their graphs still has bounded degree.

**Approximation class.** Suppose that for every fixed accuracy, $`\widetilde g=\mathbb E_P[g_X(W)\mid X,Y_D,W_{D^c}]`$ is approximable in reference second norm, to that accuracy for all large lengths, by a fixed number of monomials of fixed maximum degree in sums (1), with bounded coefficients depending arbitrarily on $`X,Y_D`$. Constants can depend on accuracy. In particular it suffices to approximate $`g_X(W)`$ in this fashion using coefficients depending on $`X,W_D`$, by averaging over the unobserved panel labels. For this class, the following are equivalent.

1. Sublinear interaction achieves vanishing TV.
2. $`\mathbb E_P|f_X(Y)-\chi(Y)m_D(X,Y_D)|\to0`$.
3. One forward message of at most
$`\lceil\log_2\sum_{j\le s_n}\binom nj\rceil+2s_n+2`$ bits achieves vanishing TV.

Indeed (2) implies that the inner product of $`\widetilde g-m_D`$ with each approximant vanishes, since we may multiply inside the outer expectation by any bounded function of the conditioning record. The inner product with $`\widetilde g`$ equals the squared residual norm. By Cauchy–Schwarz the latter is bounded in the limit by twice the bound on $g$ times the approximation error. Letting the error decrease proves that residual norm tends to zero. Conditioning further on $Y$ contracts the error, as the masks outside the panel are independent given $`X,Y_D,W_{D^c}`$. This proves 2.

For 3, the target marginal of $`Y_D`$ given the input is the reference because the panel is proper and selected by the input alone. The conditional target mean of parity is exactly $`m_D`$ by the projection formula, so it lies in $`[-1,1]`$. Alice draws the panel observations through their reference rows. She sends the panel locations, these letters, one input bit at a fixed remaining position and one sampled sign of mean $`m_D`$. Bob keeps his other observations, forcing the requested parity on the remaining pivot by setting its status and sampling a fresh crossover on reveal. This implements density $`1+\chi m_D`$ and the stated length, sublinear by the binary entropy bound. This transfer accounts for communication only. There is no computation guarantee on finding the approximation or evaluating $`m_D`$. The reverse implication to 1 is immediate.

## Lifting to hidden scores

Write $`v_\theta(x,y)`$ for the doubly centered single-site score of [the parent](j20-coins-untagged.md#hidden-scores-and-edited-sites). For sign $a$ put $`u_a=v_\theta`$ with $`\theta_x=\mathbf 1_{\{x=a\}}/\sqrt{1-\rho^2}`$. Define

```math
v_e(X_e,Y_e)=\sum_{a\in\{\pm1\}^e} c_e(a)\prod_{i\in e}u_{a_i}(X_i,Y_i), \qquad V=\frac1{\sqrt n}\sum_e v_e .
```

For each **fixed** menu entry, each edge score is bounded, centered given either side of its edge, and averages to the corresponding summand of (1) over the masks given $X,W$. Distinct edge scores are orthogonal under the reference, since one contains a site absent from the other and its one-site factor has mean zero. Write $`d_e=\mathbb E_P v_e^2`$ for the fixed-entry second moments, evaluated before input selection, and $`v=n^{-1}\sum_e d_e`$. All variance parameters below use this convention.

We need the following transfer of [SYNTH (1)](j20-synth-directions.md#selection-theorem) at `982cda858`, with the parties swapped. For any permitted conversation, including additional sublinear messages, let $T$ be its transcript and include the chosen menu index. For each fixed real $t$,

```math
\mathbb E\left|\mathbb E[e^{\mathrm i t V}\mid X,T]-e^{-t^2v/2}\right|\to0 .\qquad (3)
```

We prove this for overlaps. For disjoint edges, regard each edge as a single letter pair and fill out to maximum size with fresh independent pairs. Unused sites can be singleton groups, also padded. Pad the number of groups to $n$ by unused dummy groups. Each group now has the same fixed strictly positive product law. Alice knows her padded word and can select from the original menu. The selection theorem and conditional averaging give (3) since the score vanishes on dummy groups. The bound holds uniformly over deterministic disjoint subfamilies, by applying the same theorem along any sequence of choices.

### Random disjoint subfamilies

We use an elementary bounded-dependence calculation. For $`O(n)`$ centered bounded terms each a function of independent base variables, suppose each term shares variables with only a bounded number of others. The sum divided by $`\sqrt n`$ has characteristic function within $`o(1)`$ of that of a centered Gaussian of the same variance, uniformly for fixed bounds and frequency. Indeed the cumulant of order $j$ vanishes on disconnected tuples by independence, is bounded for each fixed $j$, and there are $`O_j(n)`$ connected ordered tuples including repeats by growing a spanning tree. Thus normalized cumulants of order above two vanish. Along any subsequence where the variance converges, all moments converge to the Gaussian ones, including the zero-variance case, and the Gaussian is moment determinate. This also bounds each fixed moment uniformly. Compare [Féray, v3, Theorem 4.11 and Section 4.5](https://arxiv.org/pdf/1605.03836v3#page=16) for more general normality criteria. Here we use the elementary bounded case conditionally, without requiring a variance lower bound.

Mark every edge independently with a fair bit, independently of all data. Retain an edge only if it is marked and no intersecting neighbor is marked. Its probability $`p_e`$ is bounded away from zero. Set $`L_e=\mathbf1_{\{\text{retained}\}}/p_e`$. These random variables have mean one, with a bounded dependency graph on the edges. The retained edges are disjoint.

Apply the disjoint case for each fixed outcome of the marks to $`V_L=n^{-1/2}\sum_e L_e v_e`$. Average over marks. Write $`\mathbb E_L`$ for this average. The corresponding comparison variance $`v_L=n^{-1}\sum_e L_e^2 d_e`$ differs in first mean from $`v+\tau`$ by $`o(1)`$, where

```math
\tau=\frac1n\sum_e (p_e^{-1}-1)d_e .
```

Indeed conditional on the index its variance over the fresh marks is $`O(1/n)`$. On the other hand, given the original data, $`V_L-V`$ is a sum of centered terms in the marks. The bounded-dependence calculation gives

```math
\mathbb E_L e^{\mathrm i t V_L} =e^{\mathrm i t V}\exp(-t^2 H/2)+o(1),\qquad H=\frac1n\sum_{e,f}\mathrm{Cov}_L(L_e,L_f)v_e v_f .
```

For a fixed index the expectation of $H$ under fresh data is $`\tau`$ by orthogonality. Only a bounded number of terms in the double sum per edge are nonzero. Changing one reference site therefore changes $H$ by $`O(1/n)`$. Bounded differences gives exponentially small tails at any fixed tolerance. Union over the subexponential menu proves $`H-\tau\to0`$ in first mean even after selection by $X$. The marks were independent of $T$, and $`\tau`$ is known from the index. The two comparisons give (3) after dividing by $`e^{-t^2\tau/2}`$, uniformly bounded away from zero. This step would fail for an arbitrary input-selected graph without a common bounded-degree set of candidate edges, since the disjoint grouping for the selection theorem was fixed independently of the input.

## Returning to the report and the panel

Write $`Z'`$ for the actual simulated report. The [edit argument](j20-coins-untagged.md#hidden-scores-and-edited-sites) gives $`o(n)`$ changed sites in probability because the empirical input-report score uniquely favors copying each observation. Append these sites to the transcript and send old and new letters on **every edge touching an edit**. There are only a constant times as many affected sites as edits. Use a sublinear truncation threshold and a failure flag as in the parent. Also send the panel identities, the simulated panel letters and parity. Off overflow the score difference $`V(X,Z')-V(X,Y)`$ can now be computed from $X,T$. Apply (3) with this augmented transcript. Deleting all summands meeting one fixed site changes $V$ by $`O(n^{-1/2})`$, so the target and the reference characteristic functions differ by $`o(1)`$ by proper projections. As in the parent, comparing the real part of the shifted characteristic function with the reference for every fixed frequency forces the shift to vanish in probability.

Multiply (3) at frequency one by the reported parity and any bounded function of the input and reported panel letters. Use the negligible shift and the TV guarantee, then condition on $`X,Y_D`$. The target and reference agree on this record. Under the reference, parity times the exponential has conditional expectation $`O(n^{-1/2})`$ by deleting terms touching one off-panel site and averaging its independent mask bit. The perturbation in the density cancels the parity. Hence

```math
\mathbb E_P\left| \mathbb E_P[g_X(W)e^{\mathrm i V}\mid X,Y_D]-m_D e^{-v/2} \right|\to0 .
```

Since the score avoids the panel, under the reference it is conditionally independent of $`Y_D`$ given $X$. Thus (3) allows us to replace $`m_D e^{-v/2}`$ by the conditional expectation of $`m_D e^{\mathrm i V}`$ in this estimate.

Lastly, conditional on $`X,W,Y_D`$, the average of $V$ over the other masks is $M$. The centered difference is again a normalized sum with bounded dependency graph and conditional variance $K$ bounded uniformly. Thus the mask average of the exponential equals $`e^{\mathrm i M}e^{-K/2}+o(1)`$. Given $X$, the variance $K$ is a sum divided by $n$ of bounded local functions of $`W_{D^c}`$, since disjoint edges have independent masks. Its conditional variance is $`O(1/n)`$. We may replace it by $`\mathbb E[K\mid X]`$ in first mean. Removing the resulting positive input factor proves (2). All polynomial tests follow by finite differences and polarization, using the bounded conditional moments of (1) supplied by the same bounded-dependence calculation.

## Two controls

**Cycle.** Take $M$ to be $`n^{-1/2}\sum_i\xi_i\xi_{i+1}`$ with cyclic indices and set $`g_X(W)=\tfrac12\mathrm{sign}(M)`$, zero on ties. This gives a valid perturbation by the extension formula. Without a panel, (2) with the polynomial test $M$ fails because $`\mathbb E[M\mid X]=0`$ and $`\mathbb E|M|\to\sqrt{2/\pi}`$. Indeed the edge products have variance one and vanish in cross expectation for distinct edges. The bounded-dependence calculation applies given each input. In contrast, every test in [the earlier (3)](j20-coins-untagged.md#necessary-condition-without-symmetry) passes. Conditional on the input, a finite collection of the earlier linear sums has zero covariance with $M$. Along any sequence of inputs with convergent covariance matrices the joint limit is Gaussian by the same calculation applied to every linear combination. Its cycle coordinate is a standard normal independent of the other coordinates. Sign is continuous away from zero, and the uniform higher moments justify polynomial tests as well. Compactness of the covariance range makes this argument uniform in the inputs and their menu choices.

**Panel.** For $`g_x(w)=w_1/2`$ the panel consisting of site one suffices exactly. Here $`m_D`$ equals half its displayed label on reveal and $`\rho x_1/2`$ on blank. A correction by input-only parity would lose a nonvanishing amount on reveal. The panel construction keeps the needed dependence using constant communication.

This establishes a transfer from bounded-degree local statistics to an operational communication criterion with a separate sparse representation. It does not imply a computationally efficient algorithm for encoding arbitrary panel dependencies. Arbitrary dense tensors or a large adaptive menu of graphs still fall outside this proof.

[Python](j20-coins-untagged-graph.py) checks the variance decomposition and unbiased thinning on 12288 cells with overlapping edges, 728 lift identities and 96 panel cells. [Lean](j20-coins-untagged-graph.lean) checks inverse inclusion moments, diagonal variance cancellation, the panel probability arithmetic and the last scalar projection bound using `propext`, `Classical.choice` and `Quot.sound`. The probabilistic reductions and limiting arguments are handwritten. Independent review and priority remain open.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-untagged-graph.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-untagged-graph.lean)
```
