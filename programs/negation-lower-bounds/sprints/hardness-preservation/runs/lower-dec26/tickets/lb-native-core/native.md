# Returning to the original native marginals

Use the [alternating-list model](https://github.com/amcnamara/research-complexity/blob/6bd0adae4a0e566d5e123e3033f4e860345c0b7e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-links/hall.md). There are $`N=\binom v2`$ independent edge inputs of HALF-CLIQUE, threshold $`\lceil v/2\rceil`$, and $K$ consecutive pairs of laws
```math
P_1,Q_1,\ldots,P_K,Q_K .
```
Each forward pair is a mixture, using a common index law on the two signs. At each index one positive edge projection on the full cube realizes subcubic bipartite matching with $r$ essential independent flags. The active laws $Y,Z$ consist respectively of yes and no words. For each such component assume
```math
\mathbb E G(Y)-\mathbb E G(Z)\le\epsilon \qquad (12)
```
for every positive test with at most $s$ binary gates. One representative native wire per flag suffices to run any such test, and substituting the projection into any native test costs no gates. Between $`Q_i`$ and $`P_{i+1}`$ only the same native **wire** inequalities are used. Each interior law is shared. Assume $`0\le\epsilon\lt1`$.

## Use one band circuit per cut

Set $`n=N`$ in [the universal host](defect.md#a-single-sequence-of-tests). Its arity is $`M=720N^2+18N`$. Suppose for the stated pair at $`W,W+D`$ we have a positive separator of price $S$, possibly only after [the permitted deletions](avoid.md). Take $`0\le D\le4N^2`$, $`e=D+1`$. It suffices that
```math
s\ \ge\ NS+N+2N^2+2 . \qquad (13)
```
For an arbitrary original component, its host has side at most $`r\le N`$ because it has a perfect matching. Pad to side $N$ by isolated matched pairs set high and pin all missing edges low. This adds a fixed weight offset only. By (11), for **any** original start $a$ in $`[0,r]`$ we can thus test matching on $`[a,a+D]`$ at price at most $`NS+N-1`$. Translate the start by the padding weight before invoking (11). Denote this circuit by $`C_a`$.

For each $`1\le t\le r+e`$, choose $`a=\max(0,t-e)`$. Test the original flags $x$ by
```math
G_t(x)=[|x|\ge t]\lor\big([|x|\ge a]\land C_a(x)\big).
```
The two thresholds share a unary prefix table, at most $`2r^2`$ binary gates by OR of the old threshold with the AND of the next bit and the preceding threshold. Cuts above arity use a constant. This whole test fits (13). It is exact on the relevant intermediate weights because $`t-1\le a+D`$. Applying (12) separately to each test proves
```math
\Pr[|Y|+e\ge t]\le \Pr[|Z|\ge t]+\epsilon . \qquad (14)
```
The tests may vary with the cut, component and link. The two laws do not.

## A coupling with one error charge

Represent the original weights by decreasing quantiles on $`(0,1]`$. For a weight law $X$ take $`x(u)`$ to be the greatest $b$ with $`\Pr[X\ge b]\ge u`$. Draw $u$ uniformly. Use $`y(u)`$ for $`|Y|`$ and $`z(u-\epsilon)`$ for $`|Z|`$, wrapping the latter argument by adding one when $`u\le\epsilon`$. Each marginal is exactly its original law. For $`u\gt\epsilon`$ take $`t=y(u)+e`$ in (14). The right tail for $Z$ reaches at least $`u-\epsilon`$, so the coupled gain is at least $e$. On the remaining mass the gain is at least $`-r`$. Sampling each original word conditional on its own weight realizes this coupling of the **original component laws**. No conditional hardness at fixed weights has been assumed.

Consequently
```math
\mathbb E|Z|-\mathbb E|Y|\ge e(1-\epsilon)-r\epsilon.
```
If flag $i$ has native multiplicity $`b_i\ge1`$, the extra $`b_i-1`$ occurrences each contribute at least $`-\epsilon`$ by (12). Since $`\sum_i b_i\le N`$ and pins cancel within the component, the expected native increase is at least $`e(1-\epsilon)-N\epsilon`$. Average over each common index law. Intervening links lose at most $`N\epsilon`$ apiece by their wire hypotheses. The expected native weights telescope over the same interior marginals. In particular
```math
K\big(e(1-\epsilon)-2N\epsilon\big)\le N . \qquad (15)
```
Neither $M$ nor the number of added ones appears as native weight here. Only the test price incurs the cost of the larger host.

## Polynomial and finite consequences

Suppose at every large $n$ one circuit of size $`M^B`$ exists on $`U_n`$ at gap $`D=\lfloor c\log_2 M\rfloor`$ for fixed $`B,c\gt0`$. Condition (13) holds eventually at $`s=\lfloor N^A\rfloor`$ for any $`A\gt\max(2,2B+1)`$. At $`\epsilon=N^{-J}`$ for any $`J\ge1`$, (15) forces $`K=O_c(N/\log N)`$ with **arbitrary** active slack. This is a conditional ceiling.

Conversely, at any price and gap where $`e(1-\epsilon)\gt N/K+2N\epsilon`$, a list of length $K$ forces the least universal separator price to satisfy
```math
S\gt (s-N-2N^2-2)/N . \qquad (16)
```
This holds for **every** choice of the allowed deletion lists, subject to (8) being below one. For example when $`J\ge1`$ take $`D=\lceil2N/K\rceil+4`$ for large $N$. If $`K/(N/\log N)\to\infty`$, then $`D=o(\log M)`$. If the violation is available at arbitrarily high fixed degrees along subsequences, choose a diagonal sequence with the length ratio and price degree tending to infinity. On these lengths even the one specified pair on $`U_N`$ needs superpolynomial positive size. This strengthens the [earlier conclusion about expensive cells somewhere in the list](https://github.com/amcnamara/research-complexity/blob/6bd0adae4a0e566d5e123e3033f4e860345c0b7e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-links/layers.md#two-close-weights-across-almost-the-whole-list) by specifying the target host, weight, degree and defect promises. The earlier conclusion also controls the mass on the original support pairs.

## Equivalent local assertions and the remaining global issue

The following are equivalent, allowing changes of the fixed polynomial degree and the positive constant in the logarithm. Size bounds are uniform over all sufficiently large lengths and all indicated choices.

1. For some fixed $`c\gt0`$ and every subcubic bipartite host with $r$ flags, each interval of at most $`\lfloor c\log_2 r\rfloor`$ consecutive weights admits a single polynomial positive circuit.
2. All pairs in the question on subcubic hosts, at minimum degree two on both signs and gaps from zero through some fixed positive multiple of the logarithm of the flag count, admit polynomial positive separators.
3. Just the [one specified pair](defect.md#a-single-sequence-of-tests) per $`U_n`$ admits polynomial positive separators for some fixed logarithmic gap. One may even permit deletion lists as in (8) for any fixed group width. It suffices that one qualifying choice of lists works per length.
4. At some polynomial price and inverse polynomial gap $`N^{-J}`$ with $`J\ge1`$, every hard native forward component in this model has expected physical gain at least $`\gamma\log_2 N`$ for some fixed $`\gamma\gt0`$.

The first two forward implications are restrictions, shrinking the coefficient to account for the last included layer. From 3, (11) gives 1 for a host of side $n$ and $r$ flags, since $`n\le r\le3n`$ on nontrivial hosts and $`M=\Theta(n^2)`$. If the host has no perfect matching a constant suffices. The original-marginal argument above gives 4 from 3.

For completeness, to see 4 implies 3, use the full $`U_n`$ with all $M$ essential flags. In native order $`v=8M`$ put one selector and one leaf per flag. Make two leaves adjacent exactly for disjoint host edges. Each selector edge to a leaf reads that flag once. Add $`4M-H-1`$ universal fillers on this block, and isolate the remaining vertices. A clique of size $`4M`$ requires all fillers, the selector and $H$ compatible leaves. This is exact matching on the full cube. No repetitions occur and $`N=\binom{8M}2`$. For $`D=\lfloor\gamma\log_2 M\rfloor`$ any two laws on the promised signs have native gain $`D\lt\gamma\log_2 N`$. By 4, every such pair has a positive test of price $s$ and drop greater than $`N^{-J}`$. If one sign is empty a constant suffices.

[The two-domain finite converse, (15)](https://github.com/amcnamara/research-complexity/blob/6bd0adae4a0e566d5e123e3033f4e860345c0b7e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-links/layers.md#two-close-weights-across-almost-the-whole-list) now yields a separator. Indeed minimax gives a mixture of tests with the required expected drop on every point pair. For $`R=\lceil8(2M+1)N^{2J}\rceil`$ independent samples the probability that any of the at most $`2^{2M}`$ point pairs has a nonpositive total drop is below one by Hoeffding. Threshold a successful list of votes between the largest no and smallest yes count. Substitution and voting cost at most $`Rs+2R^2`$, polynomial in $M$. This proves 3 even with no deletions.

These equivalences concern a **local** sufficient condition for the ceiling. A hard two-layer pair alone does not supply the next native marginal. A global exclusion avoiding this band question would need information beyond a uniform logarithmic gain on each isolated forward component. No argument here disallows such an exclusion.
