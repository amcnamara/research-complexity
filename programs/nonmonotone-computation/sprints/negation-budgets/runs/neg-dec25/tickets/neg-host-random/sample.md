# Randomizing the raw edge list removes the loss

**Yes, there is a randomized implementation at the retained budget in the specified interface.** For all large $N$ a distribution independent of the input succeeds with probability at least $3/4$ separately at each input. Every draw uses at most $p$ NOTs, polynomially many gates and

```math
O_c\!\left(N^{8/9}(\log N)^{2/3}\right)=o(N)
```

extra raw edge bits. All cuts of a draw use the **same** list. No external monotone lower bound is assumed.

The [interface under test](https://github.com/amcnamara/research-complexity/blob/c96193c83aaca2f8cf249f082a99cd17e613c69f/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-global/excess.md#attempt-to-eliminate-the-parameter) grants arbitrary functions of total weight as free inputs. The proof uses only one family of coarse upper bounds on weight. This is a material hypothesis. All gates acting on those inputs are charged. I give the separate price of synthesizing them from raw edge bits [below](sample.md#the-weight-assumption).

## Fixed parameters

Keep the [large allocation and quadratic source](https://github.com/amcnamara/research-complexity/blob/2f5d4b1f1599d7f6e02602ea31b8f6bed7ba940a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-overlap/scale.md) with every edge essential. Use one total output $F$, testing that every component has even order, including isolated vertices. The gates are binary AND and OR, unary NOT including input negations and two shared constants. Depth and fan-out are unrestricted. With a fixed integer $`c\ge1`$ take

```math
L=\lfloor\log_2 N\rfloor,\quad q=L-c,\quad d=\lfloor\log_2 L\rfloor,\quad p=q-d,\quad B=2^p,\quad a=B/8 .
```

The source uses $q$ NOTs and at most $`N^2`$ gates. Work at sufficiently large lengths so $a$ is integral and the comparisons below hold. The graph is a disjoint union of seeds and isolated pairs. Take one block per seed or pair. Block $i$ has $`e_i\le A`$ edges and at most $`2e_i`$ vertices, with $`\sum_i e_i=N`$ and $`A\le N^{1/3}\lt2A`$. Its present edge count is $`w_i`$, and $`W=\sum_i w_i`$ is total weight.

Use the [shared positive computations](https://github.com/amcnamara/research-complexity/blob/c96193c83aaca2f8cf249f082a99cd17e613c69f/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-global/excess.md#shared-computations) with $`h=2^{c+3}(L+1)`$. We need the following signals.

* Small odd tests check that every connected odd host set smaller than $h$ has a present outgoing edge. All pass exactly when there is no odd component smaller than $h$.
* The bit $`b_v`$ indicates membership of vertex $v$ in a component of order at least $h$. Write $`b_i^{\rm block}`$ for their sum in block $i$, and $b$ for the total. Only in formulas indexed by blocks abbreviate $`b_i^{\rm block}`$ by $`b_i`$.
* All thresholds of $`R=\lfloor\sum_C(|C|-h)_+/h\rfloor`$, summed over present components, are supplied. We have $`R\le 2N/h\lt B/2=4a`$.
* Gated reachability and the tests for two different large components at band $j$ supply both signs of reachability on large vertices when $j=R$. Concretely the band tests put two disjoint internally connected sets of $h$ vertices first in a counting order. Their contribution is $h$ when merged and zero otherwise. The remaining count reaches $jh$ precisely in the second case on that band.

With $U$ the number of nonempty connected host sets of size at most $h$, the positive cost is $`O((U+1)^2(N+1)^4)`$ including all the bands. We have $`U\le 2Nh3^{2h}`$ by the subcubic traversal count. We do not read the insides of those circuits. No extra projections or cycle signals are needed.

## A positive correction computed on one sampled block

Put $K=2A$ and define $`H_i=K w_i-b_i`$. It is nonnegative, including at weight zero since $`h\gt1`$. All its unary thresholds have joint polynomial **positive** cost using only raw bits of block $i$.

For $`1\le t\le K e_i`$ take $`r=\lfloor(t-1)/K\rfloor`$. At weights through $r$ the threshold fails. At weights $r+2$ and above it succeeds because $`b_i\le K`$. At the one remaining weight it asks whether $`b_i\le K(r+1)-t`$. On that layer supply the negative sign of any raw edge by the threshold at $r+1$ on the **other** edges of that block. Both signs of reachability follow by transitive closure and its Boolean dual. Counting nonreachabilities in each row gives both signs of large membership. Thus a positive circuit $P$ implements the required test on that layer. Use

```math
[w_i\ge r+2]\ \lor\ ([w_i\ge r+1]\land P).
\qquad (1)
```

This clips away all inconsistent signs. A smaller coefficient given just by the largest possible jump in $`b_i`$ could guarantee numerical monotonicity, but would leave many layers to test. The absolute block bound makes (1) work. Counting each omission separately, closure and all vertex counts take $`O((A+1)^3)`$ gates per layer. Share among thresholds on the same layer for $`O((A+1)^4)`$ gates per selected block.

## Two samples with different purposes

Choose $D$ the largest power of two satisfying

```math
4096D^3 A^2 N\le B^2.
\qquad (2)
```

Such $D$ exists eventually, and $`D=\Theta_c(N^{1/9}/L^{2/3})`$. All randomness is in choosing the DAG. Before seeing any input, independently select each whole block with probability $1/D$. In each unselected block independently select each edge with probability $1/D$. Expose the edges of the selected blocks and the individual selected edges. If the resulting list has more than $16N/D$ elements, replace the entire circuit by the constant zero, reading no raw bits.

Analyze the experiment before this replacement. Write $`I_i`$ for block selection and $`Z_e`$ for the individual coin at edge $e$, generated independently even if ignored. Compute this nonnegative integer by positive gates

```math
Y=D\sum_{i:I_i=1} H_i+
D^2K\sum_{i:I_i=0}\ \sum_{e\in i} Z_e x_e.
\qquad (3)
```

Thus a whole block supplies the negative correction for its large count in a positive encoding. Sampling individual edges elsewhere estimates the weight contribution to the same scale. Merely sampling entire blocks to estimate $K W-b$ can pay for fluctuations of a whole block's weight multiplied by $K$. The second sample avoids that term.

**Pointwise estimate.** Fix any input $x$ before averaging. Put $M=DK$. Subtract the known reference $MW$ from $Y+b$ algebraically. The circuit will need no arithmetic subtraction.

```math
Y+b-MW=
\sum_i (1-D I_i)b_i+
M\sum_{i:I_i=0}\ \sum_{e\in i}(D Z_e-1)x_e .
\qquad (4)
```

The second sum has conditional mean zero given the entire block selection. This removes the cross term. The first sum has mean zero and variance $`(D-1)\sum_i b_i^2`$. The conditional variance of the second term is at most $`M^2(D-1)W`$. With $`\sum_i b_i\le2N`$ and $`b_i\le 2A`$ we obtain

```math
\mathbb E[(Y+b-MW)^2]
\le 4DAN+4D^3A^2N\le 8D^3A^2N.
```

By (2) the probability of error exceeding $a=B/8$ is at most $1/8$. Each raw edge is listed with probability at most $2/D$, so the expected list length is at most $2N/D$. The probability of exceeding the cap is at most $1/8$ by the first moment bound. Consequently at **every fixed input**, with probability at least $3/4$ the cap is respected and

```math
|Y+b-MW|\le a.
\qquad (5)
```

Only the analysis used expected sizes. The circuit substitution enforces the worst-case cap. Every coin probability is dyadic. Sampling from the external law requires no input-dependent choice of a graph, a query or a threshold.

## One decoder for the entire draw

Set $`s=\lfloor a/M\rfloor`$ (positive eventually), $`k=\lfloor W/s\rfloor`$ and $X=Msk$. Ask for the free weight bits

```math
U_i=[W\lt s(i+1)],\qquad 0\le i\le\lfloor N/s\rfloor .
```

Their first one is at $k$. We have $`0\le MW-X\lt a`$. Whenever a nonnegative count $T$ is available by positive thresholds, the shifted test $`[T\ge X+j]`$ is also positive in the observations, for any fixed integer $j$. Use

```math
\bigvee_{i=0}^{\lfloor N/s\rfloor} U_i\land [T\ge Msi+j].
\qquad (6)
```

Handle out-of-range thresholds by constants. This uses the smallest qualifying $i$, without needing to identify it by negating any weight flag.

Put $T=Y+b+R+a$. On event (5),

```math
0\le J=T-X=R+a+(Y+b-MW)+(MW-X)\lt 7a\lt B .
```

Compute the nested cuts $`[T\ge X+j]`$ for $`1\le j\lt B`$. Use the [prefix decoder](https://github.com/amcnamara/research-complexity/blob/2f5d4b1f1599d7f6e02602ea31b8f6bed7ba940a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-overlap/mixed.md#what-changes-with-a-global-commitment) to get exact flags for $J$ on this event, with at most $4(B-1)+p$ gates including one NOT per depth. At a depth, OR the middle comparisons gated by the active node flags and complement that one answer. Both signs route all the child flags. This is the only use of NOTs. Outside the event the comparisons still specify a clipped value.

For each candidate level $j$ use the following tests, exact when $J=j$.

* The complement of $`b_v`$ is $`[T-b_v\ge X+j]`$, where the count omits that wire.
* The correct band $l$ is selected by $`[R\ge l]\land [Y+b+a+l\ge X+j]`$. The first comparison requires $`l\le R`$ and the second requires $`l\ge R`$.

These are all instances of (6) or supplied positive tests. For each vertex row among large vertices, count parity of its reachable large vertices using both signs. The one sign is gated reachability. For the zero sign OR the recovered small-column bit with the selected different-large-component test. Ignore a small row by OR with its recovered small-row bit. The update of both signs of parity costs six binary gates per column, by the [marked computation](https://github.com/amcnamara/research-complexity/blob/c96193c83aaca2f8cf249f082a99cd17e613c69f/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-global/excess.md#what-the-anchor-supplies). AND the resulting row answers and the small odd tests. Every large component is counted at its full order, and the small tests handle all remaining components. Gate by the flag of $j$ and OR over all $j$. This proves correctness on (5), with a single sample and a single shared decoder.

**Gate count.** An integer coefficient on a unary list uses repeated wires followed by charged binary threshold gates. Count $Y$ using at most $`D^2KN`$ occurrences, by (3) and the $`Ke_i`$ unary bounds. Let $`P=D^2KN+4N+2B+2`$. One threshold table costs at most $P(P+1)$ gates by prefix counting. Even with a fresh table for each omitted vertex, one for band selection and the full table, $`O((N+1)P^2)`$ gates suffice. All offsets in (6) use at most $`O((N+1)^3)`$ tests of these tables, each an OR of at most $N+1$ two-input products. The band and row evaluations across the levels fit $`O((N+1)^4)`$ gates by sharing the row evaluation at each band with its selected flags, or by direct enumeration of levels, bands and pairs. A bound including the preprocessor, both constants, block tables and decoder is

```math
O\!\left((U+1)^2(N+1)^4 + N(A+1)^4+(N+1)P^2\right).
```

The exponent is fixed for fixed $c$. The coefficient sizes, placement of omissions and copy counts are wiring choices. No repeated trial, majority or internal random-input circuit has been assumed.

## The weight assumption

Only $`1+\lfloor N/s\rfloor=O_c(N^{4/9}L^{1/3})`$ upper weight flags are used. They are explicitly free **inputs** in the cited comparison. The target probability law is over DAGs on that interface, with all $p$ NOTs charged per draw. In particular this gives a comparison in the same model as the deterministic obstruction, which was proved even with those inputs.

For a fixed known weight interval of length $s$ aligned to these buckets, all the flags can instead be hardwired. For a total circuit required to generate them from the original input, positive prefix counting computes the increasing comparisons, and a binary search on $`1+\lfloor N/s\rfloor`$ possibilities gives the upper flags as prefix ORs of exact flags. This uses $`O(N^2)`$ extra gates and $`\lceil\log_2(1+\lfloor N/s\rfloor)\rceil`$ extra NOTs. These upper flags as a simultaneous vector have that inversion cost by following an input chain across all bucket boundaries. This prices a separate implementation. It gives no lower bound on simultaneous generation and use within a redesigned circuit. The proof does not supply a $p$-NOT solution with the weight inputs removed.

**Control with all raw bits.** Keep the same coarse flags. Compute $`Y=D\sum_i H_i`$ using (1) on every block and one shared sum. Now $Y+b=MW$ identically, and the same decoder works deterministically on every input. Its raw list has exactly $N$ entries and its total cost fits the same bound. With the full permitted weight information an even simpler positive solution uses the exact layer as a parameter and obtains every absent literal by an omission threshold. Neither control consumes a different unpriced raw list on different cuts.

## Checks and scope

[Sample.lean](Sample.lean) checks the layer test, variance of one scaled Bernoulli trial after clearing denominators, the combination of the two losses, the window and the offset comparisons. It also checks the weaker jump and numerical monotonicity calculations. The latter alone would not justify (1). The nine axiom reports on Lean 4.19.0 list only subsets of `propext`, `Classical.choice` and `Quot.sound`. The graph construction, conditional second moment and circuit-size argument are by hand.

[sample.py](sample.py) checks all 1,024 equally weighted draws and 128 inputs on two three-edge paths and a disjoint pair. It checks both unconditional moments **exactly**, local positive thresholds including off-layer values, bit recovery, band selection and parity on all 46,691 pairs satisfying the error tolerance. Another 84,381 pairs are outside it. These tiny parameters do not satisfy (2). The script tests the estimation and readout identities there, not an asymptotic success rate. It also checks 8,415 offset comparisons and 3,083 dyadic endpoint cases in the stated large regime. From this directory run

```sh
python3 -B sample.py
file="$PWD/Sample.lean"
cd "$(git rev-parse --show-toplevel)/lean"
lean "$file"
```
