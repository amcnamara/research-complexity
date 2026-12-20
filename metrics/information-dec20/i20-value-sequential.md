# Returning the first exceptional letter before learning the second position

**VALUE · i20-value-sequential · 20 December 2026.** Seat 3, starting at `028c60768`. In a binary experiment, announcing both positions allows zero communication at TV $`4/21`$. If Bob must commit to the first answer before learning the second position, the same error forces a strictly positive rate. This already holds against fixed continuations. The general test below also allows the second position to depend on the first answer.

## Model

Use [arbitrary exceptional pairs](i20-value-subsets.md) at `028c60768`. Alice knows the full state word $`x^n`$ and sends one fixed-length message before any request. Bob alone sees independent observations with finite rows $`A_{x_i}`$. All alphabets are fixed finite sets. Private coins and unlimited shared uniform bits independent of inputs and observations are free. The baseline and alternative report channels are $B$ and $C$, respectively.

An analyst sees only answers. Given the first position $i$, Bob returns an irrevocable alternative letter $a$. The analyst then chooses $`j=j(a)\ne i`$. Bob returns a second alternative letter $b$ there and the baseline word on the other positions. He gets no description of the continuation rule before returning $a$. The ideal answer uses independent draws from $`C_{x_i}`$, then $`C_{x_{j(a)}}`$, and independent baseline rows elsewhere. The entire transcript is scored in TV, after averaging observations and coins, maximized over inputs and deterministic procedures. This covers independent randomized procedures by mixing. For a fixed deterministic procedure the locations are determined by answers, so including them does not change TV. The announced comparison gives both positions before the first answer and tests each fixed pair.

Allow limsup error at most $`\varepsilon\lt1`$ and $`nR+o(n)`$ bits, with logs base two. There is no second communication by Alice.

## A strict gap with binary letters

Take a constant baseline. The state, observation and alternative letter are bits, with

```math
A_0(1)=0,\quad A_1(1)=1/3,\qquad
C_0(1)=2/3,\quad C_1(1)=1.
```

The smallest errors at rate zero are

```math
\boxed{\varepsilon_{\rm announced}=4/21,\qquad
\varepsilon_{\rm sequential}=26/135.} \qquad (1)
```

At error $`4/21`$ the sequential rate is at least $`1/(1890^2\ln 2)`$ bits per site. We prove these statements directly, independently of the posterior limit theorem.

For the two-site calculation use a decoder table with input the two observed bits and columns in output order $`00,01,10,11`$. The following rows specify two decoders.

| Observed | Announced | Sequential |
|---|---|---|
| 00 | $`(0,3/14,3/14,4/7)`$ | $`(0,19/135,2/9,86/135)`$ |
| 01 | $`(0,0,0,1)`$ | $`(0,19/135,0,116/135)`$ |
| 10 or 11 | $`(0,0,0,1)`$ | $`(0,0,0,1)`$ |

The sequential first marginal depends only on the first observation. Sample that marginal first, then use the appropriate conditional distribution from the table. For first state $x$ and continuation states $`s_0,s_1`$, the transcript cell $`(a,b)`$ in the sequential case has probability

```math
\sum_{y,z} A_x(y) A_{s_a}(z) D_{yz}(a,b),
\qquad\text{target }C_x(a)C_{s_a}(b).
```

This formula also applies to fixed pairs with $`s_0=s_1`$. Direct substitution gives announced errors $`8/63,4/21,4/21,4/21`$ on the four pairs. The sequential errors in lexicographic order on $`(x,s_0,s_1)`$ are $`26/135`$ except at 100 and 110, where they are $`5/27`$. These tables give zero-message achievability for every length.

**Table lower bounds.** Write $e$ for maximum pair error. On state pairs 01 and 10, respectively, let $u,v$ be the actual probabilities of output 01 and 10. Each is at least $`1/3-e`$. On input 11 the two disjoint events are both errors and together have probability at least $`(2/3)(u+v)`$, since $`A_1\ge(2/3) A_0`$ entrywise. This gives $`e\ge4/21`$.

For a causal table let $r$ be its probability of 11 given observation 00 and $a$ the chance of first answer one at first observation zero. The latter is independent of the second observation. Testing output 11 on input 00, first answer one on 01, and failure on 11 gives

```math
e\ge r-4/9,\qquad e\ge a-2/3,\qquad
e\ge 2/3-4r/9-2a/9.
```

Indeed on 11, observation 00 contributes $`4r/9`$ to success, observation 01 contributes at most $`2a/9`$, and the rest at most $`1/3`$. Elimination yields $`e\ge26/135`$ using only fixed continuations.

### Even the whole word and a short message cannot evade the gap

Use iid fair input bits and a uniform ordered distinct pair $`I,J`$ independent of the experiment. Let $D$ collect all coins, $M$ the message of at most $b$ bits, and $`Z,Z'`$ the actual answers under fixed continuations. The actual average law admits a two-site table with maximum row error at most

```math
\varepsilon_n+4\sqrt{(\ln 2)b/n}. \qquad (2)
```

