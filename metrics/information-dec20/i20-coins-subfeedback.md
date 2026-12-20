# Removing one feedback word about observation counts

**COINS · i20-coins-subfeedback · 20 December 2026.** Feedback based on the empirical distribution of the full observation word gives **no gain** in either limiting budget. This holds even away from minimum communication, for arbitrary finite channels including singular ones and uniformly over input words. The proof removes feedback while retaining vanishing TV. For the stronger interface that supplies a simulated observation with counts known to Alice, the extra message length has a sharp scale.

## Model and result

Alice knows $`x\in\mathcal X^n`$. Only Bob observes $`Y`$ with independent components $`Y_i\sim A_{x_i}`$. In addition to an independent uniform seed both may use private randomness. Bob sends one initial word to Alice, who then sends one fixed-length reply. Bob produces a reusable report before any later questions. Average observations and coins, then score TV to $`B_x^{\otimes n}`$, the product of the target rows, either on average over an iid input prior or in the worst row. No observation is included in this accuracy test. Wire and external seed are charged separately.

Assume the conditional law of Bob's initial word given the observation and seed depends on the observation only through the counts of its letters. It may depend arbitrarily on the seed. Bob's output rule may use the **entire** observation and his earlier coins. Charge the initial word at its worst length. Fix any $`h=h_n\to\infty`$ with $`h=o(\sqrt n)`$.

**Theorem.** One-way coding with the same seed and at most $`O(h\sqrt n)`$ forward bits **in addition to the sum of the two old wire lengths** increases report TV by at most $o(1)$ on every input, uniformly. This holds for arbitrary response kernels. In particular one may remove any such initial word of sublinear length without changing either limiting budget.

In fact, using no shared seed, Alice obtains a vector $C$ and Bob an observation $`\widetilde Y`$ with

```math
\sup_x\mathrm{TV}\big(\mathcal L(C,\widetilde Y\mid x),\mathcal L(\mathrm{counts}(Y),Y\mid x)\big)\to0. \qquad (1)
```

Alice uses $C$ and the original seed to sample the feedback word. She sends the word and her response to Bob, together with the simulation fields. The word itself costs at most its old worst length plus one bit by indexing all shorter strings as well. For deterministic feedback it need not be sent since Bob can recompute it from his counts and seed. Bob runs the original final kernel conditional on his simulated observation, the seed, the feedback word and the reply. He can resample any earlier private randomness from its conditional distribution given his observation, the seed and his emitted word. Given those, the reply brings no further information about that randomness at fixed input. Complete null cases arbitrarily. The original transcript and report arise from the same postprocessing of the ideal pair in (1), so TV contraction proves the theorem.

## Swapping the counts

Alice draws an independent copy $`Y'`$ using her private coins and sets $`C=\mathrm{counts}(Y')`$. At input letters occurring $`n_x\le h^2`$ times the simulation sends every position, its input and the sampled observation to Bob. Use these observation letters verbatim. In what follows take only the other input classes, called large classes, and use $x$ also for a single input label. Alice sends every input count, as well as $C$. Thus Bob can compute the desired observation totals on the large classes by subtraction. The case of no large classes is immediate.

Write $`W=(W_{xy})`$ for the joint counts on large classes in Bob's actual observation and $`W'`$ for those of Alice's independent copy. Each table has independent multinomial rows of sizes $`n_x`$ and cell probabilities $`A_x(y)`$. Use only supported cells. Write $`\mu_{xy}=n_x A_x(y)`$. Let $L$ sum over inputs, giving observation totals. Bob knows $`LW,LW'`$, but need not know either whole table.

On the real vector space of arrays with zero row sums and only supported cells, give vectors the squared norm

```math
\|v\|^2=\sum_{xy} v_{xy}^2/\mu_{xy}.
```

For $`d=L(W'-W)`$ let $u$ be the minimum norm solution to $`Lu=d`$ in that space. It is the orthogonal projection of $`W'-W`$ onto the orthogonal complement of the kernel of $L$. It depends only on $d$ and known row sizes. Choose an integer array $`\Delta(d)`$ with zero row sums, $`L\Delta=d`$ and

```math
\Delta(-d)=-\Delta(d),\qquad \|\Delta(d)-u\|_\infty\le K_A
```

where the last norm is maximum absolute entry. To see this, the fiber contains an integer point $`W'-W`$. The homogeneous null space is specified by a fixed integer matrix and has a basis of integer vectors by rational elimination and clearing denominators. Round coefficients of the difference from the integer point in that basis. The bound is uniform since only finitely many support shapes occur. Choose a nearest feasible array in maximum norm by a fixed tie rule for one sign of each nonzero $d$, use its negative for the other, and use zero for $`d=0`$. This choice needs no knowledge of the initial integer point.

Consider the mapping on signed integer tables of these row sizes

