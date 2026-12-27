# Independent check of the grid limit with a bounded second menu

**Confirmed.** For the assigned two lists and the late one-bit demand,

```math
\lim_{\eta\downarrow0}\lim_{n\to\infty}
\frac{T(n,\eta)}{m\log_3(1/\eta)}
=\frac a2\approx2.786047074,\qquad
aD_3\!\left(\frac12+\frac{1}{4a}\,\middle\Vert\,\frac34\right)=\frac12,\quad a\gt1 .
```

**Scope.** This checks the leading coefficient, both hard resource bounds, pointwise error and existence of the inner limit for [sb-grid-menu](https://github.com/amcnamara/research-complexity/blob/0257b263b3d20640402f86dcdaf5fa6d5c2a42c7/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/results/sb-grid-menu.json) under the [prediction obligation](../../../../../../OBLIGATIONS.md). I read all twelve pinned files with `git show` at `0257b263b3d20640402f86dcdaf5fa6d5c2a42c7` and checked their SHA-256 values. The [parent return](https://github.com/amcnamara/research-complexity/blob/0257b263b3d20640402f86dcdaf5fa6d5c2a42c7/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-grid-menu/return.md) also discusses lower-order terms, benchmarks and early disclosure. I give no verdict on those additional claims, simultaneous limits or priority.

**Prior exposure.** I had sixteen previous CHECK assignments in this run through the two-bit chain. Exposure was substantial, including noisy reads, intervals, vanishing loss, rate distortion, sparse sets and related searches. I had no identified previous review of this precise limit. I froze the exposure and the adverse test before receiving the source. This is a returning reviewer's check.

The frozen test allowed a forest or very uneven design and a list chosen to cover many different patterns of weak evidence. Below, an exponential moment bounds the gain from choosing the list **after** seeing the first replies. For the opposite direction I compare the best fits with each of the two possible labels fixed, and repair a requested site using a strong vote on just one edge. This gives a second proof at the requested precision.

## Model and scale

There are $n$ disjoint open squares of side $`B=\lceil1/\eta\rceil`$, with $`0\lt\eta\le1/20`$, $`m=nB^2`$, $`L=\log_3(1/\eta)`$ and $`R=\sqrt\eta`$. Each read measures an adjacent horizontal or vertical parity or the upper left bit of a square, correctly with probability $`3/4`$ independently, including repeats. Conditional on public coins the first list is fixed. Its replies choose one of at most $`2^{\lfloor mR\rfloor}`$ second lists, including stops. The whole chosen list precedes any of its replies. The cost $`T(n,\eta)`$ is the minimum over protocols of the maximum total reads over paths. The observer sees both transcripts. A reader sees only public coins, a fixed report of at most $`q=\lfloor m(1-H_2(1/3)+\eta)\rfloor`$ bits including control, and a late index. For every word and index fixed before coins and noise, error must be at most $`1/3`$. Here $`H_2`$ denotes binary entropy in bits. Descriptions and work are free.

Write $`S_k`$ for the sum of $k$ correctness signs, with $+1$ denoting a correct reply. Put

```math
c=\log_3(2/\sqrt3),\qquad
F(b,x)=bD_3\!\left(\frac{1+x/b}{2}\,\middle\Vert\,\frac34\right),\qquad
\phi(b)=F(b,1/2).
\qquad (1)
```

Here $`D_3`$ is Bernoulli relative entropy with base-three logarithms. For $`b\gt1`$, $`\phi'(b)=\tfrac12\log_3(4(1-1/(4b^2))/3)\gt0`$. The function $`\phi`$ vanishes at $`b=1`$ and grows without bound. The [exact checks](grid_check.py) use $`(8/11)^6(20/11)^5\lt3`$ and $`(13/18)^{13}(11/6)^{11}\gt9`$ to bracket the unique root of $`\phi(a)=1/2`$ between $`11/2`$ and $6$. Also $`1/8\lt c\lt2/15`$, so

```math
\frac23\lt ac\lt1 .
\qquad (2)
```

The upper inequality will allow an arbitrarily uneven split of incidences between lists. The lower one makes length-six cycles sufficiently unlikely. The displayed decimal is approximate.

## What the late report forces

Take a uniform word $X$. Put the public tape and any auxiliary coins in $W$, excluding the read noises, coupling the answers at all indices using the same report. Conditional on $W$, at most $`2^q`$ answer vectors $Y$ are possible. With $D$ the Hamming distance from $X$ to $Y$, pointwise error gives $`\mathbb E D\le m/3`$. For each fixed vector $y$, $`\mathbb E_X 2^{-d(X,y)}=(3/4)^m`$. Bounding the selected term by the sum over possible vectors gives $`\mathbb E 2^{-D}\le 2^q(3/4)^m`$.

Let $Z$ include the tapes, both transcripts and the truths outside one checkerboard color. Jensen and the report bound imply

```math
\mathbb E\!\left[\ln\mathbb E(2^{-D}\mid Z)+(\ln2)\mathbb E(D\mid Z)\right]
\le q\ln2+m\ln(3/4)+(m/3)\ln2
\le m\eta\ln2 .
\qquad (3)
```

Given the first replies and tapes, observing the choice of list supplies no new likelihood factor. Every read touches at most one unrevealed bit. Thus the unrevealed bits are conditionally independent, even with different-length lists. The known errors cancel in (3). A remaining site with conditional error probability $p$ for its reported answer contributes

```math
\ln(1-p/2)+p\ln2\ \ge\ \ln(9/8)\min(p,1-p).
```

This follows by the chords of the concave function on the two half intervals. The minimum is its Bayes risk with all other truths revealed, since revealing further sites of the same color does not change this posterior. Let $`G_i`$ be the average of this risk for site $i$. Adding the two color bounds yields

```math
\sum_i G_i\le \frac{2\ln 2}{\ln(9/8)}m\eta.
\qquad (4)
```

The extra truths serve only this lower-bound test. The report size was charged before introducing them. In particular this conclusion would need a new argument if the observer learned the index first.

## A converse by counting the choices of the entire list

Suppose $`2T\le(a-\delta)mL`$ for a fixed $`0\lt\delta\lt a`$. Set $`A=a-\delta/2`$ and $`\beta=\delta/(4A)`$. Fix a tape and discard unreachable second lists. At site $i$ let $`k_i`$ be the first count touching it and $`j_i(M)`$ the count in list $M$. For every remaining list,

```math
\sum_i(k_i+j_i(M))\le 2T,\qquad
\#\{i:k_i+j_i(M)\le AL\}\ge 2\beta m.
```

An edge is counted twice and a corner read once. The number above the threshold is at most $`(a-\delta)m/A=(1-2\beta)m`$. Fix for each list a subset $`U_M`$ of sites **at or below** the threshold on the more frequent of their two colors, of size at least $`\beta m`$. These sets can be quite different from list to list.

### Evidence that survives a short allocation

For $`k=k_i\le AL`$ select the nonnegative attainable score $v$ nearest to $`k/(2a)`$. Take $`E_i=\{|S_k|=v\}`$ and $`p_i=\Pr(E_i\mid W)`$. All sites with larger first count can be ignored. For a fixed color these events use disjoint sets of first noise signs, so they are independent conditional on the tape. In the hypothetical site test, removing the known neighbor values converts incident replies to copies of the site bit. The absolute score is observable at the first history with those other truths. Switching the hypothetical bit value negates the score.

Uniformly in the first count, for some absolute $`b\gt0`$,

```math
p_i\ge \frac b{k+1}3^{-k/(2a)},\qquad
p_i3^{-v}\ge\frac b{3(k+1)}3^{-k/a}.
\qquad (5)
```

Indeed take the mass at the nonnegative score with $`r=(k+v)/2`$ successes. For $`k\gt0`$ consider a binomial law with success probability $`r/k`$. The count $r$ is a mode, hence has mass at least $`1/(k+1)`$. Changing to $`3/4`$ costs a factor $`3^{-F(k,v)}`$. By homogeneity $`F(k,k/(2a))=k/(2a)`$. Rounding costs a bounded change in the exponent for large $k$ by a bounded derivative, and finitely many small counts have positive mass. At zero reads the event is certain. The second bound follows from $`v\le k/(2a)+1`$.

For the actual selected list, condition on the first history, tape and all but this site. On $`E_i`$ the odds are $`3^v:1`$ for the more likely bit. If the second list touches the site $j$ times, the expected final Bayes error given this information is

```math
g(v,j)=\frac{\sum_{u=0}^j\binom ju\min(3^{v+u},3^{j-u})}
                  {(1+3^v)4^j}
\ge \frac{3^{-v-cj}}{2\sqrt3(j+1)} .
\qquad (6)
```

Count $u$ votes for the initially preferred bit, breaking a tie deterministically. Nonincident replies have identical likelihood under both possibilities. Taking only $`u=\lfloor j/2\rfloor`$ gives the inequality since the central coefficient is at least $`2^j/(j+1)`$. The list is known before these fresh replies. A stopping decision based on them would invalidate this calculation.

For a site in $`U_M`$ with $`j=j_i(M)`$, (2), (5) and (6) imply, for a constant $`b_1\gt0`$,

```math
p_i g(v,j)\ge \frac{b_1}{(1+AL)^2}3^{-k_i/a-cj}
\ge \frac{b_1}{(1+AL)^2}3^{-AL/a}=:r_L .
\qquad (7)
```

### How much can selection hide?

Put $`p_* = b\,3^{-AL/(2a)}/(1+AL)`$ with $`b\le1`$ from (5), so $`p_*/R\to\infty`$. Define $`X_i^*=p_*1_{E_i}/p_i`$ at the relevant sites. These variables lie in $`[0,1]`$ with conditional mean $`p_*`$. For each fixed list let $`Z_M=\sum_{i\in U_M}X_i^*`$. Use $`e^{-x}\le1-x/2`$ on the unit interval, then independence **within that fixed set**, to get

```math
\mathbb E(e^{-Z_M}\mid W)\le \exp(-|U_M|p_*/2).
```

Let $J$ be the actual chosen list. Regardless of the selection rule, $`e^{-Z_J}\le\sum_M e^{-Z_M}`$. Jensen now gives

```math
\begin{aligned}
\exp(-\mathbb E[Z_J\mid W])&\le \mathbb E(e^{-Z_J}\mid W)
 \le \exp(mR\ln2-\beta m p_*/2),\\[0pt]
\mathbb E\!\left[\left.\sum_{i\in U_J}\frac{1_{E_i}}{p_i}\right| W\right]
&\ge \beta m/2-mR\ln2/p_*\ge\beta m/4
\end{aligned}
\qquad (8)
```

for all sufficiently large $L$. [Menu.lean](Menu.lean) verifies this exponential-moment argument for a finite law given the means, the factorization for each fixed list and the numerical budget bounds. At fixed tape the word and first replies have finite support. If needed take the ambient site set to be the union of the $`U_M`$.

In each site's conditional expectation, membership in $`U_J`$ and its own $`E_i`$ are known. Keep only these contributions. By (7) each surviving risk is at least $`r_L/p_i`$. The site tests can use different side information since this reasoning takes place before summing their expectations. Averaging (8) over tapes therefore gives

```math
\sum_i G_i\ge \beta m r_L/4 .
```

But $`r_L/\eta=b_1 3^{(1-A/a)L}/(1+AL)^2\to\infty`$, contradicting (4). This rejects the forest and uneven-allocation alternatives at once. A fixed list may touch every site. Nowhere did the argument convert the menu rate into a bound on one site's probability of receiving a second read.

## An upper bound using the gap between two constrained fits

Take fixed $`\alpha\gt a`$, $`t=\lceil\alpha L/4\rceil`$, $`h=L/2`$ and $`g=\lceil4L/c\rceil`$. Use $t$ first reads on each edge off the perimeter, including edges from the perimeter to the interior. Take $g$ first reads each on the upper left bit and each perimeter edge. Use these majorities to set the perimeter. Each strong vote, including each potential fresh one below, fails with probability at most $`3^{-cg}\le\eta^4`$ by the moment $`\mathbb E3^{-S_g/2}=3^{-cg}`$. Preassign the independent fresh votes for analysis, charging only those actually used. A given square has at most $`2B^2+1`$ potential strong votes. Their total failure probability in that square is $`O(\eta^2)`$. Inconsistent perimeters can use a default word with no requests.

At an interior site $z$ compute two minima of the number of disagreements with all first off-perimeter replies, fixing the estimated perimeter and constraining the bit at $z$ first to zero and then to one. Request the site if the absolute difference is at most $h$. Compute all requests from first replies alone.

* At unrequested sites use the lower-cost label and **keep that answer**.
* For each requested site the second list takes $g$ fresh reads on just the edge immediately above that site. These are distinct edges. Use the label of a minimum-disagreement fit subject to the same perimeter and this one extra parity constraint. This fit can be separate for each requested site. Use fixed tie rules and defaults for impossible constraints.

The observer need only produce one vector of estimates. Its coordinates may come from different fits. A cap on requests specified below enforces both the menu and the maximum path length.

### Localizing an error under the open boundary conditions

Assume the potential strong votes in this square are correct. Relative to the truth, a fitted word has a set of wrong parities off the perimeter. Its excess disagreement count equals the sum of the first signed votes on these edges. The dual edges between unit faces form an even graph since the XOR around every face vanishes for both words. No error goes out through the perimeter. Split this graph into edge-disjoint simple cycles by following edges until a face repeats, removing the resulting cycle and continuing.

If a word is wrong at $z$, its errors intersect the row path from the left boundary to $z$ oddly. Some cycle $Q$ has odd intersection there. Toggling the edges of $Q$ alone keeps face parity even. Integrating from the fixed corner along the left column and across rows, each face then forces the remaining vertical edge. This gives a word with the same perimeter and the opposite bit at $z$. Every edge toggled was wrong, so the loss of the original word minus that of the toggled word is the signed sum $`S(Q)`$. If an edge was constrained correctly it cannot belong to $Q$.

Every cycle length $`\ell`$ is even and at least four. A four-cycle surrounding $z$ consists exactly of its four incident edges. Hence a separating cycle avoiding the edge above $z$ has length at least six. For a fixed $z$ at most $`2\ell4^\ell`$ cycles of length $`\ell`$ can witness an error. The closed dual path crosses the whole row evenly, so an odd crossing to the left requires one to the right. Their horizontal separation is at most $`\ell`$. Start at one of at most $`\ell`$ possible left crossings, choose direction and overcount by unrestricted walks. This count has no area factor, even for long thin or nested error regions.

Let $`C_f,C_t`$ denote the first minima at the false and true labels, for analysis. For a false minimizer the toggled word is a candidate for the true label. Thus $`S(Q)\le C_f-C_t`$. This gives the three witnesses below. [Gap.lean](Gap.lean) checks them conditional on the cycle geometry, using the sufficient weak inequality for the negative threshold.

| Event | Some cycle surrounding the site satisfies |
|---|---|
| Request | $`\ell\ge4,\ S(Q)\le h`$ |
| Unrequested error | $`\ell\ge4,\ S(Q)\lt-h`$ |
| Requested error after a correct fresh vote | $`\ell\ge6,\ S(Q)\le0`$ |

In the third case the toggled word obeys the correct edge constraint, so optimality under that constraint suffices. In the first case use a fit constrained to be wrong even when the unconstrained answer was right. This avoids any assumption that a one-bit flip captures the full ambiguity.

### The two tails and maximum cost

For the single possible four-cycle the score is distributed as $`S_{4t}`$ before any selection. The binomial Chernoff bound and $`F(b,-x)=F(b,x)+x`$ give

```math
\Pr(S_{4t}\le h)\le3^{-L\phi(4t/L)}\le\eta^{\phi(\alpha)},\qquad
\Pr(S_{4t}\le-h)\le\eta^{\phi(\alpha)+1/2}.
\qquad (9)
```

For any fixed longer cycle the same exponential moment as for the strong votes gives $`\Pr(S(Q)\le y)\le 3^{y/2-ct\ell}`$. Summing the local counts from length six on costs $`O(3^{y/2-6ct})`$ since $`4\cdot3^{-ct}\to0`$. At $`y=h`$ this is $`O(\eta^{3c\alpha/2-1/4})`$. For either kind of wrong answer, $`y=0`$ suffices for these longer cycles. All estimates bound unconditional witness events, with strong failures added separately. Choose

```math
0\lt\kappa\lt\min\{\phi(\alpha)-1/2,\ 3c\alpha/2-1,\ 1\}.
```

By (1) and (2) this interval is nonempty. The probability of requesting a fixed site is $`O(\eta^{1/2+\kappa})`$, and the probability of a wrong acquired bit there without abort is $`O(\eta^{1+\kappa})`$, uniformly in the word and grid.

Fix $`\rho=\eta^{1/2+\kappa/2}`$. Include all lists for subsets of at most $`\lfloor m\rho\rfloor`$ interior sites, in a canonical order. Use the empty list on overflow and return an ordinary default report. The empty subset already accounts for stops. The binary logarithm of the menu size is at most $`mH_2(\rho)`$ by the subset bound for $`\rho\lt1/2`$. Since $`H_2(\rho)=o(R)`$, this fits $`\lfloor mR\rfloor`$ for sufficiently small $`\eta`$ and then large $n$. No grouping is needed for the leading term.

Before the cap, the mean count is at most $`m\rho/2`$ eventually. For each fixed word the grid counts are independent and each lies in $`[0,B^2]`$. Thus the overflow probability is at most $`4/(n\rho^2)`$ by Chebyshev, below $`\eta/32`$ for sufficiently large $n$ at fixed $`\eta`$. On **every** path the read count per site is at most

```math
2t+\frac{(4(B-1)+1)g}{B^2}+\rho g
=\frac{\alpha}{2}L+o(L).
\qquad (10)
```

This charges the corner and perimeter votes, all repetitions and the most expensive allowed second list.

## One report for every late index

Put $`p=1/3-\eta/4`$ and $`r=\lfloor mp\rfloor`$. A cover of the binary cube by balls of radius $r$ exists with at most $`\lceil(m+1)2^m/\binom mr\rceil`$ centers. For independent uniform centers the probability of missing any given word is at most $`e^{-(m+1)}`$, and the sum over words is below one. The modal-mass bound used for (5) gives a fixed index length of at most $`m(1-H_2(p))+O(\log m)`$. Since $`H_2'`$ is at most two between $p$ and $`1/3`$, this fits the report floor eventually. No menu index, fit choice, abort flag or auxiliary answer is transmitted.

With fresh public coins cyclically shift the vector of estimates and XOR an independent uniform mask before choosing a covering center. For any fixed estimate and any late index, the shifted index is uniform independently of the masked vector. Undoing the operations at the reader therefore adds error at most $p$ at that index. Sampling a shift within $`\eta/16`$ in total variation also suffices. The acquired-bit error without abort and the probability of overflow can each be made at most $`\eta/32`$. Hence total pointwise error is at most $`p+\eta/16+2\eta/32\lt1/3`$. This use of the public tape does not permute the read geometry.

For any fixed allowed $`\eta`$ the inner limit exists. For sufficiently large $n$ there is a feasible protocol using a fixed list, by repeating the corner and edges of a spanning tree until the union of errors in a single square has probability below $`\eta/32`$, then using the report above. Let $N$ be a threshold for feasibility. On disjoint collections of grids concatenate the first lists and then the chosen second lists. The menu sizes multiply and report lengths add. Both floors are respected by superadditivity of the floor of a linear function. The maximum costs are subadditive. For any feasible block of $k$ grids, take as many copies as possible leaving a remainder between $N$ and $`N+k-1`$. That remainder has bounded cost as $`n\to\infty`$ at fixed $`k,\eta`$. The upper limit of cost per grid is thus at most the cost per grid of each feasible block. The lower limit is at least their infimum.

Letting $`\delta\downarrow0`$ in the converse and $`\alpha\downarrow a`$ in (10) gives the claimed iterated limit. There is no interchange of the two limits.

## Cross-check against the pinned argument

**Converse.** The [first-score estimates](https://github.com/amcnamara/research-complexity/blob/0257b263b3d20640402f86dcdaf5fa6d5c2a42c7/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-grid-menu/scale.md) and [site inequality](https://github.com/amcnamara/research-complexity/blob/0257b263b3d20640402f86dcdaf5fa6d5c2a42c7/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-grid-menu/converse.md) choose a score proportional to the first count. This avoids testing an unattainable common value at sites with very few incident reads. In particular, zero first reads give a certain event and no selection information there. The central term in (6) gives the required exponential cost even then. If $`j\le v`$, the smaller term in (6) is always $`3^{j-u}`$ and summation gives exactly $`1/(1+3^v)`$, including ties. Within each color the first events are independent before selection, so summing their information about the list is legitimate. Padding a list can increase the marginal probability of extra reads. It also increases their expected count, which the pinned proof separately charges. Equations (5)–(8) above instead take the hard maximum on each list directly.

**Construction.** The [parent construction](https://github.com/amcnamara/research-complexity/blob/0257b263b3d20640402f86dcdaf5fa6d5c2a42c7/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-grid-menu/construction.md) uses a local flip gap and a common refit. Local gaps can conceal an ambiguity, as the [exact histories](https://github.com/amcnamara/research-complexity/blob/0257b263b3d20640402f86dcdaf5fa6d5c2a42c7/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-grid-menu/experiments.md) demonstrate. Its adjacent-star bound is necessary for that analysis. When two neighboring scores are nonpositive, the exponential moment for their sum counts six edges singly and one edge twice. For a single sign $s$ the doubled factor is $`\mathbb E 3^{-s}=1`$, so the joint bound is $`3^{-6ct}`$ with $t$ repetitions per edge. It survives summation over the four possible neighbors without conditioning on the selected list. A mixed preliminary star has an incident error cycle. If that cycle has length four it must be a neighbor's star, since the site's own star would require all four errors. A longer cycle has the length-six estimate. The pinned grouping costs count entire groups in the path cap. Counting only the requested sites there would undercharge the list. The alternative fit above needs neither this joint estimate nor the grouped menu at leading order.

**Formal coverage.** [Menu.lean](Menu.lean) proves the finite exponential inequality through `GridReview.menu`. [Gap.lean](Gap.lean) proves the signed-sum identity and the conditional gap and repair implications. It assumes the geometric separation property and minimizer inequalities. The pinned [Lean proof](https://github.com/amcnamara/research-complexity/blob/0257b263b3d20640402f86dcdaf5fa6d5c2a42c7/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-grid-menu/GridMenu.lean) and [driver](https://github.com/amcnamara/research-complexity/blob/0257b263b3d20640402f86dcdaf5fa6d5c2a42c7/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-grid-menu/formal.py) check overlapping stars as described in the [verification record](https://github.com/amcnamara/research-complexity/blob/0257b263b3d20640402f86dcdaf5fa6d5c2a42c7/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-grid-menu/verification.md). All four parent and seven review declarations passed Lean 4.19.0 at trust zero with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Their printed axioms were `propext`, `Classical.choice` and `Quot.sound`. The probabilistic reductions, geometry on arbitrary squares, rate and limit arguments are hand proofs.

**Computational coverage.** The [parent control](https://github.com/amcnamara/research-complexity/blob/0257b263b3d20640402f86dcdaf5fa6d5c2a42c7/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-grid-menu/control.py) reproduced the masked tie and its side-20 bound. The [separate exact control](grid_check.py) performed the following tests.

* For two complementary choices leaving six sites of one color lightly read, first counts alternate between two and three. Normalized ambiguity counts have mean $`9/4`$ at a fixed choice. Selecting the smaller after seeing both lowers this to $`3687664267431/2199023255552`$. This rejects an independence assumption after selection.
* I checked (6) at $561$ pairs of odds exponents and final counts, including all ties in those ranges. I decomposed every interior error pattern for side lengths four, five and six. There were $16$, $512$ and $65536$ patterns respectively. At the allowed side $20$ I checked five patterns including full interior reversal, holes, checkerboard, diagonal and nested rings. The longest witness there had length $72$.
* At side four I checked all $4096$ first noise patterns with one reply per off-perimeter edge and correct potential strong votes. At thresholds zero and two the largest per-site error, allowing adverse final ties, was $`109457/524288`$ and $`56971/262144`$ respectively. These small squares test the local implications only. They lie below the allowed range of the main problem.

**Decision.** Accept the leading coefficient for the stated observation and report model. The [prospective range](https://github.com/amcnamara/research-complexity/blob/0257b263b3d20640402f86dcdaf5fa6d5c2a42c7/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-grid-menu/prediction.md) contains this value. No new prospective prediction is claimed by this review. A separate question for the supervisor is whether the same argument works on another planar family in which a designated edge no longer intersects every shortest separating cycle.

## Literature and priority

I compared the [pinned attribution](https://github.com/amcnamara/research-complexity/blob/0257b263b3d20640402f86dcdaf5fa6d5c2a42c7/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-grid-menu/sources.md) with the following primary statements. None is an unverified premise of the limit proof above.

* **Binary continuation.** [Lalitha and Javidi, 2016 v2, Theorem 1](https://arxiv.org/pdf/1605.04851v2#page=3) and [2020 v1, Theorem 3](https://arxiv.org/pdf/2012.00077v1#page=9) give the scalar tradeoff, including the maximum-length constraint in the latter theorem. At type $`1/2+1/(4a)`$ the two relative entropies in nats against $`3/4`$ and $`1/4`$ are $`\ln(3)/(2a)`$ and $`\ln(3)/a`$. The exponents already occur there. A bound on the number of lists gives no such individual continuation probability. Equation (8) handles this difference.
* **Choosing costly measurements.** [Permuter and Weissman, v2, Theorem 4, (49)–(53)](https://arxiv.org/pdf/0904.2311v2#page=16) account for action information and reconstruction in indirect source coding. [Ahmadi et al., v1, Proposition 1](https://arxiv.org/pdf/1207.2793v1#page=9) price rates and side information in a cascade. Here only the observer sees both batches, with separate hard constraints on the list choice and the late report. The logarithmic selection penalty also has a general information-theoretic precedent in [Russo and Zou, 2020, Appendix B, Fact 1 and proof of Proposition 1](https://djrusso.github.io/docs/Information_usage.pdf#page=12). I use the finite exponential sum directly.
* **Which site is doubtful?** [Kohli and Torr, Section 2.1, (5)](https://www.robots.ox.ac.uk/~phst/Papers/2008/PushmeetCVIU08/kt_cviu08_final.pdf#page=5) define the constrained minima known as min-marginal energies. The proof above uses only that definition, without requiring the objective to admit a graph cut optimization. [Globerson et al., ICML 2015, Theorem 5.1, Lemma 5.2 and Theorem 5.8](https://proceedings.mlr.press/v37/globerson15.pdf#page=5) give the fixed-grid flip and alternating-color precedents for Hamming loss. [Zheng and Honorio, September 2026 v1, Theorem 2](https://arxiv.org/pdf/2609.18527v1#page=4) estimate spectral label agreement from a noisy signed graph. Neither observation model prices this two-stage menu with a late report.

**Search limits.** On 27 December 2026 I searched the program, local and public shards, including semantic search, and used academic title queries, web searches and both citation directions. Queries covered almost-fixed-length tests, action-dependent side information, structured prediction, min-marginal energies and adaptive selection bias. The local and DOI vectors were stale. Offline coverage reported S2AG CS v2 from 10 November 2026, citing years from 2020 and abstracts from 2018, Crossref links from July 2026, arXiv 316 and updates through 25 December. I sampled citation neighborhoods for the preprints and the [testing](https://doi.org/10.1109/ISIT.2016.7541591), [indirect coding](https://doi.org/10.1109/TIT.2011.2145510), [cascade](https://doi.org/10.1109/TIT.2014.2358672), [selection](https://doi.org/10.1109/TIT.2019.2945779) and [min-marginal](https://doi.org/10.1016/j.cviu.2008.07.002) records, including the [earlier conference paper](https://doi.org/10.1007/11744047_3). I checked the [older grid title](https://arxiv.org/abs/1409.5834v1) separately from the [ICML edition](https://proceedings.mlr.press/v37/globerson15.html). Several records had no outgoing links. I did not reconcile all editions or find a separate publication record for the 2020 testing preprint. **Priority remains open.**

## Replay

From the checkout root with the pinned sibling Mathlib packages already built, run the following. The temporary directory is below the checkout so the original driver can locate both toolchains.

```sh
set -eu
here=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-grid
python3 -B "$here/grid_check.py"
python3 -B - "$here" <<'PY'
import sys
from pathlib import Path
from subprocess import check_output, run
from tempfile import TemporaryDirectory

rev = "0257b263b3d20640402f86dcdaf5fa6d5c2a42c7"
base = "programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-grid-menu"
with TemporaryDirectory(dir=sys.argv[1]) as tmp:
    root = Path(tmp).resolve()
    files = check_output(["git", "ls-tree", "-r", "--name-only", rev, "--", base], text=True)
    for path in files.splitlines():
        (root / Path(path).name).write_bytes(check_output(["git", "show", f"{rev}:{path}"]))
    run(["python3", "-B", root / "control.py"], check=True)
    run(["python3", "-B", root / "formal.py"], check=True)
    run(["node", "graph/github_math.cjs", *sorted(root.glob("*.md"))], check=True)
PY
pkgs="$HOME/Workspace/math/.lake/packages"
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
for src in Menu.lean Gap.lean
do
  "$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" --trust=0 -DwarningAsError=true "$here/$src"
done
node graph/github_math.cjs "$here/review.md"
```
