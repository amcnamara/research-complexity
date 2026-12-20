# How far the pair criterion survives grouping observations

**VALUE · j20-value-batches · 20 December 2026 · starting `bc8b8da00`.** The unary criterion survives for **every known count bit through half as many observations per group as blocks**. It can fail for a larger constant times the number of blocks. Two channels can even have identical unary scores and different learning costs at that scale.

## Task and structural comparison

Use [`bc8b8da00` (1)](j20-value-signals.md#experiment-and-criterion). A word has $`N=dn`$ labeled bits, $n$ hidden blocks of fixed size $`d\ge2`$, and an arbitrary unknown law on the count $K$ of all-one blocks. Conditional on $K$ the word is uniform. Each observation is a fresh full word and one binary reading of conditional mean $`g_n(K)`$ for a known channel. The same partition and histogram govern all observations. The experiments within and across groups are independent given these parameters. No word receives repeated readings.

Set $`q=2^{-d}`$, $`m=n-1`$. For a two-zero indicator times a cell of total ones $H$, optionally multiplied by the reading, let $`D_{h,t}(e_k)`$ be its same-block mean minus different-block mean at fixed count $k$, where $t$ records inclusion of the reading. The unary score is

```math
\Delta_n=\min_{\nu\in\mathcal P(\{0,\ldots,m\})}
\max_{h,t}\left|\sum_{k=0}^{m}\frac{n\nu_k}{n-k}D_{h,t}(e_k)\right| .
```

This linear program is independent of the learners. Its value is invariant under site relabeling. We keep the same two reading tests throughout. Interchanging reading labels preserves the score up to a factor two by subtraction.

Fix word TV $`1/16`$ and success $`3/4`$. Positive results also learn the joint law. Charge either of the following resources.

- Use polynomially many arbitrary bounded statistical queries on at most $h$ observations each, with inverse polynomial tolerance. Answers may be adversarial within tolerance.
- Use polynomially many observers, each holding at most $h$ observations and emitting $`O(\log n)`$ bits total with arbitrary interleaving. The referee chooses the next speaker and question from the public history and independent randomness. Questions are free. Include all signaling in replies. The referee outputs a model from the transcript and its coins.

**Results.**

1. For $`1\le h\le n/2`$ in either model, learning is possible exactly when $`\Delta_n`$ is bounded below by an inverse polynomial at all sufficiently large sizes. One bit per observer suffices on the positive side, with polynomial work. No local work bound is needed on the negative side.
2. There is an explicit channel with negligible $`\Delta_n`$ learnable in either model at $`h=C_d n`$ with exponential work allowed inside a query or observer. There is another channel with the **same** $`\Delta_n`$ at every sufficiently large size still requiring larger groups than $`c_d n\log n`$ for some $`c_d\gt0`$. The equal-score comparison uses exact real channel parameters. A polynomial-bit version matches scores within exponentially small error.

The linear range and residue example are retrospective structural tests. The equal-score comparison was recorded before its test. The invariant for the smaller groups predicts feasibility in the two models, not local running time on the larger groups. Half is a certified fraction. No optimal constant is claimed.

## A transfer for partially retained likelihoods

Let $`P_i`$ denote one-observation laws, $i$ drawn once from a prior, and $Q$ a common reference. For bounded tests define

```math
\gamma_h=\sup_{|f|\le1}\mathbb E_i |P_i^{\otimes h} f-Q^{\otimes h} f|.
```

For each $i$ retain a submeasure $`L_i Q\le P_i`$ of mass $`m_i\ge1-\delta`$. For independent $i,j$ write $`x_{ij}=\langle L_i,L_j\rangle_Q`$. The centered **product** likelihoods have inner products

```math
G_{ij}=x_{ij}^{h}-m_i^h-m_j^h+1 .
```

For a test, sign the centered likelihoods by their discrepancies and bound the norm of their signed average by Cauchy–Schwarz. The lost mass costs at most $`h\delta`$. The average of $G$ is nonnegative since it is a squared norm. Thus

```math
\gamma_h\le h\delta+\sqrt{\mathbb E|G_{ij}|}
\le h\delta+
\sqrt{2\mathbb E(x_{ij}^h-1)_++4h\delta}. \qquad (1)
```

This is the signed argument of [RANK `db59365cc` (3)](j20-rank-linked.md#batches-and-adaptivity), compare [Feldman and Ghazi v1, Definition 3.12 and Lemma 3.13](https://arxiv.org/pdf/1703.00066v1#page=14). Here the one-sided bound avoids normalizing each retained measure. The same hidden $i$ occurs in every factor.

In particular if $`0\le L_j\le D`$ for $`D\ge1`$, then $`x_{ij}\le P_i L_j`$ and $`Q L_j\le1`$. Test the **untrimmed** unary law against $`L_j/D`$. This gives $`\mathbb E(x_{ij}-1)_+\le D\gamma_1`$, hence $`\mathbb E(x_{ij}^h-1)_+\le hD^h\gamma_1`$. This proves the fixed-arity bridge directly on the hard family of [`bc8b8da00` (5)](j20-value-signals.md#from-fixed-moments-to-arbitrary-bounded-tests). For any desired polynomial precision, discard $`|K-mq|\gt B\sqrt{n\ln n}`$ and readings whose reference mass is below an inverse power, with constants depending on that precision. The tail bound there survives its moment compression by adding this tail indicator to the columns matched before eliminating weights, increasing support by at most one. The bit marginal already matches to negligible error. On the remaining levels the reference binomial mass is inverse polynomial by Stirling, giving polynomial $D$. This argument alone does not handle large $h$.

Two consequences of small $`\gamma_h`$ will be used. A transcript of $s$ queries with tolerance $`\tau`$ can be answered along the reference path except with probability at most $`s\gamma_h/\tau`$ by Markov and a union bound. In the observer model, for $s$ groups and $b_0$ reply bits per group, average transcript TV from the reference is at most $`s2^{b_0}\gamma_h`$ by [`bc8b8da00` (8)](j20-value-signals.md#lower-bounds-and-transfer-to-communicating-observers) applied to whole groups. It uses rectangular leaves and the inequality $`(1-\prod r_i)_+\le\sum(1-r_i)_+`$ for likelihood ratios. Thus either model fails when these errors are small and a fixed output succeeds on little prior mass.

## Linear groups for arbitrary channels

Only necessity remains since the unary algorithm can ignore other records. Suppose the score is negligible along increasing sizes, meaning smaller eventually than each inverse polynomial along these sizes. Any failure of an inverse polynomial lower bound admits such a subsequence. Fix a large exponent $R$ as needed for the proposed polynomial budgets, put $`\eta=n^{-R}`$, and take $`R\ge4`$. We may choose the hard distribution depending on $R$.

### Separated assignments and a smoothing estimate

As in [`1779787cb` (2)](j20-value-hidden-count.md#a-large-separated-collection), assign one bit to each known prefix of $`d-1`$ bits by a permutation $`\sigma`$. Use a uniform prior on $`J\ge\exp((1/2-o(1))n\ln n)`$ assignments with mutual Hamming distance at least $`n/2`$, by greedily deleting balls of size at most $`(n+1)n^{n/2}`$. Write $`K_\sigma`$ for the resulting count and $U$ for uniform words. For distinct assignments and $`u,v\in[-\pi,\pi]`$,

```math
\left|\mathbb E_U e^{i(uK_\sigma+vK_\tau)}\right|
\le e^{-c_d n(u^2+v^2)}. \qquad (2)
```

Condition on the all-one prefix indicators, iid of probability $`u_0=2^{1-d}`$. Each assigned last bit compares a pair of prefixes. Greedy selection gives at least $`n/6`$ disjoint mismatched pairs along the permutation cycles. When just one indicator is active the corresponding fair bit contributes modulus $`\cos(u/2)`$ or $`\cos(v/2)`$, each case of probability $`u_0(1-u_0)`$. All other factors have modulus at most one. Average on the disjoint pairs and use $`1-\cos(u/2)\ge c u^2`$. This also gives the single-count estimate.

### A positive count law built from the transform

Write $`\beta=\mathrm{Bin}(m,q)`$, $`b=\sqrt{n\ln n}`$ and $`r=\sqrt{n/\ln n}`$. For a minimizer $`\nu`$ put $`g_1=g_n`$, $`g_0=1-g_n`$, $`a_t=\sum_k g_t(k)\nu_k`$. For any fixed $A$ there is a **subprobability** $`v`$ on $`O((\ln n)^2)`$ count levels in $`[0,m]`$ such that for both readings,

```math
\sup_{|z|\le A/r}
\left|\sum_k (v_k g_t(k)-a_t\beta_k)e^{z(k-mq)}\right|
\le n^{-10R}. \qquad (3)
```

Indeed [`773b7e984` (3)–(4)](j20-value-turns.md#the-binomial-transform-on-a-complex-disk) apply before using any turn bound, since every normalized indicator drift is negligible. Restrict $`\nu`$ to $`|k-mq|\le B b`$ for sufficiently large fixed $B$, obtaining (3) with room for another inverse power. Preserve the moments of both reading submeasures to order $`\lceil(\ln n)^2\rceil`$ by elimination of linearly dependent columns as in [`bc8b8da00`](j20-value-signals.md#sparsifying-without-paying-for-high-densities). Here the exponential argument is $`O_{A,B}(\ln n)`$, so the Taylor remainder is negligible. No discarded tail is restored in (3).

Set $`I=[q-D/r,q+D/r]`$ with $D$ sufficiently large depending on $`d,R`$. Define nonnegative weights, zero at $`k=n`$,

```math
\begin{aligned}
B_I(k)&=n\int_I (x/q)^k((1-x)/(1-q))^{m-k}\,dx,\\[0pt]
V(k)&=\beta_k B_I(k),\qquad W_t(k)=v_k g_t(k) B_I(k) \quad(0\le k\le m).
\end{aligned}
```

The full integral gives $`V(k)=1`$. On the shorter interval $`0\le V(k)\le1`$ and $`\mathbb E_U(1-V(K_\sigma))\le n^{-10R}`$. In fact $`V(k)`$ is the probability that the $`(k+1)`$-st order statistic of $n$ independent uniform numbers lies in $I$, by its density or [DLMF 8.17.5](https://dlmf.nist.gov/8.17). For $`|k-nq|\le Db/2`$ the two missing tails cost $`2e^{-\Omega(D^2\ln n)}`$ by binomial Hoeffding, as does the excluded count tail.

We use $`W_t(K_\sigma)`$ as the provisional word density at reading $t$ relative to $U$. The same positive multiplier applies to both readings, so normalizing by one common total preserves the **exact prescribed channel**.

### Bounding all frequencies and comparing the low ones

For a count array write $`\widehat W(u)=\sum_k W(k)e^{-iuk}`$. For any sufficiently large fixed $F$, on $`|u|\le F/r`$,

```math
|\widehat W_t(u)-a_t\widehat V(u)|\le n|I|\,n^{-10R},\qquad
\sup_u|\widehat W_t(u)|\le n|I|(a_t+n^{-10R}). \qquad (4)
```

Indeed in the integral put $`\lambda=\ln(x(1-q)/(q(1-x)))`$. Its weight before the factor $n$ is $`e^{-m D_{\rm KL}(q\Vert x)}e^{\lambda(k-mq)}`$ with Bernoulli divergence in nats. Apply (3) at $`z=\lambda-iu`$, with $A$ chosen after $D,F$. For the second inequality use nonnegativity and the first bound at zero, since $`\sum_k V(k)=n|I|`$ by the binomial theorem.

For distinct assignments replace each $W_t$ by $`a_t V`$ in the single or joint uniform expectations below. Fourier inversion, (2) and (4) give

```math
\begin{aligned}
\mathbb E_U W_t(K_\sigma)&=a_t+O(\eta^6),\\[0pt]
\mathbb E_U W_t(K_\sigma) W_t(K_\tau)&=a_t^2+O(\eta^6),\\[0pt]
\mathbb E_U W_t(K_\sigma)1_{\{K_\tau\in S\}}
&\le a_t\Pr_U(K_\tau\in S)+O(\eta^6)
\end{aligned} \qquad (5)
```

for any subset $S$ of counts. In detail each coefficient is bounded by $`2n`$ (also for the indicator). Inside the frequency square of side $`2F/r`$ the product error is $`O(n^2 n^{-10R})`$. Outside, the characteristic function is at most $`n^{-c_d F^2}`$, so choose $F$ large compared with $R$. The normalized integration domain has mass one. Finally use $`0\le V\le1`$ and its small missing mass. The constants may be chosen in order $`R,D,F,A,B`$.

### Likelihood composition

Normalize the two densities together by $`Z=1+O(\eta^6)`$ from (5). The resulting joint laws $`P_\sigma`$ have common count histogram supported on $`S=\mathrm{supp}(v)`$. Each gives mass one to its own count event. Every other assignment gives it mass $`o(1)`$ by (5), since $`\Pr_U(K_\tau\in S)=O_d(|S|/\sqrt n)`$. Thus any fixed model can succeed on at most one assignment even in word TV.

Use reference $`Q=U\otimes(a_0,a_1)`$ where $`a_t`$ are the reading masses in (3). Retain just rows with $`a_t\ge\eta`$, losing $`O(\eta)`$ mass per record. The retained likelihood there is $`W_t(K_\sigma)/(Z a_t)`$. By (4), or just its coefficient at zero, it is bounded by $`O_D(\sqrt{n\ln n})`$ independently of the inverse precision exponent in the power of $n$. By (5) the cross inner products are at most $`1+O(\eta^5)`$ for distinct assignments. Diagonals are at most the likelihood cap. Consequently, uniformly for $`h\le n/2`$,

```math
\mathbb E(x_{\sigma\tau}^{h}-1)_+
\le O(n\eta^5)+J^{-1}(C_D\sqrt{n\ln n})^{n/2}
\le O(n\eta^5)+e^{-(1/4-o(1))n\ln n}.
```

Equation (1) gives $`\gamma_h=O(\sqrt{n\eta})`$. Choosing $R$ larger than needed for the polynomial query or transcript budget proves necessity. The partial integral is what controls the diagonal cost of grouping. A bound by the worst inverse probability on a precision-dependent binomial band would not give this uniform linear fraction.

## A larger linear group can change the answer

Let $`L=\lceil n^{1/4}\rceil`$, $`k_0=\lfloor mq\rfloor`$ and

```math
S=\{0\le k\le n/2:\ k\equiv k_0\pmod L\},\qquad
g_n(k)=\tfrac12+1_{\{k\notin S\}}\frac{k-mq}{2n}. \qquad (6)
```

The score is negligible. Indeed condition uniform words on $`K\in S`$. The bit is then fair and independent. For any unary pair cell, the probability differs negligibly from the unconditioned word probability, with the reading taken fair in both comparisons. To see this, expand the residue indicator using frequencies $`u=2\pi j/L`$ represented in $`[-\pi,\pi]`$ and invert the Hamming count at frequency $v$. Each untouched block contributes $`\mathbb E e^{i(uB+vJ)}`$ for fullness $B$ and number of ones $J$. For $`u\ne0`$ its modulus is at most $`1-c_d/L^2`$ uniformly in $v$. Squaring and comparing zero with singleton and full patterns gives a deficit at least a constant times

```math
\mathrm{dist}(v,2\pi\mathbb Z)^2+
\mathrm{dist}(u+dv,2\pi\mathbb Z)^2\ge c'_d |u|^2 .
```

At least $`n-2`$ blocks are untouched. Deleting counts above $`n/2`$ costs exponentially little, and the conditioning probability is $`1/L`$ up to negligible error by the same calculation. Normalizing by $`M=\mathbb E[(n-K)/n]\ge1/2`$ proves the score bound.

### Forcing the progression or finding the partition directly

Use the two-zero test weighted by the reading minus $`1/2`$. Its population same-block minus different-block contrast, by [`8bec9e375` (2)](j20-value-count-bit.md#four-measurements-of-each-pair), is

```math
\frac{1}{4(1-q)^2}
\sum_{k\notin S,\ k\lt n}p_k
\frac{(n-k)(k-mq)^2}{2n^2 m}. \qquad (7)
```

All coefficients shown are at least $`c_d n^{-3}`$ since $`mq`$ is on a fixed rational grid and any integer equal to it belongs to $S$. Estimate all pair means within $`n^{-8}`$. At empirical range above $`10n^{-8}`$ the usual midpoint rule recovers the partition. Otherwise (7) forces $`O_d(n^{-5})`$ mass outside $`S\cup\{n\}`$.

Estimate the all-one probability within $`1/256`$. If the estimate exceeds $`1-1/32`$ use the all-one word with its reading. Otherwise the probability of a nontrivial word is bounded below by a positive constant. In the small-range case a group of $`C_d n`$ independent words then has, with probability tending to one, at least $`A_d n`$ nontrivial words and none off the allowed levels, for any required fixed $`A_d`$ by taking $`C_d`$ large enough. Ignore all-one words. An observer searches all partitions for one whose counts on **every** remaining word belong to $S$, with a fixed tie and failure rule. The search does not use the readings. We next show uniqueness.

### Why wrong partitions fail together

Fix a wrong partition with $j$ of its blocks missing from the true partition. For each $`k\in S`$ a uniform word at true count $k$ passes its test with probability at most

```math
\min\{1-c_d,\ C'_d(1/L+1/\sqrt j)\}. \qquad (8)
```

Choose greedily at least $`j/d^2`$ of the wrong blocks meeting pairwise disjoint collections of true blocks. Each wrong block meets at least two true blocks, and each true block it meets contains a position outside it. Choose one pivot position per selected wrong block and expose everything except the pivots. Call a pivot active if all other positions of its wrong block are one and a designated outside position of its own true block is zero. This condition is already determined. Reveal the inactive pivots as well. The active pivots remain independent fair bits even given $K=k$, since they cannot affect true fullness and words are uniform on that level. The wrong count is now a constant plus a fair binomial on the number of active pivots.

Here are uniform activation bounds. The true full blocks form a uniform subset of size $k$. For each selected neighborhood the probability all its at most $d$ blocks are nonfull is bounded below by a positive constant for $`k\le n/2`$ and large $n$. These events have nonpositive pairwise covariances on disjoint neighborhoods, by sampling without replacement. Thus except with probability $`O_d(1/j)`$ a positive fraction of the neighborhoods are entirely nonfull, by Chebyshev. Given the full subset, nonfull patterns are drawn independently. In each such neighborhood activation has probability bounded below since one may realize the required ones inside the wrong block with zeros outside it. Independence and Chebyshev give $`\Omega_d(j)`$ active pivots with the same order of failure probability. Even for one chosen neighborhood the unconditional activation probability is bounded below.

With one active pivot the pass probability is at most half, since consecutive counts cannot both pass. With $s$ active pivots the largest probability of a residue modulo $L$ is at most

```math
\frac1L\left(1+2\sum_{l=1}^{\lfloor L/2\rfloor}e^{-c s l^2/L^2}\right)
\le \frac1L+\frac{C}{\sqrt s}
```

by the fair binomial characteristic function and an integral bound. This proves (8).

The number of rivals with $j$ missing blocks is at most $`\binom nj(dj)!\le n^{O_d(j)}`$ by repartitioning the missing true blocks. For $`j\le\sqrt n`$ their total is subexponential and the first bound of (8) suffices over $`A_d n`$ words. For larger $j$ the second bound is $`O_d(n^{-1/4})`$ and a sufficiently large constant $`A_d`$ beats the total $`n^{O_d(n)}`$. Independence here is conditional on the entire list of true counts. This proves uniqueness uniformly over the allowed histogram.

### From one batch to one reusable model

One query for each coordinate pair asks whether the chosen partition groups them together. Its expectation is within $`o(1)`$ of the correct bit, so tolerance $`1/8`$ suffices simultaneously for all these queries. One-bit observers on independent batches can instead estimate each answer to this precision with $`O(\log n)`$ repetitions per pair and a union bound. Each batch makes its own choice. The argument uses uniqueness to ensure compatibility across batches. The preliminary unary tests use polynomially many observations and can be padded to the same group size. After recovery use the $`n+1`$ count indicators to learn the histogram to TV $`1/32`$ by clipping and normalizing estimates at tolerance $`1/(128(n+1))`$. Taking the failure budgets of the sampling stages to sum to at most $`1/4`$ gives the stated result.

The local search costs $`\exp(O_d(n\log n))`$ time by enumerating partitions. A batch can be stored in $`O_d(n^2)`$ bits and the search run sequentially over candidates. Checking each candidate requires polynomial work. This is a statement about group size, query count and communication, with no efficient local discovery claim at the larger size.

## Equal unary scores with different composition costs

The test was to match the score of (6) with the affine family

```math
g^\rho_n(k)=\tfrac12+\rho(k-mq)/(2n),\qquad 0\le\rho\le1 .
```

For this family $`\Delta_n(\rho)\ge c_d\rho/n^2`$. To see it, fix a vector $`\nu`$ in the score program with objective $z$ and put $`t=k/m`$. Use [the drift operator in `773b7e984` (2)](j20-value-turns.md#if-all-pair-differences-are-small). A weight $`f(H)`$ of supremum $F$ has drift expectation of modulus at most $`O_d(n F z)`$, by summing cell bounds. The unit weight gives $`|\mathbb E_\nu t-q|\le O_d(nz)`$. The Hamming variables of that operator have means $`a+c j`$ with $`c=d/(2(1-q))`$ and a fixed intercept for each size. Weighting by $`H-a-cmq`$ gives

```math
\left|c\,\mathbb E_\nu[m(t-q)^2-(1-q)t]\right|\le O_d(n^2 z).
```

Hence either $`z\ge c'_d/n^2`$ or $`m\mathbb E_\nu(t-q)^2\ge q(1-q)/2`$. In the latter case the reading minus one half gives drift $`\rho m\mathbb E_\nu(t-q)^2/(2n)`$ of order at least $`\rho/n`$, bounded above by $`O_d(nz)`$. This proves the bound.

The optimum is continuous in $`\rho`$ by uniform continuity on the compact domain, and zero at zero by the uniform word law. The score of (6) is negligible. Thus it is attained at some negligible $`\rho_n`$ for each sufficiently large $n$. Rounding to $n$ fractional bits changes the score by $`O_d(n2^{-n})`$ at most by the coefficient bound. Exact equality uses existence of a real parameter, without requiring an exact finite encoding.

For the affine member the reading can be replaced by an independent fair bit at negligible TV cost on polynomially many observations. The [batch lower bound of `1779787cb`](j20-value-hidden-count.md#a-different-obstruction-for-bounded-expectations) applies through $`c_d n\log n`$ words at fixed accuracy. Specifically on its separated family the mean absolute discrepancy of every bounded batch test from the reference is negligible because at any inverse polynomial threshold the fraction violating it is exponentially small by the centered Gram estimate there. Integrating independent readings preserves this statement, and adding the negligible perturbation preserves it as well. Equation (8) of [`bc8b8da00`](j20-value-signals.md#lower-bounds-and-transfer-to-communicating-observers) transfers this to interleaved observers. This is a failure of the scalar to determine the larger-group cost even with exact score matching.

## Resource ledger and verification

The group model pays for independent words sharing **one** hidden partition, and counts outgoing communication separately from the observations and local time. In both positive regimes a stored partition and histogram need $`O_d(n\log n)`$ bits beyond the channel at fixed accuracy. Draw a count, a uniform subset of full blocks and uniform independent nonfull patterns elsewhere, then draw the reading. Rational tables give expected polynomial bit simulation. Approximating the reading probabilities uniformly within $`\eta`$ costs at most another $`\eta`$ joint TV. Reusing one sampled word in arbitrarily many adaptive inspections preserves this error by contraction. The full ungrouped offline sample order at fixed accuracy stays $`\Theta_d(n\log n)`$ by [`8bec9e375`](j20-value-count-bit.md#samples-inference-and-reuse). The changed cost is the amount of co-located data needed under the specified observation and communication restrictions.

[Python](j20-value-batches.py) checks 1,428 partial beta identities, 240 retained Gram entries, 22,428 exact pivot fibers and 1,302 affine drift cases. [Lean](j20-value-batches.lean) verifies six scalar steps for the tensor, centering, absolute mean, real product perturbation and two drifts at trust zero with only `propext`, `Classical.choice` and `Quot.sound`. The Fourier, concentration, matching and protocol arguments are hand proofs. Independent review, priority and a characterization of larger groups remain open.
