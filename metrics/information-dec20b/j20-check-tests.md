# Testing complete words with a changing suffix decoder

CHECK · `j20-check-tests` · 20 December 2026 · start `cd6d77ab8`

**Confirmed** [RANK (1)–(6)](j20-rank-tests.md) at `59455df7d`. For fixed ordinary cut rank $r$, writing $`A=\sum_t D(P,F_t)`$ for the sum of full-cut TV errors and $D$ for TV, the assumed whole-word test with advantage $`c D(P,G)^k-b(A)-\varepsilon`$ yields a single rational classical generator with

```math
c D(P,G_*)^k\le 46 A+b(A)+\xi,\qquad W\le (1+2\lceil100N/\xi\rceil)^{r-1}.
```

The result is conditional. The test must be trained for each proposed generator and evaluated on new complete words, including impossible source paths. I knew the earlier [classifier](j20-check-classify.md), [decoder](j20-check-decoder.md), gradient and composition reviews and ticket. This is retrospective verification. I froze off-support behavior, dependence from reused data, hidden conditional masses, changing grouping and repeated bit costs. After reading I recorded the independent pathwise identity and projected-column test before trying them.

## Information used

The target is one unknown law of length $N$ with alphabets of size at most $q$. Each $`F_t`$ is one hidden probability fit for the entire prefix and suffix at cut $t$, fixed for the proof across all rounds. There is no consistency requirement between cuts. Training has independent source words. In the sibling version it may also draw one independent continuation at a predetermined cut of each original, conditional on the realized prefix. All calls can use independent data. The construction outside the test learner uses only ordinary words, including in this sibling version. The second equivalence uses ordinary words throughout and therefore assumes the discriminator itself needs only those words.

Put $`\tau=1/\lceil100N/\xi\rceil`$. Normalized positive columns of $`F_t`$ and their convex hull lie in an affine subspace of dimension at most $`r-1`$, by intersection with the mass-one plane. The response vectors of bounded prefix functions on those columns lie in a linear space of dimension at most $r$ by the transposed column map. The hull has TV diameter at most one, the responses max norm at most one. Disjoint balls of radius $`\tau/2`$ in these spaces give the width bound $W$ above and test bound $`V=(1+2/\tau)^r`$ respectively for pairwise distances strictly greater than $`\tau`$. In dimension zero use one point. Convexifying columns permits any stochastic regrouping of suffixes. Processing the prefix contracts TV and pulls bounded tests back to bounded tests. Thus both sizes are monotone under separate processing. Independent concatenation keeps internal sizes by adding and discarding independent factors, with exact rank one at seams and additive fit errors. Common hidden inputs need a separate argument.

## Weighted grouping without a minimum column mass

For one round, freeze every dictionary, including the constant one. Work backwards on $`C_t=(X_{t+1},S_{t+1})`$ and $`S_t=l_t(C_t)`$, with terminal label constant. Write $`M,H,\widehat M`$ for the true, fitted and fresh empirical tables of prefix and symbol. Define $`\Delta`$ as in the pin, one half the sum over columns of the maximum absolute unnormalized dictionary response. It contracts under stochastic column maps by triangle inequality. On the good empirical event,

```math
\Delta(\widehat M-H)\le\tau+\alpha_t,\qquad \alpha_t=D(P,F_t).
```

Consider a column of empirical mass $m$ and fitted mass $n$ with normalized responses $x,y$ to a test. Then $`m|x-y|\le|mx-ny|+|m-n|`$. The constant test controls the second term. For a null fitted column choose any hull point and the same estimate holds. With distances half the largest difference over the dictionary, the weighted distance to corresponding fitted points is at most $`2(\tau+\alpha_t)`$. A maximal separated hull net adds at most $`\tau`$. Replacing each used net point by its nearest assigned empirical column at most doubles cost. So a weighted median solution using at most $W$ empirical centers costs at most $`4\alpha_t+6\tau`$.

