# One layer of shared comparisons on the remaining walls

**Supervisor candidate for [signed reuse](../../../../../OBLIGATIONS.md).** After a fixed initial graph, the cost in physical maxima of a single final layer is exactly a coloring number on the missed patches. The edges are small inconsistent systems of linear equations, with one required nonzero reading. The test allows the earlier comparisons to be reused in arbitrary signed sums. It imposes no requirement on their values outside the patches served by a given final comparison.

A local test can be very misleading. On $`k=2n`$ bits there are initial graphs for which **any $n$ remaining patches can share one comparison**, but the whole remainder needs at least $`\lfloor 2^{n/3}\rfloor/n^5`$ comparisons in that layer. Each open region of fixed earlier choices meets at most one remaining label. The full example spends exponentially many gates to restrict which patches remain. A polynomial part alone has the same obstruction on a specified subfamily. This difference in scope is important for $`L(k)`$.

## A linear criterion

Use the [brief](../../../SPRINT.md). A word $x$ has singleton and distinct pair indicators $`p(x)`$, normal $`H_x=(1,-p(x))`$ and gap $`h_x(w)=H_x\cdot w`$ at $`w=(a,y)`$ of dimension $`D=1+k(k+1)/2`$. All gaps are nonnegative on the high cone. A simple wall has one zero and all other gaps positive. Require coverage on its entire generic part after removing proper within-wire vertex cuts. The raw real coordinates and zero are free. Count every physical binary addition and maximum once at arbitrary depth, including shared, repeated and discarded uses. Some physical maximum must have a nonpoint maximizing face at each required price. There is no output.

Fix an initial graph $B$ with $b$ maxima. A final layer takes sums of its wires and raw prices as inputs to further maxima. Sums can be shared arbitrarily. No new maximum feeds another. Let $C(B)$ be the fewest new maxima needed. Each new input gap is a linear combination of raw prices and the $b$ maximum values, since all additions expand linearly. Conversely any rational combination is an input gap up to positive scaling. Clear denominators, split the two signs and use binary doublings and additions. This separately pays for the sums. In particular a test with integer coefficients of at most $u$ bits costs $`O((D+b)(u+1))`$ additions even without sharing between tests.

On a generic simple wall already covered by $B$ nothing is required of the layer. Else all faces in $B$ are points, since a nonpoint sum has a nonpoint child. Take the finitely many open patches on each missed wall where all the attained slopes are fixed. These are relative open sets in that wall, with an ambient neighborhood of linearity around each point. We may use one representative per label and slope pattern. Remove additional proper cuts for convenience. Density suffices because the set where some physical maximum has positive exposed height width is closed by finiteness, and at generic contacts a nonpoint direction is parallel to $H_x$.

Modulo the raw columns, take a rational basis of the $b$ columns of **ambient slopes** restricted to these patches. Write $`r\le b`$ for its size. At a patch $P$ of label $x$ let

```math
      A_P:\mathbb Q^{D+r}\longrightarrow\mathbb Q^D
```

map a coefficient vector to its local input-gap slope. Its raw part is the identity. Set

```math
 K_P=A_P^{-1}(\mathbb Q H_x),\qquad a_P(v)=(A_Pv)_0,\qquad
 \dim K_P=r+1 .
```

A collection $S$ fits one comparison exactly when

```math
  \exists v\in\bigcap_{P\in S} K_P\qquad
                    a_P(v)\ne0\quad (P\in S).                       \qquad(1)
```

Indeed both inputs are locally linear, so their distinct slopes must differ by a nonzero wall normal on a relative open subset. A finite union of proper cuts cannot cover such a patch. Conversely (1) gives a nonpoint face throughout every assigned patch. This also proves that a finite successful layer can assign one of its own comparisons to each whole patch even if it has several witnesses.

