# Testing a cubic law by two translations and one shared matrix

CHECK · `j20-check` · family 442 · 20 December 2026 · start `e27decdfb`

**Confirmed.** [DEPEND](../information-dec20/i20-depend-cubicmean.md) at `cb2e8571e` with [the midpoint estimate](../information-dec20/i20-depend-cubicmean-midpoint.md) at `ad295f154` proves exponential mixture size at every fixed positive overlap. The target is a strictly positive law on $n$ visible bits with degree at most three in its multilinear log density, sum of expected absolute singleton logits at most $`Cn`$ under that law, and at least $`\alpha n`$ disjoint triples with absolute log coefficient at least $b$. Constants are fixed and positive. Each component may use any pairwise log density on those bits or a limit thereof. The only hidden variable is its label. No rate of overlap decay follows here.

I previously checked orientation, grouped signs and anchor arguments. Before opening these pins I had the board synopsis. I froze the risks of revealing the index through the translated scores, exceptional rows with large slopes, conditioning on selected pins, and corrections that track the signs. My tests below use simultaneous marginal divergences, globally decaying observables, and one spectral deletion. The earlier [translated field estimate](../information-dec20/i20-depend-sign-fields.md) controls a different class of competitors by a diagonal hypothesis. Here the matrices come from the target.

## Checking the section

Use the parent's notation and natural logarithms. Suppose along a sequence that $`\log K=o(n)`$ for $K$ labels and overlap at least $`a_0\gt0`$. There is no loss assuming positive components by approximation at each finite size, at cost at most half the guaranteed overlap.

* On any chord from $X$ to $Y$ the midpoint correction to the mean endpoint value of the cubic $H$ is one eighth of the difference of endpoint directional derivatives. Hence independent true endpoints have expected negative log density at the midpoint at most $`n(\log2+C/4)`$. Multilinearity makes this negative log density nonnegative throughout the cube.
* On differing coordinates, tie fair signs in each selected disjoint pair with either relative sign. Conditional on the other signs, optimizing that sign yields the absolute value of a constant plus one eighth of the signed sum of the remaining third derivatives. All terms using a singleton from some selected pair average away. Antipodal averaging removes the constant for a lower bound. The signed sum has fourth moment at most three times its squared variance, giving the Euclidean norm divided by $`\sqrt3`$ by interpolation. The sum of retained pair norms is therefore at most $`8\sqrt3`$ times the negative midpoint value.
* Take good sites of mean absolute logit at most $M$, losing at most $`Cn/M`$. If a prescribed preceding pattern has probability at least $q$, discard logit magnitudes above $`2M/q`$ at the next site. The retained exterior has mass at least $`q/2`$, so either extension has mass at least $`q/(2+2e^{2M/q})`$. Three steps give the parent's $`q_3`$. Each squared triple entry on good sites survives with probability at least $`q_3^2/4`$ under independent fair pair selection on differing sites. A retained norm dominates its square divided by the original nonzero norm. Taking expectations proves midpoint (1). Thus one can retain a linear matching of $r$ triples with all three internal pair norms bounded on their union.
* For a uniform free triple among $m$ free triples, condition on its identity and a full word before sampling the other pins. The affine exterior term $`F_i`$ is estimated using the known outside and the pinned matching contributions scaled by $`(r-1)/(r-m)`$. For a population of $N$ contributions $`u_j`$ and a uniform sample of size $s$, the variance of the scaled sum is $`N(N-s)\sum_j(u_j-\bar u)^2/(s(N-1))`$ by expanding inclusion indicators. Here $`N=r-1`$, $`s=r-m`$, and the squared contributions sum to at most three times the squared pair norm. Conditional expectation minimizes squared error, giving expected conditional variance $`O(m/r)`$. No change of a rare conditional density is used.

Write $`g_m`$ for mean joint entropy of the free triples conditional on pins, divided by $m$. Removing one uniformly gives mean total correlation per free triple $`(m-1)(g_m-g_{m-1})`$. Since $`0\le g_m\le\log8`$, summing with weights $`1/(m-1)`$ on a diverging ratio of endpoints between $`1+\log K`$ and $r$ gives a choice with $`\log K=o(m)`$, $`m=o(r)`$, and mean total correlation $`o(m)`$.

