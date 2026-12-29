# Equal laws on every half of the print

Consider trying to replace [the protected control data](https://github.com/amcnamara/research-complexity/blob/978f4a6ddf2aaa46af8fd77123f4bc69d53ab96d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-offset-fraction/storage.md#control-data) by a more efficient coding of the same logical information. Its original proof lets a tree sample its direct control reads by a law independent of the hidden data for **every** adaptive transcript up to the budget. Even a nonlinear encoding spread over the entire print hits the following obstruction if that exact property is required.

## A projection bound with arbitrary common marginals

Let $`P_1,\ldots,P_K`$ be probability mass functions with pairwise disjoint supports on the binary cube of dimension $D$. Think of one law per distinct possible hidden position. For every set of at most $q$ coordinates, suppose projecting to those coordinates gives the **same law** under all $`P_i`$. The common law may vary with the set and need not be uniform. This hypothesis follows already from exact simulation of all fixed lists of reads. Conversely equal projection laws also give equal transcript laws under adaptive direct reads, by fixing the addresses and values on each branch.

Write $`t=q+1`$ in this note only. Then

```math
 (2t-D)K\le 2t. \qquad (1)
```

In particular if $`D\le N`$ and $`q=\lfloor N/2\rfloor`$ then $`K\le N+1`$. For even $N$ the bound at $`D=N`$ is $`N/2+1`$. Deleting coordinates fixed across the support can only improve the estimate. At $`q\ge D`$ the projection hypothesis itself forces $`K=1`$.

**Proof.** Use ordinary sums over all cube points for the inner product. Write $A$ for the adjacency operator obtained by summing over all one-bit flips. Each sign character indexed by a set $S$ has eigenvalue $`D-2|S|`$, since flipping a coordinate in $S$ negates the character and all other flips leave it unchanged. The $`2^D`$ characters are an orthogonal basis by cancellation. Each difference $`P_i-P_j`$ has zero inner product with all characters of order below $t$ by the equal projections. Hence its adjacency form is at most $`D-2t`$ times its squared norm.

Let $`M=\sum_i\lVert P_i\rVert^2`$ and $`P=\sum_i P_i`$. Disjointness gives $`\lVert P\rVert^2=M`$, and nonnegativity gives $`\langle P_i,A P_i\rangle\ge0`$. Expand the unordered pair sums. Then

```math
 \begin{aligned}
 \sum_{i\lt j}\lVert P_i-P_j\rVert^2&=(K-1)M,\\[0pt]
 \sum_{i\lt j}\langle P_i-P_j,A(P_i-P_j)\rangle
 &=K\sum_i\langle P_i,A P_i\rangle-\langle P,A P\rangle\\[0pt]
 &\ge -D M.
 \end{aligned}
```

The upper bound on the same sum is $`(D-2t)(K-1)M`$. Cancel positive $M$ to obtain (1). In particular the argument requires no linear structure of the classes or constant weight within a class.

The same calculation works without equal projections if we retain the squared norms of the low-order parts. For the orthogonal projection $E$ onto the span of orders at most $q$, each low eigenvalue is at most $D$, so

```math
 2t \sum_{i\lt j}\lVert E(P_i-P_j)\rVert^2
 \ \ge\ \big((2t-D)K-2t\big)M.
```

This controls total squared mass. It need not put a useful discrepancy on any one particular set of reads.

## Application to the current simulation

Fix the decision bit and vary the $`r^2`$ hidden addresses in [the first array](https://github.com/amcnamara/research-complexity/blob/978f4a6ddf2aaa46af8fd77123f4bc69d53ab96d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-offset-fraction/layout.md#what-stays-public-and-what-varies). Two different addresses put the charged hubs of that array in different logical blocks. The public dimensions and face are the same. The supports of the resulting legal prints are therefore disjoint, whatever extra choices the writer makes. The old proof uses table data independent of the hidden address and exact independence for the direct control probes. Together these give equal direct transcript laws. Keeping this particular conclusion up through $`\lfloor N/2\rfloor`$ would imply $`r^2\le N+1`$, whereas $`r=R/(2^{19}n^{69/4})`$ with $`R=2^{j^2}`$ and $`N=\Theta(nj)`$ for $`n=2^j`$.

Even allowing different common laws for a partition into $L$ groups would require $`L\ge r^2/(N+1)`$. Naming a group in that version costs $`2\log R-O(\log N)`$ bits. This is a constraint on that simulation strategy. It does not assert that one can read a group identifier or recover an address from half a print.

## Tightness and the difference between exact and approximate

For $`D=2^h-1`$ index the coordinates by the nonzero binary vectors of length $h$. Partition the cube by the bitwise XOR of the indices of its one entries. Use the uniform law on each class. For each nonzero linear functional on the index space, exactly $`2^{h-1}`$ indices have value one. After fixing at most $`2^{h-1}-1`$ coordinates, the remaining indices thus still span the entire index space. All classes have identical projections by translation, with $`K=2^h=D+1`$. Taking each index twice gives the even example $`D=2(2^h-1)`$, $`K=D/2+1`$ at $`q=D/2`$. This is the standard simplex-code example.

Approximate equality alone admits quite different parameters. Here is a control on abstract cube points with **no gate implementation**. Suppose $`7N/8\le D\le N`$, $`K\le2^{N/8}`$ and $`q=\lfloor N/2\rfloor`$. For large $N$ color the cube independently and uniformly with $K$ colors. For any color and any prescribed pattern on at most $q$ coordinates, the number of points of that color with the pattern has mean $`\mu\ge 2^{N/4}`$. For $`\delta=2^{-N/16}`$ the multiplicative Chernoff bound gives failure probability at most $`2\exp(-\mu\delta^2/3)`$ for falling outside $`(1\pm\delta)\mu`$. A union bound over at most $`K3^D`$ choices is less than one. Include the empty pattern. Thus the uniform laws on the color classes put probability within a factor $`(1+\delta)/(1-\delta)`$ in either direction of uniform on **each** pattern, also for each adaptive leaf after deduplicating repeats. The classes are still disjoint. This observation neither realizes these distributions by legal boards nor supplies a simulator for interleaved label reads.

## Comparison and checks

The spectral estimate is closely related to the Bierbrauer–Friedman bound. See [Krotov, Özbudak and Potapov, v3, 30 October 2025, equation (1)](https://arxiv.org/pdf/2411.16559v3#page=2) and [Theorem 9](https://arxiv.org/pdf/2411.16559v3#page=7). With uniform marginals and equally sized classes the usual orthogonal-array bound already gives (1). The pair-difference proof above allows any shared projection laws and arbitrary masses. Compare [Reshef and Vadhan, v3, 11 December 2010, Theorem 4.3 and proof](https://arxiv.org/pdf/1003.4029v3#page=9) for the random-function counting method. The control here uses multiplicative accuracy for individual patterns. Priority for the general equal-law formulation is unresolved.

[Cube.lean](Cube.lean) verifies the adjacency bound by induction on dimension, using integer masses. On splitting into halves $`u,v`$, the vanishing condition of order below $t$ becomes order below $t$ for $`u+v`$ and below $`t-1`$ for $`u-v`$ when $`t\ge1`$. Group the characters according to whether they include the split coordinate. The recursive adjacency term adds $`2\langle u,v\rangle`$. The file also checks the final cancellation from the pair inequalities. The link to projection laws, the pair expansions and the arbitrary real case are hand proofs. All three axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`.

[cube.py](cube.py) enumerates all 65,536 maps from the three-cube to four colors, finding 24 onto with identical singleton marginals. It checks equality examples in dimensions three, six and seven, a biased common marginal, and 876 weighted variations of the spectral comparisons.
