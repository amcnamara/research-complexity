# A support lower bound for arbitrary scores with dispersed queries

The two-label bound [(9)](support.md) has a limited converse for **other** scores. It applies when each name has small probability of being queried, as it does for uniform sampling. It uses the price of agreement tests and the actual reset law. First we give a more general condition on pairs.

## A condition on the observed pairs

Use the [same old witness](counterexample.md#which-graphs-share-an-old-value). Let $s$ be any increasing integer score of span $`D=\max s-\min s`$ with positive agreement tests of size at most $`N^A`$ for fixed $A$. No assumption on its cuts is needed. Write $`f'=O_A(R)`$ and $`h'`$ for the flag count and side size of the [short matching host](https://github.com/amcnamara/research-complexity/blob/685857b2dca21f2aaccef4bd97edf01340266f74/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-selection/probes.md#shorter-projections-within-the-existing-guards). Its matching predicate on the whole flag cube has no positive test of the stated size. Retain the [original game budget](https://github.com/amcnamara/research-complexity/blob/478c3d5ee8d0e05442a831ea15dab8788ecb16a0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/game.md#many-forward-pairs-between-control-changes) $`k_0=\lfloor V/16384000\rfloor`$ and take a per-draw bound of $t$ names with
```math
1\le t\le k_0,\qquad 48(f'+1)t\le k,\qquad n_0=\lfloor k_0/t\rfloor .
```
Here $`k=V/2=1024M`$. Complete each tree arbitrarily within budget off its promise, clamping outputs to the score range. For an index $i$ run its trees on a labelled graph $U$ with the constant vector $`v_i`$ supplied, even when $U$ itself is outside that promise.

Count an index if its reader is correct with probability at least $`2/3`$ on every member of $`\mathcal C_{v_i}`$ and the following holds. On **each labelling of each actual endpoint** there is a subfamily of mass at least $`23/24`$ whose union of observed pairs has maximum degree at most
```math
\Delta=k/10^6 .
```
The subfamily may depend on the labelled template. Its union can include all vertex names. This is a condition on the behavior of one fixed distribution before its draw.

Suppose the $g$ counted indices include one in the first $h$ and one in the last $h$ positions. On every actual reset $`X,Y`$ the claim is
```math
\bar s(X)-\bar s(Y)\ \ge \left\lfloor\frac{g-1}{f'}\right\rfloor
-2D(35/36)^{n_0/2}. \qquad (11)
```
If $s$ is constant on each of the two orbits, the error term can be removed altogether. The source law, joint distribution, interior comparisons and price are unchanged.

## Force a majority on the actual yes template

Fix **any** labelling $U$ of the actual initial yes $Y$. Let $`i\lt j`$ be two counted indices. Choose the two subfamilies guaranteed above and let $S$ be the union of their observed pairs on $U$. It has maximum degree at most $`2\Delta`$ and size at most $`2k\Delta`$.

The graph $U$ has a $k$-clique. Choose $`k-h'-1`$ of its members for the fillers in the [one-selector projection](https://github.com/amcnamara/research-complexity/blob/685857b2dca21f2aaccef4bd97edf01340266f74/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-selection/selection.md#a-sequence-of-weights-that-cannot-be-made-constant). Hence no observation between two fillers needs to change. We need $`f'+1`$ further names as leaves and selector. For a uniformly chosen set of this size from the $k$ names outside the clique, the **sum over the two distributions** of the probabilities of touching it is at most $`2(f'+1)t/k`$ in expectation. This follows by averaging the union bound for each fixed transcript. Choose one set attaining at most that bound. Discard from each subfamily any trees touching the chosen set. Each retains mass at least $`1-1/24-1/24=11/12`$. From $S$ keep just the pairs observed by retained trees.

Use the usual main block. The fillers are universal there, the leaves test compatibility of host edges and the selector-to-leaf edges are the flags. The remaining $`u_0=k+h'-f'=k-o(k)`$ names are spare vertices. Pin all retained pairs touching them as observed in $U$, **including** the positive pairs to fillers. Use no other cross edges. For additional spare edges put the $`u_0`$ vertices in cyclic order. Use any pairs of cyclic distance at most $`\lfloor u_0/4\rfloor`$ outside the retained set. There are at least
```math
u_0\lfloor u_0/4\rfloor-2k\Delta
```
available pairs and each spare vertex has at least $`2\lfloor u_0/4\rfloor-2\Delta`$ available neighbours. Start by choosing one such pair incident to each spare vertex, using at most $`u_0`$ edges in all. Then add arbitrary prefixes of the remaining available pairs.

Throughout, each spare vertex has degree between one and $`2\Delta+2\lfloor u_0/4\rfloor\lt k-1`$. Thus **no mixed clique can reach the threshold**. The main block decides exactly the enlarged matching predicate on every assignment. Its marked count is in $`[k+f'-h'-1,k+f'-h']`$ since all fillers and leaves are marked, with the selector optional. This lies strictly above $`k+l`$ and at most $`k+2f`$ by the short host bounds. In particular $`Z=P=1,Q=0`$.

With all flags low the initial weight is at most $`(1/2+o(1))k^2+2k\Delta`$ and the final one is at least $`(3/4-o(1))k^2-2k\Delta`$. This covers the full interval $`a_0,\ldots,a_0+H-1`$. For each of $`i,j`$ take the prefix giving its own weight $`a_0+i`$ or $`a_0+j`$. Each graph is in the corresponding promise by the low row. On it the retained trees for that index have exactly the transcripts they had on $U$. Hence the score of that graph must occur among the answers on $U$ with probability at least
```math
2/3-1/12=7/12 .
```
This identifies a **unique** majority $`g_i(U)`$, respectively $`g_j(U)`$, independent of the other chosen index. The two graphs are nested so $`g_i(U)\le g_j(U)`$.

If $`j-i\ge f'`$, start at the lower prefix, raise all flags and append $`j-i-f'`$ spare edges as in the [comparison across gaps](https://github.com/amcnamara/research-complexity/blob/45b48ca4fd46985f72f7d6492dd0e67b90b316d3/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/2026-12-26-182217-alignment.md#the-strict-comparison-also-holds-across-gaps). The last graph still has the required weight, promise and retained transcripts for $j$. Equality would put a whole matching projection in a single score level. This contradicts the agreement price. Thus at most $`f'`$ counted indices share a majority value. Taking the first and last counted indices $`i_-,i_+`$ gives
```math
g_{i_+}(U)-g_{i_-}(U)\ge \left\lfloor (g-1)/f'\right\rfloor . \qquad (12)
```
All the completions for one comparison were chosen from fixed distributions and a fixed template. No completion depended on the realized random seed.

## Transfer the majority through the game

Use the [extended mask](https://github.com/amcnamara/research-complexity/blob/685857b2dca21f2aaccef4bd97edf01340266f74/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-selection/split.md#let-the-data-mask-tolerate-two-changes-outside-the-array) exactly as at the [deterministic endpoints](https://github.com/amcnamara/research-complexity/blob/685857b2dca21f2aaccef4bd97edf01340266f74/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-selection/probes.md#respecting-the-observations-at-the-real-endpoints). Now preserve all pairs of the corresponding $`23/24`$ subfamily. There are at most $`M\Delta`$ such data pairs, by the degree bound at the $M$ selectors.

* On $U$ at $`i_-`$ fill the unprogrammed data high except for observed zeros, leaving the programmed part fixed. The deficit $`\delta`$ from the full fill is at most $`M\Delta`$. Add $`\delta+i_-`$ unobserved edges among the old isolates, keeping one vertex isolated. At least $`500M`$ isolates were available, with at most $`\Delta`$ partners excluded per vertex. This fits since $`h=o(M^2)`$ and $`\Delta=0.001024M`$. The resulting graph lies above $U$, at weight $`\beta+i_-`$ with $`B'=0`$, in the required promise. Its score agrees with the majority on $U$ since the retained mass loses at most $`1/24`$ of the success probability. Thus $`s(U)\le g_{i_-}(U)`$.
* On any labelling $`U'`$ of the terminal no $X$, at $`i_+=H-h+j`$, keep $`q(a+1)`$ high programmed bits and all other observed high data, clearing the remaining data. The excess $`\delta`$ is at most $`M\Delta`$. Delete $`\delta+h-1-j`$ unobserved selector edges to a fixed group of $M$ fillers. There are at least $`M(M-\Delta)`$ choices and no selector loses more than $M$ such edges. This yields a graph below $`U'`$ at $`\alpha-h+1+j`$ with $`B'=1`$, also in the required promise. Its score is the unique majority $`g_{i_+}(U')`$ on this template with probability at least $`2/3-1/24=5/8`$. In particular $`s(U')\ge g_{i_+}(U')`$.

For each of these two orbits, run $`n_0`$ independent draws at $`i_+`$ and output the strict majority if present, any value in the score range otherwise. On each fixed labelled template the failure probability for recovering its majority is at most $`(35/36)^{n_0/2}`$. Indeed the failure indicator of one trial has probability at most $`5/12`$, so its exponential moment at base $`7/5`$ is at most $`7/6`$. For at least half failures apply Markov's inequality with $`(7/6)^2/(7/5)=35/36`$.

For fixed draws the combined observation is an adaptive tree on at most $`n_0t\le k_0`$ names. The [pebble coupling](https://github.com/amcnamara/research-complexity/blob/685857b2dca21f2aaccef4bd97edf01340266f74/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-selection/probes.md#returning-to-the-actual-law) gives identical output laws on uniform labellings of $X$ and $Y$, including after averaging over draws. Its mean differs from the respective majority means by at most $`D(35/36)^{n_0/2}`$. Now average (12) and use the two endpoint inequalities to get (11).

If the scores on the actual inputs are orbit constant, couple just **one** draw at $`i_+`$ on the two orbits. There is positive probability that its common reply is the majority on both, since $`7/12+5/8\gt1`$. On such a pair of labellings the two endpoint inequalities and (12) already imply the claimed loss without an error term. This argument does not infer equality in law of nonlinear majorities merely from equality for individual trees.

## A sharp consequence when no name is heavily queried

Suppose each reader has support size $`d_i`$. Assume each name has probability at most $`Bt/V`$ of being queried on each labelled endpoint, for a fixed $`B\ge1`$. Ignore individual trees of probability less than $`1/(24d_i)`$, discarding mass at most $`1/24`$. A name occurs in at most $`24d_iBt/V`$ retained trees on that template. The maximum degree of the union is at most $`24d_iBt^2/V`$. Hence the index counts in (11) whenever
```math
d_i\le \frac{1}{48\cdot10^6 B}\left(\frac Vt\right)^2 . \qquad (13)
```
For $`1250\le t=o(V/R)`$ and $`D\le N^c`$ with $c$ fixed, the error in (11) is $`o(1)`$. Thus achieving loss at most $`(1-\eta)q`$ for fixed $`0\lt\eta\lt1`$ requires at least $h$ indices with support **larger** than (13). Otherwise there are counted indices in both extreme intervals and $`g\gt H-h`$, giving loss $`\Omega_A(N/R^2)`$. This conclusion applies to any score within the stated span. For orbit constant scores the span condition drops out.

The order is attainable, for a fixed incidence constant, by our two-label readers. Here are details to enforce the incidence bound in the [block construction](support.md#a-single-finite-list-for-every-graph). Keep the same $`D_0`$ cells and take the least power of two $`L\ge8192D_0`$. For each rounded profile the probability of at least $`5L/16`$ errors among the $L$ independent trees is at most
```math
\left((59/54)^{16}(3/4)^5\right)^{L/16}
\lt (49/50)^{512D_0}\lt 2^{-10D_0}.
```
Thus the chance any required profile fails this bound is below $`1/2`$.

For a block $b$ of names, one sampled cell touches it with probability at most $`2|b|/V`$. The probability a tree touches it is at most $`1250|b|/V\le t/V`$. Write $`X_b`$ for the number of trees touching that block and $`\mu=Lt/V\ge1`$. The last inequality follows already from the number of off-diagonal cells. Independence gives $`\mathbb E X_b^2\le\mu+\mu^2\le 2\mu^2`$. Mark a block if $`X_b\gt10^7\mu`$. Since there are at most $`5000 V/t`$ blocks, the expected fraction of list entries touching any marked block is at most
```math
\frac{1}{L}\sum_b\frac{\mathbb E X_b^2}{10^7\mu}\le 10^{-3}.
```
By Markov the probability of fraction at least $`1/48`$ is below $`1/2`$. Choose one list passing both tests. Replace entries touching marked blocks by constant trees. Every name now has query probability at most $`10^7t/V`$ and the error on every promised graph is below $`5/16+1/48=1/3`$. This still uses $`O((V/t)^2)`$ entries. The constant $`10^7`$ is just one convenient choice.

Together with [(4)](counterexample.md#every-actual-reset-lies-in-the-open-interval), this matches (13) up to constants at fixed sufficiently large agreement degree, polynomial span and the stated name budgets. The upper bound spends $`O(N)`$ levels with polynomial positive cuts, or [fewer levels with unpriced cuts](price.md). This comparison does not give an unrestricted quadratic lower bound for readers which may concentrate on a few names.
