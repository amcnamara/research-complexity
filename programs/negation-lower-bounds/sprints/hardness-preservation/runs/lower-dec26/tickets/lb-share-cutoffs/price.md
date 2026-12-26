# Polynomial cost before global monotonicity

**Candidate.** Under [the same length condition (1)](integers.md), all named K3 pins are realized by one edge-symmetric Boolean function of **ordinary** nonuniform size $`O(n^5)`$. The function is defined on the original labeled cube. Its graph rows may switch repeatedly. One positive DAG of size $`O(n^6)`$ gives separate outputs for **all** total weights. At each chosen weight the corresponding output matches all K3 incidences there, is monotone globally and uses a nested graph cutoff. The different outputs need not agree on a common cutoff. This distinction is essential for transfer.

The basis is binary AND and OR and unary NOT, including on inputs. Each occurrence in the physical DAG is charged once. Wires, fan-out and constants are free. Positive circuits use no NOTs. No efficiency in choosing the hardwired parameters is assumed.

## A small ordinary replacement for every seed

Work on each layer of the seed's $m$ named bits. Every nonempty proper support has orbit size $m$ under cyclic translation, since $m$ is prime. The actual seed is invariant by translating polynomial values. Thus each required count at such a weight is a multiple of $m$. Select the prescribed number of whole orbits, ordered by the minimum binary code among their rotations. On the two singleton layers retain the seed. This preserves each individual incidence as well as the total since cyclic shifts are transitive on positions. Consequently any disjoint composition of these replacement votes by the original logic preserves all its local profiles and pins. To check a pin fix it inside its own block, multiply the weight enumerators of the corresponding block answers and sum over accepting tuples of answers.

