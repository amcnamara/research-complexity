# Only the fractional part needs sampling

**Transfer for RANDOM.** In the [one-NOT triple problem](pair.md), let $p_i$ be the law of whole circuits, of mean size $u$ and success at least $`2/3+\epsilon`$ on every input. The support and maximum size are arbitrary. For any integer $`J\ge1`$ put

```math
R_J=J-\sum_i\lfloor Jp_i\rfloor .
```

For $n=3m$ raw bits, a sufficient test for a positive redesign of $h$ is

```math
2(n+1) R_J\le (J\epsilon)^2
\quad\Longrightarrow\quad
M\le 8Ju+O(J\log^2(2J)). \qquad (3)
```

One may replace $u$ on the right by the expected gate cost per draw of any new law meeting the premises, with $R_J$ recomputed. Preprocessing, support selection and advice about the probabilities are nonuniform. Every circuit gate is paid. The statement also holds for an input-independent **positive** law computing $h$ at $`1/2+\delta`$, with $`(n,\epsilon)=(m,\delta)`$ and a leading $4Ju$.

**Published overlap.** [RANDOM (4)–(6)](https://github.com/amcnamara/research-complexity/blob/1d70a8b0726d656fdde2cd303d8e933ce5cfbc5b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-slack/rounding.md#rounding-the-multiplicities) appeared while this draft was interrupted. Count the polynomial-support and small-tail conclusions once, with RANDOM. Their independent rounding uses the variance of the multiplicities and a possibly varying total count. The residual proof below fixes the total count, gives the same exponents in the stated calibration and avoids a separate lower threshold on $`J\epsilon`$. The two statistics play different roles. A further deterministic bound below combines with their variance test.

## Proof

The usual uniform-strategy estimate [Lipton and Young, Theorem 2](https://arxiv.org/pdf/cs/0205035#page=3) samples all positions. Use [Douc and Cappé, equation (7)](https://arxiv.org/pdf/cs/0507025v1#page=4) instead. Keep $`\lfloor Jp_i\rfloor`$ copies of each circuit deterministically. Fill the $`R_J`$ remaining positions independently with probabilities $`(Jp_i-\lfloor Jp_i\rfloor)/R_J`$, omitting this step if $`R_J=0`$. All positions are fixed together before seeing any input. Each multiplicity has mean $`Jp_i`$. The procedure works also for countable support since the fixed part has at most $J$ positions.

The expected total cost is $Ju$. For any given word, expected correct count is at least $`J(2/3+\epsilon)`$. Only the residual count varies. If $`R_J\gt0`$, [Hoeffding's inequality](https://doi.org/10.1080/01621459.1963.10500830) bounds the chance of losing strictness anywhere by

```math
2^n\exp(-2(J\epsilon)^2/R_J)\le 2^n\exp(-4(n+1))\lt 1/4 .
```

If $`R_J=0`$ strictness already holds. By Markov fix one list also of total size at most $4Ju$, immediate if $u=0$. All original NOT caps hold per position.

Now use [RANDOM (1)–(2)](https://github.com/amcnamara/research-complexity/blob/f44425c942e7430204e523885aee20354b2731c2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-strict-success/three.md#extracting-one-positive-law) on this one list. Starting from zero, if a losing choice in the fresh block increases the number of high guards by more than $J/3$, fix it. Three increases are impossible. At the stopping slice let $\ell$ be that count before varying the block. The sum of the two positive cuts per position equals guard count plus output count. On winners this exceeds $`\ell+2J/3`$. On losers it is strictly smaller. Each cut costs at most its draw size even after allowing all wires to be shared originally. Copying twice costs at most $8Ju$. A [binary sorting network](https://doi.org/10.1145/1468075.1468121) on $2J$ bits finishes the comparison. This proves (3). In the positive version simply take strict majority, using one copy per position. The entire resulting circuit is positive on the original $m$ bits.

## Dependence on support and tails

If **any** $t$ atoms leave mass at most $\eta$ outside them, then $`R_J\le t+J\eta`$. Set $a=n+1$. It suffices to take the smaller of

```math
\left\lceil\frac{2a}{\epsilon^2}\right\rceil,\qquad
\left\lceil\frac{2\sqrt{at}}{\epsilon}+
                    \frac{4a\eta}{\epsilon^2}\right\rceil .\qquad (4)
```

For the first use $`R_J\le J`$. For the second, each of $4at$ and $`4aJ\eta`$ is at most $`(J\epsilon)^2`$. This interpolates between a square-root dependence on support and an inverse-square dependence on excess. For example $`t\le m^b`$ and $`\eta\le m^b\epsilon`$ at a fixed $b$ suffice for the linear price despite unbounded support. In absorbing logarithms use the following split. If $`\epsilon\le2^{-m}`$, then $`\epsilon M\le m`$ by the minterm circuit. Otherwise $`\log(2J)=O(m+1)`$ at (4).

On the [conditional calibration](https://github.com/amcnamara/research-complexity/blob/f44425c942e7430204e523885aee20354b2731c2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-strict-success/result.md#quantitative-control-under-the-sparse-matching-premise), $`m=N^{o(1)}`$, $`M\ge N^{2a-o(1)}`$ with $a$ now denoting the fixed source exponent. For $`\epsilon\ge N^{-c}`$, $`0\lt c\lt a`$, $`t\le N^\tau`$ and $`\eta\le N^{-\rho}`$ with fixed nonnegative exponents, (3)–(4) give

```math
u\ge N^{2a-\min(2c,\max(c+\tau/2,\,2c-\rho))-o(1)}. \qquad (5)
```

For zero tail omit the second term of the maximum. In particular the exponent $2a-c$ holds for subpower support, or for a subpower head with tail at most $`N^{-c+o(1)}`$. This uses exactly the earlier sparse matching input. No graph assumption enters (3) or (4). The [four-atom result (7)](https://github.com/amcnamara/research-complexity/blob/f44425c942e7430204e523885aee20354b2731c2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-strict-success/law.md#three-or-four-atoms-at-arbitrarily-small-excess) gives sharper constants and a maximum-size guarantee at that support.

**Changing the law.** The estimate is valid for every distribution meeting its numerical condition. Splitting atoms into labelled clones can only increase the residual count, since flooring is superadditive. One may merge identical tables first and keep their cheapest representative. For arbitrary support a low-entropy assumption alone does not supply the tail bound. Even a fair mixture over exponentially many atoms can be diluted to small total mass. The missing step for a universal linear conclusion is a bound like (3) at $`J\le\mathrm{poly}(m)/\epsilon`$ after a sufficiently inexpensive change of law, or another way of buying the same positive circuit. Conversely, if the proposed price already holds, mixing a rare exact circuit with the three baseline draws gives a law of comparable mean with four atoms. Thus requiring existence of a short replacement law without proving its price would beg the question.

## Small denominators and reverse use of the variance test

Write $`a_i=Jp_i-\lfloor Jp_i\rfloor`$ and $`V_J=\sum_i a_i(1-a_i)`$, which RANDOM calls $`R_N`$ at $N=J$. We have $`V_J\le R_J`$. When many fractions are near one, the inequality can be very loose. Round each multiplicity to the nearest integer, breaking ties down. Its change from $`Jp_i`$ is at most $`2a_i(1-a_i)`$ and the new multiplicity is at most $`2Jp_i`$. Give a correct row score one and an incorrect row score minus two. Every input starts at score at least $`3J\epsilon`$, and rounding changes it by at most $`4V_J`$. Therefore

```math
4V_J\lt3J\epsilon
\quad\Longrightarrow\quad
M\le 4Ju+O(J\log^2(2J)).
```

Indeed the list is nonempty by strictness, has at most $2J$ entries of total size at most $2Ju$, and the same prefix proof applies using its actual length. This statement does not require $`J\epsilon`$ to exceed the input length.

For a reverse test put $`d=m+1`$. For an absolute constant $C$ large enough, on **every** positive integer denominator with $`CJ(u+1+\log^2(2J))\lt M`$, necessarily

```math
V_J\ge \max\left\{3J\epsilon/4,\ (J\epsilon)^2/(16d)\right\}. \qquad (6)
```

The first term follows above. At $`J\epsilon\le8d`$ it dominates the second. For $`J\epsilon\ge8d`$ use the contrapositive of [RANDOM (6) and the ensuing list price](https://github.com/amcnamara/research-complexity/blob/1d70a8b0726d656fdde2cd303d8e933ce5cfbc5b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-slack/rounding.md#rounding-the-multiplicities). For countable support one can first pool equal truth tables at minimum cost. The pooled variance cannot exceed the original variance. Indeed $`v(x)=\{x\}(1-\{x\})`$ is continuous and subadditive on nonnegative reals. On adding fractions $a,b$ the decrease is $2ab$ below a wrap and $`2(1-a)(1-b)`$ at or after a wrap. Thus (6) holds independently of how copies of a table are labelled. This is an obstruction for the probabilities of any law at the indicated cost, without a claim that such laws exist.

## Checks

[Residual.lean](Residual.lean) checks the integer number of residual positions, preservation of any real observable in expectation after multiplying through by the count, the head and tail bound, and the sufficient inequalities. All four axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. [residual.py](residual.py) enumerates 7,715 outcomes of small residual laws, verifies mean price and every correctness-mask expectation, and checks 28,920 prefix comparisons and 2,730 parameter choices. The probability bound and gate accounting are hand arguments.
