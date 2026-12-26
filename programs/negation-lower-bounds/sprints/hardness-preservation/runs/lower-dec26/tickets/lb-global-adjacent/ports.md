# Counting nontrivial components on paths of order at most three

**GLOBAL · structural comparison.** Consider the following auxiliary price question. The graph on $n$ vertices consists of isolated vertices, single edges and paths of order three. Write $e$ for its edge count and $`\mu`$ for the number of components having at least one edge. Promise that $e$ lies in a known interval of width at most $`C\log_2\binom n2`$. Can one test $`\mu\ge t`$ at polynomial positive price, with one exponent for each fixed $C$ across all thresholds and intervals? Only the increasing thresholds are required. In this class $`\mu`$ also equals the maximum matching size.

1. A positive answer suffices for the entire [three-length comparison (23)–(28)](five.md) for **all** fixed $`r\ge1`$. Two positive graph maps give the two different signs needed there.
2. For **each** fixed $`r\ge2`$, the auxiliary polynomial bound is **equivalent** to polynomial price for the single-orbit pairs (35) below. Both sides have degrees in $`\{r,r+1\}`$. No isolated vertices occur in those pairs. Thus a negative answer to the auxiliary question gives a negative answer to the assigned adjacent-degree question for all these $r$.

Use [the same gate basis and conventions](height.md). All logarithmic constants in these statements can be fixed separately. The price question in the first paragraph is open here. A solution for just (35) would still leave the unrestricted adjacent-degree upper bound open.

## Two positive maps from orders two, three and five

On a union of ordinary paths of orders two, three and five, call a pair or triple eligible if it spans the specified edge or two consecutive edges, respectively, and every vertex outside it has a neighbour outside it. All conditions are positive. In particular the last one is an AND over the other vertices, each requiring an OR of incident edges avoiding the chosen set.

On a two only its full pair is eligible. On a three only its full triple is eligible. On a five, numbered in order, the pairs are $`12,45`$ and the triples are $`123,345`$. These lists use the fact that the rest of the input has no isolated vertices.

* Form $Z$ on the original positions and a private copy of each. Insert the eligible pairs as edges on original positions. For each eligible triple with centre $v$, insert the edge from $v$ to its private copy. A five gives **two disjoint threes**, since each eligible pair meets exactly one of the two centres. A two or three gives one edge. All other vertices are isolated.
* Form $Y$ just on original positions, joining the two ends of each eligible triple. A five gives one three, a three gives one edge and a two gives no edge.

For multiplicities $`a_2,a_3,a_5`$ write $`\nu`$ for the original matching size and $H$ for the number of odd components. Then

```math
\begin{aligned}
\mu(Z)&=a_2+a_3+2a_5=\nu, & e(Z)&=a_2+a_3+4a_5,\\[0pt]
\mu(Y)&=a_3+a_5=H, & e(Y)&=a_3+2a_5 . \qquad (33)
\end{aligned}
```

