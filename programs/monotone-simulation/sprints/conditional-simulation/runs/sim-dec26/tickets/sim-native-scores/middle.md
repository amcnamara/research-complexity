# Exact middle weight and one labelled physical witness

The obstruction persists if a simultaneous score is requested **only on high words of exact middle weight** having at least an eighth of all labels pivotal. It also admits a structural placement on the links of one fixed physical clique, even with a prescribed small forbidden support and a central shift. A false positive below shows why this does not settle the problem for correct native placements.

## Balance the weight without exposing a local pattern

Use [the construction](construction.md), with $b$ left blocks and $P$ inputs. Add $`m=b^2/8`$ fresh inputs, each with two raw copies outside all required positions. Keep $k$ unchanged. The new even length $`P'=P+m`$ is less than $`3b^2/2`$. The new vector has $`2P'`$ nonconstant outputs and the same slope two.

Under the old law $\mu$ the weight has mean $`P/2`$ and variance $`O(P)`$. Here are details because a high-variance mixture need not admit the following repair.

* The left blocks are independent with symmetric count intervals and variance $`O(b)`$ each.
* At a vertex take the sum of the two counts. The two intervals are reflections, so this sum has mean $n$ and variance $`O(n)`$. These sums are independent across vertices and independent of the left blocks.
* Conditional on all the left bits, the signs $`\sigma_e H_e`$ in [equation (9)](construction.md#a-distribution-on-simultaneous-successes) are pairwise independent fair signs. This follows from the [small-set sign calculation](patterns.md#conditioning-on-a-small-set-of-sign-products) for sets of one and two rows. Hence the separate majority blocks are pairwise independent fair blocks under this conditioning, since their draws depend on the signs only through their own required majorities. Their total has conditional mean $`bs^2/2`$ and variance $`bs^2/4`$.

Add these three centered totals using $`(x+y+z)^2\le3(x^2+y^2+z^2)`$. No independence between the vertex and majority totals is needed.

The selected rank breaks in an expected fraction $`1/2`$ of left blocks. Thus a fraction at least $`2/5`$ break with probability at least $`1/6`$. For large sizes each contributes at least $`15b/32`$ present labels breaking that one requirement, giving at least $`3b^2/16\gt P'/8`$ labels. Trim $\mu$ to this event intersected with

```math
\left||x|-P/2\right|\le C\sqrt P .
```

Choose fixed $C$ large enough by Chebyshev that the intersection has probability at least $`1/12`$. Trimming multiplies the local likelihood bound by at most twelve. Given such $x$, choose the $m$ fresh bits uniformly at weight $`P'/2-|x|`$. This lies within $`O(\sqrt m)`$ of $`m/2`$ and is feasible. For any prescribed $`l\le m/2`$ of these bits, the likelihood ratio against fair bits is bounded by a constant, uniformly in the old word. Indeed the ratio is at most the largest fair atom on $`m-l`$ bits divided by the prior mass of the desired count on $m$ bits. These are $`O(1/\sqrt m)`$ and $`\Omega(1/\sqrt m)`$, respectively.

Every width in [the quantitative bound](scope.md#even-growing-query-budgets-have-a-loss) is $`o(m)`$. Integrate over the retained old words. We have a law supported **entirely** on the desired half layer with the same projection estimate up to a constant factor. The fair budget is still measured on the free cube as in the score criterion. Therefore [the score obstruction](construction.md#what-suffices-for-an-obstruction) and its [quantitative extension](scope.md) still hold.

## Host the one conjunction

For an explicit test of the missing premise, use $`v=100b`$ old vertices, $`V=4v`$ physical vertices, $`n_0=\binom v2`$, $`N=\binom V2`$ and central old weight $`w=\lfloor n_0/2\rfloor`$. Reserve the $`P'`$ labels among the cross links of a fixed balanced three-partition of the old vertices. On those labels use the new vector. On each remaining link use two copies of the raw bit. The arity bound is $`k\le v`$ and the positive cost remains [equation (8)](construction.md#one-fixed-vector-and-one-fixed-witness) with free wiring.

Fix a physical set $W$ of size $`V/2`$ in advance. For **any** forbidden support of $`o(V^2)`$ links, place one copy of each of the $`bs`$ requirements on different eligible internal links of $W$. Place every other nonconstant output on separate eligible links outside the internal links of $W$. This fits since $`bs=o(v^2)`$, the internal link count is asymptotic to $`2v^2`$, the remaining capacity to $`6v^2`$, and there are only $`2n_0\le v^2`$ nonconstant outputs in all.

Set all remaining internal links high. Among all constant positions set a total of

```math
c=\lfloor N/2\rfloor-2w
```

high, counting those internal constants. This fits since $`c/v^2\to 7/2`$ and the constant capacity divided by $`v^2`$ tends to seven. All forbidden links are constant. We obtain full-cube mass $`c+2|x|`$ with exact middle physical weight on the old layer, and the required clique on $W$ tests just the fixed conjunction. Fixing nonreservoir labels does not change this test.

**Correctness fails.** Fix $`w-P'/2`$ other cross links high and all remaining nonreservoir links low. There is room since cross capacity is $`v^2/3+O(1)`$, $`w\le v^2/4`$ and $`P'\lt3v^2/20000`$. Every reservoir word of the trimmed law now gives a three-partite graph at weight $w$, hence no old half-clique. Its physical image contains the clique on $W$. The local prediction failure therefore survives these numerical, support and witness restrictions. Equivalence on all old graphs of the promised weight is an independent and essential hypothesis.
