# A cheap invariant rank reverses the degree vote on the actual projections

**Supervisor · native · candidate barrier.** Uniformly averaging the positive tests from the [degree sweep](degree-sweep.md) can prefer a no input to a yes input on two adjacent weights. This happens even with an increasing, vertex-invariant rank with polynomial positive cuts and exact tests on every level of each projection used in the sweep. The example is a cycle. Its matching function itself is easy. The question is what the averaging argument can infer from a supplied rank.

[NATIVE's triangle example](https://github.com/amcnamara/research-complexity/blob/c627cf42db0ee0a106a16c21f11f0847cec310b2/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/contrast.md) gives large ranges by switching to other graphs with the same degrees. Here the large ranges occur **between two projected inputs**. We also check the sign of the resulting vote. This leaves open the choice of a better rank, the [different array test](https://github.com/amcnamara/research-complexity/blob/c627cf42db0ee0a106a16c21f11f0847cec310b2/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/sweep.md) and unrestricted matching bands.

## One pair and one rank

Use $`h\ge4`$, $`m=2h`$, $`V=12m`$, $`N=\binom V2`$, $`f=6m-h-1`$. On shores indexed modulo $h$ take edges $`(a,a)`$ and $`(a,a+1)`$. All are essential since the two alternating matchings partition the cycle. Take the diagonal matching $x$. For $y$ delete $`(0,0)`$ and add $`(1,2),(2,3)`$. Thus $`|x|=h`$, $`|y|=h+1`$ and the left vertex zero is isolated on $y$.

Use exactly the [selector projections](degree-sweep.md#one-chain-and-many-active-selectors) $`A_{ip}`$. Selector $i$ is active, $`0\le i\lt m`$. The first $i$ rows are full and the rest after it are empty. The active row has the real flags and $p$ dummy ones, $`0\le p\le m`$. Write $`M=m(m+1)`$ for the number of placements.

For **every** native graph and $`0\le j\le h-2`$, mark the vertices of degree at least $`f+m+j+1`$. Let $`B_j`$ indicate that at least $`f+j+h+1`$ marked vertices each have at least $`f+j+1`$ marked neighbours. Set

```math
r=5\sum_{j=0}^{h-2} B_j,\qquad L=5(h-1)+1.
```

This rule uses no labels. For each $j$, first count degrees, then count incident edges with a marked other end, then count marked vertices meeting the second threshold. All tests increase with the edges. Unary counts on $d$ bits use $`O(d^2)`$ binary AND and OR gates. Thus $`O(V^4)`$ gates suffice for all $j$ and all rank cuts together with free fan-out. There are $`L=O(V)`$ available rank values. For these projections, even after relabelling, one representative per flag and two conjunctions joined by OR give a positive test on every level for this host.

Even three pairs in the [bijective game](https://github.com/amcnamara/research-complexity/blob/c627cf42db0ee0a106a16c21f11f0847cec310b2/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/game.md#what-the-game-tests-see) preserve this rank. The first bijection must pair vertices of equal degree. Holding the first vertex, the second must pair neighbours by degree because the next placement can check the second vertex's degree. Hence the first bijection preserves the number of marked neighbours at every threshold. It preserves each qualifying count and thus every cut. The obstruction is specific to the degree argument.

## Evaluate without choosing labels

At test $j$, all $f$ fillers are marked since even the distinguished filler has degree $`f+2m`$. All $i$ full selectors are marked. No empty inactive selector, padding vertex, spare or isolate is marked. The active selector is marked just when the active row has at least $`m+j+1`$ ones. Each column has degree $`f+m+i`$ plus its active bit.

* If $`j\gt i`$, there are no marked columns and at most $`f+i+1`$ marks in all, too few.
* If $`j\lt i`$, every column is marked. All fillers and full selectors qualify by their filler and column neighbours. All real columns qualify from the fillers and full selectors alone, so both words pass.
* At $`j=i`$ precisely the selected columns are marked. Put $`s=|x|`$ or $`|y|`$ as appropriate, and let $e$ indicate that the active selector is marked. Fillers and full selectors each have at least $`f-1+h\ge f+i+1`$ marked neighbours. Each selected real column sees the fillers, full selectors and at least one compatible selected real column. Indeed at most two other cycle edges meet a given edge. A selected dummy sees just $`f+i+e`$ marks. The active selector qualifies whenever marked. The qualifying count is therefore
  $`f+i+s+e(p+1)`$.
  This always passes for $y$. For $x$ it passes exactly when $`h+p\ge m+i+1`$.

Consequently all differences $`r(A_{ip}(y))-r(A_{ip}(x))`$ are nonnegative. Each is five for $`0\le i\le h-2`$ and $`0\le p\le h`$. Their sum is at least $`5(h-1)(h+1)\gt M`$. Relabelling leaves every value unchanged.

For each placement sum [test (25)](https://github.com/amcnamara/research-complexity/blob/c627cf42db0ee0a106a16c21f11f0847cec310b2/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/rank.md#ranks-exclude-lists-at-the-same-length) over cut indices $`1,\ldots,L`$. The sum is the rank plus the matching answer, irrespective of off-level behaviour. The yes advantage totals $M$ from the answers and loses **more than** $M$ from ranks. Thus the uniform expected vote has the wrong sign. This is a failure before sampling. It says nothing against a different weighting or new tests.

Also compare $`A_{ip}(x)`$ with $`A_{i,p-1}(y)`$ for the same rows and $`1\le p\le h`$. Their common degree multiset has index $`2mi+p+h`$ and the rank difference is five. These $`h(h-1)`$ indices are distinct. Thus even the sum of ranges restricted to projected points exceeds $`3M/4`$.

## What if every other projection needs level tests too?

There is a conditional extension. Suppose a weight-dependent common rank $w$ with $`O(N/\log N)`$ values, polynomial positive cuts and positive level tests for **all** allowed projections exists at these orders. This is the kind supplied by [logarithmic bands](https://github.com/amcnamara/research-complexity/blob/c627cf42db0ee0a106a16c21f11f0847cec310b2/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/rank.md#when-the-common-rank-only-uses-weight) if available. Form $`w+r`$. The number of values allowed stays of the same order. To test its cut at $t$, take the OR of $`[w\ge a]\land[r\ge b]`$ for all available indices with $`a+b=t`$. For its projected level $t$, conjoin each such term with the original projected test at $`w=a`$. On that level both lower guards force equality. There are polynomially many terms, all positive. Weight monotonicity of $w$ cannot reduce the adverse difference at fixed placement, and it is constant on each of the equal-weight comparisons.

Thus even under this extra existence premise, an arbitrary supplied rank can fail the vote. This implication does not establish that premise. In the unconditional example only the cycle projections have been provided with level tests. The [sufficient range bound](degree-sweep.md#hypotheses-and-result) remains valid.

## Verification

[degree_test.py](degree_test.py) constructs every adjacency list for both words at all 2,110 placements for $`h=4,5,8,12,16`$. It checks the individual cut values, rank sums, exact degree multisets and index counts. [DegreeTest.lean](DegreeTest.lean) checks the sum guards, the count threshold and both strict margins with Lean 4.19.0 at trust zero and warnings fatal. The reported axioms are `propext`, `Classical.choice` and `Quot.sound`. The graph argument and circuit composition are hand proofs. Independent review and priority are open.

```sh
r=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports
python3 -B "$r/degree_test.py"
(cd lean && LEAN_PATH='' "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true --stdin) < "$r/DegreeTest.lean"
```
