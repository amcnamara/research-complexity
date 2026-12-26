# A sparse random restriction for pyramid observations

**Candidate lemma.** Let $`P_n`$ be the raw pyramid of [the regular input](../ge-unary-three/simultaneous.md) at `d4337517778b933262517898188bfa71777b55a6`. For any integer $`K\ge1`$ write $L=4K$ and $`m=\lceil n/L\rceil`$. There is a normalized signed law $`\lambda`$ on the actual bits of $`P_n`$ with both properties below.

* Every violation refinement on fewer than $m$ bits has value zero.
* For any set $T$ of $s$ observed bits, with **no** size restriction, the sum of absolute values of its assignment cells satisfies

```math
\|\lambda_T\|_1\le 27(1+26/K)^{4s}\le27\exp(104s/K).
\qquad (1)
```

Thus one can choose any fixed positive exponential growth rate in (1) and still keep the vanishing range linear in $n$. This is useful **before** completing the moments of split bits. Even when conditional observations are randomized, one must integrate their probabilities against signed weights. Small values of individual cells alone give a weak bound on arbitrary functions of them.

## Starting test on a smaller pyramid

Use coordinates $(d,i)$ at depth $`0\le d\lt m`$ and position $`0\le i\le d`$. In the direction away from the root the children are $(d+1,i)$ and $(d+1,i+1)$. Require leaves true, the root false, and both children true to imply their parent true. This is the interval pyramid with $(d,i)$ standing for $[i+1,m-d+i]$.

On this pyramid give the positive monomial at a mark set $M$ value one if there is a path from the root to a leaf avoiding $M$, and zero otherwise. These values define a normalized signed law by inclusion-exclusion. For any $r$ vertices its marginal has absolute sum at most $`3^r`$. A cell with $u$ negatives is a signed sum of $`2^u`$ monomial values. Sum this bound over the cells.

Use the [path argument](../ge-unary-real/joint.md#evaluate-the-rank-on-the-pyramid) at `fbc855ab75ebca642c8c15cd997e08b90a68e724` for the vanishing range. Here are the details it needs. A marked root kills the path. With both children marked, marking the parent never changes the answer. A negative leaf requirement in a violation has value zero against a positive product unless only that leaf remains reachable. To isolate one leaf with an open path requires at least $m-1$ marks. In the interval description grow the open path from its singleton. For each other singleton grow intervals keeping that singleton as an outer endpoint until reaching the first interval of the path containing it. Every such prefix before its meeting needs a mark. On the same side the prefixes have distinct fixed endpoints. For a left and right singleton an intersection would force each to enter the growing interval before the other. Hence the $m-1$ prefixes are disjoint. Expand any extra negatives to finish the vanishing statement on fewer than $m$ vertices.

The raw test itself can have exponential marginal variation. On an entire level of $r$ vertices the positive values are one except on the full set, where the value is zero. By inversion the all-ones cell has weight zero and each other cell has weight of magnitude one. The absolute sum is $`2^r-1`$. This shows why (1) needs its own argument.

## Placement with independent offsets

Place a junction for every vertex $v=(d,i)$ at depth $dL$ of $`P_n`$ and position

```math
a_v=dK+2Ki+U_v .
\qquad (2)
```

The root offset is zero. All others are independent uniform integers from zero through $K-1$. These are valid positions since $`dL\le n-1`$ and $`a_v\le dL`$. The latter follows from $`i\le d`$ when $`d\ge1`$. At each fixed coarse level the possible position intervals are disjoint and ordered.

For a parent at $a$ with child positions $b,c$ from left to right, we have $`a\lt b\lt c\lt a+L`$. At times $`0\le t\le L`$ after that parent's level draw two paths with positions

```math
\ell(t)=\max(a,b+t-L),\qquad r(t)=\min(a+t,c).
\qquad (3)
```

One waits and then moves, the other moves and then waits. Each step increases position by zero or one. The two paths take the two different outgoing edges at time one and satisfy $`\ell(t)\lt r(t)`$ at every positive time. They end at the two child junctions.

Label a junction by its small vertex. Label every other point of a drawn path by its destination. This is consistent even if paths meet. Indeed left paths of different parents are strictly ordered, as are right paths. A left path stays strictly left of any later parent's right path. The right path of parent $i$ cannot reach the left path of parent $i+2$ or any later parent. Its destination is at most $dK+2Ki+4K-1$, below the later starting position. The remaining possible intersection is between the right path of $i$ and the left path of $i+1$. Those have the **same** destination. No disjointness of the two routes to one child is needed.

Substitute the corresponding small variable at each label, and one everywhere else. The large root becomes the small root. A nonjunction carrying a label has a child with that label, so its implication cannot fail. An internal junction has exactly the two prescribed child labels immediately below it. At a terminal junction, failure forces its leaf variable false, including when this junction lies above the last large level. A point fixed to one cannot be a false parent or a false leaf. Hence every large violation maps to zero or implies a small violation using the observed labels. The restriction of a cube is a cube or empty. Consequently a violation refinement on fewer than $m$ bits vanishes for every placement. Average the pushed laws over the placements to define $`\lambda`$.

## Counting distinct labels read

The unit of cost is a **distinct small variable**, including when several paths or test points read it. For a test point of position $j$ strictly inside a band, (3) puts it on a route only if some junction position in the indicated level agrees with one of four values.

| Level | Possible junction positions |
| --- | --- |
| Upper | $j$, $j-t$ |
| Lower | $j$, $j+L-t$ |

Each value can ask for at most one specific offset of one vertex by disjointness in (2). At a junction level only its own position matters, and below the last junction level there are no labels. Make these requests before sampling any offsets.

Write $`h_v`$ for the number of distinct requested offsets of vertex $v$, so $`\sum_v h_v\le4s`$. A request succeeds at a vertex if its single sampled offset is among those requested. Successes are independent across vertices. Any observed label is either a successful vertex itself or one of its two children, since a point on a path always reads the destination. If $Z$ vertices succeed, the observed variables therefore number at most $3Z$. With offsets fixed, the marginal absolute sum is at most $`3^{3Z}=27^Z`$, since duplicating or fixing outputs cannot increase it. This argument also covers contradictory readings of the same label.

Use the triangle inequality on the mixture. Bounding the root by 27 regardless of requests and writing $o$ for it gives

```math
\|\lambda_T\|_1
\le \mathbb E\,27^Z
\le 27\prod_{v\ne o}(1+26h_v/K)
\le 27(1+26/K)^{4s}.
\qquad (4)
```

The last inequality follows by the binomial theorem. In particular there is no factor depending on the total number of vertices at a level. This proves (1).

## Verification

[Pyramid.lean](Pyramid.lean) proves the local motion, endpoint and separation inequalities, and the product estimate for given hit probabilities and request counts. The eight printed declarations use at most `propext`, `Classical.choice` and `Quot.sound`. [pyramid.py](pyramid.py) generates the paths from move sequences, checks the coincidence rule, enumerates local truth tables for every possible failure, verifies the offset requests and tests (4) by exact averaging on selected panels. It covers all 813 placements in the five stated parameter pairs, including 1,536 interior coincidences at $m=4,K=2$. It inverts the original level marginal through width 15. The path law, counting argument for arbitrary masks and global restriction remain hand proofs.

```sh
python3 -B pyramid.py
file="$PWD/Pyramid.lean"
cd "$(git rev-parse --show-toplevel)/lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```
