# Where original-path repeats fail in the quantum compiler

RANK · `i20-rank-pathquantum` · 20 December 2026 · start `ab4cfc30a` · [conditional quantum compiler](i20-rank-learnquantum.md) at `cc3c9c51a` · [independent check](i20-check-learnquantum.md) at `394710c32` · [classification and probe conditions](i20-synth-affinity.md) at `c624a457c`

## Decision

Polynomially many repeats on original trajectories **cannot supply the overlaps required by the existing compiler** under the approximate nonnegative-rank promise. This holds even for rank-one fits with vanishing sum of TV errors. The obstruction also applies to the normalized empirical Gram matrix in operator norm, and even to deciding whether the prescribed spectral step keeps one direction or two.

There is an important difference between estimating these overlaps and learning an accurate generator. For the general promise, [a bounded score on original paths](#whole-word-learning-with-exponential-search) gives a polynomial-sample selection rule with polynomial paid dimension. Its exhaustive search uses exponential bit work. For the specific lower-bound family even a width-one generator suffices. A different polynomial-time learner for the full logarithmic nonnegative-rank promise remains open.

An original trajectory is an independent full word from the unknown law. At any prefix of any original trajectory, the learner may sample a fresh suffix conditional on that prefix. It retains all original words and all repeats, may choose adaptively among their permitted addresses, and may revisit an address. A prefix appearing only inside a repeat gives no new address. A fresh unconditional word can always be treated as a new original. We count all originals and all repeated suffixes in the budget.

## Two laws with different affinities

Let $n$ tend to infinity through multiples of four. Use $`N=n+3`$ binary sites. Write $`\rho=1/n^2`$. The initial variables are mutually independent.

* $X$ is one fair bit.
* $G$ is a gate with $`\Pr(G=1)=\rho`$.
* $W$ is a uniform $n$-bit word.

The final bit $Y$ is fair if $`G=0`$. If $`G=1`$, it equals

```math
h(W)\ \mathbin{\oplus}\ sX
```

with probability $`9/10`$ and the opposite bit otherwise. Here $`s\in\{0,1\}`$ and $h$ is a fixed Boolean table on $n$ bits. Every word has positive probability. The law with $Y$ always fair is a product and works as a nonnegative rank-one fit at **every** full cut. Its TV error at each is $`2\rho/5`$, so the sum is $`2(n+2)\rho/5=o(1)`$. It is itself an explicit paid width-one approximation.

For laws $P,Q$ write $`J(P,Q)=\sum_w\sqrt{P(w)Q(w)}`$. The two Bernoulli laws with parameters $`1/10`$ and $`9/10`$ have affinity $`3/5`$. Hence, for **every** $h$, the relevant entries are as follows. Write $`p_u`$ for the suffix law at prefix $u$ and $`\delta_1`$ for a point mass at bit one.

| Pair | $`s=0`$ | $`s=1`$ |
|---|---|---|
| $`p_0,p_1`$ | $1$ | $`1-2\rho/5`$ |
| $`p_{01},p_{11}`$ | $1$ | $`3/5`$ |
| $`p_0,\delta_1\otimes p_{11}`$ | $`\sqrt\rho`$ | $`3\sqrt\rho/5`$ |

The first pair is always at ordinary, high-probability addresses. The second pair gives a constant gap. The third is an adjacent overlap used for a local transition. Unrestricted positive-prefix access can distinguish the two cases directly. For one fixed word $w$ query $`01w`$ and $`11w`$ and take the exclusive or of the replies. The error probability is $`2(9/10)(1/10)=9/50`$.

## Adaptive lower bound

With budget $B$ the TV of the two transcript laws after independently drawing a uniform random table $h$ under each hypothesis is at most

```math
\binom{B}{2}\big(1+(n+2)B\big)^2 2^{-n}.
\qquad (1)
```

To prove this, preassign $B$ independent original triples $`X,G,W`$. At each original and each nonempty proper cut, preassign $B$ independent conditional suffix tapes using the original prefix. Generate all variables up to and including $W$ before consulting $h$ or generating any $Y$. This is valid because the conditional distribution of unrevealed bits up through $W$ is independent of the terminal mechanism. At the last cut only a fresh terminal bit remains to generate. Use independent terminal coins on all tapes and originals. Even an adaptive learner is a function of these tapes and its own independent coins, using a fresh tape for each call at its chosen address.

Every tape for one original has the same $X$ and inherits the prescribed prefix of $W$ if that prefix is nonempty. Its complete word $W$ is marginally uniform. Words from distinct originals' tape collections are independent, so (1) bounds the probability of any repeated $W$ **across** collections by a union bound. No independence within a collection is needed.

Condition on all preassigned variables before the terminal bits. If there is no such collision, each value $w$ used with gate one occurs with just one value of $X$. For the second hypothesis flip the uniformly random table entry at that $w$ by this value of $X$. Leave all other entries alone. This is a conditional bijection of uniform tables and makes every terminal outcome agree under the shared coins. Thus it couples the full tapes, including all within-trajectory linkages and any repeated exposures to the same entry. This proves (1).

In particular any test with success at least $`2/3`$ for both bits and every fixed $h$ needs

```math
B=\Omega(2^{n/4}/\sqrt n).
```

Indeed the success requirement persists under the uniform priors on $h$, so transcript TV must be at least $`1/3`$. No assumption on running time was used. Estimating any one of the three affinities to less than half its displayed gap with that confidence would give such a test. The same argument holds if estimates are required only on iid addresses, as detailed next.

## The spectral calculation also fails

Take $m$ iid prefix addresses at the cut after $X$. With probability at least $`1-2\exp(-m/8)`$, the fraction $x$ of zero prefixes lies in $`[1/4,3/4]`$. Conditional on those addresses, the normalized Gram matrix of their true root suffix vectors is an all-ones matrix divided by $m$ when $`s=0`$. When $`s=1`$, its compression to the orthonormal indicators of the two address groups is

```math
\begin{pmatrix}
x & (1-2\rho/5)\sqrt{x(1-x)}\\[0pt]
(1-2\rho/5)\sqrt{x(1-x)} & 1-x
\end{pmatrix}
```

and the orthogonal complement is killed. Its trace is one and its determinant is at least $`3\rho/40`$. Thus its second eigenvalue is at least $`3\rho/40`$, whereas the other case has second eigenvalue zero. Operator error $`\rho/40`$ already suffices to distinguish on the balance event by the eigenvalue variational principle.

For fixed desired word TV tolerance $`0\lt\varepsilon\lt1`$ and alphabet size two, the [compiler's frame selection](i20-rank-learnquantum.md#selecting-the-implicit-frames) takes, with rank parameter one,

```math
e=\varepsilon^2/(36N),\quad
D=\lceil(8/e)^2\rceil,\quad
\tau=e/(4D),\quad
\eta=\tau e/256,\quad
\xi=\eta/2.
```

Here $`\eta`$ includes both estimation and rational spectral residuals. We have $`\eta\lt\tau=o(\rho)`$. Thus the guaranteed spectral procedure would keep precisely one direction for $`s=0`$ and two for $`s=1`$ on the balance and accuracy events. This is already a forbidden test. With fixed training failure probability $`1/10`$ the compiler's polynomial address count makes imbalance probability $`o(1)`$. At the next cut, the probability of missing at least one of the two active addresses is at most $`2\exp(-m\rho/2)=o(1)`$ with its sample size, so the other displayed overlaps also appear. The estimates cannot all succeed at the prescribed accuracy with polynomial original-path access.

This obstruction applies at the precision of a particular algorithm. The second direction here has small mass. Dropping it can be entirely appropriate for a whole-word objective.

## Two stages suffice for this test

The exponent in the access obstruction is attainable up to polynomial factors on these laws. Set $`K=2^{n/2}`$ and $`T=8\sqrt K`$. Draw $`8T/\rho`$ originals. Keep the first $T$ with $`X=0,G=1`$ and the first $T$ with $`X=1,G=1`$, failing if either count falls short. Each count has mean $`4T`$ and variance at most $`4T`$, so the failure probability is at most $`8/(9T)`$.

Find two kept originals from opposite groups whose first half of $W$ agrees. For two independent lists of $T$ uniform values among $K$ possibilities, the number of matching pairs has expectation $`T^2/K=64`$ and variance at most 64. Distinct pair indicators are pairwise independent, including those sharing one index, by conditioning on the shared value. Thus lack of a match costs at most $`1/64`$.

Using only the matching **original** prefixes through that half, draw $T$ fresh suffixes for each. Find a match of the second halves at the same failure cost. Choose matches by their indices and half-words alone, ignoring terminal bits. The two final labels then use exactly the same table entry, so their exclusive or has error $`9/50`$. Total failure is less than $`1/3`$ already for $`T\ge16`$. The cost is $`O(n^2 2^{n/4})`$ samples with no repeat extended. This test neither estimates the table nor needs to deploy a memory holding it.

## Whole-word learning with exponential search

The following separate guarantee applies to arbitrary finite laws $P$ of length $N$ with alphabet sizes at most $q$. It explains why the access lower bound cannot be inferred for learning an accurate generator with unbounded search. No quantum measurements are required in training.

### A check of any proposed generator

Suppose a finite class of candidates $Q$ is fixed independently of validation data. Given an original word $w$, estimate its own mass $p=P(w)$ by the product $a$ of empirical probabilities of the observed letters at the successive **original** prefixes. Use $K$ independent suffix repeats per prefix, counting just their next letters. Use fresh full words at the empty prefix. The same estimate applies to every candidate. With $`z=Q(w)`$ compute

```math
S(a,z)=
\begin{cases}
\min(1,z/a)&a\gt0,\\[0pt]
0&a=0 .
\end{cases}
```

For $`0\le s\le1`$ satisfying $`as=\min(a,z)`$, we have

```math
|ps-\min(p,z)|\le |p-a|.
\qquad (2)
```

Indeed the difference is $`(p-a)s+\min(a,z)-\min(p,z)`$, two terms of opposite weak signs each bounded in magnitude by $`|p-a|`$. This includes a missed letter.

For analysis only, put independent empirical next-letter rows at all positive prefixes. Their product defines a random probability law $`\widehat P`$ supported on the true support almost surely, independent of the original word. The entry on the observed path has the same conditional law as $a$. The expected absolute sum error of one empirical row is at most $`\sqrt{q/K}`$ by multinomial variance and Cauchy–Schwarz. Replacing one depth at a time, with true rows earlier and empirical rows later, gives $`\mathbb E\|\widehat P-P\|_1\le N\sqrt{q/K}`$, since each later conditional continuation has total mass one. This is the path calculation of [the conditional compiler](i20-rank-learnquantum.md#overlap-estimation-without-null-queries), now applied only along original words. Summing (2) in this coupling yields

```math
\left|\mathbb E S(a,Q(w))-(1-\mathrm{TV}(P,Q))\right|
\le N\sqrt{q/K}.
```

For $`0\lt\gamma,\beta\lt1`$ and at most $`2^{L+1}`$ candidates take

```math
K=\lceil16N^2q/\gamma^2\rceil,\qquad
m=\lceil 8((L+1)\ln2+\ln(2/\beta))/\gamma^2\rceil .
```

Use $m$ independent validation records with their repeats. Hoeffding's inequality at radius $`\gamma/4`$ and a union bound imply that with probability at least $`1-\beta`$ every empirical mean estimates one minus the corresponding TV within $`\gamma/2`$. The best scoring candidate thus costs at most $`\gamma`$ more TV than the best in the class. In particular the **same data** can verify a candidate proposed after the observations, as long as the fixed class includes all possible proposals.

### Searching the full rational class

The [paid compiler](i20-rank-learnquantum.md#building-genuine-rational-instruments) with unrestricted positive-prefix samples gives an existence bound on rational description length. If the hidden full-cut fits have nonnegative ranks at most $`r=O(\log N)`$ and TV errors $`\alpha_t`$, run its size analysis with tolerance $`\varepsilon/2`$ and constant failure probability. At least one output has TV at most $`2\sqrt{2\sum_t\alpha_t}+\varepsilon/2`$. Its dimension $D$ and bit length $L$ are polynomial in $`N,q,2^r,1/\varepsilon`$ and input lengths. A computable bound on $L$ also follows by bounding the running time of the rational operations there. Equivalently enumerate all answer tapes up to the stated sample bound, allowing arbitrary words as answers and discarding any invalid outputs. The prescribed precision, rotations and finite loops give the same polynomial length bound on each tape.

Enumerate all explicit real rational Kraus lists up to that bit bound and dimension, starting from a fixed pure basis state. Check the sum of transposed block products equals identity at every site, discarding invalid lists. The paid compiler uses this initial state and such lists, with padding if needed. Compute each candidate word probability by successive matrix updates and a final trace. Per candidate the bit work is polynomial. Clearing denominators at each site gives a common denominator with bit length at most the sum of the input denominator lengths, squared for the two Kraus factors. These denominator bit lengths add along a word. Numerator lengths are polynomial as all branch states are positive of trace at most one, and the sums of rational matrix products have polynomially many terms per update. The path estimate has $`O(N\log(2K))`$ bits, and averaging scores by rational addition also has polynomial bit cost. Upper bounds on logarithms from integer bit lengths suffice for the sample ceilings.

Choose $`\gamma=\varepsilon/2`$. With probability at least $`1-\beta`$ the selected generator satisfies

```math
\mathrm{TV}(P,Q)\le 2\sqrt{2\sum_t\alpha_t}+\varepsilon .
```

The training sample budget is $`m(1+NK)`$ whole-word or suffix draws. Deployment uses only the prescribed position-dependent instruments on dimension $D$, with no observed history access, external seed, training tape or persistent label outside the dimension. The search has exponential running time, even though both the samples and the check of each explicit candidate have polynomial cost.

## Comparison and open step

* [Liu and Moitra, v1, Definition 1.2 and Theorem 1.3](https://arxiv.org/pdf/2411.07536v1#page=3) allow queries at chosen prefixes and assume exact ordinary rank. They give polynomial work for an efficiently samplable approximation. Neither the access restriction here nor the paid quantum dimension is part of that theorem.
* [Original-path grouping](i20-rank-access.md) at `3841451fb` already allows hidden approximate ordinary fits and polynomial repeats at **fixed** ordinary rank. Its label count grows too fast at logarithmic rank. It handles our lower-bound family without estimating its affinities. The [linked-window obstruction](i20-rank-linked.md) at `e26c37605` restricts the prefix information available to a list designer. Here every observed bit can be retained and all original depths queried, with a lower bound on an estimation task.
* [SYNTH](i20-synth-affinity.md) at `c624a457c` gives two ways to supply affinities, via near-optimal classifiers or well-conditioned predictive features. In the active pair here the Bayes risk at equal costs is one in the shared-label case and $`1/5`$ in the flipped case, in the convention of summing the two errors. The obstruction also excludes uniform learning of comparably good tests for that pair, since independent validation at the same two original addresses would distinguish the cases. The additional feature premises are substantive.

The unresolved step is **polynomial bit work** for selecting an accurate generator without requesting such fine overlap information on the unmodified law. A search that can ignore low-mass conditional directions or a way of finding high-scoring rational instruments directly would reopen it. This lower bound does not establish computational hardness of either search.

## Checks

The probability coupling and sample and bit bounds are handwritten. [Lean](i20-rank-pathquantum.lean) verifies `PathQuantum.score` for (2) and `second` for the spectral gap with `propext`, `Classical.choice` and `Quot.sound`.

[Python](i20-rank-pathquantum.py) enumerates the complete two-bit table prior for two active originals with opposite first bits and one repeat each after the first index digit. The transcript TV is $`7/25`$ against collision probability $`7/16`$, with equality of transcript weights outside collisions. The script also checks 729 scalar score cases, a Bernoulli example with positive probability of zero estimated mass, and 500 two-stage simulations at $`n=20`$ with 404 correct decisions. The simulations check the stage distributions using binomial counts of eligible originals. They do not exercise exhaustive rational generator search.

```sh
python3.13 -B metrics/information-dec20/i20-rank-pathquantum.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-rank-pathquantum.lean)
```
