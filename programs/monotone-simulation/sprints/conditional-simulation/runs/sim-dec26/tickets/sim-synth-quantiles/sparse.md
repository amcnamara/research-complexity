# An obstruction for empirical tails of clipped comparisons

This gives a negative test for [ordered rounding](paths.md) on the actual native inputs. It applies also to a polynomial list chosen with full knowledge of the labelled inputs as a domain, with arbitrary correlations and new nonnegative weights. No matching hardness is assumed. The lower argument uses only elementary small restrictions of the native bit. An extension to shallow tests uses the earlier switching estimate.

## What the postprocessor observes

Use $`N=\binom V2`$ edges, $`k=\lceil V/2\rceil`$ and the presence of a clique of size $k$. An interval answer or **clip** equals the native bit on a consecutive interval, zero below it and one above. Allow arbitrary positive logic on all of the following as one local feature.

* All weight thresholds and clips of width at most $D$.
* A fixed set of at most $s$ raw edges per feature.

A statistic is a nonnegative weighted sum of features. Use only polynomially many features and statistics altogether. There is no charge restriction on the weights or the positive functions in this negative test. We test a proposed chain [(4)](paths.md#exact-threshold-criterion) for $K$ levels. At each odd address let its test be any increasing Boolean function of the weights, the clips, and at most $b$ prescribed statistics for that address. There may be different statistics at different addresses. Even tests may be **arbitrary positive circuits**. An exact score with these cuts would be such a chain.

In particular, a fixed positive comparison of an empirical score tail with a level decreasing in weight is allowed when each draw's tail bit is a local feature. So is (3) with these tails. If all tails together count toward $b$, this also covers prefix conjunctions or other positive combinations across the addresses. An extra band decoder is covered when it uses the stated clips. Arbitrary off-band false positives of an unguarded circuit would change the observations.

**Theorem.** Suppose $`s\le N^\alpha`$, $`1\le b\le N^\beta`$, for fixed nonnegative exponents with $`\alpha+2\beta\lt1/2`$. For all sufficiently large orders at any fixed polynomial bounds on the number of features, there is no such chain, even promised only on the middle third of the weights, when

```math
K b^2=o(N),\qquad K D=o(N).
\qquad (7)
```

In fact there are alternating words as in (1), each yes followed by a no at least $D$ weights higher with **all** the designated statistics weakly increasing there. Each no is followed, if needed, by a coordinatewise larger yes. The population laws in [LIMIT's test](#which-laws-this-tests) have a separate coupling argument. Population inequalities alone would not exclude deliberate choices of empirical lists.

The receiver here knows each prescribed group of statistics in advance. [RANK's obstruction at 34a6af5b2](https://github.com/amcnamara/research-complexity/blob/34a6af5b2fa174b10a24cb083f7be0ef3b6746e9/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-hubs/result.md) handles certificates selected at an input from an entire polynomial pool of comparisons on bounded-arity features. Our claim allows larger supports and all clips but fixes the statistics per address.

## One column for all the statistics

Take an $h$ by $h$ array of flags. For each $`z\in\{0,\ldots,h-1\}`$ use two settings.

* $`X_z`$ has just the entries $`(i,i+z\bmod h)`$ high, a perfect matching.
* $`Y_z`$ has all entries outside row $z$ high, hence no perfect matching.

Consider $b$ nonnegative sums of increasing Boolean features on at most $r$ flags each. If $`h\ge2br`$, there exists one $z$ with **no drop in any sum** from $`X_z`$ to $`Y_z`$.

Indeed each nonconstant feature equals zero on the empty array and one on the full array. Each flag is high in just one $`X_z`$ and low in just one $`Y_z`$. A union bound gives at most $r$ acceptances among the first settings and at most $r$ rejections among the second. Subtract the constant terms of a sum and scale its remaining weights to sum to one. Skip sums without positive remaining mass. Write $`A(z),B(z)`$ for the two values of such a normalized sum. Its nonnegative cost $`A(z)+1-B(z)`$ totals at most $`2r`$ over $z$. The combined cost of all the sums is therefore at most $h$. Some column has cost at most one, excluding even one strict drop there. This argument is deterministic and works with arbitrary repeats.

Both restrictions matter for this step. The $h$ sums giving each separate row count cannot all be preserved. A single sum of $h$ row ORs, each of arity $h$, always falls. Neither example claims an exact rank.

## Placement in the middle third

Use the [native selector at 5d1ccff69](https://github.com/amcnamara/research-complexity/blob/5d1ccff69f6fcab1de43f0f854a6f3cd1ed408cc/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-density/stars.md#one-finite-restriction), with all $`h^2`$ possible flags. Below $r$ is a sufficiently large **constant**, $`h=2br\ge4`$. Put

```math
a=\lfloor V/64\rfloor,\quad
u=\lfloor V/(64h^2)\rfloor,\quad
f=k-h-1 .
```

There are $a$ independent selectors, $u$ panels of $`h^2`$ leaves each labelled by the flag positions, and $f$ mutually adjacent fillers joined to every selector and leaf. Leaves are joined only within a panel when their row and column both differ. One selector's edges to a panel give the entire flag array of one slot. All $au$ slots are edge disjoint. A clique of size $k$ requires all fillers, one selector and $h$ leaves. Those leaves must be in one panel and give a perfect matching at that selector. The converse is immediate.

In two separate components put a fixed clique on $`\lfloor V/3\rfloor`$ vertices and a supply of optional edges on $`\lfloor V/10\rfloor`$ vertices. Other vertices are isolated. Neither component reaches $k$. This fits since the first component has at most $`(1/2+1/32+o(1))V`$ vertices. The two fixed cliques have at least $`(1/4+1/9-o(1))N`$ edges together. Even the complete components would have at most $`((1/2+1/32)^2+1/9+1/100+o(1))N`$ edges. Thus all settings are central. As $`h^2=o(V)`$, eventually $`au\ge N/(8192h^2)\ge K`$, and the supply contains at least $`N/200\ge KD`$ edges.

**One labelling.** Under a random permutation of the vertices any fixed feature mentions at most $`2N^\alpha`$ vertices through its raw edges. All flags of a slot touch a common selector. More than $r$ of them in the support requires at least $`r+2`$ common vertices between the support and this set of $`h^2+1`$ vertices. By sampling without replacement this has probability at most

```math
\binom{h^2+1}{r+2}
\left(\frac{2N^\alpha}{V}\right)^{r+2}
\le O_r(1) N^{-(1/2-\alpha-2\beta)(r+2)} .
\qquad (8)
```

Choose $r$ large enough for the union over all slots and features. One labelling works throughout. Sharing leaves or selectors does not affect the union bound.

**Construct the tuple.** Start with zero arrays everywhere. At step $j$ keep the preceding no arrays unchanged and use the next slot for $`X_z`$ and $`Y_z`$ respectively. Turn on another $D$ optional edges in going to the no. The weight rises by $`D+h^2-2h\ge D`$, independent of $z$. At a yes of weight $w$ a clip starting at $l$ passes exactly for $`w\ge l`$. At the later no of weight $c$ it passes for $`c\ge l+d`$ if the clip has width $d$. Every formerly passing clip therefore passes, including at equality. The same holds for weight thresholds.

In each feature freeze these global inputs and the optional edges at the earlier values. This gives an increasing function of at most $r$ active flags by (8). The function equals the actual feature for the yes and is no larger than the actual feature for the no. Apply the column argument to the $b$ sums for that address to choose one $z$. This completes that link. The next yes only raises bits by activating a fresh slot. All these choices are witnesses to the failure of the proposed tests. They are made after the tests are fixed. By (4) truth would now propagate all the way to the final zero.

## Shallow tests with arbitrary fan-in

There is a useful variant of (7) for features computed by polynomial-size positive AND and OR circuits of any common fixed depth $g$ over raw edges and the weight and clip inputs. The depth here ignores the implementation of the clips, which may be deep. Assume the total number of gates and features is polynomial and fix $`0\lt\lambda\lt1`$. The same obstruction holds for

```math
K b^2=o(N^{1-\lambda}),\qquad KD=o(N^{1-\lambda}),
\qquad b\le (N^{1-\lambda})^\beta,\quad \beta\lt1/4 .
\qquad (9)
```

Here is the reduction, using [LIMIT's finite switching estimate (5)](https://github.com/amcnamara/research-complexity/blob/9a99866c5e800af2857eca8ea9f3e911494447ee/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-shallow/switching.md#a-finite-estimate) and [pool embedding](https://github.com/amcnamara/research-complexity/blob/9a99866c5e800af2857eca8ea9f3e911494447ee/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-shallow/pool.md#embedding). For the method see [Chen and Flum v1, Lemmas 4.4–4.5](https://arxiv.org/pdf/1606.08014v1#page=14). This application needs no pointwise advantage premise.

1. Put $`B=\lfloor V/4\rfloor`$, $`v=\lfloor B V^{-\lambda}\rfloor`$. Join $`\lceil V/2\rceil-\lceil v/2\rceil`$ clique vertices to a pool of order $B$, isolating the rest. Leave a uniform $v$ vertices of the pool live, filling all other pool edges independently at density $`1/8`$. Every setting is central in the larger graph. With probability $`1-o(1)`$, every exterior pool vertex has at most $`v/3`$ neighbours among live vertices and the exterior clique number is at most $`v/8`$, by the cited estimates since $v$ grows as a power. Thus the larger answer on the entire live cube is exactly the native answer at order $v$. Weight is translated by a constant.
2. Substitute the global inputs of each feature at every possible pair of weight and provisional answer. This gives only $`2(N+1)`$ settings per feature, with at most $`V^A`$ gates total for some fixed $A$. In the pool thin the vertex set at level $i$ to $`\lfloor BV^{-i\lambda/g}\rfloor`$, assigning newly exposed edges at density $`1/8`$. The last restriction has exactly the law in step 1. Choose a constant integer $`l\ge2`$ with $`l\lambda/g\gt A+2`$. At each level, given the earlier simplifications, the children have trees of vertex depth at most $l$. List accepting paths for DNF and rejecting paths for CNF. Each term or clause involves at most $l$ vertices, so an OR or AND at the current level admits the respective form. The cited failure bound per gate is at most $`2^{16l^2}(4V^{-\lambda/g})^l`$. A union bound gives simultaneous simplification with failure $`o(1)`$. Each final tree sees only constantly many variables since a path queries at most $`\binom l2`$ distinct edges.
3. Fix one successful restriction. In the smaller graph use (8) on the raw supports of **all** the substituted features, now of constant size. There are polynomially many in $`\binom v2=\Theta(N^{1-\lambda})`$. At a particular yes-to-no step use the functions with the global inputs set at the earlier yes. They are increasing in the remaining raw bits, and the global inputs only go up at the no. This is exactly the comparison needed by the column proof. It is unnecessary to take a union of the supports over all provisional weights before applying (8).

This variant requires a polynomial total size list for the shallow descriptions. With polynomial mean description cost, the simultaneous sampling used in [(5) of the ordered test](paths.md#compiling-an-inverse-polynomial-gap) can also cap that total by including it in the sampled charge.

## Which laws this tests

**Synthetic count.** In [LIMIT at dc9018452, (7)–(11)](https://github.com/amcnamara/research-complexity/blob/dc9018452b80c90e65647525126fa18dd97fe2f2/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-adaptive/calibration.md#comparison-with-a-synthetic-count) use $K$ here for the number of ranks, one more than the number of internal thresholds there. Each draw has rank $R$ a bucket of the sampled count and final bit $Y$ one chosen clip at its bucket. Each cut of $`J=2R+Y`$ is positive. At an odd address $`2j+1`$ take

```math
[R\ge j+1]\lor([R\ge j]\land Y_j),
\qquad (10)
```

where $`Y_j`$ is the clip at bucket $j$. A draw uses at most $`64(K-1)^2`$ raw positions in addition to weight and clips. All comparisons fit the paid counting and clip circuits in that construction, with polynomial overhead. For polylogarithmic $K,D$, (7) defeats even a positive rule using **all** empirical tails, $`b=2K-1`$. It also defeats any fixed polylogarithmic number of reweighted groups per address. This includes conditioning on draws by fixed external events and retaining their tail means as statistics.

There is an even simpler **population** obstruction. For each fixed word the raw sample is binomial with parameter its relative weight. Couple these counts at two weights by the same uniform numbers, using the same offsets, marks and modes. The bucket can only rise. Comparing a yes at $w$ to a no at $`w+D`$, a common bucket and clip starting at $l$ give the identical tests $`[w\ge l]=[w+D\ge l+D]`$, including ties and the sentinel choices. A strictly larger bucket raises the score regardless of parity. From a no to a yes of equal or greater weight the score also cannot drop. Thus all population tails are ordered along these comparisons. The coupling pairs marginal laws. It need not use the same labelled sample positions at the two words.

**Fresh groups.** [LIMIT's later full-cube law (2)–(5)](https://github.com/amcnamara/research-complexity/blob/28671e5f1665534ec0cc6654c357d9a27845a4c8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-advantage/groups.md#compare-at-the-selected-index) uses $`q=\lfloor\log_2 N\rfloor`$ NOTs and achieves signed advantage of order $`(\log N)^{3/2}/N`$ assuming eventual ordinary polynomial size. Its actual transcript can be compressed for this test. Write $T$ for the preliminary bucket with $L$ possible values starting at zero. There are $u$ fresh tests. Both $L$ and $u$ are of order $`\log N`$. Let $`X_j`$ count the fresh yes answers at the index used for $`T=j`$. On a fixed draw the final clip is determined by $`T,X_T`$. Use

```math
R=(u+1)T+X_T,\qquad K=L(u+1),\qquad
[R\ge (u+1)j+i]=[T\ge j+1]\lor([T\ge j]\land [X_j\ge i]).
\qquad (11)
```

This equality holds for $`0\le i\le u`$ and $`0\le j\lt L`$. The preliminary comparisons are the nested tests of the initial family. Expanding the fresh count threshold as a DNF on $`u=O(\log N)`$ tests costs at most $`O((u+1)2^u)`$ binary gates in addition to the tests. Thus (10)–(11) give a polynomial total size table of nested positive cuts, with constant depth above the clips. All the layer answers together cost at most $`2(N+1)A+O(N^3)`$ from ordinary size $A$. There is no change in any draw's answer. The claim concerns cuts and does not retain depth two for a new NOT decoder.

Consequently (9) applies with $`b=2K-1`$, even with all compressed empirical tails available. The population argument also applies. Couple the preliminary index by its stochastically increasing tails $`s_j(w)`$ in the cited construction. If indices agree, couple the conditional fresh binomials in increasing order at that index and reuse the independent marks and modes. If indices differ, their order already determines the score order. This proves dominance without replacing a conditional distribution by an unconditional one. An ordered tuple exists by the central placement above.

The obstruction for this law is at the **compressed** capacity $`\Theta(\log^2 N)`$. The full binary transcript allowance $`2^q`$ is of order $N$, where the ordinary-size assumption already permits that many levels by fixed-width bands. No statement here rules out a different rank at that allowance, unrestricted positive continuations, a rule inspecting individual wires outside the prescribed statistics, or a new high-accuracy law. The result also makes no claim against a general use of the parity bit, which is not increasing as a function of the score.

## Verification

Run from the ticket directory for Python. The Lean check uses the sibling Mathlib project pinned to `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
python3 -B sparse.py
sourceFile="$PWD/Sparse.lean"
(cd ../../../../../../../../../math && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$sourceFile")
```

[Finite checks](sparse.py) include 707,036 flag supports, 384 simultaneous weighted families, 73,440 clipped comparisons and 189 size choices. [Sparse.lean](Sparse.lean) checks the normalized cost sum, the simultaneous choice of a column, clip spacing and lexicographic increase. Four axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. The combinatorics of the array and graph, restrictions, probability and implementation bounds are hand deductions. The shallow extension uses the stated switching estimate. Independent review is open.
