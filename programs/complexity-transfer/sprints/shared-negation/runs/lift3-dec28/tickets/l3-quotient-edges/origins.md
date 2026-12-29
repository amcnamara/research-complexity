# Two covers for unknown origins

**WINDOW · circuit · candidate.** In the [same physical comparison and matched systems](directions.md) there is a second joint receiver. It needs no common public point, even on a linear number of edges where the domains move among disjoint sets. Its two directions of correctness require different small covers. The partition that must work on a negative may depend on information that is unavailable on positives.

## Permitted reference tests

Use **any** sets $`R_e\subseteq B_e`$ given by positive circuits on the raw inputs. Intersect with block membership to enforce inclusion. The costs below allow $`O(P^5)`$ gates in total for these circuits. They can depend on the input globally. There is no output requirement on $`R_e`$. Write
```math
 A=|E|+\#\{\text{live nodes of }J\},\qquad
 B=\sum_e [R_e\ne\varnothing]+\#\{\text{live nodes grounded or in large classes}\}.
```
Count a node just once in the last term. A large class has size at least $w$. Both sums have positive cuts. Fix constants $`d,f\ge0`$, integers. In addition to empty and small-region failures, target a failure with an odd ungrounded class $C$ as in [the direction argument](directions.md#a-graph-of-short-directions), whose indicators are linear and annihilate all local directions. In particular this applies to an inconsistent region with $`r_v\le1`$ throughout, provided its odd class meets the next two conditions.

1. $`A-B\le d w`$. Thus few origins are missing and few live directions are unclassified.
2. On at most $`fw`$ edges do two members $`z,z'\in R_e`$ have $`\chi_{C,e}(z+z')=1`$.

The last condition permits arbitrarily many alternatives agreeing modulo the actual witness. Failure to specify a single origin on the input is harmless. Here the first condition is global. The [other receiver](receiver.md#which-failures-are-rejected) instead localizes its count inside a hidden component. Both tests can be used together.

## Two arbitrary members of a sparse family

For a graph with $`O(P)`$ sites and degree at most $D$, choose $`m=\lfloor\kappa\ell\rfloor`$ with a sufficiently small fixed $\kappa$. There is a family of at most $`P^{1/2}`$ subsets of sites with these properties for all sufficiently large orders.

* Every set of at most $`t=2(f+d+1)w`$ sites is contained in a member.
* In the union of **any two** members, all connected components have size less than $m$.

Here $`2\le w\le c\ell`$, with $c$ chosen after $\kappa,f,d,D$. To prove it, sample each site independently with a small constant probability $p$. Keep only draws containing fewer than a third of the sites of every connected set of exactly $m$ sites. For any prescribed set of at most $t$ sites condition on including all of it. Assume $`t\le m/12`$. A violation requires at least $`m/4`$ additional selected sites in one of $`O(P)\max(2,D)^{2m}`$ possible connected sets by double tree traversal. The conditional probability of any violation is at most
```math
                  O(P)\max(2,D)^{2m}2^m p^{m/4}.
```
First choose $p$ small enough that this tends to zero. Then shrink $c$ to ensure the size condition and $`p^t\ge P^{-1/4}`$. Each draw covers a prescribed set and survives with probability at least $`P^{-1/4}/2`$. With $`\lfloor P^{1/2}\rfloor`$ independent draws the failure probability per set is $`\exp(-\Omega(P^{1/4}))`$, sufficient for all $`\exp(O(\ell^2))`$ sets by a union bound. Discard the failed draws. Two surviving members together cannot contain a connected set of size $m$, and every larger connected set contains one. All sets are fixed in the wiring. This strengthens the use of a single separating coloring for the particular join required here.

## The order of the two tests

Use the positive score bins of $J$ and its separation signals as before. Select also $`j=\lfloor B/w\rfloor`$. Pass by default if $`A\ge(j+d+1)w`$. Thus the default never applies on a target. On a positive where it does not apply $`A-B\lt(d+1)w`$. For each root in a large class pass if grounded. Otherwise require

```math
       \bigwedge_{S\text{ in family}}\ \bigvee_{T\text{ in family}}
                    [\text{even is possible on the parts of }S\cup T] .
```

The parts are connected components of the union with all remaining sites singletons. Use the [positive part test](receiver.md#a-positive-test-with-the-indices-fixed) on genuine local points and exact internal agreements. On a boundary occurrence with value $a$ allow either sign if some $`z\in R_e`$ gives that sign for $`a+z`$ by the direction comparison. A zero difference has only the zero sign. There is no requirement to use the same candidate at the two ends in the circuit. Fold possible parities by OR of ANDs. Compare the number of passing large roots with the bin of the positive number of large roots as [before](receiver.md#combine-all-roots-and-the-reviewed-pair), excluding the ground node.

**Feasible system.** Take any $S$. In a common assignment, put both ends of every edge missing a reference or having a live direction neither large nor grounded in a set. With no default this set has at most $t$ sites. Choose $T$ covering it. Every edge that still crosses parts has a common reference and a classified difference for that reference. Using the same choice at both ends permits even. No bound on the number of disagreements among possible references is used.

**Odd target.** Choose $S$ covering the endpoints of the edges in condition 2. For every $T$ those edges are internal to parts. At a root in $C$ every boundary sign now available is correct for **one** fixed origin per edge. To see this, take any member of $`R_e`$ when nonempty, otherwise any member of $`B_e`$. An empty list of candidates allows no boundary sign. All available candidates on a crossing edge give the same value by linearity and the choice of $S$. Internal contributions cancel using the common assignment on that edge. Thus every available sum is odd. At least $w$ roots fail when $`|C|\ge w`$, and smaller odd classes are handled by the connected free-boundary tests.

There are at most $P$ ordered trials per root. Enumeration over all parts costs $`O(P)2^{O(m)}`$ per trial by bounded degree and alphabet. Choose $\kappa$ at the start so this exponential factor is at most $P$. Then these tests cost $`O(P^4)`$. The shared merged scores, origin tests, all counts, guard, actual pair and final answer cost $`O(P^5)`$ in total. The extra bin ranges are $`O(1+P/w)`$, giving the same $`\ell-\log_2w+O(1)`$ NOTs by one selector. There is no extra logarithm for the second cover, even at $`w=\Theta(\ell)`$.

## Movable pins and moving proper domains

Here are concrete positive choices. Group edges arbitrarily into bounded batches. For each batch choose a public family of tuples of nonempty affine subdomains, and one point of each subdomain in each tuple. Add those points to the corresponding lists if all the subdomains of the tuple are present. This needs only positive tests of every specified point. Choosing an antichain under componentwise inclusion gives unique candidates on matching batches. In particular use **all** tuples with a given total dimension. Within each such batch the edge dimensions, the positions and values of pins, the bases and all other labels can be unknown. The totals are only parameters of this test. They are never supplied by the input. The criterion still works on words with no such known totals whenever the two actual conditions hold.

For instance take the same total on every batch. Apart from $`O(w)`$ arbitrary exceptional batches, require that total and that all live differences be grounded or in large classes. This suffices with constants changed. A missing batch and a batch with multiple inconsistent candidates may both occur. In a two-edge batch one edge can be pinned anywhere and the other have any affine line, in either order. In batches of four, two adjacent pins can be released simultaneously while the other two blocks shrink. Another specialization uses a single-edge family of every line. This handles arbitrary unknown two-label domains on every effective edge in one connected parity system, including $`O(w)`$ further arbitrary changes of domains preserving the conditions. In the physical bit case the same test uses fixed totals of varying bits, allowing the locations and values of the remaining pins to vary. These examples impose no hypothesis on a positive. Simultaneous releases by **inclusion** on linearly many independent batches can defeat uniqueness. That distinction is tested separately.
