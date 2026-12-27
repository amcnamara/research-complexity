# An indexed symmetric-group list for the path compiler

We need permutations computable in time polynomial in the number of **letters** $n$. Expanding a Cayley graph by enumerating its $n!$ vertices would miss that target. This note gives a specific list, implementing the construction behind a published theorem. No advice about the input table is used.

## The interface

Let $S_n$ act by permutations on any finite set $Y$. For a Boolean function $f$ on $Y$, write $`d_f(g)=\#\{y:f(y)\ne f(gy)\}`$. There are absolute constants $D,B$ and lists $L_n$ of $1\le d_n\le\min(D,n)$ permutations of $n\ge1$ letters, with

```math
d_f(g)\le B \sum_{\sigma\in L_n} d_f(\sigma)
\quad\text{for all }g\in S_n. \qquad (2)
```

The lists allow repetitions. In particular, the sum of the orbit minority counts is controlled by the sum on the right. Indeed the average of $d_f(g)$ over the group counts $2m(t-m)/t\ge m$ on any orbit of size $t$ with minority count $m$. Uniform group elements send a point uniformly onto its orbit. Also $d_f(gh)\le d_f(g)+d_f(h)$ by reindexing, and $d_f(g)\le 2\sum m$ since the minority set and its preimage cover the changes.

## Source and what is being imported

