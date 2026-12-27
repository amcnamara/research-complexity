# Two randomized bits and one exact bit suffice for a uniform power saving

**CHECK · [chain](../../../../../../OBLIGATIONS.md) · confirmed.** For every task in the statement some chain has pointwise error at most $`1/3`$ and

```math
\max\{\lvert A\rvert,\lvert B\rvert\}\le C_0 w^{1-\gamma}
\qquad (C_0,\gamma\gt0\ \text{absolute}).
```

The key quantitative point is that estimating a **fixed margin** on a list of length at most $`1/\theta`$ uses a number of bits logarithmic in $`1/\theta`$. The list is local to the receiver. One common deletion of edges works for all directions needed later. Keeping reverse communication short makes it affordable to tabulate all forward replies. The resulting exponent can be extremely small.

**Scope.** I checked the 12 files of [sb-power-saving](https://github.com/amcnamara/research-complexity/blob/06a1247a5bb35474337ad29bba7773ad28218f24/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/results/sb-power-saving.json) at `06a1247a5bb35474337ad29bba7773ad28218f24` with `git show` against the immutable SHA-256 list. The verdict covers the statement in [proof.md](https://github.com/amcnamara/research-complexity/blob/06a1247a5bb35474337ad29bba7773ad28218f24/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-power-saving/proof.md) using [tails.md](https://github.com/amcnamara/research-complexity/blob/06a1247a5bb35474337ad29bba7773ad28218f24/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-power-saving/tails.md). It excludes the optional improved stage count, larger exact alphabets, optimal exponents and the separate lower-bound examples. The replay uses the parent's specified midpoint import. No other project result is a premise of the argument here.

The finite Boolean task has nonempty domain exactly $`P(x,z)\land Q(y,z)`$. The weight $w$ is the minimum total nonnegative weight on complete rectangles inside $P$ giving every pair of $P$ coverage at least one. The first separate code sends at most two bits from $x$ to a decoder knowing $y,z$ with pointwise error at most $`1/3`$. The second sends at most one bit from $x,y$ to a decoder knowing $z$, with zero error. The desired answer is $`D(B(A(x),y),z)`$. Independent public coins follow the fixed input. Descriptions and work are free. Count worst-case fixed binary lengths with all control and padding.

**Prior exposure.** I reviewed eighteen earlier statements in this run through the omission check, including the qualitative two-bit chain, fractional covers, the opening chain and the witness examples. I froze that exposure and the test before reading this parent. The tests below revisit known normalization and overlap issues. The backward weighting, direct sampling check and new formal checks were developed after disclosure.

## The frozen test and a failure of the single-sample shortcut

Fix a globally correct tape for the second code by finiteness. Pad its labels to one bit. A question on which the two decoder entries coincide needs no communication. On every other question invert its permutation, leaving the same sign $`b(x,y)`$ wherever the pair is legal. Overlapping true rectangles therefore cannot demand different signs at that pair. An extra rectangle suggested by a noisy forecast may still carry the wrong sign.

[checks.py](checks.py) exercises exactly this distinction. Take five rows numbered zero through four, one private question per row and one per unordered pair. A row is legal on questions containing it. The observer bit $y$ allows every question and selects one of the two bits $`([x=0],x\bmod 2)`$, numbered from zero. The selected bit is the exact label. Complement it on questions whose row numbers sum to an odd number. The fractional weight is five, since no legal rectangle covers two private incidences and the five rows suffice.

Use those two bits as the first message. After normalization, a private question returns its own row's selected bit. On a pair with larger endpoint $j$, flip the received selected bit just on tape $j-1$ among four equiprobable tapes. For row zero on pairs omitting it, use zero. The decoder recognizes that row from the first bit. Each legal question has error at most one fourth.

Now take $x=y=0$ and all five private labels as the kept list. This is a test of the final comparison rule in isolation. Exactly one of the four incident edges is wrong on **every** single tape. Removing indices that disagree with any incident comparison leaves only the wrong neighbor. With the prescribed unanimous default, every question of row zero is then decoded incorrectly. With seven independent tapes the four strict-majority failure events are disjoint and their total probability is $`289/1024`$. With 101 it is below $`10^{-5}`$. Thus simultaneous correctness would be unjustified with just one sample. The pinned proof explicitly buys fresh repetitions over a bounded family of pairs. This example gives no lower bound against other chain designs.

## Reduction for a fixed sample

Take any indexed list of $n$ legal rectangles $`L_i\times R_i\subseteq P`$, allowing repetitions. Require correctness for the informative triples covered by this list. A tile is true when $`x\in L_i`$ and active when $`R_i`$ contains an informative question legal for $y$. For each active tile choose one such witness from $i,y$ alone. For the moment fix any law on the required triples. Use its supplier and observer marginal. An empty restriction is trivial.

Group tapes of the first code by their induced finite tables. Write $F$ for its four coordinate indicators at the supplier and $`d_i(y)`$ for the four normalized decoder signs at the witness, with arbitrary signs if inactive. Take the inner product over labels and average over tapes. Then $`\|F\|=1`$, $`\|d_i(y)\|=2`$ and

```math
i\text{ true and active}\quad\Longrightarrow\quad
b(x,y)\langle F(x),d_i(y)\rangle\ge1/3.
\qquad (1)
```

This holds even for $x,y$ absent from the law. Product legality ensures the witness works with every supplier in the rectangle. No tape is required to be good at all questions.

## A check of the precision cost

At an old deterministic transcript let $U$ be the supplier input with transcript and $V$ the observer input with transcript. Denote conditional averaging from $U$ to $V$ by $`P_0`$, with reverse $`P_0^*`$, and put $`T=P_0^*P_0`$. Take $`F_0=F`$ and alternately average onto the other side, so $`F_{2k}=T^kF`$. These vectors have pointwise norm at most one. Use $`K=10^{10}`$, $`\tau=10^{-14}`$, $`\beta=10^{-60}`$.

At each depth $`j\lt2K`$ and receiving atom, repeatedly take a unit direction for which the absolute projection of $`F_j-F_{j+1}`$ exceeds $`\tau`$ on remaining conditional mass above $`\theta`$ for a chosen $`0\lt\theta\lt1`$. Remove its current event from this local search. Mass is measured under the original conditional distribution. At most $`1/\theta`$ directions are taken per list. Use the union of removals over all atoms and both orientations as one bad set. On good edges the remaining probability of a large deviation is at most $`\theta`$ at each atom for each direction. This assertion concerns the intersection with good edges, without division by survival probability.

**An alternative two-bit probe.** For this application restrict directions to all $`d_i(y)/2`$, including counterfactual observers. Each $`F_j(s)`$ is a mixture of original supplier vectors. To sample it, start at the sender's old atom $s$ and follow the conditional draws back through $j$ levels to a supplier $x'$. Independently draw a public tape of the first code. Send its two-bit label for $x'$. The receiver scores the indicated coordinate on that tape, divided by two. The score is in $`[-1/2,1/2]`$ and its mean equals the desired projection. This works in either direction. All samples can be drawn in advance as tables indexed by the sender's old atom.

With $`\lceil8\tau^{-2}\ln(2/(\beta\theta))\rceil`$ fresh samples the probability of error above $`\tau/4`$ is at most $`\beta\theta`$ for one projection by the bounded-sample inequality. For each given input pair take the union bound over the receiving atom's list, then fix the sample tables by averaging over the input law. The cost across all depths is at most $`L\log_2(2/\theta)`$ with $`L=10^{44}`$. The parent's hyperplane proof also covers arbitrary unit directions. Lifting to unit norm preserves each desired dot product, and applying cosine multiplies error in the disagreement frequency by at most $`\pi`$. Its extra factor $`\pi^2`$ still fits this budget.

For each depth let $`a_j`$ be the expected squared norm of the difference between the projections of the **old** $`F_j`$ onto the new and old opposite information. On the extended receiving atom, select the first listed direction with estimated deviation above $`\tau/2`$ in absolute value and orient it positively, or use zero. The choice is measurable on this extension. Accurate estimates detect every edge removed at that depth and every actual selection earns at least $`\tau/4`$ on the accurate event. With $`m_j`$ the removed mass, conditioning on the extended atom and using Cauchy–Schwarz gives

```math
(\tau/4)(m_j-\beta)-2\beta\le\sqrt{a_j}.
\qquad (2)
```

Here $-2$ bounds the loss on an inaccurate input. If $`\sum_j a_j\le10^{-100}`$ then $`m_j\lt5\cdot10^{-36}`$ and total bad mass is below $`10^{-24}`$. The finite family of decoder directions suffices for every endpoint test below.

### A separate proof of uniform stopping

The extension includes any designated forward block computed from $U$. All probes still use the old transcript. Let $`E_j=\|F_{j+1}\|_2^2`$, $`d_j=\sqrt{a_j}`$ for this paragraph alone, and let primes denote full recomputation. By contraction the distance between recomputed and old forecasts at level $j$ is at most $`\sum_{i\lt j}d_i`$, by induction starting at zero. Orthogonality gives the squared norm $`E_j+d_j^2`$ for projecting the old forecast onto the new opposite side. Changing the vector being projected changes its squared norm by at most twice the distance. Hence

```math
d_j^2\le E'_j-E_j+2\sum_{i\lt j}d_i,\qquad 0\le E_j,E'_j\le1.
\qquad (3)
```

The parent's telescoping argument works. Over $m$ moves, $`\bar a_j\le1/m+2\sum_{i\lt j}\sqrt{\bar a_i}`$ by concavity. The proposed bound $`(1+4K)^2m^{-1/2^j}`$ follows inductively since there are fewer than $2K$ earlier terms. The resulting stage cap in [the original calculation](https://github.com/amcnamara/research-complexity/blob/06a1247a5bb35474337ad29bba7773ad28218f24/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-power-saving/tails.md#a-bounded-number-of-stages) depends only on the number of depths and the target gain.

[Energy.lean](Energy.lean) checks another route. Given $r$ levels, arbitrary $A$ and positive $`\epsilon`$, choose a bounded nonnegative linear potential on the unit cube with

```math
\sum_{j\lt r}d_j^2+A\sum_{j\lt r}d_j
\le\Phi(E')-\Phi(E)+\epsilon .
\qquad (4)
```

Use zero at depth zero. For the last level assign weight $`v=1+A^2/(2\epsilon)`$. The square $`(Ad-\epsilon)^2\ge0`$ gives $`d^2+Ad\le vd^2+\epsilon/2`$. Apply (3), then use the induction hypothesis on earlier levels with $`A+2v`$ and $`\epsilon/2`$. This proves (4). Take $`r=2K`$, $A=0$, $`\epsilon=10^{-100}/2`$. Each failed stage increases the potential by more than $`\epsilon`$. Its bound on the cube fixes a finite absolute stage cap $M$ **before** any transcript precision, law or alphabet is chosen. Stop just before the successful extension. The edge estimates and the small gain for appending its designated block alone now hold at the same transcript.

## The stopping transcript

Write $`h_k=T^k F`$, $`H=h_K`$, $`g=P_0 H`$, and $`s_i^k=\langle h_k(U),d_i(Y)\rangle`$. Every stage's designated block flags

```math
D=\{U:\|h_k-h_{k+1}\|\lt3/10\text{ for }1\le k\lt K\}
```

and gives estimates of all $`s_i^0,s_i^1`$ with simultaneous error at most $`10^{-3}`$ except on mass $`10^{-5}`$. The same two-bit probe at constant precision on $2n$ tests costs $`O(\log(n+1))`$ bits. Fix it by averaging. Here only the actual observer's tests need accuracy. The observer selects an index with opposite estimates of magnitude at least $`8/25`$ if one exists. Proceed on $D$ without a selection.

### Four labels and the probability of proceeding

The spectrum of $T$ lies in $`[0,1]`$. Subtract the constant vector with entries $`1/4`$ from $F$. The squared norm becomes $`3/4`$ and all differences are unchanged. At spectral value $`t\lt1`$ the sum of squared difference multipliers starting at step one is $`t^2(1-t)/(1+t)\le t(1-t^2)/4\lt1/10`$. At one the differences vanish. Markov's inequality gives $`\Pr(D)\ge1/6`$.

Add just the designated block to the observer. Call the resulting operators $`P',T'`$. The supplier's information is unchanged. Contracting the projection difference onto the supplier gives $`\|(T'-T)F\|_2^2\le a_0\le10^{-100}`$. Thus all first-step scores change by at most $`10^{-3}`$ except on mass $`4\cdot10^{-94}`$. Both sides now know $D$, so on $D$ the new walk equals that of the conditioned law.

Under that law fix a fresh first-code tape, writing $u$ for the single four-coordinate indicator on this tape. Put $`v=P'(I-4T'/3)u`$. Its coordinates sum to $`-1/3`$. The identity $`1-9t(1-4t/3)^2=(1-t)(1-4t)^2`$ gives $`\mathbb E\|v\|^2\le1/9`$. Thus the expected sum of its positive entries is at most $`(2/3-1/3)/2=1/6`$. This bounds acceptance on $u$ minus $`4/3`$ times acceptance on $`T'u`$ for any test chosen at the extended observer. Average over the fresh tape. In particular accept agreement with the selected initial sign, rejecting when there is no selection.

