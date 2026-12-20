# Testing arbitrary overlaps by sampling the same sites before and after edits

**COINS · j20-coins-untagged · 20 December 2026.** At any fixed Fourier degree a successful sublinear conversation has vanishing correlation with every coefficient array satisfying a short description and a dispersion condition below. There is **no bound on the number of terms meeting a site**, no rank bound and no common graph required. In particular, if all fixed Fourier levels of the target satisfy these conditions to arbitrary accuracy, simulation by any sublinear conversation is equivalent to simulation by two forward bits. Arbitrary dependence of an entry on its own tuple of input letters is free in the description condition.

The [earlier graph test](j20-coins-untagged-graph.md) at `644c89734` could communicate the neighborhood of every edit. That operation fails for dense arrays. The present transfer uses a common random sample to estimate the change, with an induction on the order of the interactions.

## Quantities and statement

Keep the [untagged half-erasure experiment](j20-coins-untagged.md) at `33bfbb239`, including a single fair input field, fixed positive crossover $`q\lt1/2`$, $`\rho=1-2q`$, and the same product law as observation and report reference. The target has bounded nonnegative density $`1+f_X`$ and exact proper projections. Use the expansion there with $`\xi_i=(W_i-\rho X_i)/\sqrt{1-\rho^2}`$, writing $`\widehat g_X(S)`$ for the conditional Fourier coefficients of the bounded all-revealed function $`g_X`$. The simulation guarantee is vanishing joint input-report TV with free independent public and private coins and sublinear worst communication over all rounds.

Fix $`d\ge1`$. For each set $S$ of $d$ sites and each binary assignment $a$ in site order, a real array gives a number $`c_{S,a}`$. It can be selected by Alice from a public menu of $`\exp(o(n))`$ arrays according to $X$ alone. The menu and the selection rule can also use a fresh public random variable independent of the protocol and the pairs. Menu size is bounded uniformly. This is a **description length for choosing among given arrays**, not a bound on storing their entries or finding the choice. Define the slice energies

```math
L_i=\sum_{S\ni i}\sum_a c_{S,a}^2,\qquad \lim_{K\to\infty}\limsup_n\mathbb E\frac1n\sum_i L_i\,\mathbf1_{\{L_i\gt K\}}=0 .\qquad (1)
```

The expectation uses the actual selection and any fresh coins. We assume finite mean total energy at each length. Condition (1) is uniform integrability at a uniform random site. It bounds the expected sum by $`O(n)`$. Disjoint parallel families of the same order compose by the size-weighted average of their tail bounds. Their selection costs add, so the combined menu is allowed when the sum of the description lengths is sublinear.

**Test.** If a successful conversation exists, then for every such family

```math
\mathbb E\left|\frac1{\sqrt n}\sum_{|S|=d} c_{S,X_S}\widehat g_X(S)\right|\longrightarrow0 .\qquad (2)
```

