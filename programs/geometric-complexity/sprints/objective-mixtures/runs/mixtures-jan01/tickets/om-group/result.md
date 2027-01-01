# What common translations can charge

**GROUP · Candidate handback for [slack](../../../../../../OBLIGATIONS.md).** The polynomial-budget question has a conditional answer. If polynomial mixture tables exist, a polynomial table can avoid every efficient raw grouping with a fixed target gap on binary words. Moreover its hardest single optimizer region can have **exactly ordinary rank**. The [unrestricted sprint verdict](../../../../SPRINT.md) stays open. No inexpensive starting solution, lower bound beyond the counting order or converse to all objectives follows.

## What holds without an existence premise

1. [Model and addition checks](model.md) cover the direct prices, the common winner, the one-way transfer, the fixed-order comparison and the signed kernel correction. There is no inherited full-pair floor for $B$. Adding $`\tau(C_n+Q)`$ to the negative body and the same amount to the positive one can cost up to $`a+2c`$ for original lifts of costs $`a,c`$. For any fixed rows and incidences it multiplies the best common negative loss by $`1+\tau`$. In the mixture test, scaling $Q$ alone never increases the joint width. This distinction concerns actual supports.
2. [Localization, (17)–(21)](slice.md) takes any single negative body. After a large enough dilation, adding an arbitrarily small preassigned multiple of any one convex joint column to all columns reduces the required width to at most the negative lift cost plus the maximum target rank in one optimizer region plus one. The order of shift and dilation matters.
3. [Sparse rows, (9)](sparse.md) and [unbounded misses, (22)–(26)](cap.md) charge the sum of group widths. On $h$-subsets of $m$ labels let misses cost at least one. Choose a uniform row, include each off-row label independently with probability $`1/4`$ and add one uniform row label. If this hit costs at most $`1-\epsilon`$ in expectation and $`q=\lfloor m/h\rfloor`$ satisfies $`q\epsilon\ge128`$, then for group widths at most $b$,

```math
            \ln\big(2(2+h\log_2 q)^3 Lb\big)
            \ \ge\ h\epsilon\left(\ln(q\epsilon/128)+1/2\right).
```

In particular $`h=4`$, $`\epsilon=3/4`$ and $`m=\Theta(n)`$ would give $`Lb=\Omega(n^3/\ln^3 n)`$. The hypothesis requires one fixed column within each group. The bound does not supply these columns.

## What a redesign can defeat

Suppose an arbitrary real starting table has negative price $a$ and joint width $b$. Put $`s=a+b+D+3`$ and $`d=\mathrm{rank}(G)\le D`$. The following conclusions permit a new body and dictionary at total cost $`O(a+b s^2\log s)`$ for fixed gap. They allow all mixture rows, all words and all translated vertices, ties, losses, changes of optimizer and unbounded original fibers.

* [Word order, (27)–(30)](ratio.md) and [removing the input precision premise, (31)–(32)](redesign.md) force at least $`\binom m{\lfloor m/2\rfloor+1}`$ groups for binary target columns on every cube, with target misses at least one, target single hits at most $`1-\epsilon`$ and actual negative hit loss bounded by any finite allowance fixed before redesign. Scales may vary by row. The order proof separates intersecting incomparable rows. Two rows already show why that proof cannot allow arbitrary convex target points.
* [Exact local rank, (33)](local.md) gives maximum single-region width $d$ and translated slice width at most $`d+1`$. The hard step is [the basis expansion](local.md#a-basis-with-nonnegative-coefficients-on-the-region). It eliminates signed coefficients on successive blocks without paying for repeated dimensions. This lets even arbitrary convex target columns in a group use at most $`d+1`$ factors after any preassigned positive row surcharge when they have a common near optimizer.
* At zero target hit loss there is a direct count for convex target points too. With misses at least one and a finite prescribed negative hit allowance, split groups by one chosen label in the row, using the corresponding singleton column as anchor. With one sufficiently large final scale, [drop the losing mixture components](ratio.md#uniform-passage-to-near-winners) for the chosen common vertex on the redesigned body. The removed target loss is at most half the row scale at **every** word, hence also at every convex point. Single hits remain zero and misses remain positive. The retained rows, up to scaling, belong to one optimizer cell per subgroup, of width at most $d$. Add the empty logical row with one factor. The [disjoint rectangle count](group.md#paying-for-all-groups) now gives $`mLd+1\ge(3/2)^m`$.

These obstructions address the price of **avoiding** the proposed witness, conditional on the initial table. A lower bound on all solutions might still show that premise false. If a negative translation can itself pay for a miss, the rank comparison has to charge its lift too. No claim excludes that case by the target gap alone. The polynomial redesign can exceed a stricter budget. The final dilation keeps the resulting price bound. Neither argument certifies the same comparison after recomputing supports on a tightened domain.

## Controls and next decision

At the smaller addition price $`O(D\log D)`$ the [pair-order test](group.md) applies to any starting negative body. It obstructs [short injective encodings](cliques.md), [group-specific collisions](collisions.md) and [positive shifts](shifted.md) in their stated regimes. Complementary copies escape the pair order alone, and that example's positive width is exponential.

The conditional obstruction shows that a universal proof of excess local rank at every polynomial budget would already rule out every polynomial table by (33). Reopen this line for a strict cost-preserving argument, a common witness after a justified change of support, or a charge for using **one** dictionary on different cells that cannot be assigned to one region. A proof that merely finds a large number of optimizer regions does not meet that condition.

All ten finite checks and the six pinned Lean files ran successfully. The 24 axiom reports list only `propext`, `Classical.choice` and `Quot.sound`. They cover selected ingredients specified in the linked notes. The rank and redesign theorems are author arguments awaiting independent review. Source coverage and priority limitations are recorded with each claim. This record uses only the fixed-winner family and structural comparisons.