An accurate selection has opposing margins at least $0.318$, contributing at least $`0.659-(4/3)0.341=613/3000`$. Conditional inaccuracy is below $`10^{-4}`$ and contributes at worst $`-4/3`$ per failure. A selection rate of $`5/6`$ or more would exceed $`1/6`$. Hence the unconditional proceeding rate is at least $`1/36`$. On accurate proceeding, a sequence of original scores all of magnitude at least $`13/40`$ cannot reverse. The first step would trigger selection. Later steps change by less than $0.60$.

The bound is tight. On $q$ symbols let the observer copy a uniform supplier with probability one half, otherwise redraw uniformly. Use identity labels. The averaging matrix has eigenvalues one on constants and one half on their complement. The score vector $v$ at symbol $j$ is one third of its unit vector minus $`2/(3q)`$ in each coordinate. Its positive mass is $`1/6`$ at $q=4$ and $`1/5`$ at $q=5$. Extending this inequality unchanged to more labels would fail.

### Common survival and separate endpoints

Multiply each conditional transition by the same good-edge indicator in either orientation, retaining original probabilities. Denote the resulting map from supplier functions to observer functions by $G$ and put $`J=G^*G`$. This is a positive semidefinite kernel with nonnegative entries and row sums at most one. From stationary starts at most $`2K\cdot10^{-24}`$ mass is lost by $2K$ draws. Exclude starts with $`J^K1\lt1/2`$ **once**, at cost at most twice this. All earlier even lengths have survival at least one half there.

