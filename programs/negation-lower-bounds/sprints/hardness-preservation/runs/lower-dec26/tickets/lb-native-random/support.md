# How many trees are needed?

Fix any of the $H$ indices. For the ranks [(2), (4)](counterexample.md) and [(7)](price.md), the reader on $`\mathcal C_{v_i}`$ must distinguish **two distinct deterministic labels**. One is required on $`\mathcal B`$, the other on $`\mathcal A\cup\mathcal D`$. Put $`k_0=\lfloor V/16384000\rfloor`$. For every per-draw bound $`1250\le t\le k_0`$, the minimum support size of a distribution of trees of error at most $`1/3`$ on every fixed graph of this promise is
```math
\Theta\big((V/t)^2\big). \qquad (9)
```
Here $t$ denotes a number of names, independently of the board parameter in the old rank. The lower bound permits adaptive trees and arbitrary probabilities. The upper bound uses a uniform list of nonadaptive trees, of power-of-two length. Thus the optimal worst-case number of fair bits is $`2\log_2(V/t)+O(1)`$, in particular constant at the stated linear budget. The hidden constants do not depend on the old index.

## One low graph for all observations in a small set

Fix one high graph $x$ using the [code projection](https://github.com/amcnamara/research-complexity/blob/685857b2dca21f2aaccef4bd97edf01340266f74/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-selection/strip.md#one-additional-projection-covering-the-entire-interval) at code $`j_i`$ and weight $C$. Take the word $`0011`$ on every weight cycle and $`1100`$ on the sign cycle. Each code cycle is either $`1100`$ or $`0011`$. Then every core vertex has **internal** degree at least $`k-1`$. Indeed each anchor misses just $l$ of the other $`n-1`$ core vertices, each doubleton vertex misses at most three, and the remaining singletons see the entire rest of the core. There are $`e=\binom n2-3l`$ internal edges. The $`k-l`$ outside vertices are independent and have degrees between $`0.35k`$ and $`0.70k+\lceil\log_2 K\rceil\lt0.8k`$. This fixes $x$ in $`\mathcal C_{v_i}\cap\mathcal D`$.

For **every** set $S$ of at most $`k^2/10`$ unordered pairs there is a graph $y$ in $`\mathcal C_{v_i}\cap\mathcal B`$ agreeing with $x$ on $S$. To see this, choose an outside vertex $z$ incident to at most $`2|S|/(k-l)\lt k/3`$ pairs of $S$. Raise its degree to $`k-1`$ by adding absent incident pairs outside $S$. This is possible since even excluding all of $S$ incident to it would leave more than $`k-1`$ potential neighbours.

Keep the internal core, the new edges, all original edges incident to $z$, every original edge in $S$ and one original cross edge at each other outside vertex. This retains at most $`e+k^2/10+O(k)\lt a_0`$ edges. Restore omitted original cross edges one at a time up to weight $`a_0+i`$. There is room since $`a_0+H\lt C`$. No other outside vertex can reach degree $`k-1`$, as each gained at most one edge. Every vertex is nonisolated. Exactly $`n+1`$ vertices are marked, so $`P=1,Q=0`$. The [promise table](counterexample.md#which-graphs-share-an-old-value) now proves the assertion for every labelling.

For a proposed distribution, take **any** subfamily of $r$ deterministic trees with
```math
r\binom t2\le k^2/10 .
```
Run each on $x$ with the constant old vector at $`v_i`$. Use the union of its observed pairs over this entire subfamily for $S$. The one graph $y$ just constructed gives each of these trees exactly its transcript on $x$, by induction on the adaptive steps. As the correct answers differ, the subfamily has probability mass at most the sum of the two pointwise errors, at most $`2/3`$. The graph may depend on the distribution and a fixed subfamily. It is fixed **before** drawing any tree.

Taking $`r=\lfloor k^2/(10\binom t2)\rfloor`$, the support therefore exceeds $r$, and its $r$ heaviest members have at most $`2/3`$ of the probability. This proves the lower bound in (9). The same proof applies to any labelling of the chosen high graph on which an output must differ from every low completion.

## A single finite list for every graph

Partition the names into consecutive blocks of size $`\lfloor t/1250\rfloor`$, with a possibly shorter final block. Partition the $N$ possible pairs by their unordered pair of blocks, allowing both blocks to be the same. Discard empty cells. There are $`D_0=O((V/t)^2)`$ cells. Sample 625 cells independently, each with probability equal to its fraction of the $N$ pairs. Read all names in their blocks. This uses at most $t$ names.

In each sampled cell use the fraction of edges present rounded **down** to a multiple of $`1/500`$. Average these 625 numbers and decide high at $`2/5`$ or above. The expected rounded fraction is at most $`9/25`$ in the low case and at least $`11/25-1/500=219/500`$ in the high case. An error needs deviation at least $`19/500`$. Independence and the variance bound $`1/4`$ per number give probability at most
```math
\frac{500^2}{4\cdot625\cdot19^2}=\frac{100}{361}\lt\frac5{18}.
```
The use of block pairs allows one draw to inspect order $`t^2`$ pairs within the stated name budget.

Now sample $L$ such trees independently, with $L$ the smallest power of two at least $`1536D_0`$. For a fixed rounded density profile requiring a particular decision, let $`F_L`$ count errors. Each indicator $I$ satisfies $`\mathbb E[(4/3)^I]\le59/54`$. By independence and Markov's inequality,
```math
\Pr[F_L\ge L/3]\le \left(\frac{3\cdot59^3}{4\cdot54^3}\right)^{L/3}
\lt (49/50)^{512D_0}\lt 2^{-10D_0}.
```
The last inequality uses $`(50/49)^{49}\ge2`$. The two required ranges of the weighted rounded mean are disjoint, so each profile gives at most one required decision. There are at most $`501^{D_0}`$ profiles. A union bound gives one fixed list with error less than $`1/3`$ simultaneously on **all** promised graphs. The same list works at every index by changing the two output labels. No charge for the nonuniform description of this list is needed in the tree model.

## A restriction that works for arbitrary outputs

The quadratic lower bound above concerns the specified pair of answer classes. Here is a different restriction for **any** selected increasing integer rank at the ticket price. Count an index if a subfamily of trees of probability mass $`w\gt2/3`$ can all be run on a common graph with at most $`k_0`$ distinct names in total on every promised path. This holds, for example, if the sum of their individual budgets is at most $`k_0`$. Query their union adaptively, completing the simulation arbitrarily if it would overflow off the promise. For every promised graph the incorrect mass in the subfamily is at most $`1/3\lt w/2`$. Its weighted majority computes the exact value deterministically within budget. One may first group trees with the same behavior, since the input and correct output sets are finite and other outputs can be replaced by a default.

Let $g$ count such indices. If one lies among the first $h$ and one among the last $h$, the [supervisor's comparison across gaps](https://github.com/amcnamara/research-complexity/blob/45b48ca4fd46985f72f7d6492dd0e67b90b316d3/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/2026-12-26-182217-alignment.md#how-many-old-values-can-still-admit-a-decision-tree) gives on every actual reset
```math
\bar s(X)-\bar s(Y)\ge\lfloor(g-1)/f'\rfloor,\qquad f'=O_A(R). \qquad (10)
```
Indeed take the first and last counted indices in the [two-transcript proof](https://github.com/amcnamara/research-complexity/blob/685857b2dca21f2aaccef4bd97edf01340266f74/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-selection/probes.md#two-transcripts-can-be-fixed-at-once). For two counted positions at distance at least $`f'`$, raise the flags and then append the remaining number of free pins, leaving both transcripts fixed. Equal scores would force a constant level on the whole flag cube, contradicting the cited short projection bound. Hence at most $`f'`$ counted positions per equal value are possible on any one template. The original endpoint and pebble comparisons give (10) after uniform relabelling.

For fixed $`0\lt\eta\lt1`$, loss at most $`(1-\eta)q`$ therefore requires either an entire extreme interval of $h$ uncounted indices or $`g\lt 1+f'((1-\eta)q+1)=o(H)`$. In particular at least $h$ indices require support greater than $`\lfloor k_0/t\rfloor`$ at budget $t$. This last bound uses the price and the actual loss. It does not assume two answers, any symmetry, or a bound on the score range.
