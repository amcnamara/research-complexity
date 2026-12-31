# How many correlation faces retain many words?

**WALL · Author proof.** In [the flag bound](flags.md) at `956855956ba62438e8c567841a136bcb8dd5faf2`, one starting face retaining almost all bits has few flags above it on a logarithmic scale. The starts of such tests can be incomparable. This note bounds their **total** number on the target. It is the step needed to test charging separate positive bases for all those starts simultaneously.

Write $`C=C_n`$ for the hull of the $n$ binary singles and the pair products on distinct unordered pairs. Let $`D=n(n+1)/2`$ and $`\ell=\lceil\log_2(n+1)\rceil`$, for $`n\ge1`$. Each word is exposed by a signed sum of the singles. For integral $`1\le h\le n`$,

```math
 \boxed{\displaystyle
 \log_2\#\{F\text{ face of }C:|\mathrm{vert}(F)|\ge2^{n-h}\}
 \ \le\ O(\min\{D\ell,hn\ell^3\}).}                               \qquad (1)
```

For $`h=0`$ only $C$ occurs. No set of coordinates or price family is prescribed. All ties are included.

## 1. Count the large fibers of a quadratic face

Split the labels of a quadratic score into two parts with words $`x,y`$ respectively. Call the score $`f(x,y)`$, the global maximum $b$ and put

```math
 Y_x=\{y:f(x,y)=b\}.
```

The ordinary convex hulls of **distinct nonempty** $`Y_x`$ have disjoint relative interiors. Indeed, $`f(x,y)-f(x',y)`$ is affine in $y$, nonnegative on $`Y_x`$ and nonpositive on $`Y_{x'}`$. If the relative interiors meet, it vanishes at a relative interior point of both hulls and hence throughout both. This implies equality of the fibers.

Here is a useful count for **any** family of distinct nonempty subsets of the $m$-cube with disjoint relative interiors of their hulls, $`m\le n`$. Set $`r=2\ell`$. At most $`4\cdot 2^{ru}`$ have size at least $`2^{m-u}`$, for $`u\ge0`$. For each such subset $T$, choose $`m+1`$ of its points spanning its affine hull, allowing repetitions, and write $`v_T`$ for their sum. Consider the integer points

```math
 v_T+\sum_{j=0}^{r-1}2^j y_j,\qquad (y_0,\ldots,y_{r-1})\in T^r .
```

Within a set these are distinct by binary expansion after subtracting $`v_T`$. Dividing by $`m+2^r`$ puts them in the relative interior of its hull since the spanning points all have positive weight. Distinct sets therefore give disjoint lists. There are at most

```math
 (m+2^r+1)^m
 \le 2^{rm}\exp\big(m(m+1)/2^r\big)\lt4\cdot 2^{rm}
```

points available and each list has at least $`2^{r(m-u)}`$ entries.

Suppose the fraction of winning pairs is at least $`2^{-h}`$. Put $`u=h+1`$. At least a $`2^{-u}`$ fraction of the left words have fiber density at least $`2^{-u}`$, by averaging. Among those words the largest class with an identical fiber gives a rectangle $`L\times M`$ of winners, with densities at least $`2^{-s}`$ on both sides for

```math
 s=(r+1)(h+1)+2.                                                   \qquad (2)
```

In fact the right density is at least $`2^{-u}`$. This argument also applies with some labels fixed, keeping $n$ in the definition of $r$.

## 2. Record shared directions in disjoint blocks of pairs

Use a fixed binary tree on the $n$ labels with splits as equal as possible. At each internal node, fix all labels outside it to values retaining winner density at least $`2^{-h}`$ in that node. Such values exist by averaging. Only global winners count, so the restricted maximum is still the global one. The choices need have no consistency across nodes. Apply (2) with the two children as the split.

