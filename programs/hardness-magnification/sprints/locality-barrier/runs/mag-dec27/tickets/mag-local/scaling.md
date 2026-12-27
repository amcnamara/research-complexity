# A larger image bound for shorter paths

**Candidate hand proof, same [exact model](image.md).** Put $`b=2w`$, $`m=2^w`$, $`N=bm`$ and $`K=|F(D)|`$ as before. For $`w\ge16`$ and $`1\le d\lt b`$ we obtain
```math
\log_2 K\ \ge\ \frac{m(b-d)}{128d}.
```
In particular this gives $`\Omega(N/d)`$ for $`d\le w`$, even for **affine certificates** on both sides of each output. For $d$ close to $b$ keep the stronger $`\lceil(m-1)/d\rceil`$ estimate from [the first proof](image.md). The gain at smaller depths comes from allowing several pivots per word, then finding a pair which can collide despite the remaining restrictions.

## Exact minimum codimension inside distinct lists

For any $`1\le l\le 2^b`$, the minimum codimension of a nonempty affine subspace consisting only of lists of $l$ distinct $b$-bit words is
```math
R(l)=\sum_{k=1}^{l}\lceil\log_2 k\rceil .
```
In particular $`R(2^w)=(w-1)2^w+1`$. This is the minimum over yes inputs of the number of affine parity answers certifying distinctness.

Fix any point of such a space described by independent rows of equations. In position $i$ let the corresponding block of columns have rank $`a_i`$. The set of labels reachable by varying just that position has size $`2^{b-a_i}`$, by taking the kernel of that block. These label sets are disjoint. Two single-position changes reaching the same label could be applied together, by adding their two kernel vectors, producing a collision. Hence $`\sum_i 2^{-a_i}\le1`$ and some $`a_i\ge\lceil\log_2 l\rceil`$. Project away position $i$. The projection is all-distinct on the other positions and its codimension drops by exactly $`a_i`$, since each nonempty fiber has dimension $`b-a_i`$. Induction proves the lower bound.

For attainment, split $l$ positions into two halves as evenly as possible. Require a designated bit to be constant within each half and opposite between halves, using $`l-1`$ differences to a reference bit. Recurse in each half using the next bit at each depth. Stop at singletons. There are enough bit indices since the height is $`\lceil\log_2 l\rceil`$. Descendants use fresh bits and disjoint subtrees use disjoint positions, so all imposed equations are independent and consistent. The cost is $`R(l)`$ since
```math
R(l)=l-1+R(\lfloor l/2\rfloor)+R(\lceil l/2\rceil)\qquad(l\ge2),
```
by pairing consecutive indices in the sum. No assertion that every individual yes input attains this minimum is needed.

## A cube after many affine restrictions

Let $`1\le r\le\lfloor w/8\rfloor`$ and let a space $A$ of codimension $c$ meet $D$, with $`c\le rm/4`$. We construct within $A$ an affine cube of dimension at least $`b-6r`$ with exactly one collision point.

**Freeze overloaded blocks.** As in [the first proof](image.md), $`\delta(S)`$ is the rank lost by deleting a set $S$ of word blocks from the constraint matrix. Maximize $`\delta(S)-r|S|`$ and fix those words at a distinct witness in $A$. Then $`r|S|\le\delta(S)\le c`$, so $`l=m-|S|\ge 3m/4`$ words remain. In the residual matrix, write $`\Delta(T)=\delta(S\cup T)-\delta(S)`$. By maximality
```math
\Delta(T)\le r|T|
```
for every subset of the remaining words. Equivalently their projection on $T$ has codimension at most $`r|T|`$, by eliminating the complementary variables.

**Find one feasible equality.** The residual affine space has codimension at most $c$. This is smaller than $`R(l)`$ since the terms with $`k\gt m/2`$ alone contribute at least $`wm/4`$. By the preceding lemma some pair $`i,j`$ of residual words can coincide. Project onto these two words. This projection $U$ has codimension at most $2r$. Its diagonal section
```math
Y=\{y:(y,y)\in U\}
```
is nonempty of dimension at least $`b-2r`$. The feasible collision used to see nonemptiness may have arbitrary other collisions.

**Vary two disjoint sets of bits.** Choose disjoint coordinate subspaces $`V,W`$ of the word space, each of dimension $`w-2r`$. Choose $`y\in Y`$ so both $`y+V`$ and $`y+W`$ avoid every frozen label. The number of excluded $y$ is at most
```math
2|S|\,2^{w-2r}\le 2^{b-2r-1}\lt |Y|.
```
Intersect $`(y+V)\times(y+W)`$ with $U$. It contains $`(y,y)`$, has dimension at least $`2(w-2r)-2r=b-6r`$, and no other point of this intersection has equal coordinates.

**Complete all pairs together.** Consider now the matrix on the remaining $`l-2`$ positions, excluding $`i,j`$. For any nonempty set $T$ of these positions, deleting it drops rank by at most
```math
\Delta(T\cup\{i,j\})-\Delta(\{i,j\})\le r(|T|+2)\le 3r|T|.
```
Thus a column basis can be chosen with at most $3r$ pivots per position. To see this, make $3r$ copies of each column block. Deleting $h$ copies removes at most $`\lfloor h/(3r)\rfloor`$ whole blocks, so costs at most $h$ rank. Apply the [independent representatives argument with dummy vectors](image.md#an-affine-restriction-with-two-free-words) to these copies. Independence precludes using the same actual column twice.

At a position with $`p\le 3r`$ pivots, fixing its nonpivot bits chooses one of $`2^{b-p}`$ disjoint sets of $`2^p`$ possible labels. Choose successively, avoiding the frozen labels, the two moving sets and every set chosen earlier. Such a choice exists since the number of labels to avoid is at most
```math
m/4+2^{w-2r+1}+m2^{3r}\lt 2^{b-3r}.
```
Indeed the left side is at most $`2m2^{3r}`$ and $`6r+1\lt w`$. This also handles positions with no pivots. For each moving pair in the intersection, membership in $U$ means some completion is possible. The pivot columns span the residual column space, so even after fixing all the nonpivot bits as above, the pivots have a unique solution affine in the moving pair. This gives a single affine embedding. Its only collision is at $`(y,y)`$.

## Depth dependence

Whenever $`d\lt b-6r`$, the [image argument](image.md#cutting-the-image-in-half) now gives
```math
d\lfloor\log_2 K\rfloor\gt rm/4.
```
Write $`g=b-d`$. For $`g\ge7`$ take $`r=\min(\lfloor w/8\rfloor,\lfloor(g-1)/6\rfloor)`$. Both terms are at least $`g/32`$ since $`g\le2w`$, $`w\ge16`$ and $`\lfloor(g-1)/6\rfloor\ge g/12`$ for $`g\ge7`$. This proves the stated estimate. When $`1\le g\le6`$ the original bound suffices.

The argument uses a common affine restriction for all outputs at each split. It gives a count of possible yes images, without a pointwise fiber bound or a probability guarantee under a noisy decoder.
