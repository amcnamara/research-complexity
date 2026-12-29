# What can be prepared before the cut is chosen?

The [hidden levels](hidden.md#hide-the-lower-levels) give a second obstruction without any order requirement on probes. It concerns **shared setup for full recovery**. It is important here that the cut is requested after the common observations. The usual input already contains the exchange when probing begins.

## Task and tradeoff

Use the intact description with the $G$ low labels arbitrarily permuted. Fix all other label assignments publicly, so the high part of the final word is known when the cut is low. The observer first makes at most $t$ adaptive binary observations of the intact description. After this common setup request **one** low cut, at an odd link from $k/2+1$ through $3k/4-1$. Exchange column two in each clock on that link as in [the clock construction](clocks.md#what-is-hidden). Even give the requested link, both changed record locations and both old and new record contents for free. Allow at most $q$ further adaptive binary observations, of either version. Give any amount of free computation and independent randomness. Require success at least $2/3$ for **each** layout and request. The same setup distribution must serve all requests, with no obligation to get all requests right on one tape.

For the full endpoint, if $`q=o(m)`$, then

```math
t=\Omega\!\left(m\log_2\min\left\{a,\frac{m}{q+1}\right\}\right),
\qquad a=k/8 .
\qquad (1)
```

The lower bound holds even for arbitrary binary predicates of the description in each stage. In that relaxed model it is tight up to constants. At $q=0$ it is also tight for ordinary map bits and for printed probes, giving $`\Theta(m\log m)`$ common setup. For the **colour** there is no cost at all. Every such request has a blue sink. Even if the intact case is offered as another request, its red colour is known from the request type.

## Many threshold answers encode the level order

Let $`p=2ab=\Theta(m)`$. For the lower bound fix the last level of the low rectangle publicly and permute the other $p$ labels. Put their $2a$ levels in consecutive pairs starting with $k/2,k/2+1$. A cut at the end of any pair leaves precisely the low labels in that pair and all preceding pairs at one, with the other low labels zero.

Choose any power of two $`2\le r\le a`$ and group those pairs consecutively into $r$ equal groups. Use the $r-1$ requests at boundaries between groups. A label has a zero-based group number of $`u=\log_2 r`$ bits. Concatenate the $p$ numbers in physical label order to give a string of $B=pu$ bits. All balanced assignments occur. Fix one canonical layout for each assignment. Their number is

```math
\frac{p!}{((p/r)!)^r}\ge (r/e)^p .
```

This uses $`p!\ge(p/e)^p`$ and $`(p/r)!\le(p/r)^{p/r}`$. Sample uniformly from these layouts for the counting argument.

Fix a common setup tape and a continuation tape for each of the $r-1$ requests for the moment. For each layout record the setup replies once. Then concatenate, separately for each request, its free edit data and further replies, restarting from the common state. Pad to fixed lengths. A constant number of positions and records costs at most $`C\ell`$ bits per request for a fixed $C$. The resulting state has length at most

```math
A=t+(r-1)(q+C\ell).
```

The observations can depend on all earlier replies in their respective runs. Once the tapes and the recording are given, each answer can be reconstructed. This counting device does not make the $r-1$ requests part of a single execution or charge $t$ more than once.

To predict any group bit, give the predictor the true earlier bits of that same label. They specify a dyadic interval of possible groups. Ask for the recorded answer at the boundary between its halves. At the physical label in question a one means the earlier half, hence bit zero. A zero means bit one. The preceding bits choose the request independently of its success. For each fixed layout and target bit, averaging over tapes makes the prediction error at most $1/3$ by the full-answer guarantee.

## Marginal correctness is enough

Couple all runs with the same random setup and their usual continuation randomness, using fresh independent coins as needed. The expected number of incorrect predictions is at most $B/3$. Thus some fixed tapes attain at most this average over layouts. On at least a fifth of the layouts there are at most $`5B/12`$ mistakes by Markov's inequality.

On those layouts the state and the mistake set reconstruct the entire string. Proceed from the first bit, correct each prediction if marked, and then use the now correct prefix at the next step. [Reuse.lean](Reuse.lean) proves this injectivity and the resulting count. Write $`z=5/12`$ and $`H(z)=-z\log_2 z-(1-z)\log_2(1-z)`$. At most $`2^{H(z)B}`$ sets have size at most $zB$, since a product law of parameter $z$ assigns each such set probability at least $`2^{-H(z)B}`$. Therefore

```math
(r/e)^p/5\le2^{A+H(z)B},\qquad
t+(r-1)(q+C\ell)\ge (1-H(z))p\log_2 r-p\log_2 e-\log_2 5 .
\qquad (2)
```

Take $r$ the largest power of two at most $`\min\{a,p/(q+1)\}`$. This diverges for $q=o(m)$. Since $`rq\le p`$, $`r\ell\le a\ell=o(p)`$ and $H(z)\lt1$, (2) gives (1). In particular even $`q=O(m/\log m)`$ gives an $`\Omega(m\log\log m)`$ setup lower bound. No requirement of storing names or following walks has been imposed.

## Upper bounds and missing conversion

For arbitrary binary predicates, use the least power of two $r$ that is at least $p/q$, capped at $a$. Use $r=a$ when $q=0$. Identify the last low level by one membership flag per label, and learn each remaining label's group in $`\log_2 r`$ further bits. Each is a function of the intact rows. In fact from the public positions at level $k/2-1$, the single $S$ copies into the active rectangle assign the labels to successive levels. Every low label has its input in the preceding active level in the same column. Iterating this mathematical determination recovers the required grouping.

A request determines the status of all groups except possibly the one it splits. If $r=a$, no group splits. Otherwise ask individually for inclusion at the at most $`p/r\le q`$ affected labels. Other sites have public levels and clock membership. This is exact and gives the matching order in (1). For literal map bits the $q=0$ upper bound uses the $\ell$ binary digit masks at each unary low $S$ output in setup. Directly reading the print also suffices. We do not know a matching upper bound in those models throughout the intermediate range.

Any strategy with a common linear number of setup probes must use a linear number of later probes in the worst case for full recovery, by (2) or by applying (1) along a subsequence. A claim against **ordinary adaptive depth** would require showing that every cheap tree can use the same preliminary replies before learning which exchange occurred, with sublinear extra observations after it learns this. A tree can learn about the particular exchange early and concentrate all subsequent probes on one threshold. In the relaxed model the extreme case uses no preparation and just one binary predicate per output bit after the request. The information lower bound alone cannot exclude such access. It also cannot give a lower bound for the common colour.

## Consequence for a single input with a fixed first batch

Suppose on an already edited input the first $t$ **map-bit probes** are specified simultaneously from public data and coins. Allow up to $q$ further fully adaptive bit probes. Simulate this first list on the intact layout before the request. For each later cut the two free changed records give the correct replies at their rows on **any** words in the list. All other replies are already exact. The public arities and tables have not changed, so it is the same list. Now run the adaptive continuation on the actual cut input. For any fixed layout and cut this reproduces its output distribution. No success on other cuts with those same coins is needed.

Thus (1) applies to the first batch of such a full-endpoint tree. The same simulation works for single-name membership queries by substituting the two new names, and for printed probes by replacing only the changed digits. For whole observations, recording one response uses $2m$ bits. Patching only the two affected outputs still suffices. The simulation depends on being able to update a probe reply locally. An arbitrary global predicate on the edited input need not be patchable this way.

In particular with **one nonadaptive batch**, the full endpoint has cost $`\Theta(m\ell)`$ in map bits, $`\Theta(\ell)`$ in whole observations and $`\Theta(m\ell)`$ in printed probes on the entire [hidden-level variant](hidden.md). For the upper bounds a fixed distinguishing list of $`O(\ell)`$ words determines all binary functions of at most two named inputs per row. Indeed two distinct functions disagree on at least $1/16$ of all words by the four-variable union of their supports. There are $`O(m^2)`$ possible functions and hence $`O(m^4)`$ pairs. A union bound proves existence of the public list. Read both maps on that list or read the print. The [one-observation test](hidden.md#what-the-actual-endpoint-costs) still decides the colour, even with a fixed batch randomized independently of the input. The full recovery obstruction alone loses the bit.