For a concrete certificate use the rows of $`(A_Pv)_j+p(x)_j a_P(v)=0`$ for all base coordinates $j$ over all $P$ in $S$. Failure means that for some $P$ its height row $a_P$ is in their row span. If no such dependency holds, each height is separately nonzero somewhere on the solution space. A finite union of proper subspaces cannot cover that rational vector space, giving (1) simultaneously.

**Small obstruction.** From a failed family start with the patch $P$ whose height is forced to vanish. Intersect $K_P$ with more of the spaces, adding a patch only when the dimension strictly drops. At most $`r+1`$ additions give the entire intersection. Thus failure already occurs on at most $`r+2`$ patches. Put a hyperedge on each such failed set. Coloring with no monochromatic edge is equivalent to completion by one comparison per color. In particular

```math
               C(B)=\chi,\qquad M(k)\le b+C(B),                      \qquad(2)
```

where $M$ is the comparison minimum and the empty family costs zero. If $B$ is obtained by removing any terminal maxima from a comparison minimum, its exact completion cost equals the number removed. Here terminal means there is no later maximum using the removed maximum, even through sums. Otherwise (2) would lower the minimum.

All successful colors admit polynomial coefficient bit lengths in initial physical size $s$ and $D$. Use actual maximum columns as basis. Slopes have entries bounded by $`2^s`$ by induction. An integer kernel basis over the rationals follows by picking independent rows and pivot columns, using cofactors to clear the common pivot determinant for each free coordinate. The minors have $`O((D+b)(s+\log(D+b+1)))`$ bits by the determinant expansion. With $h$ patches, some combination using coefficients in $`\{0,\ldots,h\}`$ avoids every forbidden hyperplane by the grid count, since each excludes at most a $`1/(h+1)`$ fraction. We can take $`h\le2^{k+b}`$ by one binary choice per maximum per label. Hence the stated physical realization has separately bounded additions.

## What a minimum forces after dropping positions

Take $`2\le n\le k`$. Fix an arbitrary assignment of these patches to $t$ proposed new comparisons. If

```math
                            b+t\lt M(n),
```

there are at least

```math
       \frac{1}{r+2}\sum_{j=0}^{k-n}\binom{k}{j}                    \qquad(3)
```

monochromatic failed sets of size at most $`r+2`$ with **pairwise disjoint sets of labels**. A label may occur several times inside one set.

Take a maximal such packing. Delete its labels. All remaining color classes satisfy (1), so one graph with at most $`b+t`$ maxima covers all remaining labels. If fewer than the binomial sum were deleted, the remaining labels would project onto a full $n$-cube on some positions. Indeed a family realizing no full $n$-projection has at most $`\sum_{j=0}^{n-1}\binom{k}{j}`$ elements. Split at the last bit and induct on the union and intersection of slices, the latter missing every full $`(n-1)`$-projection. This gives the bound by Pascal's identity.

Set the omitted prices to zero. Each smaller simple contact lifts to a multiple tie including a retained full label. Approach along that label's simple wall by subtracting a small Hamming penalty against other words and adjusting height for the constant. Avoid the finitely many proper cuts there. Positive exposed height width survives the limit and coordinate projection, contradicting $M(n)$. This proves (3) by [the projection argument](../tickets/ac-charge-pruning/traces.md).

In particular if $M(k)$ is polynomially bounded, take arbitrarily late record lows of $`M(k)/k^d`$ for any fixed exponent $d$ larger than a bounding degree. At these sizes $`M(k-\lceil\sqrt k\rceil)\ge (1-O_d(1/\sqrt k))M(k)`$. Every attempt saving a fraction $`f(k)/\sqrt{k}`$ of the comparison minimum with $`f(k)\to\infty`$ by such a layer must then face (3) for **each** assignment. The unanswered step is to force an assignment with too few disjoint obstructions on a prefix cheap enough to give this saving.

## Small groups can all pass while the common layer is exponential

