# A one-sided decision test on sparse progressions

BALANCE · [Decision obligation](../../../../../../OBLIGATIONS.md) · candidate for independent review

**Yes for construction.** On every progression in the [second test of the parent](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/orders.md#two-finite-tests), a deterministic algorithm rejects all but $`O(X^{1-\delta})`$ sizes in each dyadic block $`[X,2X)`$. It outputs the remaining sizes as sorted disjoint integer intervals in that same total bit time. It needs no advice, source test or supplied graph. The retained sizes include **both answers** of the previously constructed hard reductions on those progressions.

[Graph criterion and construction](cover.md) · [Direct pure test](pure.md) · [Mixed lower bounds](mixed.md) · [Evidence and replay](evidence.md)

## What the test reads

Use the fixed [stretched sentence](https://github.com/amcnamara/research-complexity/blob/589d3badbb4d5987639004314620ca7bb60839bd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-scale/result.md), a positive even order $`2N=2(cM+h)`$ with $`0\le h\lt c`$, and a fixed integer tolerance $`0\le D\le2c-2`$. A yes witness is one simple undirected graph of maximum degree three. If $b$ singleton markings on those same edges succeed, require $`|2b-2N|\le2D`$. Write $`x=D-(c-1)`$, $`P=2d`$ for the clock's area degree, and fix the residue $`M\equiv r\pmod g`$ from the [area polynomial](cover.md#scope-and-parameters).

The finite compatibility test there charges a damaged rectangle at $M+i$ cells together with $s$ genuine areas. Require that **no compatible count satisfies $`s\ge P`$**. Let $S$ be the maximum count, using zero also for the empty list. For $`q=2D+1`$ one may take

```math
J=(4P)^{2q+1},\qquad \delta=\frac{1}{2J} .
```

The block can measure $M$ or the actual order. One can take the finite union over all qualifying progressions at that tolerance. The algorithm is effective in the fixed parameters. The savings are asymptotic. Even the first usable digit cut can require more than $J$ bits, and the finite table of residues can be very large.

| Part | Enumeration before filtering and merging | Direct test for inclusion without a table of sizes |
|---|---|---|
| Pure sums, including bounded exceptional pieces | $`O((1+\log X)^q X^{1/(4P)})`$ intervals with summed lengths $`O((1+\log X)^q X^{1-1/J})`$ | $`O(1+\log X)`$ bit time |
| Compatible damaged rectangles | $`O((1+\log X)^{3S} X^{1/2+S/(2P)})`$ points, none for an empty list | $`O((1+\log X)^{3S+4}X^{S/(2P)})`$ bit time |

**Pure sums.** A geometric list of digit cuts works even with staggered payload lengths. Mark the two frame ends in each padded index. At an empty gap replace the first long unary field and its continuation by ones. Adding one aligns the result, or gives a single power if the first field was long. The area map sends the aligned terms to multiples of a common power up to a bounded error in scaled units. The remaining powers force a small digit sum in a block of the proposed total. [Checking that block](pure.md#what-the-cut-reveals) avoids enumerating even the short payloads. A short machine and very long data use the second field. The two neighboring cell counts, the shift by two and all allowed bounded pieces fit the error budget.

**Mixed sums.** A free quadratic term need not preserve any such low digits. Enumerating framed shifts still saves a power even at $`S=P-1`$. At a single size the algorithm instead checks a square for each shift. With no compatible positive count, this leaves only a fixed number of square tests, giving direct polynomial time in the binary length. After constructing the union, indexed access also gives polynomial time in the binary length for every $S$.

[The first obstruction](mixed.md#model-and-conclusions) already occurs with $S=1$. With $`K\le X^{1/2-\epsilon}`$ states selected by intervals and residues, $`(1+\log X)^{O(1)}`$ translated-square tests before the first hit cannot yield a cover with a power saving. The proof permits arbitrary behavior after a hit. It also gives matching exponents up to subpower factors for the number of tests at $`S=1,2`$ with $`K\le X^{1/(2P)+o(1)}`$. All positive counts through $P-1$ actually occur as maxima. Unrestricted use of the input digits remains open.

## Where the hard inputs go

The cover is unchanged if we declare **every syntactic frame** accepted, even an invalid machine description. It has exactly the same cost on this arithmetic control. For the mixed lower bound we use actual inputs of a single machine that accepts at once. The number of passing sizes is already $`\Omega(X^{1/2+1/(2P)})`$ for one compatible positive term and $`\Omega(X^{1/2+1/P})`$ for two. No cost of learning a source answer is needed to explain those counts.

Here are parameters on which **all images of the indicated reductions**, including padded rejections, survive the pure test. Write $`c=2B+1`$, $`K_j=F(j+2)`$ and $`f_0=F(0)`$ as in the [fixed accounts](cover.md#scope-and-parameters). The residue column is modulo $g$.

| Tolerance | Remainder and residue | Reduction and mixed counts |
|---|---|---|
| $`0\le D\le c-2`$ | $`h=0,\ r=f_0`$ | [One scheduled area](https://github.com/amcnamara/research-complexity/blob/589d3badbb4d5987639004314620ca7bb60839bd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-scale/result.md#exact-statement). No silent cell fits. This includes exact balance. |
| $`0\le x\lt B`$ | $`h=B,\ r=f_0`$ | [One area at the middle remainder](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/ledger.md). Both $h$ and $c-h$ exceed $x$, excluding rectangles at $M$ and $M+1$ cells. |
| $x=B$ | $`h=B,\ r=2f_0`$ | [The padded pair](https://github.com/amcnamara/research-complexity/blob/c91c16f417267f047e6d7379c0cd4babaa4092a0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-extra/pair.md). The lower count permits at most $s=0$ and the upper would need $`c-h\le x`$. |
| $`x=B+y,\ 1\le y\le B,\ 2y\le T_*`$ | Use the [certified choice](https://github.com/amcnamara/research-complexity/blob/72357104fcc0bbcffa59aeff4a95d4d0a25c9083/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-many/thresholds.md#optimizing-over-all-remainders) of $`h,t`$ and $`r=tf_0`$ | The previous detecting construction excludes every compatible positive count. Its $t-1$ auxiliaries may depend on the input. |

In each row the nominal sum $M$ uses $t$ framed areas with $i=0$, fits the clean vertex and vote conditions upon acceptance, and satisfies $`r\equiv t\pmod L`$. These numerical conditions hold **independently** of acceptance. Thus even the reduced cap in [cover.py](cover.py) keeps $t$, and the pure proof applies to this sum on either answer. There is no need for a rejected input to have any realizing graph. For another example of the scope, at $`x=B+y,\ 0\le y\lt d`$, taking $`h=B-y`$ forces $`s\le2y\lt P`$ at every residue because $`c-h=x+1`$ excludes the upper row. This last observation alone gives no reduction.

Consequently, under the [previous reductions and clock conventions](https://github.com/amcnamara/research-complexity/blob/72357104fcc0bbcffa59aeff4a95d4d0a25c9083/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-many/result.md#consequence-for-the-unrestricted-binary-problem), the language of true orders restricted to the designated progression and cover in each row is still $`\mathrm{NE}`$-complete on canonical binary inputs. Each source maps in polynomial time to one order of linear bit length in the cover. Given the order in binary, test the progression and cover in polynomial bit time since $S=0$ in these rows. Guess the one adjacency table and check every marking in time polynomial in the order, hence singly exponential in its bit length. Deciding only on the promise of inclusion in that cover in polynomial **unary** time is equivalent to $`\mathrm E=\mathrm{NE}`$. The forward direction composes with the same maps, and the reverse uses the binary upper bound and unary conversion. More generally on any qualifying progression a unary polynomial algorithm for the retained promise suffices for the entire progression, by rejecting outside it.

There is a disjoint range. For the compiled counter width $k$ put $`\eta=2k+1`$ and $`s_0=2000d\,4^d`$. At

```math
x=B+y,\qquad y\ge s_0+6\lceil\sqrt{6c\eta}\rceil+10\eta+2 ,
```

the [two previous grids](https://github.com/amcnamara/research-complexity/blob/72357104fcc0bbcffa59aeff4a95d4d0a25c9083/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-many/cover.md#two-ways-to-choose-the-count) give a compatible count $`s\ge s_0`$ for **every** $h$ and $`r=tf_0`$ with $`1\le t\le4c`$. This includes all feasible honest counts. Those progressions fail the sparse hypothesis. Their eventual acceptance uses the earlier analytic sum lemma. The present construction and lower bounds require no such analytic premise. A largest compatible count in $`[P,s_0)`$ is outside both general guarantees.

**Decision remains open.** The construction gives a definite no outside the cover. It leaves the true answer inside unresolved, even on progressions admitting fast direct inclusion. For a sharper mixed test the first open case is a single genuine term with unrestricted input-dependent arithmetic. For exact decision the important case already lies in the pure part. Neither the cardinality saving nor the restricted test lower bound gives a lower bound for arbitrary unary deciders.
