# Invariant laws and a single invariant rank

[The orbit obstruction](law.md) applies when the new rank is a function of specified observations. This note gives a separate test that allows **arbitrary redesign**. The main distinction is the order of choices. One rank must satisfy all directed comparisons simultaneously. A common quantile of the old orbit scores satisfies any sufficiently short list of weak comparisons. This can fail for the entire list.

Let $F$ be native HC, or any nonconstant Boolean function on $N$ inputs preserved by a finite group $`\Gamma`$ of input permutations. Keep the [positive gate pricing](law.md#statement). Let $K$ be the number of available ranks, $t=2K-1$, and $`\mathcal G_s`$ the class of positive Boolean tests of price at most $s$. A rank is cheap if each of its $t$ score cuts has such a circuit. When speaking asymptotically, assume polynomial $K$ and one polynomial bound for all prices. A rank is invariant when its value is constant on every orbit. The gates themselves may distinguish all labels.

## Averaging the alternating game

Use [SYNTH's alternating game](https://github.com/amcnamara/research-complexity/blob/01c32161baa7157015daa8db9f5464d6f91a59ce/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-ranks/alternation.md) at width $K-1$. For laws $`P_0,\ldots,P_t`$, supported alternately on yes and no inputs starting with yes, minimize

```math
\max_{1\le i\le t,\ G\in\mathcal G_s}
\big(\mathbb E_{P_{i-1}}G-\mathbb E_{P_i}G\big).
\qquad (4)
```

There is no change whatever if **all laws must be invariant**. Replace every law by its uniform group average. The payoff for any one link and test becomes an average of old payoffs on that link for tests of the same price, since the group just rewires inputs. Thus the maximum cannot increase. This proves equality since the new feasible set is smaller. The argument works also for the two-law game below with invariant support restrictions.

In contrast, restricting the **tests** to invariant Boolean functions gives the game for invariant ranks. For either choice of test class, a cheap rank of the corresponding kind implies value at least $1/t$. Indeed with $`C_i=[2R+F\ge i]`$ the sum of drops along the list using $`C_i`$ at link $i$ is one. The two adjacent cuts of a word at position $i$ agree there by opposite parity of its score and $i$. The boundary values are one and zero.

Conversely value at least $`\delta\gt0`$ gives a rank of that kind with all cuts together costing at most

```math
Rs+2R^2+t,\qquad R=\left\lceil8(N(t+1)+1)/\delta^2\right\rceil .
```

Here $R$ denotes a sample count just in this display. To see the invariance issue explicitly, play against all alternating tuples. Since the payoff uses only position marginals, finite minimax gives a mixture of link-test pairs winning in expectation by at least $`\delta`$ on every tuple. A fixed list of the displayed length wins strictly on all tuples by Hoeffding and a union bound. Write $`H_i`$ for the count assigned to link $i$, with outside counts zero. Start $`p_0=0`$ and increment by the minimum of $`H_{i+1}(x)-H_i(x)`$ over the allowed sign of $x$ at position $i$. Independent choices of positions give $`p_{t+1}\gt0`$. The tests $`[H_i\ge p_i]`$ start true and end false. At an allowed position, passing forces the next test to pass, so the last index before the first failure has parity $F(x)$. Prefix ANDs give all its cuts. The count tables cost at most twice the square of the sample count.

When the sampled tests are invariant, **each** count is invariant and so is the rank. Symmetric laws in (4) alone give no such property of the individual samples. Keeping exact orbit averages would instead need exact positive threshold circuits for the averages, including at ties. This is the precise place where the two games differ in the proof. No separation of their polynomial regimes for HC is assumed.

## A test with unrestricted positive circuits for the redesigned cuts

For invariant laws $P,Q$ define their directed gap

```math
d_s(P,Q)=\max_{G\in\mathcal G_s}(\mathbb E_P G-\mathbb E_Q G).
```

All tests are allowed. Search mathematically over assignments $S$ of $K$ ranks to the input orbits. Put $`z=2S+F`$. Say $S$ passes a pair if

```math
\min_{\mathrm{supp}\,P} z\ \le\ \max_{\mathrm{supp}\,Q} z.
\qquad (5)
```

Both supports may include either sign of $F$. Use **one** assignment across all pairs.

1. An invariant rank of price $s$ passes every pair with $`d_s\lt1`$. Otherwise one score cut accepts the whole first support and rejects the second.
2. If one assignment passes every pair with $`d_s\lt\delta`$, $`0\lt\delta\le1`$, then that very assignment has price at most $`Ls+2L^2`$ per cut for $`L=\lceil8(2N+1)/\delta^2\rceil`$.

For the second assertion, fix a cut of the assigned score, with accepting set $A$ and rejecting set $B$. Empty sides are trivial. Every pair of laws on $A,B$ has directed gap at least $`\delta`$. Otherwise orbit averaging preserves the support restrictions and gives a violating pair. By finite minimax on $`A\times B`$ against positive tests there is a mixture with acceptance at least $`\delta`$ higher on **every** $x$ in $A$ than **every** $y$ in $B$. Any law of pairs is covered since only marginals matter. A sample of $L$ tests gives a strict count difference on every pair with positive probability, by the bound $`2^{2N}\exp(-L\delta^2/2)\lt1`$. Threshold between the largest rejecting count and the smallest accepting count. This exact cut is invariant even if its sampled gates are not.

Consequently at polynomial prices an invariant rank exists exactly when, for some polynomial $s$ and inverse polynomial $`\delta`$, there is one orbit assignment passing **all** these weak pairs. This equivalence holds at every chosen polynomial capacity schedule, with the same integer $K$ in both directions. We can require assignments also to be nondecreasing, since cheap assignments already have that property. The same equivalence holds after imposing any further condition on the assignment, such as depending on one stipulated observation.

There is even a polynomial bound on the number of orbits needed **per law** after a factor-two margin loss. If a cut has a violating pair at gap below $`\delta/2`$, sample orbits independently from each law, replacing each sample by the uniform law on its orbit. For $`O((s+1)\log(N+s+2)/\delta^2)`$ samples per side, both acceptance means are simultaneously approximated within $`\delta/4`$ for every test of price $s$ with positive probability. Indeed each orbit mean lies in $[0,1]$, and there are at most $`2^{O((s+1)\log(N+s+2))}`$ circuit descriptions by naming each gate's type and predecessors. Hoeffding and a union bound apply. Restricting supports preserves the violation. A bound on the **number of pairs** needed to exclude every assignment is a different question.

## What any short list of pairs misses

Take any rank $R$ of price $s$, with no invariance assumption. Let $`n=|\Gamma|`$ and

```math
c_i(O)=\#\{\pi\in\Gamma:2R(\pi x)+F(x)\ge i\},\qquad x\in O .
```

At every $`j=0,\ldots,n-1`$, take the score with zero-based index $j$ in decreasing order over the group. This gives an invariant assignment because all orbit scores have the correct parity. It is nondecreasing by inclusion because each input comparison is. Its cut at $i$ is $`[c_i(O)\gt j]`$. No price guarantee is made for these exact quantiles.

For a pair $P,Q$, put $`a_i=\min_{\mathrm{supp}\,P}c_i`$ and $`b_i=\max_{\mathrm{supp}\,Q}c_i`$. A violation of (5) at this quantile occurs precisely when some $i$ has $`b_i\le j\lt a_i`$. For invariant laws,

```math
(a_i-b_i)/n
\ \le\ \mathbb E_P[2R+F\ge i]-\mathbb E_Q[2R+F\ge i]
\ \le\ d_s(P,Q).
```

The equalities of the orbit averages with the expectations use only invariance of the two laws. Thus a uniformly random quantile violates any one pair with probability at most $`t\,d_s(P,Q)`$. In particular

```math
t\sum_{\text{pairs }(P,Q)}d_s(P,Q)\lt1
\quad\Longrightarrow\quad
\text{one orbit quantile passes every listed pair}.
\qquad (6)
```

This holds even if quantiles are the only permitted assignments. In the alternating game with $t$ links, averaging the whole list gives a symmetric adversary with exactly the same optimization value. For (5) a separate small family of weak symmetric comparisons can leave some quantile feasible even when **no** quantile is cheap.

## A family separating the two choices of assignment

Use [the wrapped rank](law.md) with $`K\ge2`$ and let $s$ bound its price. Assume $s$ and $K$ polynomial in $N$. Write $`\delta=u^{-l/64}`$ using the parameters there. There are $2M+1$ invariant pairs, each at directed gap below $`\delta`$, which jointly exclude **every** nondecreasing assignment based on the law and listed columns in (2) of that proof, for all lists meeting its (1). The same pairs admit a simple invariant assignment using an extra raw predicate.

To construct the pairs, consider any two nonempty sets of graphs for which a positive separator of price $`Ls+2L^2`$ is impossible. The two-law minimax argument above, before any orbit averaging, gives distributions on the two sets with gap below $`\delta`$. For the data graph on $u$ vertices this applies to the [clique versus colourability promise](separator.md), exact CLIQUE and its dual. Indeed $`Ls+2L^2=u^{l/16+o(l)}\lt u^{l/8}`$ even using $N$ in the sample bound, since $N$ is polynomial in $u$. Positive projections cannot increase the gap. Replacing each second word by a supergraph can only decrease the directed gap. Finally uniform relabelling preserves the bound.

* For each $`1\le j\le M`$ use a weak exact CLIQUE pair in clique mode at $a=j-1$. All graphs of the first support have grid count at least $j$, and all of the second have count $j-1$.
* For each $`M\lt j\le2M`$ use a weak dual pair in dual mode at $a=j-M$. The first count is $j$ and all second counts are below $j$.
* For the last pair use the clique versus colourability promise with the universal-vertex projection from [the equal-endpoint argument](law.md#why-observing-individual-columns-as-well-does-not-help). Enlarge each projected colourable graph to one of its containing balanced joins before averaging.

If an assignment of the specified kind changes value across the grid, its first increase violates the corresponding pair by the common-labelling argument. If the endpoints agree, every first graph of the last pair is a yes with rank at least the bottom, and every second graph is a no at the same bottom rank. This violates the last pair. By (6), any refutation by pairs with these gap limits needs at least $`1/(t\delta)`$ pairs, superpolynomially many.

In contrast the invariant rank equal to the **single bit** $P$ of the second positive region in [the construction](law.md#two-positive-regions-where-the-answer-is-cheap) passes the entire displayed family. On every marked graph $P=F=0$. The final pair's projected yes graphs are below the density threshold, as their residual graphs have only $`\binom p2`$ edges. Hence they score one. The balanced no joins have $P=1$ and score two. One more comparison defeats that bit. Before enlarging the projected colourable graphs, all projected graphs have $P=0$ since even $`\binom u2`$ residual edges are below the threshold. The weak pair without enlargement therefore violates (5) for this bit. Equivalently its first odd cut $`P\lor F`$ is already hard by the separator bound on that projection. This distinguishes passing the displayed family from having cheap cuts under arbitrary redesign.

## Exact precision for fixed order statistics

For a designated set of orbits, one common polynomial list of permutations with a single common order statistic can give an invariant score on those orbits **if and only if** there is an inverse polynomial gap between the orbit tails and a common threshold. More precisely put $`q_i(O)=c_i(O)/n`$ for $`1\le i\le t`$.

* If the $h$-th largest of $J$ scores is constant on each designated orbit, every $`q_i(O)`$ there is either at least $h/J$ or at most $(h-1)/J$. Average the count of passing columns over one more uniform initial permutation. Its expectation is $`Jq_i(O)`$, and it is always at least $h$ or always at most $h-1$ depending on the invariant answer to this cut. Thus $`\tau=(h-1/2)/J`$ works with distance $`1/(2J)`$.
* Conversely suppose $`0\lt\tau\le1`$ and $`|q_i(O)-\tau|\ge\gamma\gt0`$ throughout the designated set. Take $`J=\lceil 2(N+\log_2(t+1)+2)/\gamma^2\rceil`$ independent uniform permutations. With positive probability the empirical tails differ from their means by less than $`\gamma`$ at once on **all** inputs and cuts. The failure bound is $`2^{N+1}t\exp(-2J\gamma^2)\lt1`$. Fix such a list and take $`h=\lceil J\tau\rceil`$. All designated orbits have exactly the desired invariant cuts. Everywhere else every list still returns a score of parity $F$, as all its columns have that parity. The whole-cube score cuts cost at most $`t(Js+2J^2)`$ together by positive count tables. The resulting rank has capacity $K$ everywhere.

The requirement is constancy on each orbit individually. Different orbits may get different scores. The gap need only hold on the designated orbits. Two consequences clarify the quantifiers.

1. For **any** $b$ prescribed orbits there are at most $bt$ tail values to avoid. Bisect a longest gap after adding zero and one. Its midpoint works with $`\gamma\ge1/(2(bt+1))`$. This gives a polynomial-price rank invariant there whenever $b$ is polynomial. It remains exact on the whole cube.
2. For any probability law on orbits and any $`0\lt\epsilon\lt1`$, a uniform threshold misses the margin $`\gamma=\epsilon/(2t)`$ on expected mass at most $`\epsilon`$. Choose a threshold and then a common list. This gives exact whole-cube answers and rank invariance on all but $`\epsilon`$ orbit mass. Equivalently as a separate randomized guarantee, one can first fix the common list uniformly approximating all tails and then draw the threshold externally. Every fixed orbit has probability at least $`1-\epsilon`$ that **all** labellings agree. There need be no single draw working on every orbit.

The [marked graphs](law.md#a-marked-graph-with-a-uniform-random-integer) realize the entire grid $`j/(2M)`$ from zero to one at every nontrivial rank threshold between bottom and top. With every orbit required, any common threshold has margin at most $`1/(4M)`$. The necessity argument forces $`J\ge2M`$ for a fixed invariant order statistic. This lower bound already follows from the grid without a clique lower bound. The stronger obstruction in (2) of [the main proof](law.md) also rules out computing an exact orbit quantile by other positive circuits at polynomial price.

## Dependencies and checks

The general alternating game and the prefix compiler are [the published SYNTH deduction](https://github.com/amcnamara/research-complexity/blob/01c32161baa7157015daa8db9f5464d6f91a59ce/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-ranks/alternation.md), specialized here to invariant test functions. The two-law argument is a direct finite minimax and [Hoeffding](https://people.eecs.berkeley.edu/~bartlett/courses/281b-sp08/13.pdf#page=2) application. [Sheshadri, v2, Theorem 17](https://arxiv.org/pdf/2608.07611v2#page=30) uses directed gaps for disjoint copies. The pairs here instead test the possibility of a common invariant assignment. The margin criterion extends [the earlier relabelling argument](https://github.com/amcnamara/research-complexity/blob/7a8bca6f263f14e0f60292f762b636d20254eb9e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-orbits/votes.md) to constancy of the **whole** score, with an explicit converse at the same observation.

Run `python3 -B quantile.py` here. [Enumeration](quantile.py) checks the interval identity and bound for 170,000 pairs of small score laws and the converse for 7,128 choices of a list, order and orbit on a four-vertex triangle control, including 3,312 invariant cases. From the root run

```sh
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-invariant/Quantile.lean)
```

[Lean](Quantile.lean) proves interval membership, the integer covering and summed-size bounds and simultaneous avoidance with a common integer cap on interval length. For varying bounds use the same covering lemma with the sum of lengths. Lean 4.19.0 reports subsets of `propext`, `Classical.choice` and `Quot.sound`. Translation to circuit games, averaging, sampling, distributions and the constructions are hand proofs. Independent review and priority are open.