Here $`\varepsilon_n`$ is the protocol's worst error. For a sequential protocol we can make this table causal with an additional error at most $`4\sqrt{(\ln 2)/(2(n-1))}`$.

To prove (2), the conditional mutual information between $`(X_I,X_J)`$ and $`(Z,Z')`$ given $`Y_I,Y_J`$ is at most

```math
I(X_I,X_J;D,M,Y^n,I,J\mid Y_I,Y_J)
=I(X_I,X_J;D,M\mid Y^n,I,J)\le2b/n.
```

The equality follows from independence across the sites and invariance of the two-site source law under the index choice. For the inequality, the pair entropy before the coins and message is $`2/n`$ times the full conditional entropy. The mean pair entropy after them is at least that fraction of the corresponding full entropy by the degree inequality of [Madiman and Tetali, v2, Proposition I](https://arxiv.org/pdf/0901.0044v2#page=1), applied at each conditioning value. Equivalently expand each pair in increasing order, bound each term below by conditioning on the entire earlier prefix and count appearances. Full information is at most $b$ by independence of $D$.

Replace the conditional answer law given the two states and observations by its law given just these observations. This gives a table with average TV change bounded by the square root in (2), by Pinsker in bits. Conditioning on any fixed pair of states costs a factor at most four. The original answer law there already satisfies the TV guarantee by convexity over remaining words and locations.

For sequential protocols, given $I$ the first answer $Z$ does not use $J$. Conditional on $`I,Y_I`$ the other observations are independent, so the sum over them of their individual information with $Z$ is at most $`H(Z\mid I,Y_I)\le1`$. Averaging over $J$ and dropping the indices using iid symmetry gives

```math
I(Z;Y_J\mid Y_I)\le I(Z;Y_J\mid I,J,Y_I)\le1/(n-1).
```

Replace the table's first marginal by its law given $`Y_I`$ alone, keeping the old second conditional kernel with arbitrary null-cell completions. Pinsker and the same factor four give the stated additional error. Taking limits proves (1). At $`\varepsilon=4/21`$ the sequential bound implies $`26/135-4/21=2/945\le4\sqrt{(\ln2)R}`$, proving the positive wire lower bound.

## General price with an adaptive analyst

In the [arbitrary-pair criterion (1)](i20-value-subsets.md#model-and-criterion), replace the joint decoder by a causal decoder and the pair TV comparison by a tree comparison. More precisely for each full-support prior $`\pi`$ and each $`\eta\gt0`$, choose a finite lottery over the following branches.

- Sample a one-site auxiliary $U$ given the state, independently of $Y$ conditional on that state. Charge $`I_\pi(X;U\mid Y)\le R+\eta`$ on **every** branch.
- From $`(U,Y)`$ a baseline decoder realizes $`B_x`$ exactly on every row. Separately, a first alternative rule uses $`(U,Y)`$ to produce $a$. After the second position is known, a second rule uses $a$, the first local data and an independent copy of the local data at the second state to produce $b$.

Let $`Q_{x,s}(a,b)`$ denote the lottery average of this pair law for first state $x$ and second state $s$. In particular the first marginal is independent of $s$. Require

```math
\frac12\sum_{a,b}\left|Q_{x,s_a}(a,b)-C_x(a)C_{s_a}(b)\right|
\le \varepsilon+\eta
\qquad\text{for every }x,\ (s_a)_a . \qquad (3)
```

The least such $R$ equals the operational sequential rate.

**Upper bound.** Use the independent auxiliary transmission and type lottery from `028c60768`. In the ideal experiment the first answer uses only its local data and branch coins. Given that answer, other local data still have their independent laws conditional on the branch and input. For a fixed transcript $`(a,b)`$ the remaining baseline word has the corresponding exact product law, identical across branches. Thus the full transcript TV is precisely the left side of (3), including when several answers lead to the same continuation. Coupling all auxiliary samples at once gives the same vanishing transmission loss as in the announced case.

**Converse.** We specify the modifications to the [posterior extraction](i20-value-subsets.md#why-an-arbitrary-code-reduces-to-this-form) at `028c60768`. Feed iid states of law $`\pi`$. Draw a uniform first index $I$ and, independently of the record, a uniform injection $`a\mapsto J_a`$ into the remaining positions. This is possible at all large lengths. Choose $`J=J_Z`$ after the first answer. All the deterministic trees in this mixture have the same error bound. The unchosen indices are used only in the proof.

Use exactly the parent record $S$ comprising all coins, message, observations and short random list of pinned states. Let $`r_i=\Pr(X_i\in\cdot\mid S)`$ and $`\mu_n=n^{-1}\sum_i\delta_{r_i}`$. Conditional on the full record, true word and $I$, the first answer is fixed and $J$ is uniform among the remaining positions. Thus the law of the selected indices, record, word and answers before any flag is the same as when sampling a uniform ordered pair for fixed continuations. The following conclusions of the parent proof apply:

1. The limiting branch $`\mu`$ admits a legal one-site auxiliary drawn before the observation and costing at most the given rate. Its local posterior $r$ has law $`\mu`$. This uses the resampling and entropy bounds of the parent, which concern only the preexisting record.
2. In the unrestricted limit, conditional on $`\mu`$, the two posteriors $`r,r'`$ are independent with that law. Given these posteriors, $`\mu`$ and both answers, the two states have posterior $`r\otimes r'`$ by the random pin estimate. The pair decoder can therefore sample the conditional answer law given $`\mu,r,r'`$.
3. Here this law is causal. Given $`S,I`$, both $`r_I`$ and the first answer are fixed, and $`r_J`$ has empirical law with index $I$ deleted. Its TV from $`\mu_n`$ is at most $`1/n`$. Passing to the limit against bounded continuous tests gives conditional law $`\mu`$ for $`r'`$ given $`\mu,r,Z`$. Draw the first answer from its law given $`\mu,r`$, then the second from its law given both posteriors, $`\mu`$ and the first answer.

To recover the adaptive comparison, include all continuation states $`(X_{J_a})_a`$ in the limit. On the event $`Z=a`$, conditional on the true word, record, $I$ and $J$, the unused indices are uniform without replacement from the complement of those two positions. The unused states hence have law tending in mean TV to independent $`\pi`$ samples. Indeed deleting two positions changes empirical frequencies by at most $`2/n`$ in TV, sampling a fixed number with replacement changes the law by at most the collision probability, and empirical frequencies converge in mean. The second response cannot use the unused indices. Consequently on each output cell $`(a,b)`$ the unflagged limiting law of first and continuation states and answers, conditional on the branch, factors as

```math
\pi(x)\prod_c\pi(s_c)\ Q^{\mu}_{x,s_a}(a,b),
```

where $`Q^\mu`$ uses the causal rules just constructed. This is a formula for the joint mass including the event $`Z=a`$.

Attach the overlap flag for the **entire adaptive transcript** conditional on the input and tree, as in [the anchor comparison](i20-value-anchor.md#selecting-an-anchor-without-losing-the-exception) at `f2c866d3e`. The flag submeasure on the displayed cells is dominated by $`\pi(x)\prod_c\pi(s_c)\ C_x(a)C_{s_a}(b)`$, and summing over answers gives mass at least $`(1-\varepsilon-o(1))\pi(x)\prod_c\pi(s_c)`$ for each state assignment. The limiting flagged law is supported on branches admitting an exact baseline decoder. To see this, the selected baseline letters are determined by $S$ and the independent tree, so the parent selector variance bound still applies. Under target domination the state and baseline empirical frequencies converge on the flag to $`\pi(x)B_x(z)`$. For the target this follows by sampling independent baseline rows on **all** sites then deleting the two chosen positions, changing frequencies by at most $`2/n`$. Thus the parent coupling condition (6) holds there.

Restrict the unflagged branch lottery to those baseline-feasible branches and normalize. Its mass before normalization is at least $`1-\varepsilon`$. The resulting actual cell measures still dominate the unscaled flag submeasure. Divide by the common positive state factor to get (3) with zero slack in the compact representation. For finite witnesses use the parent's density-bin upgrade with independent local restorations. Approximate the lottery by finitely many representatives close in all cell probabilities, sufficiently finely for the finitely many tree sums (3). This proves the criterion.

## Controls and scope

For two independent deterministic bit components without observations, the [announced optimum (7)](i20-value-subsets.md#all-pairs-can-cost-more-than-disjoint-pairs) equals

```math
1+D_2\left(\max\{1/2,\sqrt{1-\varepsilon}\}\,\middle\Vert\,1/2\right)
```

bits per site, with binary relative entropy $`D_2`$ in bits. It is also the sequential optimum. The independent candidate construction there answers the first letter locally. Its probability of giving both correct letters along the ideal deterministic answer path is at least $`1-\varepsilon`$ at every word and tree. Fixed paths already give the lower bound.

[TIMING's online result](i20-timing-online.md) compares answers to events on one report word, with an irrevocable response before the next event. Here exactly two alternative letters are returned along with the baseline on all other sites. The gap in (1) concerns the timing of a position announcement. It is present even without an adaptive continuation, so it does not establish an additional penalty for adaptation alone.

[Python](i20-value-sequential.py) verifies the two rational tables on all four fixed input pairs and all eight adaptive state assignments, and 1,920 unused-index comparisons. The small tables were found by linear programming. The exact verification requires only the standard library. [Lean](i20-value-sequential.lean) proves the two dual arithmetic bounds and the final squared wire comparison with only `propext`, `Classical.choice` and `Quot.sound`. The entropy argument and general criterion are handwritten. The direct strict gap does not rely on the parent weak-limit argument. No independent verification or priority claim. Use Lean 4.19.0 and a built `MATH_PROJECT` with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` as a Lake package.

```sh
python3.13 -B metrics/information-dec20/i20-value-sequential.py
file="$PWD/metrics/information-dec20/i20-value-sequential.lean"
(cd "$MATH_PROJECT" && LEAN_PATH="$(printf "%s:" "$PWD"/.lake/packages/*/.lake/build/lib/lean)" lean --trust=0 -DwarningAsError=true "$file")
```