**External published input.** Martin Kassabov, [Symmetric groups and expander graphs](https://doi.org/10.1007/s00222-007-0065-y), *Inventiones Mathematicae* 170 (2007), 327–354. Locators here use the [author preprint v1, 28 May 2005](https://arxiv.org/abs/math/0505624v1). [Theorem 3](https://arxiv.org/pdf/math/0505624#page=3) gives explicit bounded generating sets for all symmetric groups whose Cayley graphs expand uniformly. This is the symmetric case, as confirmed by the proof in Section 4 adjoining an odd permutation. The v1 theorem statement says “alternating” before the symbol for the symmetric group. For the task we need a costed implementation and use two specific ingredients from the proof. The constants below rely on the v1 statements, without an independent audit of their proofs.

* For $s\ge15$ put $K=2^{3s}-1$, $m=K^6$. For each of the six coordinate axes of the cube of $m$ points, take independent $K$-cycles acting by cyclic shifts along its lines. Here the powers can be independent, using the same cyclic ordering of the symbols in each coordinate. [Theorem 3.1](https://arxiv.org/pdf/math/0505624#page=14) gives a Kazhdan constant at least $1/70$ in $`\mathrm{Alt}(m)`$ with respect to the union of the six shift subgroups for odd $K\gt10^6$.
* The full independent binary linear actions on one axis form a product $`\Delta=\mathrm{SL}_{3s}(\mathbb F_2)^{K^5}`$. [Corollary 2.2 and Theorem 2.3](https://arxiv.org/pdf/math/0505624#page=12) give a Kazhdan constant at least $1/550$ for the elementary list built from bounded ring generators as in Section 2. The proof uses the generator count via Theorem 2.4 and the product structure via Lemma 2.5. We use three ring generators in addition to the unit.

A Kazhdan constant $\kappa$ here means that, on the orthogonal complement of the invariant vectors of any unitary representation, some listed element moves any given vector by at least $\kappa$ times its norm.

## How to construct the lists

**On the cube.** Along each axis, identify its symbols with the nonzero binary vectors of length $3s$ in ordinary binary order. Regard a vector as three blocks of $s$ bits. Each of the $K^5$ parallel lines has an index from the remaining five coordinates, read in base $K$. It fits in $s^2$ bits since $K^5\lt2^{15s}\le2^{s^2}$. In the ring of $K^5$ copies of the binary matrix algebra of size $s$, take the following four coefficients.

1. The identity in each copy.
2. The matrix unit $`E_{s,1}`$ in each copy.
3. The upper shift $`J=\sum_{i=1}^{s-1}E_{i,i+1}`$ in each copy.
4. The line index as a padded binary matrix, least significant bit first in row-major order.

For clarity we choose the corner matrix unit explicitly. Then $`J^{s-i}E_{s,1}J^{j-1}=E_{i,j}`$ generates all constant matrix units without a wraparound convention. Multiplying the last coefficient on both sides by units extracts individual index bits times any desired matrix unit. Sum the corresponding diagonal units to get the bit times the identity. Products of these bits or their complements select every single line. Thus these coefficients generate the required product ring.

For each axis, each ordered pair of distinct blocks and each coefficient, add the matrix times the source block into the destination block on every parallel line. This is one permutation, an involution, computed with $s$-bit vectors. These $6\cdot6\cdot4=144$ moves are the embedded elementary lists. The linear groups act by even permutations as in Section 2. They contain the cyclic shifts up to one common relabelling of each coordinate. Indeed multiplication by a primitive element of the binary field with $2^{3s}$ elements permutes all nonzero vectors in one cycle. Only existence is needed. The algorithm never has to find such an element or the conjugating permutation.

To combine the two bounds, start with a vector orthogonal to the alternating-group invariants. A shift in some axis moves it by at least $1/70$ of its norm. This shift lies in the corresponding copy of $\Delta$, so the component orthogonal to that copy’s invariants has norm at least $1/140$ of the original. Some elementary move on that axis therefore moves the original vector by at least $`\kappa=1/(140\cdot550)`$ of its norm. This projection argument requires no normality of the cyclic subgroup.

Apply this to the permutation representation on functions on $Y$ after removing the invariant component of $f$. Squared displacement is exactly $d_f$. Under any even permutation it is at most four times the squared norm of the remaining component. Some elementary move witnesses at least $\kappa^2$ times that norm squared. Adding one fixed transposition gives 145 moves for the symmetric group on $m$ letters, with displacement bound (2) using $`B_0=4/\kappa^2+1`$ since any odd permutation is an even permutation times this transposition.

**All larger sizes.** Here is an explicit alternative to the embeddings in [Section 4](https://arxiv.org/pdf/math/0505624#page=23). Take the largest $m=(2^{3s}-1)^6\le n$ with $s\ge15$. The ratio $n/m$ is below $9^6$. Divide the $n$ letters in order into $r$ blocks of size $\lfloor m/2\rfloor$, with a possibly shorter final block. Then $`r\le R_0=3\cdot9^6+1`$. For each ordered pair of blocks, even two copies of the same block, pad their union to $m$ letters using the first unused letters. Put the 145 moves on that support and fix the rest.

Every permutation is a product of at most $r^2$ permutations supported in these padded unions. To place the desired letters into block $i$, visit each later block once. Exchange all the letters there wanted by $i$ for unwanted letters in $i$. There are enough because the number still missing equals the number unwanted. Finish by ordering block $i$ internally. No prior block changes. This proves (2) by subadditivity with $`R_0^2 B_0`$, and $`D=145 R_0^2\lt (2^{45}-1)^6`$ bounds the degree.

**Finite initial range.** For $2\le n\lt n_0=(2^{45}-1)^6$ use a cycle on all letters and the transposition of the first two. Every adjacent transposition is a conjugate of the latter by a cycle power, with word length at most $2n+1$ using positive powers. Sorting uses at most $n(n-1)/2$ adjacent transpositions. For $n=1$ use the identity. We can therefore take $`B=\max(R_0^2 B_0,2n_0^3)`$. The constants are very conservative.

## Computation and checks

[generators.py](generators.py) gives `degree(n)`, `image(n,g,x)` and `perm(n,g)` for zero-based indices. The special size is selected with $O(\log(n+1))$ trials on polynomially many bits. Padded supports have a constant number of intervals. Inside a support a point image uses base conversion and one binary matrix-vector product, all polynomial in $\log(n+1)$. Producing a full permutation takes polynomial time in $n$. No permutation table or isomorphism representative is advice.

Run `python3 -B generators.py`. The code checks small permutations, 1,105 support layouts and 3,216 involution identities on selected indices at the actual cube and padded sizes for $s=15,16$. These checks test the indexing. The expansion assertions use the stated external results.