For any supplier event $A$ let $B$ be the remaining starts in $A$ with $`J^k1_A\lt\eta`$, $`1\le k\le K`$. Cauchy–Schwarz for the positive form gives

```math
\Pr(B)^2/4\le\langle1_B,J^k1\rangle^2
\le\langle1_B,J^k1_B\rangle\langle1,J^k1\rangle\le\eta\Pr(B).
```

So these starts have mass at most $`4\eta`$. For a fixed start and direction, compare successive forecasts in descending order from $`F_{2k}`$ to $`F_0`$ along the draws. Each good step with projected deviation above $`\tau`$ has probability at most $`\theta`$ given the past. There is no conditioning on future survival. On surviving paths the loss above $`2k\tau`$ is at most $`2k\theta`$. For $`\eta=8K\theta`$ a passing return to $A$ therefore admits an endpoint meeting **two** specified projections simultaneously. Pick that endpoint separately for each proposed observer, without requiring any one endpoint to work for all observers.

For each $`1\le k\le K`$ use $A$ for membership of one tile, and at $k=K$ also for joint membership of two tiles. A true tile is weak if some such $k$ and some activating observer give absolute forecast below $`13/40`$. The raw scores change from forecast to endpoint by at most $`4K\tau\lt0.001`$. By (1) a passing single has absolute forecast at least $`13/40`$ for every activating observer. A passing pair cannot have opposing final signs of margin $0.16$ for any common activating observer. This uses (1) at possibly off-support pairs. With $`a\gt0`$ and $`\theta=10^{-32}a`$, Markov's inequality bounds the risk of more than $an$ weak true tiles or more than $`an^2`$ ordered conflicting true pairs by

