# Four first labels suffice for a uniformly sublinear chain

**Confirmed for the assigned statement.** For every $`\epsilon\gt0`$ there is a threshold depending only on $`\epsilon`$ above which both chain messages have length at most $`\epsilon w`$. Here $w$ is the minimum fractional rectangle cover weight of $P$. This uses a partial Boolean task on finite alphabets with domain exactly $`P(x,z)\land Q(y,z)`$, one two-bit first code with pointwise error at most $`1/3`$ and one exact one-bit second code. The chain has the same pointwise error allowance. Inputs precede public coins. Local work and descriptions are free. The separate decoders receive $`(\alpha(x),y,z)`$ and $`(\beta(x,y),z)`$. The chain is $`D(B(A(x),y),z)`$. Only these messages pass, with fixed maximum lengths including padding and control.

**Scope and source.** This checks `sb-two-bits` for the [chain obligation](../../../../../../OBLIGATIONS.md) at `734ece42794c8ff009d05d7b5554677a3df28e31`. I read and checked the hashes of the five files using `git show`, including the [proof](https://github.com/amcnamara/research-complexity/blob/734ece42794c8ff009d05d7b5554677a3df28e31/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/proof.md), [resampling](https://github.com/amcnamara/research-complexity/blob/734ece42794c8ff009d05d7b5554677a3df28e31/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/resampling.md), [refinement](https://github.com/amcnamara/research-complexity/blob/734ece42794c8ff009d05d7b5554677a3df28e31/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/refinement.md), [Lean certificates](https://github.com/amcnamara/research-complexity/blob/734ece42794c8ff009d05d7b5554677a3df28e31/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/Reversal.lean) and [replay script](https://github.com/amcnamara/research-complexity/blob/734ece42794c8ff009d05d7b5554677a3df28e31/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/verify.sh). I ran that original script. The pin contains no result record. The supervisor reported two added Lean builds in the script by `8cdc8dfda` and relative register link corrections in the proof and resampling note by `c2666a2b0`. The changed paths agree with that notice. The verdict excludes those edits, the additional builds and all extensions. It also excludes the separate three-bit lower bound and any claim of a sharp threshold.

**Prior exposure.** Substantial. This session had fifteen earlier CHECK reviews through vanishing batch loss. I knew the opening chain, public coins, fractional covers, gates, restriction and ordered-pair examples, including a three-bit protocol and a six-label obstruction on a particular task. I knew a scalar redraw identity from that work. I had no identified prior review of the universal two-bit statement. I froze this exposure and the adverse test before the pin. This is a separate check by a returning reviewer.

## A proposed counterexample fails at the first cut

The frozen test tried a table gated by a sparse certificate, including all false proposals. Here is a concrete obstruction to that approach.

Take a word $x$ of length $48$ on $48$ symbols. The observer holds distinct positions $`u,v`$, a proposal for the word outside those positions and a Boolean table on symbols. The reader holds $`(u',i)`$. Require $`x_{u'}=i`$ and $`u=u'`$. Give the table entry at $i$ for an exact proposal and its complement for any disagreement. The supplier belongs to one rectangle per position. The pooled second code sends the answer using $`x_u`$.

For the test take a uniform word, uniform ordered positions, the correct proposal, any fixed table and the legal reader. Pool observer and reader into a view. Given this view only coordinate $v$ is unknown. For a redraw, sample a **fresh** view conditional on the word, then a word conditional on that fresh view. Test the redrawn word against the **original** view by asking whether the decoded answer equals the indicated table entry. A uniform coordinate has been replaced by an independent uniform symbol. There are $95$ accepting cases, $2162$ mandatory rejections and $47$ illegal inputs among $2304$ equally likely replacements. The illegal inputs are changes to $u$. Changes to $v$ still accept, as do all unchanged words.

For any finite joint law of supplier $U$ and view $V$, fix a fresh common tape. For one label write $f$ for its supplier indicator and $d$ for acceptance on that label at the view. Put $`r=\mathbb E[f\mid V]`$ and $`g=\mathbb E[r\mid U]`$. For this test and also for selecting a decoder later, the following inequality suffices.

```math
24df-32dg\le 1+(f-r)(8-16r+16d)+(r-g)(16+32f-64g).
\qquad (1)
```

For indicators the slack is $`(2f+4r-8g+1-2d)^2`$. Both products on the right have mean zero by conditioning on their respective sides. Summing over four labels and averaging over tapes gives $`p-4p'/3\le1/6`$ for original and redraw acceptance. The view in $d$ stays fixed, so $g$ is the right label probability. This proof requires no spectral estimate. [FourLabels.lean](FourLabels.lean) proves the finite weighted implication from both conditional-mean identities, even for label and test values in $`[0,1]`$.

On the proposed family $`p\ge2/3`$ and $`p'\le(1-b)/3+b`$ for $`b=142/2304`$, counting all illegal cases as possible acceptances. Inequality (1) requires $`b\ge1/16=144/2304`$. The actual lower bound on the score exceeds its ceiling by $`1/1296`$. Thus the exact one-bit code exists but the proposed two-bit code cannot. This test alone gives no universal simulation.

## Which information can actually be used?

Fix the exact code simultaneously on its finite domain, extending unused inputs arbitrarily. At a reader question $z$ it either ignores the bit or permutes it. On the latter questions $E$ invert the permutation at the first decoder. The target becomes one sign $`b(x,y)`$ independent of $z$. This step uses both the single bit and exactness.

Fix $n$ public rectangles with repetitions allowed and any law on active legal triples they cover. Call the rectangles tiles. Let $`S(x)`$ index the tiles containing $x$ on the left, called true tiles. Call a tile active at $y$ if its right side meets $`E\cap Q_y`$, where $`Q_y=\{z:Q(y,z)\}`$. Select a representative there for each active tile. Group tapes of the first code by the finite maps they induce. In the space of label vectors with the tape-averaged inner product let $f$ now denote the one-hot first message, and $`d_i(y)`$ the four converted decoder signs at the representative. Extend the tests arbitrarily by signs at inactive indices. Their norms are one and two. For every true active tile,

```math
b(x,y)\langle f(x),d_i(y)\rangle\ge 1/3.
\qquad (2)
```

This holds even for a supplier and observer never paired by the law. Rectangle completeness makes that representative legal. Every use of an observer outside the support below depends on this fact.

For a deterministic transcript $C$ put $`U=(X,C)`$, $`V=(Y,C)`$ and let $`P_0`$ be conditional expectation onto $V$ from $U$. Write $`T=P_0^*P_0`$ and $`h_k=T^k f`$. The score for tile $i$ at step $k$ is $`\langle h_k(U),d_i(Y)\rangle`$. The goal is for $`h_K`$ at the supplier and $`P_0h_K`$ at the observer to agree approximately, preserving the signs of most true tiles. The delicate point is that the cost of simulating observer replies grows exponentially in their bit count. Choosing a precision and charging the resulting refined transcript without a separate bound would be circular.

### A separate finite bound on the number of refinements

I checked the telescoping argument in the pin. Here is an alternative using a single increasing quantity for all unsuccessful moves. Set $`K=10^{10}`$ and $`m=2K`$. Start at $`F_0=f`$ and alternate conditional expectations $`F_{j+1}`$ onto the opposite side. Thus $`F_{2k}=h_k`$. For an extension of the transcript denote the new forecasts by primes. Project the old $`F_j`$ onto the new opposite side to obtain $`H_{j+1}`$. Use root-mean-square norms over the original input law to define

```math
a_j=\|H_{j+1}-F_{j+1}\|_2^2,\quad
b_j=\|F'_j-F_j\|_2,\quad
e_j=\|F_{j+1}\|_2^2
\quad(0\le j\lt m).
```

Also define $`b_m`$ by the same rule. The old conditioning information is contained in the new. Orthogonal projection gives $`\|H_{j+1}\|_2^2=e_j+a_j`$. By contraction $`\|F'_{j+1}-H_{j+1}\|_2\le b_j`$. All forecasts have norm at most one. Consequently

```math
e'_j-e_j\ge a_j-2b_j,\qquad
b_j\le\sum_{i\lt j}\sqrt{a_i},\qquad
\sum_{j=1}^m b_j^2\le m^2\sum_{i=0}^{m-1}a_i .
\qquad (3)
```

For a fixed threshold $`s\gt0`$ choose weights backwards. Write $`L_i=\sum_{j\gt i}\lambda_j`$ and take $`\lambda_i\ge\max(1,8mL_i^2/s)`$. With $`\Phi=\sum_j\lambda_j e_j`$ the loss from each earlier change satisfies $`2L_i\sqrt{a_i}\le\lambda_i a_i/2+2L_i^2/\lambda_i`$. Therefore

```math
\Phi'-\Phi\ge\frac12\sum_i\lambda_i a_i-\frac{s}{4}
\ge\frac{s}{4}\quad\text{if }\sum_i a_i\ge s .
\qquad (4)
```

Since $`0\le\Phi\le\sum_i\lambda_i`$, a sequence of such moves has uniformly bounded length. There are two uses.

* For the outer test use $`s=\gamma/(1+m^2)`$ with $`\gamma=10^{-12}`$. By (3) every failure of the combined bound $`\sum_j a_j+\sum_{j=1}^m b_j^2\le\gamma`$ increases this potential. The bound on the number of moves is independent of the precision used inside a move.
* Inside one move fix $`\delta\gt0`$. At a half step let $`c_j`$ be the mean of the maximum over unit directions of the conditional variance of $`F_j`$ given the opposite side. A direction can be chosen separately for every value of that side. If $`c_j\gt\delta`$, the side with $`F_j`$ can communicate signs on $`\ell\ge\pi^2/(2\delta)`$ public random hyperplanes after completing its vector to unit length in one more coordinate. Pad the unit direction by zero. Rotational symmetry gives disagreement probability equal to the angle divided by $`\pi`$. The cosine of $`\pi`$ times the empirical rate has squared error in expectation at most $`\pi^2/(4\ell)`$. Fix hyperplanes by averaging. The receiver retains its chosen direction, so its best new scalar estimate is the projection of $`H_{j+1}`$ in that same direction. Its squared error improvement is at least $`\delta/2`$ and at most $`a_j`$ by conditional orthogonality. Apply (4) with $`s=\delta/2`$. This bounds both the number of messages and their total length uniformly in dimension for this precision.

Fix a desired intermediate rate $`0\lt\xi\lt1`$. With binary entropy $`H_2`$ choose $`0\lt\sigma\lt1/4`$ with $`H_2(\sigma)\lt\xi/4`$. At the current reverse length $R$ choose $`0\lt\rho\lt1/4`$ with $`2^R H_2(\rho)\lt\xi/4`$ and put $`a=\rho^2\sigma/16`$. Fix $`0\lt\eta,\delta\lt1`$ so that

```math
K\sqrt\eta\le 10^{-6}a,\qquad K(K+1)\delta\le10^{-12}\eta .
\qquad (5)
```

Choose these parameters as functions of the current count in advance. Each outer move appends the forward block described below and then the inner refinement. Over any bounded range of $R$ the maximum inner cost is finite. Iterating this bound for the uniformly bounded number of outer moves gives a reverse bound depending only on $`\xi`$. The block itself uses only $`O(\log(n+1))`$ forward bits. Keep the coarse transcript **before** the first successful move. Its final test block will be sent too. All communication in the rest of that successful move is used only to justify the estimates.

### Selecting a test after revealing the flag

With the coarse law, $T$ is a self-adjoint positive semidefinite contraction fixing constants. Subtract the uniform four-vector from $f$ to get mean squared norm $`3/4`$. For an eigenvalue $`0\le t\lt1`$ the sum of squared successive changes from step one on has multiplier $`t^2(1-t)/(1+t)\le t(1-t^2)/4\lt1/10`$. The eigenvalue one contributes zero. Thus mean total squared change is at most $`3/40`$. The event $D$ that all changes from step one through the last transition have norm below $`3/10`$ has probability at least $`1-(3/40)/(3/10)^2=1/6`$.

At each move the forward block sends this flag and labels sampled from $f$ and $`Tf`$ on independent probes. These are probability vectors on each tape. At fixed input each of the $`2n`$ score estimates averages bounded signs. A union bound with error $`2\exp(-\ell/(2\cdot10^6))`$ per score permits fixing logarithmically many probes so that all estimates are within $`10^{-3}`$ except on mass $`10^{-5}`$. At the successful move selection uses only the observer's information and this block. It looks for opposite estimated signs with both magnitudes at least $`8/25`$.

Appending just the block preserves supplier information. Its first projection gain is at most $`a_0\le\gamma`$ by nesting between coarse and fine transcripts. Project back to the unchanged supplier. The mean squared change in $`Tf`$ is at most $`\gamma`$, so all second scores change by at most $`10^{-3}`$ except on mass $`4\cdot10^{-6}`$. Both sides now know $D$. Consequently both conditional means for this extended law restrict unchanged to $D$. Conditioning on $D$ **before** revealing that flag could change the redraw.

Use (1) for this restricted law, accepting the selected first sign on a fresh tape and always rejecting when there is no selection. On accurate selections the two signed margins are at least $`159/500`$ in opposite directions, giving score at least $`613/3000`$. For conditional selection probability $u$ and conditional error mass $e$,

```math
e\le84\cdot10^{-6},\qquad
\frac{613}{3000}(u-e)-\frac43 e\le\frac16,
\qquad u\le\frac{125096873}{153250000}\lt\frac56.
\qquad (6)
```

This leaves at least $`1/36`$ unconditional mass on $D$ with no selection. On accurate probes a first reversal between coarse scores both of magnitude at least $`13/40`$ would trigger selection. A later reversal between such scores would need change at least $`13/20`$, exceeding the norm bound $`2(3/10)`$. This explains why the early and late guarantees hold together.

## From a fine walk to a short coarse message

Use tildes for the fine variables. At a fixed fine supplier start, expose an alternating walk of $`2k`$ half steps. The forecast of its final $f$ after $r$ half steps is $`\widetilde F_{2k-r}`$ evaluated at the current state. In any direction fixed at the start these form a scalar martingale. Each increment's conditional second moment is at most the directional supremum at the preceding state. Summing these bounds removes dependence on the direction **before** maximizing at the start. The intermediate states have their original marginals by conditional sampling. Thus the expected sum over $`1\le k\le K`$ of maximum directional endpoint variances is at most $`K(K+1)\delta`$.

By (5) and Markov's inequality, outside mass $`10^{-6}`$ every such variance is at most $`10^{-6}\eta`$. Outside another $`10^{-6}`$ all fine and coarse supplier forecasts through step $K$ differ by at most $`10^{-3}`$ by the combined change bound. These comparisons take place on the same original inputs. The fine supplier need never be identified by the protocol.

### Why repeated certificates cause no loss

For an event $A$ on fine suppliers and a fixed $k$ let $`J\subseteq A`$ consist of starts with probability at most $`\eta`$ of returning to $A$. Write $`U_0,U_k`$ for the fine start and endpoint. At stationarity **condition on the midpoint** of the $`2k`$ half steps. The reverse of each transition is the opposite conditional draw, by the joint law. Hence the start and endpoint are conditionally independent with the same law. With midpoint probabilities $`q_J,q_A`$ and $`t=\Pr[J]`$ this gives

```math
t^2\le\mathbb E q_J^2\le\mathbb E(q_Jq_A)
=\Pr[U_0\in J,U_k\in A]\le\eta t.
\qquad (7)
```

Thus $`t\le\eta`$, enough for the pinned $`\sqrt\eta`$ bound. [Midpoint.lean](Midpoint.lean) checks the finite weighted implication given this common conditional kernel. Apply it once per tile and step, and once per ordered pair at step $K$. Linearity of expectation works for repeated or coincident certificates. By (5), outside two more events of mass at most $`10^{-6}`$ each, at most $`an`$ true tiles and $`an^2`$ true pairs fail their respective return tests.

For any chosen observer and any remaining true tile, the endpoint score has variance at most $`4\cdot10^{-6}\eta`$. The chance of error greater than $`0.004`$ about its fine mean is at most $`\eta/4`$. For a pair at step $K$ the two errors cost at most $`\eta/2`$ together. Some returning endpoint therefore satisfies both estimates. At that endpoint (2) gives the same sign for both active tiles. Transporting to the coarse start leaves magnitude at least $`1/3-0.004-0.002\gt13/40`$. The endpoint can depend on the observer, step and pair. The variance bound already holds for every direction, so no count of observers enters the estimate.

In particular, on mass at least $`1-4\cdot10^{-6}`$ the coarse supplier sees at most $`an`$ weak true tiles and at most $`an^2`$ conflicting ordered true pairs. Weakness means falling below the magnitude threshold at some step for some active observer. Conflict at a vector is the greatest common margin for opposite signs at any observer activating both tiles, or zero if absent. The supplier can compute these predicates by enumeration from the coarse information alone.

### Pruning and the actual reader

Write $`h=h_K`$ and $`g=P_0h`$. By conditional orthogonality $`\mathbb E\|h-g\|^2=\langle h,(I-T)h\rangle`$, with the inner product here including the input law. The expected squared distance is at most $`1/(2K+1)`$ since $`t^{2K}(1-t)\le1/(2K+1)`$ on $`[0,1]`$. This follows by summing the first $`2K+1`$ powers. Thus $`\|h-g\|\le0.005`$ except on mass at most $`2\cdot10^{-6}`$. Conflict is a maximum of minima of functions with Lipschitz constant two. For the edge set $`C_u(t)`$ of distinct vertices with conflict at least $t$ at vector $u$ we have

```math
C_h(0.16)\supseteq C_g(0.18)\supseteq C_h(0.20)
\supseteq C_g(0.24).
\qquad (8)
```

On proceeding, the coarse supplier flags failure if its two counts fail. Otherwise exclude as bad all weak true vertices and all true vertices with more than $`\rho\sigma n/4`$ true neighbors in the largest graph. The ordered count bounds the total excluded by $`an+4an/(\rho\sigma)\le\rho n/2`$. Any nonbad true anchor removing more than $`\sigma n`$ remaining neighbors in $`C_h(0.20)`$ spends that many previously unremoved indices. There are at most $`1/\sigma`$ anchors even if an anchor itself was removed. Charge all bad vertices and all true anchor neighbors in the **largest** graph. This costs at most $`\rho n/2+\rho n/4\le\rho n`$ listed positions.

An active charged tile gives the answer directly from its step-zero estimate. Otherwise all true active vertices are nonbad and uncharged. By (8) the observer's anchor deletions in $`C_g(0.18)`$ leave a subset of the supplier residual and spare every such vertex. Their degrees in $`C_g(0.24)`$ on that subset are at most $`\sigma n`$ by the stopping rule. Simultaneous deletion of higher degrees is safe. Keep active vertices of absolute score at least $`0.30`$ at $g$. The true active ones survive with correct sign by persistence and $`13/40-0.01\gt0.30`$. Opposite kept signs are adjacent in the last graph, witnessed by the actual observer. If both signs occur each side therefore has size at most $`\sigma n`$.

Two opposite tiles can still cover the reader's question. Use one fresh batch of repeated first labels for **all** kept pairs with common active questions. Choose one common question per pair. Each comparison touching a true tile is legal and its target is the same sign. The probability of any error on legal comparisons is at most $`10^{-5}`$ with $`O(\log(n+1))`$ repetitions by majority and a union bound over at most $`n^2`$ comparisons. Deleting disagreements against the original list retains a true tile over the actual question. Every other survivor covering it agrees with that true tile. This justifies sending a default sign and the indices of the opposite survivors. The reader only tests right-side membership and applies the exact decoder. No private representative, transcript or observer input reaches it.

## Closing the quantifiers

The supplier sends a fixed table indexed by every $R$-bit pattern of coarse observer replies. Each entry gives the entire forward path for that hypothesis, the last test block, anchor list, flags and exception set. Deterministic causal replies ensure the observer can follow its own path by looking up any extension of each prefix. Unreachable prefixes and null atoms can use padded defaults. The overlap batch is common to all entries. Ranking subsets of size at most $`tn`$ for $`t\lt1/2`$ costs at most $`nH_2(t)+1`$ bits, since under the Bernoulli law of parameter $t$ each such subset has probability at least $`2^{-nH_2(t)}`$ for $`t\gt0`$. The two costs including control obey

```math
\begin{aligned}
|A|&\le 2^R nH_2(\rho)+O_\xi(\log(n+1)),\\[0pt]
|B|&\le nH_2(\sigma)+O(1).
\end{aligned}
\qquad (9)
```

Padding to a common maximum over input laws is possible by (4) and the rate choices. Both costs are at most $`\xi n`$ for all sufficiently large $n$ depending only on $`\xi`$. No reverse bits are actually sent.

The unconditional error events for the probes, coarse counts, distance and comparisons together cost at most $`(10+4+2+10)10^{-6}\lt10^{-4}`$. The kernel change allowance was already used in (6). On selection, outside $D$ or on supplier failure the observer abstains. A fresh fair guess when abstaining gives average success at least $`1/2+1/72-10^{-4}\gt1/2+1/100`$. For each law fix the random choices for average success. Finite minimax on the padded deterministic chains gives a single public mixture with that success on every covered active triple. Approximate the finite mixture by dyadic probabilities to retain advantage at least $`1/200`$. For example $`L=50001`$ independent runs with majority have error bounded by $`\exp(-2L/200^2)\lt1/8`$. Concatenate the two sets of messages at their respective boundaries.

The domain is nonempty, so $`w\ge1`$. A finite optimal fractional cover exists by compactness after bounding total weight by the cost of singleton rectangles. Use $`n=\lceil8w\rceil\le9w`$ independent public draws. Choose dyadic probabilities dominating half the normalized weights by rounding the half-weights up on a sufficiently fine grid and distributing the spare mass. Any fixed legal pair is missed with probability at most $`(1-1/(2w))^n\le e^{-4}`$. For every sampled list with active triples, use its pointwise chain with fresh coins. Empty cases take defaults and questions outside $E$ use the common exact answer. Total error is at most $`e^{-4}+1/8\lt1/3`$. Taking $`\xi=\min(1/2,\epsilon/(9L))`$ in (9) pays for all repetitions and for rounding. This proves a uniform threshold, without a union bound over the task or any assumption about small alphabets.

## Verification limits

[Exact tests](adverse.py) check the gate, (6), the error budget and two finite abstractions of the graph argument.

* On four vertices each edge has five possible positions in (8), including absence. All nonempty nonbad true subsets, degree caps zero and one, and all possible anchor orders gave $846570$ terminal paths. No uncharged nonbad true vertex was lost. Charging just the supplier removals would leave a lost true vertex uncharged on $113760$ paths.
* For four kept tiles with any nonempty right sides on three active questions, assign true plus, false plus or false minus with at least one true. Each comparison between two false tiles may respond arbitrarily. All $550585$ comparison assignments retained true coverage and excluded opposite answers there. Before filtering, $106994$ initial assignments allowed a false minus to overlap a true plus. These are counts in the abstract checks. They do not count realizable tasks.

The original [four declarations](https://github.com/amcnamara/research-complexity/blob/734ece42794c8ff009d05d7b5554677a3df28e31/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/Reversal.lean) and the seven declarations printed by the two review files passed Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` at trust zero. Each uses only `propext`, `Classical.choice` and `Quot.sound`. The finite conditional identities and the midpoint factorization are hypotheses in the respective Lean checks. Their probabilistic interpretation, the refinement, spectral and martingale arguments, protocol, minimax and limiting bound remain hand proofs.

## Attribution and decision

**Closest comparisons.** [Du, Mitzenmacher, Woodruff and Yang, Theory of Computing 2023, Theorems 3.1 and 4.1](https://theoryofcomputing.org/articles/v019a010/v019a010.pdf#page=12) separate player counts on a promised set problem and give the deterministic simulation for total symmetric functions. Fixing the last set empty in their three-player promise still demands disjointness of the first two sets. The slice therefore violates product legality. [Sundaresan, ITCS 2025, Definition 9 and Theorem 3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol325-itcs2025/LIPIcs.ITCS.2025.89/LIPIcs.ITCS.2025.89.pdf#page=8) and [Huang et al., CCC 2025, Section 1.1.3 and Theorem 7](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/LIPIcs.CCC.2025.33/LIPIcs.CCC.2025.33.pdf#page=5) analyze Chained Index. With two strings, fixing the last index still couples the selected bits of the earlier players. [Efremenko, Kol, Saxena and Zhang, ICALP 2026, Theorems 3 and 5](https://drops.dagstuhl.de/storage/00lipics/lipics-vol374-icalp2026/html/LIPIcs.ICALP.2026.87/LIPIcs.ICALP.2026.87.html) address a white-box adversary which can choose later inputs after earlier randomness. Their positive derandomization statement assumes totality.

**Methods.** [Aaronson, The Complexity of Agreement, preprint v1, Theorems 5 and 6](https://arxiv.org/pdf/cs/0406061v1#page=7) controls two agents' agreement on a scalar expectation by exchanging messages. [Charikar, STOC 2002, Section 3](https://www.cs.princeton.edu/courses/archive/spr04/cos598B/bib/CharikarEstim.pdf#page=5) gives the random hyperplane angle test. [Tao, preprint v2, Theorem 2.11](https://arxiv.org/pdf/math/0504472v2#page=8) gives coarse and fine approximations with precision depending on coarse complexity. [Carenini and Franchi, preprint v1, Theorem 2.1](https://arxiv.org/pdf/2606.06192v1#page=2) gives an abstract regular partition under a refinement hypothesis. These are antecedents for parts of the reasoning. I found no direct deduction of simultaneous control of alternating forecasts together with the charged one-way table and query-dependent sparse decoding from those statements.

**Coverage.** On 27 December 2026 I searched the program, local and public indexes for one-way chains, promises and rectangle covers. The local and DOI vectors were stale. I also searched titles for chained communication, partial functions, agreement and composition, used public web searches, and sampled references and citations in both directions. The offline snapshot reported S2AG CS v2 dated 10 November 2026 with citing years from 2020 and abstracts from 2018, Crossref links from July 2026, arXiv 316 and updates through 25 December 2026. I checked the Du et al. [preprint v2](https://arxiv.org/abs/1905.07135v2), [ICALP edition](https://doi.org/10.4230/LIPIcs.ICALP.2019.97) and [journal](https://doi.org/10.4086/toc.2023.v019a010) identifiers, the [Chained Index preprint v2](https://arxiv.org/abs/2404.07026v2) and published identifier, [agreement proceedings](https://doi.org/10.1145/1060590.1060686), [hyperplane proceedings](https://doi.org/10.1145/509907.509965), the other cited papers and both Tao journal identifiers. The ITCS identifier and [current Tao DOI](https://cdm.ucalgary.ca/article/view/61900) did not resolve in that graph. The earlier Tao identifier `10.11575/cdm.v1i1.61900` did. I did not reconcile every edition or exhaust citation neighborhoods. **Priority remains open.**

**Handback.** Accept this conversion for the specified chain. It rules out a linear worst-case cost along any sequence with unbounded fractional weight under the two-bit and exact one-bit hypotheses. The argument establishes no power saving. Larger first alphabets, a noisy second code, different timing and unrestricted computation are outside this verdict. A distinct next decision is whether an explicit rate can replace the recursively bounded threshold for this same model.

## Replay

From the repository root with the pinned Mathlib packages built, this extracts only the original five parent files and runs the independent Lean and Python checks.

```sh
set -eu
here=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-two
python3 -B "$here/adverse.py"
python3 -B - <<'PY'
from pathlib import Path
from subprocess import check_output, run
from tempfile import TemporaryDirectory

rev = "734ece42794c8ff009d05d7b5554677a3df28e31"
base = "programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits"
with TemporaryDirectory() as tmp:
    dest = Path(tmp)
    for name in ("proof.md", "refinement.md", "resampling.md", "Reversal.lean", "verify.sh"):
        (dest / name).write_bytes(check_output(["git", "show", f"{rev}:{base}/{name}"]))
    run(["node", "graph/github_math.cjs", *sorted(dest.glob("*.md"))], check=True)
    run(["sh", dest / "verify.sh"], check=True)
PY
pkgs="$HOME/Workspace/math/.lake/packages"
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
for src in FourLabels.lean Midpoint.lean
do
  "$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" --trust=0 -DwarningAsError=true "$here/$src"
done
node graph/github_math.cjs "$here/review.md"
```
