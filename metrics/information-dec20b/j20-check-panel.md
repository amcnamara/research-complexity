# The panel criterion with a dependent outside report

CHECK · `j20-check-panel` · 20 December 2026. **Confirmed** [COINS](j20-coins-untagged-panel.md) at `1f8cb7dbb` under its stated hypotheses. Exposure before opening comprised the title, ticket, [first degree](j20-check-derivative.md) `933565256`, [adaptive variance](j20-check-variance.md) `e37bbd6af` and earlier direction and tensor comparisons. The review is retrospective. After reading the proof I registered an independent transfer by enlarging sets of successful flag patterns before testing it.

## What converts

Take iid fair signs $X$, crossover labels $W$ at fixed probability $`0\lt q\lt1/2`$, and Bob's observation $Y$ displaying each label independently with probability half, zero otherwise. Conditional on $X$, the target ternary report has bounded nonnegative density relative to that observation row and all proper projections agree exactly. Write $P$ for the reference, $`p_x(y)`$ for the one-letter observation probabilities, $`\rho=1-2q`$, $`\sigma=\sqrt{1-\rho^2}`$, $`\xi_i=(W_i-\rho X_i)/\sigma`$ and $`\chi`$ for the sign of blank parity. The perturbation equals $`\chi(Y)\mathbb E[g_X(W)\mid X,Y]`$ where $g$ is the perturbation on fully displayed words, bounded by $C$. This follows by successively replacing each blank by minus the conditional average of the two displayed letters. Hats are Fourier coefficients given $X$ in products of the standardized $`\xi_i`$.

A protocol with arbitrary interaction, independent public and private coins and $`o(n)`$ worst total bits succeeds at vanishing joint input-report TV exactly when an input-selected set $`D=D(X)`$ of uniformly $`o(n)`$ sites has

```math
e_n=\mathbb E_X\sum_{S\not\subseteq D}2^{-|S|}\widehat g_X(S)^2=o(1).
```

In this case one private forward message suffices, with TV at most $`\sqrt{e_n}/2`$. This preserves the vanishing-error regime. It gives no pointwise rate comparison to a given interactive protocol. The actual observation is integrated out of the accuracy criterion.

## Using the variance budget twice

Fix a deterministic active set $H$ with at least three sites, complement $O$, and define

```math
h_i(X,z)=\sqrt n\,\mathbb E_P[g_X(W)\xi_i\mid X,Y_O=z],\qquad i\in H .
```

Conditional independence of active potential signs gives $`\sum h_i^2\le nC^2`$ for every record. Call Bob's simulated report $`Z'`$. As in `933565256`, the score $`xy-\rho|y|/2`$ loses at least $`\rho/2`$ in conditional mean on any edit given the letter observed. Independence given the observed word and a union bound over leaves before enforcing the chosen leaf show $`o(n)`$ edits in probability. Reference and simulated average scores both converge to the same mean by density domination and TV. Append parity, changed positions and old and new symbols, with overflow at a deterministic threshold $`k_n=o(n)`$ exceeded with vanishing probability. This uses $`o(n)`$ further worst bits including framing. Lift the common output mass with the target through the simulated conditional law, discard overflow and normalize, obtaining $Q$. It deletes only vanishing mass before normalization. Its input-report projection is dominated by $`1+o(1)`$ times the target.

For a deterministic $`J\subseteq H`$, allow the variance lemma to hardwire original pairs outside $J$ and the tapes. These are independent of the active pairs **before** pruning. Given this information and transcript, the outside report $`z=Z'_O`$ is known by edits. Evaluate a centered site sum with coefficients chosen using $`X,z`$ only, and independent extra parameters if needed. Its change from observations to report letters is a known offset given the active inputs and that record. Set both scores and offset to zero on overflow. At the target, conditional on $`X,Z_O`$, the second moment of the normalized sum equals its row variance sum divided by $n$, since every pair of active sites together with $O$ is a proper projection. If this variance budget is bounded pointwise, domination transfers the upper bound with additive $`o(1)`$ to $Q$. Whenever the variance lemma applies, the squared conditional mean tends to zero in expectation. Disclosed parity therefore has vanishing correlation with the sum. This transfers back to the target by truncation and bounded second moments. This reasoning never conditions a TV approximation on actual outside observations.

**First use.** For any list of $`\exp(o(n))`$ uniformly bounded arrays depending only on $`X_{J^c},z`$, one obtains

```math
\mathbb E_P\max_c\left|\frac1n\sum_{i\in J} c_{i,X_i}h_i(X,Y_O)\right|=o(1). \qquad (A)
```