Take $`k=2n`$ sufficiently large, with $n$ core and $n$ spare bits. Put $`m=\binom n2`$ and $`N=\lfloor2^{n/3}\rfloor`$. Use the spare pair prices as $`U_1,\ldots,U_m`$. Let $q$ range over the raw height and all core singleton and pair prices.

**A finite incidence choice.** There are distinct core words $`x_i`$ and binary vectors $`z_i\in\{0,1\}^m`$, for $`1\le i\le N`$, satisfying both conditions.

1. Every at most $n$ augmented vectors $`(1,z_i)`$ are linearly independent over the rationals.
2. For every real $`(n+1)\times(m+1)`$ matrix $F$, fewer than $`n^5`$ indices have $`F(1,z_i)`$ a **nonzero** multiple of $`(1,-x_i)`$.

First choose the $z_i$ independently and uniformly. In any ordered list of $j\le n$ distinct indices the probability the last augmented vector lies in the span of its predecessors is at most $`2^{j-1-m}`$. A subspace of dimension $d$ contains at most $`2^d`$ binary vectors by projecting injectively to $d$ coordinates. The sum of $`N^j2^{j-1-m}`$ over these lengths tends to zero. Fix successful vectors.

Now choose the $x_i$ independently and uniformly. Repetitions have probability at most $`N^2 2^{-n}`$. To treat all matrices, consider the zero patterns of the linear equations in their entries testing height zero and each singleton coordinate plus its proposed bit times height zero, for every index and **every** possible core word. Among at most $`L=N2^n(n+1)`$ equations the vanishing ones are determined by a spanning subset of at most $`(n+1)(m+1)`$ equations. Hence there are at most $`(L+1)^{(n+1)(m+1)}=2^{O(n^4)}`$ patterns. This count is independent of the sampled words. Each pattern permits at most one matching word per index with nonzero height. The probability of $`n^5`$ matches anywhere is at most

```math
                  2^{O(n^4)} N^{n^5} 2^{-n\cdot n^5}=o(1).
```

Fix a successful assignment. No randomness is used at a price.

**A bank of comparisons.** Use all positive parts of

```math
                       U_j,\qquad U_j+q .                             \qquad(4)
```

There are $`O(n^4)`$ physical gates. On a patch with signs given by $z_i$ (all forms in group $j$ positive for bit one and negative otherwise), the difference of the corresponding two positive parts has slope $`(z_i)_j`$ times the coordinate vector for $q$. Together with the raw $q$, these give arbitrary affine dependence of each core slope and the height on the entries of $z_i$. Conversely every resulting slope is affine in the bits there.

For each index take the full label $`X_i=(x_i,0^n)`$. Its simple wall has a relative open patch with exactly these signs. For example take core singles $`2(x_i)_j-1`$, core pairs and mixed pairs zero, and height $`|x_i|`$. Take the spare pair prices to be $`\pm 2(n+1)`$ with the prescribed signs. Make each spare singleton below $`-2(m+1)(n+1)`$. All competing labels score strictly lower. Scaling supplies arbitrarily small absolute gaps. For arbitrarily small **normalized** margins one may instead move a single spare singleton to just below zero with all other spare singles sufficiently negative. Adding only that bit then gives an arbitrarily close competitor. All forms (4) keep their signs.

**Making these the only missed patterns.** Add the comparison $`\max(0,-h_x)`$ for each full label other than the $X_i$. For each $X_i$ and each form $f$ in group $j$ of (4) add the comparison

```math
       \max(0,-h_{X_i}-[\sigma_{ij} f]_+),\qquad
       \sigma_{ij}=2(z_i)_j-1 .                                      \qquad(5)
```

Here $`[u]_+=\max(0,u)`$, and $`[-f]_+=[f]_+-f`$. As throughout, a signed gap $`u-v`$ uses the physical maximum of the nonnegative-coefficient sums $u,v$ with $v$ subtracted when referring to its signed positive part. Thus (5) uses one new comparison per form, consuming the bank and sums only. This entire initial graph has cost $`O(2^{2n}n^2+N n^4)`$ sharing label sums. Every gate is counted.