For a pair as in [the path statistic (28)](five.md#the-remaining-circuit-question-is-one-statistic-on-ordinary-paths) of original surplus $d$, let $`u=\nu(A)-\nu(B)`$. With nonnegative surplus, noncontainment gives $`u\ne0`$. For $`u\gt0`$ use $Z$. The statistic drops by $u$ and the new edge surplus is $`2d-3u`$. For $`u\lt0`$ use $Y$. The statistic drops by $`-2u`$ and the surplus is $`d+u`$. In either case a negative new surplus is handled by an edge threshold. Otherwise it is at most $`2d`$, so an auxiliary threshold on the interval between the two new counts separates the entire promised pair. The maps use polynomially many positive gates. The argument applies to each comparison separately, without assuming a bound on the range of the transformed counts over an entire original interval. By (28) the resulting comparisons also suffice to recover both signs of the original statistic on a known band.

## The only auxiliary pairs needed

There are polynomially many multiplicity triples. To compute a threshold on the band it suffices to compare each passing triple against each failing triple. OR over passing triples the AND of their comparisons. Conversely one threshold separates any two triples having a strict drop in $`\mu`$ on the band.

Let $`a_i,b_i`$ now denote the counts for orders one through three. Set $`k=\mu(A)-\mu(B)\gt0`$ and $`d=e(B)-e(A)`$. Omit negative surplus by the edge threshold. Summing vertices, edges and nontrivial components gives

```math
a_1-b_1=d-k,\qquad a_2-b_2=d+2k,\qquad b_3-a_3=d+k . \qquad (34)
```

If $`k\gt d`$ a positive threshold on the number of nonisolated vertices separates. It remains to handle $`1\le k\le d`$. Put $`\delta=d+k\le2d`$. Assume $`n\ge2`$. To reduce the allowed logarithmic constant, one can adjoin the same number of isolated vertices on both sides, increasing the order by a fixed power and preserving $`\mu`$ and $d$. The original comparison is a positive restriction of the enlarged one. Thus the auxiliary question for all fixed constants reduces to any one fixed positive constant.

## Connecting units with a bounded degree

First take $`r=2`$. Let $`h=\lceil\log_2 n\rceil`$. Make a unit from the complete rooted binary tree of height $h$, adding a five-cycle at each leaf by identifying one cycle vertex with the leaf. Designate one neighbour of that vertex on the cycle as its port. Use the same convention at every leaf. The unit has $`6\cdot2^h-1`$ vertices. The root and the ports have degree two, and every degree is two or three.

Use one unit per input label. At that label assign the $`n-1`$ other labels injectively to ports, by any fixed assignment. Place the bit for an unordered pair on the link between the two assigned ports. These edges are a matching of ports, even though two may meet the same **unit**. The physical map uses just constants and wires.

An isolated label gives a component $`F_1`$ of one unit. An edge gives one type $`F_2`$ of two units, because tree automorphisms are transitive on leaves. A triple gives a component $`F_{3,i}`$ of three units, where $`1\le i\le h`$ is the height above the leaves of the least common ancestor of the two used leaves of the middle unit. Any two ordered leaf pairs with this height are equivalent. Map their common ancestors to each other, choose the order of the two branches, and move the leaves independently inside the branches. These maps extend to the cycles. Different indices need not be distinguished by an isomorphism test. It suffices that each index specifies **one** type.

For general fixed $`r\ge2`$ take the Cartesian product with the clique of order $`q=r-1`$ in the whole construction, including the extra copies below. Keep the same symbols for the resulting units and components. The order of a unit is now $`w=q(6\cdot2^h-1)`$. Each original link adds exactly $q$ edges and all degrees are $r$ or $`r+1`$. The case $`q=1`$ recovers the base.

### Why balancing the types is necessary

The labelling of a triple decides its two ports. The distribution among $h$ types need not be fixed by the original orbit. Enumerating a circuit for every possible source histogram would give no polynomial estimate. We balance the type counts before comparing the orbits. This costs polynomially many gates because the **differences** have small total.

Write $`K=hn`$. For any nonnegative integer vector $`\Delta`$ of length $h$ with sum $`\delta`$, use the pair

```math
\begin{aligned}
L &= a_1 F_1\sqcup a_2 F_2\sqcup\bigsqcup_{i=1}^h n F_{3,i},\\[0pt]
U_\Delta &= b_1 F_1\sqcup b_2 F_2\sqcup\bigsqcup_{i=1}^h (n+\Delta_i)F_{3,i} .
\end{aligned}
\qquad (35)
```

Here multiples mean disjoint copies, and $L$ is the **same** in every comparison. The parameters of each fixed pair are

```math
\begin{aligned}
v &= w(a_1+2a_2+3K)=w(b_1+2b_2+3(K+\delta)),\\[0pt]
e(U_\Delta)-e(L)&=q\big(b_2+2(K+\delta)-a_2-2K\big)=qd,\\[0pt]
(a_2+K)-(b_2+K+\delta)&=k\gt0 . \qquad (36)
\end{aligned}
```

The first equality makes the internal unit costs identical. The second line counts the links using (34). The last line proves noncontainment by component orders. Each source component of order $`2w`$ or $`3w`$ must lie in a target component of at least $`2w`$, and no target has room for two such components. There are $k$ too few. No uniqueness of an internal decomposition under containment is assumed. The order $`v=O_r(n^2\log n)`$ is polynomial, and the surplus is logarithmic. If any particular positive surplus constant is desired at order $v$, choose the original constant small enough by the isolated-vertex reduction.

## One circuit for all histograms

From the original physical input compute $`p_i`$, the number of centres of triples with port index $i$, by positive threshold flags. At each possible centre take the OR over pairs of incident edges giving that index, requiring both bits. On the promise every centre contributes to exactly one index. The sum of $`p_i`$ is $`a_3`$ below and $`b_3`$ above. Consider candidate counts

```math
0\le z_i\le p_i,\qquad \sum_i z_i=a_3 . \qquad (37)
```

On each lower copy the unique candidate is its actual histogram. On each upper copy $`p-z`$ ranges over a subset of the vectors $`\Delta`$ in (35). There are

```math
M=\binom{\delta+h-1}{h-1}\le2^{\delta+h}=n^{O_C(1)}
```

possible difference vectors. The [residue construction](height.md#a-positive-way-of-passing-signed-information-twice) supplies both signs of each feasible count vector on the given input. In this application one fixed linear label works for all inputs, as follows.

Choose independent uniform coefficients $`c_i`$ modulo $`Q=1+\delta M^2`$. For any two different difference vectors, condition on all but one coefficient at which they differ. The remaining congruence has at most $`\delta`$ solutions since the nonzero coordinate difference has absolute value at most $`\delta`$. A union bound gives a choice making all $M$ labels distinct. Hardwire the coefficients. Within (37) the label of $z$ is that of $p$ minus the label of $`p-z`$. So distinct feasible vectors never collide at an upper input. No gate needs the exact label of $p$.

Make a positive table over index prefixes, sum up to $`a_3`$ and residue modulo $Q$. At index $i$ let choice $j$ use the flag $`[p_i\ge j]`$, incrementing the sum by $j$ and the residue by $`c_i j`$. Start at sum and residue zero. OR arriving transitions. Repeating with each choice forced, or excluded, gives both signs of each equality $`z_i=j`$ at an occupied final residue. Require occupancy there. The number and size of all these tables are polynomial since $`Q,h,n`$ are polynomial.

At an occupied residue adjoin $`n-z_i`$ copies of each $`F_{3,i}`$ to the physical link construction. The total number added is $`K-a_3`$ on **both** sides. A fixed set of that many slots of order $`3w`$ suffices. The signed candidate counts choose the constant edge patterns in these slots by prefix sums and comparison using ordinary logic on signed data, propagated in both signs by De Morgan's laws. All links from the original input remain positive. This realizes a lower copy of $L$ or an upper copy of $`U_{p-z}`$.

For each residue AND the $M$ separators against all $`U_\Delta`$ on those same wires and conjoin occupancy. OR over residues. At a lower input the unique occupied residue accepts. At an upper input every occupied residue fails the comparison corresponding to its actual difference vector. Empty residues fail directly. If the maximum pair price in (35) is $S$, this costs at most

```math
n^{O_{C,r}(1)} + QM S . \qquad (38)
```

This counts binary gates including the table transitions, routing and aggregation. It charges one copy per residue and difference vector. It makes no charge for an absent permutation of a gate. This proves that polynomial price on the listed adjacent-degree pairs implies the auxiliary polynomial bound.

## Recovering the auxiliary comparison from a listed pair

For the converse, on arbitrary labellings of (35) recover the underlying forest of units by positive gates.

First strip the clique product as in [the connected controls](footprint.md#many-possible-gains-on-a-connected-graph). At the base the only cycles are the added five-cycles, since the links join units along a forest and each tree edge is a bridge. For $`q\ge3`$ triangles detect exactly the edges inside clique fibres. For $`q=2`$ these are exactly the edges on at least two four-cycles, by minimum degree two and absence of four-cycles in the base. The number of fibre edges is fixed, so their two signs are available by thresholding away from each coordinate. Order fibres by least physical label and route the positive edges between fibres. For $`q=1`$ no preliminary step is needed.

In the recovered base mark the edges lying on five-cycles by positive enumeration. Their endpoints are exactly the cycle vertices. The total number of marked vertices is fixed at $`5\cdot2^h`$ times the common number of units. Obtain the other sign of each vertex mark by the fixed count. Keep each cycle edge and every edge with at least one unmarked endpoint. This gives exactly the internal edges of the units. Indeed the tree height is at least one, so no tree edge joins two leaf vertices. A link joins two cycle vertices and belongs to no cycle.

Positive reachability now identifies the units. Their sizes and number are fixed, so the number of pairs in the same unit is fixed too. Recover both signs and order the units by least label. Use these signs to route the positive edges between different units. This gives a graph of orders one, two and three with respective multiplicities $`a_1,a_2,K`$ or $`b_1,b_2,K+\delta`$. Its edge surplus is $d$ and its number of nontrivial components drops by $k$ by (36). The number of units is at least $n$. Apply the auxiliary threshold at $`a_2+K`$ on that band. The routing and all thresholds have polynomial binary price. This proves the equivalence for the listed family.

## Scope and checks

The auxiliary promise includes three degree levels starting at zero. The pairs (35) belong to the requested adjacent-degree scope. Equation (38) transfers a failure on the auxiliary task to this subfamily, or an upper bound on the subfamily to the auxiliary task. There is no converse claimed from the original short paths in (33) to the whole auxiliary task. The reductions make no general inference from unrestricted matching lower bounds.

[Ports.lean](Ports.lean) checks the statistic differences, the three count equations (34), the total of a feasible histogram difference, the padding arithmetic in (36), and the obstruction to an injection of components. All five declarations pass at trust zero with printed assumptions contained in `propext`, `Classical.choice` and `Quot.sound`. [ports.py](ports.py) checks all 128 label orders of the three paths in (33), 65 comparisons with 1,954 feasible histogram assignments, 70 ordered port pairs under tree automorphisms and 72 component and product recoveries. The graph arguments, positive circuit constructions, residue choice and asymptotics are hand proofs. The bounded-degree attachment and residue arguments reuse [the tree construction](footprint.md) and [the earlier card labels](https://github.com/amcnamara/research-complexity/blob/788a3d092ac571551c5224139986550532d5276c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-pair/cards.md#identifying-a-feasible-word-using-both-signs).
