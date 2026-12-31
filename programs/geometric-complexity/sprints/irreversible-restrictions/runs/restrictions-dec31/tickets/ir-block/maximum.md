# Every largest admissible partial graph has the same one-helper obstruction

**RESTRICT · [signed](../../../../../../OBLIGATIONS.md) · author theorem on a supplied representation**
[Graph and prices](patch.md) at `1201f160e5e27d7837763fbfaa7dad6289f2a711` · [Earlier budget (6)–(8)](../ir-internal/progress.md) at `89754e41e1547341321780aa8361183a4a5e91d9` · [Shared input operation](glue.md) at `ed3c7a99e6ca4a63b599ac10ce3795038d95a6b5`

## 1. Order of choices

Start with any size $`M=G(m)`$ homogeneous minimum for the full scalar support on all real prices. The statements also hold with any larger original graph. Put $`n=m-\lceil2\log_2(m+1)\rceil`$ as in [the graph](patch.md), and let

```math
 C=\left\lfloor M f(n)/f(m)\right\rfloor
 \quad\text{or}\quad C=\lfloor(1-\delta)M\rfloor
```

for the record tests or a fixed fraction $`0\lt\delta\lt1`$. Use $`C=\Theta(M)`$, as holds for each fixed degree, the near-cubic test and the fixed fractional test. For all large sizes the [reviewed bound](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) makes $`C=\Omega(m^2\log m)`$.

