# The difference between separate and simultaneous residuals

Keep the [same host and costs](counter.md). There is a cheap joint answer for the geometric restrictions used by the disjoint proof. Extending the quantifier to all encodings changes the question even for a source with **two vertices**. I give a reduction with an additive 30 layers of weight slack. No graph hardness premise is needed here.

## Simultaneously covering all the small geometric pieces

For every connected induced set $U$ of order at most $r$, test whether an assignment on internal edges can enable a tuple at each member. At a member take the OR over all local tuples extending the proposed internal values. Use AND across the set and OR over assignments. AND the tests of **all** such sets, regardless of overlap. Every positive passes every test. A negative covered by a column having a connected component of the slope graph of order at most $r$ with odd demand sum must fail. Indeed no slope crosses that component, so summing its equations rules out every internal assignment. An isolated vertex with demand one counts.

There are at most $`v4^{2(j-1)}`$ connected vertex sets of order $j$. A starting vertex and the successive incident choices of a traversal of a spanning tree, returning over each edge, suffice to describe one. Each test costs $`O(j2^{2j})`$ by degree four. Thus one monotone circuit of size

```math
 O(P r 2^{6r})
```

handles the whole collection. In particular take the counter with $`k=\lceil\log(L/(3\log P))\rceil`$. By (2) and (6), every successful single-label product has order at most $`r=\lfloor\log P+8/3\rfloor`$. For negative witnesses with slopes confined to a piece of that size and zero demands elsewhere, some active component there has odd total. Hence the selector plus this single common answer cost $`o(P^8)`$. This covers the geometric trials in [the disjoint guarantee](scale.md). It allows even unrelated exterior fillings below the witnessing columns. A full connected slope set with odd demands passes every proper-set test on its raw column, since one can move the sole defect outside the tested set.

## What a common answer for all two-vertex products would imply

For a weight interval $I$ let a test be required to separate **simultaneously** the raw images of every following product contained in $I$. Use the one-edge graph on two vertices $u,v$ with one unit charge. Its two rows use a shared address, and its four distinct columns have either a hole at one vertex and both tuples at the other, or opposite singleton tuples. In the host substitute for each bit a constant, one of these four input ports, or the nonemptiness test at one of the two source vertices. Require both closures to be mapped into the corresponding host closures. All **six raw images** must have weights in $I$. The test is one monotone circuit on host bits. It receives no description of the substitution. These maps have single labels for all directed differences since each nonconstant bit reads one vertex. There are at most two distinct nonemptiness gates per map.

Partition the possible weights $`0,\ldots,P`$ into $Q$ nonempty consecutive intervals. Suppose a monotone network of size $s$, charging shared gates once, supplies such a test for each interval $`[a,b]`$ **widened to** $`[\max(0,a-30),b]`$. Then the full promise has a separator of size and NOT count

```math
 s+O(P\log^2 P),\qquad \lceil\log Q\rceil\ \text{NOTs at most} .\qquad (19)
```

Conversely monotone solutions for the full promise restricted to those widened windows already answer the corresponding joint questions. There is no claim of a zero-slack converse for a fixed disjoint partition.

### First make the local address options consistent

On each host table take the affine hull over the binary field, with the empty set kept empty. This is a bounded monotone computation by enumeration. Every raw column table is affine, so a covering column remains a cover. A coherent row remains present. As in [the earlier interface argument](../l2-same-host/interface.md), this is a legal use of both closures.

Use the resulting word $`Y`$ for the selector and the joint tests. For **one extra guard only**, in parallel at every vertex mark each present tuple which has some matching tuple at the other end of every incident edge. Require at least one marked tuple at every vertex by a final AND. This additional monotone computation costs $`O(P)`$ gates, and every coherent row passes. The marks do not change $Y$.

Assume the guard passes. On each edge intersect the values allowed at its two ends. This intersection is nonempty since every marked tuple uses a common value there. Call an edge free if both values are common. Otherwise use the unique common value as its fixed bit. On a negative input there must be an edge with two **different** bits available at opposite ends from marked tuples, since otherwise any choices of marked tuples give a coherent assignment. Such an edge is free. At a vertex with no free edge, the tuple of fixed bits belongs to its table by the guard.

### Positive test

Suppose $Y$ is positive with weight in $`[a,b]`$. Choose one of its rows and an edge between host vertices denoted also by $u,v$. Outside these endpoints use the constant tables of $Y$. At the endpoints keep just the two possible tuples obtained from the row by varying that edge. Supply their indicators directly from the corresponding source vertex, using consistent order.