I checked the additive tolerance against [Arya et al., SIAM J. Comput., Theorem 3.2](https://www.cse.iitd.ac.in/~pandit/lsearchSICOMP.pdf#page=8). Match each optimum to the nearest current center, with self matches preferred. Each missing optimum proposes a swap. Close its match if singly used, otherwise close an unused center at most twice. This is possible since degrees above one sum to at most twice their total excess, the latter equal to the unused count. An affected client can move to the newly opened optimum or to the surviving match of its own optimum. In the second case the distance increase is at most twice its optimum distance by nearest matching. Each client gains the optimum-minus-current term once, or can be assigned that nonnegative upper bound at a shared optimum. At most two other reroutings add four times its optimum distance. This gives factor five for a weighted pseudometric, plus $`\tau`$ since at most $l$ proposals each improve by at most $`\tau/l`$ with $l$ centers. Starting at cost at most one gives at most $`l/\tau`$ improving swaps. Ties can assign centers to themselves.

Decode a label by drawing a symbol from its empirical relative masses in the group. Unseen symbols can be assigned arbitrarily, and empty groups use fixed fallbacks. Replacing each center by the within-group response mean costs a factor at most two. For the combined encode and decode map $R$ this gives

```math
\Delta(M-MR)\le2\tau+2[5(4\alpha_t+6\tau)+\tau]=40\alpha_t+64\tau .
```

This is within (4), including when the group misses fitted mass entirely.

## Telescope along an individual path

For each candidate $G$ and returned test $h$, write $`b_t(x)`$ for the value of $h$ averaged over the candidate continuation after the actual prefix with suffix-derived label $`S_t(x)`$. Set $`b_N=h`$ and $`b_0=\mathbb E_G h`$ using the empirical initialization. Write $`a_j(u)`$ for the average after taking symbol $j$ from prefix $u$ and then running the candidate. On **each** word $x=(u,z)$ and internal cut, with $`c=C_t(z)`$,

```math
b_{t+1}(x)-b_t(x)=a_c(u)-\sum_j R(c,j)a_j(u).
```

There is no conditional suffix of the source on the right. This allows arbitrary discontinuity of $h$ on null words. Sum over cuts and average over $P$. The missing initialization increment compares the actual and empirical first symbols against a bounded function and costs at most $`\tau`$ after halving. This proves (5), also when there is no internal cut.

For every cut and symbol, freeze a list of independent candidate suffixes and use its empirical average $`\widehat a_j`$ on every prefix. Assume uniform approximation within $`\tau`$. If each new average is within response distance $`\tau`$ of a dictionary function $`f_j`$ on the original full fit, let $`e_j=\widehat a_j-f_j`$. For every full suffix $z$,

```math
\left|\sum_u F_t(u,z)e_j(u)\right|\le\tau F_t(z).
```

This includes zero masses. The right side sums to $`\tau`$ even after choosing $j$ by any stochastic function of $z$. Apply first to the deterministic symbol, then to the decoded symbol. Thus their difference costs at most $`\tau`$ after halving. Replacing the full fit by the true law in this paired difference adds at most $`4\alpha_t`$ since the integrand is bounded by four. Uniform simulation error contributes another $`\tau`$, and the old functions contribute at most (4). This proves (6) even if every grouping and the discriminator change.

## Termination and actual cost

Append every stored average. Each round violating the gap $`46A+66N\tau`$ adds a test separated from the entire old dictionary at some cut. Charging one such function per bad round gives a packing in the original response space **at that cut**. Hence $`T=1+(N-1)V`$ rounds include a good one. The algorithm need not see the fit or know the successful round. Minimize the measured absolute half-gap for each candidate's own test. With validation error at most $`\tau`$ on every gap, the selected true gap is at most $`46A+66N\tau+2\tau`$. The discriminator promise on that candidate with accuracy $`\xi/4`$ gives (2) by $`66N\tau+2\tau+\xi/4\le\xi`$. Taking $`\xi\le c\varepsilon^k`$ gives robust modulus $`((46A+b(A))/c)^{1/k}`$. The guarantee holds for a single generator with all persistent labels paid, no index or dictionary needed.

* Allocate failure $`\beta/(4T)`$ to each learner call. For $`B=qW`$ symbols the number of scalar empirical estimates is bounded by $`J=8T(N+1)B(1+TB+q^N)`$. Conditional on the current candidate and test, each simulated list is independent across its entries. The same list can serve every hypothetical prefix by a union bound. Later fresh grouping data are independent conditional on the frozen functions and suffix maps. Fresh validation uses independent paths. Thus $`m=\lceil8(B/\tau)^2\ln(8J/\beta)\rceil`$ per batch suffices by Hoeffding at $`\tau/B`$ for each bounded mean, including masses. The conditional failure probabilities sum even for adaptive candidates. Only the logarithm of the number of hypothetical prefixes enters, and no such enumeration is performed.
* Store kernels by counts at most $m$ and label assignments, with fixed point fallbacks. Compute a conservative ceiling of the logarithm using integer bit lengths. Each training simulation samples a bounded integer, with success probability at least one half per rejection attempt. Over at most $`H_0=(N+1)mT(1+NB)`$ draws, truncating after $`\lceil\log_2(4H_0/\beta)\rceil`$ attempts adds failure at most $`\beta/4`$. This leaves room for the learner calls and empirical failures. Deployment uses the rational kernels, with expected polynomial local sampling time.
* Crucially the next learner receives a fresh **table**, without a nested program for all preceding learners. Its input length is polynomial independently of the round number. A stored prefix function uses at most $m$ evaluations of just one previous whole-word test, with polynomial evaluation and output lengths. Common denominators for the finite averages require at most additive bit lengths. Grouping, comparisons and storage are thus polynomial in $`N,q,1/\xi,\log(1/\beta)`$ and input lengths for fixed $r,c,k$. On failed test calls enforce the promised computation budget and bounded output range by timeout and clipping if needed. The proof needs the promised guarantee on good calls only.

## Reverse implications and controls

From a rational classical kernel realize each transition of probability $`a/b`$ by separate Kraus operators proportional to the corresponding matrix unit with the given output label. Write $`ab`$ in binary, using one integer square for each even exponent and two equal squares for each odd exponent. Dividing the amplitudes by $b$ gives the probability as their sum of squares. Row normalization gives trace preservation on all inputs, with the same memory dimension. A deterministic initial basis state suffices by incorporating any random initial label into the first transition. A rational quantum description gives an exact probability evaluator by composing the word's maps and taking the trace. Clearing denominators per layer costs at most a constant times that layer's input bit length in denominator bits. Subnormalized positive states have entries of modulus at most one, so the intermediate rational sizes are polynomial.

From an evaluator $Q$ with $`D(P,Q)\le\gamma`$, use $`h=\mathrm{sign}(Q-G)`$. The half-gap is at least $`D(Q,G)-\gamma\ge D(P,G)-2\gamma`$. The same accurate evaluator suffices for every candidate. Consequently the deployed error is at most $`2\gamma+46A+\xi`$ on successful training, even if the evaluator cannot sample. For a learned evaluator, allocate separate failure and halve its desired additive error for the test. No horizon factor multiplies the reference or aggregate error.

**An off-support test.** Let $P$ repeat one ternary letter for the entire word with probabilities $`w=(2(1-p)/5,3(1-p)/5,p)`$. Drop the third letter and renormalize for each rank-two fit. Collapse all suffix labels with population masses, giving independent candidate letters. Take $h$ equal to minus one on constant words and plus one elsewhere. It is constant on actual data. Yet the whole half-gap is $`1-\sum_i w_i^N`$. The internal signed half-increments at cut $t$ are $`-\sum_i w_i^{N-t}(1-w_i)`$, summing to minus this gap. Evaluating the test solely on actual continuations would miss it. Also the prefix test on the first letter with values $`(3/4,-1/2,0)`$ has zero response after collapsing the fitted columns and max response $`3/4`$ before collapsing. The common full fit is what makes a packing argument across changing groupings valid.

[The earlier feature proof](../information-dec20/i20-synth-views.md) at `c23f53899` assumed additional structure for predetermined prefix features. [The sibling estimate](../information-dec20/i20-rank-sibling.md) at `214df05fb` controls a sum of square roots with no discriminator. [The linked query obstruction](j20-rank-linked.md) at `db59365cc` concerns bounded expectations over short batches. It does not decide the existence of an efficient raw-sample discriminator. I did not reverify that separate lower bound or the growing-rank example beyond (6).

Archive searches for posterior packing and single swaps recovered the [weighted construction](../information-dec20/i20-rank-access.md). No applicable full-column transfer turned up under packing or median names in pinned Mathlib. [Exact checks](j20-check-tests.py) cover 20 discontinuous tests through $`p=2^{-1200}`$, 60 path increments and 8,255 rational amplitude decompositions. [Lean](j20-check-tests.lean) verifies the weighted column bound and stochastic transfer at trust zero using `propext`, `Classical.choice` and `Quot.sound`. The parent's Python and Lean checks passed. The learning, resource and equivalence arguments are handwritten. No unconditional learning or priority claim.

```sh
p="$PWD/metrics/information-dec20b/j20-check-tests"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```