```math
4K\cdot10^{-24}+4(K+1)\eta/a\lt10^{-6}.
```

Finally $`\mathbb E\|H-g\|^2\le\max_{0\le t\le1}t^{2K}(1-t)\le1/(2K+1)`$ by summing powers. Outside mass $`2\cdot10^{-6}`$ their distance is at most $0.005$, so every score changes by at most $0.01$.

## Decoding and maximum lengths

For $`h=n^\gamma\ge4`$ let $R$ be the number of reverse bits already retained **before** each stage. Use

```math
\sigma=h^{-2},\qquad \rho=2^{-R}\sigma,\qquad
a=\rho^2\sigma/16,\qquad \theta=10^{-32}a .
```

At the stopping transcript call two indices neighbors at margin $t$ when some common activating observer gives opposite scores of magnitudes at least $t$. Define the graph using either $H$ or $g$. The supplier checks the two count bounds above and flags failure if either fails.

* Mark as bad the weak true indices and those with more than $`\rho\sigma n/4`$ true neighbors at margin $0.16$ under $H$. There are at most $`an+4an/(\rho\sigma)\le\rho n/2`$.
* Repeatedly name a nonbad true index with more than $`\sigma n`$ remaining neighbors at margin $0.20$ under $H$. Remove these neighbors. Even a previously deleted nonbad true index is eligible as an anchor. At most $`1/\sigma`$ anchors are needed. Send their indices and the bad set together with all true neighbors of anchors at margin $0.16$. The latter two sets together cost at most $`\rho n`$ indices by the degree bound.
* On any active exception the observer returns its initial estimated sign, correct by (1) on accurate estimates. Otherwise delete the anchors' neighbors at margin $0.18$ under $g$, then simultaneously delete indices of remaining degree above $`\sigma n`$ at margin $0.24$ under $g$. The four neighbor sets nest, in order from smallest to largest, at $`0.24,0.20,0.18,0.16`$ using the indicated vectors. Thus every true active index survives. The first deletion loses only exceptional true indices, and every degree used by the second is bounded by the corresponding degree at supplier termination.
* Keep surviving active indices with score magnitude at least $0.30$ under $g$ and label them by sign. True active indices pass by the margin, persistence and distance bounds. The actual observer witnesses every opposite-label edge. Relative to any kept label at most $`\sigma n`$ kept indices disagree.