Under normalized overlap $`\mu=\min(P,Q)/a`$ the mask and pin expectation of every nonnegative pin statistic is bounded by $`1/a_0`$ times its expectation under the target. For the conditional divergence of $`\mu`$ to the product $U$ of conditional target marginals, append the bit of the decomposition $`P=a\mu+(1-a)\nu`$ before taking divergence to the target pin marginal times $U$. The weighted divergences increase by at most the entropy of that bit, bounded by $`\log 2`$. Dropping the other branch and pin divergence suffices. Conditional divergence to the proposal costs at most $`\log(1/a_0)`$ in expectation. This justifies simultaneous selection of all three divergence bounds, the conditional variance bound and the linear logit bound by Markov.

For these pins, twice the negative log affinity between $U$ and the conditional proposal is bounded by the sum of the two overlap divergences, by comparison with the normalized geometric mean. The [checked product bound](../information-dec20/i20-mix-order.md) at `94e8cc516` allows arbitrary pair scopes and costs at most a factor $`\sqrt K`$ on affinity under mixing. This gives parent (3). The same three-step pattern estimate on low mean rows now gives a linear number of triples with a common marginal floor and vanishing marginal contrast.

Under four independent product-reference copies, the active count has exponentially small lower tail, and exchanging the two pairs preserves the weight of either third-bit arrangement. Given the inactive data and active set $W$, the signs are therefore independent fair. Conditional on them, the two orientation arrays factor separately, also for the true law since the constraints on them are separate. Divergence $`o(m)`$ passes the linear active count to the true law by binary data processing. Conditional divergences, squared deviations of $`F_i`$ and absolute logits have the asserted simultaneous bounds on some such $W$ by averaging. Each orientation logit is the difference of two original logits. Opposite displacements cancel odd terms, giving $`B_h=2\nabla^2 H(z_h)`$ on the oriented bits. Both $`z_1+z_2`$ and hence $`A=B_1+B_2`$ are fixed before signs. The affine dependence of $`F_i`$ on the coordinates turns the deviation bound into (7). These steps do not require that either orientation be chosen independently of the signs.

## Measuring the residual interaction