Both source rows now give coherent host rows. A hole column is covered by the host column with the same hole and otherwise full tables. Opposite singleton columns are covered by a host column with slope only on the chosen edge and opposite demands at its ends. The same odd host charge realizes every such column by the offset argument. All substitutions are monotone, hence the closure conditions follow. The six images each have two endpoint bits in total. Their weights lie between $`|Y|-30`$ and $`|Y|`$. One positive image is below $Y$, so the joint test must accept $Y$.

### Negative test

Let $Y$ instead be a surviving negative. Choose a free edge $`e=uv`$ as above, naming the ends so a marked tuple gives one at $u$ and another gives zero at $v$. Construct two global address assignments $`x_0,x_1`$ agreeing on the fixed edges, opposite on every free edge, using respectively zero and one on $e$. Arrange for the tuple of $`x_0`$ at $v$ to lie in $`Y_v`$ and that of $`x_1`$ at $u$ to lie in $`Y_u`$. Use the two marked tuples just chosen. Their prescriptions on the two stars are compatible since the graph is simple and only $e$ is shared. Complete the other edges arbitrarily subject to the rule.

Write $`U_j,V_j`$ for the two source indicator bits at each endpoint for $`j=0,1`$. Make the target column $`U_1=V_0=1`$ with the other bits zero. At $u$ put the whole table $`Y_u`$ on $`U_1`$ and the singleton tuple of $`x_0`$ on $`U_0`$. At $v$ put $`Y_v`$ on $`V_0`$ and the singleton of $`x_1`$ on $`V_1`$. For a physical bit requested by both choices at its vertex, take the OR of the two source indicators there.

At every exterior vertex use the following substitution, preserving exactly its size in all six images. If both row tuples lie in its table $T$, leave $T$ constant. Otherwise the table is proper and has at least two tuples. Indeed a singleton would have no incident free edge and both tuples would be its forced tuple. The two row tuples are distinct because there is an incident free edge. There are at least two positions outside $T$ as well, by affinity.

* Select two distinct positions inside $T$ for $`U_1,V_0`$ and two distinct positions outside for $`U_0,V_1`$.
* If the tuple of $`x_0`$ is inside, put $`V_0`$ there. Otherwise put $`U_0`$ there. If the tuple of $`x_1`$ is inside, put $`U_1`$ there. Otherwise put $`V_1`$ there. Fill any remaining choices distinctly on their prescribed sides.
* All other bits are constants as in $T$. The substitution exchanges two constant ones for two ones in every raw image, since every source row and column has exactly two ones.

Both row images contain their global assignments. The target column is exactly $Y$. The other opposite singleton column uses the two special singleton tuples at the endpoints, with inconsistent addresses zero and one on $e$. The one-edge host slope covers it. The remaining columns have a hole and are covered as in the positive test. Again both closures follow.

The endpoint contribution in a row is $`1+|Y_v|`$ or $`|Y_u|+1`$. In the other opposite column it is two. With a hole it is the surviving endpoint's table size or one more. Thus no increase is possible over $`|Y_u|+|Y_v|`$, and the loss is at most 30. All six weights belong to the widened interval. The joint test must reject $Y$ itself.

### Reassemble

Use the [positive threshold and flag decoder](counter.md#one-dag-saturates-all-prefix-depths) on the **hull** word to select the original interval. For arbitrary boundaries pad the ordered list to a power of two with empty terminal intervals, using a constant false threshold at a split past the end. Each level needs one shared NOT. Gate the appropriate test outputs by the live flags and OR them. Conjoin the guard on marked tuples. The selector uses only the sum of local hull sizes, hence is a function of the histogram of the original vertex tables. The maps and the choices in the two arguments above are existence witnesses only. This proves (19), without guessing a witness inside the circuit.

For example, cheap joint monotone tests at every interval of width at most $`D(P)\to\infty`$ at one fixed polynomial exponent suffice for a growing saving, by using consecutive bins of width $`D(P)-30`$ and a possibly shorter last bin. Separate solutions can be paid for by summing their sizes if no sharing is known, changing the exponent. At cap $`P^8`$, a total bank size $`o(P^8)`$ suffices. Existence of such tests does not follow from the low cost of each product. A global comparison at one prefix is required to work jointly whenever all six images tie that prefix. Passing from disjoint bins to the widened tests, or from arbitrary NOT words to a weight rule, would require additional arguments.
