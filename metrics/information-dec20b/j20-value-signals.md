# Pair measurements characterize statistical-query learning for arbitrary count bits

**VALUE · j20-value-signals · 20 December 2026 · starting `773b7e984`.** For the hidden-block experiment a finite linear program decides the signal size relevant to two learning models. At polynomial resources, two-zero tests indexed by the total number of ones suffice whenever arbitrary bounded statistical queries do. They also suffice whenever polynomially many observers can jointly learn with logarithmic communication per observation, including interleaved communication. The bit channel may oscillate arbitrarily.

## Experiment and criterion

Partition $`N=dn`$ labeled bits into $n$ hidden blocks of fixed size $`d\ge2`$. Write $K$ for the count of all-one blocks, $H$ for the total number of ones. The unknown word law is uniform given $K$ with arbitrary count masses $`p_k`$. Each fresh independent observation contains the **full word** and a precomputed reading $T$ generated from $K$ by the same known channel of mean $`g_n(K)\in[0,1]`$ and binary output. A learner must produce a representation approximating this law in TV for every partition and count histogram. Success on the word marginal alone is enough for the lower bounds. The model may be improper and its output sampler may use fresh coins.

For a pair of distinct coordinates test the indicator of two zeros and $`H=h`$, optionally multiplied by $T$. Let $`D_{h,t}(p)`$ be its same-block mean minus different-block mean, where $`t=0`$ omits $T$ and $`t=1`$ includes it. Write $`e_k`$ for count concentrated at $k$. Define

```math
\Delta_n=\min_{\nu\in\mathcal P(\{0,\ldots,n-1\})}
\max_{0\le h\le N,\ t=0,1}
\left|\sum_{k=0}^{n-1}\frac{n\nu_k}{n-k}D_{h,t}(e_k)\right| . \qquad (1)
```

