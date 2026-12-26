# Sharing comparisons across independently permuted blocks

**GLOBAL · structural lift.** Suppose both orbit promises can be presented on the same partition tree by unions, independent products and arbitrary permutations of equal-shaped child blocks. A positive separator can use one test per pair of local states at each physical node, with polynomial overhead regardless of depth. At a permutation node it suffices to charge local comparisons with nonnegative surplus **at most the parent surplus**. A fixed counting test derived from a missing matching works on all assignments of the children. No circuit for matching an unknown input matrix is used.

This applies to nested graph components and complete joins, even with many repeated isomorphic components. The ordinary premise is needed only for those terminal comparisons for which it is invoked. A lower bound at the end explains why a decomposition of raw edge coordinates alone does not suffice in general.

## The presentation

Fix a tree whose leaves partition the coordinates into nonempty blocks. Index states at its physical nodes. A state denotes a nonempty family of words of one weight on the coordinates of that node. At a leaf give the family directly. At an internal node a state is the union of listed alternatives of equal total weight. An alternative specifies child states and permits one of two operations.

* For an ordered product use a word of the specified state in each physical child.
* For a permuted product all children have the same coordinate layout. Assign the list of states to the children by **any permutation**, one per child including repetitions. Transport a state between identical layouts by the fixed coordinate correspondence.

Words in the assigned states are independent. Count the transported states at each physical node, so all comparisons are on fixed coordinates. Copies between layouts carry the entire lower subtree description with the same coordinate order. One can use an ordered product of separate permutation nodes to allow permutations within several classes. Alternatives allow finite choices shared among siblings. This is one exact presentation on each side. It is also enough to present larger promise families if there is **still** no containment from the first into the second.

### Local comparison

Use the first state as the lower promise, the second as the upper. A containment means that some word on the lower side is a subset of some upper word. A pair without containment admits a positive separator by brute enumeration, but its cost matters. If the lower weight is greater, a positive weight threshold suffices. For other pairs let $D$ be the upper weight minus the lower.

For two alternatives with no containment, write $`a_i,b_j`$ for child weights, $`1\le i,j\le s`$. If both products are ordered, some aligned pair must fail containment by independence. One can choose such a pair with difference at most $D$. Indeed an aligned negative difference already separates. Otherwise all differences are nonnegative and sum to $D$.

If either product allows permutations, make a fixed bipartite relation joining $i$ to $j$ whenever

```math
\text{child containment is possible from }i\text{ to }j
\quad\text{or}\quad b_j-a_i\gt D . \qquad (17)
```

A perfect matching would have only nonnegative differences. Their sum is $D$, so none could be greater than $D$. Thus every matched edge would be a genuine containment. Use the free permutation on one side to realize the matching and position the chosen child witnesses in the corresponding physical children. This contradicts the promise. This argument explains why (17) can discard potentially expensive comparisons without solving them.