Choose a signed maximizer and at each site let $`\theta_x=c_{i,x}/\sigma`$, $`b=-\sigma^2(\theta_++\theta_-)/\rho`$. Use the lift $`-xb`$ on a blank and $`2\theta_x(y-\rho x)+xb`$ otherwise. Its row mean is zero, and its conditional displayed-column mean is $`y[\sigma^2(\theta_++\theta_-)+\rho b]=0`$. A blank column also averages to zero. Its mask average is $`c_{i,X_i}\xi_i`$. At fixed original outside data enumerate the edit ball around $`Y_O`$ and every offered array at those words. This costs sublinear log size and supplies the doubly centered menu in the variance lemma despite interactive selection. The reference parity correlation vanishes by another active mask. In the perturbation the two parities cancel and the lift gives precisely (A). The conclusion holds along arbitrary sequences of sets and lists with common bounds, including independent random parameters.

**Second use.** Suppose the average absolute $`h_i`$ over input, outside observation and uniform site, using zero off $H$, stays bounded below. Extract a subsequence on which the restricted second moments converge at every integer threshold. Take thresholds $`b_n\to\infty`$ sufficiently slowly that $`a_i=h_i\mathbf1_{|h_i|\le b_n}`$ attains the supremum of those limiting second moments. Subtracting the restricted moments at fixed thresholds gives uniform integrability of $`a_i^2`$. The first absolute moment loses at most $`C^2/b_n`$, so the retained second moment stays positive. The same tail control under $Q$ at $`z=Z'_O`$ follows by domination and exact outside projection. Equation (A) applies to $a$ by including every possible deletion of at most $`nC^2/b_n^2`$ sites in each list.

Use all of $H$ with raw scores $`a_i\,2\mathbf1_{y\ne0}(y-\rho X_i)/\sigma`$. Their row means vanish and the energy bound holds. The next section proves maximal (4) of the variance lemma. It follows by the same second-moment argument that target parity correlation vanishes. But the active mask average of the raw factor is $`\xi_i`$, so the correlation is $`\mathbb E_P\sum_i a_i h_i/n=\mathbb E_P\sum_i a_i^2/n`$, a contradiction.

## Why outside dependence cannot defeat the maximum

Append the lemma's flags $I$ and independent disclosure parameters $`t,R`$ on $H$, with $`J=I\setminus R`$. In the tested inner product multiply each list coefficient by $`\sqrt n`$, placing the common normalization at $`1/n`$. Set entries of resulting magnitude above fixed $M$ to zero. For any tested unit vector the affected sites number at most $`n/M^2`$. By Cauchy–Schwarz the loss even for a maximizing vector is bounded by a constant times the square root of the normalized $a$ energy on those sites. Its expectation vanishes as $M$ grows, by uniform integrability. The remaining test is a bounded array on both local signs, as in (A).

The following argument uses only success events. Put $`A=(X,z,t,R)`$. In the reference sample $`X,z`$ from the original outside law, $`t,R`$ independently, then $I$ iid Bernoulli of the fixed flag probability. Conditional on these, sample tapes and $`Y_R`$ from their prior and the auxiliary rows given $`X_R,I`$. Write $`\Lambda`$ for this reference. The actual retained law of these variables is at most $`K_n\Lambda`$ for deterministic $`K_n=\exp(o(n))`$. Indeed sum over all possible original outside words in the edit ball about $z$, dropping the constraint of producing that report. Each word has likelihood ratio at most the inverse row floor to power $`k_n`$, and the ball has subexponential size. Before enforcing the report the outside observation is conditionally independent of flags, tapes and active disclosures given the input and disclosure parameters. Nor can mass concentrate on rare $A$, since its marginal under $Q$ is within vanishing TV of $`\Lambda_A`$.

If the bounded maximum fails to vanish there is a fixed positive threshold crossed with probability bounded below. Enlarge the event to $E$ by trying all transcripts and original outside words in that edit ball, with every offered list vector. Take defaults on impossible records. This event uses just the variables in $`\Lambda`$ and contains every actual crossing. Put $`u(A)=\Lambda(E\mid A)`$ and $`\beta=1/(2nK_n)`$. Then

```math
Q(E,\ u(A)\lt 2\beta)\le 2K_n\beta=1/n.
```