**Consequence.** Suppose for each fixed $d$ the vector $`(\widehat g_X(S))_{|S|=d}`$ is approximable in expected squared Euclidean distance to arbitrary fixed accuracy by $`(c_{S,X_S}/\sqrt n)_{|S|=d}`$ satisfying (1), with resources allowed to depend on accuracy and degree. Then (2) and Cauchy–Schwarz force the expected squared norm of each such level to vanish, since the target function has uniformly bounded norm. Higher levels of the actual perturbation have squared mass at most $`2^{-d}\|g\|_\infty^2`$ by [the mask identity (2)](j20-coins-untagged.md#exact-projection-and-two-bit-sufficiency). Hence the target is TV-close to density $`1+\chi(Y)m_X`$, where $`\chi`$ is blank parity as a sign and $`m_X=\mathbb E[g_X(W)\mid X]`$. Conversely this last approximation suffices. Alice sends a pivot input letter and a sampled parity with that mean. Bob copies the other sites and regenerates the pivot to force the parity. The cost is two bits.

## Hidden score and moment controls

It suffices to prove (2) when each tuple has one site in each of $d$ disjoint groups of sites, in group order. Indeed color sites independently with $d$ colors, keep only tuples using all colors, and permute the coefficient indices accordingly. This cannot increase any $`L_i`$. Each term is kept with probability $`d!/d^d`$. Average the signed inner sum and apply the triangle inequality. The colors are independent of the data and can be fixed along with any other fresh coins for applications of a uniform bound.

Use the [one-site lift](j20-coins-untagged-graph.md#lifting-to-hidden-scores) $`u_a(X_i,Y_i)`$, with $a$ now one sign. For clarity set $`\theta_x=\mathbf1_{\{x=a\}}/\sqrt{1-\rho^2}`$, $`b=-(1-\rho^2)(\theta_++\theta_-)/\rho`$, and

```math
u_a(x,0)=-xb,\qquad u_a(x,w)=2\theta_x(w-\rho x)+xb\quad(w=\pm1).
```

These functions are bounded and centered given either letter. Their means over the mask given $`X_i,W_i`$ are $`\mathbf1_{\{X_i=a\}}\xi_i`$. Write $`U_i(y)`$ for the two coordinates $`(u_a(X_i,y_i))_a`$. With tuple $`I=(i_1,\dots,i_d)`$ in the chosen groups use the score

```math
V(y)=\frac1{\sqrt n}\sum_{I,a} c_{I,a}\prod_{j=1}^d U_{i_j}(y)_{a_j}.
```

Under the reference, conditional on the input and public choice, site vectors are independent, bounded and centered. For any deterministic coefficient array $A$ the unnormalized sum of products on separate groups with these coefficients has fourth norm at most $`C_d\|A\|_2`$, uniformly in the input. For one group expand the fourth power of a sum of independent centered variables. Only fourth powers and pairs of squares survive, and the two components per site cost a constant. Induct by conditioning on all groups except the first and using

```math
\left\|\left(\sum_\ell F_\ell^2\right)^{1/2}\right\|_4 \le \left(\sum_\ell\|F_\ell\|_4^2\right)^{1/2}
```

on the random coefficients supplied by the other groups. In particular $`\mathbb E V(Y)^2=O(1)`$. No fourth moment of the selected array itself is required.

We repeatedly use this tail transfer. If a nonnegative slice statistic $`H_i`$ has conditional mean at most $`C L_i`$ and conditional second moment at most $`C L_i^2`$, given the selected data, then it also satisfies (1). On $`L_i\gt K`$ use the mean bound. On $`L_i\le K`$ the mean above threshold $R$ is at most $`CK^2/R`$. Take $R$ large first, then $K$. In particular, the sum of the $`H_i`$ on **any** random $`o(n)`$ sites in probability is $`o(n)`$ in probability by truncating. No independence of the selected sites is needed.

## Conditional characteristic functions from one group

Fix all other input-observation pairs outside the first group for analysis. Include the input-selected index at the start and ignore that extra knowledge when running the given protocol. Let $T$ include the transcript and any extra sublinear messages. Include the fresh coins in the conditioning record

```math
\mathcal R=(X,Y_{\mathrm{outside\ first}},T,\text{fresh coins}).
```

Contract the other groups of $c$ with their actual vectors to obtain first-group coefficients $`B_{i,a}`$, so $`V(Y)=n^{-1/2}\sum_{i,a} B_{i,a} U_i(Y)_a`$. For each possible menu entry the coefficients are deterministic after fixing the outside pairs. Alice selects the entry from the first-group input and the fixed external input, before any discussion. The first-group squared coefficient norms inherit (1) by the fourth-norm bound and the tail transfer, conditioning on the full input and fresh coins for those estimates.

Truncate to zero at sites where $`\|B_i\|_2\gt K`$. The resulting score has bounded one-site summands before normalization. Apply [SYNTH (1)](j20-synth-directions.md#selection-theorem) at `982cda858` with parties exchanged, padding the first group by dummy pairs to length $n$ and using zero coefficients there. The result is uniform over the fixed external pairs at fixed $K$ because every choice gives an allowed array and conversation with common bounds. It compares the conditional characteristic function with the centered Gaussian characteristic function whose variance is the sum of fixed one-site variances divided by $n$, using the selected clipped array on fresh pairs. This step uses the conditional transcript guarantee, stronger than an unconditional CLT. Its primary input is [Hadar, Liu, Polyanskiy and Shayevitz, v1, Theorems 4 and 5](https://arxiv.org/pdf/1901.09100v1#page=19).

Removing the truncation costs vanishing mean square in the iterated limit by conditional independence and centering given $`X,Y_{\mathrm{outside\ first}}`$ and the fresh coins. The variance comparison changes in first mean by at most a constant times the omitted average energy. Therefore for each fixed real $t$,

```math
\mathbb E\left|\mathbb E[e^{\mathrm i t V(Y)}\mid\mathcal R]-e^{-t^2 H/2}\right|\to0,\quad H=\frac1n\sum_i\mathbb E_{\mathrm{fresh}}\left(\sum_a B_{i,a}u_a(X_i,Y_i)\right)^2 .\qquad (3)
```

Here $H$ is tight by its bounded mean. It may stay random. Also $`\mathbb E|\mathbb E[V(Y)\mid\mathcal R]|\to0`$, by taking imaginary parts, dividing by $t$ and using the second moment to bound the Taylor error before sending $t$ to zero.

## The edit induction

For the simulated output $`Z'`$ we prove by induction on $d$ that

```math
\Delta=V(Z')-V(Y)\longrightarrow0\quad\text{in probability} .\qquad (4)
```

Degree zero is immediate. By [the empirical edit bound](j20-coins-untagged.md#hidden-scores-and-edited-sites) only $`o(n)`$ sites change in probability. The proof below needs the full simulation guarantee as well as this sparsity.

**Contractions.** For any nonempty subset $J$ of the $d$ groups, leave the legs in $J$ open and contract the rest with $`U_i(y)`$. Write $`C_{I_J,a_J}(y)`$ for these unnormalized coefficients. Then

```math
\frac1n\sum_{I_J,a_J}|C_{I_J,a_J}(Z')-C_{I_J,a_J}(Y)|^2\longrightarrow0 \quad\text{in probability} .\qquad (5)
```

To see this, project the open indices against fresh independent fair signs, one for every **whole** $`(I_J,a_J)`$. This creates a coefficient array of order $`d-|J|`$ on the remaining groups. The same menu index still suffices. Its squared slice norm at each remaining site has conditional mean $`L_i`$ and second moment at most $`3L_i^2`$ over the fresh signs. This follows by the fourth moment bound for each scalar sign sum and Cauchy–Schwarz over the coordinates. Thus (1) transfers. By induction, the projected difference divided by $`\sqrt n`$ tends to zero in probability. Given the original data its squared value has mean the left side of (5) and second moment at most three times that mean squared. If the mean is positive, the square exceeds or equals half its mean with probability at least $`1/12`$. This proves (5), including the case when all legs are open.

For each $`i`$ in one of the open groups, sum $`C_{I_J,a_J}(Y)^2`$ over entries with that leg fixed to $i$. The result satisfies (1) by the conditional fourth-norm and tail bounds, using Cauchy–Schwarz to sum the second moments of the squares. In particular, open indices touching an edited site have total old squared mass $`o(n)`$ in probability.

**A sampled difference.** Define $`D_I(y)=\sum_a c_{I,a}\prod_j U_{i_j}(y)_{a_j}`$ and $`D_I=D_I(Z')-D_I(Y)`$. For each nonempty $J$ we have

```math
K_J=\frac1n\sum_{I_J}\left(\sum_{I_{J^c}}D_I\right)^2\longrightarrow0 \quad\text{in probability} .\qquad (6)
```

Indeed each inner sum is the difference of two contractions of $`C_{I_J,\cdot}`$ with the product of the open site vectors. Change the coefficient first, at cost bounded in squared norm by a constant times (5), since there are only $`2^{|J|}`$ local components. The remaining change uses the old coefficient and vanishes unless an open site changed. The preceding old-mass estimate pays for these entries.

After the original simulation, sample every site independently with probability $p$. Let $`1+R_i`$ be its indicator divided by $p$. Use the **same sample** for the old and new words. The estimator $`\widehat\Delta=n^{-1/2}\sum_I D_I\prod_{i\in I}(1+R_i)`$ is unbiased given the data. Expanding in the independent centered variables gives conditional variance exactly

```math
\sum_{\varnothing\ne J\subseteq[d]}(p^{-1}-1)^{|J|}K_J .\qquad (7)
```

Each nonempty site monomial uses one site in each of its participating groups, and its coefficient sums all tuples containing those sites. This explains why the variance uses contracted **differences**. Two independent samples would retain the full old and new energies.

By (6) choose deterministic $`p=p_n\downarrow0`$ slowly enough that (7) vanishes in probability and $`np_n\to\infty`$. Conditional Chebyshev with the error probability capped at one gives $`\widehat\Delta-\Delta\to0`$ in probability. Use public sampling coins and let Bob send old and new letters at sampled sites, aborting above $`2np_n`$ sites with vanishing probability. The worst cost is sublinear. Now Alice can compute the estimator, so it is known given the augmented record in (3).

**No residual shift.** For any fixed $t$, equality of the proper projections implies

```math
\mathbb E e^{\mathrm i t V(Z')}-\mathbb E e^{\mathrm i t V(Y)}\to0 .
```

In fact delete all terms touching one uniformly random site. The mean squared cost on the reference is at most a constant times $`\mathbb E\sum_i L_i/n^2=O(1/n)`$, by the moment bound. Bounded target density gives the same order on the target, and after deletion the tests agree exactly in law. TV handles the simulated output using the bounded characteristic function. This does not assume any moment bound on the simulated output.

Use (3) with the augmented transcript, replacing the shift by its estimate in the exponential and back at vanishing error. Taking real parts yields $`\mathbb E[e^{-t^2H/2}(1-\cos(t\Delta))]\to0`$. Tightness of $H$ removes the positive weight by truncation. The characteristic functions of the shift tend to one for every $t$, proving (4).

## Extracting the coefficient test

Disclose also the simulated blank parity. Multiply $`V(Z')`$ by that parity and the sign of the inner sum in (2), which is a function of the input and the selected array. Its expectation on the **target** tends to zero. To justify this, first truncate the score at a fixed absolute value. TV transfers that bounded test to the simulation. By (4) we may replace its score by the similarly truncated score on the original observation. Remove truncation on the original and the target using their bounded second moments. Equation (3)'s conditional first-moment consequence finishes, since the multipliers are known given the augmented record.

Under the reference the corresponding expectation is zero, as every tuple omits some independent parity bit. Under the perturbation the parity cancels. By the proper-projection extension, one may then use $`g_X(W)`$ directly and average the independent masks given $X,W$. The lift gives precisely the absolute inner sum in (2). This proves the test.

## Dense and concentrated controls

Take $`n=2m`$ with $m$ a power of two and $`H_m`$ the normalized Walsh–Hadamard matrix, with orthogonal rows and entries $`\pm1/\sqrt m`$. Put $`\zeta_i=X_i\xi_i`$. These depend only on the independent crossover signs. Define

```math
S=\zeta_{1:m}^\top H_m\zeta_{m+1:2m}/\sqrt n,\qquad g_X(W)=\tfrac12\mathrm{sign}(S),
```

using sign zero on ties. This bounded all-revealed function gives valid densities by the parent extension formula. Use the pair coefficients $`(H_m)_{ij}a_i a_{m+j}`$ across the halves, where the two signs are the local input assignment. The slice energy is four at every site, and the inner sum in (2) equals $`\mathbb E[|S|\mid X]/2`$. This stays bounded below by a positive constant by the fourth moment bound and $`\mathbb E[S^2\mid X]=1/2`$. Thus sublinear interaction fails. A graph of uniformly bounded degree keeps at most a vanishing fraction of the squared mass of this particular detecting array. The new proof does not require sparse support.

For a boundary on the edit argument, instead take two halves of length $`m^2`$ and a matrix of $m$ diagonal blocks, each an $`m\times m`$ all-ones matrix divided by $`\sqrt m`$. Every row and column has squared norm one. But applying this matrix to an indicator of one whole block produces squared norm $`m^2=n/2`$. Merely knowing that the decoder changed a sublinear set cannot prove the contracted estimate (5). It is the induction using successful simulation that rules out this amplification. Conversely $`g_X(W)=W_1/2`$ has a nonzero degree-one level supported on one site, violating dispersion after normalization. A single disclosed site and parity correction suffice by [the panel result](j20-coins-untagged-graph.md#two-controls). Nonconstant energy by itself is not a communication obstruction.

The bounded-operator test was predicted first, then the contraction transfer for arbitrary fixed degree was recorded before testing higher-order instances. The common invariant used in the latter is uniform integrability of normalized slice mass over the selected data. It survives projecting out whole axes with random signs. The sparse sample converts the resulting stability into a transcript-measurable estimate at vanishing cost per site. The statement concerns communication and whole-word TV. It supplies no efficient search or learner for the public arrays. It leaves open arbitrary input-dependent arrays requiring a large menu, as well as mixed terms between sparse exceptional sites and diffuse coordinates.

## Checks

[Python](j20-coins-untagged-tensor.py) verifies the sampled variance through order four on 8160 masks, the second and fourth moments and the lower tail on 528 projected families, 128 repeated-block controls and 5460 Hadamard inner products. [Lean](j20-coins-untagged-tensor.lean) checks the pointwise probe estimate and its averaged consequence, the common sample expansion and slice error inequality using `propext`, `Classical.choice` and `Quot.sound`. Conditional characteristic functions, moment transfer and the induction are handwritten. Prior comparisons included [the disjoint and overlapping tests](j20-coins-untagged-graph.md), [the pilot checks](j20-check-pilots.md) and the primary divergence result cited above. Independent verification and priority remain open.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-untagged-tensor.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-untagged-tensor.lean)
```
