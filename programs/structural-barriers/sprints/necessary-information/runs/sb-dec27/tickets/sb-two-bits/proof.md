# Two first bits and one exact second bit give a sublinear chain

**Candidate for the [chain obligation](../../../../../../OBLIGATIONS.md).** Yes, the conversion is uniform. For every $`\epsilon\gt0`$, for all sufficiently large optimal fractional rectangle weights $w$, the chain can have both lengths at most $`\epsilon w`$. The threshold on $w$ is independent of the alphabets. The [three-bit construction](https://github.com/amcnamara/research-complexity/blob/ef31cfb99cff70ebb94736a3347a342b72641640/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-first-three/proof.md) on the [linear lower-bound family](https://github.com/amcnamara/research-complexity/blob/9d20bcc38cae2f78083b45fe3da375358b599753/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-short-input/proof.md) would therefore give a sharp threshold in **bits** when the second code is one exact bit.

The proof uses [conditional resampling](https://github.com/amcnamara/research-complexity/blob/0dabeeaf6271865ea66944ee0cb01d20db0c9dff/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/resampling.md) and a [refinement lemma](refinement.md). Average the four-label code over a long but fixed walk. This makes the supplier's vector close to a vector known to the observer. A comparison with a more detailed walk shows that the supplier's actual tiles largely agree with one another under the averaged code. A short list of tiles then lets the observer remove large groups of conflicting predictions. Only the coarser walk is used by the protocol.

## Contract and reduction

The finite partial Boolean task is defined exactly where $`P(x,z)\land Q(y,z)`$. Its separate codes are $`D_1(\alpha(x),y,z)`$ with pointwise error at most $1/3$ and $`D_2(\beta(x,y),z)`$ exact, with $`|\alpha|\le2`$ and $`|\beta|\le1`$. We seek $`D(B(A(x),y),z)`$ of pointwise error at most $1/3$. All lengths are fixed maxima in bits including padding and control. Only the observer receives $A$ and only the reader receives $B$. Private inputs precede independent public coins. Descriptions and computation are free. There is no other channel. Tapes can be grouped by the finite maps they induce. Fix the exact code on a tape good throughout the finite domain.

Write $`E=\{z:D_2(0,z)\ne D_2(1,z)\}`$, padding the second code and assigning defaults as needed. Outside $E$ the reader needs no information. On $E$ convert the first answer to the sign of the corresponding second label, using $+1$ for label one and $-1$ for zero. Denote the true sign by $`b(x,y)`$. Crucially it is the **same** for all active legal questions at fixed $x,y$.

First take $n$ complete rectangles $`L_i\times R_i`$ inside $P$ and require the result on their union, with $`Q(y,z)`$ and $`z\in E`$ also required. Here and below

```math
S(x)=\{i:x\in L_i\},\quad
G(y)=\{i:R_i\cap E\cap Q_y\ne\varnothing\},\quad
Q_y=\{z:Q(y,z)\}.
```

For every $`i\in G(y)`$ fix one question in that intersection in public order. Let $`d_i(y)`$ be the four signs predicted by the converted first decoder at that question, as a function of the public tape. Use arbitrary signs at inactive indices. Write $f(x)$ for the four indicators of the first message on the same tape. Work in the real Hilbert space with inner product the sum over labels averaged over tapes. Thus $`\|f(x)\|=1`$, $`\|d_i(y)\|=2`$, and on **every** pair of inputs

```math
i\in S(x)\cap G(y)\quad\Longrightarrow\quad
b(x,y)\langle f(x),d_i(y)\rangle\ge1/3.
\qquad (1)
```

Completeness of each rectangle gives (1), even for pairs absent from the law used below.

Fix any $`0\lt \epsilon\lt 1`$. We construct, for every law on the required triples, a distributional chain using at most $`\epsilon n`$ bits per message eventually and having success at least $`1/2+1/100`$. The cutoff on $n$ will depend only on $`\epsilon`$. If there are no such triples use the trivial chain. The proof uses only the marginal law of $X,Y$ until the reader chooses its answer.

## Parameters and transcripts

Use binary entropy $`H_2`$. Choose $`0\lt \sigma\lt 1/4`$ with $`H_2(\sigma)\lt \epsilon/4`$. Use $`K=10^{10}`$ and $`\gamma=10^{-12}`$ in the [refinement lemma](refinement.md#choosing-the-error-after-the-transcript-size-is-known). Given the current reverse bit count $R$, set a sparse message budget by choosing $`0\lt \rho\lt 1/4`$ so that

```math
2^R H_2(\rho)\lt \epsilon/4.
\qquad (2)
```

Fix any such choice for every count in advance. Put $`a=\rho^2\sigma/16`$. Choose $`0\lt \eta\lt 1`$ and $`0\lt \delta\lt 1`$ so that

```math
K\sqrt\eta\le10^{-6}a,\qquad
K(K+1)\delta\le10^{-12}\eta.
\qquad (3)
```

These choices specify the precision function of that lemma. Use the forward block $B_0$ below as its designated block. Retain the coarse transcript $C$ from the stopping step. In the rest of the argument $`U=(X,C)`$, $`V=(Y,C)`$, $P_0$ denotes conditional expectation given $V$ on functions of $U$, and $`T=P_0^*P_0`$. Use (2) and (3) at the retained count. Write

```math
h_k=T^k f,\qquad h=h_K,\qquad g=P_0 h,\qquad
s_i^k=\langle h_k(U),d_i(Y)\rangle.
```

All forecasts use the chosen law and finite public maps. Each side can compute its own forecasts from its variable. For now picture both sides knowing $C$. We charge the forward simulation below.

## When to give an answer

At a current transcript let $D$ be the suppliers with $`\|h_k-h_{k+1}\|\lt 3/10`$ at every step $`1\le k\lt K`$. This event has probability at least $1/6$ by [the later-step bound](https://github.com/amcnamara/research-complexity/blob/0dabeeaf6271865ea66944ee0cb01d20db0c9dff/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/resampling.md#later-steps). The designated block sends this membership bit and the deterministic $`O(\log(n+1))`$-bit probes from [the forward estimate](https://github.com/amcnamara/research-complexity/blob/0dabeeaf6271865ea66944ee0cb01d20db0c9dff/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/resampling.md#few-reversals-after-a-short-forward-message). Thus except with probability $`10^{-5}`$ the estimates of **all** $`s_i^0,s_i^1`$ are within $`10^{-3}`$. The estimates use only $V$ and the block.

At the stopping step select any index with opposite estimated signs and both magnitudes at least $`8/25`$, if one exists. Proceed only on $D$ with **no selection**. This has probability at least $1/36$. For clarity, appending the block alone increases the first squared projection norm by at most $`\gamma`$ by the refinement lemma. It leaves the supplier information unchanged. The new first resampling scores therefore differ from the old by at most $`10^{-3}`$ simultaneously except with probability $`4\cdot10^{-6}`$. The new kernel stays inside $D$ on starts there because the block contains the flag. Conditional on $D$, use the observer test that accepts the selected first sign and rejects if there is no selection. Its score $`p-4r/3`$ in the [resampling inequality](https://github.com/amcnamara/research-complexity/blob/0dabeeaf6271865ea66944ee0cb01d20db0c9dff/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/resampling.md#a-bound-for-an-observer-selected-test) is at most $1/6$. On accurate selections it is at least $`613/3000`$, on no selection zero, and always at least $`-4/3`$. With conditional error at most $`84/10^6`$, this bounds the **selection probability** by $5/6$ as well. This calculation uses the new kernel only in the test. The forecasts for the protocol remain the coarse ones.

On proceeding with accurate estimates, any index whose scores at steps zero through $K$ all have magnitude at least $`13/40`$ keeps its original sign. A first reversal would trigger selection. Each later step changes the score by less than $`2(3/10)`$, too little for a reversal.

## Which true tiles keep their scores?

For a vector $u$ define the conflict of two distinct tiles by

```math
c_{ij}(u)=\max\left(\{0\}\cup
\left\{\min\big(t\langle u,d_i(y)\rangle,-t\langle u,d_j(y)\rangle\big):
 i,j\in G(y),\ t\in\{-1,1\}\right\}\right).
\qquad (4)
```

The maximum ranges over **all** observers in the task. Each function is symmetric and $2$-Lipschitz. Put $`c_{ii}=0`$. Call a true tile $`i\in S`$ weak if at some step $`1\le k\le K`$ and some observer with $`i\in G(y)`$ its score using $`h_k`$ has magnitude below $`13/40`$. This test is available to the supplier, with no actual observer input.

We claim that outside probability $`4\cdot10^{-6}`$ the coarse supplier has both properties

```math
\#\{\text{weak tiles}\}\le a n,\qquad
\#\{(i,j)\in S^2:c_{ij}(h)\ge0.16\}\le a n^2.
\qquad (5)
```

Use tildes for the fine transcript and its operator. Both laws are evaluated on the same underlying inputs. By (2) of the refinement lemma, simultaneously for all $`k\le K`$ we have $`\|h_k-\widetilde h_k\|\le10^{-3}`$ outside probability $`10^{-6}`$. By its endpoint bound (3) and our choice of $`\delta`$, all directional endpoint variances $`v_k(\widetilde U)`$ are at most $`10^{-6}\eta`$ outside another $`10^{-6}`$.

For an event $A$ on fine suppliers, the mass of starts in $A$ with $`\widetilde T^k 1_A\lt \eta`$ is at most $`\sqrt\eta`$. Indeed call this set $J$. Positivity of the transition probabilities and the positive semidefinite contraction fixing constants give

```math
\Pr[J]^2\le\langle 1_J,\widetilde T^k1_J\rangle
\le\langle 1_J,\widetilde T^k1_A\rangle\le\eta.
```

Apply this to membership of a single tile for each step, and to simultaneous membership of each ordered pair at step $K$. By (3) of this proof and Markov's inequality, except for two more events of probability at most $`10^{-6}`$ each, at most $an$ true tiles fail the single return bound at some step and at most $`a n^2`$ true pairs fail the pair return bound.

Fix any remaining start and any observer $y$. At a step with a return probability at least $`\eta`$, the endpoint score for a specified tile deviates from its fine mean by more than $`0.004`$ with probability at most $`4\cdot10^{-6}\eta/(0.004)^2=\eta/4`$. For a pair, both scores therefore approximate their fine means on **some** returning endpoint. The same holds for one tile. For active tiles (1) applies at this endpoint. Hence a single returning tile has coarse score magnitude at least

```math
1/3-0.004-2\cdot10^{-3}\gt 13/40.
```

For a returning pair the two coarse scores at step $K$ have the same sign whenever both tiles are active. The simultaneous variance bound takes a supremum over directions. The returning endpoint may depend on $y$ and on the tiles. There is no union bound over observers. This proves (5), which itself depends only on the coarse supplier. The fine transcript is never used in the chain.

## Two nearby vectors suffice

The supplier uses $h$ and the observer uses $g$. By diagonalization of $T$,

```math
\mathbb E\|h-g\|^2=\langle h,(I-T)h\rangle
\le\max_{0\le t\le1} t^{2K}(1-t)
\le\frac1{2K+1}.
```

The last bound follows by summing the first $`2K+1`$ powers of $t$. Thus $`\|h-g\|\le0.005`$ except with probability at most $`2\cdot10^{-6}`$. On this event all conflicts differ by at most $`0.01`$.

The supplier sends a failure flag if (5) fails. Otherwise perform the following operations, all from the coarse variables. Call a true vertex bad if it is weak or has more than $`\rho\sigma n/4`$ true neighbors with conflict at least $`0.16`$ at $h$. By (5) at most $`a n+\rho n/4\le\rho n/2`$ vertices are bad.

1. Start with all $n$ indices remaining. While a nonbad true index has more than $`\sigma n`$ remaining neighbors with conflict at least $`0.20`$ at $h$, name it as an anchor and remove these neighbors. The anchor itself can come from anywhere in the original nonbad true set. There are at most $`1/\sigma`$ anchors.
2. Send the anchor indices and the set of exceptions consisting of the bad vertices and **all true** neighbors with conflict at least $`0.16`$ at $h$ of any anchor. This set has size at most $`\rho n/2+(1/\sigma)\rho\sigma n/4\le\rho n`$.
3. If an exception is active, the observer uses its estimated step-zero sign as the whole answer and sends just this label with control. This is correct on accurate estimates by (1).
4. Otherwise start again from all indices at the observer. Delete the neighbors of the anchors having conflict at least $`0.18`$ at $g$. In this residual set mark every vertex with more than $`\sigma n`$ residual neighbors at conflict at least $`0.24`$ at $g$, and delete all marked vertices simultaneously.

Under the distance bound, the observer's first deletions include all supplier deletions. Every true vertex deleted there was an exception. A remaining nonbad true vertex cannot be marked. Its counted neighbors lie within the supplier residual and all have conflict at least $`0.20`$ there, so the supplier stopping rule applies. Thus every true active vertex survives in case 4.

Keep only surviving active vertices with $`|\langle g,d_i(y)\rangle|\ge0.30`$. Label them by the corresponding sign. Every true active vertex is kept with the correct sign when proceeding on the good events, since its magnitude at $h$ is at least $`13/40`$, the change is at most $`0.01`$ and its sign persisted from step zero. Two kept vertices of opposite signs have conflict at least $`0.30`$ at $g$, witnessed by this very $y$. Consequently if both signs occur there are at most $`\sigma n`$ vertices of each sign.

## The reader and overlapping tiles

The observer sends a default sign and a sparse set of exceptions to that sign. For disjoint tiles it could simply list the smaller sign class. With overlap, filter first. For every kept pair whose right sides meet on $`E\cap Q_y`$ use the first decoder on one fixed question in that intersection. Use a fresh block of $`O(\log(n+1))`$ first-code repetitions supplied in the first message. By the pointwise bound, independent majority and a union bound, the probability of any error on a legal pair comparison is at most $`10^{-5}`$. The repetitions can be fixed for the distribution or used as fresh public randomness. Remove any vertex whose sign disagrees with any incident comparison, using the original kept list throughout this check.

Every comparison incident to a true vertex is legal by rectangle completeness. Thus every true active vertex survives. Any other survivor covering the actual question must agree with a true survivor covering that question, since the two were compared. Send the sole sign if unanimous, otherwise send one default sign and the indices of the opposite sign, at most $`\sigma n`$. The reader switches the default if any listed right side contains its question. This uses only the public rectangles and report. It never needs the identities of representatives chosen from a private class. Use arbitrary fixed defaults in unused cases, including empty lists.

## Cost and success

Each sparse set of size at most $`t n`$ for $`0\lt t\lt 1/2`$ can be recorded in at most $`nH_2(t)+1`$ bits by ranking the subsets, by the binomial bound. The report therefore costs at most $`n H_2(\sigma)+O(1)`$, including flags, with a fair independent guess on abstention.

For the first message, tabulate **all** supplier responses in the coarse transcript, the designated block, anchors, flags and supplier exceptions for every possible string of reverse bits, padding as necessary. The supplier uses its own input and hypothesized reverse bits in order. The observer follows its actual local rules and reads the corresponding forward responses. No answer from the observer is sent to the supplier. The overlap repetitions are sent once. The total is bounded by

```math
2^R nH_2(\rho)+O_\epsilon(\log(n+1)).
```

The coarse transcript has a uniform reverse bound and logarithmic forward cost by the refinement lemma. The fine transcript would not justify this accounting. Its reverse count could grow after (2) was chosen. The proof uses it solely to establish (5). By (2) and the choice of $`\sigma`$, both lengths are at most $`\epsilon n`$ eventually.

Proceed on the stated event unless the supplier flags failure, otherwise guess. The probability of proceeding before that extra flag is at least $1/36$. Off a union of events of probability less than $`10^{-4}`$, there is no extra flag and the answer on proceeding is correct. The events are inaccurate estimates, failure of (5), excessive distance and a legal comparison error. Success is at least $`1/2+1/72-10^{-4}\gt 1/2+1/100`$.

## Uniform pointwise conclusion

Finite minimax gives a mixture of chains of these same maximum lengths with success at least $`1/2+1/100`$ on **each** required triple. Indeed every input law has a deterministic response attaining the average bound by fixing the coins. Round the mixture to sufficiently fine dyadic probabilities to retain advantage at least $`1/200`$. A fixed odd number of independent copies with majority reduces error below $1/8$ by the bounded independent sample estimate. Concatenate the supplier messages and likewise the reports. This constant factor is independent of $`\epsilon`$.

Finally sample $`n=\lceil8w\rceil`$ rectangles independently from an optimal fractional cover, with dyadic probabilities at least half the normalized weights, as in the [sampled cover argument](https://github.com/amcnamara/research-complexity/blob/189b86e5dfcbbd1bf0571d997693b8305ea1e90b/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-random-cover/proof.md). The miss probability for a fixed legal pair is at most $`e^{-4}`$. Conditional on any covering sample the preceding chain applies with fresh coins. Total error is below $1/3$. For $`z\notin E`$ simply use the common prediction. Choosing the intermediate $`\epsilon`$ arbitrarily small absorbs both constant factors, proving the claim.

**Scope.** This is a hand proof for the specified access order with no effective rate claimed beyond uniform sublinearity. The first independent test should check the two transcripts in (5) and the order of choices in (2) and (3), then the simultaneous first-step test and the protection of true vertices in the two different conflict graphs. The proof does not establish independent priority or a class separation.