```math
(W,W')\longmapsto (\widehat W,\widehat W')=(W+\Delta(d),\,W'-\Delta(d)).\qquad (2)
```

It is an involution that exchanges the observation totals. Its image law differs in TV from the original product by $o(1)$ uniformly over the large row sizes.

**Proof.** Write $`v=W-\mu,\ v'=W'-\mu`$. With probability at least $`1-O_A(M^{-2})`$ both norms are at most $M$ by the cell variances. With $u$ in place of $`\Delta`$, (2) exchanges the projected parts of $`v,v'`$ while preserving the orthogonal parts. In particular the sum of squared norms is unchanged. Rounding has norm cost $`O_A(1/h)`$ since every supported large cell has $`\mu_{xy}\ge h^2\min_{A_x(y)\gt0}A_x(y)`$. For fixed $M$, both image tables on this event are nonnegative for large $n$ and the sum of squares changes by $`O_{A,M}(1/h)`$.

On any fixed bounded norm window, in natural logs the product multinomial mass of one table satisfies

```math
\ln\Pr(W=w)=c_{(n_x),A}-\tfrac12\|w-\mu\|^2+O_{A,M}(1/h).
```

Indeed Stirling's formula leaves a sum of $`-w_{xy}\ln(w_{xy}/\mu_{xy})`$ and logarithmic prefactors. The linear terms sum to zero. Each cubic remainder is $`O_M(1/\sqrt{\mu_{xy}})`$, and the varying parts of the prefactors have the same bound. Thus the two-table probability ratio under the involution is $`1+o(1)`$ on the chosen event. Summing the common part over that event, then sending $M$ to infinity, proves the TV claim. No lower bound on the proportions of large classes is used.

In particular $`(LW',\widehat W)`$ has law within $o(1)$ of $`(LW,W)`$ because $`LW'=L\widehat W`$. This step preserves fluctuations within the count fibers even when the observation graph is disconnected. It does not condition the *actual* observation on a possibly rare requested count.

## Making the change without knowing the input

First give both parties a common uniform permutation of the $n$ positions. We remove its cost below. For each input label of count $`n_x\gt0`$, Alice selects just its occurrences in the first

```math
l_x=\min\{n,\lceil n h/\sqrt{n_x}\rceil\}
```

positions in that order. For small classes this selects everything, as required. She sends the selected positions and labels. In a large class the selected count has mean between $`h\sqrt{n_x}`$ and $`h\sqrt{n_x}+1`$ and variance at most the mean by sampling without replacement. If any large count exceeds $`3h\sqrt{n_x}`$, send a failure flag and leave the actual observation unchanged. Otherwise, in each large class Bob changes the observation counts among the selected positions by $`\Delta_{x,\cdot}`$, using a uniform arrangement with the new counts. If infeasible leave the entire observation unchanged.

The probability of failure tends to zero uniformly. Indeed with high probability each selected large count is at least half its mean and below the cap. Conditional on these positions all supported observation counts there are at least a fixed positive multiple of $`h\sqrt{n_x}`$ with high probability by the row laws. For fixed $M$ on the earlier norm event each entry of the change is $`O_{A,M}(\sqrt{n_x})`$. First let $n$ and then $M$ grow.

With the uniform permutation, conditional on the input the construction is invariant under every permutation within an input class. Thus the resulting observation is uniform given its joint table and the request $C$. The ideal observation has the same property. On success the resulting table on large classes is exactly $`\widehat W`$, with the independent small rows copied from Alice's draw. The possible failure changes this comparison by $o(1)$. Applying (2) and the common uniform conditional laws gives (1) with the temporary common order.

### All bits paid

Set $`m=h\sqrt n`$. There are $`O(m)`$ selected positions under the cap, and small classes use at most $`|\mathcal X|h^2=O(m)`$ positions. Counts, including the selected counts and $C$, cost $`O(\log n)`$ bits. Send the subset of size $j$ in the first $`l_x`$ positions by its index for each class. For $`j\le\min(l_x,3h\sqrt{n_x})`$,

```math
\log_2\binom{l_x}{j}\le O\big(h\sqrt{n_x}\log_2(e n/n_x)\big)=O(m).
```

For positive $j$ use $`j\log_2(e l_x/j)`$, increasing through $`j=l_x`$. If $`l_x\lt3h\sqrt{n_x}`$ just use $`l_x`$ bits. Otherwise substitute the cap using $`l_x\le n h/\sqrt{n_x}+1`$. The final bound uses boundedness of $`\sqrt u\log(e/u)`$ for $`0\lt u\le1`$. The alphabet is fixed. The simulation fields can be padded to fixed worst length.