By [Hall's theorem](https://pi.math.cornell.edu/~levine/18.312/alg-comb-lecture-16.pdf#page=1) choose a row set $U$ with neighbourhood $V$ of size less than $`|U|`$. At each physical child $p$ take the positive bit

```math
G_p=\bigvee_{i\in U}\ \bigwedge_{j\notin V} F_{p,i,j},
\qquad
G=\left[\sum_p G_p\ge |U|\right]. \qquad (18)
```

Here $`F_{p,i,j}`$ separates the transported child states. They lack containment, and their difference is at most $D$. Every physical child assigned a lower role from $U$ passes. On an upper input only physical children assigned roles from $V$ can pass. This proves the test on the entire product including both independent reassignments. Only the fixed deficient set and the child tests enter the circuit.

For a pair of union states with no containment, every pair of alternatives lacks containment. OR over lower alternatives the AND over upper alternatives of those tests. A lower word has a passing row and an upper word forces failure in every row. The construction is bottom-up. A reference to the same state comparison in a given physical position uses the same gate output, even when different permutations or different ancestors require it.

Let $L$ bound the sum of the numbers of nodes, states, alternatives, child entries and coordinates, after transport. With maximum price $S$ per required terminal pair, a loose bound on the total size is

```math
O(L^6+L^2(S+1)). \qquad (19)
```

There are at most $`L^2`$ state pairs and $`L^2`$ alternative pairs across the tree. Each alternative pair in (18) costs at most $`O(L^3)`$ binary gates, including unary prefix counts. Direct weight thresholds and union gates fit as well. The containment relation and choices of deficient sets are nonuniform advice. The proof makes no requirement about constructing that advice efficiently. The polynomial bound concerns one binary AND and OR DAG on the two entire promises with free wires, inputs, constants and fan-out.

## Graph application

Use a fixed hierarchical partition on the vertices, with the same unlabelled shape, internal operations and leaf orders for both templates. At internal levels the partition is into connected components, or into connected components of the complement within that part. Use the same choice on both sides, specified by depth or by previously identified part sizes. A common stopping rule determines the leaves. Thus between siblings all original edges are absent in the first case or present in the second. Different child shapes can occur in a node. The multisets of child shapes agree at corresponding nodes.

**Making the tree visible.** At a partition step compute the list of all within-component vertex pairs by positive reachability, keeping the previously established parent restriction. Its count is common by the shape. For a complement step take the dual of reachability, which computes nonreachability in the complement by positive gates on the original edge bits. Parent indicators are already available in both signs, so use the required signs on dualization. The count of the resulting list is again common. One can index each list by the original vertex pair and use a separate case for each rule, giving zero outside the relevant parents. The [fixed-count threshold](https://github.com/amcnamara/research-complexity/blob/d8591da4f06ebadfd41fb39f70ddf98ae9bf06f9/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-pair/cells.md#exact-information-in-a-positive-circuit) gives both signs of every membership relation. For the complement case recover same-component membership inside the parent by taking the opposite sign. This costs a fixed polynomial over at most $n$ strict levels on $n$ vertices.

With both signs available on the hierarchy, sort children by their unlabelled shapes, breaking ties by least input label, and sort vertices inside terminal blocks by label. One can assign shape numbers from the bottom by comparing the operation and sorted child lists to the at most $`2n`$ shapes of a fixed tree without unary nodes. This uses ordinary polynomial computations on signed bits. Route the **positive** input edges to the selected positions using AND and OR. Omit the fixed cross edges. This preserves the edge surplus. The resulting two families fit the presentation, using free permutations among children of equal shape and arbitrary vertex relabelling within terminal graphs. In particular if two presented words had a containment, mapping along their positions would extend across the identical cross edges to a containment between the original graphs. The use of an input order does not require recognizing the original labelling.

It follows that polynomial separation holds under the [ordinary premise](https://github.com/amcnamara/research-complexity/blob/b15465a734400869584c53d8e7ca4b4048d11c89/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-pair/star.md#the-equal-weight-case-already-contains-one-test-against-all-alternatives) whenever reached terminal orbit comparisons have bounded nonnegative surplus. Use the [bounded recurrence](https://github.com/amcnamara/research-complexity/blob/d8591da4f06ebadfd41fb39f70ddf98ae9bf06f9/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-pair/lift.md) there. A simple sufficient condition is that edge counts of terminal templates of each one order lie in an interval of fixed length. For an unconditional version it is enough that terminal orders are $`O(\log N/\log\log N)`$, since enumerating all their vertex permutations costs polynomial size in $N$. More generally one can use any available terminal separator. There are only polynomially many transported states because each is a template subtree placed at a compatible physical node. No bound on the number of possible labellings or on the number of affected edge positions is used.

For example use arbitrarily many components of one common order with all component weights $t$ or $`t+1`$. The total surplus can be logarithmic even with large components, repeated roles, and many possible matches. If each side is a different multiset of the same total weight this would reduce directly to the ordinary premise. Here (18) also works with unequal total weights. At the other extreme one connected component at the root, with connected complement and no further partition, leaves the original price as a terminal obligation.

## An obstruction for raw coordinates

The preceding signed change of coordinates matters. Consider exact descriptions of just one orbit on the original edge positions, the graphs consisting of a $`k=\lfloor n/2\rfloor`$ clique and isolates, $`n\ge4`$. If each leaf covers at most $`(1-\eta)N`$ positions for a fixed $`0\lt\eta\lt1`$, any such description has size $`2^{\Omega_\eta(n)}`$. This holds even if a whole arbitrary terminal family counts as one entry.

First, four distinct clique words obtained by two independent binary changes on disjoint coordinate sets are impossible. View the four words as a two by two array. At any vertex its degrees have zero mixed difference, since each incident coordinate changes along at most one axis. A degree is zero or $`k-1`$, so membership of that vertex in the clique depends on at most one axis. If both axes produce distinct graphs there must be a vertex varying along each. Their edge, the product of the two membership bits, then varies along both, a contradiction.

Discard unreachable or empty alternatives. Each varying state at a fixed physical node has a unique outside context. If two different outside words occurred with this state, either of two inside words could be substituted in both contexts by independence, producing the forbidden four words. For the same reason an alternative cannot have two independently varying child states.

Trace a generated word from the root, following the unique varying child of its used alternative whenever there is one. A permuted child is followed in the physical slot where it occurs. The trace stops in a varying leaf state or at an alternative whose child states are all singletons. At the latter stop a fixed ordered product gives only one possibility. For a permuted product of $s$ singletons with $`s\ge4`$, there cannot be two disjoint pairs of unequal child words. Swapping each pair independently would give the same forbidden rectangle of full words. Unless all but at most one of the children are equal, two such pairs exist. Indeed if the most frequent word occurs at least twice, pair two copies with two different positions outside its class. Otherwise take any four. Thus this stop contributes at most $s$ assignments, or at most six for $`s\lt4`$. Its outside context was fixed.

At a varying leaf the fixed outside labels include a matching of size at least $`\eta N/(2n)`$ by greedy edge removal. A fixed value on one edge permits at most three of the four possible membership patterns at its endpoints. Hence the number of cliques at this stop is at most

```math
2^n(3/4)^{\eta N/(2n)} .
```

The root has $`\binom nk\ge2^n/(n+1)`$ words. Summing over stops forces the stated exponential size, including any repeated use of states at different physical positions. This proves a limit for exact descriptions of the raw orbit. It leaves open supersets, input-dependent reindexing and arbitrary positive circuits. Indeed, for this very orbit one can identify all nonisolated vertices by degree at least one on the promise.

## Attribution and checks

Compare the common variable tree in [Pipatsrisawat and Darwiche, AAAI 2008](https://aaai.org/Papers/AAAI/2008/AAAI08-082.pdf), and the child matching recurrence of Edmonds and Matula as reviewed by [Abboud et al., journal version, p. 27:18](https://www.weizmann.ac.il/math/AmirAbboud/sites/math.AmirAbboud/files/uploads/Subtree%20Isomorphism%20Revisited.pdf#page=18). The use here fixes a **failed** matching in advance, converts it to a positive counting gate on one input and limits the surplus charged at every child. This use of Hall's theorem concerns child compatibility, independently of any hard matching instances. Priority remains open.

[Blocks.lean](Blocks.lean) checks pruning of excessive gaps, the two cardinality guarantees for (18) and the binary degree identity used in the rectangle argument. All three passed at trust zero with printed axioms contained in `propext`, `Classical.choice` and `Quot.sound`. [blocks.py](blocks.py) checks 12,052 child tables including 747 with relaxed entries and 4,065 with multiple perfect matches. It checks 15,044 deficient sets, 126,260 clique pair sums and 1,796 disjoint swap cases. Use the [replay commands](incidence.md#boundary-and-checks) with these file names. The existence of a deficient set uses the cited theorem. The constructions, counting estimates and complete graph arguments are hand proofs.
