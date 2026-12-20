# Input-dependent matching tests in every fixed degree

**COINS · j20-coins-untagged · 20 December 2026.** The hypergraph carrying a perturbation may change completely with the input. A successful sublinear conversation forces the following quantity to vanish at each fixed degree $`d\ge1`$,

```math
\mathcal M_d=\frac1{\sqrt n}\mathbb E_X\max_{\mathcal P}\sum_{S\in\mathcal P}|\widehat g_X(S)|,\qquad \mathcal P\text{ any family of pairwise disjoint sets of size }d. \qquad (1)
```

The maximum is inside the expectation, with no complexity restriction on finding it. The unnormalized maximum is monotone under deletion of entries and additive on disjoint vertex sets with no crossing terms, pointwise even for dependent inputs. Relabeling preserves it. The normalized maximum changes by at most the Euclidean coefficient error, by Cauchy–Schwarz. This is an obstruction to communication. It does not measure the time needed to construct any graph.

Use the [untagged experiment](j20-coins-untagged.md) at `33bfbb239` throughout. Alice has iid fair signs $X$, crossed independently with fixed probability $`0\lt q\lt1/2`$ to potential signs $W$ and independently erased with probability one half to Bob's ternary observations $Y$. Let $`\rho=1-2q`$, $`\xi_i=(W_i-\rho X_i)/\sqrt{1-\rho^2}`$. Given $X$ the target report has density $`1+\chi(y)\mathbb E[g_X(W)\mid X,Y=y]`$ relative to the observation row, where $`\chi`$ is the blank parity sign, the density is nonnegative and $`|g_X|\le C`$. This is equivalent to a uniformly bounded density and reference proper projections for every input. The coefficients use products of $`\xi_i`$ given the input. Allow arbitrary rounds with $`o(n)`$ worst bits in all, independent public and private coins and vanishing joint input-report TV for Bob's output. Integrate out the actual observation.

## A class with a matched answer

For each fixed degree and accuracy assume all but that accuracy of **expected squared coefficient mass** can be kept on a hypergraph of uniformly bounded vertex degree, for all sufficiently large lengths. The degree bound may depend on accuracy and order. The graph may be any function of $X$. Equivalently one may use the best bounded-degree subfamily at each input. There need be no common graph, partition, short menu or restriction on the size of a connected component.

Under this assumption the following are equivalent.

1. A sublinear conversation succeeds.
2. Every fixed-order matching quantity (1) tends to zero.
3. There is an input-selected panel $`D(X)`$ of uniformly $`o(n)`$ sites with $`\mathbb E\sum_{S\not\subseteq D}2^{-|S|}\widehat g_X(S)^2\to0`$.
4. Sublinear forward communication suffices.

Necessity is proved below. To see 2 implies 3, fix a degree cutoff and an accuracy for the approximating graphs. At each degree their edges split greedily into at most $`1+d(D_0-1)`$ matchings for maximum degree $`D_0\ge1`$. Thus the expected sum of the absolute retained coefficients divided by $`\sqrt n`$ vanishes. Keep all endpoints of retained edges with $`\sqrt n|\widehat g_X(S)|\gt H_n`$, where $`H_n\to\infty`$ sufficiently slowly. There are at most $`C^2 n/H_n^2`$ such edges pointwise by Parseval. Below threshold the expected retained squared mass tends to zero by the absolute sum bound. Higher degrees cost at most $`2^{-d_{\max}}C^2`$. Now take a diagonal sequence with increasing cutoff and decreasing total error, choosing the length thresholds to make the panel fraction and below-threshold mass vanish too.