We will use the freedom to ensure both directions of pivotality at each seed position. Let $l$ be the number of evaluation points for the [fixed seed](https://github.com/amcnamara/research-complexity/blob/aa2631550f77590a8dc46c66d5c4146574b889cf/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host/family.md#the-fixed-output). It accepts some word of weight $l$ via the identity polynomial. It rejects some word of weight $`l+1`$. Indeed the chance that a uniform support of that size contains any valid image is at most
```math
m^c ((l+1)/m)^{\lceil l/2\rceil}=o(1)
```
since $`l=\Theta(\sqrt m)`$ and the degree bound $`c=O(l/\log m)`$. Include an orbit at weight $l$ and exclude an orbit at weight $`l+1`$ containing an extension of one of its members. One exchange of orbits suffices on the latter layer. There is a negative pivot, and a positive one along a path from the empty to the full input. Rotating supplies both signs at every position.

An ordinary circuit takes all rotations as wirings, compares the codes to one hardwired threshold per layer and tests the exceptional orbits by equality. One can first compute the lexicographically least code by a tournament of $`O(m)`$ comparisons and selections on $m$ bits. The weight tests use a shared prefix table. The seed costs $`O(m^2)`$ gates. The sum over all blocks and the tree above them is $`O(n^2)`$. Use $U,V$ from [equation (3)](integers.md#the-exact-equations) for AND and OR of the two **replaced** branch answers from now on. The cell counts and incidences in that fractional construction are unchanged.

## Rounding with a short list of prefixes

Fix one tree weight $h$ and graph weight $s$. Always include the tree words with $`U=1`$. Among words with $`U=0,V=1`$, the prescription in (3) uses fraction $`p_s`$. Associate to each prefix the vector sum of $`(1,x)`$ over all such eligible tree words $x$ of weight $h$ extending it. Start with the empty prefix of coefficient $`p_s`$. Keep coefficients zero and one fixed permanently.

At each depth split every still fractional prefix into its two children at the same coefficient. Their vectors add to the parent. As long as more than $`r+1`$ coefficients are fractional use linear dependence to move until one hits zero or one, preserving the entire vector sum. [Prefixes.lean](Prefixes.lean) proves the rational step `freeze`. Each depth thus creates at most $`2(r+1)`$ prefixes, and only $`O(r^2)`$ ever need to be stored. At the leaves round the last fractional entries down, giving error at most $`r+1`$ in every count. Test membership in the union of retained prefixes and eligibility. This costs $`O(n^3)`$ gates, even without sharing their initial segments. It works also in the dual direction by complementing inputs and output.

## Exact large adjustments with a polynomial number of comparisons

For the interior cells of [the transfer argument](integers.md#weighted-transfers-on-one-diagonal) it suffices to change each entry of the rounded data by at most $`2Q^{0.7K}`$, with the sum of the incidence changes equal to $h$ times the count change. We now arrange that **all** exchanges use words on which $`U=V`$. They cannot be affected by any of the prefix choices.

1. Reserve one cylinder of tree words with both branch outputs one for deletions and one with both zero for additions. A cylinder fixes a list of positions and leaves the remaining positions free, always intersecting with the required weight $h$.
2. For each ordered pair of positions in opposite branches reserve a pair of cylinders related by swapping the designated one to the designated zero. In the source branch expose a positive pivot for the departing one. In the other expose a negative pivot for the arriving one. The source word therefore has both votes one, the destination both zero. Fix the same sibling paths for the entire exchange. As in the [exposure count](integers.md#local-freedom-on-interior-tree-layers) this costs at most $`5mj^2`$ fixed positions, including the two exchanged positions. This construction uses the negative pivots intentionally.

Make the reservations pairwise disjoint. Choose $`100j^2`$ tag coordinates, one in each of that many distinct seed blocks, possible since the number of blocks grows exponentially in $j$. Every exposure above uses at most $`5j^2`$ blocks. Assign the free tag positions greedily, identically on a paired source and destination. There are at least $`2^{95j^2}`$ choices per reservation. Each previous tag forbids at most two choices and only $`O(r^2)`$ tags are required. Within a pair the two designated bits already distinguish the words. The total number of fixed positions is at most $`6mj^2`$ eventually. The number of completions per cylinder is at least
```math
\binom{r-6mj^2}{K-6mj^2}\ge Q^{0.9K}.
```
The swapped cylinders have exactly the same free positions and the same number of fixed ones.

Correct the count first with an initial segment of completions of the required length. A single comparison on the free bits takes $`O(r)`$ gates for any such quota, since it is used only on the specified layer. This increases the absolute incidence discrepancies by at most the count correction. Route the remaining integral zero-sum discrepancy from excess to deficient positions, using two cross-branch steps for positions in the same branch. Assign all units of a given directed transfer as a single quota on its cylinder pair. The total volume $`O(rQ^{0.7K})`$ fits even within one reservation. Identical cutoffs on the common free bits select exactly matched pairs. No other coordinate changes its incidence in such a pair.

Thus changing potentially superpolynomially many words still costs $`O(r^3)`$ gates per cell. Boundary cells use just the prefix rounding. Apply the [two-cell arithmetic](integers.md#weighted-transfers-on-one-diagonal) unchanged. There are $`O(n^2)`$ cells, each chosen by two weight tests. This proves the ordinary size bound. There is no use of extra randomness or padding for the adjustments.

## Positive gates for one requested total weight

Let $H$ be the ordinary circuit above. For each total weight $J$ use the Boolean function
```math
E_J(y)=[|y|\gt J]\ \lor\ \big([|y|\ge J]\land H(y)\big)
```
on the entire cube of $n$ bits, including padding. Alternatively apply the construction just on the active cube to keep every padding position ignored, with $J$ an active weight. The unpinned count and all one-incidences at weight $J$ match K3, which includes each one-pin at remaining weight $`J-1`$ and each zero-pin at remaining weight $J$ where defined. The full-length version may use padding outside that layer.

At weight $J$ a complemented input can be supplied by testing whether the other inputs contain at least $J$ ones. Propagate both signs through the DAG by De Morgan, with at most two positive gates per binary gate and exchanged wires for NOT. Use $`O(n^3)`$ gates for all the comparisons for a given $J$ by separate prefix tables. The two exterior tests force the required constant answers off the layer. This is the classical slice construction, compare [Wegener, Section 2, Definitions 2.3–2.4 and the Berkowitz comparison](https://www.sciencedirect.com/science/article/pii/0304397585902099). Thus even the sum of all the sizes is $`O(n^6)`$.

Every individual $`E_J`$ is increasing and symmetric in edge positions, so its graph rules are genuine cutoffs nonincreasing with the tree input. The outputs themselves satisfy $`E_{J+1}\le E_J`$. Selecting the answer at the actual varying weight would simply recover $H$, with no proof of monotonicity. In particular the calculation supplies no positive single-output shortcut to the joint problem.

## Finite and formal checks

[The seven-bit check](switches.py) uses a cyclic ballot for three consecutive ones. Swapping two whole orbits changes 14 words and preserves the full pins. The program verifies both directions at every bit, all 49 directed cross-branch choices in one orientation, 136 quota tests and 896 slice literals. Use `python3 -B "$ev/switches.py"` with the ticket path defined in [the first replay](integers.md). This is a test of the primitives. It does not implement the nonuniform choice of prefix coefficients on general lengths. The Lean step verifies movement to the boundary using a finite-dimensional dependence over rational numbers. The remaining construction and size charges are hand proofs.
