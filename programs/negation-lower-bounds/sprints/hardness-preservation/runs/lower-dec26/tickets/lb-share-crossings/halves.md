# Exact graph pivots at every length using the two halves

**Strengthening of [the ordered trade](trade.md).** At **every sufficiently large length** one increasing deterministic control simultaneously realizes

1. all named pin counts of K3 through total zero weight $`H=\lfloor .501w\rfloor`$, and
2. all graph pivotal counts of K3 for each named edge at every remaining weight.

Both versions of the first crossing trade are possible, still with identical full pins to one another. [The gate bounds (15)](resources.md) still apply. With only requirement 2, there is a polynomial size positive circuit at all these lengths. The extension uses the two specified halves separately. The earlier [one-count allocation](https://github.com/amcnamara/research-complexity/blob/d663d5f3f4f107201ff0c71054ae9a4808260821/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-cutoffs/crossings.md#allocate-the-crossings-to-individual-tree-words) used a subsequence for the full graph assertion.

We prove this by replacing just the numerical allocation of rows in [section 1](trade.md#1-assign-the-crossing-rows). The issue near the middle is that the lowest binomial denomination can require tree words too close to or even beyond an endpoint. A unit supplied by one graph half also contributes to later ranks. We will account for **all** these contributions.

## 1. Ranks and representations

Use $`N=r+Q-1`$ in this file. Write $`P_x`$ for the target number of pivots per graph bit at weight $x$ on those other $N$ bits, counting zeros. We have $`Q-2m\le r\le 2Q`$ with $`m=\mathrm{polylog}(w)`$. Let $`\ell=\lfloor r-.001Q\rfloor`$.

* Assign indices $`0\le x\le N/2`$ with $`x\le\ell`$ from the zero end. Use the prescription of the trade at $`x\le H`$, before its two-version modification.
* For $`x\gt N/2`$ with $`N-x\le\ell`$ assign from the one end, using weights of ones. Do this **last**, deducting earlier contributions.
* If there are uncovered indices then $`\ell\lt N/2`$ and they are exactly $`\ell\lt x\lt N-\ell`$. Process these **central indices** in increasing order from the zero end, after the ordinary zero end and before the one end.

Let $y$ be the chosen index, either $x$ or $`N-x`$, and $h$ a tree weight in that orientation. A tree row with a total graph threshold $`i+1`$ in this orientation supplies $`B_i=\binom{Q-1}i`$ units just at $`y=h+i`$. At the one end the threshold is on acceptance and the corresponding rejection cutoff in zeros is $`Q-i`$. For the main allocation choose the mode
```math
h_0=\left\lfloor (y+1)(r+1)/(N+2)\right\rfloor
```
of $`\binom rh B_{y-h}`$, by adjacent ratios. At ordinary zero indices $`x\gt H`$ use $`h=\max(h_0,H+1)`$. Elsewhere use $`h=h_0`$. The maximum is feasible because $`x\ge H+1`$ in the exceptional case. At a one-end index with a positive request we have $`y\ge E-1`$, $`E=\binom{\lceil w/2\rceil}2`$, by the necessary clique on the accepting side. In particular $`h_0=\Omega(Q)`$ there.

Spend as many copies of $`B_{y-h}`$ as the remaining request permits. Then greedily spend by decreasing index down through zero at ordinary indices and down through $`\kappa=\lceil .01Q\rceil`$ at central indices. At each smaller denomination fewer than $Q$ copies suffice, since the previous remainder is less than the previous denomination and $`B_{i+1}/B_i\le Q-1`$. Each decrease raises the tree weight by one. At the ordinary indices this finishes the request. At central indices we will supply a residual strictly below $`B_\kappa`$.

## 2. Space for the rows

Outside the first $H$ indices every tree weight used by these prescriptions, translated back to zeros, exceeds $H$ and is at distance $`\Omega(Q)`$ from $r$. For the ordinary ends use $`h\le y\le\ell`$ and the lower bounds on the initial $h$ in each orientation. For central indices, if present, we have
```math
Q-o(Q)\le r\le 1.002Q+O(1),\qquad .998Q\le x\le1.002Q
```
eventually. The starting $`h_0`$ and $`x-h_0`$ lie between $`.49Q`$ and $`.51Q`$. The greedy part stops by $`h=x-\kappa\le.992Q`$.

The required fraction of each tree layer for these rows, even summed over all requests, is at most
```math
\exp(-\omega((\ln w)^2)) ,
```
and at most $`\exp(-\Omega(w))`$ at tree zero weights above $100w$. For the polynomial-size greedy remainders this follows by layer size. At a mode the principal fraction is at most $`(N+1)P_x/\binom Nx`$ by convolution. Use [the rarity estimate](https://github.com/amcnamara/research-complexity/blob/d663d5f3f4f107201ff0c71054ae9a4808260821/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-cutoffs/crossings.md#rarity-at-every-index), which does not require the length ratio assumption. For $`x\ge100w`$ the bound $`2^w(1-x/N)^{E-1}`$ already gives the exponential estimate. A tree zero weight greater than $100w$ occurs only with $`x\gt100w`$ for the corresponding pivotal input.

Here is the remaining case where we raise the mode to $`h=H+1`$. We have $`a=x+1\le1.003w`$ eventually since $`r/N\ge1/2-o(1)`$ and $`h_0\le H`$. Put $`d=a-h`$, so $`1\le d\le .502w`$ and the principal denomination is $`B_{d-1}`$. A pivotal input with $s$ missing edges on the rejecting side has $`s\ge w/2`$. Without testing graph rejection the ratio of its entire split to our principal capacity is
```math
\frac{\binom Qs\binom r{a-s}}{\binom rh B_{d-1}}
\le w^{O(1)}\frac{\binom as}{\binom ah}(Q/r)^{s-d} . \qquad (19)
```
Indeed replacing $`B_{d-1}`$ by $`\binom Qd`$ costs $`Q/d`$, and all falling factorials can be replaced by powers up to constant factors.

For $`w/2\le s\le .55w`$ the last power in (19) is at most $`2^{.002w}\exp(o(w))`$. Among $`s\ge w/2`$ the maximizing binomial has index between $`w/2`$ and $`.5015w+1`$, within $`.002w`$ of $h$ eventually. The ratio to $`\binom ah`$ is at most $`e^{.02w}`$ by choosing the positions of the difference, using $`.002\ln(e\cdot1.003/.002)\lt.02`$. But the graph rejection fraction here is at most $`e^{-.38w}`$. Indeed [the matching argument](trade.md#1-assign-the-crossing-rows) applies with matching size at least $`.45w`$. The corresponding log bound divided by $w$ is at most
```math
.1\ln(e\cdot.55/.1)-.9-.1\ln(.1)+o(1)\lt-.38 .
```

For $`s\gt.55w`$ the power in (19) is at most $`\exp(o(w))`$. The binomial ratios $`(a-k)/(k+1)`$ starting at $`k=h`$ are at most $`1.01`$, and from $`k\ge .525w`$ they are below $`.92`$. There are at most $`.025w`$ steps in the first part and at least $`.024w`$ in the second eventually. Thus the log ratio divided by $w$ is bounded above by $`.025\ln(1.01)+.024\ln(.92)\lt-.001`$. Sum the two bounds over the possible $s$. This proves the required exponential slack also at the raised mode.

## 3. A contribution with leading coefficient one

Let $`A=\lfloor Q/2\rfloor`$, $`B=\lceil Q/2\rceil`$ be the two class sizes. At a central index $x$ take the following additional rows **per residual unit**, with weights in zeros.

* Take one row at tree weight $`x-A+1`$ rejecting precisely if **all** positions of the first class are zeros.
* For $`0\le i\le B-A`$ take $`\binom{B-A}i`$ rows of weight $`x-B+1+i`$ testing all positions of the second class in the same way.

These weights lie between $`.49Q`$ and $`.51Q`$ eventually. Each named position of the first class has pivotal generating polynomial $`z^x(1+z)^B`$ from these rows, because all other first-class positions must be zeros while the second class is free. Each position of the second class has polynomial
```math
\sum_{i=0}^{B-A}\binom{B-A}i z^{x+i}(1+z)^A=z^x(1+z)^B . \qquad (20)
```
Thus the contribution is common, is one at $x$ and is zero at all earlier indices. Even when the halves have unequal size this uses at most three rows. The total number of such rows is at most $`3(N+1)B_\kappa`$, exponentially below the layer capacities in this central tree band.

For consistency it remains to check the **later debits**. The sum of all charges from earlier central indices per position at any index is bounded by
```math
(N+1)B_\kappa 2^B\le\exp(.42Q)
```
eventually, since $`.01\ln(e/.01)+(\ln 2)/2\lt .42`$. Such charges occur only at $`.998Q\le y'\le1.503Q`$ in the original zero indexing. Throughout that range
```math
P_{y'}\ge\exp(.53Q) \qquad (21)
```
when the center is needed. In fact fix the edge in a particular clique of size $`\lceil w/2\rceil`$, with only the other edges of that clique present. It is pivotal for the graph and there are $`Q-E`$ zeros among the other edges. Force a tree disagreement by fixing two paths, one all failing seeds and one all passing seeds. This costs only $`O(mj)`$ bits. The required tree zero count is $`y'-(Q-E)`$. On the remaining positions its fraction lies in $`[.245,.755]`$ eventually since $`E/Q\to1/4`$ and $`r/Q`$ lies in the stated central range. Binary entropy with natural logs there is greater than $`.55`$. The binomial coefficient on the remaining $`r-O(mj)`$ positions proves (21).

Consequently the successive residual requests are nonnegative integers. Every later charge from (20) is subtracted before applying that index's own allocation. In particular the one-end allocation starts with enough room for **all** of them. This proves exact matching at every pivotal index, including lengths at which the number of tree bits is less than the number of graph positions.

## 4. Combining the prescriptions

Use the same incomparable row selection as in [the trade](trade.md). No new row has tree weight at most $H$. The capacity bounds in section 2 pay for the path and tags just as there. All rows through $H$ retain the spare block requirement, and only these are needed for the repair. At the larger tree weights each rank can use its single tag pattern with separate consecutive code segments for each graph test. This includes the new single-class tests. On every strict superset force rejection independently of the graph. Consequently (20) gives exactly the graph pivots of those rows. Their later tree counts and incidences are unrestricted.

Use [the exact repairs](repair.md) and either of the [two first allocations](trade.md#2-two-different-first-allocations-with-all-the-same-pin-counts) unchanged. The additional graph tests cost just a conjunction on the specified class, so [the same resource proof](resources.md) applies, including the tag restriction for the lower bound. Omitting the whole repaired tree and retaining only the designated rows and their strict cones gives the claimed polynomial positive circuit for graph pivots alone. Its regular segments and the polynomial list of exceptional rows have the implementation in [section 4](resources.md#4-unchanged-supports-and-designated-rows).

These are actual simultaneous integer constraints. The [persistence test](survival.md) still precludes matching all the later K3 pins by such an antichain of rows, even with both graph counts available.
