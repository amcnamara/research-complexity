# A uniform power saving for two first bits and one exact second bit

**Candidate for the [chain obligation](../../../../../../OBLIGATIONS.md).** Yes. There exist absolute $`C_0,\gamma\gt0`$ giving both message lengths at most $`C_0 w^{1-\gamma}`$. The exponent below is very small. The argument does not give a sharp exponent.

Assume a partial Boolean function on finite alphabets with nonempty domain exactly $`P(x,z)\land Q(y,z)`$. Let $w$ be the minimum weight of a fractional cover of $P$ by complete rectangles inside it. The separate codes are $`D_1(\alpha(x),y,z)`$ with at most two bits and pointwise error at most $1/3$, and $`D_2(\beta(x,y),z)`$ exact with at most one bit. We require pointwise error at most $1/3$ for $`D(B(A(x),y),z)`$. Each legal input is fixed before independent public coins. Descriptions and local work are free. Lengths are fixed binary maxima counting all flags, indices and padding.

The [qualitative proof](https://github.com/amcnamara/research-complexity/blob/734ece42794c8ff009d05d7b5554677a3df28e31/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/proof.md) has an [independent review](https://github.com/amcnamara/research-complexity/blob/27305dbe9de308ef517c17b7137cecea7ae875ff/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-two/review.md). I retain its resampling test, graph argument and overlap check. The change is to [directional tails on surviving paths](tails.md) in place of a second transcript with very small variances. The new work needs independent review. In particular the order of choosing the exponent matters.

## Tiles and signs

First use any $n$ complete rectangles $`L_i\times R_i`$ inside $P$ and require success only on legal inputs with $`(x,z)`$ in their union. We will sample them at the end. Fix the exact code on a tape good throughout, possible by finiteness. Pad both codes and supply defaults everywhere. Let $`E=\{z:D_2(0,z)\ne D_2(1,z)\}`$. Elsewhere the answer is known from the question. At $`z\in E`$ invert the decoder so the target is the sign $`b(x,y)\in\{-1,1\}`$ of the exact label. The reader can undo the inversion. The sign is common to all informative legal questions for the pair.

Set $`S(x)=\{i:x\in L_i\}`$, $`Q_y=\{z:Q(y,z)\}`$ and $`I(y)=\{i:R_i\cap E\cap Q_y\ne\varnothing\}`$. Call a tile true if in $`S(x)`$ and active if in $`I(y)`$. For each active tile take a fixed witness question in that intersection. Let $`d_i(y)`$ be the four sign outputs of the inverted first decoder at that witness, as functions of its tape, and use any signs on inactive tiles. Let $`f(x)`$ be the four indicators of the transmitted label. Use the real Hilbert inner product summing over labels and averaging over the tape. Tapes group into finitely many induced maps. Thus $`\|f(x)\|=1`$, $`\|d_i(y)\|=2`$, and

```math
i\in S(x)\cap I(y)\quad\Longrightarrow\quad
 b(x,y)\langle f(x),d_i(y)\rangle\ge1/3 .
\qquad (1)
```

Completeness of the rectangles gives this for every pair, even those absent from a chosen input law.

Fix an arbitrary law on required triples with $`z\in E`$. Empty restrictions need no messages. Until decoding, we use only its $`X,Y`$ marginal. We seek success above $`1/2+1/100`$ under this law, at uniform maximum lengths.

## Choosing the exponent before the walk

Use the constants $`K,L,M`$ of [the lemma](tails.md#statement), including $`L=10^{44}`$ and the displayed choice of $M$ in [the stage bound](tails.md#a-bounded-number-of-stages). Set

```math
D_*=(201L)^M,\qquad \gamma=\frac1{2(D_*+2)},\qquad h=n^\gamma .
```

Assume first $`h\ge4`$. At a stage with $R$ reverse bits already in the transcript choose

```math
\sigma=h^{-2},\qquad \rho=2^{-R}\sigma,\qquad
a=\rho^2\sigma/16,\qquad
\theta=10^{-32}a,\qquad \eta=8K\theta .
\qquad (2)
```

The designated block specified below uses only forward bits. The next reverse count $`R'`$ if the stage is retained satisfies, with $`l=\log_2 h\ge1`$,

```math
\begin{aligned}
R'&\le R+L\log_2(2/\theta)\le R+L(112+2R+6l),\\[0pt]
R'+l&\le201L(R+l).
\end{aligned}
```

Thus at the stopping transcript $`R\le D_*l`$, $`2^R h^2\le\sqrt n`$ and $`2^R\rho=h^{-2}`$. The total forward length in the transcript is $`O(\log(n+1))`$ with absolute constants, since at most $M$ stages were retained. The stage count does not depend on $h$ or the precisions in (2).

Write $`U=(X,C)`$, $`V=(Y,C)`$ at each transcript. To avoid confusion with the predicate, write $`P_0`$ for conditional expectation given $V$ on functions of $U$. Use

```math
T=P_0^*P_0,\qquad h_k=T^k f,\qquad H=h_K,\qquad
g=P_0 H,\qquad s_i^k=\langle h_k(U),d_i(Y)\rangle.
```

The supplier can compute $`h_k`$ and the observer can compute $g$ from their respective variables. The two-way transcript will be simulated by a single table sent forward.

## The designated block and the probability of proceeding

At every stage use the [parent sign test](https://github.com/amcnamara/research-complexity/blob/734ece42794c8ff009d05d7b5554677a3df28e31/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/resampling.md#enforcing-both-properties-together). The supplier sends a flag for

```math
D_0=\{U:\|h_k-h_{k+1}\|\lt3/10\text{ for all }1\le k\lt K\}
```

and probes allowing estimates of all $`s_i^0,s_i^1`$ to within $`10^{-3}`$ except on mass at most $`10^{-5}`$. This costs $`O(\log(n+1))`$ bits by the hyperplane argument of the lemma applied to $`f,h_1`$ and the $n$ unit test directions $`d_i(Y)/2`$, fixing the probes at this stage. These forecasts are computed before appending the block. The following checks use the stopping stage.

The spectrum of $T$ is in $`[0,1]`$. Subtracting the constant vector with four entries $1/4$ leaves squared norm $3/4$ for $f$ and does not change consecutive differences. For $`0\le t\lt1`$ the sum of $`t^{2k}(1-t)^2`$ from $`k=1`$ is $`t^2(1-t)/(1+t)\le t(1-t^2)/4\lt1/10`$. At one the differences vanish. Hence the expected sum of squared differences is at most $3/40$, giving $`\Pr[D_0]\ge1/6`$.

Select any index with opposite estimated signs and both estimated magnitudes at least $`8/25`$, or none if impossible. Proceed on $`D_0`$ with **no selection**. We verify the probability using the observer variable extended by this block alone. The supplier variable is unchanged. Calling the resulting resampling operator $`T'`$, nested projection and part 2 of the lemma give

```math
\|(T'-T)f\|_2^2\le10^{-100}.
```

Consequently outside mass at most $`4\cdot10^{-94}`$ all corresponding first-step scores change by at most $`10^{-3}`$. The extended kernel stays inside $`D_0`$ when starting there, since both parties know the flag. On this set it equals the kernel of the conditioned law.

For that law use a fresh first-code tape and accept exactly when the selected test returns its estimated step-zero sign, rejecting on no selection. For any such observer test let $p$ be acceptance on $f$ and $r$ acceptance on $`T'f`$. The [resampling inequality](https://github.com/amcnamara/research-complexity/blob/734ece42794c8ff009d05d7b5554677a3df28e31/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/resampling.md#a-bound-for-an-observer-selected-test) gives $`p-4r/3\le1/6`$. Indeed for a fixed tape the four coordinates of $`P'_0(I-4T'/3) f`$ sum to $-1/3$ and have combined squared norm at most $1/9$, since $`1-9t(1-4t/3)^2=(1-t)(1-4t)^2`$. Here $`P'_0`$ uses the extended observer. Summing positive parts and applying Cauchy–Schwarz gives the bound. The selected test is determined by that observer and the fresh tape.

On accurate selections the contribution to $`p-4r/3`$ at the given start and observer, averaged over the fresh tape, is at least $`613/3000`$ since the opposing margins are at least $`0.318`$. No selection contributes zero and every contribution is at least $`-4/3`$. Conditional on $`D_0`$, inaccuracy has probability below $`10^{-4}`$. Thus selection has conditional probability less than $5/6$ and proceeding has probability at least $1/36$.

On proceeding and accurate original estimates, any score sequence with all magnitudes at least $`13/40`$ retains its step-zero sign. The first change would trigger selection if at step one. Later steps change a score by less than $`2(3/10)`$. This conclusion uses the **original** forecasts at the stopping transcript.

## Keeping the true tiles

Use the [good paths and returns](tails.md#returning-on-good-paths) at the stopping transcript. Call a true tile weak if at some $`1\le k\le K`$ and some $y$ activating it, $`|\langle h_k(U),d_i(y)\rangle|\lt13/40`$. Define the conflict between distinct tiles at vector $u$ by

```math
c_{ij}(u)=\max\left(\{0\}\cup
 \{\min(t\langle u,d_i(y)\rangle,-t\langle u,d_j(y)\rangle):
 i,j\in I(y),\ t\in\{-1,1\}\}\right)
```

and $`c_{ii}=0`$. These are symmetric and $2$-Lipschitz. The supplier may range over every observer, including those absent from the law. We claim that except on mass at most $`10^{-6}`$ both bounds hold,

```math
\#\{\text{weak true tiles}\}\le an,\qquad
\#\{(i,j)\in S(X)^2:c_{ij}(H)\ge0.16\}\le an^2 .
\qquad (3)
```

Exclude starts outside the common survival set $`S_*`$ at cost at most $`4K\cdot10^{-24}`$. Apply (3) of the lemma to membership of each individual tile at each $k$, and to simultaneous membership of each ordered pair at $K$. On $`S_*`$ the expected numbers of true tiles and true pairs failing the respective return tests, counted as zero off $`S_*`$, are at most $`4K\eta n`$ and $`4\eta n^2`$. The total failure probability after Markov is bounded by

```math
4K\cdot10^{-24} +4(K+1)\eta/a \lt 10^{-6}.
```

At a passing return test, for each fixed observer activating a tile or pair use its corresponding one or two directions $`d_i(y)/2`$ in (4) of the lemma. A returning endpoint exists with each actual score within $`4K\tau\lt0.001`$ of its forecast. The endpoint has the specified true tiles, so (1) holds there, including the common sign for a pair. This excludes weakness for passing singles and positive conflict for passing pairs at $H$. We can choose a different endpoint for every observer. There is no union bound over observers. This proves (3).

By spectral decomposition,

```math
\mathbb E\|H-g\|^2=\langle H,(I-T)H\rangle
\le\max_{0\le t\le1} t^{2K}(1-t)\le1/(2K+1).
```

The last inequality follows by summing the first $`2K+1`$ powers. Except with probability at most $`2\cdot10^{-6}`$, the distance is at most $`0.005`$ and all conflicts at the two vectors differ by at most $`0.01`$.

## Communicating the exceptions

Here are the [two graph operations](https://github.com/amcnamara/research-complexity/blob/734ece42794c8ff009d05d7b5554677a3df28e31/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/proof.md#two-nearby-vectors-suffice) with the new budgets. The supplier flags failure if (3) fails. Otherwise it marks as bad the weak true tiles and any true tile with more than $`\rho\sigma n/4`$ true neighbors at conflict at least $`0.16`$ at $H$. There are at most $`an+4an/(\rho\sigma)\le\rho n/2`$ bad tiles.

1. Initially all indices remain. While a nonbad true tile has more than $`\sigma n`$ remaining neighbors at conflict at least $`0.20`$ at $H$, name it as an anchor and remove those neighbors. Anchors can come from the entire nonbad true set. Each step removes more than $`\sigma n`$ indices, so there are at most $`1/\sigma`$ anchors.
2. Send the anchors and the following exception set. Include all bad tiles and every true neighbor of any anchor at conflict at least $`0.16`$ at $H$. The size is at most $`\rho n/2+\rho n/4\le\rho n`$.
3. If any exception is active, the observer reports its estimated step-zero sign, with control. This is the common correct sign on accurate estimates by (1).
4. Otherwise the observer starts from all indices and removes the neighbors of the anchors at conflict at least $`0.18`$ at $g$. Among those remaining, simultaneously delete every index with more than $`\sigma n`$ remaining neighbors at conflict at least $`0.24`$ at $g$.

On the distance event the first observer deletions cover the supplier deletions and any true tile lost there was an exception. A surviving nonbad true tile cannot be deleted in the simultaneous step. All its counted neighbors would have remained on the supplier side with conflict at least $`0.20`$, contradicting termination. Hence in case 4 every true active tile survives.

Keep surviving active tiles with $`|\langle g,d_i(y)\rangle|\ge0.30`$ and label them by that sign. On the good events, proceeding ensures every true active tile is kept with its correct sign, by nonweakness, persistence and the distance bound. Any two opposite labels have conflict at least $`0.30`$ at $g$, witnessed by this very observer. If both signs occur, each sign class thus has size at most $`\sigma n`$.

For every kept pair whose right sides meet on $`Q_y\cap E`$, compare at one fixed question in this intersection using fresh independent repetitions of the first code. The supplier sends one block of $`O(\log(n+1))`$ bits for all comparisons. A majority and union bound over at most $`n^2`$ fixed pairs makes the chance of any error on a legal comparison at most $`10^{-5}`$. Remove all tiles disagreeing with any incident comparison on the original kept list. A comparison incident to a true tile is legal and gives the common sign on success. Thus every true active tile stays. Every survivor covering the actual question agrees with a true tile covering it, since they were compared if distinct.

The observer sends a default sign and the indices of the opposite sign, at most $`\sigma n`$ of them, using the sole sign when unanimous. The reader switches the default exactly when a listed right side contains its question. The reader needs only the public rectangles, the report and the question. Specify defaults or abstain if a list exceeds its bound or an unused case arises. This keeps maxima fixed even on failures.

## Cost and quantifiers

The first message contains the full forward responses for **every** reverse string of length $R$, including the designated block at stopping, anchors, exceptions and flags, padded per branch. The supplier can compute each response from its input and the hypothesized earlier reverse bits. The observer follows its local rules to read the actual branch. No reverse message is sent. Send the overlap block just once. Using zero-padded index lists with a reserved blank, the first and second lengths are respectively at most

```math
\begin{aligned}
O\big(2^R(1+h^2+\rho n)\log(n+1)\big)
 &= O\big((\sqrt n+n h^{-2})\log(n+1)\big),\\[0pt]
O\big((1+\sigma n)\log(n+1)\big)
 &= O\big((1+n h^{-2})\log(n+1)\big).
\end{aligned}
```

Both are $`O(n^{1-\gamma})`$ since $`0\lt\gamma\le1/4`$. When $`h\lt4`$ the supplier can send the whole $n$-bit membership mask and one first label, since $`n\lt4n^{1-\gamma}`$. The observer then uses a true active witness to send a sign with error at most $1/3$.

On abstention or a flagged failure use an independent fair guess. For the large case, proceeding before the extra failure flag has probability at least $1/36$. All errors of estimation, failure of (3), excessive distance and comparison error together have probability below $`10^{-4}`$. Thus success under the law is at least $`1/2+1/72-10^{-4}\gt1/2+1/100`$.

The input and deterministic strategy sets are finite at these maxima. Fixing the remaining coins for each input law and applying finite minimax yields a public mixture achieving the advantage pointwise. Round to dyadic probabilities retaining advantage at least $`1/200`$, then concatenate a constant odd number of independent copies of each message and take majority for error at most $1/8$. These operations preserve the two maximum length bounds up to absolute constants.

Finally take $`n=\lceil8w\rceil`$ independent public draws from an optimal fractional cover. Use dyadic probabilities at least half the normalized weights, possible by rounding up from half and assigning the remainder. Each fixed legal pair is missed with probability at most $`(1-1/(2w))^n\le e^{-4}`$. For each sample use the corresponding chain with fresh coins. The total pointwise error is below $1/3$, with both lengths $`O(w^{1-\gamma})`$ since $`w\ge1`$.

By the [four-label conversion](https://github.com/amcnamara/research-complexity/blob/d93b5f42df1c212eff9d0b6b8539db7fda37e091/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-four-answers/proof.md#scope-and-control) the same exponent works for each fixed exact second budget with a constant depending on that budget. The proof uses the specified access order throughout.
