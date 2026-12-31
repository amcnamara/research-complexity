# How much rank can a single product carry?

**Structural lower bound on the load per product.** This tests whether the nearly full error ranks in [the single-orbit proof](orbit.md) at `ce7de4c28d5359c0dbce3904b85d8ce4d6e9e084` can be charged repeatedly. A single admissible product must be allowed to carry a large part of the proposed charge. This rules out a cubic certificate by the rank method below, even for a joint linear test combining the entire finite menus at every size that can yield nearly full rank. The unrestricted [slack question](../../../../../../OBLIGATIONS.md) remains open.

## The method being tested

Let $X$ denote the full nonnegative matrix $`[S\mid T]`$ of the sprint. Keep the actual price rows, including any extras, and all columns indexed by word and translation. Use the $m$ groups of size $d$ and the spare pairs from [Section 1](orbit.md#1-tests-and-quantifiers). Factorizations can be chosen after seeing these rows. Equal price vectors have **one** row throughout.

Let $`\mathcal D`$ collect the mixed observations. For each placement and parameter tuple take the alternating four switched rows from [Section 2](orbit.md#2-what-the-switches-read) and column differences among one-per-group words with every unused bit zero. Within a difference use a common translation, with **any** index allowed. It suffices that the column weights sum to zero within each index. Allow all choices of references. Include all these observations together if desired. Subsequent linear operations include the signed normalization of (4).

Take any finite list of real linear maps $`L_i`$ from the observations to matrices of arbitrary sizes and any weights $`\lambda_i\ge0`$. Write

```math
 \begin{aligned}
  V(Y)&=\sum_i \lambda_i\,\mathrm{rank}\, L_i(\mathcal D Y),\\[0pt]
  B_*&=\max_{u,v\ge0,\ uv^\top\le X} V(uv^\top).
 \end{aligned}                                                       \qquad (8)
```

This includes judging separate ranks, weighted entries, projections chosen after seeing the bodies, and a single large rank after mixing placements. The maximum exists since each rank takes finitely many values. Every term of any nonnegative factorization is admissible. Subadditivity gives $`V(X)\le r B_*`$ for width $r$. The method seeks to make $`V(X)`$ large while keeping the worst individual allowance small.

**Result.** Allow different sizes $d$ in the same map. For each size take the whole finite menu from the single-orbit proof with $`s_d\le\lfloor n/2\rfloor`$ placements and any references. Let $J$ count the distinct word weights $`m=\lfloor(n-2)/d\rfloor`$. Represent a primary placement as a string of group names and unused symbols. Let $`\Delta_d`$ count ordered pairs of distinct placements at size $d$ whose strings differ in at most eight positions. Then

```math
 \boxed{\displaystyle
 V(X) \le B_*\left[J\left(n^2+\binom n2\right)+2\sum_d\Delta_d\right].} \qquad (9)
```

The factor is $`O(n^2)`$ at any fixed choice of size, even one depending on $n$. Since $`J\le 2\sqrt n`$ by splitting at $`d=\sqrt n`$, the factor is $`o(n^3)`$ whenever $`\sum_d\Delta_d=o(n^3)`$. This holds for **any** $`o(n)`$ choices of sizes, including a joint map on all the sizes $`2\le d\le d_{\max}(n)=o(n)`$. In particular this covers the whole regime where the mixed rank $N$ can approach $D$. Indeed $`N/D\le 1-1/m`$. Even testing linearly many sizes would require quadratically many nearby placement pairs on average to escape this obstruction.

If each $`L_i`$ only uses one placement, the stronger $`V(X)\le J\binom n2 B_*`$ holds even for **arbitrarily many** placements, overlapping spare pairs and different prices. These bounds are independent of the number of parameter tuples.

Thus every positive attempted score needs a product of load at least the score divided by the displayed factor. The claim concerns allowances certified separately on all dominated products. It makes no assertion that a maximizing product occurs in the same small factorization as any other product.

## 1. A common strict rectangle for each pair of deleted labels

For two labels $`e=\{a,b\}`$ consider all switched prices leaving both unused and all translated columns whose word has exactly $m$ ones and selects both labels. For each such entry the word has at most $`m-2`$ selected active bits. It violates the one-per-group condition, hence its correlation slack is strictly positive by (2) of the single-orbit proof. The translation adds a nonnegative slack. These strict rectangles use no condition on the optimizer of the addition.

We will use the following consequence for any one such rectangle and any subset of its rows and columns. For **signed** vectors $`u,v`$ supported there,

```math
                          V(uv^\top)\le B_* .                         \qquad (10)
```

Indeed for each map choose a minor attaining its maximum possible rank on products supported there. Its determinant is a nonzero polynomial in the two lists of entries. Omit maps with zero maximum. The product of the remaining polynomials cannot vanish on an open positive box. Choose one point there and scale the product down to fit all the finitely many strictly positive entries of $X$. Zero outside the rectangle also satisfies domination, including on all other challenged prices and the entire negative block. The ranks are unchanged by positive scaling. This **same** admissible product attains every individual maximum. The argument also works for a sublist of the maps with its original weights.

## 2. The local rank charge

At a placement with primary group names $`i,j`$, let $`a,b`$ be the active labels moved into the two unused positions. On the tested word the switched counts are $`1-x_a,1-x_b`$. Apart from its overall sign, the only term of the price surviving the alternating difference of rows is the joint term from

```math
 t_{ij}(1-x_a)(1-x_b)=t_{ij}-t_{ij}x_a-t_{ij}x_b+t_{ij}x_a x_b .
```

All other terms depend on at most one of the two choices. The column changes eliminate support and translation constants. For the negative row convention of [the proof](orbit.md), the observed joint term has the positive sign. In counting the rank through a linear map, the contribution associated with $e$ therefore uses row weight $`t_{ij}`$ on the switches deleting that pair, and column weight $`x_a x_b`$. This is a direction in the strict rectangle of Section 1. Only the mixed differences have this identity. In particular it gives no value for the original slacks.

For a map using one placement, subadditivity bounds its rank by the sum over $e$ of the maximum rank on that rectangle. At each fixed $m,e$ a single admissible product attains the maximum for **every** such map, even when they choose different placements and row weights. Sum with the nonnegative weights to get $`V(X)\le J\binom n2 B_*`$. If several placements are mixed within one map, the row weights must agree on shared prices. We next account for every possible disagreement.

## 3. Reading a group from a shared price

Write a primary placement $P$ as a map from labels to group names or the unused symbol. Let $W$ denote the corresponding map *after* one switch of two labels with the spare pair. Here $W$ describes the grouping, without the numerical parameters. A switched price identifies its size, tuple and switched grouping. The active labels have single coefficient one, internal edges have price $`-2`$ and the distinct cross prices identify their unordered pairs of group names by the independence in the menu at that size. For $`m\ge3`$ these pairs identify the individual names by intersection. For $`m=2`$ the only possible type is $`\{1,2\}`$ and it suffices to use the pair rectangles directly.

For a fixed switched grouping $W$ and deleted pair $e$, let $`h(W,e)`$ count the distinct unordered pairs of group names the deleted labels occupied **before** the switch. Ignore empty classes. Even a single class can have different types. Take three groups of two, with switched grouping

```math
                    (0,1,0,2,1,2,*,*) .
```

Using in turn the first, second or third consecutive pair as the spare pair of a primary placement, the outgoing last two positions can have types $`01,02,12`$. All three switches produce exactly the same row.

For a label $a$ unused at $W$, collect its possible source groups over **all** occurrences deleting $a$ at $W$, including other deleted pairs. If there is exactly one such group $g$, call $a$ determined at $W$. Put $`t_{gg}=0`$ and use symmetric cross parameters. For each determined label read

```math
                  x_a\sum_h t_{gh}(1-N_h(W,x)),                      \qquad (10a)
```

where the counts now use the **switched** groups. On a tested word only the two deleted labels can be selected among the unused positions. If $a$ is selected, its original group $g$ is empty at $W$. The other group $j$ loses its bit exactly when the other deleted label $b$ is selected. Thus (10a) reads exactly $`t_{gj} x_a x_b`$. It vanishes on every occurrence in which $a$ was not deleted. In particular no reading depends on how a reversal of the two labels was presented.

For each $m$ these readings together use at most $`n^2`$ allowances (10). For each $a$ the column functions are $`x_a x_v`$ for all labels $v$, including $`x_a^2=x_a`$. The row weights are the coefficients in (10a), zero when $a$ is undetermined or active. The whole rectangle of switched rows leaving $a$ unused and words of weight $m$ selecting $a$ is strict, by the same count as in Section 1. Combining sizes with this $m$ uses no further allowances because the raw row identifies the size.

Let $c$ count the determined endpoints in $e$. The remaining joint coefficient on this class for type $`\{i,j\}`$ is $`(1-c)t_{ij}`$. If $c=1$ it vanishes. If $c=2$ the type is unique. For each $m,e$ one pair allowance covers the coefficient of an arbitrary first type in **every** class, using its own weight on each row.

It remains to handle classes having $`c=0`$ and $`h\ge2`$. Call these classes unresolved. For each type beyond the first use one more pair allowance for the difference from the first coefficient, on this grouping across all tuples. Restrict the column weight $`x_a x_b`$ to words for which exactly the two groups in that type are empty at $W$. This works because when both deleted labels are selected, the empty groups are precisely their type. Whenever a row is reached by deleting a different pair, $`x_a x_b=0`$ on all its tested words. Thus these allowances give the required identity on the mixed observations, even for coincident prices.

Applying the linear maps, subadditivity and (10) now gives

```math
 V(X)\le B_*\left[J\left(n^2+\binom n2\right)
                    +\sum_{\text{unresolved }(W,e)}(h(W,e)-1)\right]. \qquad (11)
```

The sum is over groupings without numerical tuples. This is a comparison of ranks of images of signed differences. It does not assign factors to the original entries.

## 4. Counting the unresolved types

Fix an unresolved class $`(W,e)`$. A participant $P$ deletes $`e=\{a,b\}`$ and has the ordered assignment $`(P(a),P(b))`$, using the natural label order. Use an ordered pair of placements $`(P,Q)`$ as a witness if $Q$ gives the same $W$ and either

* $Q$ deletes $e$ and differs from $P$ on **both** labels, or
* $Q$ deletes a different pair sharing one label with $e$, and differs from $P$ on that shared label.

Each witness is counted by $`\Delta_d`$ since each placement differs from $W$ in at most four positions. It witnesses only **one** class. Outside both spare pairs, take all labels on which $P$ differs from $Q$ and $P$ is active. These are exactly $e$. Indeed all deleted labels are unused at $W$ and hence outside both spare pairs. In the second case the nonshared label of $e$ was unused at $Q$. Outside both deletions and spare pairs there is no change. Finally $P$ and $e$ determine $W$ by the convention of sending the smaller group name to the first spare.

Let $w$ be the number of witnesses. At most $w$ assignments are first in any witness. If a participant lacks a witness, both endpoints still have alternative source groups at $W$. By the second rule these alternatives must occur within this same class. By the first rule each alternative changes just one endpoint from this participant. Thus two assignments in the class differ from **each other** in both coordinates. They give a witness. Any assignment lacking a witness must agree somewhere with each of these two, leaving only the two opposite corners of their coordinate rectangle. Consequently $`w\ge1`$ and $`h\le w+2`$ in every unresolved class, so $`h-1\le 2w`$. Summing proves (9).

## Scope and checks

These are lower bounds on the allowance needed by a **rank test**. They hold with arbitrary real additions, including padding, whenever the switched and translated entries are retained. The product in (10) need not occur in any given short list. A test using the joint feasibility of all products, actual supports forced in the same list, or genuinely different observations of the two lifts can escape the comparison. Equation (9) does not exclude a cubic score for a map pooling linearly many sizes with dense clusters of placements. The test can then have bounded $m$ on many sizes. A possible further discount using one label's estimated group at a time faces an orientation constraint. With switched string ## Scope and checks

These are lower bounds on the allowance needed by a **rank test**. They hold with arbitrary real additions, including padding, whenever the switched and translated entries are retained. The product in (10) need not occur in any given short list. A test using the joint feasibility of all products, actual supports forced in the same list, or genuinely different observations of the two lifts can escape the comparison. (0,1,0,1,2,2,*,*)`$, use either of the first two consecutive spare pairs and assign the last two labels first to ## Scope and checks

These are lower bounds on the allowance needed by a **rank test**. They hold with arbitrary real additions, including padding, whenever the switched and translated entries are retained. The product in (10) need not occur in any given short list. A test using the joint feasibility of all products, actual supports forced in the same list, or genuinely different observations of the two lifts can escape the comparison. (0,1)`$, then to ## Scope and checks

These are lower bounds on the allowance needed by a **rank test**. They hold with arbitrary real additions, including padding, whenever the switched and translated entries are retained. The product in (10) need not occur in any given short list. A test using the joint feasibility of all products, actual supports forced in the same list, or genuinely different observations of the two lifts can escape the comparison. (1,0)`$. Both give the same row and admit the same word selecting the two last labels and a member of group two. Any proposed correction assigning different totals to those orientations on this word fails. This is why (10a) uses only determined labels. Extra readings before cancellation are also outside (9). In particular it gives no obstruction to using a facet row outside these switches. The rank of an error depending separately on hidden slots is not an observable linear image of $X$ in general. This closes the proposed summation by ranks of the observable mixed entries, leaving the cost of hidden simultaneous errors open.

The related [support test](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/hamming-prior/parity.md) at `fb49aba9fee50b82df8d2279cea5fccca5e54110` and [weighted-rank result](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/hamming-width/rank.md) at `9c6aaa587a49ea74266059c7b0ff1a8f2eb5743a` concern Hamming distance and separate signed maps. The latter tests one actual list. Here a single allowance is tested over all dominated products of the real slack matrix. The linear map comparison in [Efremenko, Garg, Oliveira and Wigderson, ITCS 2018, Theorem 3](https://www.math.ias.edu/~avi/PUBLICATIONS/EfremenkoGaOlWi2018.pdf#page=10) tests every simple tensor. The support restriction here and the coincidence of raw price rows require separate arguments. No external barrier theorem is needed.

I searched the same [index snapshots](orbit.md#sources-and-verification) for rank methods, weighted ranks, support rectangles and matrix tests, and checked [the preprint](https://arxiv.org/abs/1710.09502) and [conference](https://doi.org/10.4230/LIPIcs.ITCS.2018.1) citation records. Both resolve to the same S2AG entry with 26 incoming and no outgoing links. Related searches included the [later numeric-to-symbolic work](https://arxiv.org/abs/1904.04299) and its [conference record](https://doi.org/10.1109/FOCS.2019.00054). Earlier references and current coverage remain incomplete. Priority and independent verification are open.

Run [the replay](verify.sh) from the checkout root as in the first note. [Exact tests](aliases.py) check 38 placement families with 5,957 classes, 47 excess types, 25 excess types left after (10a), and 346,680 word incidences. These include a three-way collision, a reversal and both kinds of witnesses. [Load.lean](Load.lean) checks the two-count expansion, cancellation of separated contributions, the one-endpoint identity and its residual, the two-corner implication, visibility of both differences given their coordinate conditions, subadditivity and the excess sum. The eight declarations passed at trust level zero on Lean 4.19.0 using at most `propext`, `Classical.choice` and `Quot.sound`. The full incidence argument, generic rank comparison, strict rectangles and connection to the full slack table remain hand proofs.
