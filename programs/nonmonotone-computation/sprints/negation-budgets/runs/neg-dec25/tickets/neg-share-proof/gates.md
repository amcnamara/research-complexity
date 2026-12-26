# A gate count that transfers and its exact minimum

Keep the [tournament input and labels](selector.md) and the [pointwise identity](transfer.md#models-and-resulting-loss). Write $K$ for the total number of gates, $o$ for the number of binary ORs and $u$ for the number of NOTs **other than direct complements of primary inputs**. Put $`r=o+u`$. Every inverter, even one making a literal, still counts in $K$ and in the ordinary NOT budget. The point of $r$ is to count the gates at which a single product of literals may cease to be such a product. The measure is asymmetric between AND and OR.

**Receiving result.** For $`n\ge4`$ the minimum of $r$ over *all* exact one-hot selectors is $`n-4`$. A circuit with $`o=0`$, $`u=n-4`$ and $`K=O(n^3)`$ achieves it. There is no depth, fan-out or formula restriction. For an exact $b$-bit answer with a fixed decoder using only those bits, $`r+b\ge n-1`$. These are circuit bounds. They do not assert a linear lower bound on the ordinary NOT count.

## A positive implication for DAGs

For one-hot outputs put $`a=n+2\binom n3`$. In the cone of answer $w$, let $`u_w,o_w`$ count **distinct** gates of the indicated kinds. There is an integer identity even preserving the selected answer separately at every input with

```math
T,M\ \le\ \sum_w 2^{u_w}3^{o_w}
\ \le\ a\,2^u3^o\ \le\ K\,2^u3^o . \qquad (6)
```

The final comparison uses the distinct nontrivial output bits proved in [the gate count](selector.md#gate-output-and-copy-costs). For other relations the middle bound only requires a finite set of labels each with a fixed cube as its validity condition.

Start with the wire for one output. Maintain a signed list of products of earlier wires and literals, using $`z^2=z`$ on Boolean values, deleting contradictions and treating constants literally. Sweep gates backwards in topological order. A gate already bypassed is absent from the product. If present, it occurs just once, since all copies refer to the same value. Replace AND by a product, internal NOT by $`1-z`$, OR by $`x+y-xy`$ and a direct input complement by its negative literal. The count and absolute sum can thus grow by factors at most one, two, three and one respectively. Processing a gate never brings back a later gate. This pays once per **distinct gate per cone**, without charging all paths to that gate.

Multiply the expansion by the bare validity cube for its answer. The function remains unchanged by correctness. This step ensures that even a term originally relying on cancellation to exclude invalid inputs now forces the named violation. Sum the lists. The one-hot condition yields exactly one. For a $b$-bit injective code for the answers first form each equality test by ANDs, using at most $b$ additional complements. This gives $`T,M\le a\,2^{u+b}3^o`$. Polynomial overhead follows for logarithmically many charged gates and $`b=O(\log n)`$, and a linear factor for bounded charges per flag in (6).

For a nonvacuous example on these very tournaments, take a deterministic decision **tree** returning a single fixed label at each leaf. The consistent path cubes partition the orientations. Intersect each with its validity cube at no cost in terms. A full tree with $`K_0`$ test nodes gives $`T,M\le K_0+1`$ even counting answer labels. This applies, for instance, to the tree reading all comparisons and returning the selector's answer. A branching DAG with merged states pays this argument's cost per path after unfolding. The number of test states alone is insufficient. More generally a disjoint list of validity subcubes already gives one term per entry, as in [Potechin and Zhang, Theorem 32](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=19).

Combining (6) with the [real lower bound](transfer.md#models-and-resulting-loss) yields $`u+o\log_2 3\ge (1/4-o(1))\log_2^2 n`$ for every one-hot selector. Here the little-oh denotes an asymptotically vanishing error. This is an actual implication from static identities to a circuit cost. The following direct argument goes further.

## Eliminate one gate by removing at most one vertex

Keep an arbitrary tournament on a live vertex set. All live vertices beat all previously removed ones. The latter form a fixed transitive tail. Initially all vertices are live. Process the DAG once, in forward order, maintaining that **each earlier wire** is zero or one conjunction of literals in live comparisons, allowing the empty conjunction. Further restrictions preserve this property simultaneously for every earlier wire.

* Inputs, their complements, constants and ANDs satisfy the invariant.
* A nonconstant cube on the live block contains a required win $`i\to j`$. Remove $i$ by placing it below every other live vertex and above the old tail. The required comparison now fails, so the cube becomes zero. No comparison between surviving vertices was fixed.
* For an internal NOT use this move on its input if nonconstant. For OR with two nonconstant inputs use it on **one** input, leaving the other as a cube or zero. Constant inputs simplify directly.

After at most $r$ removals the remaining outputs are all cubes or zero. The restriction of a correct solution is a solution on the live block whenever it is nonempty. No triangle crosses the cut or lies in the tail, and no vertex of the tail can win. For binary codes force every remaining nonconstant output cube to zero by at most $b$ more removals. At size two or larger the live block still admits two transitive orders with different unique winners. A constant code cannot serve them both. This proves $`r+b\ge n-1`$.

For one-hot outputs, suppose $`r\lt n-4`$. Reduce the live block further to exactly five vertices. A valid partition into at most one cube per answer would have to use **bare stars**. Each star flag must contain every transitive order with that winner, so it cannot fix a comparison away from the winner. It must force the star, since an unfixed incident comparison could be set the other way. Every nonempty triangle flag must now force at least one loss at each vertex, since otherwise it admits an input with a winner and would overlap a star. Each fixed comparison supplies a loss to just one vertex. Under uniform orientations the total of the flag probabilities is consequently at most

```math
5\,2^{-4}+2\binom53\,2^{-5}=15/16\lt 1 . \qquad (7)
```

This contradicts totality. It uses uniform averaging only to count an exact partition. Even a circuit using every other available gate with arbitrarily high multiplicity must have $`r\ge n-4`$. The counting step is related to [PRIMAL's nonnegative test](https://github.com/amcnamara/research-complexity/blob/b032da4373ebd584d814385bc14b73558dd6b86c/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-primal/limits.md). Here the private transitive inputs force bare stars because there is one conjunction per output, without a degree hypothesis.

## Attaining the exact bound

Start on four vertices with the twelve cubes of the four-label specialization of [Potechin and Zhang, Appendix C](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=19). Use all four bare stars. Pair the labels as $`\{1,4\}`$ and $`\{2,3\}`$. For each oriented triangle add the win over the missing vertex by its mate.

To see the partition, call the winner of the first pair $a$, its loser $b$, and the winner of the second pair $c$, its loser $d$. A permitted triangle must omit $b$ or $d$. If $a$ beats $c$, it already beats $b$ too. A win over $d$ makes it the winner. A loss to $d$ gives the unique allowed cycle on $`a,c,d`$. The other triple has $a$ beating both other members. Exchange the roles of the pairs if $c$ beats $a$.

Insert vertices $`t=5,\ldots,n`$. The star flags are always bare. If the newcomer beats all predecessors it wins. Otherwise keep any old selected triangle. If the old selector gives a winner $j$, keep it when it beats $t$. In the last case $t$ beats $j$ and loses to a least predecessor $k$, giving $`t\to j\to k\to t`$. This is exhaustive and deterministic. At each insertion every old triangle bit is multiplied by the same $`1-P_t`$. A new triangle is specified just by the old star at $j$, the win over $j$ by $t$ and the first predecessor beating $t$. These conditions constitute the cube $`C_{jtk}`$ in [equation (1)](selector.md#gate-output-and-copy-costs).

Thus the final flags use one shared internal NOT of $`P_t`$ at each $`t\ge5`$ and no OR. Compute the suffix products once. Compute all prefix star tests by extending each old star by one win and starting a new one at $`P_t`$. Prefix tests for the least predecessor also cost $`O(n^2)`$ in total. Each triangle then takes a constant number of AND gates. With all input complement gates charged this has size $`O(n^3)`$, as claimed. For three vertices the five bare violations are already a partition and $`r=0`$.

The selector on four vertices here differs from the [first selector](selector.md). Changing that tie rule saves one internal complement. Any NOT count stated at this gate minimum refers to the AND-only construction with shared literal wires. Allowing arbitrary ORs brings the ordinary NOT budget back down to logarithmic by simultaneous inversion.