For each overlapping pair of kept indices compare on one fixed informative question in the intersection legal for this observer. Use a single fresh block of repeated first messages for **all** these comparisons. The kept list and chosen witnesses precede this block. For each legal comparison majority fails with probability at most $`\exp(-r/18)`$ on $r$ independent repetitions. An odd $`r\ge18\ln(10^5n^2)`$ suffices by a union bound. No union over the question alphabet occurs.

Remove all indices disagreeing with any incident comparison on the original list. A true index covering the actual question stays. Every survivor covering that question agrees with it, since a comparison incident to a true index is legal. Send a surviving default sign and opposite indices, with bounded flags and defaults on empty lists or overflow. Switch the sign exactly if a listed right side contains the question. Undo the orientation. This uses only the question and the observer's report. [Overlaps.lean](Overlaps.lean) verifies the anchor budget, survival from the nesting conditions, report size and decoding using just one true covering index.

### Paying for every possible reverse reply

Fix the absolute $M$ above, then $`D_*=(201L)^M`$ and $`\gamma=1/(2(D_*+2))`$. For $`\ell=\log_2 h\ge2`$ a retained extension satisfies

```math
R'\le R+L(112+2R+6\ell),\qquad R'+\ell\le201L(R+\ell).
```

Indeed $`\log_2(2/\theta)=5+32\log_2 10+2R+6\ell`$. The designated block adds forward bits only. Induction gives $`R\le D_*\ell`$. Thus $`2^R h^2\le\sqrt n`$ and $`2^R\rho n=n/h^2`$. All retained stage bits and the last designated block have length $`O(\log(n+1))`$ along a path, with absolute constants.