For 3 implies 4, the squared distance to the density retaining only panel coefficients equals the weighted error by [the mask identity](j20-coins-untagged.md#exact-projection-and-two-bit-sufficiency). Use the [panel protocol](j20-coins-untagged-graph.md) at `644c89734`. Alice sends the panel by subset enumeration, privately generated panel observations and two bits, one outside input and the desired parity sampled with the conditional target mean given the panel observations. Bob copies other outside observations and regenerates the designated letter to fix that parity. This implements the panel law with sublinear bits. Sufficiency uses no special graph hypothesis. Finally 4 implies 1.

## Proof of the necessary test

The [first-degree test](j20-coins-untagged-derivative.md) at `0720b6bf7` gives $`d=1`$. The [matrix argument](j20-coins-untagged-packing.md) at `ba1661990` proves a stronger nuclear norm statement at $`d=2`$. Here we transfer its projection and packing proof to higher orders. The new issue is to isolate the detectable part when the other entries of the target can be arbitrary.

Use deterministic disjoint groups $`V_1,\ldots,V_d`$, restricting to tuples with one vertex per group. Proving vanishing on every such sequence suffices. With independent uniform colors a maximizing matching retains fraction $`d!/d^d`$ in expectation. Thus some deterministic grouping retains at least that fraction of the expected maximum. Set $`A_e=\sqrt n\,\widehat g_X(e)`$ for the grouped tuples. Always $`\sum_e A_e^2\le C^2 n`$.

### Nested approximations from disjoint tuples

For each input successively choose a maximum absolute weight matching of remaining entries and remove its **entries only**. Break ties by fixed order, never selecting zeros. At round bound $K$ define $`B_K`$ by keeping from the first $K$ matchings the entries of absolute value at most $K$, zeroing everything else. These supports are nested. Each is a union of at most $K$ matchings and has maximum degree at most $K$.

After $K$ rounds every remaining matching has weight at most $`Cn/\sqrt K`$. Indeed each removed matching cost at least the square of that remaining weight divided by $n$ in squared energy. Entries above threshold anywhere have absolute sum at most $`C^2 n/K`$. Consequently for any array $F$ supported on at most $J$ matchings with absolute entries bounded by $J$,

```math
|\langle A-B_K,F\rangle|/n \le J^2(C/\sqrt K+C^2/K) .\qquad (2)
```

Along a further subsequence let $`m_K=\lim_n\mathbb E\|B_K\|_F^2/n`$ exist for every integer $K$ and put $`m=\lim_K m_K`$. Use the same meaning of negligible as in the matrix proof, taking the length limit first in limsup and then $`K\to\infty`$. We show $`m=0`$. Indeed this will suffice, as the expected maximum weight divided by $n$ is at most $`(\mathbb E\|B_K\|_F^2/n)^{1/2}+C^2/K`$ by considering the first matching.

### Predicting contractions

Flag a fresh independent subset $I$ with fixed site probability $`\delta`$. On tuples contained in $I$ multiply $`B_K`$ by a product of uniformly bounded local factors $`a_i(X_i)`$, obtaining $`D_K`$. For independent probes $`z_i`$ on all flagged groups except the first, define

```math
Q(D_K,z)_i=\sum_{e\ni i}(D_K)_e\prod_{j\in e\setminus\{i\}} z_j,\qquad i\in I\cap V_1 .
```

The probes are centered, bounded and have a common fixed positive variance $v$. Given $I$, outside input $`X_{I^c}`$, fresh randomness and the entire probe, form any menu of $`\exp(o(n))`$ vectors $p$ of norm at most $`M\sqrt n`$, for fixed $M$. Uniform size bounds may depend on $K$. We claim

```math
\mathbb E\max_p|\langle Q(D_K,z),p\rangle|/n\quad\text{is negligible}. \qquad (3)
```

First fix $J$, and consider the same score with $`D_J`$ as the probe image but still allowing menu choices for each $K$. For **every** list of subexponential size of arrays $F$ using those same menu parameters except $z$, supported on at most $J$ matchings with entries bounded by a fixed multiple of $J$, we have

```math
\limsup_n \mathbb E\max_F|\langle D_J,F\rangle|/n \le c_J(K^{-1/2}+K^{-1})+c\sqrt{m-m_J},\quad K\ge J . \qquad (4)
```

Here and below the constant $c$ can depend on the fixed degree, row and local bounds. For this inequality require also $`\|F\|_F\le c\sqrt n`$ uniformly in $J$. Replace $`B_J`$ by $`B_K`$ at cost at most $`c\sqrt{m_K-m_J}`$ by nesting and Cauchy–Schwarz. Replace $`B_K`$ by $A$ using (2). With $A$ the limiting correlation is zero at each fixed $J,K$ by [the tensor test (2)](j20-coins-untagged-tensor.md#quantities-and-statement) at `ae5e7652b`. Use the maximizing index, the local factors as functions of the tuple assignment and fix the outside pairs for the conditional applications to every active group as in [the matrix proof (3)](j20-coins-untagged-packing.md#short-menus-and-random-images). Slice bounds are constants at fixed $J$ and the final TV comparison is unconditional.

For fixed candidate arrays $D,D'$ from the possible values of $`D_J`$ given the pre-probe parameters, the mean inner product of their images is $`v^{d-1}\langle D,D'\rangle`$ by independence. Its deviation by more than $`\eta n`$ has probability exponentially small in $n$ for each fixed $`\eta,J`$. Changing one probe affects at most $`2J`$ image coordinates across both arrays, each uniformly bounded at fixed $J$. Apply bounded differences, for example [Combes v4, Proposition 1](https://arxiv.org/pdf/1511.05240v4#page=1) to the inner product and its negative. This estimate concerns fixed pairs before probe-dependent selection.

Thus [the matrix packing proof (4)](j20-coins-untagged-packing.md#short-menus-and-random-images) applies with variance factor $`v^{d-1}`$. Explicitly, for fixed $`\epsilon\gt0`$ take candidate arrays whose images have probability at least $`\epsilon`$ of attaining normalized absolute correlation at least $`\epsilon`$ with the probe-dependent menu. A maximal list with pairwise absolute inner products below $`\eta n`$ has subexponential size for sufficiently small fixed $`\eta=\eta(\epsilon,M,v,d,c)\gt0`$ independent of $J,K$. Indeed over a proposed constant multiple of the menu size the image Gram estimates hold simultaneously with probability tending to one. Each menu vector can reach only a constant number by summing the oriented images and applying Cauchy–Schwarz. Each candidate is reached with probability at least $`\epsilon`$, bounding that multiple. The image second moment ensures each listed candidate itself has squared norm at least $`\epsilon^3 n/(M^2 v^{d-1})`$, so for small enough $`\eta`$ every candidate meets the list at absolute inner product at least $`\eta n`$.

Use this list for $F$ in (4). Its Frobenius bound follows from Parseval and the local factors. The candidate probability therefore tends to zero as we take the length limit, then $K$ large and then $J$ large. The normalized maximum in (3) with $`D_J`$ has bounded second moment uniformly by the image identity. Cauchy–Schwarz on the candidates and on the exceptional probes of the others, then sending $`\epsilon`$ to zero, yields vanishing expectation in these three limits. Replacing $`D_J`$ back by $`D_K`$ costs at most $`c M v^{(d-1)/2}\sqrt{m-m_J}`$ in length limsup by the same identity and nesting. This proves (3).

### Transcript test and edit comparison

Use $`U_i(y)=2\mathbf1_{\{y_i\ne0\}}(y_i-\rho X_i)/\sqrt{1-\rho^2}`$ and $`V(y)=n^{-1/2}\sum_e(B_K)_e\prod_{i\in e} U_i(y)`$. We will have

```math
\mathbb E[V(Y)G]\quad\text{negligible for any bounded test }G\text{ available to Alice after sublinear conversation}. \qquad (5)
```

Here are the details transferring [the matrix calculation (5)](j20-coins-untagged-packing.md#derivatives-of-the-conversation). For each choice of one label $`c_j=\pm1`$ per group let $`b_j(y)=\mathbf1_{\{y=c_j\}}-\mathbf1_{\{y=0\}}`$. Use a uniform ternary measure $`\nu`$. Form

```math
r_e=\sqrt n\sum_{y_e}\mathbb E[G\mid X,Y_e=y_e]\prod_{j=1}^d\nu(y_{i_j}) b_j(y_{i_j}),\qquad e=(i_1,\ldots,i_d).
```

With local factors $`a_i(X_i)=3P_i(c_j) U_i(c_j)`$ for $`i\in V_j`$, where $`P_i`$ is the actual observation row and the score uses scalar notation, the desired expectation is the sum over these choices of $`n^{-1}\mathbb E\sum_e(B_K)_e r_e\prod_{i\in e}a_i`$. This follows by centering each score.

Condition also on the flags in the auxiliary experiment with row $`\nu`$ on flagged sites and $`(P_i-\delta\nu)/(1-\delta)`$ elsewhere, for sufficiently small fixed $`\delta`$. The protocol ignores flags. Write $`r_e^I`$ with that extra conditioning for $`e\subseteq I`$. Then

```math
\mathbb E_I\sum_{e\subseteq I}|r_e^I-r_e|^2/(\delta^d n)=O_d(\delta).
```

Indeed in the orthogonal product expansion of the conditional test mean on the original observation row, each term must involve all tested sites because the contrasts are centered. The exact support $e$ cancels. A support of size $`d+k`$, $`k\ge1`$, costs at most a constant times $`\binom{d+k}d u^k`$ times its squared norm, summed over all tested tuples. The bounded contrast functionals cost a fixed factor per tested site and each other site contracts squared norm by $`u=O(\delta)`$ while preserving centering in its flag, as in [the derivative estimate (5)](j20-coins-untagged-derivative.md#passing-to-the-actual-observation). Use $`\binom{d+k}d\le2^d 2^k`$. Distinct remaining supports are orthogonal and the starting energy is bounded.

Inserting the flags at factor $`\delta^{-d}`$, then replacing the derivatives, costs $`O_d(\sqrt\delta)`$ by Cauchy–Schwarz because $`\mathbb E_I\|D_K\|_F^2\le c^2 n\delta^d`$. On flagged sites outside the first group take $`z_i=b_j(Y_i)`$, independent probes of variance $`2/3`$. Write $`w_i=\sqrt n\,\mathbb E[G b_1(Y_i)\mid X,I,Y_{I\setminus V_1}]`$ for flagged first-group sites. Then $`\mathbb E\langle D_K,r^I\rangle=\mathbb E\langle Q(D_K,z),w\rangle`$. For tests bounded by one, $`\|w\|^2\le n`$ by orthogonality. The clipped entries at height $M$ have a short predictor in the menu class of (3) by [the independent response lemma (2)](j20-coins-untagged-derivative.md#a-response-vector-on-independent-observations). Indeed all flagged letters outside the first group are specified by the probe and all unflagged inputs are fixed parameters. Predictor error is negligible at each fixed $`M,K`$ by Cauchy–Schwarz. To remove clipping replace $`Q(D_K,z)`$ against the tail by $`Q(D_J,z)`$ at cost $`O_d(\sqrt{m-m_J})`$ in length limsup. This image is bounded entrywise at fixed $J$, and the clipped tail of $w$ has first norm at most $`n/M`$. Choose $J$ large, then $M$. This proves the flagged estimate at fixed $`\delta`$. Sending $`\delta`$ to zero gives (5).

At fixed $K$ only $`o(n)`$ sites are edited in probability by [the empirical score bound](j20-coins-untagged.md#hidden-scores-and-edited-sites). Bob sends their positions and both letters with a sublinear threshold and vanishing overflow. **Alice** now identifies all tuples of $`B_K(X)`$ touching an edit. She sends the union of their sites by subset enumeration. Bob sends old and new letters there. This costs sublinear worst bits since the union size is at most $`d K`$ times the threshold. Now the score change is known to Alice off overflow, even when Bob could never identify the graph. Include simulated blank parity in the transcript.

The score on the reference has uniformly bounded fourth moment by the [product moment bound](j20-coins-untagged-tensor.md#hidden-score-and-moment-controls) and $`\|B_K\|_F\le C\sqrt n`$. The target has bounded density and identical second moments by proper projections when $`n\gt2d`$. Apply [the cutoff comparison](j20-coins-untagged-packing.md#transferring-the-score-through-the-edits) using (5) on the disclosed shift times a bounded cutoff. It gives vanishing shift in probability in the two limits, without needing a simulated fourth moment. Applying (5) also to the simulated parity and transferring by truncation and TV yields negligible target expectation of parity times the score. Under the reference it vanishes since each term misses a parity bit. In the perturbation, parity cancels, averaging masks given potential signs leaves $`\xi_i`$ in each factor, and the expectation is $`\mathbb E\langle A,B_K\rangle/n=\mathbb E\|B_K\|_F^2/n`$. This proves $`m=0`$ and (1).

## A failure beyond the approximation class

Write $`\zeta_i=X_i\xi_i`$ and take even $`n\ge4`$. Use

```math
g_X(W)=\tfrac12\,\mathrm{sign}(\zeta_1-\zeta_2)\,\mathrm{sign}(T),\qquad T=\sum_{j=2}^{n/2}(\zeta_{2j-1}-\zeta_{2j}),
```

with sign zero at ties. All coefficients on sets disjoint from the first two sites vanish by exchange symmetry of those two signs. Thus each matching uses at most two nonzero entries and every test (1) passes. Yet [the panel test (2)](j20-coins-untagged-graph.md#conditions-and-conclusion) forbids sublinear conversation. Disclose sites one and two as the panel and use $`T/\sqrt n`$ as the linear polynomial outside it. On both sites revealed with distinct crossover variables, an event of fixed positive probability, the conditional absolute mixed moment equals $`\mathbb E|T|/(2\sqrt n)`$, bounded below by variance and fourth moment. By contrast the zero perturbation has the same limiting matching quantities and costs no communication. The example shows why sparse exceptional vertices supporting many incident edges need a separate test. The comparison remains open for arbitrary input-dependent dense levels and arbitrary interactions with exceptional sites.

**Checks and scope.** The prior pair argument and the public graph and panel argument are retrospective inputs. The moving-matching prediction and bounded-degree approximation class were recorded before testing. The projection and packing estimate depends on the earlier derivative coupling, tensor menu transfer and the concentration hypothesis specified here. [Python](j20-coins-untagged-matching.py) checks 720 matching rounds, 8500 projected inner products and 279616 panel coefficient summands. [Lean](j20-coins-untagged-matching.lean) verifies the residual energy sum, discarded mass, two-test replacement and geometric envelope with `propext`, `Classical.choice` and `Quot.sound`. The remaining argument is handwritten. Independent review and priority remain open.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-untagged-matching.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-untagged-matching.lean)
```