On each side of the rectangle erase a coordinate if the current projection has no edge along that coordinate with the other remaining bits fixed. Such an erasure preserves cardinality and doubles density. At most $s$ coordinates on that side are erased. Each remaining coordinate now has an edge in the projection. The original two words above its endpoints give a difference vector with a unit on that coordinate, zeros on the other remaining coordinates and entries in $`\{0,1,-1\}`$ on the erased ones.

Write $`a_i,b_j`$ for such differences on the left and right, oriented toward the unit. For a retained pair $`i,j`$ across the children, take the four combinations of their endpoints in the rectangle, with the other labels fixed as above. In the full correlation display, their alternating sum has only the block of cross pairs between these two children, where it is $`a_i b_j^\top`$. In particular it lies in $`\mathrm{dir}(F)`$ for the original face $F$, has entries of absolute value at most one and projects to a unit among the retained cross pairs. Singletons, pairs on one side and pairs involving outside labels all cancel.

The blocks are disjoint because every unordered pair has a unique lowest common ancestor. On a node of size $v$ it suffices to specify the erased positions and the erased entries of the differences. This takes $`O(sv)`$ bits and loses at most $sv$ cross pairs. The words above the edges and all outside choices are immaterial. Summing over levels gives a description of length $`O(sn\ell)`$ for a family of integer vectors $`u_i`$ in $`\mathrm{dir}(F)`$ projecting to distinct coordinate units on a common retained set $I$. The number of coordinates outside $I$, including all singles, is

```math
 q=D-|I|\le n+O(sn\ell)=O(hn\ell^2).
```

## 3. Count all faces with a fixed description

Keep the coordinates outside $I$ of $`z-\sum_{i\in I}z_i u_i`$. This linear map has kernel exactly the span of the $`u_i`$. For every face with that description, its exposing form vanishes on the kernel. Hence the face is recovered as the inverse image in $C$ of its image face. The image polytope is common to the description and has dimension $q$, since $C$ is full dimensional and the map is onto. Its vertices are integral in $`[-(D+1),D+1]^q`$.

As in [the volume argument](flags.md#bounding-the-flag-count), a triangulation on the vertices has at most $`q!(2D+2)^q`$ maximal simplices, each with $`(q+1)!`$ full flags. Every original flag is represented by a simplex flag. Every nonempty face appears on a full flag, so multiplying also by $`q+1`$ bounds the number of faces. This costs $`O(q\ell)`$ bits. Adding the description length proves the second bound in (1). Applying the same volume argument directly to the binary hull gives the first. This counts different starts even when none contains another.

## Comparison and scope

The [earlier fiber argument, Section 3](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/downset-test/fibers.md) at `bbeb4425ce92666dc1f5977f2d57e87fec469a3c` counts cells under a generic quadratic height from below. Section 1 here uses disjoint relative interiors under an arbitrary common height to limit **large** fibers, including degeneracies. The integer count inside one fiber is the elementary binary expansion case of the Boolean sumset estimate for $`2^r-1`$ summands. See [Gonçalves and Radchenko, v1, pp. 1–2, Corollary 2 (3)](https://arxiv.org/pdf/2607.01458#page=2) for the general statement and attribution including [Hajela and Seymour](https://doi.org/10.1007/BF02579363). The shift by spanning points lets the counts be added across fibers.

[Fleiner, Kaibel and Rote, report, Theorem 7 and Corollary 8](https://page.mi.fu-berlin.de/rote/Papers/pdf/Upper%2Bbounds%2Bon%2Bthe%2Bmaximal%2Bnumber%2Bof%2Bfacets%2Bof%2B0-1-polytopes.pdf#page=8) give bounds for faces using the integer box. The loss parameter here uses the number of winning original words and the quadratic display. [Kwan and Sauermann, v1, Theorem 1.1](https://arxiv.org/pdf/2312.13826#page=3) bound the probability of a quadratic level under a robust dependence hypothesis. Here a **maximum** level is crucial to the signs comparing two fibers. All estimates in (1) are proved above with the elementary flag count. The consequence for incidence tests is separate from any priority claim.