Here $`\mathcal P`$ denotes probability vectors. This is a linear program with one scalar bound and $n$ weights. Its coefficients follow by convolution in [`773b7e984` (2)](j20-value-turns.md#if-all-pair-differences-are-small). It uses a polynomial number of rational bits for fixed $d$ and polynomial description length of the known table. The normalization removes the uninformative all-one atom. For $`M=\sum_k p_k(n-k)/n\gt0`$ take $`\nu_k=(n-k)p_k/(nM)`$. Then the maximum actual contrast is at least $`M\Delta_n`$.

**Theorem.** The following are equivalent for a sequence of channels.

1. For some fixed $P$, $`\Delta_n\ge n^{-P}`$ at all sufficiently large sizes.
2. Polynomially many unary bounded statistical queries of inverse polynomial tolerance suffice. Queries are functions of one fresh observation in $`[-1,1]`$, and answers can be adversarial within tolerance.
3. Polynomially many observers suffice, each seeing one independent observation and communicating at most $`O(\log n)`$ bits in total. A referee outputs the model from the transcript and independent randomness. Each next speaker and question can depend on the public transcript, with arbitrary revisits. Questions and public coins are free. The cap charges every answer bit, including any signaling through the choice to stop.

For necessity it suffices to ask for TV $`1/16`$ with success $`3/4`$. Under condition 1, joint TV $`\epsilon`$ at confidence $`1-\delta`$ is achievable with polynomial work in $`n,1/\epsilon,\log(1/\delta)`$ and the known input length. One bit per observer suffices. The lower bounds do not assume efficient local computation. In condition 2, the discovery phase may use only the pair cells. Allow a separate phase for the **histogram** after reconstruction.

## Positive direction and the task of estimating the histogram

Use the midpoint learner in [`773b7e984`](j20-value-turns.md#learning-and-reusing-the-model) with $`\xi=\epsilon n^{-P}/(512n)`$ for pair means. If $`M\ge\epsilon/(4n)`$ the range for some test is at least $`128\xi`$. A range exceeding $`10\xi`$ among the estimates then suffices to identify the partition by splitting at the empirical midpoint and selecting the graph of degree $`d-1`$. If no test exceeds that threshold the all-one word with its known reading costs less than $`\epsilon/4`$ TV. Invalid graph estimates may be rejected. Use $`O(N^3)`$ unary queries followed on recovery by $`n+1`$ indicators of the block count for the chosen partition to tolerance $`\epsilon/(8(n+1))`$, clipping and normalizing the histogram. These last indicators may depend on the **entire** word. They are allowed after recovery. No claim is made that coordinate moments alone recover arbitrary weights.

Each queried indicator is one bit on a fresh observation. For $Q$ estimated means and minimum tolerance $`\tau`$, take $`O(Q\tau^{-2}\log(Q/\delta))`$ observers by conditional Hoeffding bounds. Full samples also suffice with $`O(n\log n)`$ one-pass memory at fixed accuracy and confidence by processing cells in separate fresh batches and keeping just extrema and the final sparse graph. Use the given family exponent or a certified lower bound on (1). Finite initial sizes may estimate joint point frequencies.

The partition, count histogram and known channel give a reusable joint representation. Sampling uses the count, a uniform subset of full blocks of that size and uniform independent nonfull patterns elsewhere. Draw the reading from the known row. Arbitrarily many adaptive inspections of this same draw retain the joint TV guarantee. An additional uniform table error $`\eta`$ costs at most $`\eta`$ joint TV, and exact sampling with rational inputs takes expected polynomial bit work. See [`dfd652d02` (6)](j20-value-hidden-count-inference.md#storage-sampling-and-inference-once-a-model-is-supplied) for conditional inference. At fixed accuracy, $`O(n\log n)`$ bits beyond the known table store the learned object. Conditional accuracy on events of vanishing mass does not follow from joint TV.

### Why the last queries matter

Take $`g_n(k)=k/n`$, which permits recovery by [`8bec9e375`](j20-value-count-bit.md#examples-and-precision). Even with a known partition, a fixed-degree coordinate prescription times an arbitrary bounded weight of $`(H,T)`$ cannot reliably distinguish uniform words from uniform words conditioned on even $K$ when queries have inverse polynomial tolerance. To see this, test the signed measure $`(-1)^K`$ times uniform. Generate $T$ by inspecting a uniform random block and average over that index. For any fixed index and fixed prescription on at most $l$ coordinates, at least $`n-l-1`$ independent blocks remain untouched. Each contributes to the signed Hamming characteristic function a factor

```math
((1+e^{iu})/2)^d-2q e^{idu}.
```

Its maximum modulus over real $u$ is strictly below one. Equality would force agreement of the phases for the zero and singleton patterns, hence $`e^{iu}=1`$, which fails for the signed full pattern. Fourier inversion and summation over the $`2(N+1)`$ cells give exponentially small signed expectation, including for constant weights. Conditioning on even count therefore alters each such test only exponentially little while changing word TV by $`1/2+o(1)`$. The count queries after recovery avoid this obstruction.

## When (1) is too small

Suppose condition 1 fails. Pass to increasing sizes with $`\Delta_n`$ smaller than every inverse polynomial in the limit. Call such bounds negligible. Choose minimizers $`\nu`$ in (1). The main step is to produce a **single common count law supported on very few levels** such that for every fixed $l$, every prescription of at most $l$ coordinates and every $`(H,T)`$ cell, the joint probability is negligibly close to a reference of independent fair word bits and an independent reading of mean $`a=\sum_k g_n(k)\nu_k`$. All estimates will be uniform in the prescription and partition. These are subprobability statements. Division by the probability of a rare cell is unnecessary.

### What the small pair measurements give

Let $`q=2^{-d}`$, $`m=n-1`$, $`\beta=\mathrm{Bin}(m,q)`$, $`b=\sqrt{n\ln n}`$, $`r=\sqrt{n/\ln n}`$. For $`\rho=\nu`$ or $`g_n\nu`$ define $`Z_\rho(z)=\sum_k\rho_k e^{z(k-mq)}`$. Use [`773b7e984` (3)–(4)](j20-value-turns.md#bounding-the-tails-before-transforming), **before** that proof uses any restriction on turns. Indeed by (2) there, the drift sums on all Hamming indicators are bounded by $`4(1-q)^2\Delta_n`$. For arbitrary fixed $`A,P_0\ge1`$, taking a sufficiently large fixed $B$ gives

```math
\begin{aligned}
\nu\{|k-mq|\gt 40d^2 B b\}&\le n^{-3B^2},\\[0pt]
\sup_{|z|\le A/r}
|Z_{\rho^*}(z)-\|\rho\|_1 Z_\beta(z)|&\le n^{-P_0}.
\end{aligned} \qquad (2)
```

The star restricts to the displayed band without normalization. This estimate came from a clipped exponential tail test and a first-order differential equation for the centered transform. The star matters for arbitrary count tails.

Put $`S=2^d-1`$, $`R(v)=((1+e^v)^d-e^{dv})/S`$. For $`|u|\le A_0/r`$ with any fixed $`A_0`$ define

```math
z(u)=diu-\log R(iu),\qquad
|z(u)|=O_d(|u|),\qquad 0\le\Re z(u)=O_d(u^2).
```

Use the branch through zero. Consequently the modulus of $`e^{z(u)(k-mq)}`$ is bounded by a fixed polynomial even on the full count range. For each fixed integer $j$, (2) implies

```math
\sum_k(\rho_k-\|\rho\|_1\beta_k) k^j e^{z(u)(k-mq)}
\quad\text{is negligible uniformly on } |u|\le A_0/r . \qquad (3)
```

Indeed choose $A$ leaving a disk margin $`1/r`$ and differentiate the restricted transform by Cauchy's estimate through order $j$. This loses only polynomial factors before restoring the discarded terms using the first line of (2). Both $`P_0`$ and $B$ can be arbitrarily large.

### Sparsifying without paying for high densities

Discard $`|k-mq|\gt \sqrt n\ln n`$ and renormalize $`\nu`$. This changes (3) negligibly by (2). Match the ordinary moments through order $`L=\lceil(\ln n)^3\rceil`$ of both this probability vector and its reading-weighted version using a vector $`\tilde\nu`$ on at most $`2(L+1)`$ retained levels. Indeed use the columns $`(k^i,g_n(k)k^i)_{0\le i\le L}`$. A linear dependence among more columns permits moving weights until one vanishes without changing any of the sums, including total mass.

Equation (3) still holds with $`\rho_k`$ in the first term replaced by $`\tilde\nu_k`$ or $`g_n(k)\tilde\nu_k`$, leaving the reference coefficient unchanged. Expand the exponential through degree $`L-j`$. Its argument on the retained range is $`O_{d,A_0}((\ln n)^{3/2})`$. The Taylor remainder is negligible even after multiplication by $`n^j`$, by the factorial denominator. This step forces a sparse target even if the original minimizer happened to give a nearly symmetric word law.

### Recovering the Hamming cells from complete patterns

Use provisional count masses $`p'_k=n(1-q)\tilde\nu_k/(n-k)`$ for $`k\le m`$, zero at $n$. Replacing $`\tilde\nu`$ by $`\beta`$ gives exactly the uniform word's count masses below $n$. To compare joint cells fix a complete pattern on $l$ blocks containing at least one zero. Let $j$ be its number of full blocks and $w$ its number of ones. The falling factorial is written $`(x)_i`$. Conditional on count $k$, the probability of that pattern times the conditional characteristic function of $H$ given the pattern is

```math
\frac{(k)_j(n-k)_{l-j}}{(n)_l S^{l-j}}
e^{iuw} R(iu)^{n-l}e^{z(u)(k-j)} . \qquad (4)
```

This formula near zero follows by assigning the full blocks without replacement and averaging over the $`n-l-k+j`$ unassigned nonfull blocks. Infeasible assignments have zero coefficient. Multiplying by $`p'_k`$ cancels the factor $`n-k`$ **exactly** since $`l-j\ge1`$. The remaining polynomial in $k$ has fixed degree with at most polynomial coefficients. The factors outside the centered exponential are polynomially bounded on $`|u|\le A_0/r`$. Thus (3) proves negligible error on that interval, also when requiring $`T=1`$ by the weighted version.

For $`A_0/r\lt |u|\le\pi`$ use the original conditional product, avoiding division by $R$. The nonfull block has positive probabilities at both zero and one Hamming ones since $`d\ge2`$. Thus $`|R(iu)|\le e^{-c_d u^2}`$ by squaring the modulus and keeping just that pair in the cosine deficit. The sparse support gives $`\Omega_d(n)`$ unassigned nonfull blocks. The same holds under the reference outside an exponentially small binomial tail. The provisional total mass is bounded since its support is central. These frequencies contribute at most $`O_d(n^{-c'_d A_0^2})`$ plus an exponentially small error. For any desired inverse power choose $`A_0`$ first and then apply (3). Fourier inversion proves the cell comparison for the complete pattern.

Sum over completions of the touched blocks for any fixed coordinate prescription containing a zero. For a prescription without a zero, sum its intersections with each possible single zero and divide the result on $`H=h\lt N`$ by $`N-h`$. At $`H=N`$ the reference mass is exponentially small and the provisional mass is zero. This also works for an empty prescription, so total mass is one up to negligible error. Normalize $`p'`$ to get the promised count law. Subtraction gives $`T=0`$. The same cell comparison works without sparsifying if the original weights are restricted to the wide retained band above. Restoring their tails costs a negligible error even after the factor $`n/(n-k)\le n`$ for $`k\lt n`$.

## From fixed moments to arbitrary bounded tests

We give the transfer separately because it applies to any law on a word and a binary reading with the fixed-degree cell agreement just proved. Let $`P_\pi`$ permute its coordinates by a uniformly random permutation $`\pi`$, leaving the reading unchanged. Write $Q$ for the fair word and independent reference reading. Then

```math
\sup_{|f|\le1}\mathbb E_\pi |P_\pi f-Q f|\quad\text{is negligible}. \qquad (5)
```

The test precedes the hidden permutation. It can inspect the entire word and reading. The absolute value is inside the average, so simply symmetrizing the word law would not prove (5).

### Slice decomposition

For any desired inverse power discard cells of reference mass less than $`n^{-B_0}`$ for a sufficiently large fixed $`B_0`$. Their total contribution is at most $`O(N n^{-B_0})`$ plus negligible error. On retained cells we may condition, losing only a polynomial factor in the fixed-degree comparisons. Also $`N/4\le h\le3N/4`$ by the fair-word tail bound. Let $`\mu`$ be uniform on this slice of weight $h$, $`p`$ the conditional probability measure of the original model, and $`u=p/\mu`$. Every fixed coordinate prescription has negligible error relative to $`\mu`$. There is no assumed bound on $`\|u\|_2`$.

Use the slice spaces in [SYNTH `c80f3effc` (2)–(3)](j20-synth-orbit.md#a-fixed-margin-projection-inequality), compare [Filmus v2, Theorem 4.1 and Lemma 4.3](https://arxiv.org/pdf/1406.0142v2#page=10). For $`0\le j\le\min(h,N-h)`$ write $`P_j`$ for orthogonal projection onto products of $j$ differences on disjoint pairs, taking their span, and $`d_j`$ for its dimension. Lower-degree polynomials are orthogonal to these products by swapping an untouched pair. The projections commute with permutations and span invariant operators because the matrix entries are determined by intersection size, giving exactly this many parameters. In particular they sum to identity.

For $x$ on the slice, sample $j$ ordered positions without replacement from its ones and independently $j$ from its zeros, giving pairs $`(a_i,b_i)`$. Set

```math
\phi_j(x,y)=\mathbb E\prod_{i=1}^j(y_{a_i}-y_{b_i}),\qquad
e_j=\mathbb E_{x,y\sim p\ \mathrm{independent}}\phi_j(x,y)
=\frac{\|P_j u\|_2^2}{d_j}.
```

Indeed this invariant kernel lies in degree $j$ in its second argument and has unit trace by its diagonal. Likewise the average outer product of $`\pi u-1`$ is invariant with trace $`\|P_j u\|_2^2`$ on each positive degree. Thus for a bounded test on this cell,

```math
\mathbb E_\pi |(\pi p)f-\mu f|^2=
\sum_{j\ge1}e_j\|P_j f\|_2^2\le\max_{j\ge1}e_j . \qquad (6)
```

For any fixed positive degree the kernel has negligible mean under $p$, since each product involves only a fixed number of positions and has zero mean over uniform $y$.

### Unbounded degrees without a density bound

Fix any large integer $L$. For $`L\le j\le N/8`$ hold $x$ fixed and expose the first $`j-L`$ pairs. Write $`G(y)`$ for the expected product on the remaining $L$ random pairs. The initial product has modulus at most one, so the absolute conditional mean over the remaining pair draws and $y$ is bounded by $`(\mathbb E_p G(y)^2)^{1/2}`$. The square uses two independent lists of $L$ pairs. Its expectation differs negligibly from $`\mathbb E_\mu G^2`$ because each cross term involves at most $`4L`$ positions.

Under $`\mu`$, that cross term has zero expectation unless every pair of the first list meets the second list. Otherwise swap the two positions of an untouched pair in $y$. The two remaining sampling pools each have at least $`N/8`$ positions. Given the first list, choose one endpoint from each of its $L$ pairs in $`2^L`$ possible ways. The chance to include all designated endpoints in the second list is at most $`(8L/N)^L`$ by sampling without replacement. Thus uniformly on these degrees

```math
e_j\le \left((16L/N)^L+\text{negligible error}\right)^{1/2}. \qquad (7)
```

For $`j\gt N/8`$, fix $x$ and consider $`I=|x\cap y|`$. Under $`\mu`$ the centered moment of order $`2L`$ about $`h^2/N`$ is $`O_L(N^L)`$. For example integrate the subgaussian tail from [`c80f3effc` (5)](j20-synth-orbit.md#cost-of-conditioning-the-mask) with the indicator vector of $x$. Expanding the power uses polynomially many terms of bounded degree, so the same bound holds under $p$. Thus $`|I-h^2/N|\gt N/64`$ costs $`O_L(N^{-L})`$ probability. Otherwise both pools have fractions of $y$-ones between $`1/8`$ and $`7/8`$. During the first $`\lfloor N/64\rfloor`$ draws these fractions remain between $`1/16`$ and $`15/16`$. Each next pair has probability at most $`15/16`$ of differing conditional on all previous draws. The product vanishes unless all these pairs differ. This gives $`e_j\le O_L(N^{-L})+(15/16)^{\lfloor N/64\rfloor}`$.

Take $L$ arbitrarily large in (7), then use (6), Cauchy–Schwarz and the cell mass comparison. This proves (5). High densities on individual rare count levels do not enter (7).

## Lower bounds and transfer to communicating observers

Use the sparse model above. For any **fixed** output distribution $R_0$ on words the chance over $`\pi`$ that it is within $`1/16`$ of the word marginal of $`P_\pi`$ is negligible. If there is a successful permutation $`\pi_0`$, use the event that the count for its partition lies in the sparse support. Its probability is one there. Every permutation also close to $`R_0`$ must give this event probability at least $`7/8`$. Under $Q$ it costs $`O_d((\ln n)^3/\sqrt n)`$ by the binomial maximum mass bound. Equation (5) for this fixed event gives the assertion.

For any inverse polynomial tolerance follow the transcript of exact $Q$ answers. After fixing the learner's coins, each query on this transcript invalidates that answer for only a negligible fraction of hidden permutations by (5) and Markov. A polynomial union bound and the fixed-output assertion imply negligible success after averaging over coins. A legal oracle can give the $Q$ answer whenever allowed, and the true answer otherwise.

For communication compare [Steinhardt, Valiant and Wager, COLT 2016, Theorem 2](https://proceedings.mlr.press/v49/steinhardt16.pdf#page=6) on concept learning. Here the task is fitting a distribution. We give the direct transcript estimate, keeping the same hidden permutation across observers. Write $`\gamma`$ for the supremum in (5), let there be $s$ independent observations and cap each observer's contribution by $b_0$ bits. Then

```math
\mathbb E_\pi\mathrm{TV}
\left(\mathcal L_{P_\pi^{\otimes s}}(\text{transcript}),
      \mathcal L_{Q^{\otimes s}}(\text{transcript})\right)
\le s\,2^{b_0}\gamma . \qquad (8)
```

Fix all random tapes first. Each transcript leaf is a rectangle $`\prod_i E_i`$ on the observations, since along a fixed history each answer constrains only its speaker's input. Sum the **reference deficits** on leaves of positive reference probability. On such a leaf put $`r_i=P_\pi(E_i)/Q(E_i)`$. Use

```math
(1-\prod_i r_i)_+\le \sum_i(1-r_i)_+ .
```

For the contribution of observer $i$, freeze all other inputs under $Q$. The resulting tree has at most $`2^{b_0}`$ leaves, since only answers of observer $i$ can branch. At each such leaf integration over input $i$ contributes $`(Q(E_i)-P_\pi(E_i))_+`$. The sets are now fixed independently of $`\pi`$, so each averages at most $`\gamma`$. Summing and restoring the tapes proves (8), also for the joint transcript with the tapes. This reference argument avoids a dependence problem that would arise from freezing other inputs drawn from the hidden law.

For polynomial $s$ and logarithmic $b_0$ the right side is negligible. Under the reference the output is independent of the permutation, so the fixed-output bound applies. Thus communication with these budgets also fails. Uncharged visits that reveal a whole sample, or one fresh bit per visit with no total cap, would bypass this transfer.

## Scope and checks

The **complete** pair criterion uses every Hamming cell and the true reading. Low-degree comparisons are on the original subprobabilities of those cells. Normalized conditional means on rare cells are a different information source. The result holds uniformly over unknown count weights, so a nearly signal-free minimizer is allowed to be replaced by a sparse hard histogram. There is no claim that every individual minimizer is hard. Allowing full offline samples still gives the unrestricted fixed-error sample order $`\Theta_d(n\log n)`$ of [`8bec9e375`](j20-value-count-bit.md#samples-inference-and-reuse). The converse here does not address unrestricted running time, batch queries on several observations, or one-pass memory alone.

[Python](j20-value-signals.py) verifies 6,930 complete-pattern identities, 742 projection and orbit checks and 185 untouched-pair cancellations. [Lean](j20-value-signals.lean) verifies denominator cancellation, swap cancellation, residual Cauchy bound, sparse-event transfer and the two-factor deficit inequality with trust zero and only `propext`, `Classical.choice` and `Quot.sound`. The transform, slice and resource arguments remain hand proofs. Independent review and priority are open.
