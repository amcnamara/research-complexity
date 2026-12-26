# One completion cancels all tests with a small triangle component

This result works in the opposite direction from [the completion ceiling](ceiling.md). It shows why the previous disjoint tests alone cannot decide the question.

## Statement

Use the [block parameters](deficit.md) with $`b_k\ge3`$ and let $`3\le d\le\min(b_k,m-2)`$. There is a single permutation-invariant signed completion with the prescribed moments through $k$ rows such that, after source deletion and placement,

```math
Y(W)=0\qquad\text{if some directed triangle in }W
\text{ belongs to a connected component of at most }d\text{ labels}.
\qquad (20)
```

Use undirected connectivity of the graph of required comparisons. The rest of $W$ is arbitrary, even if all its remaining labels are mutually compared. In particular **all** the triangle and disjoint star tests of [the dyadic grid](../ge-order-scales/grid.md#the-fixed-columns) and [the integer-size extension](../ge-order-scales/local.md) at `a969b73a9fd97699e123f2f2761f01ef8f2c5132` vanish simultaneously. Symmetry and agreement on covered observations alone do not force those tests to detect the measure. The new completion makes no claim of a small peak on the entire family of columns.

Write $`\chi_{ij}=1`$ for $i$ beating $j$ and $-1$ otherwise, so that $`\chi_{ji}=-\chi_{ij}`$. For each graph of pairs $H$ take the product $`\chi_H`$ in any specified orientations. Moment prescriptions below change sign under reversal of one pair. Each prescription therefore defines a signed measure by the character basis on the comparisons. The constructions commute with relabeling.

## First step · factor small components

Let $`\mu_0`$ be the [exact cutoff completion](deficit.md#block-and-observables), setting every uncovered character to zero. For a character graph $H$ let $`H_1,\ldots,H_a`$ be all its components of size at most $d$ and let $`H_*`$ be the remainder. Denote uniform transitive expectation by $`E_{\rm ord}`$. Prescribe

```math
\mu_1(\chi_H)=\mu_0(\chi_{H_*})
\prod_{j=1}^a E_{\rm ord}(\chi_{H_j}).
\qquad (21)
```

Isolated vertices contribute one. This formula retains all covered moments. Indeed take a cover of size at most $k$ and work under its marked law. Fix one such small component and specify the relative order of all its labels. Forget its markings one at a time. At each step, fix the retained ranks and the gaps of the other labels, including the gap of the label whose marking is removed. The outside character factors are fixed since all outside edges are covered by retained rows. If the desired order in the small component is compatible, slot choices on both sides of the removed rank have degree at most $`d-1\lt b_k`$ in that rank. This counts only the other labels of the component in the same gap. The rest fill the unused slots with constant multiplicity. Thus (1) of [the insertion calculation](deficit.md) removes the marking without changing the joint value. Once all its markings are removed, the relative order of the component is uniform by exchangeability even times the outside factors. Repeat for each component. This proves (21) on all covered characters, including mass one.

Let $W$ be a block subcube whose comparison graph contains a component $D$ as in (20). Expanding in characters separately inside and outside $D$, each monomial on $D$ splits into components of size at most $d$. Its moment factors as in (21), independently of the outside monomial. Uniform transitive orders on disjoint sets are independent. Thus on $D$ this expansion returns the transitive value of the required indicator, zero by the triangle. Consequently $`\mu_1(W)=0`$.

## Second step · correct source intersections

The zero value of an entire source star would not by itself preserve that conclusion after deletion. We change only moments of connected graphs with exactly one universal vertex, meaning a vertex adjacent to every other label. For a possible source $v$ let $`V'=V\setminus\{v\}`$ in the block. For $J\subseteq V'$ write $`X_J=\prod_{j\in J}\chi_{vj}`$. Consider any comparison graph $F$ on $V'$ with **no universal vertex on $V'$**, counting isolated labels as part of $V'$. When the minimum cover size of $F$ is at least $k$, prescribe

```math
\mu_2(\chi_F X_{V'})=-\sum_{J\subsetneq V'}\mu_1(\chi_F X_J).
\qquad (22)
```

Keep all other moments of $`\mu_1`$ unchanged.

* The prescribed graph has exactly one universal vertex, $v$, so its choice and the remaining graph are unique. For $J\subsetneq V'$ the graph on the right has no universal vertex at all. Thus the prescriptions do not interfere.
* Any cover of the prescribed graph by at most $k$ labels would have to contain $v$ since $m-1\gt k$. It would then cover $F$ with at most $k-1$ others, a contradiction. Hence all covered moments are still correct.
* For **every** $F$ with no universal vertex on $V'$,
```math
\mu_2\left(\chi_F\,1_{\{v\text{ is source}\}}\right)=0 .
\qquad (23)
```
For large cover this follows by expanding the star as $`2^{1-m}\sum_{J\subseteq V'}X_J`$ and using (22). For smaller cover mark $v$ and a cover of $F$ of size at most $k-1$. The expectation is zero by the rank support at $v$.

No monomial of a disconnected test on the full block has a universal vertex. Thus $`\mu_2(W)=\mu_1(W)=0`$ for a test with component $D$ as above. When intersecting $W$ with a source at $v$, discard conflicts and remove all requirements incident to $v$. The remaining graph on $V'$ still has a nonempty part in $D$ and a nonempty part outside $D$, with no comparison crossing between them. This uses $`3\le |D|\le m-2`$. It holds for each monomial of the remaining expansion, so (23) makes this intersection zero. Subtract all such intersections to obtain the desired zero after deletion.

On any placement with a transitive tail, every surviving triangle is internal to the block. The internal component containing it can only shrink, and its size remains at least three. The preceding argument proves (20) separately for every placement.

## Scope

The factorization step only needs shared row consistency, gap insertion of the indicated degrees, and the source exclusion on marked rows. In particular this step does not rely on the canonical zeros at large gap exponents. The correction in (22) can use exponentially many summands of either sign. We make no bounded-norm assertion for that correction. It is legitimate precisely because the uncovered moments are free real numbers. By contrast [the new no-winner test (6)](deficit.md#placement) uses a final set of $`b_s+1\ge2b_k+1`$ labels and can involve larger connected triangle components. Its average remains fixed under both changes.
