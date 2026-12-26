# How much can the law change on the same input?

Use the [gate and probability conventions](three.md#prices-and-guarantees). All results here are for one fixed function on its own coordinates unless a block product is explicitly specified. Put $`0\lt\epsilon\le1/3`$. An external law need not be generated from a bounded number of fair bits.

## From strictly above two thirds to four equal draws

Suppose a one-NOT law for a bit $f$ succeeds with probability at least $`2/3+\epsilon`$ at each input. Let $U$ be the mean guard and $Y$ the probability of output one. Consider the integer $`v=\min(2,\lfloor3U\rfloor)`$. The five nontrivial cuts of $`2v+f`$ are positive comparisons. The even cut at $2j$ is $`[3U\ge j]`$ for $`j=1,2`$. For $`j=0,1,2`$ the odd cut at $`2j+1`$ is

```math
\bigl([j\lt2]\land[3U\ge j+1]\bigr)
\lor\bigl([3U\ge j]\land[3(U+Y)\gt j+2]\bigr). \qquad (4)
```

Only $`v=j`$ needs checking. Then $`j\le3U\le j+1`$, including $`U=1`$ in the last cell. On winners $`3Y\gt2`$ and on losers $`3Y\lt1`$. At equality in the original success guarantee the strict test could reject a winner with $`U=0,Y=2/3`$. A weak test could accept a loser with $`U=1,Y=1/3`$. At $`j=2`$ the first disjunct must switch off even if $`U=1`$.

The [four rows on six score positions](three.md#two-cuts-per-draw) now give pointwise success at least $`3/4`$ on this **same** $f$, with four equal choices and at most one NOT per draw. There are two useful ways to price the comparisons.

1. **Mean size with a margin.** For $n$ raw bits and mean gate count $u$, take $`J=\lceil4(n+1)/\epsilon^2\rceil`$ independent samples. By [Hoeffding](https://doi.org/10.1080/01621459.1963.10500830) the probability that empirical success is at most two thirds anywhere is at most $`2^n\exp(-2J\epsilon^2)\lt1/4`$. The chance of total size above $`4J(u+1)`$ is at most a quarter by Markov. Use a single list avoiding both events for all words. Apply (4) to its empirical fractions. Count the guards and the two positive cuts per row in [(1)](three.md#two-cuts-per-draw) with two shared sorting networks. A comparator uses OR and AND. [Batcher's construction](https://doi.org/10.1145/1468075.1468121) sorts $k$ bits at $`O(k\log^2(2k))`$ binary cost. A short proof is in the [counting review](https://github.com/amcnamara/research-complexity/blob/2f90744cff7ffeb096ca9557e533aaa64c9429f3/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-dyadic/review.md#the-error-budget-on-completed-prefixes). The maximum size per new draw is
```math
O\bigl(J(u+1+\log^2(2J))\bigr). \qquad (5)
```

2. **Small support with any strict improvement.** On $t$ atoms of sizes $`u_i`$ the cost per new draw is
```math
O\left(\sum_i(u_i+1)+t^2\log^3(2t)\right). \qquad (6)
```

Each of the constantly many comparisons is a nonnegative weighted threshold on at most $2t$ bits. This uses the [weighted construction, equation (7)](https://github.com/amcnamara/research-complexity/blob/beb89e357aac099794c7f572a173fb3024c848a6/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-dyadic/price.md#number-of-distinct-circuits) without requiring a failure to split into thirds. For clarity, on the finite Boolean cube move the threshold between the two classes and scale to unit margin. Minimize the sum of weights and threshold subject to those weak linear inequalities and nonnegativity. A nonempty bounded objective sublevel set gives an optimum at a vertex. Clearing determinants of an independent tight system yields integers of $`O(t\log(2t))`$ bits. Constant tests are free. For a power of two larger than the weights and positive threshold, add the difference between that power and threshold as a constant. Process columns low to high, sorting the participating bits and unary incoming carry plus the constant bit and keeping every second output as the next unary carry. Each column has $`O(t)`$ wires, and the first carry beyond the last column tests the threshold. This is the positive threshold method of [Beimel and Weinreb, section 2](https://www.cs.bgu.ac.il/~beimel/Papers/monoCCC.pdf#page=3). Coefficient computation is nonuniform.

Thus on one family a polynomial mean bound with inverse polynomial improvement, a polynomial maximum bound with an inverse polynomial improvement, a polynomial maximum bound with polynomial support and any strictly positive improvement, and cheap four equal choices at $`3/4`$ all give the same polynomial feasibility test. Equivalently the rank $v$ may be chosen in $`\{0,1,2\}`$ with polynomial size for each positive cut of $`2v+f`$. No exact source is needed for these implications. The new law may change every guard and draw.

## The second threshold and the two-copy test

If instead success is at least $`3/4+\eta`$ with $`\eta\gt0`$, formulas of the same cost give **one exact NOT** on $f$, using (5) with $`\eta`$ in place of $`\epsilon`$ or (6). The circuit is

```math
[4(U+Y)\gt5]\lor
\bigl([4(U+Y)\gt3]\land\neg[2U\ge1]\bigr).
```

For $`U\lt1/2`$ compare to three, for $`U\ge1/2`$ compare to five. The separation follows from $`4Y\gt3`$ or $`4Y\lt1`$. For the sampling version retain empirical success strictly above $`3/4`$.

At exactly $`3/4`$, take $`f=h(x)\lor h(y)`$ on **two independent** copies of a nonconstant increasing one-NOT bit. It already has the four cheap rows. Yet every exact one-NOT design $`Z(x,y,\neg G(x,y))`$ with positive $G,Z$ yields a positive circuit for $h$ at no increase even in the binary count. If some losing $x$ forces $`G(x,0)=1`$, fix that $x$ and use $`Z(x,y,0)`$. Otherwise use $`Z(x,0,1)`$ alone. It dominates the required answer on winners and agrees on losers since the guard there is low. This is [Cruz, TR26-361](https://eccc.weizmann.ac.il/report/2026/361/), also credited in [Thompson, Lemma 5](https://zenodo.org/records/25165298/files/Negation_Bounds_for_CLIQUE_via_Edge_Packing.pdf#page=3). The [finite last-step observation](https://github.com/amcnamara/research-complexity/blob/b4385c1209b7d3051dc11fcb9ba0966f629b1557/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native/panels.md#removing-nots-and-rounding-the-bound) saves the final OR in [the earlier version](https://github.com/amcnamara/research-complexity/blob/9bbeb20b9cd583d9cb1d756310e1e899942d569c/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-success/deletion.md#consequences-under-full-redesign).

So improving the success on a single bit to $`3/4`$ is different from extracting an exact one-NOT circuit by these formulas. A general polynomial implication at that endpoint for eligible increasing families would itself settle last-NOT removal. There is no unconditional increasing separation here. Odd weight on five bits has two falls along a chain and admits the four rows using the weight as score. It witnesses failure of exact one-NOT recovery outside the increasing promise only. At the earlier endpoint odd weight on seven bits analogously has three falls. Each one-NOT draw can fall at most once along a chain, so the sum of expected decreases on the three descending pairs is at most one. Success strictly above two thirds would exceed one. This is the [probabilistic inversion argument of Morizumi, Theorem 2](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1799-13.pdf#page=2).

## Three or four atoms at arbitrarily small excess

Fix the three-copy bit $`F=h(x_1)\lor h(x_2)\lor h(x_3)`$, and put $`M=S_0(h)`$. Write $u$ for the mean and $b$ for the largest size of a one-NOT law at $`2/3+\epsilon`$. For any exact one-NOT row computing $F$, fixing one block low and applying Cruz gives size at least $M$.

* At most three atoms force $`u\ge M/3`$ and $`b\ge M`$. An atom of mass at least one third cannot err anywhere.
* At most four atoms force
```math
8b+72\ge M,\qquad
u\ge\min\left\{\frac M4,\frac{3\epsilon}{2}(M-72)\right\}. \qquad (7)
```

For (7), if the largest mass exceeds $`1/3-\epsilon`$, its circuit is exact and contributes at least $`M/4`$ to the mean. Otherwise all four atoms are necessary. Each has mass at least $`3\epsilon`$ since the other three have total mass at most $`1-3\epsilon`$. Any two have combined mass at least $`1/3+2\epsilon`$, so at most one circuit errs on any input. Reweight them uniformly. Apply the [losing-prefix restriction](three.md#extracting-one-positive-law) to these four rows. In counts the total guard starts at $l$ on the selected slice and rises by at most one on a loser. At least three outputs are one on winners and at most one on losers. Count the eight positive bits (1) and accept at $`l+3`$. This costs at most $`2\sum_i u_i+72`$ gates, since the eight-bit prefix table uses at most 72. A dummy guard costs nothing. Now $`\sum_i u_i\le4b`$ and $`u\ge3\epsilon\sum_i u_i`$.

Conversely mix the three baseline rows at $`2/3`$ with an exact positive implementation of $F$ of mass $`3\epsilon`$. The [baseline](https://github.com/amcnamara/research-complexity/blob/44f132c6f902884f8996470037ebf15b0f01abe0/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-success/deletion.md#a-constant-independent-of-the-source-budget) costs at most $`3S_2(F)+3`$ per draw. This gives success at least $`2/3+\epsilon`$ with at most four atoms and

```math
u\le(1-3\epsilon)(3S_2(F)+3)+3\epsilon(3M+2). \qquad (8)
```

Thus for $`0\lt\epsilon\le1/12`$ the dependence on $`\epsilon M`$ in the mean is attained up to constants and the baseline price, whereas the maximum must still pay order $M$ for large $M$. Even with tiny slack, redesigning all four circuits does not avoid (7).

## If only strictness is required

For **every** increasing $f$ with a two-NOT source, even the maximum price is small for some strictly positive excess if support is unrestricted. Start with the three baseline rows. Independently choose a uniform word $z$. If $`f(z)=1`$, OR into the draw the AND of the input bits high in $z$. If $`f(z)=0`$, AND into it the OR of the bits low in $z$. The empty operations are constants. Monotonicity makes each correction sound, and $`z=x`$ always corrects an error at $x$. Thus success is at least $`2/3+2^{-n}/3`$, with at most $n+1$ extra gates and no extra NOT. This is a two-sided variant of the [positive-cover repair](https://github.com/amcnamara/research-complexity/blob/beb89e357aac099794c7f572a173fb3024c848a6/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-dyadic/coins.md#a-finite-construction-for-increasing-targets). The support may be exponential. For **mean** size, a rare exact positive DNF as in (8) already gives some strictly positive excess with four atoms for every such $f$.

These unconditional constructions make bare strictness automatic in those models. They do not turn a vanishingly small excess into an inverse polynomial one. With polynomial maximum and polynomial support the weighted bound (6) does give that conversion.

## Replay

[Support.lean](Support.lean) checks the integer mass bounds, four-vote cut and exact one-NOT formula at the second threshold. Its printed dependencies are contained in `propext`, `Classical.choice` and `Quot.sound`. [cells.py](cells.py) passed 62,458 strict cell and four-row cases, 47,328 tests of the exact formula, 17,550 sorted four-atom mass profiles and all 20 increasing three-bit tables for the sound corrections. The constructions and cost bounds for actual weighted DAGs are hand arguments.

```sh
~/.elan/bin/lean +leanprover/lean4:v4.19.0 -t0 -DwarningAsError=true Support.lean
python3 -B cells.py
```
