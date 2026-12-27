# Even many fixed uniqueness tests can miss the same word

The [cycle example](limit.md) as first stated admits a simple response. Delete the same cycle labels before the uniqueness test on every input. Here is a variant defeating that response including a large list of predetermined alternatives. A different linear-size one-NOT answer on the variant distinguishes this limitation from circuit hardness.

## The filters being compared

Count witnesses as **slopes and right sides**, ignoring the choices of realizing table offsets. Fix a partition into blocks of at most $b$ host vertices. A filter gives an arbitrary allowed subset of label assignments on each block. A label at a vertex specifies its incident slopes and right side. The filter keeps a witness when it passes every block. It succeeds on a negative if **exactly one** actual witness remains. Give this test the benefit of perfect recognition of uniqueness at no cost. Blocks and predicates can change between filters. They are fixed before the input and inspect the proposed labels only. Taking a conjunction of conditions whose variable interaction graph has the degree bound used below also works.

This covers the sufficient uniqueness condition from [the local pruning test](https://github.com/amcnamara/research-complexity/blob/79d997fc471f24135a695d148b0d44f9291dbf96/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/bob.md#the-producer-of-the-single-negation) after fixed deletions in the examples below. All actual witnesses are nonidle at every vertex and survive all sound support pruning, so two surviving witnesses imply ambiguity at a live site. The comparison concerns a list of individually isolating tests. It does not model a proof that combines several nonunique searches, or a filter chosen using arbitrary information about the input.

## Three possible states of each cycle

Keep the graph, the uniform even edge set $F$ in $J$, and the $`t=|\mathcal D|=\Theta(P)`$ disjoint bounded cycles of [the example](limit.md#variable-cycles-and-independent-local-choices). Independently choose one symbol for each cycle.

* With symbol zero, remove the cycle from the primary graph and leave its own addresses free.
* With symbol one, include the cycle in the primary graph.
* With symbol $`\ast`$, use the split in the example. Remove it from the primary graph and impose its own zero parity on the two cycle positions at each of its vertices.

In every case the primary graph still contains the cubic core and all requests and has degree two or four. Use the fixed primary charges as before. The actual odd witnesses, for fixed $F$, are exactly the binary strings on the $t$ positions consistent with the symbols, with $`\ast`$ free. Indeed all noncycle edges retain the primary or free roles from the example. At a cycle vertex both edges external to its cycle are primary. An odd witness must include the entire primary graph by connectivity of that graph. For a split cycle both orientations of its two incident coefficients agree around the cycle and either choice is possible. For the other two types the bit is forced. Outside the cycles all local labels are independent of these choices. On a cycle the witness label depends just on its bit, with the same right side for every state.

All [preprocessing and region failures](limit.md#why-the-common-preprocessing-and-messages-cannot-rescue-the-test) remain valid. The counting of crossing patterns only uses $F$ and the edges of $J$. It remains uniform even after the cycle symbols are chosen.

## Vertex blocks, with a different partition for every test

Let $`1\le b\le C\ell`$, $C$ fixed. Even $`2^{\Omega(P/b)}`$ fixed filters can be defeated simultaneously, with a sufficiently small implicit constant in the exponent. The negative can still have $`2^{\Omega(P/b)}`$ actual slope witnesses. Simultaneously avoid the crossing templates and zero-output masks of [the method bound](limit.md), at the exponential rate there.

For each filter make a graph on the $t$ cycles by joining two if one of its blocks touches both. Its degree is at most $Db$ for a fixed maximum cycle order $D$. Choose $`r=\lfloor c t/b\rfloor`$ positions uniformly without replacement with $`c\gt0`$ sufficiently small. For one fixed graph the probability that fewer than $r/2$ selected positions are isolated within the selection is $`2^{-\Omega(r)}`$.

To verify this, expose the selection in random order. Given the past, a new position has an earlier neighbor with probability at most $`rDb/(t-r)\le 2^{-24}`$ by the choice of $c$. For any prescribed set of times multiply these conditional upper bounds. A union bound gives probability at most $`2^r(2^{-24})^{r/8}=2^{-2r}`$ of at least $r/8$ such times. On the other hand if more than half the selected vertices have a selected neighbor, then conditional on the unordered set the expected number with an earlier neighbor exceeds $r/4$. Each nonisolated vertex has probability at least half to follow a particular neighbor. Since the count is at most $r$, it exceeds or equals $r/8$ with probability at least $1/8$. This proves the estimate.

A union bound gives one selection for which every listed filter has at least $r/2$ isolated positions. Freeze all other positions outside the selection to zero. Choose independent uniform ternary symbols on the selection. Fix $F$ avoiding the listed crossing patterns and masks. For one filter, its conditions on each isolated coordinate now factor from all the other coordinates, since no block mentions that coordinate together with another selected one. At each isolated coordinate the filter allows a fixed subset of the two bits. Of the three input symbols at most two leave exactly one allowed bit. Thus the probability of success for this filter is at most $`(2/3)^{r/2}`$.

For example take at most $`2^{r/10}`$ filters. Both union bounds have room to spare, and with probability tending to one at least $r/4$ symbols are stars by the variance bound for a binomial variable. This proves the claim. For constant-size blocks both logarithms are linear in $P$. The sparse choice is important when different vertices of the same cycle can appear in different blocks.

## Sharp count when whole cycles are kept together

There is a sharper two-sided answer for filters that factor into disjoint groups of at most $b$ **cycle bits**, even with a different grouping for every filter. On the full ternary family of $t$ cycles, the least number of such filters that isolate on every face has binary logarithm

```math
\Theta\!\left(\frac{t}{b}\log_2(1+b)\right)
\qquad (1\le b\le t).
```

This calculation fixes $F$. Each block can be an arbitrary Boolean condition on the bits in its group. Only the number of filters is priced here.

**Lower.** Use independent uniform ternary symbols. In a block of size $j$ condition on the number $i$ of stars. The resulting face is uniform among dimension-$i$ faces. For any subset $A$ of the binary cube let $`p_i`$ be the probability that this face contains exactly one point of $A$. Couple the faces in descending dimension by starting from the full cube and fixing a uniformly chosen remaining coordinate to a fair bit at each step. Every dimension has the required uniform law. Once there is a unique point, the next step loses it with probability one half and then no point can return. Hence $`\sum_i p_i\le 2`$ by a geometric series. Under the unconditioned distribution the success probability is at most twice the largest atom of a binomial variable with parameters $j,1/3$, which is $`O(1/\sqrt j)`$ by the factorial estimate at the mode. For each fixed $`j\ge1`$ it is strictly below one uniformly over subsets. A set hitting every zero-dimensional face would be the whole cube and miss uniqueness at dimension one. Thus the probability is at most $`(1+j)^{-c_0}`$ for a universal $`c_0\gt0`$.

Block success probabilities multiply. Since $`\log_2(1+j)/j`$ decreases, their product is at most $`2^{-c_0(t/b)\log_2(1+b)}`$ for **each** grouping. Taking the union proves the lower bound.

**Upper.** Partition into $`\lceil t/b\rceil`$ groups. In a group of size $j$ choose a uniform integer $i$ from zero through $j$ and include each bit string independently with probability $`2^{-i}`$. For a face with $d$ stars the choice $i=d$ isolates with probability at least $1/4$, including $d=0$ where it is certain. Thus a product test isolates any fixed face with probability at least $`(4(b+1))^{-\lceil t/b\rceil}`$. With $`\lceil 2t(4(b+1))^{\lceil t/b\rceil}\rceil`$ independent tests a union bound over the $`3^t`$ faces leaves positive probability of covering all of them. Taking logarithms gives the claimed order. This is existence of a deterministic list. It does not supply random gates in the separator.

## An adaptive computation using one NOT

There is an $O(P)$-gate separator of **all full positives** from this entire variable family, including all address translations. It never chooses an orientation on a variable cycle. Use the known set $J$ and the known cycle positions $`\mathcal D`$.

At every vertex outside these cycles consider the nonidle parity labels that include every incident edge outside $J$'s edge set. For each label form an OR of the ports violating it. A one means removed. Each negative in the family leaves exactly one candidate there, since its star is a full affine hyperplane with nonzero slope and the required positions all belong to the primary graph. The same holds under address swaps with the adjusted right sides. Accept if some vertex has no candidate, using only positive gates. Accept also if some vertex has at least two candidates. For this second test negate once the AND, over all vertices in question and all pairs of distinct candidates there, of the OR of their two removal bits.

It remains to handle exact uniqueness outside the cycles. For each label bit the AND of removals of candidates with the opposite bit gives its positive rail, and likewise for its complement. At each internal edge of $J$ accept if the two selected slopes disagree, by these rails. Otherwise compute the possible total of the selected right sides outside the cycles by the two-rail XOR recurrence.

For one cycle and a proposed bit $`\theta`$, take the possible parity bits at each vertex using its two external positions and, if $`\theta=1`$, its two internal positions. ORs of ports suffice. Add the possible sets around the cycle as in [the parity recurrence](affine.md#optional-long-parity-checks). Intersect the two resulting possible sets for $`\theta=0,1`$. Every global row gives an external parity sum that belongs to **both**, since internal addresses are counted twice. On a negative at least one of the two choices is the actual primary pattern and fixes the resulting bit to the sum of its witness right sides there. The intersection can only narrow this set.

Finally accept if zero is possible after adding these cycle sets to the total from the other vertices. On a positive that reaches the last test, all internal coefficients of $J$ agree and all remaining noncycle edges have coefficient one at both ends. Every edge contribution cancels. On a negative the total is either unavailable or forced odd by its primary witness. No earlier acceptance guard fires. These are constant-size operations per port, vertex or edge plus one linear accumulation. All possible-set indicators and all rails use binary positive gates, apart from the single charged NOT. Off-guard values on a nonunique input do not matter since the guards are ORed into the final answer.

Thus the examples limit a particular means of **isolating** masks, even when combined with the region and template tests. They are cheap with a different shared implementation. An unrestricted lower bound cannot simply price the list length.
