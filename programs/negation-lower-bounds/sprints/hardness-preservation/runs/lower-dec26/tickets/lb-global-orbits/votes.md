# Which orbit averages give a positive answer?

Use [native HALF-CLIQUE and the score interface](chain.md#model-and-assertion). Fix **one** exact circuit with $B$ binary gates, $q$ NOTs, $`K=2^q`$ and numerical transcript $R$. Each edge is counted once in $`N=\binom v2`$. Constants and fan-out are free. A vertex permutation changes the input wiring, with $F$ unchanged. Each copy of a comparison circuit costs at most $`P=B+4q+1`$ positive gates by the [address lemma](https://github.com/amcnamara/research-complexity/blob/71b866ef57964fd83517c1373d40da46d361d282/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/address.md). We pay for all copies used, with no identification of relabelled internal gates.

## A common list for order statistics

Let $`M\le K`$ be the number of attained ranks, and $r$ the rank index with gaps removed. For each graph orbit $O$ under vertex permutations and $`0\le a\lt M`$, set

```math
P_a=[2r+F\ge 2a+1],\qquad
p_a(O)=\frac{|\{x\in O:P_a(x)=1\}|}{|O|}.
```

The address in the original comparison is the numerical rank at index $a$. In a list of $J$ permutations, the odd cut at $a$ of the $h$-th largest index is the threshold for at least $h$ of these $J$ votes. This follows because $F$ is common. The analogous statement holds for the even cuts.

Fix a collection of middle weights. For each $t$ allow exceptional orbits numbering at most $E_t$ **words in total**. A sufficient condition is one common $`0\lt\theta\lt1`$, a common margin $`\gamma\gt0`$, and one address $`a_t`$ per weight such that, on every remaining orbit at weight $t$,

```math
p_{a_t}(O)\ge\theta+\gamma\quad(F=1),\qquad
p_{a_t}(O)\le\theta-\gamma\quad(F=0). \qquad (1)
```

Take $`J=\lceil 2(N+1)/\gamma^2\rceil`$ independent uniform vertex permutations and $`h=\lceil J\theta\rceil`$. Each labelled word has one prescribed test. One permutation takes it uniformly over its own orbit. By [Hoeffding's bound, Theorem 1](https://userpages.cs.umbc.edu/lomonaco/f08/643/hwk643/Hoeffding.pdf#page=3), the probability of the wrong threshold decision is at most $`\exp(-2J\gamma^2)`$. Union over at most $`2^N`$ words. Fix **one** successful list for all weights and all remaining words. No sampling is left in the circuit. At each weight the resulting order statistic has a cut making at most $E_t$ errors.

**Converse up to the error budget.** Suppose the same $J,h$ work on the given weights, with any list of fixed permutations and an address per layer. If at most $E_t$ words are wrong at weight $t$, then (1) holds at

```math
\theta=(h-1/2)/J,\qquad \gamma=1/(4J)
```

after removing orbits with a total of at most $`4JE_t`$ words there. Indeed if an orbit has $m$ words and $e$ errors, its vote sum over all words is $`Jm p_{a_t}(O)`$ since each permutation acts bijectively. For a yes orbit this sum is at least $h(m-e)$. For a no orbit it is at most $`(h-1)(m-e)+Je`$. Keep orbits with $`4Je\le m`$. Their mean vote counts are at least $h-1/4$ or at most $h-3/4$, respectively. The sum of sizes of discarded orbits is at most $`4J\sum e`$ on that layer. A common small **fraction per orbit** can therefore be repaired even when the absolute number of errors is large. Merely allowing one erroneous word on each orbit gives no small total by counting. For example, [the degree construction](chain.md#realizing-all-the-scores-at-every-middle-weight) has at least $`2^b/v!`$ orbits in one such score class, with $`b=\lfloor N/64\rfloor`$.

**Price.** For the numerical rank order statistic, a variable-address comparison costs at most

```math
S=JP+2J^2 .
```

Wire the same complemented address and parity flag to every copy and test for at least $h$ votes out of $J$ by prefix counting. The exact whole-cube answer with this transcript costs at most $`(q+1)S+q`$ total gates using $q$ NOTs by binary recovery. A fixed occupied address for the compressed index needs no change to $S$. One can alternatively recover the compressed order statistic from its $2M-1$ fixed cuts with $`\lceil\log_2 M\rceil`$ NOTs and $`O(M(S+1))`$ total cost. This last price pads the decoding tree with unused leaves. Positive comparisons used for the layers have **zero** NOTs.

## How many addresses can actually help?

Let $G$ middle layers have at most $`E=2^{\lfloor N/128\rfloor}`$ disjoint reversed yes/no pairs each for this one order statistic. By the [reversal packing equality](https://github.com/amcnamara/research-complexity/blob/eda394fd4efce3579e68a6d8605f5a42f3726c7c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/reversals.md#a-comparison-with-few-errors), each has an odd cut with at most $E$ wrong words. It suffices to consider the $M$ occupied source addresses. At a gap the comparison accepts exactly those at the next rank or above. Moving to the next occupied odd cut preserves all true positives and can only remove no words. An address above the maximum can be replaced by the maximum. Thus the converse applies. For polynomial $J$ even $`(N+1)4JE\lt2^b`$ eventually, so its inflation still permits the disjoint-image transfer.

Here is an additional necessary condition for **all choices of design**. Fix polynomial caps on the source size and $J$. Use [the two distributions](ends.md#quantifiers) with error exponent larger by at least two than the degree bounding $J$, absorbing a fixed coefficient. The same $`D=\Theta(N/\log N)`$ works for every list and every layer. With probability at least $`1-JN^{-\alpha}`$ under the no law, all columns have compressed index at least $D$. Under the yes law, with at least the same probability all are at most $M-1-D$. Here $`\alpha`$ is the error exponent in that result. Each word has mass at most $`2^{-b}`$. Therefore **each** of the first $D$ odd addresses wrongly accepts at least $`2^{b-1}`$ no words and **each** of the last $D$ misses at least $`2^{b-1}`$ yes words at every middle weight. This applies to every order statistic, irrespective of how the list is chosen.

Consequently under the cited HALF-CLIQUE lower theorem, if $`G\gt0`$ then $`M\gt2D`$ and a **single** positive comparison of size $S$ has at most $E$ errors per layer on at least

```math
d=\left\lceil\frac G{M-2D}\right\rceil \qquad (2)
```

middle weights. This refines the denominator $K$ from just counting transcripts. Without the external lower theorem one still has the denominator $M$. A new choice of $h$ for each weight would require counting the different readouts too. The number of permutations is not a free number of thresholds.

The [same disjoint images](https://github.com/amcnamara/research-complexity/blob/eda394fd4efce3579e68a6d8605f5a42f3726c7c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/reversals.md#many-disjoint-images-of-the-same-band) and [LIMIT](https://github.com/amcnamara/research-complexity/blob/8ae934dd6fc30795cd5a9b55945c6c917d483e9e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md) now supply exact positive size at most $`S+2u^2`$ for any increasing function on $u$ bits of ordinary size $s$ on any $`\min(d,u+1)`$ consecutive layers, provided $`64(4s+2u+4)\le v`$. One address and one wiring are fixed across the source band. Take $`u=W,\ s\le W,\ v=640W`$ for each large multiple of four $W$. If $`G=\Omega(N)`$ and $`K=O(N/\log N)`$ on all large native lengths at a common polynomial price, this gives the universal logarithmic band assertion. This implication only needs the weaker denominator. A sparse sequence of successful lengths does not give that conclusion. Under the [hour-one scattered layer bound](https://github.com/amcnamara/research-complexity/blob/7bfac9ddb56107440a41fcc952d7c644ae90aa88/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/layer-size.md) and its separate sparse matching premise, the selected positive comparison itself satisfies $`d=O(\log N)`$ at fixed polynomial price. A fixed logarithmic coefficient remains possible.

## Mixtures of addresses and sums

For **one** positive answer on several layers, allow $J$ fixed votes from possibly different addresses and relabellings, and a common threshold $h$. Nonnegative integer multiplicities count toward $J$. Even tests can be replaced by the odd test at the same address, preserving yes votes and only dropping no votes. Thus on any retained orbits the following gives the analogous criterion. Replace $`p_{a_t}(O)`$ in (1) by

```math
\sum_{i=0}^{M-1}\lambda_i p_i(O),\qquad
\lambda_i\ge0,\qquad \sum_i\lambda_i=1 . \qquad (3)
```

Use one mixture for the whole collection. The converse uses the empirical address frequencies in the orbit sum and the same $`4JE_t`$ bound. For sufficiency draw an independent address from the mixture with each permutation, then fix the pairs once. This costs at most $S$ positive gates. Thus the weighted tail averages with an inverse-polynomial margin characterize polynomial lists in this sense, allowing the stated loss for exceptions. Constant votes can be deleted by changing the threshold. If a layer has only one remaining answer, a constant test on that layer is also possible. The application concerns middle layers with exponentially many words of both answers even after exceptions. Formula (3) does not characterize arbitrary nonlinear positive processing. A real threshold with exponentially large integer weight requirements is outside the converse as stated.

A threshold on a sum of raw scores uses their unary expansions with $`2K-1`$ votes per term, within this polynomial regime. **Preserving the sum of ranks as a transcript** is another operation. For $J$ columns write $`Y=\sum R_i`$ and $`U=J(K-1)+1`$. The even tests at positive indices sum to $Y$. Replace one column of even tests by its $K$ odd tests and the sum becomes $Y+F$. Count both with shared input wires to produce every cut of $2Y+F$. The exact full answer now costs $`O(JK(P+1)+U^2)`$ gates and $`\lceil\log_2 U\rceil`$ NOTs, by the same padded reader. The sum of the raw scores is $2Y+JF$, which generally does not have this parity rule.

## A strict separation on five vertices

At weight four on five vertices a triangle decides HC. The positive orbits have 10 and 60 members. On the first put rank one everywhere. On the second split the labels equally between ranks zero and two. On each no orbit put rank two on half rounded down and rank one on the rest. Extend by rank zero below and three above weight four. The score is nondecreasing along all covering edges. Its cuts have positive truth-table circuits and give an exact two-NOT transcript by the decoder. This is only a finite control.

For addresses $0,1,2,3$ the smallest yes orbit means and largest no orbit means coincide, at $`1,1/2,0,0`$ respectively. For the raw score both extrema equal three. The exact converse with no exceptions therefore rules out **every** single order statistic followed by one odd cut. A nonnegative thresholded raw score sum also fails with any relabelling list, since its mean on two opposite orbits ties after scaling by the total coefficient, whereas exact threshold separation requires a strict gap. But using **both** odd addresses one and two on the same 120 permutations gives at least 120 votes on every yes and at most 60 on every no. Threshold 90 is exact. A separate address chosen for each word would change the problem.

## Checks and scope

The positive sampling direction uses the same amplification principle as [LIMIT's vote test](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/votes.md) and the [guarded OR calculation](https://github.com/amcnamara/research-complexity/blob/0ae8955d5f5a5e9553b4fc487a036189a67af819/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-orbits/orbits.md#a-valid-use-of-symmetry-for-a-union). Here the votes can err on both sides. Necessity uses orbit means of a **single fixed list**. No ordinary circuit hypothesis by itself supplies (1).

Run `python3 -B votes.py` here. [Finite checks](votes.py) include all 210 four-edge graphs on five vertices, all 120 permutations, 5,120 cube covers and 11,184 sum and order-statistic rows. [Votes.lean](Votes.lean) verifies both margin bounds from the integer counts and the interior width calculation. The last declaration checks partition arithmetic when some high-side ranks are missing. The four reports use subsets of `propext`, `Classical.choice` and `Quot.sound` on Lean 4.19.0. Concentration, circuit construction, lower-bound application and estimates are hand proofs.

```sh
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-orbits/Votes.lean)
```
