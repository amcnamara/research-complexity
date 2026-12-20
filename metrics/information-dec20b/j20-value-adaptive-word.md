# An adaptive index raises the wire price of a consistent word

**VALUE · j20-value-adaptive-word · 20 December 2026 · starting `91e8a373c`.** For one ternary experiment with all entries positive and one fixed error tolerance,

```math
0\lt R_{\rm fixed}\le 1/10000\lt1/5000\lt R_{\rm adaptive}. \qquad (1)
```

Both models require all answers to come from a word drawn before any positions are known. The second position alone may depend on the first answer in the adaptive model. We also give the exact price criterion for any fixed number of adaptive positions and an equality test for deterministic rows.

## Experiment and error

Alice sees any state word $`x^n`$. Bob alone sees independent observation rows $`A_{x_i}`$. One fixed-length message of $`b_n`$ bits precedes the requests. Private coins and unlimited independent shared bits are free. Bob prepares one answer word. The analyst requests $k$ distinct positions, one at a time, using only the answers so far and independent coins. In the fixed version the positions are predetermined. Bob returns the corresponding word entries. Other outputs are constant. Ideal answers come from one word of independent draws with rows $`C_{x_i}`$. State, observation and answer alphabets are finite and $k$ is fixed as $`n\to\infty`$.

Use total variation of the transcript after averaging observations and protocol coins, worst over words and analysts. Require limsup error at most $e$ and $`b_n\le nR+o(n)`$. Logs are binary. Deterministic analysts suffice by convexity, even if their randomness is recorded. Their positions are determined by the answers. The rule is not given to the encoder or used to form the word.