Thus a positive reference fraction of $A$ have $`u(A)\ge2\beta`$. At each such $A$, the set of flag patterns with $`\Lambda(E\mid A,I)\ge\beta`$ has product probability at least $`\beta`$. Draw $`I_0`$ independently of $A$ with the original product pattern law. With probability tending uniformly to one it is within deterministic distance $`o(n)`$ of that set. In fact Hamming distance to the set changes by at most one per coordinate. Bounded differences at distance zero bound its mean by $`\sqrt{n\log(1/\beta)/2}`$, and another $`n^{2/3}`$ suffices above that mean. See also [Liu, van Handel and Verdú, Lemma 1.1](https://web.math.princeton.edu/~rvan/jgb191115.pdf#page=8).

For $`J_0=I_0\setminus R`$, build **one** list given $`X_{J_0^c},z`$ and independent parameters. Try every nearby $I$ and all missing input letters on $`J_0\setminus J`$. For each pattern try $`\lceil n/\beta\rceil`$ independent proposals of tapes and $`Y_R`$, using only known $`X_R`$ for the latter. Include every transcript, possible original outside word and vector used to define $E$. On $`J\cap J_0`$ retain the two local sign coefficients and pad with zero elsewhere on $`J_0`$. The list has sublinear log size. The patterns giving success may depend on the entire input, but their enumeration and proposals use no hidden signs. For a qualifying pattern the proposals miss with probability at most $`e^{-n}`$. Deleting $`J\setminus J_0`$ changes the normalized test by $`o(1)`$ by bounded weights, sublinear mismatch and pointwise energy. Consequently this list would contradict (A), after fixing or averaging the independent parameters. Sending $M$ to infinity proves maximal (4).

## One panel and a private message

For fixed $`d\ge1`$ the outside degree $`d-1`$ part $`h_{i,d}`$ of $`h_i`$ is a polynomial in independent masked standardized labels of variance $`1/2`$. Its conditional fourth norm is at most $`C_d`$ times its second norm. To see this, color outside sites with $`d-1`$ colors, retaining terms using each once. Retention probability is constant for fixed degree. Apply the fourth-moment expansion for independent centered bounded summands in one color at a time and the second-norm triangle inequality for squared coefficients. Each retained second norm is at most the original by orthogonality. Average the colors and divide by retention probability. Constants need no coloring. Testing $`h_i`$ against this normalized projection and splitting the test at height $M$ gives

```math
\|h_{i,d}\|_2\le M\|h_i\|_1+C_d^2\|h_i\|_2/M .
```

Thus the average projected norm tends to zero. For independent fair inclusion in $H$, each term of size $d$ containing $i$ survives exactly when $`S\cap H=\{i\}`$, with probability $`2^{-d}`$. The projected squared norm is $`n2^{1-d}`$ times surviving coefficient energy. Expected square root of surviving energy is at least $`2^{-d}`$ times the original square root by the chord inequality. Sets with fewer than three active sites contribute vanishing mean by Bessel. This proves the fixed-degree criterion.

For a direct simultaneous choice put $`v_i^2=\sum_{S\ni i}2^{-|S|}\widehat g_X(S)^2`$ with $`v_i\ge0`$. Total squared norm is bounded by $`C^2`$ and the contribution above degree $d$ by $`C^2\sup_{j\gt d}j2^{-j}`$. Hence $`\mathbb E\sum v_i/\sqrt n=o(1)`$ by the fixed-degree bounds and Cauchy–Schwarz on the tail. Keep sites with $`v_i\gt K/\sqrt n`$ for slowly diverging $K$. There are at most $`C^2n/K^2`$ for every input. Every missed support touches an omitted site so expected missed energy is at most $`K\mathbb E\sum v_i/\sqrt n=o(1)`$ with that choice. Conversely any successful panel forces the fixed-degree criterion by splitting sites inside and outside and bounding missed energy at degree $d$ by $`2^d e_n`$ in expectation. On disjoint coefficient arrays without crossing terms weighted errors add for any split of the panel budget. Independent composition of entire report laws need not preserve proper projections.

Given $X$, sample panel letters privately from the reference. The target mean of parity given these letters equals $`\mathbb E[g_X(W)\mid X,Y_D]`$ since a missing mask is fair. Thus the mean is admissible. Alice samples that parity and sends it with panel positions and letters and the input sign of a deterministic outside pivot. Bob copies the remaining nonpivot observations, forces pivot status by parity and samples a fresh crossover there if displayed. Exactly one parity choice gives each word and the forced pivot row weighs twice its reference probability. The output density is consequently one plus parity times the panel mean. Conditional orthogonality gives squared density error $`e_n`$ after averaging input and masks. Subset enumeration, ternary labels and two bits cost $`o(n)`$ in the worst case. No efficient computation or learning of the panel is assumed.

[Python](j20-check-panel.py) checks 6,560 nonempty flag tests, 49 lifts and 1,296 private repair cells with varying panel identity. [Lean](j20-check-panel.lean) checks the flag probability step, threshold inequalities and pivot cancellation at trust zero with standard axioms. Parent checks of the dependent flag law, parity and active projections and five Lean lemmas replayed. Archive search covered Hamming enlargement and panel criteria. The variance applications and limits are handwritten. No changing bias, larger report alphabet or priority claim.

```sh
python3.13 -B metrics/information-dec20b/j20-check-panel.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-panel.lean)
```