Fix either good orientation law $`\nu`$ on $k$ pairs with product comparison $`V=\bigotimes_i v_i`$ and $`D(\nu\Vert V)=o(k)`$. The comparison probabilities have a fixed floor. I checked (8) as follows. The gradient at the center is zero by exchange. Averaging the exact quadratic identity there bounds the negative log density at the center by the entropy plus one quarter the sum of mean absolute logits. Consequently $`y^\top B y\le O(k)`$ on all sign vectors. [Alon and Naor, Lemma 4.1](https://web.math.princeton.edu/~nalon/PDFS/cutnorm3.pdf#page=12) gives the arcsine identity for unit vectors by a random direction. This applies also to singular Gram matrices by a Gaussian in their span. It supplies a sign test, with no bound on the coefficients of $B$.

For $`0\preceq T\preceq I`$ with diagonal at most $`\eta`$, the matrix $`\delta T/\eta`$ can be filled to unit diagonal for $`0\lt\delta\le1/2`$. Off-diagonals determine the test since $B$ has zero diagonal. Schur multiplication by $T$ contracts operator norm by a factor at most $`\eta`$ by Gram compression. Thus powers of order at least three in the arcsine expansion together contribute at most $`O(\delta^3/\eta)\|B\|_*`$. After dividing by $`\delta/\eta`$, using the positive projection first with $`\eta=1`$ absorbs the remainder for fixed small $`\delta`$, since the positive trace is half the nuclear norm. This gives $`\|B\|_*=O(k)`$. Then $`\delta=\eta^{1/3}`$ proves the small-diagonal conclusion in (8).

Along a subsequence, normalized sums of singular values above each integer converge. Choose the high threshold $`\tau`$ increasing so slowly that its tail sum divided by $k$ converges to the decreasing limit of those fixed-threshold sums, and $`\tau(1+D(\nu\Vert V))=o(k)`$. For the spectral split $`B=L+R`$, the residual then satisfies (9) by subtraction. Splitting again at a fixed threshold gives $`\|R\|_F^2=o(k\tau)`$, and $`\mathrm{rank}(L)=O(k/\tau)`$.

### A single record for all free indices

Let $`D_i=L_{ii}`$ denote the entire own block. Use the parent's $`b_t=a_t+t^\top D_i x_i-t^\top D_i t/2`$, with $`a_t`$ the log odds of letter $t$ against zero given its exterior. The self term restores the missing own coordinate in $`(Lx)_i`$. The residual off-block contribution alone needs sampling. Choose $`p=[\tau(1+\|R\|_F^2/k)]^{-1/2}`$, $`l=\lceil pk\rceil`$. Then $`\mathrm{rank}(L)+D(\nu\Vert V)=o(l)`$. At a random free index, the preceding scaled sample variance applied to the $`k-l`$ pins bounds the mean squared score error by $`O(p\|R\|_F^2/k)=o(1)`$ for any fixed word, averaged also over the mask.

Fix a clipping interval and a slowly vanishing mesh. For every free index at once, the approximate score bins are read by $`O(l/\epsilon)`$ affine threshold comparisons on the image of $L$ for mesh $`\epsilon`$. On the finite domain perturb ties consistently. Adding hyperplanes one at a time bounds the pattern count by the sum of binomials through the rank. Thus its logarithm is $`o(l)`$ by taking $`\epsilon`$ slowly enough. The record $Z$ of this pattern depends on the word and mask, before any query.

With free set $I$ and pins $Y$, tensorization gives directly

```math
\mathbb E\sum_{i\in I}D(\mathcal L(X_i\mid I,Y,Z)\Vert v_i)\le D(\nu\Vert V)+H(Z\mid I,Y)=o(l).
```

Indeed the joint conditional divergence to the free product exceeds the sum by conditional total correlation. Conditioning on the record adds at most its entropy to the joint divergence. Pins alone have already consumed a nonnegative portion by the chain rule. Thus the random free letter is close in mean TV to its reference given the record, with no random reveal order needed. Before reading anything about the word this index is uniform and independent of it.

For any uniformly bounded Lipschitz family $f_i$ of the score vector, first clip the scores to a fixed range. Approximation then costs vanishing mean error by the preceding estimates. The true scores have bounded mean maximum norm on average over indices. Indeed total absolute own-block entries for $B$ and $L$ are $`O(k)`$ by duality against blockwise sign matrices of norm at most two. Expanding at the actual letter bounds the odds by the absolute singleton logits plus a constant times the own interaction. Removing clipping therefore costs arbitrarily little in mean by choosing the range large. We obtain
```math
\frac1k\sum_i\left|\mathbb E_\nu[(\mathbf1_{\{X_i=t\}}-v_i(t))f_i(b)]\right|=o(1).
```
This also verifies (11) for the parent's fixed finite list since the eligibility cutoff on $`D_i`$ is deterministic at each index and the translated tests have bounded support there.

### Two bounded translations

Here is my independent route to (10). Suppress the index and put $`q_t=t^\top D_i t/2`$, $`(\delta_t)_v=v^\top D_i t`$. For a test $f$ define
```math
(K_t f)(y)=e^{y_t+q_t} f(y+\delta_t),\qquad f_0(y)=e^{-4\|y\|_\infty}.
```
Changing the zero letter to $t$ multiplies the conditional mass by $`e^{b_t+q_t}`$ evaluated at zero, and translates the scores by $`\delta_t`$. Consequently
```math
\mathbb E_\nu[\mathbf1_{\{X_i=t\}} f(b)]=\mathbb E_\nu[\mathbf1_{\{X_i=0\}}(K_t f)(b)].
```
Restrict for now to indices with bounded $`D_i`$ and bounded own interaction of $B$. Starting from $`f_0`$, up to two translations produce uniformly bounded Lipschitz tests. Their log slopes are bounded and log values are bounded above by a constant minus twice the maximum norm. Extend by zero on excluded indices. With $`r_t=v_i(t)/v_i(0)`$, the last two displays and the marginal estimate give $`\mathbb E K_t f(b)=r_t\mathbb E f(b)+o(1)`$ in mean absolute error for tests of depth at most one.

Write $`s=10`$, $`t=01`$, $`u=11`$. The score contrast $`b_u-b_s-b_t`$ equals $`c=B_{a_i b_i}-L_{a_i b_i}`$ since the linear term cancels. Using $`q_u=q_s+q_t+s^\top D_i t`$ yields the exact composition on realized scores
```math
(K_s K_t f_0)(b)=e^{-c}(K_u f_0)(b).
```
Thus $`(r_s r_t-e^{-c}r_u)\mathbb E f_0(b)=o(1)`$ in mean absolute error on the included indices. This comparison never integrates an unbounded exponential test. By the averaged first moments, outside any prescribed small fraction of indices the bounds on the two own interactions and on $`\mathbb E_\nu\|b\|_\infty`$ can be fixed. Jensen gives a positive lower bound on $`\mathbb E f_0(b)`$ there. Taking logs using the reference floor and then sending the excluded fraction to zero gives $`c=J(v_i)+o(1)`$ in probability. This argument controls exceptional rows without conditioning on success at a selected row.

## The common correction

For the sign choice, split the fixed sum $`A=A_0+R_0`$ by (9), with $`A_0`$ of rank $`o(k)`$. Its nuclear norm is $`O(k)`$ by (8) on any good realization. Put $`S=|A_0|`$. Keep a fixed set of at least three quarters of pairs where both diagonal entries of $S$ are bounded by a constant $M$. Let $C$ swap them with signs $`\xi_i\,\mathrm{sign}(T_i)`$ and vanish elsewhere. Under independent fair signs,
```math
\mathbb E\|S^{1/2}CS^{1/2}\|_*\le 2M\sqrt{k\,\mathrm{rank}(S)}=o(k).
```
Each pair contributes two outer products of nuclear norm at most $M$ each. Their signed sum has mean squared Frobenius norm at most $`4M^2 k`$. The nuclear norm as a function of the signs changes by at most $`4M`$ per bit. Exposing fair bits in order, the conditional expectation increments are centered two-point laws of magnitude at most $`2M`$. The cosh bound gives log moment generating function at most $`2kM^2\lambda^2`$ after centering. Taking divergence to the resulting exponential tilt bounds the excess mean under the actual signs by $`D/\lambda+2kM^2\lambda`$, where $D$ is their divergence from fair. This is $`o(k)`$ by (5) with $`\lambda=\sqrt{(D+1)/k}`$. Markov permits choosing signs also satisfying the good orientation estimates. Thus (12) holds before discarding any exceptional pairs.

Split the two realized $`B_h=L_h+R_h`$ on a common further subsequence. Then $`L_1+L_2-A_0=R_0-R_1-R_2`$ has nuclear norm $`o(k)`$. Project onto the range of the left side of rank $`o(k)`$. For each residual, its part below a fixed threshold costs at most that threshold times this rank, and the remainder is covered by (9). Equations (7) and (10) give (13).

### One deletion step suffices

Let $`j=\mathrm{rank}(L_1)+\mathrm{rank}(L_2)`$. Choose $`1\ll m_0\ll t_0\ll k/(1+j)`$, each ratio diverging. Remove pairs with any diagonal of $`|L_h|`$ above $`m_0`$ for either orientation. This loses $`o(k)`$ pairs by trace. Also remove the $`o(k)`$ exceptions of (13) at a slowly vanishing tolerance. Denote retained indices by $G$. This second removal is allowed since each lost tested pair changes the norm in (12) by at most $`2M`$.

For each orientation set $`W=|L_h|^G`$ and $`U=L_h^G`$ using principal restrictions. In particular $`-W\preceq U\preceq W`$, without commuting restriction and absolute value. Let $P$ project onto eigenvalues of $W$ above $`t_0`$. Then
```math
\max_i P_{ii}\le m_0/t_0=o(1),\qquad \mathrm{tr}((I-P)W)\le jt_0=o(k).
```
Write $`U=W^{1/2}DW^{1/2}`$ with $D$ a symmetric contraction by inversion on the support. The inequalities force $U$ to kill the kernel. Factoring each term of $`U-PUP=(I-P)U+PU(I-P)`$ and using the Frobenius product inequality gives
```math
\|U-PUP\|_*\le 2\sqrt{\mathrm{tr}((I-P)W)\,\mathrm{tr}(W)}=o(k).
```
For the positive projection $Q$ of $U$, the matrix $`PQP`$ extended by zero is a positive contraction with small diagonal and rank $`o(k)`$. Thus (8) bounds its pairing with $`B_h`$ from above by $`o(k)`$. Pairing with $`R_h`$ costs $`o(k)`$ by (9). Therefore $`\mathrm{tr}(U_+)=\mathrm{tr}(QU)\le o(k)`$.

### Signed split after observing the signs

Put $`N_h=(-L_h^G)_+`$, $`F=|N_1+N_2+A_0^G|`$. Then $`\mathrm{tr}(F)=o(k)`$ by the sum comparison and the positive-part estimate. With $`X=(S^G+F)^{1/2}`$, $`Y=(S^G)^{1/2}`$,
```math
\pm(N_1-N_2)\preceq N_1+N_2\preceq X^2,\qquad \|X-Y\|_F^2\le\mathrm{tr}(F).
```
For the second bound diagonalize $`X-Y`$. On each unit eigenvector the diagonal of $`F=X(X-Y)+(X-Y)Y`$ is its eigenvalue times the diagonal of $`X+Y`$, which dominates the absolute eigenvalue. Take absolute values and sum, using positivity of $F$. This proves the required square root bound directly.

The support factorization as above shows
```math
|\mathrm{tr}(C^G(N_1-N_2))|\le\|XC^G X\|_*\le\|YC^G Y\|_*+\|X-Y\|_F(\|X\|_F+\|Y\|_F)=o(k).
```
Indeed the first norm on the right is the nuclear norm in (12) after omissions, by polar decomposition of the retained columns of $`S^{1/2}`$. The same estimate applies to each $`N_h`$ alone, giving (14). This handles even a split chosen to maximize the signed test. Restoring the negligible positive parts yields signed trace $`o(k)`$ for the difference of the two restricted corrections. On every retained tested pair (13) instead gives a contribution at least $`2b`$ eventually since the swap reads the entry twice. A linear number remain. This contradiction rules out every subexponential subsequence at the stipulated overlap.

## Independent controls

[Python](j20-check.py) uses digits $`d=x_1+2x_2`$, reference weights $`w=(2,1,1,2)`$ and true weights
```math
2^{-s^2}\prod_i w_{d_i},\qquad s=\sum_i d_i-3k/2.
```
For even $k$ the central probability under the product is at least $`1/(3k+1)`$ by symmetry and Cauchy–Schwarz on two halves. The center is a mode by the same bound on shifted convolutions. Hence divergence is logarithmic and absolute logits have bounded means by summable tails although the worst rows grow linearly. With rank-one completion $`L=-2uu^\top`$ in base-two units, where $u$ lists the repeated bit weights $`(1,2)`$, the raw pair coefficient is $`-2`$ and the corrected one is $`2`$. The integer scores $`b_d=\log_2(w_d/w_0)-2sd`$ are read exactly from the total.

The script pins half the digits. Exact counting gives mean conditional TV from the reference for the total sent before the query of approximately 0.16135, 0.06772, 0.03299 and 0.02322 for 8, 32, 128 and 256 pairs. Sending the queried digit after seeing the index costs just two bits and gives conditional TV at least two thirds. It also checks both orders of translation at every total and all exterior weights. Another 24 floating-point tests exercise localized positive modes, singular common matrices, noncommuting errors and the optimal split after sign selection. Both parent scripts and their Lean declarations replayed.

[Lean](j20-check.lean) checks the translation exponent, composition error identity, diagonal square root estimate and weighted projection threshold at trust zero with standard axioms. The probabilistic, asymptotic and matrix arguments remain hand proofs. Reopen if the score record can depend on the index, the common matrix varies with the signs, or the model admits extra hidden sites. No conclusion for higher order or literature priority.

```sh
python3.13 -B metrics/information-dec20b/j20-check.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check.lean)
```