To remove the common permutation let $`a_0`$ be the least positive observation probability and choose a fixed constant $K$ so that at most $`Km`$ letters are selected on non-abort paths. For each input word and each fixed order, the joint law of $`(C,\widetilde Y)`$ has density bounded by $`b=a_0^{-Km}`$ relative to the law of Alice's request times an **independent** original observation. Indeed conditional on the request the unselected positions retain their original joint product distribution. Only supported letters can be written on the selected positions, whose original conditional mass for each supported string is at least $`1/b`$. An order exceeding the size cap makes no changes.

Draw $N$ independent uniform orders. For a fixed input the expected TV from their mixture to the full-order average is at most $`\tfrac12\sqrt{b/N}`$. At each atom the second moment of the density is at most $b$ times its mean. Average the variance bound for the empirical mean and use Cauchy–Schwarz. Changing an order affects TV by at most $`1/N`$, so the probability of exceeding this expectation by $`1/n`$ is at most $`\exp(-2N/n^2)`$ by bounded differences. A power of two $`N\in[bn^4,2bn^4)`$ suffices by a union bound over at most $`|\mathcal X|^n`$ words. Fix such a menu and send a uniform choice of its index using $`O(m)`$ more bits. No external seed is used for the simulation.

## Necessity for the stronger interface

Let the inputs be iid uniform bits, with a fair erasure observation. Suppose (1) holds even in mean, allowing an arbitrary seed and $b$ forward bits with no feedback. Let $K$ be the actual number of reveals and $`K'`$ the reveal count in Alice's request. Then $K$ is independent of $`K'`$ since the mask is independent of all Alice's data. The law of $`K'`$ is within $o(1)$ TV of a fair binomial. The requested and emitted reveal counts must agree and every emitted nonblank must match the input, with probability tending to one.

But on $`K'-K\ge d`$, this success requires at least $d$ correct bits on actual blanks. Fix the actual observation, seed and Bob's coins. For each possible message the proposed synthetic observation is fixed. If it guesses at least $d$ blank bits, all guesses there are correct with probability at most $`2^{-d}`$ under the conditional input prior, before using the message. A union over messages bounds the probability of success **and** $`K'-K\ge d`$ by $`2^{b-d}`$. This avoids conditioning on $`K'`$, which could itself depend on the input.

If $`b\le C_0\sqrt n`$ along a subsequence, take $`d=\lceil(C_0+1)\sqrt n\rceil`$. The binomial central limit theorem and independence give a positive limiting probability of the required difference, contradicting the vanishing union bound and overall success. Thus $`b/\sqrt n\to\infty`$ is necessary in this example and any such growth suffices by the theorem. This lower bound concerns the **simulation interface**. It gives no separation of unrestricted report rates.

## Scope and controls

For general sublinear feedback, guessing the feedback word uniformly before encoding loses at most its alphabet size as a factor in overlap. Indeed condition on Bob's actual feedback and keep only the match. This gives zero one-way exponent at vanishing interactive error. At minimum wire [TIMING (8)](i20-timing-side-seed.md#sublinear-feedback-at-minimum-forward-rate) at `0c991430b` already identifies the seed price, and the conversion above does not need minimum wire. In the general interior case [the zero-exponent comparison](i20-coins-zeroexponent.md) at `5891178ce` leaves the step from subexponential overlap to vanishing report TV open. The count result uses permutation invariance within input letters. A statistic revealing arbitrary positional information need not have this invariance.

The same count result applies to the joint type of fixed disjoint observation blocks by treating a block as one letter. It also covers a fixed number of types in known disjoint groups. Use independent constructions on groups growing without bound, or send a whole group if it is small. For a uniform bound one may run the theorem separately at each group length with its own slowly increasing parameter, and send all groups shorter than $`\sqrt n`$ directly.

**Why the allocation in (2) matters.** Take two equal input classes of size $m$ with fair binary observation rows. The two counts of ones are independent, each of variance $`m/4`$. The correction puts half the change in each class up to integer rounding. Putting the full change in the first class instead makes its resulting count the independent requested total minus the second count. Its variance is $`3m/4`$, and the central limit theorem gives a different limiting normal law after centering and division by $`\sqrt m`$. Thus there is nonvanishing TV even though the total agrees exactly in the signed table. Negative entries occur with vanishing probability here.

[Python](i20-coins-subfeedback.py) checks 500 conditional exchangeability cases, 34 common-order selections, and exact rational count distributions with fair, asymmetric and deterministic rows. For two fair rows of size 64 the corrected table TV is about 0.00375 versus 0.30585 with the entire shift in one row. [Lean](i20-coins-subfeedback.lean) checks the scalar quadratic identity, opposite shifts and the two-row minimization in `CountFeedback.change`, `swap`, `weighted` with `propext`, `Classical.choice` and `Quot.sound`. Uniform estimates and the simulation proof are handwritten. Independent verification and priority are open.

```sh
python3.13 -B metrics/information-dec20/i20-coins-subfeedback.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-subfeedback.lean)
```