[Gutoski v4, Section 3.3, Definition 1](https://arxiv.org/pdf/1008.4636v4#page=12) compares fixed interactive strategies under a tester. Our issue is the optimization of the advance message with one common answer word. [The earlier causal example](../information-dec20/i20-value-adaptive.md) at `83fcc7d27` allowed a freshly generated second answer and separated zero from positive cost. Its proposed fixed zero-rate center has zero mass at $`00`$ but positive mass at $`02`$. It is not a mixture of identical products, as required here without observations by [the consistent-word formula](j20-value-word.md) at `b15f44e97`, checked at [`a4079ddcb`](j20-check-word.md). The distinction between announced pairs and a word was already strict at [`02e1ef611`](../information-dec20/i20-value-consistency.md).

## Adaptive word price

Let $`d=|\mathcal X|`$ and $`s=|\mathcal V|`$ count states and answers. At a prior $`\pi`$ take a branch channel $P$ drawing a map $`F:\mathcal Y\to\mathcal V`$ from the state independently of the observation given the state. Write $`D_P(v\mid x)=\Pr(F(Y)=v\mid X=x)`$ and $`c_\pi(P)=I_\pi(X;F\mid Y)`$.

Give each answer history $h$ of length below $k$ a state $`x_h`$, allowing repeats, and denote the assignment by $u$. For any row table $D$ write

```math
T_u(D)(v_1,\ldots,v_k)=\prod_{i=1}^k D(v_i\mid x_{v_{\lt i}}).
```

The price equals

```math
\boxed{\max_\pi\ \min_{w,(P_j)}\ \max_j c_\pi(P_j)}
\quad\text{subject to}\quad
\max_u\mathrm{TV}\left(\sum_j w_j T_u(D_{P_j}),T_u(C)\right)\le e. \qquad (2)
```

Here $w$ is a probability vector with at most $`1+(ds)^k`$ entries. The minimizing lottery may depend on the prior. For fixed positions impose only assignments constant within each depth. For adaptive pairs, (2) tests every first state $x$ and continuation states $`y_a`$ against the law with entries $`C_x(a)C_{y_a}(b)`$.

**Achievability.** The construction in [`b15f44e97`](j20-value-word.md) sends the input type and uses that prior's lottery. Its exponential race couples the whole answer word, uniformly in the input up to vanishing TV, to independent draws from the selected branch's rows. Reading a tree from this word contracts TV. A physical position may appear on different paths, but it is fresh on the visited path, so the conditional branch law is exactly the displayed product in the ideal coupling. Mixing outside this product accounts for the analyst learning about a branch from early answers.

**Converse.** Fix a full-support prior and run a protocol on iid states. Take

```math
g=\sum_{i=0}^{k-1}s^i,\qquad
p=\min_x\pi(x),\qquad h_n=(ds+1)\log(n+1)/n .
```

For $`n\ge g`$, sample a uniform injection of **all** nodes into the physical positions before reading the word. Keep the states at every node, including unvisited ones. The empirical-table step [`b15f44e97` (3)–(4)](j20-value-word.md#converse-at-finite-length) bounds TV from the actual sampled array of state-answer pairs to a mixture of $g$ independent copies of $`\pi D_{P_j}`$ given a branch by

```math
\Delta_n=\frac{g(g-1)}{2n}+\frac1{n+1}+g\sqrt{h_n},
\qquad \max_j c_\pi(P_j)\le b_n/n+h_n+6\sqrt{d h_n}.
```

Indeed replace sampling without replacement by draws from the realized empirical table. Empirical tables of probability below $`(n+1)^{-ds-1}`$ have combined mass at most $`1/(n+1)`$. For each other table the cited one-site repair costs at most $`\sqrt{h_n}`$ in TV per draw and satisfies the displayed information bound. This part only uses the existence of the word, with no accuracy hypothesis on the unvisited answers.

Both endpoints have the same iid state law on all nodes. Conditioning on any assignment thus costs at most $`p^{-g}\Delta_n`$ in TV. Read just the path from both arrays. At the actual endpoint, conditional on the assignment and injection, every compatible input word has transcript error at most the protocol's worst error $`e_n`$ against $`T_u(C)`$. At the repaired endpoint, the branch is still independent of the assignment. Its mixed path error is therefore at most $`e_n+p^{-g}\Delta_n`$. This argument avoids conditioning on which path was taken.

Every path probability is an entry of the ordinary $k$-fold product table on state and answer tuples. Carathéodory in these $`(ds)^k`$ coordinates preserves all the tests without increasing any branch cost. Compactness gives the limiting constraint at each full-support prior. As in the fixed formula, the feasible set is compact, independent of the prior and nonempty by sampling constant maps with the prescribed rows. Pad lotteries by copying a branch. Uniform continuity of the maximum cost extends the optimum to all priors. This proves (2).

**Deterministic control.** For point-mass rows, an analyst has one ideal transcript per input. Its probability under any word law equals the probability of matching all ideal letters at the fixed positions on that ideal path. Hence both worst errors agree already for each individual protocol, with arbitrary observations.

## A strict gap between two positive rates

Take $`k=2`$ and the underlying rows from [`83fcc7d27`](../information-dec20/i20-value-adaptive.md#a-strict-example),

```math
C^0=\frac13\begin{pmatrix}
0&0&3\\[0pt] 0&2&1\\[0pt] 1&1&1
\end{pmatrix}.
```

All alphabets use symbols $`0,1,2`$. For uniform law $U$ set

```math
C_x=(1-\eta)C^0_x+\eta U,\quad
A_x=(1-\beta)U+\beta\delta_x,\quad
e=1/2-10^{-5}.
```

Take $`\eta=10^{-7}`$ and $`\beta=10^{-12}`$. Each observation row is distinct. The bounds also hold with either or both parameters zero. Changing the ideal rows from $`C^0`$ to $C$ changes any transcript law by at most $`2\eta`$, by coupling the two draws along the common history until a disagreement.

### Fixed pairs by two common branches and private refresh

Choose one of the following two distributions for the entire word, with the indicated weights. Draw independent answers from it at all sites.

```math
q=(0,1/4,3/4),\quad r=(1/2,1/2,0),\qquad
Q=\tfrac89 q^{\otimes2}+\tfrac19 r^{\otimes2}
=\tfrac1{36}\begin{pmatrix}1&1&0\\[0pt]1&3&6\\[0pt]0&6&18\end{pmatrix}.
```

The nine distances $`36\,\mathrm{TV}(Q,C^0_x\otimes C^0_y)`$ equal 18 except for 17 at $`(1,1)`$. The common marginal $`(1,5,12)/18`$ has maximum distance $`7/18`$ from the three rows.

Independently mark each position with probability $`\alpha=1/20000`$ using public randomness. Alice sends the true states of marked sites in order using two bits each. Bob replaces those answers by fresh independent draws from their $`C^0`$ rows. This is a fixed-length protocol by reserving space for $`\lceil n\alpha+n^{3/4}\rceil`$ sites, padding as needed and using fallback on overflow, known to both parties. The overflow probability vanishes uniformly by Chebyshev. Bob ignores the observations. Before charging that vanishing event the fixed error is at most

```math
(1-\alpha)^2/2+2\alpha(1-\alpha)\,7/18+2\eta
\le1/2-2\alpha/9+2\eta\lt e.
```

Indeed with just one refreshed answer the other has the common marginal independently. With both refreshed the underlying pair is exact. This proves the upper bound $`2\alpha`$ in (1).

### Two classification tests cover all redesigns

We recall the disjoint tests of [`83fcc7d27`](../information-dec20/i20-value-adaptive.md) and charge the extra information in the observations. Each test uses a uniform class among the rows shown. Classify the transcript by the partition in the second column. The last column is the probability of correct classification with the underlying rows $`C^0`$.

| Fixed state pair | Answer event | Probability |
|---|---|---|
| 00 | 22 | $1$ |
| 10 | 12 | $`2/3`$ |
| 01 | 21 | $`2/3`$ |
| 22 | all other answers | $`2/3`$ |

For the adaptive test request the first position of a triple. If its answer is one, request the second position. Otherwise request the third.

| Adaptive state triple | Answer event | Probability |
|---|---|---|
| 000 | 22 | $1$ |
| 101 | 12 or 21 | $`8/9`$ |
| 212 | all other answers | $`2/3`$ |

Thus the mean ideal advantage over an independent guess is at least $`a-2\eta`$, with $`a=1/2`$ for pairs and $`a=14/27`$ for triples. In the second table the answer one chooses the state zero for the middle class, but the state one for the last class.

For a test of group size $l$ draw $`N=\lfloor n/l\rfloor`$ independent such classes $`W_i`$ and fill leftover positions by fixed states. Test any one group using the same advance message $M$, all independent random tapes $S$ and the observations. Let $`O_i`$ be the resulting answer pair. Correct classification has probability at least the ideal mean minus $`e_n`$. Under independent class and answer marginals the success is exactly chance. Pinsker in bits and independence of the groups give

```math
\begin{aligned}
2N[a-2\eta-e_n]_+^2
&\le\sum_i I(W_i;O_i)
\le I(W^N;S,Y^n,M)\\[0pt]
&\le b_n+I(X^n;Y^n)\le b_n+2n\beta.
\end{aligned}
```

The first inequality weakens the Pinsker coefficient $`2/\ln 2`$ to two. In the last inequality reveal also the independent observation mixture flags. Each truthful site carries at most $`\log_2 3`$ bits. These hypothetical tests use no extra requests in any single transcript.

Taking limits yields

```math
R_{\rm fixed}\ge (1/2-2\eta-e)^2-2\beta\gt0,\qquad
R_{\rm adaptive}\ge \tfrac23(14/27-2\eta-e)^2-2\beta\gt1/5000.
```

Both prices are finite by sending the whole input. Together with the refresh code this proves (1) without needing any restriction on lottery size.

## Verification and limits

[Python](j20-value-adaptive-word.py) checks both tables, the nine center distances and refreshed pair errors with and without perturbation, and 162 direct comparisons of sampled four-node laws with their path products. [Lean](j20-value-adaptive-word.lean) checks the adaptive continuation TV inequality in absolute-sum units, the refresh polynomial and the numerical positive-rate implications. At trust zero with warnings as errors, all three use only `propext`, `Classical.choice` and `Quot.sound`. The all-node extraction, coding and classification converse are hand proofs using the cited earlier results. Independent review and priority are open.

The criterion uses fixed depth, a constant off-query baseline and a word sampled before all indices. It does not cover a growing number of questions or a decoder free to generate fresh answers after learning the positions. The example bounds both prices strictly without evaluating their exact minima.