The supplier tabulates all forward bits for every $R$-bit draft, including the final flags, anchors and exceptions. Define defaults on impossible prefixes without looking ahead. For fixed observer and table, recomputing the reverse answers gives a map whose bit at each position depends only on earlier draft bits. Starting anywhere, one iteration fixes the first bit. After $R$ iterations all bits are fixed and unique. [Transcript.lean](Transcript.lean) verifies this and counts all tables with $m$ bits per padded row as $`2^{m2^R}`$. The observer computes the row index locally. Include the comparison block once outside the table.

Using fixed width indices with a reserved blank, the two lengths are bounded by

```math
\begin{aligned}
\lvert A\rvert&=O\bigl((2^R(1+h^2+\rho n)+1)\log(n+1)\bigr),\\[0pt]
\lvert B\rvert&=O\bigl((1+\sigma n)\log(n+1)\bigr).
\end{aligned}
```

Both are $`O(n^{1-\gamma})`$ since $`0\lt\gamma\le1/4`$ and the extra logarithm is absorbed by $`n^\gamma`$. For $`h\lt4`$ send the whole membership mask and a single first label. The observer chooses a true active witness independently of that label and reports its normalized sign. Here $`n\lt4n^{1-\gamma}`$, so the same length bound holds.

### From one input law to all legal triples

Use a fair independent answer on abort. For the large regime, total estimation, count, distance and comparison failures have mass below $`10^{-4}`$. Success under the law is at least $`1/2+1/72-10^{-4}\gt1/2+1/100`$. The maximum lengths are uniform over laws and aborts. For each law, fix the remaining randomness by averaging. The finite game between deterministic padded chains and covered informative inputs now gives a public mixture with that advantage on every such input by minimax. Approximate the mixture by dyadic weights keeping advantage $`1/200`$. For example 50,001 independent copies and majority give error below $`1/8`$ by the same bounded-sample inequality.

Finally $`w\ge1`$. Sample $`n=\lceil8w\rceil`$ rectangles independently on public coins. On finite support round half the normalized weights up on a dyadic mesh of spacing at most the reciprocal of twice the support size, then assign the remainder. Every fixed legal pair has probability at least $`1/(2w)`$ per draw. A miss costs at most $`e^{-4}`$. Preselect one chain for every sampled list and use fresh coins for its execution. The total error is at most $`e^{-4}+1/8\lt1/3`$. The sample is public and needs no index in the messages. Since $`n\le9w`$ the claimed bound follows.

## Verification and decision