First try [the explicit compressed child](patch.md#5-a-generated-prefix-of-prescribed-dimension). If this meets $C$ we already have a reduction. Otherwise we construct an equivalent supplied representation, one spanning list, one selected pair of probes and one set of proposals. This is the branch relevant at a hypothetical strict record. The only reliance on the record in this alternative is to exclude a direct success. We will allow **every** generated partial graph in (7), all real linear maps, arbitrary orders, all changes on inactive regions, and entirely new comparisons. Our conclusion applies to **every** maximizer of dimension under (7). The starting representation after adding the operations is not claimed minimal.

The graph has $`l=2r+1`$ independent pair scores on a patch, with $`r=\Theta(m^2)`$ internal nodes and $`j=l/3`$ bottom nodes. Choose

```math
 B=\lfloor r/2\rfloor,\qquad u=C-1-r-B,\qquad T=u+r.
                                                                  \qquad (8)
```

Thus $`u\gt0`$ for large sizes and the earlier budget $`1+T+B=C`$ is tight, counting one comparison for the common lift. Smaller positive allowances for the same space also work.

Let $L$ include raw child readings and the common lift, and take the generated prefix $`U_0`$ of [patch Section 5](patch.md#5-a-generated-prefix-of-prescribed-dimension) of dimension $u$ over $L$. Retain those independent proposals and the $r$ last hinges of the tree, omitting the rest. Let $W$ be their span over $L$ including the scalar. Write $`F_v`$ for the true maximum at node $v$, with the fallback included at the root. Equivalently

```math
 W=U_0+\mathrm{span}\{F_v:v\text{ internal}\}.                 \qquad (9)
```

Indeed the actual proposed hinge at a node is $`Y_v=F_v-F_{\rm first\ child}`$ by [patch (3)](patch.md#4-which-mixed-gaps-survive), including the changes on the negative region. The leaves are linear, so triangular substitution in either direction proves (9). The root is $`h_n`$. We prove below that $`\dim(W/L)=T`$ and that the nonscalar proposals need outside readings even to be generated.

**Optional implementation keeping all surviving hinges.** In the selected ordinary part before the tree there are $`M+4D_m+1`$ positions, including the old copy, margin and trim. Use [patch (1)](patch.md#2-two-controls-one-common-price) in place of each of these hinges except the selected $u$. For

```math
 h=M+4D_m+1-u
```

this adds $h$ to $P$ and $`2h`$ to $Q$. The controls are the same. All those unmodified gaps were zero at both centers, each new pair is hit twice in total and both individual executions and the base still give the old values. All other incoming values used in the true averages are unchanged. The omitted ordinary readings are now linearized in the trial. The survivors in the two retractions and controls are zero on the child, so (9) is exactly the span using **all** ideal surviving hinges. This costs $`O(m^2+M-C)`$ extra starting gates in total. It is $`o(M)`$ for the fixed-degree and near-cubic record tests. For fixed fractional deletion the additional cost of this optional change can be order $M$. Voluntary omission in the original construction always costs only the [original excess](patch.md#4-which-mixed-gaps-survive). Neither version earns credit for the extra comparisons.

## 2. Count what any new computation must supply

Take the open neighborhood of the retained test price from [patch Section 3](patch.md#3-a-patch-and-a-surjective-input-for-the-old-copy). Every member of $`U_0`$ is affine there. Restrict to independently varying the $l$ pair prices by small increments. Each leaf reads a common constant plus its own increment. The fallback loses. On this region each $`F_v`$ is the maximum of the leaves below $v$.

For each $v$ choose any two leaves in different children. They can be tied as the two winners there with all other node maxima affine near that point. Set all remaining leaves of that subtree distinctly lower, all outside it distinctly higher. Descendants have unique winners since the pair separates at $v$, and every proper ancestor has an outside winner. Scale to stay in the neighborhood. The jump in slopes of $`F_v`$ is the difference of the two coordinate vectors. This proves independence modulo $`U_0`$ and the dimension claim in (9).

Now take **any** finite generated space $S$ containing $L$. It need not contain $`U_0`$. Set

```math
 i_0=\dim((S\cap U_0)/L),\qquad
 d=\dim((S\cap W)/(S\cap U_0)),\qquad
 e=\dim((S+W)/W).
```

The earlier $`i(S)`$ is $`i_0+d`$. Project $`S\cap W`$ onto the $r$ coefficients in (9). Take all nodes appearing with nonzero coefficient in any projected vector, and include their internal descendants. Call this set $A$. We have

```math
 d+e\ \ge\ 2|A|\ \ge\ 2d,\qquad e\ge d .                        \qquad (10)
```

**Proof.** Process any witnessing graph for $S$ in order. Substitute a comparison locally whenever its hinge value is in $`U_0`$ plus the earlier span. On the common neighborhood all the terms used from $`U_0`$ are affine, so this produces a local graph for all readings in $S$ using exactly $`\dim((S+U_0)/U_0)=d+e`$ hinges. This does not require generating any omitted $`U_0`$ signals in the new graph. It grants their affine restrictions for a lower bound.

Collect the linear parts of the raw terms in these remaining gaps after affine substitutions, on the pair slice. Their span contains every difference between slopes of a given reading on two open pieces. Indeed every hinge slope on a linear piece belongs to the span by induction, while a linear bypass has the same slope on both pieces. One can refine the two pieces by all actual signs, including identically zero gaps. Thus the span has dimension at most $`d+e`$.

At any node with nonzero projected coefficient the tie just constructed isolates its contrast, regardless of all other signed coefficients. Differences across its children span **all** pairwise differences in that subtree, by subtracting contrasts to a common leaf in a different child. This includes every descendant. For each node in $A$ take the two contrasts of the leftmost leaves of the second and third child against the leftmost leaf of the first. These $`2|A|`$ vectors are independent. The indicator of each designated second or third child subtree evaluates to one on its own contrast and to zero on every other one. A proper descendant's two endpoints are together inside or outside, and a proper ancestor uses only leftmost representatives, none inside that nonfirst child. This gives the first inequality. The projection of dimension $d$ uses at least $d$ nodes, proving the rest.

In particular, a space supplying the scalar has the root in $A$ and needs $`d+e\ge2r`$. A space contained in $W$ can generate no new tree direction at all. This avoids the case where all the proposed signals other than the scalar already form a generated space.

## 3. Every maximum under the prior budget

Write $`p_*=\lfloor Bu/(T-B)\rfloor`$. For a space satisfying $`Te\le B(i_0+d)`$ we have

```math
 (T-B)e\le Bu,\qquad
 \dim(S/L)=i_0+d+e\le u+2p_* .                                 \qquad (11)
```

Here $`p_*\le B\lt j`$. Equality is attainable. Start with $`U_0`$ and complete $`p_*`$ disjoint bottom triples by the ordinary inner maximum and the last hinge, omitting their inactive terms. This uses at most two comparisons per triple, gives $`d\ge p_*`$ and hence by (10) gives exactly $`d=e=p_*`$. The floor inequality verifies the budget.

Thus **every** maximum-dimensional admissible $U$ contains $`U_0`$ and attains $`i_0=u,\ d=e=p_*`$. Equation (10) forces $`|A|=p_*`$. Its projected space is the full coordinate space on this set, which is closed under taking internal descendants. These and only these tree maxima are available modulo $`U_0`$. At least $`j-p_*=\Omega(m^2)`$ bottom receivers remain unavailable. The physical order puts them before the upper nodes, so the first unavailable proposed hinge of (1) in [the block rule](glue.md#1-which-functions-have-to-agree) is one of them.

For every strict generated enlargement of this **same** $U$, subtract $`e=d=p_*`$ from (10). It follows that

```math
 \Delta e\ge\Delta i,\qquad T\Delta e\gt B\Delta i .             \qquad (12)
```

The strict comparison holds since $`T\gt B`$ and the two increments sum to a positive integer. One new outside direction allows at most **one** new independent desired reading. Conversely every untouched bottom receiver can be opened alone with the single inner helper in [patch Section 4](patch.md#4-which-mixed-gaps-survive). Hence the bound is attained, even at the first unavailable hinge. It defeats every threshold of at least two. The threshold here is $`\lceil T/B\rceil=\Theta(M/m^2)`$, at least logarithmic. At putative near-cubic records tending to zero it is $`o(m/\log^2 m)`$, well below the number of individually repairable receivers.

### The overlap of two active regions

The obstruction has a direct sign interpretation independent of treating each desired output as a fixed graph label. In (10) at a maximum all the available raw slope span is exhausted by the $`2p_*`$ contrasts inside the covered subtrees. No covered subtree contains an untouched bottom triple. On the slice varying just untouched leaves, all functions of $U$ are locally affine. In fact in the local realization used for (10) each raw gap term is constant on that slice, so each of its hinges is constant there by induction. Only the affine terms can vary.

Choose two such triples. In each keep $`b,c\gt a_1`$ and vary $`b-c`$ through zero independently. Both desired outputs are strictly positive throughout this open box. Their inputs cannot be changed there. Each has a kink across its own equality plane, and these planes are distinct. A single $`H(g)`$ with $`g\in U`$ has at most one affine wall in this box. To produce the first input as a linear combination it must bend exactly at the first plane, up to nonzero scaling of the defining form. Once that output is positive it creates no other wall here. At a point of the second plane off the first, all available inputs for the second are affine and it cannot be recovered by changing its inactive region. The reverse order has the same problem. Opposite outgoing signs for a **fixed** helper would pose no problem. The required helper itself is different. Equation (12) also excludes interleaved changes through arbitrary other desired combinations, beyond this direct test.

## 4. What changing the target space can buy

Keep a maximum $U$ as above for comparison. For another proposed space $`W'`$ define $`c=\dim((U+W+W')/(U+W))`$. Any subset or recombination of old proposals has $`c=0`$. A changed comparison can add at most one dimension to $c$ when its downstream target functions stay unchanged. Recompute the functions when they change too.

For an enlargement $`U'\supseteq U`$ the new desired count $`\Delta i'`$ is the dimension of the intersection of $`U'/U`$ with $`(U+W')/U`$. It is at most $`\Delta i+c`$. The total increment $`\Delta i'+\Delta e'=\Delta i+\Delta e`$ does not change. Therefore

```math
 \Delta e'\le1\quad\Longrightarrow\quad\Delta i'\le 1+2c .        \qquad (13)
```

This holds without prescribing any inactive values or order.

**Sharp swap.** Suppose $`2c+1`$ distinct untouched bottom nodes can be chosen away from the first-child chain of the root. Choose $`c+1`$ to repair and $c$ to omit. Replace the $c$ omitted last-hinge proposals by the ordinary inner helper values $`H(b-c_{\rm leaf})`$ of the first $c$ nodes to repair, using the shift freedom of internal (3). Here $`c_{\rm leaf}`$ denotes the third leaf score. Keep all other desired functions unchanged and recompute their residuals. No helper has yet been built. The scalar stays in the proposed span by following the first-child chain.

To verify the price, completing any $k$ untouched triples from $U$ by their ordinary pairs of hinges supplies $k$ new desired directions. By (12) it adds exactly $`2k`$ dimensions, of which exactly $k$ are outside $`U+W`$. Thus the $c$ newly proposed helper functions are independent modulo $`U+W`$. The omitted hinge values were independent modulo $U$ and all the other missing hinge values. Indeed the already covered set is closed under descendants, so its maxima are also spanned over $`U_0`$ by just its own last hinges. Triangular substitution gives the claim on the remaining basis. Therefore the dimension $T$ is unchanged and $U$ has the same counts under the new budget.

Actually construct all $`c+1`$ pairs in order, changing the inactive inputs as in the graph. The extension now contains $`2c+1`$ independent new desired readings and costs one outside direction. This proves sharpness. In the near-cubic range one can consequently meet the **local** threshold by changing exactly $`\lceil(\lceil T/B\rceil-1)/2\rceil`$ dimensions. The old $U$ is then no longer maximal for the new space. This does not finish the scalar.

## 5. Allow discarding sunk work and replacing the scalar

Even after arbitrary changes of proposals, any child keeping $`U_0`$ available must have at least $`1+u+2r`$ comparisons. To see this without assuming the common lift gate, take the child span over just the raw price inputs. The original $`U_0`$ has dimension $`1+u`$ over them since its lift hinge is nonlinear. The local substitution proof of (10) applied to the scalar alone still forces $`2r`$ dimensions outside $`U_0`$. It only needs an affine restriction of that space near the test price.

Consequently any completely new scalar graph within $`C=1+u+r+B`$ must abandon at least $`r-B`$ independent dimensions of $`U_0`$ modulo raw prices. More precisely its intersection with $`U_0`$ over raw prices has dimension at most $`1+u-(r-B)`$. This allows all changes of basis, all free reuse of slots, and entirely different gaps. It does not exclude abandoning those readings. Ordinary specialization of the original copy after discarding the whole wrapper is always available at its actual strict count. No claim requires a child designer to retain the prefix.

The example disproves a general implication from individual repairability with inactive-region freedom to a successful common block on the specified supplied proposals. It also quantifies a way around that implication. It leaves open finding more useful proposals, a different pair of probes or a cheaper scalar from an actual minimum.

## 6. A control with no change to the minimum parent

Here is a different quantifier. At **any sufficiently large putative near-cubic record along a sequence tending to zero**, keep the minimum itself, $`P=M`$. One can still force the failure in (12) by an adverse choice of **shifted proposals**. We give the construction to delimit what a theorem uniform over proposals could say. There is no assertion that these choices are forced by the execution averages.

Use $`f(m)=m^3/\log_2^2(2m)`$ and the record budget $C$. The [spanning list calculation](../ir-minority/mixture.md#3-finding-a-large-deletion-budget-in-the-adverse-family) at `8be8fb880225435466488cd68ab1913381ec0090` gives one sublist with at least $`H_0=\lfloor c_0 m^2/\log_2 m\rfloor`$ unique hits, for some absolute $`c_0\gt0`$. Add its probes in any order until this count first reaches $`H_0`$. The change upwards in one step is bounded by the strict count of the added probe, which by [brief (4)](../../../../SPRINT.md#expose-a-smaller-problem-and-eliminate-strict-comparisons) is less than $`3kM/m=o(H_0)`$. This uses no monotonicity of the count. For just this prefix take the actual directional runs, the base on raw retained prices with zero auxiliary coordinates and the same compensating base weight as in [glue](glue.md). Thus

```math
 Q=\Theta(m^2/\log m)=o(r),\qquad M-C=o(Q).
```

Pay for the following common **child** preprocessing separately. On retained prices alone use [patch (2)](patch.md#3-a-patch-and-a-surjective-input-for-the-old-copy) with $`D_n`$ in place of $D$, the retained part of the reference price, and all radii four. There are no auxiliary coordinates in this operation. Write $`\phi(u)`$ for the resulting trimmed price. The same margin argument and common shift using the retained $`x_2`$ single give a vanishing open patch and surjectivity respectively. Let $L$ consist of the raw readings and these preprocessing signals. Charge their compressed count $`b_0\le4D_n+1`$. All are affine near the reference price. Nothing in the original probes is re-evaluated on trimmed inputs when forming the averages.

Let $`d_0`$ be the independent count over raw prices of the minimum's **base** execution on the child. Necessarily $`d_0\gt C`$ by the record. Evaluate that base instead on $`\phi(u)`$ as part of a proposed new child. Its readings together with the trimmed coordinates have dimension $`D_n+d_0`$ by surjectivity and vanish throughout an open set. Thus the base hinges in this new computation have at least $`D_n+d_0-b_0`$ dimensions over $L$. Now set

```math
 B=Q,\qquad u_0=C-b_0-r-B,\qquad T=u_0+r\le M-Q .
```

For large sizes $`u_0\gt0`$ by the reviewed bound. Take a generated prefix of $`u_0`$ independent such hinges over $L$ as $`U_0`$. For the tree use the original retained leaf scores and fallback $`h_n(\phi(u))-4D_n d(u)`$ at the root. Its maximum equals $`h_n(u)`$ by the same two cases in patch Section 3. All its last hinges are proposed with their true competitor inputs, the bottom inputs being $`\max(b,c)-a_1`$. One may also use $`f-2H(-f)`$ for a bottom input since the required output is unchanged.

Assign the prefix and the $r$ last hinges in order to $T$ surviving positions. Omit the others. At each assigned position use the shift equal to the newly specified input minus the actual $`\bar g_i`$ in [internal (3)](../ir-internal/internal.md#2-sum-the-errors-before-requesting-any-signals). The residuals there are recomputed, including the output residual. This names desired functions without providing any free new signal. For example, a complete implementation supplying the prefix and scalar can pay $`b_0+d_0+2r+1`$ for preprocessing, the whole compressed base on the trimmed input, the tree and the extra root competitor. This exceeds $C$.

Equations (9)–(13) apply verbatim with $`u_0`$ as the prefix dimension and $`b_0`$ in place of the single lift charge. Indeed $`B\lt r/2`$ eventually and all local slope and generation hypotheses are unchanged. The discard bound is again $`r-B`$ over raw prices. Here $`\lceil T/B\rceil=o(m/\log m)`$ so there are enough untouched triples for the sharp swap. This version rules out demanding success for **every** budgeted set of proposals on a minimum at those putative records. The supplied graph in Sections 1–5 has the stronger connection to the unshifted inputs. Neither argument excludes a favorable choice on a minimum.

## Checks

[Maximum.lean](Maximum.lean) proves independence from the contrast tests, the attainable integer budget, equality of all counts at a maximum, the swap bound and the discard inequality. Lean 4.19.0 reports subsets of `propext`, `Classical.choice` and `Quot.sound`. [maximum_check.py](maximum_check.py) checks 160 tree contrasts and isolating ties, 396 integer budget triples and nine swap counts. The graph interpretation, slope isolation, lower bound, all-price application and availability of the replacement signals are by hand.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-block
python3 -B "$d/maximum_check.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Maximum.lean")
node graph/github_math.cjs "$d/maximum.md"
```
