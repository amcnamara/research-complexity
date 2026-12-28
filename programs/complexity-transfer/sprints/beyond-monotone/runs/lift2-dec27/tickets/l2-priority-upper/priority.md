# What dispersed priority rules can and cannot recover

Use the [same canonical separator and conventions](bundles.md#physical-separator-and-actual-not-count), including $`k=\lceil\log_2(P+1)\rceil`$ actual NOTs and both full closures. This note allows signed terms on **arbitrary** physical sites. On the lower-bound side fixing one coherent row leaves the full $`n=15v`$ cube. The required integer, after subtracting the fixed contribution, is its exact weight. In the upper comparison we predict the full weight on every $P$-bit word. The order of quantifiers on that comparison matters.

## A cost for changing the first satisfied rule

Let $S$ count all rules, including defaults, of $B$ ordered lists, each with one fixed output per rule. Size can only decrease on restriction. Define $`I=[\lceil n/4\rceil,\lfloor3n/4\rfloor]\cap\mathbb Z`$, $`L=|I|`$. Sample a uniform weight in $I$ and a uniform word of that weight. For any menu, even randomized independently of the word with these resource bounds, the hit probability $`\sigma`$ satisfies
```math
 \sigma \le \frac B L + \frac{8B}{n}\log_{4/3}(S/B).
 \qquad (1)
```
In particular polynomial total description and constant success imply $`B=\Omega(P/\log_2 P)`$. If $`S/B=P^{o(1)}`$, even that order of magnitude is impossible. If $`S/B`$ stays bounded one needs linear $B$.

For a fixed list of length $s$, choose a uniform maximal chain by adding the coordinates in a uniform random order. Write $`J_t`$ for the first satisfied index at weight $t$. A run of equal indices hits at most once on the chain. Thus the number of hits over $I$ is at most one plus the number of changes in $`J_t`$ between adjacent weights there.

At the next step an earlier winner can be lost only by turning on one of its negative literals. If instead an earlier rule becomes the winner, the bit just added has to occur positively in that new rule. Conditional on the lower word the new bit is uniform among its zeros, and conditional on the higher word it is uniform among its ones. The probability of a change is at most
```math
 \frac{\mathbb E d^-(J_t)}{n-t}+\frac{\mathbb E d^+(J_{t+1})}{t+1},
```
where $`d^-,d^+`$ count distinct negative and positive literals. Remove impossible terms and duplicate literals within terms. Summing costs at most $`(4/n)\sum_{t\in I}\mathbb E d(J_t)`$ with $`d=d^-+d^+`$.

For an index $i$ with probability $`q_i`$ of winning at this layer, $`q_i\le(3/4)^{d(i)/2}`$. At least half the literals have the same sign. Meeting those alone costs at most this probability by sampling without replacement. Therefore
```math
 \mathbb E d(J_t)\le 2\sum_{i:q_i\gt0} q_i\log_{4/3}(1/q_i)
 \le 2\log_{4/3}s .
```
Use concavity of log, then sum over lists and use concavity again. Uniformity of each layer on the chain proves (1). This accounts for long terms even with unrestricted overlap. No assumption on how the correct list is selected enters the count.

## When many entries reuse one priority order

Suppose there are only $J$ priority searches, with $S$ rules total. Allow **any** function of the $J$ first satisfied indices to give a set of up to $B$ guesses. In particular, duplicating an order with different output labels costs only one search here. A deterministic cover for every word must obey, for $`0\lt\alpha\le1/2`$,
```math
 B\ge n+1-2\alpha n-J\left\lceil\frac{2\ln(4S)}{\alpha}\right\rceil .
 \qquad (2)
```
Thus $`J\log_2(2S)=o(n)`$ forces $`B\ge n-o(n)`$, by taking $`\alpha=\sqrt{J\ln(4S)/n}`$ eventually. This is a first-order sharp obstruction since $`n+1`$ constant guesses cover every positive weight from $v$ to $P$.

Pin each residual coordinate independently with probability $`\alpha`$ to an independent fair bit. With probability at least one half at most $`2\alpha n`$ are pinned. Each term with more literals than the displayed ceiling survives with probability at most $`(1-\alpha/2)^{2\ln(4S)/\alpha}\le1/(4S)`$. Thus some such pinning destroys every long term. Go through the searches. For each, set the remaining literals of its first compatible term to make it true. Earlier terms already contradict the known bits. Later extensions cannot change this first hit. At most the displayed ceiling of positions was used per search. Every remaining weight has a different required label and **exactly the same** candidate set. This proves (2). The same proof works along one adaptively chosen sequence of at most $J$ searches from a pool with at most $S$ rules in total, since earlier answers are fixed.

This is a specialization of the supervisor's [simultaneous restriction argument](https://github.com/amcnamara/research-complexity/blob/ee3b871996dbb70361d89162d8d042de1658ac5b/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-010342-priority.md#a-single-compatible-restriction-for-the-whole-menu) to exact counting. Here the starting cube is wholly positive. Its number of remaining count values is exactly one plus its free dimension. This gives the leading constant in (2). In the enlarged model allowing arbitrary postprocessing the threshold on the number of searches is real. Read consecutive sets of $`\lfloor\log_2 n\rfloor`$ residual bits by listing all patterns of each set and returning its weight. Summing the replies gives the exact count with $`O(n/\log_2 n)`$ searches of polynomial total size. This uses a combination of replies forbidden in the original single-list entries.

## A penalty for little overlap

There is also a stronger bound when tests are dispersed but seldom true together. On the residual cube, discard rules that can never win. Let $`\Lambda`$ be the expected **total** number of simultaneously true remaining terms across all lists, including winners, under a uniform weight from zero through $n$ and a uniform word on its layer. Thus $`\Lambda\ge B`$. The weight law in this definition includes both endpoints. The success $`\sigma`$ is still measured on $I$. At polynomial $S$ one has
```math
 L\sigma \le \Lambda\left(8\sqrt{1+D}+\tfrac18\right),
 \qquad D=\left\lceil 2\log_{4/3}(8S/\Lambda)\right\rceil .
 \qquad (3)
```
So with $`\Lambda=O(B)`$ even arbitrary locations and orders need $`B=\Omega(P/\sqrt{\log_2 P})`$ for constant success. This includes arbitrary polynomial-size decision trees, by using their disjoint leaf terms and one default. A menu with $`B=O(P/\log_2 P)`$ succeeding everywhere would need at least $`\Omega(\sqrt{\log_2 P})`$ true useful terms per list on average for this law.

Indeed a term of width $d$ with $a$ positive literals is true with probability
```math
 m=\int_0^1 p^a(1-p)^{d-a}\,dp=\frac{1}{(d+1)\binom da}
```
under the full layer law. Sampling an independent Bernoulli input given a uniform bias gives that law by the same integral. At a prescribed central weight $t$ its probability of truth divided by $m$ is
```math
 (d+1)\frac{\binom t a\binom{n-t}{d-a}}{\binom n d}.
```
For $`d\le D`$ and large $n$, $`4d^2\le n`$. The fraction is a hypergeometric point mass, at most twice the corresponding binomial point mass at $`p=t/n`$. Compare sampling with replacement conditioned on no repeated position. The conditioning event has probability at least $`1-\binom d2/n\ge1/2`$. The binomial point mass is at most $`4/\sqrt{d+1}`$ on this central interval. For a direct check when $`d\ge1`$, integrate the coefficient on the unit circle. Its absolute value is at most
```math
 \frac{1}{2\pi}\int_{-\pi}^{\pi}
 \exp\left(-2dp(1-p)\,\frac{x^2}{\pi^2}\right)\,dx
 \le \sqrt{\frac{\pi}{8dp(1-p)}} .
```
This uses $`|1-p+p e^{ix}|^2=1-4p(1-p)\sin^2(x/2)`$ and $`\sin(|x|/2)\ge |x|/\pi`$. The case $`d=0`$ is direct. Sum the resulting $`8\sqrt{D+1}\,m`$ over all short terms. A term can contribute only at its one target layer, even before testing priority. All longer terms together contribute at most $`S(3/4)^{D/2}\le\Lambda/8`$ there, using the bound in (1) at each term's own target. Union bounds give (3).

## Matching the randomized scale

Here is a polynomial-size **random menu** with $`B=O(P/\log_2 P)`$ and probability above $`7/10`$ of an exact hit on each given physical word, including every positive word. This comparison does not change the required zero-error pointwise diagnostic. It shows why no single input distribution, with an upper bound on average hit probability tending to zero for every menu of that size, can prove a stronger pointwise lower bound.

Choose $`w=\lfloor\log_2 P\rfloor`$. For **each** sign generate $`4\cdot 2^w`$ ordered rules independently. Each samples $w$ positions uniformly with replacement and requires all those bits to have the chosen sign. Repetition within a rule can be removed. For a fixed word let $`p\ge1/2`$ be the fraction with a more frequent sign, and put $`q=p^w`$. The first successful index $j$ on that sign is geometric of parameter $q$ until the cutoff. With probability above $`7/10`$,
```math
 \tfrac14\le jq\le 4 .
```
The chance of an earlier success is at most $`1/4`$ by a union bound. The chance of no success by $`\lfloor4/q\rfloor`$ is at most $`\exp(-q\lfloor4/q\rfloor)\le e^{-3}`$. This index is within the generated list. Ties of the two signs are harmless.

For each rule index $j$ take **all** integers $`t\in[0,P]`$ satisfying
```math
 P^w\le4j t^w\le16P^w .
```
The largest and smallest admissible fractions differ by at most $`1-16^{-1/w}\le(\ln16)/w`$. Thus $`A=\lceil3P/w\rceil+1`$ slots suffice. Make $A$ copies of this priority order. Rule $j$ in copy $a$ emits the binary code of the $a$-th admissible $t$ for the positive sign, or of $`P-t`$ for the negative sign. Use arbitrary fixed codes in vacant slots and at the mandatory default. This realizes exactly the permitted syntax with $`B=2A`$ and polynomial total description, even writing every rule separately. On the good event some copy gives the actual transcript. There is no computation inside the rule besides testing its literals.

For **any** specified distribution on inputs, averaging gives one fixed deterministic menu of this size covering more than $`7/10`$ of its mass. Independent repetitions bring this above any prescribed fixed probability less than one. This does not work simultaneously on every word. In fact (2) shows that for any fixed draw, even the union of $`o(P/\log_2 P)`$ draws of these two-order menus, if its total number of guesses stays $`o(P)`$, must miss some positive. Hardwiring any one draw still leaves the same two priority indices determining all outputs.

Equations (1) and the random construction settle the order of the constant-success randomized comparison at polynomial total description. Bounds (2) and (3) give restrictions on any successful deterministic proposal. The remaining pointwise case permits many different priority orders, dispersed literals and heavy overlap simultaneously.

## Checks

[Priority.lean](Priority.lean) checks the first-index alternative, the count of possible hits along a changing chain and the cardinality argument when all priorities are fixed. [The exact replay](priority.py) checks 217,740 central edges with 96,512 changes, 80,536 layer and term pairs, 6,208 geometric intervals, 1,462 heavy-sign laws and 1,770 common restrictions. This uses rational arithmetic for the probabilities. The entropy, moment, conditioning and asymptotic comparisons are by hand.
