# A cover chosen after the law costs just two complements

**SUPPORT · circuit · hand theorem.** The proposed premise holds without any matrix hypothesis when at least two blocks are permitted. It already holds with one NOT per test and advantage $`\Omega(g/P)`$. The obstruction to exchanging law and cover is quantitative. In the other order a single matrix will require linearly many gates on a suitable law even to get positive advantage.

## The two orders of choice

Use the [paired experiment](https://github.com/amcnamara/research-complexity/blob/d8dc940097b3e7bdbfbdadd06d58b072a33b7612/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-odd-test/exposure.md#experiment) and the [mixed access rule](https://github.com/amcnamara/research-complexity/blob/d8dc940097b3e7bdbfbdadd06d58b072a33b7612/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-odd-test/restricted.md#statement). Write $`\lg=\log_2`$, $`P=16v`$, $`g=\lceil\lg\lg P\rceil`$, $`d=g+1`$, $`H=3P+2d+1`$, $`q=2H+g`$. The full binary matrix has $`H+d`$ independent mutually orthogonal rows including self-pairings and twice that many columns. It has $q$ variable columns, $d$ designated columns $F$, and target $t$, with $`F,t`$ independent. The positive $H$-sets are bases with $F$ that span $t$ using just their own columns. The negative paired with $X$ is its complement on the $q$ variables. For a law $`\mu`$ on positives use

```math
 \Delta_\mu(T)=\mathbb E_{X\sim\mu}[T(X)-T(\bar X)].
```

For block $J$ the test is a binary AND/OR circuit with raw inputs everywhere and optional complemented input literals only outside $J$. Pay once for each physical gate including unary NOTs. Constants, wires, fan-out and depth are free. The block is a sign restriction. A test can ignore all its bits.

After fixing a matrix, [the earlier reduction](https://github.com/amcnamara/research-complexity/blob/d8dc940097b3e7bdbfbdadd06d58b072a33b7612/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-odd-test/routing.md) fixes a cover **before** considering any law. Here **each law can select a cover**. For each block in the selected cover it suffices to exhibit a test for this law. The cover and tests are fixed before drawing the fresh word. Uniform size and advantage exponents apply across all orders, matrices, laws and selected blocks.

## Two coordinates suffice

Let $`\delta_i=1-2\Pr_\mu[i\in X]`$. The advantage of the single literal $`\neg x_i`$ equals $`\delta_i`$. Since the positive weight is fixed,

```math
 \sum_i\delta_i=q-2H=g,\qquad -1\le\delta_i\le 1 .
```

Remove a coordinate of largest deficit. The remaining average is at least $`(g-1)/(q-1)`$. Thus the two largest deficits both reach this bound. For $`g\ge2`$ put these two positions on opposite sides of a balanced bipartition. In each test use the complement of the distinguished coordinate on the **other** side. This proves the premise with $`(\sigma,\eta)=(0,1)`$, even counting the entire two-output implementation. A bound of just one block would instead ask the original question at that order.

The argument uses only the two weights and complementation. In particular the score comes from the larger negative weight. The hypothesis gives no reason for these two negatively signed observations to have substitutes of comparable size using the allowed positive wires alone.

## Random placement before the cover

Consider **any** joint choice of the small law and its placement as in [the routing construction](https://github.com/amcnamara/research-complexity/blob/d8dc940097b3e7bdbfbdadd06d58b072a33b7612/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-odd-test/routing.md#use-the-partition-against-the-signed-test). Every placement uses a set of $n$ distinct slots including the padding slots. Allow arbitrary probabilities and dependence between the chosen slots and the word. Form the large positive law first and distinguish its two largest deficits as above.

A uniformly random balanced two-coloring of all $q$ variables leaves any particular set of $`n\ge2`$ slots monochromatic with probability at most $`2^{1-n}`$. The first two agree with probability at most one half by sampling without replacement. Conditional on agreement so far, the fraction of that color left is at most one half. Conditioning the coloring to separate the two distinguished positions costs at most a factor two. Averaging over placements, **some** allowed balanced cover therefore has whole-copy mass

```math
 \epsilon\le 2^{2-n}.
```

For either literal test, even giving the entire monochromatic part score one, the score conditional on the split placements is at least

```math
 \frac{(g-1)/(q-1)-\epsilon}{1-\epsilon}
```

when $`\epsilon\lt1`$. Conditioning keeps each sampled positive with its paired negative. Thus for $`n\gg\lg P`$ both tests can win on the split mass. In particular this applies to near-linear rescaling of the smaller instance. A signed slot varying inside a split placement need not become a constant in the restriction. The averaging argument cannot charge the score just to placements contained in a positive-only block.

## A small predetermined list still suffices

Suppose the designer posts $r$ partitions with at most $b$ blocks each before the law and then selects one partition after the law. Give every coordinate an $r$-digit word over $b$ symbols, with at most $`g-1`$ occurrences of each word. This is possible if

```math
 (g-1)b^r\ge q. \qquad (1)
```

Partition by each digit. Even balance is possible. List the words in orbits under simultaneous cyclic addition of one to every digit, each orbit in cyclic order. Repeat the list up to $`g-1`$ times and truncate at $q$. Each full orbit is balanced in each digit. Within a partial orbit no digit repeats a symbol.

At least two distinct words carry positions with $`\delta_i\gt 1/q`$. Indeed if every such position lies in one cell of size $`k\le g-1`$, the deficit sum is at most $`k+(q-k)/q\lt g`$. Pick a digit separating the two words. Every block of this partition misses a distinguished coordinate, so the same two NOTs suffice for the union of all tests. No fresh-input selector is involved. The partition index depends on the law alone.

This is a [separating system in the sense of Katona, abstract](https://www.sciencedirect.com/science/article/pii/S0021980066800248) on distinct labels. The allowed repetitions and the test score come from the weight deficit. [Cover.lean](Cover.lean) checks the cell count and selection for integer scores. For a law with denominator $D$ take the score $`qD\delta_i-D`$, bounded by $`(q-1)D`$ and with sum $`q(g-1)D`$, strictly above the capacity of one cell. The direct proof above also handles arbitrary real probabilities.

The converse question for a fixed list is how many distinct labels are necessary for a sublinear gate budget. The two-literal argument alone would bound only tests that actually use these literals. A lower bound must allow all other signed computations outside each selected block.
