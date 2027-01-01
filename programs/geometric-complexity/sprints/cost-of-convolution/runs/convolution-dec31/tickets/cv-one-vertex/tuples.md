# How much can interior faces tell us about the chain labels?

The [one-vertex criterion](cone.md) forces a distinct label for each interior-visible face. The [binary displacement estimate](incidence.md#two-projected-winners-separate-many-slots) uses two such vertices to fix many entries of a binary array. Can a bounded number of faces do the same for the larger alphabet of [visible chains, Sections 3–5](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-100827-visible-chains.md) at `818a7b2b4290e21e407b4fead4c8ea82230b19ee`? Here is a quantitative sufficient premise and a test of its limits.

## A counting test on the correlation family

Use the exact model of [incidence.md](incidence.md) and the independent chain arrays of the cited proof. Write $J$ for the total number of chains across the modes, $p$ for anchors per chain and $q$ for items per chain. There are $`p^{Jq}`$ arrays $`\lambda`$ with

```math
 H_*=Jq\log_2 p=\tfrac12 n^2\log_2 n-O_A(n^2\log_2\log_2 n)
 \qquad (16)
```

for the original parameters. For each array there is a price exposing a negative face $`G_\lambda`$ on which the fixed item and anchor readings satisfy $`T_{cj}=R_{c,\lambda_{cj}}`$ on differences, where $c$ indexes a chain. The readings depend only on the fixed layout. Among the interior-visible subfaces of $`G_\lambda`$ are all the oriented representatives of the associated trace, by [the wall argument](incidence.md#moving-from-the-wall-to-the-chosen-vertex).

For any ordered tuple of $`s\ge1`$ such subfaces, put $P$ equal to the union of their point sets and define

```math
 A_{cj}(P)=\{a\in[p]:(T_{cj}-R_{ca})|_{P-P}=0\},
 \qquad I(P)=\sum_{c,j}\log_2\frac p{|A_{cj}(P)|}.
 \qquad (17)
```

Allow repetitions, so shorter nonempty tuples count too. This uses all differences **across** the faces as well as within each. Every set in (17) contains the true tag. For a fixed tuple at most $`\prod_{c,j}|A_{cj}(P)|`$ arrays can qualify. The tuple and the readings determine these sets without knowing the array. Thus for a uniform array,

```math
 \Pr\{\text{some such tuple has } I(P)\ge x\}
 \le |\mathcal V|^s 2^{-x}\le 2^{sk-x},
 \qquad (18)
```

by [the label bound (3)](cone.md). Only tuples with nonempty sets need be counted.

In particular, if on a $`2^{-o(H_*)}`$ or larger fraction of arrays, some bounded tuple fixes even a **constant fraction of the bits** in the sense $`I(P)\ge\delta H_*`$ for fixed $`\delta\gt0`$, then $`k=\Omega(D\log D)`$. Conversely subleading $k$ makes this exponentially unlikely for every fixed tuple length. Reading the tags from the full trace, as the earlier argument does up to a vanishing fraction of chains, gives no such length bound.

## Negative test with independent chains

The following is a family of **other bodies**. It keeps the tag equalities, separates every pair of anchors on the trace, permits simultaneous restrictions to adjacent prefix lengths and can retain exponentially many vertices in every trace. It also matches the dimension and leading count with the reserved coordinates of (11). It does not impose the correlation family's quadratic product refinements. Its role is to isolate which observations are insufficient.

Take the geometry and marks of [star.md (6)–(9)](star.md) at `344a12a4d0fac4497f6e31a0216802adbe22d2f9`. For the base polytope there use a product of $J$ squared-size polytopes on $`d=p+q`$ bits each, together with a cube on $f$ more bits. Each chain has its own height coordinate. The parameters are

```math
 D=J(d+1)+f+3,\qquad M=Jd+f,\qquad
 p_0=J(2s_d+d+1)+2f ,
 \qquad (19)
```

where $M$ now denotes the **number of code bits** and $`s_d`$ counts comparisons in the cited sorting bound of [star.md, Section 4](star.md#4-both-lifts-together-at-the-counting-scale). There are $`2^M`$ base vertices and every code occurs. Use the same truncation $`\sum_i\min(x_i,1-x_i)\ge1/2`$ across all code bits, including the cube. This excludes every vertex and retains every distinct-pair midpoint. Thus for $`a_0=p_0+6`$ the two lifts, including the possible parity interval, cost

```math
 a\le a_0+2M+2,\qquad
 b=p_0+2M+6+a_0,\qquad
 a+b\le3p_0+4M+20=O(D\log D).
```

All hypotheses of the signed calculation in that control hold for the single pyramid over the entire product. The $`2M+6`$ marked rows suffice for one fixed local alternating sum, with all other rows still present. There are $`2^{M+1}+1`$ interior-visible faces, so order $D$ marks are necessary as well. The fixed pair is correct for all real prices and ties.

### Tied blocks

In each chain use $p$ anchor positions and $q$ item positions. Give anchor $a$ and all items tagged $a$ a common bit cost $`L_{a-1}+L_a`$, where $`L_0=0`$ and $`L_a`$ counts bits in the first $a$ groups. Use the score height minus total bit cost. For a fixed weight $l$ with $`L_{a-1}\le l\le L_a`$, costs are minimized by exhausting earlier groups first because the group costs strictly increase. The minimum cost minus $`l^2`$ is

```math
 L_{a-1}^2+(l-L_{a-1})(L_{a-1}+L_a)-l^2
   =(l-L_{a-1})(L_a-l).
 \qquad (20)
```

Here the earlier groups telescope by differences of squares. Thus there is equality exactly at the $`p+1`$ complete prefixes, including the empty one. Sum these scores over the chains and ignore the free cube. The zero-score face of the product has $`(p+1)^J 2^f`$ vertices. At any small positive scale this gives a boundary test in the prescribed ball by [the midpoint test](star.md#1-a-common-geometric-test). The trace includes all these vertices and the apex. For a prefix of length $`l'`$ in a chain, the anchor readings are $`\mathbf1\{l'\ge a\}`$, and each item equals its tagged anchor. Both vanish at the apex. They ignore the two interval axes. All the desired equations hold on the **whole negative face**, hence on all its differences. Anchor readings are pairwise distinct on trace differences in every chain. Consequently different arrays give distinct traces, with no exception for bad chains.

Even the generic span restriction of visible chains holds here. The tied base vertices have at least three members. The retained midpoints of pairs have their full affine span since twice a difference of midpoints with a common third vertex gives the difference of the other two. The target tie includes the edge and these midpoints, the negative tie includes the apex and all the tied base vertices, and both include the edge direction. Their difference spans coincide. One can also restrict independently to any two adjacent prefix lengths $`a-1,a`$ in any chosen chains by requiring the predecessor to be one and the next anchor zero where present, and fixing the other chains to a prefix if desired. These linear bit fixings select precisely the indicated base subface. With at least two surviving words, its midpoint again ensures a wall boundary price. This supplies the separate binary alternatives in those chains. No further simultaneous product tests are asserted.

### Exact loss for a short tuple

Every interior-visible subface of this negative face contains at most one base vertex. In fact it is the apex, a base vertex, or the edge attaching one such vertex to the apex. In one chain a tuple can therefore show at most $s$ prefix lengths. If any $`l'\in\{1,\dots,p-1\}`$ is missing, anchors $`l'`$ and $`l'+1`$ agree everywhere in the tuple, so they cannot be distinguished on differences. Conversely the $`p-1`$ apex edges to the words with simultaneous prefix lengths $`1,\dots,p-1`$ suffice to separate **all** anchors in **every** chain. For $`p\ge2`$ the minimum tuple length for this test is exactly $`p-1`$.

For the fractional test, restrict to balanced arrays, those using each anchor in a chain either $`\lfloor q/p\rfloor`$ or $`\lceil q/p\rceil`$ times. There are at least $`(p^q/(q+1)^p)^J`$ such arrays. Indeed a largest multinomial coefficient has balanced multiplicities by moving one item from a count exceeding another by at least two. There are at most $`(q+1)^p`$ count vectors. In each chain the visible prefix lengths split the anchors into at most $`s+1`$ classes of equal pointwise readings, of sizes $`b_1,\ldots,b_l`$. All anchors in the true tag's class belong to the item's set in (17). The information in that chain is at most

```math
 \left\lceil q/p\right\rceil\sum_{i=1}^l b_i\log_2(p/b_i)
 \ \le\ (q+p)\log_2(s+1),
 \qquad (21)
```

by concavity of the logarithm with weights $`b_i/p`$. Thus even a fixed positive fraction $`\delta`$ of (16) on such an array would require $`s+1\ge p^{\delta q/(q+p)}`$. The tuple may depend on the entire array.

### Dimension and size

For a precise comparison, take $`D=n(n+1)/2`$ and $`n'=n-\lfloor\alpha n\rfloor`$ with fixed $`0\le\alpha\lt1`$. Use the original visible-chain parameters at $`n'`$ and any fixed polynomial exponent larger than two. In the notation of that proof $`B=\lceil\log_2 n'\rceil`$ is the number of blocks, $`h_0=\Theta(\log^3 n')`$ the chains per payload block, $`m_0=h_0d`$ the data bits in it, and $`J=\binom B2 m_0 h_0`$. Thus

```math
 Jd=\binom B2m_0^2\le (1-1/B)(n')^2/2,\qquad
 J=O(n'\log^4 n'),\qquad f=D-3-J(d+1)\ge0
```

for large $n$. For $`\alpha\gt0`$ this gives $`f=\Omega_\alpha(D)`$. For these parameters $`q/p=\Theta(\log n)`$ and $`\log_2 p=\log_2 n-O(\log_2\log_2 n)`$. Thus $`Jp\log_2(q+1)=O(D)`$ and even the balanced arrays have log count at least (11). Here (16) uses $`n'`$ in place of $n$. The cost stays $`O(D\log D)`$, with $`M=D-3-J=\Theta(D)`$. This is compatible with the incidence estimates in [incidence.md](incidence.md). The row argument (14)–(15) there needs only a family of distinct traces, so it also applies directly to this example.

**Limit.** The negative test concerns the inference from the trace counts, reading equalities, adjacent choices and prices above. It falsifies that inference even for exponentially large traces, sharp dimension accounting and a fixed partial Euler rule. A bound on the correlation family's pattern of interior co-exposure would require additional input. In particular this example gives no inexpensive presentation of that family.

## Verification

[Integer checks](tuples.py) via `python3 -B tuples.py` cover 1,270 tag arrays, 336 balanced, with two through five anchors and one through four items, 444,192 bit patterns, 62,960 sets of observed lengths and 72 two-chain product traces with two free bits. They check every prefix tie on these single chains, independent adjacent restrictions, the missing-length test, the balanced multiplicity bound and (21) without logarithmic rounding.

[Tuples.lean](Tuples.lean) checks the finite tuple union estimate given the cardinality inputs of (18), (20) including equality cases, and the necessary number of observed lengths from adjacent distinctions. The three reports in [replay](replay.py) use at most `propext`, `Classical.choice` and `Quot.sound`. Geometry, dimension and cost estimates, and the information calculation by concavity are hand arguments. This is an author test without independent verification.