On a simple $X_i$ wall all tests for other labels are strict in the zero direction. A zero form in (4) already gives a nonpoint maximum. If any sign disagrees, the corresponding penalty in (5) vanishes on a neighborhood and (5) has the genuine nonzero normal. If all signs agree every test is strict. Consequently the remaining patches are precisely those on the indicated walls with the indicated signs, up to proper cuts. On all these patches the extra signed positive parts are identically zero locally. Their physical outputs differ from zero by the corresponding earlier sums. Hence all ambient slopes available to any final comparison still depend affinely on $z_i$ there. In particular a region with one fixed pattern of choices cannot meet two missed labels, since the $z_i$ are distinct.

**The two costs.** For any at most $n$ indices use independence to prescribe the height and core parts of $`H_{X_i}`$ as rational affine functions of $z_i$. Implement them by the differences from (4), with zero spare components. This one comparison serves all patches of those labels. For any single comparison in any proposed layer, projecting its slope to height and core singletons produces some $`F(1,z_i)`$. Each served patch forces the nonzero alignment in condition 2. Thus the layer needs at least $`N/n^5`$ distinct maxima. Even fractional weights on comparisons totaling at least one at each patch would have to sum to at least this much, by counting one patch per label.

The lower count already applies to the polynomial bank on the specified patches. Removing (5) and the other label tests changes which **other** patches remain. The local upper bound on every small family was proved for the larger initial graph. No lower bound here applies to an arbitrary sequence of adaptive layers or to arbitrary redesign of the initial graph.

## Comparison, controls and verification

I compared [BUILD's fixed precision repairs](../tickets/ac-build/repairs.md), [the wall table](wall-rank.md), [value rank](value-rank.md) and [CHARGE's trace restriction](../tickets/ac-charge-pruning/traces.md) on `0efd26c263c2bf72a72c94051cdb4ae1cb9a4dc8`. BUILD can require exponentially many comparisons inside a single linear region. Here different missed labels have different regions and even all small subfamilies can share a comparison. The restrictions in (1) use common coefficients, with no height matching away from assigned patches.

I also checked [ESCAPE's pruned rank example](../tickets/ac-escape-pruned-rank/pruned-rank.md) at `c934d1e0d30bc7d91e5072061d61d592fdf33ef9`. Its large value rank under pruning concerns retained wires. If the comparison inputs may be replaced freely, the one-label terminals can use just raw gaps and the incidence machinery can be omitted. This costs $`2^k`$ comparisons on the original cube, already smaller than that example. It gives no such saving on genuine minima. No independent verdict is attached to those results here.

Exact contacts, including arbitrarily thin margins, are necessary. Approximation and the exact subtraction identity confer no cost bound on a replacement layer. Ties supplied simultaneously by several maxima and shared earlier sums cause no double charge. Additional unused comparisons and irrelevant breaks are allowed and counted. They can change the available slopes, so the example specifies its whole initial graph. No optimizer, extraction, class conclusion or claim of priority. Independent review remains open.

[SharedLayer.lean](SharedLayer.lean) proves the subspace intersection bound, simultaneous rational nonvanishing, the combined local criterion and uniqueness at nonzero height. Four Lean 4.19 reports list only `propext`, `Classical.choice` and `Quot.sound`. The [integer fixture](shared_layer.py) checks all 256 label gaps at 1,024 prices on eight bits. There are 16 missed sign patterns. The first four binary entries of each pattern are the corresponding core bits and the other two are zero. All 560 triples admit interpolation. In all 8,008 six-element sets the full core normals have rank six and the augmented patterns have rank at most five, precluding one comparison. This small fixture tests the mechanism separately from the asymptotic existence proof. The geometric correspondence, projection, counts and costs are written arguments.

```sh
D=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/reports
python3 -B "$D/shared_layer.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/SharedLayer.lean")
```