The [pinned replay](https://github.com/amcnamara/research-complexity/blob/06a1247a5bb35474337ad29bba7773ad28218f24/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-power-saving/comparison.md#checks-for-a-reviewer) passed, including the 13,824 list cases, 512 surviving walks, 9,743 return thresholds, 3,072 directional tails and the common endpoints at all 128 qualifying thresholds. I also ran the optional numerical controls. The parent's [driver](https://github.com/amcnamara/research-complexity/blob/06a1247a5bb35474337ad29bba7773ad28218f24/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-power-saving/verify.sh) compiled its three Lean modules and specified midpoint dependency. The independent formal checks above used the same Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` with trust zero and warnings as errors. Printed dependencies in both replays were contained in `propext`, `Classical.choice` and `Quot.sound`.

The additional [exact tests](checks.py) checked 69,120 four-index cases over all simple overlap graphs, including 4,608 on four-cycles, allowing arbitrary comparison answers away from one true tile. They exercised 3,700 cloned question and default choices, 512 resampling tests, 8,192 direct label expectation identities across both directions and 448 padded table simulations. For the unequal-pair predicate on five symbols all ten directed cuts of sizes two and three at weight one third give $`w=10/3`$ by counting the twenty pairs and maximum rectangle size six. Tests covered 80 incidences after splitting one weight into up to 251 pieces, plus three unit-weight cases.

**Formal boundary.** The independent Lean checks take the forecast change inequality, graph inclusions, comparison correctness and causality as inputs. Their interpretation, the projection and probability arguments, the communication construction, minimax and sampling remain hand deductions. The optional stage improvement is unnecessary. My first test rules out a single-tape shortcut. The actual protocol survives it.

**Decision.** Retain the uniform power saving for these two separate codes and factored legality. Keep the best exponent open. The four-coordinate selection estimate already fails at five labels. A direct extension to larger first alphabets would need a different reason for a constant proceeding probability. There is no unrestricted complexity class consequence.

## Attribution and limitations

* [Sundaresan, ITCS 2025, Definition 9 and Theorem 3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol325-itcs2025/LIPIcs.ITCS.2025.89/LIPIcs.ITCS.2025.89.pdf#page=8) requires equality of the selected bits in Chained Index. With two strings and fixed indices the all-zero and all-one cases are legal, while crossing them is illegal. That slice cannot be a product. [Du, Mitzenmacher, Woodruff and Yang, Theory of Computing 2023, Theorem 3.1](https://theoryofcomputing.org/articles/v019a010/v019a010.pdf#page=12) give a player-count separation on a promise at error below one fourth. Neither statement supplies a lower bound under these hypotheses.
* [Aaronson, v1, Theorems 5 and 6](https://arxiv.org/pdf/cs/0406061v1#page=7) bounds communication for approximate agreement on conditional expectations of a scalar. [Tao, v2, Theorem 2.11](https://arxiv.org/pdf/math/0504472v2#page=8) gives coarse and fine approximations for a finite family of information sources. [Carenini and Franchi, v1, Theorem 2.1](https://arxiv.org/pdf/2606.06192v1#page=2) use a prescribed refinement scheme. The cost here must also cover the forward replies to every reverse transcript and control returns to small supplier events.
* [Goemans and Williamson, JACM 1995, Lemma 3.2](https://math.mit.edu/~goemans/PAPERS/maxcut-jacm.pdf#page=7) give the angular separation identity. The direct probe here uses the decoder label distribution, so that formula is unnecessary for this application.

I searched program, local and public indexes and external sources for public-coin chain communication, product promises, agreement, conditional expectations, regularity and Chained Index. Local and DOI vectors were stale. The academic graph used S2AG CS v2 of 10 November 2026 with citing years from 2020, July 2026 Crossref links and arXiv 316 with changes through 25 December. I sampled references and citations for the preprints and available publication identifiers. S2AG returned 32 references and 4 citations for [Chained Index](https://arxiv.org/abs/2404.07026), with the conference DOI unresolved. It returned 0 and 19 for [agreement](https://doi.org/10.1145/1060590.1060686), 0 and 12 for [regularity](https://doi.org/10.11575/cdm.v1i1.61900), 3 and 0 for the abstract regularity preprint and 0 and 1,167 for the hyperplane paper. The player-count preprint and conference paper resolved to 0 and 2, the journal to 0 and 0. Version matches and older edges are incomplete. **Priority remains open.**

## Replay

Run at the checkout root with the sibling Mathlib packages built. The checksum covers the sorted list of all file digests and paths at the pin.

```sh
set -eu
here=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-power
python3 -B "$here/checks.py"
python3 -B - "$here" <<'PY'
from hashlib import sha256
from pathlib import Path
from subprocess import check_output, run
from tempfile import TemporaryDirectory
import json
import sys

rev = "06a1247a5bb35474337ad29bba7773ad28218f24"
result = "programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/results/sb-power-saving.json"
def blob(path):
    return check_output(["git", "show", f"{rev}:{path}"])

paths = [result] + json.loads(blob(result))["evidence"]
files = {path: blob(path) for path in paths}
lines = "".join(f"{sha256(files[p]).hexdigest()}  {p}\n" for p in sorted(files))
assert len(files) == 12 and sha256(lines.encode()).hexdigest() == "b8d5b33909f725240a30d2bbed7aa5754f642ff94d78cc08b618be8f54830dd9"
with TemporaryDirectory(dir=sys.argv[1]) as tmp:
    root = Path(tmp).resolve().relative_to(Path.cwd())
    for path, data in files.items():
        (root / Path(path).name).write_bytes(data)
    run(["node", "graph/github_math.cjs", *sorted(root.glob("*.md"))], check=True)
    for name in ("replay.py", "stages.py"):
        run(["python3", "-B", root / name], check=True)
    run(["sh", root / "verify.sh"], check=True)
PY
pkgs="$HOME/Workspace/math/.lake/packages"
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
for src in Energy.lean Overlaps.lean Transcript.lean
do
  "$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" --trust=0 -DwarningAsError=true "$here/$src"
done
node graph/github_math.cjs "$here/review.md"
```
