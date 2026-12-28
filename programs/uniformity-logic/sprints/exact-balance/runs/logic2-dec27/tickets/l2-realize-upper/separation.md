# What can fail even on accepted sides

Fix any machine and the radius in the [named model](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/graphs.md#a-graph-marginal-question-without-grid-coordinates). For **every sufficiently large accepted side** $s$ we prove two separations. In each, consistency through a level $`k=\Theta(n)`$ with $`n=2cs^2`$ meets the [conditional inventory requirement](https://github.com/amcnamara/research-complexity/blob/56de23728fc9b6a6741b4c11c5933472864c59c4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-inventory/result.md#exact-claim). Every positive observed tuple even extends to a balanced graph and the same corner name and its full answer are fixed in advance.

1. There is a supplied integral inventory which no graph realizes.
2. With a different choice of laws, one can realize the inventory even in each separate extension, while no single global distribution realizes the laws.

All constants may depend on the fixed compiler. These statements have content along any unbounded sequence of accepted sides. They leave [existence at that size](square.md) intact.

## A fractional count

Take $`M=2r+1`$ bits and $`w=M/2`$. For a set of at most $r$ specified bits assign to a particular pattern of $a$ ones and $b$ zeros probability
```math
 \frac{(w)_{\underline a}(w)_{\underline b}}{(M)_{\underline{a+b}}},\qquad
 (x)_{\underline l}=\prod_{i=0}^{l-1}(x-i).
```
All entries are positive. With $`a+b\lt r`$, the two extension factors are $`(w-a)/(M-a-b)`$ and $`(w-b)/(M-a-b)`$, summing to one. This proves normalization and consistency, and the conditional sum of one-probabilities over **all** bits is
```math
 a+(M-a-b)\frac{w-a}{M-a-b}=w .
```
Use products on separate groups when needed.

This is the familiar fractional knapsack construction. See [Grigoriev](https://logic.pdmi.ras.ru/~grigorev/pub/square_knapsack_journal.pdf), the [symmetric moments after (2) in the Barak–Steurer notes](https://www.sumofsquares.org/public/lec-lowerbound-knapsack.pdf#page=2) and [Lee, Prakash, de Wolf and Yuen, Section 4](https://drops.dagstuhl.de/storage/00lipics/lipics-vol050-ccc2016/LIPIcs.CCC.2016.17/LIPIcs.CCC.2016.17.pdf#page=17). We need only these finite probability laws. Compare also the [conditional cardinality constraints of Raghavendra and Tan, PDF p. 10](https://arxiv.org/pdf/1110.1064#page=10). We make no assertion about positive semidefiniteness after transfer.

## Four possible patterns in a band

Use the [digit construction and its local parity test](markers.md). Take one accepting history. Each position of every cell has a fixed vertex name as in the [original transfer](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/graphs.md#pushing-the-laws-forward). Reserve name one for the isolate and the other winning names for the tails. The changes of letters below move only the attachments of particular leaves. No grid location or name changes. All graph balls are the actual named induced balls, including boundary edges.

Let $`J=10(R+100)`$. Inside the middle half of the rows place bands $`[d,d+8J]`$ with successive starts spaced $`10J`$ apart. Use as many as fit, thus $`\Theta(s)`$. Inside the middle half of the columns place a common list of $`\Theta(s)`$ consecutive bases of spacing 33. Each band will have one stack. Start by selecting all usable rows within it.

At each of the three heights $`d+2jJ`$, $`j=1,2,3`$, let $u$ be the first usable row at or above that height in increasing row order, and $v$ the first usable row at or above $`u+14`$. Thus $u$ is within twelve of the indicated height and $`14\le v-u\le26`$. The band has a word
```math
 \tau\in\{000,011,101,110\}.
```
If $`\tau_j=1`$, deselect just the rows strictly between that $u$ and $v$. This creates exactly one long gap. Otherwise leave this interval unchanged. In particular all three intervals are disjoint, and the remaining selected rows form a single stack having exactly $`|\tau|`$ long gaps, using Hamming weight. Deselection simply means omitting the marker changes there.

Place anchors at the given bases in all selected rows. Start the first bits at zero and propagate according to the gap rule. They end at zero because $`|\tau|`$ is even. At each nonfirst base take the same bit throughout that band. All these bits start at zero. A **site** is a choice of one band and one nonfirst base where we may turn on this bit. Use a sublist of bases with separations greater than $`4R+100`$ from each other and from the first base. This still gives $`\Theta(s^2)`$ sites across the bands. Every assignment at all sites gives a genuine balanced graph passing the parity test. The default inventory has $`S=0`$, and turning on a site in a band of word $`\tau`$ adds $`|\tau|`$ to $S$.

## Equalizing all ball responses

For a given site and each possible word of its band, let $`\Delta_\tau`$ be the signed integer vector of changes in the **whole unlabelled histogram** caused by turning that site on. The following details ensure that the vectors can be used simultaneously.

* In that band with base $x$, letter changes from this bit lie in columns $`x-1`$ to $`x+16`$ and at heights from $d$ to $`d+8J+1`$. The ball of each fixed name is determined by letters within grid radius $R$ of its cell, since one graph edge stays in a cell or crosses one grid step. This also determines all edges within the ball. Hence the possible affected centres for distinct sites are disjoint, and there are only a bounded number per site, depending on $R,c$ alone. Each named observation depends on at most one of the site bits.
* Affected centres use data within grid distance $`2R`$ of that rectangle. This is far from the first base, the cuts and every other band. Thus choices at other sites and words of other bands cannot change the response. The first bits, which may depend on several earlier gaps, cannot enter any affected ball.
* Near the base in question, changing the word changes letters only in the three separate intervals of possible deselections, with one extra row allowed after each. These intervals are separated by more than $`2R`$. Thus each affected centre, with the site bit either off or on, uses at most **one** word coordinate. Determine which one, if any, from its fixed patch before reading the word. No row of the computation moves.

Each centre's difference of type indicators is therefore constant or a function of one binary coordinate on the four allowed words. Splitting it into its value at zero and its increment, then summing, gives integer vectors $`V_j`$ for that site satisfying
```math
 \Delta_\tau=V_0+\tau_1 V_1+\tau_2 V_2+\tau_3 V_3,\qquad
 \sum_{\tau}\Delta_\tau=4V_0+2(V_1+V_2+V_3).
```

For fixed compiler there are only finitely many possible tables $`(\Delta_\tau)_\tau`$, uniformly in $s$. Indeed the number of unlabelled types is fixed and each entry is bounded in absolute value by the bound on affected centres. Choose a common table held by $`\Omega(s^2)`$ sites, counting before choosing any words. This accommodates arbitrary absolute differences in digits and the computation. Assign words by **whole bands** so that each word has $`\Omega(s^2)`$ of these sites. For instance, with $N$ such sites, fill each of the first three groups to at least $`N/5`$ using new bands, overshooting each time by at most $`O(s)`$. Give the rest to the fourth group. Choose the same odd $`M=2r+1=\Theta(s^2)`$ sites per group and leave all unused site bits off.

Fix these band words. Denote the inventory with every site off by $`h^0`$ and the individual chosen bits by $`X_{\tau,l}`$. For every actual assignment, the full inventory is
```math
 h^0+\sum_\tau \Delta_\tau\sum_{l=1}^{M}X_{\tau,l} .
```
In fact each centre's type indicator separately is constant or affine in its own single bit. This point permits the formula to be used with separate small laws.

## An integer inventory with no realization

Take the fractional laws independently in each group and $`k=r`$. On any requested set of at most $k$ names read its at most $k$ site bits and return their joint named observations. Consistency follows by restriction, and every positive answer tuple extends by completing the bits arbitrarily. The letters near the fixed corner do not vary.

For every conditioning on up to $`k-1`$ observed names, first refine the event into assignments to the bits read there. Given any such assignment, the conditional expected sum of all type indicators is
```math
 h=h^0+\frac M2\sum_{\tau}\Delta_\tau .
```
Indeed the individual conditional expectations use at most one additional bit each. Group the coefficients of these expectations by site, obtaining the same table for each chosen site. The conditional sum over bits is $`M/2`$ in each group, including the revealed bits. Averaging back gives exactly $h$ for the original event. The vector is integral by the four-word identity. It is nonnegative and sums to $n$ by its interpretation for the empty event.

The histogram counts the isolate once. Ballots are determined by unlabelled types under this guard, since there are at least five nonisolates. The fixed winning set gives ballot sum $`n/2`$ against $h$. Any graph realizing $h$ would therefore be balanced and would have the [true square geometry](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md#after-balance-there-is-exactly-one-square). Every type failing a [local anchor test](markers.md#paths-and-their-vertical-links) has zero count in $h$, since it never occurs at any centre under the laws. Thus $`S(h)`$ must be even. Yet by the changes computed above,
```math
 S(h)=0+\frac M2(0+2+2+2)=3M ,
```
which is odd. This excludes **every** realization, including those using different accepting histories.

Nor can a global distribution on graphs induce these laws. At level at least two, the conditional identity after one observation would imply that each actual type count $`N_T`$ has second moment $`h_T^2`$. Expand one factor into its indicators, conditioning on each respective observation for the other factor. Thus $`N_T=h_T`$ almost surely for every type, a contradiction.

## Failure to couple even when the inventory is attained

Use any one balanced template at the same side with its winning names fixed. Choose $`M=2r+1=\Theta(s^2)`$ disjoint pairs of tails far from the corner, avoiding the corner tail. Give each pair one bit. When the bit is one exchange the names at their two free ends. The underlying graph is unchanged, as are the set of winners, the corner ball and the histogram.

For a fixed queried name, even if it can move, take the union of the radius-$`R`$ neighbourhoods of its at most two possible positions. These use at most $`B=2(3\cdot 2^R-2)`$ swap bits, including its own if it moves. Use the fractional laws with $`k=\lfloor r/B\rfloor`$. Reading the union of the required bits gives consistent named laws. Every positive tuple extends to an actual renaming of the same graph. After any allowed conditioning the unlabelled type indicators at unmoved names are fixed. At the two exchanged names in a pair their sum is fixed, since only the same swap bit determines both unlabelled types. This pairing is valid under conditioning because the conditioning uses at most $`B(k-1)`$ bits and adjoining the individual bit fits. Thus the same integer inventory holds conditionally.

One fixed, unmoved penultimate tail name in each pair sees the corresponding bit by the last neighbour's name. A global coupling would therefore give $M$ ordinary bits with the prescribed singleton and pair laws. Their sum has mean $`M/2`$ and variance zero by the same conditional second moment calculation. This is impossible for an odd $M$. Even a global law on answers with no graph condition would have this problem.

Both constructions work through a positive constant times $n$ for all sufficiently large accepted sides. The full level $n$ trivially suffices for both goals by the [full-outcome argument](returns.md#model-and-cost-convention). Thus the worst-case order for those goals along such sides is linear in $n$, even if a corner is named. This says nothing about the time needed to decide whether **some** balance exists.
