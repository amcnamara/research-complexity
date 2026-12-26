# Why the choice of background matters

Here is one linear-size positive DAG on the actual sequence that passes both homogeneous tests. All other blocks may be high, or all other blocks may be arbitrary minimal accepting words chosen independently. The DAG has exponentially many qualifying OR traces on every such section. A mixture defeats it.

## Two signals per site

Use $`r=\lfloor\sqrt{b/C}\rfloor`$ for the torus side before padding, with the fixed $C$ kinds per point on each shore. Take $`q=\lfloor r^2/2\rfloor=\Theta(b)`$ distinct points, so $`q\le b/2`$. Follow the [site choices](https://github.com/amcnamara/research-complexity/blob/54a8d86f5713a668c5713cebc46d3730874772d3/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/switches.md) and [three-slot construction](https://github.com/amcnamara/research-complexity/blob/54a8d86f5713a668c5713cebc46d3730874772d3/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/matching.md#the-same-graphs-in-three-slots). At each point designate an old left vertex $a$ and two possible stays, one to its own right label and one to a different right label at that point. Partition the external edge flags of the split path for $a$ into two classes separating those two stays. OR each class, obtaining the pair $`(x_0,x_1)`$. There are only constantly many colors, so this costs $`O(tq)`$ gates for the whole input.

* On any accepting block at least one signal in each pair is high. In a perfect matching the links occupy all but one port of the path, so exactly one external edge from it is used.
* A minimal accepting word is exactly the edge set of a perfect matching with all other slots low. Thus exactly one signal in each pair is high. All $`2^q`$ such patterns occur. Independently use loops or transpose the two local labels at each point, choose one color for each used edge and extend each selected port by matching its remaining two even paths. Include the padding edges.
* The all-high word supplies two high signals at every site. More generally any desired set of pairs can be made double-high by adding flags to a minimal word. Only the two designated classes at those points are read.

## Two simultaneous aggregations

For each site use the same fixed block order. Compute one pair by **componentwise AND** of all $t$ pairs. Also compute the **parity** of the choices on inputs having a single high signal in each pair. Fold the following binary operation left to right.

```math
(x_0,x_1)*(y_0,y_1)=
\left((x_0\land y_0)\lor(x_1\land y_1),\space
(x_0\land y_1)\lor(x_1\land y_0)\right).
```

This costs eight binary gates per site and added block for the two computations together. For each of the two resulting lists of $q$ pairs, build all prefix disjunctions choosing one signal from each successive pair, reusing earlier prefixes. The two lists together cost $`2\sum_{j=2}^q2^j=O(2^q)`$ gates. The total is $`O(tq+2^q)=O_\delta(h)`$. No gates are added after the section is chosen.

* When all other blocks are high, the AND list gives the free pairs unchanged.
* When every other block is minimal, the parity list gives the free pairs with a fixed permutation within each pair. The permutation may depend on all the fixed choices.

In either case the final $`2^q`$ disjunctions on the indicated list are distinct on $Y$. Each misses precisely one pair pattern. For $`q\ge2`$ both children are incomparable, as one can make the last signal alone high among the chosen signals, or just an earlier signal high. Therefore $`u\ge2^q`$.

For a mixture take the **last** block free. Use one earlier all-high block and two earlier minimal blocks with opposite patterns at every site. Take any remaining earlier blocks high. The AND list is constantly low. A double-high pair multiplied by any nonempty pair is double-high. Thus the parity list is constantly high and the last parity ORs have full union. Every earlier aggregation gate is constant on this section. The ORs building the two classes in the free block contribute at most $`O(q)`$ traces. Hence the mixed section is small even counting internal gates. This is a circuit for a counting test alone.

## Where the single-block example spends its budget

In [the example after (17)](https://github.com/amcnamara/research-complexity/blob/54a8d86f5713a668c5713cebc46d3730874772d3/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-inactive/traces.md#a-simultaneous-restriction-and-what-it-does-not-bound), start all pairs high and move to exactly one high per pair. In the prefix construction on $q$ pairs, exactly one gate per length $`j=2,\ldots,q`$ falls. But the unique low prefix of length $`j-1`$ is supplied twice at level $j$, and the low fresh signal is supplied $`2^{j-1}`$ times. The prefix circuit alone therefore loses

```math
\sum_{j=2}^q(2+2^{j-1})=2^q-2+2(q-1)
```

pins on **every** such move. This count concerns those gates, independent of how their pairs were prepared. In particular, sharing the decoding gates across blocks cannot pay that many losses repeatedly along a decreasing chain. The [general bound](losses.md) handles arbitrary changes of the circuit design, including the possibility of avoiding these particular prefix gates.

## Exponential slot diversity even with useful positions

For a separate test of the implication (10), keep the pairs from the first section and omit both aggregations and both prefix circuits. Use one large physical torus point for each of the $`tq`$ pairs. There is room since

```math
tq\le \frac{\delta h}{2C},\qquad
\left\lfloor\sqrt{h/C}\right\rfloor^2=(1-o(1))h/C.
```

At the corresponding point before splitting take two labels. Feed the pair to the two possible stays from the first left label to these right labels. Enable both stays from the second left label to the same two right labels. Use only one color per arc, all other labels on loops, all internal path edges and padding edges high, and all other slots low. By the port argument, the physical answer is the AND over all pairs of $`x_0\lor x_1`$. Both positions of each pair can matter to that answer.

This linear positive map accepts every simultaneous tuple of accepting words. On each section in the question, exactly $`2^q`$ slot vectors occur, each minimal among those observed, because the $q$ independent choices of the free block each put one high bit in a separate pair. Yet even a logical block with only $q$ flags high, one in a designated class per point, can pass. It has fewer than $b$ flags and cannot have a perfect matching. Thus exponential diversity at a positive rate and simultaneous acceptance alone still leave the rejecting inputs to check. This test makes no comparison of the best rates.
