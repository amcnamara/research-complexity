# Checking the square-root bound for a noisy first code

**Confirmed for the assigned statement.** Let $X$, $Y$ and $Z$ be finite. For a Boolean task defined exactly when $`P(x,z)\land Q(y,z)`$, assign nonnegative weights to complete rectangles in $P$ so that every pair in $P$ receives weight at least one. Let $w$ be the minimum total weight. Suppose $`D_1(\alpha(x),y,z)`$ uses at most two bits for $`\alpha`$ with error at most $1/3$ at each legal triple, and $`D_2(\beta(x,y),z)`$ uses at most one bit for $`\beta`$ and is exact. There is an absolute $`C\gt0`$ for which

```math
D(B(A(x),y),z)
```

has both maximum message lengths at most $`C\sqrt w\log_2(w+2)`$ and the same pointwise error guarantee. Only the displayed arguments and public coins independent of the fixed input are available. The lengths include all binary flags, control fields and padding. Descriptions and computation are free. The domain is nonempty, so $`w\ge1`$.

**Scope.** I reviewed the eleven files in the default pin for `sb-root-noise` at `fb7506716470346b3eabb04be95372e234b14757`, including its [result](https://github.com/amcnamara/research-complexity/blob/fb7506716470346b3eabb04be95372e234b14757/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/results/sb-root-noise.json), [proof](https://github.com/amcnamara/research-complexity/blob/fb7506716470346b3eabb04be95372e234b14757/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-root-noise/proof.md) and [return lemma](https://github.com/amcnamara/research-complexity/blob/fb7506716470346b3eabb04be95372e234b14757/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-root-noise/returns.md). I read the Git objects and matched the recorded SHA-256 values. The question here asks for one logarithm. The verdict covers that upper bound under the stated budgets. The [feedback tradeoff and larger exact alphabets](https://github.com/amcnamara/research-complexity/blob/fb7506716470346b3eabb04be95372e234b14757/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-root-noise/controls.md), lower bounds, optimality of the logarithm and priority are outside the verdict.

**Prior exposure.** I returned after nineteen earlier reviews in this run, including the qualitative two-bit result and the power saving. I already knew the four-label issue, overlap comparisons, directional refinements and the cost of tabulating reverse replies. I froze my first adverse test and disclosed that exposure before opening the new evidence. My prior experience limits the independence of this review.

**First test.** The [fractional grid](grid.md) has replicated questions, unequal optimal weights and an arbitrarily rare overlap. Forcing a sampled membership summary to support a single answer at the observer fails with error above $0.43$ on a particular grid. Letting the reader resolve the column succeeds at error at most $1/4$ across the family. That distinction is essential in the general argument too. Two independent checks below establish the simultaneous row guarantee by [earliest failed depth](depth.md) and the conditional sign bound by [summing squares](selection.md).

## Reducing to a finite list of tiles

Fix a list of $n$ rectangles with left and right sides $`L_i,R_i`$, allowing repeats, and require accuracy on covered legal triples. We will take a public sample of such a list at the end. Since there are finitely many legal triples, an exact second tape can be fixed jointly for all of them. Complete undefined values arbitrarily and pad both separate codes. For questions at which both second-code outputs coincide the reader needs nothing. At each other question $`z\in E`$, invert the binary decoder so that the answer required is a single sign $`b(x,y)`$, independent of which legal question in $E$ is used.

Call a tile true at $x$ when $`x\in L_i`$ and active at $y$ when $`R_i\cap E\cap Q_y`$ is nonempty, with $`Q_y=\{z:Q(y,z)\}`$. Choose one question in this intersection for each active tile. The choice is independent of the first-code tape. Every true active tile yields a legal representative by completeness and the factored domain. This is also true for an observer outside any distribution used in a proof.

Use the real Hilbert space of four coordinates on each first-code tape, averaging the inner product over tapes. One can merge tapes inducing the same finite maps. Let $f$ be the label indicator vector at $x$, of norm one, and $`d_i(y)`$ the four predictions in signs after inversion at the chosen question, of norm two. Fill inactive predictions arbitrarily in signs. On every true active tile,

```math
b(x,y)\langle f(x),d_i(y)\rangle\ge1/3.
\qquad (1)
```

Fix any law on covered legal triples with questions in $E$. If this set is empty the reader's direct answers suffice. Use just the marginal on $`(X,Y)`$ below. A deterministic transcript shared so far gives views $`U=(X,C_0)`$ and $`V=(Y,C_0)`$. All conditional means on support are functions of the appropriate view. Give arbitrary total definitions elsewhere.

## Why the number of reverse bits is absolute

Put $`F_0=f(X)`$ and take successive conditional means on alternating sides, so odd indices belong to the observer. At a given stage all $`F_j`$ are computed before extending the transcript. The constants are $`K=10^{10}`$ and $`\tau=10^{-14}`$. For $`0\le j\lt2K`$, remove conditional directional tails, separately for every value of the side holding $`F_{j+1}`$. At that conditioning value choose a unit direction $e$ for which the remaining conditional mass satisfying $`\lvert\langle F_j-F_{j+1},e\rangle\rvert\gt\tau`$ exceeds the threshold below. Record $e$, remove those edges and repeat until no such direction exists. Use the thresholds

```math
\theta_j=
\begin{cases}
10^{-10}/n^2 & j\text{ even},\\[0pt]
1/8 & j\text{ odd}.
\end{cases}
```

Each chosen direction removes a disjoint portion of mass greater than $`\theta_j`$, so the direction list has size at most $`1/\theta_j`$. Termination bounds every direction on what remains, including directions never listed. This uses the original conditional denominator. Each index starts anew. Take the intersection of the remaining edge sets at the end.

Only the sender's sketches need communication. The receiver knows its own list. For the pinned hyperplane count, normalize the sender to unit length with an extra coordinate and extend each direction by zero. A uniform random plane through the origin separates the two vectors with probability their angle divided by $`\pi`$, by rotation in their span. The cosine conversion is $`\pi`$-Lipschitz in the observed frequency. For $m$ independent signs the chance of error above $`\tau/4`$ on one direction is at most $`2\exp(-m\tau^2/(8\pi^2))`$ by the bounded independent sample bound. The stated ceiling therefore makes the union cost at most $`\beta=10^{-60}`$ over the **receiver's** list. Average over the old law to fix the planes separately for each index. The same argument at fixed precision on $n$ directions gives the designated estimates for $`F_0,F_2`$ below.

Here is a check of what can replace these planes for this statement. It suffices to list directions $`d_i(y')/2`$ for all tiles and possible observers in the removal procedure. Each forecast is a probability vector of labels at each tape. Sample a tape and one label from that vector by a shared uniform draw using the sender's view. Communicate just the two label bits. Each listed prediction divided by two, evaluated by the receiver at that tape and label, is in $`[-1/2,1/2]`$ and has the desired scalar expectation. Repetitions and averaging fix the draws just as above. This gives the same order of bits for the needed directions, without asserting the unrestricted directional statement for this alternative.

For any proposed extension let $`P_j,P'_j`$ denote projection onto the old and enlarged receiving views for index $j$. Define $`a_j=\|(P'_j-P_j)F_j\|_2^2`$. If $`m_j`$ is the total mass removed at this index, the enlarged receiver can choose the first estimated deviation exceeding $`\tau/2`$ in absolute value and orient it positively. Use zero for no choice. When all estimates are accurate every removed edge prompts a choice and every choice earns at least $`\tau/4`$. The worst loss is two. Testing the conditional mean change against this vector and applying Cauchy–Schwarz gives

```math
(\tau/4)(m_j-\beta)-2\beta\le\sqrt{a_j}.
\qquad (2)
```

### A uniform stopping argument

For completeness, the cited bounded-stage assertion can be obtained by averaging the full sequence of proposed extensions. Work in the fixed joint space of $`(X,Y)`$. At each stage write $`F'_j`$ for the recomputed forecast after the extension. By contraction and $`F'_0=F_0`$,

```math
\lVert F'_j-F_j\rVert_2\le\sum_{\ell\lt j}\sqrt{a_\ell}.
```

Nested projection gives $`\lVert P'_j F_j\rVert_2^2=\lVert F_{j+1}\rVert_2^2+a_j`$. Replacing the input of $`P'_j`$ by $`F'_j`$ costs at most twice the preceding norm difference in squared norm. Average over $M$ stages. The recomputed squared norms telescope and lie in $`[0,1]`$. Thus the averages satisfy

```math
\overline a_j\le M^{-1}+2\sum_{\ell\lt j}\sqrt{\overline a_\ell}.
\qquad (3)
```

Inductively, replacing each average on the right by its recursive upper bound gives a function of $M$ alone tending to zero at each fixed index. There are exactly $`2K`$ indices. Some absolute $M$ therefore ensures a stage with $`\sum_j a_j\le10^{-100}`$, uniformly in the law, number of tiles, dimension and alphabet sizes. Stop **before** the corresponding extension. The designated block by itself can only have smaller projection gain on $f$ by nestedness.

By (2), $`m_j\lt5\cdot10^{-36}`$, so the union cost is below $`10^{-24}`$. The large list allowance occurs at even indices, when the supplier transmits. At odd indices only a constant number of probes is needed. Over all earlier stages the reverse bit count is therefore bounded by an absolute $R$, while all forward sketches and designated blocks use at most $`c_0\lceil\log_2(n+1)\rceil`$ bits for an absolute $`c_0`$. This distinction survives even if the input partitions are extremely fine.

## From small tails to reliable signs

I checked the deletion argument at the pin. Removing the remaining incident edges of a deficient event in a column can charge that event and column only once. A deleted row has already lost more than half its original weight to bad edges or such column removals. Earlier deletions of **other** rows remove none of this row's edges. For $`n^2`$ events and $`\lambda=4\cdot10^{-10}/n^2`$ this bounds the deleted row mass by $`2(10^{-24}+n^2\lambda)\lt10^{-9}`$. A surviving row has at least half its mass available. Two odd tails cost at most a quarter. In the chosen column the incident event still has at least the fraction $`\lambda`$ and two even tails cost only $`\lambda/2`$. The next row again meets the same event. This proves the two-coordinate return by iteration, with the original forecasts throughout. Neither endpoint nor direction is communicated.

There is also a separate proof. [FirstFailure.uniform](FirstFailure.lean) as applied in [the depth check](depth.md) gives a set $D$ with loss below $`3\cdot10^{-10}`$ directly from the tails and (1). For every row in that set, every pair of its true tiles, every observer activating both and every even forecast $`h_k=F_{2k}`$ through $`k=K`$, the two scores have equal sign and magnitudes at least $`1/3-4k\tau\gt13/40`$. This includes repeated indices. It need not preserve the original sign across depths. The control in the same note shows that exchanging the two tail tolerances loses even the first margin.

### Retaining the actual sign

Write $`P_0`$ for conditional expectation given $V$ on functions of $U$, and $`T=P_0^*P_0`$. This is a positive self-adjoint contraction with $`h_k=T^kf`$. The designated block includes a flag indicating that every $`\lVert h_k-h_{k+1}\rVert`$ for $`1\le k\lt K`$ is below $`3/10`$. Subtract the constant uniform four-vector from $f$ to leave squared norm $3/4$. It does not affect successive differences. For an eigenvalue $`0\le t\lt1`$ the squared-difference multiplier sums to

```math
\sum_{k\ge1}t^{2k}(1-t)^2
=\frac{t^2(1-t)}{1+t}
\le\frac{t(1-t^2)}4
\le\frac{1}{6\sqrt3}\lt\frac1{10}.
```

The first inequality uses $`4t\le(1+t)^2`$, and at one the differences vanish. The expected sum is at most $3/40$, so the flag has probability at least $`1-(3/40)/(3/10)^2=1/6`$.

Use the designated block's estimates of all the actual observer's scores at $`k=0,1`$ within $`10^{-3}`$ outside mass $`10^{-5}`$. This uses two lists of size at most $n$ and tolerance $`1/2000`$ on the unit directions. Select the first index with opposite estimated signs and both magnitudes at least $`8/25`$. Selection uses only the extended observer's view. No index has to be sent back.

Let $`T'`$ be the return operator after the designated block alone. The supplier already knows that block, so returning to the row is projection onto the original row information in either case. Its contraction and the gain at index zero give $`\lVert (T'-T)f\rVert_2^2\le10^{-100}`$. By Markov the probability that **any** step-one score changes by more than $`10^{-3}`$ is at most $`4\cdot10^{-94}`$. Here one norm estimate controls all directions of norm two.

On conditioning on the shared flag the combined inaccuracy is at most $`6(10^{-5}+4\cdot10^{-94})`$. Accurate selections imply opposing margins at least $0.318$ for $f$ and $`T'f`$. [The independent sign calculation](selection.md) bounds the conditional selection probability by less than $5/6$. Therefore the event of flag success with no selection has probability at least $1/36$. Retention in $D$ has **not** been used for this probability bound.

On that event, inside $D$ with accurate original estimates, a sign change on the first step at a true active tile would force selection, since $`13/40-10^{-3}\gt8/25`$. Any subsequent change would require a score jump at least $`2(13/40)`$, greater than $`2(3/10)`$. All true active scores for the actual observer thus have the original sign at $`H=h_K`$. This deduction uses the old forecasts. The extended kernel serves only to bound selection.

## Decoding without the first message

Set $`g=P_0 H`$. By the spectral decomposition and a geometric sum,

```math
\mathbb E\lVert H-g\rVert^2
=\langle H,(I-T)H\rangle
\le\max_{0\le t\le1}t^{2K}(1-t)\le\frac1{2K+1}.
```

Thus $`\lVert H-g\rVert\le0.005`$ except with probability at most $`2\cdot10^{-6}`$. Each score changes by at most $0.01$. The conflict of two tiles at a vector is the largest common margin for opposite predictions, maximized over all observers activating both and both orientations, floored at zero. It changes by at most $0.01$ too, since minima and maxima preserve the uniform comparison. The supplier computes conflicts at $H$ using only its view and the public definitions. It need not know the actual observer. On $D$ every true pair has zero conflict there.

Let $`1\le t\le n`$. The following checks compare both graphs on the distance event.

1. The supplier flags failure outside $D$. On $D$ the supplier names a true tile whenever it has more than $t$ remaining neighbors at conflict at least $0.20$, then removes those neighbors. Each step removes more than $t$ distinct indices and no true tile. Hence at most $`\lfloor n/t\rfloor`$ names suffice.
2. At $g$ the observer removes all neighbors of the named tiles at threshold $0.18$. This removes a superset of the supplier's deletions while preserving all true tiles. Now simultaneously remove every vertex of degree greater than $t$ at threshold $0.24$ on what remains. Any true vertex so removed would have had too many neighbors even at the supplier's stopping point, since $`0.24-0.01\gt0.20`$.
3. Keep active survivors with actual score magnitude at least $0.30$ at $g$, and assign their signs. Under the preceding success conditions all true active tiles remain with sign $`b(x,y)`$, since $`13/40-0.01\gt0.30`$. Opposing signs induce an edge at threshold $0.24$. If both signs occur each class has size at most $t$.
4. For each distinct kept pair whose right sides overlap at a question in $`E\cap Q_y`$, fix one such question before the fresh first-code draws. Compare the signs to a majority of fresh predictions at this question and discard every tile disagreeing at any incident comparison. Whenever one tile is true the comparison is legal and has target $`b(x,y)`$. With $m$ fresh copies the chance of any legal comparison error is at most $`n^2 e^{-m/18}`$. One odd $`m=O(\log(n+1))`$ makes this below $`10^{-5}`$. The same block of $`2m`$ bits works for every pair, since the union bound requires no independence across tests. Each comparison needs independence across draws.
5. At least one true survivor covers the actual question. Any other surviving tile covering it must agree, because it faced that true tile at their chosen common question. On a nonempty set of survivors send a default sign and up to $t$ exceptions by index. If all agree, send their common sign and only blanks. Otherwise either sign can be default. Flip the default if any exception contains the reader's question, then undo inversion. The reader sees neither the observer input nor the supplier message.

**Empty list convention.** I read the pinned instruction to guess on an empty final list as referring to zero surviving tiles. An empty list of **exceptions** is the valid unanimous case, as prescribed immediately above it in the source. A spare flag separates abstention from unanimity. Guess independently on abstention, failure or no survivors. This also defines the action on a failed simulation. On arbitrary off-event inputs cap every field by the same slots and use defaults on overflow.

## Accounting for hidden choices

Write $`L=\lceil\log_2(n+1)\rceil`$, so zero can name a blank. Pad the auxiliary schedule to absolute maxima. For every one of the $`2^R`$ possible reverse strings, compute the forward messages sequentially using just $x$ and the earlier bits of that string, including the final designated block, retention flag and padded anchor names. Conditional means need definitions only on positive-probability views. Choose total deterministic defaults as soon as a view is impossible, using just the sender's information. In particular two completions of the same earlier reverse bits yield the same next forward field. The observer can read the field under any such completion, choose its own next bits from $y$ and the simulated history and repeat. By induction this gives the original transcript on the support. No hypothetical control fields pass separately to the reader.

For some absolute integers $`c_1,c_2`$ the first and second bit caps per trial may be taken as

```math
2^R\!\left(c_1 L+1+\lfloor n/t\rfloor L\right)+2m,
\qquad c_2+tL.
\qquad (4)
```

The extra overlap block is common to all branches. The final flag and default sign fit in $`c_2`$. The fixed choice $`t=\lceil\sqrt n\rceil`$ works also at $`n=1`$, and $`\lfloor n/t\rfloor\le t`$.

The probability of proceeding before extra failures is at least $1/36$. Losses for inaccurate initial scores, excluded rows, large distance and incorrect legal comparisons sum to less than $`10^{-4}`$. Fair guesses on abstention leave success at least $`1/2+1/72-10^{-4}\gt1/2+1/100`$ under the chosen law. All preceding estimates were uniform in that law.

### Returning to fixed inputs

For each fixed list of tiles and each law, fix remaining coins by averaging. With the common caps in (4) there are finitely many deterministic chains. Finite minimax gives one distribution over them with at least that last advantage for **every** covered legal triple. This step removes the dependence on the test law. Public coins select the whole chain. Approximate the distribution by dyadic probabilities to within $`1/200`$ in total variation, leaving bias at least $`1/200`$. Even Chebyshev gives error below $1/8$ from 80,001 independent copies, since $`1/(4\cdot80001(1/200)^2)\lt1/8`$. Concatenate all first messages, then all reports, and vote at the reader. No new interaction is needed.

The finite rectangle linear program attains its minimum, since a singleton cover gives a finite upper budget and one may restrict to that compact sublevel set. Draw $`n=\lceil8w\rceil`$ public tiles independently. Round up half of each normalized weight to a common dyadic grid sufficiently fine to keep the sum at most one, assigning leftover mass arbitrarily. Every fixed pair in $P$ is hit on each draw with probability at least $`1/(2w)`$. Its miss probability is at most $`e^{-4}`$. For the selected list use the corresponding chain with fresh randomness. The overall per-input error is at most $`e^{-4}+1/8\lt1/3`$. No sample needs to cover every pair simultaneously. Since $`n\le9w`$ and $`w\ge1`$, both padded lengths have the claimed order with an absolute constant.

## Comparisons and decision

The [previous conversion](https://github.com/amcnamara/research-complexity/blob/06a1247a5bb35474337ad29bba7773ad28218f24/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/results/sb-power-saving.json) and its [review](https://github.com/amcnamara/research-complexity/blob/be633562fbd38e50224c90669efde4c0512d11aa/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/results/sb-check-power.json) gave $`O(w^{1-\gamma})`$ for some absolute $`\gamma\gt0`$. The present argument attains the exponent $1/2$ with one logarithm, still allowing overlapping covers and independent public coins. A lower-bound family with superlogarithmic excess over the square-root scale would have to violate a stated hypothesis. The actual saving here comes from putting the high precision solely in the forward direction.

* [Watts, Theorem 5.3(1), Electronic Journal of Combinatorics 13, R74 (2006)](https://doi.org/10.37236/1100) gives multiplicativity of fractional biclique covers for the ordered bipartite product. This applies to the incidence and unequal-tag factors of the grid. The direct weighted count in the test also verifies the optimum. Neither the product identity nor the optimum supplies an observer report.
* [Batagelj and Zaveršnik, Theorem 2.1, version 1 (2002)](https://arxiv.org/pdf/cs/0202039v1#page=2) and [Cerinšek and Batagelj, Theorem 4.1, version 1 (2015)](https://arxiv.org/pdf/1505.01817v1#page=10) give monotone core deletion results. The survival criterion can be expressed on edges using the minimum of the incident mass ratios. The missing quantitative step is control of the **original** row mass lost under overlapping tests. The first-failure proof bounds it directly.
* [Aaronson, Proposition 4 and Theorem 6, version 1 (2004)](https://arxiv.org/pdf/cs/0406061v1#page=7) gives the nested projection identity and interactive agreement on a scalar expectation with two bits per exchange. Here both forecasts and successive projections change at each stage. Equation (3) supplies a stage bound uniform in the size of the forward lists. A reader who sees only the last message also requires (4).
* [Sundaresan, Definition 9 and Theorem 3, ITCS 2025](https://drops.dagstuhl.de/storage/00lipics/lipics-vol325-itcs2025/LIPIcs.ITCS.2025.89/LIPIcs.ITCS.2025.89.pdf#page=8) and [Huang et al., Section 1.1.3 and Theorem 7, CCC 2025](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/html/LIPIcs.CCC.2025.33/LIPIcs.CCC.2025.33.html) treat Chained Index. Fix both indices with two strings. The all-zero pair and the all-one pair are legal, but crossing their strings violates the promise of equal selected bits. At fixed reader input the domain in this review must permit that crossing. The published lower bounds cannot be applied under that identification.

I checked the program and local search results, semantic results where available, the academic graph and primary statements. Search terms included fractional biclique covers, iterated conditional expectations, agreement, generalized cores and Chained Index. The local history and some vectors were stale. The offline graph reported S2AG CS v2 dated 10 November 2026, citing years from 2020, arXiv 316 with updates through 25 December and Crossref to arXiv from July. I sampled citing and referenced works where available. Local incoming and outgoing counts included 19 and 0 for agreement, 4 and 0 for Watts, 12 and 0 for the early core preprint, 40 and 0 for the two-mode version, 4 and 32 for the Chained Index preprint, and 4 and 42 for the CCC paper. I checked preprint and venue identifiers separately where available. The ITCS DOI was unmatched locally, and the later core DOI has a separate record. Citation and edition coverage is incomplete. These comparisons do not settle attribution.

**Decision for the [chain obligation](../../../../../../OBLIGATIONS.md).** Retain this restricted upper bound. No failed premise in that claim survived the checks. A further test at balanced lengths is whether the report can let the reader resolve its own question without a full list of exceptions, while the supplier also avoids paying a name per anchor. The cost of naming an arbitrary subset in (4) does not prove that this information is necessary in every implementation. No result about arbitrary schedules or complexity classes follows.

## Replay and coverage

From the repository root run

```sh
d=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-root
sh "$d/verify.sh" --parent
node --test graph/test_markdown_math.cjs
```

[The replay](verify.sh) reads the pinned files through Git, checks them against the published hashes when the result is present, and runs the pinned test and build commands in isolation. Its parent option also uses the older dependencies named by the pinned script. The parent tests reproduced the recorded counts, including 41,088 pruning cases and 245,253 graph cases. I counted their auxiliary tests as computation only. The pinned Lean declarations check deletion, two-direction excursions and common retention given the tail hypotheses.

The two new files use Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` with `--trust=0` and warnings as errors. The printed dependencies for `FirstFailure.uniform` and `Selection.selected` were `propext`, `Classical.choice` and `Quot.sound`. [Grid tests](grid.py) and [probability checks](probability.py) use integer or rational arithmetic for assertions. The full theorem is a written proof. In particular the formation and stopping of the transcripts, the spectral and probability estimates outside these lemmas, the protocol implementation and the minimax and sampling steps remain hand deductions.
