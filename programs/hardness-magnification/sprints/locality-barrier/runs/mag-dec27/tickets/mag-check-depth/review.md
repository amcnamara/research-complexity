# Exact depth and simultaneous parity queries for distinct lists

**Both assertions confirmed.** The linked parent is `mag-local` at `d97dc44be4ede54f82eeac1534dcf4bd26ad01d6`. I reviewed [the image argument](https://github.com/amcnamara/research-complexity/blob/d97dc44be4ede54f82eeac1534dcf4bd26ad01d6/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-local/image.md#L3-L37) and [the threshold argument](https://github.com/amcnamara/research-complexity/blob/d97dc44be4ede54f82eeac1534dcf4bd26ad01d6/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-local/boundary.md#L15-L35) at that revision. I had reviewed the [fixed-test case](../mag-check/review.md) and knew the opening assignment. I recorded my adverse test and the key steps of the independent argument before seeing these proofs.

## Verdict and model

Take an integer $`w\ge16`$, $`m=2^w`$, $b=2w$ and $N=bm$. Let $D$ be the ordered lists of $m$ distinct $b$-bit words. A deterministic map $F$ with any fixed finite output length separates $D$ from its complement exactly. Each output bit has its own tree of adaptive affine parity queries on all $N$ bits of worst-case depth at most $d$. Decoding cost is unrestricted. Put $`K=|F(D)|`$.

* For $`1\le d\lt b`$ the lower bound is $`\log_2 K\ge\lceil(m-1)/d\rceil`$.
* For $`d=b`$ and $`t=b\lfloor\log_2 K\rfloor\lt m/8`$, at least $`P=\binom{m-t}{2}`$ output functions are nonaffine and distinct modulo complementation. On **one input** the prescribed paths use at least $bP$ distinct linear parts, ignoring offsets. The input may contain collisions.

## Independent test

Could one short path reject through a mixture of different collisions? Could one tree handle several pairs, or could several trees share a query after fixing an accepting image? I use one affine embedding throughout and a two-word test that works even with an arbitrary small set of forbidden letters.

### One accepting image and many free words

While at least two accepting images remain, split the **images** by a nonconstant output coordinate. Keep a smaller nonempty side. At most $`\lfloor\log_2 K\rfloor`$ coordinates isolate a single image $y$. Choose a distinct list with that image. Fix the paths of those coordinates at this one list. Their equations cut out an affine space $A$ containing the list, of codimension $`c\le d\lfloor\log_2 K\rfloor`$. All points satisfying the equations take the same paths by induction on replies. Thus $`F(A\cap D)=\{y\}`$.

Suppose $`c\le m-2`$. Whenever deleting a nonempty set of word blocks from the equation matrix drops its rank by at least the number deleted, fix those words to the chosen list's values and continue. If $f$ words are fixed and the remaining rank is $r$, then $`f+r\le c`$. Among the remaining $`l=m-f`$ blocks one can choose $r$ independent pivot columns in different words.

Here is a proof of this last step. Offer every block the same $l-r$ additional basis vectors in a complementary space. Every selection of $j$ blocks with $j\ge1$ now spans at least $`r-(l-j)+(l-r)=j`$ dimensions by the deletion condition. This suffices for independent representatives. Indeed, if a proper nonempty subfamily attains equality, choose its representatives inductively, then solve the rest modulo their span. The dimension bound in the quotient follows by adjoining that subfamily. Otherwise choose any nonzero first representative and pass to its quotient. Every remaining nonempty subfamily had at least one dimension of slack. The single-block case is immediate. Exactly $r$ of the resulting representatives must be original columns by the two dimension bounds.

For each pivot word reserve two letters differing only in its pivot bit. Choose all pairs disjoint and avoiding the frozen letters. Each prescribed bit partitions the $`m^2`$ letters into $`m^2/2`$ pairs, and fewer than $2m$ letters are excluded at each choice. Fix the other bits in these words. The pivot columns span the residual column space, so every assignment to the remaining $`s=m-f-r\ge m-c`$ free words extends affinely into $A$. Write $E$ for this embedding and $B$ for all frozen and reserved letters. We have $`|B|=f+2r\le2(m-s)`$. Distinct free words outside $B$ guarantee acceptance. A repeated free word guarantees rejection.

### A collision value chosen against every path

Let $G$ be the word space, $`|G|=m^2`$. Fix any $`T\subseteq G`$ of size at most $2m$. There exists $`z\notin T`$ such that every affine flat $`S\subseteq G^2`$ through $`(z,z)`$, of size at least $`m^2`$, is the entire diagonal if it contains no distinct pair whose two letters are outside $T$.

The choice of $z$ matters. For any $w$-dimensional subspace $H$ and $`z\in H`$, taking $`T=H\setminus\{z\}`$ lets $`H\times H`$ evade the test at that particular $z$.

Choose $`z\notin T`$ represented by at most $9m$ ordered triples $`(a,u,v)\in T^3`$ as $`z=a-(u-v)`$. This is possible by averaging since $`(2m)^3/(m^2-2m)\lt9m`$. If a flat $U$ through $z$ lies in $T$ except for $z$, every two distinct $`u,v\in U\setminus\{z\}`$ yield such a triple with $`a=z+(u-v)`$. Thus

```math
(|U|-1)(|U|-2)\le 9m,\qquad |U|\lt m/8,
```

where the second inequality follows from $`m\ge65536`$. In $S$, the fiber over first coordinate $z$ is such a flat in the second coordinate. Every nonempty parallel fiber is a translate. Consequently fewer than $`2m\cdot m/8=m^2/4`$ points have first coordinate in $T$, and likewise for the second. More than half of $S$ is diagonal. An off-diagonal point would translate all diagonal points in $S$ injectively to off-diagonal points in $S$ by adding its difference from $`(z,z)`$. Thus $S$ is diagonal and its size forces equality.

### From two words to the actual paths

For each free pair $`i,j`$, fix the other free words to distinct letters outside $B$. Add these letters to $B$ to form $T$, still of size at most $2m$. Use the corresponding $z$ above for both endpoints. Some output differs from $y$ at this collision. Take **any** such output and pull its path back along $E$. On the two varying words its cell has at least $`2^{2b-d}`$ points, all following that path. Distinct pairs outside $T$ would be accepted and have image $y$. Hence for $`d\le b`$ the cell is precisely the diagonal. If $`d\lt b`$ its size would exceed $`2^b`$. Therefore $`d\lfloor\log_2 K\rfloor\ge c\ge m-1`$ in this case, proving the first assertion.

At $d=b$ we have $`c\le t\lt m/8`$, so the embedding applies. The path has exactly $b$ rows, independent already on the two varying words. Its two endpoint matrices are equal and invertible because their joint kernel is the diagonal. After invertible row operations the path equations on **all** free words have the form

```math
x_i+x_j=\sum_{h\ne i,j} A_h(x_h-u_h),
```

where $`u_h`$ are the fixed letters used in the witness. If any $`A_h\ne0`$, at least half the alphabet gives a nonzero right side by changing that word alone. Choose such a letter avoiding $B$ and the other fixed letters. For the resulting nonzero difference, choose the endpoints outside this updated forbidden set. At most $4m$ choices of the first endpoint are excluded by either endpoint. This gives an accepted list on the same deviating path, impossible. Thus the path cuts out precisely the equality space for this pair on the full free cube.

Every selected bit is nonaffine, since a one-query implementation would contradict the two-word test. Its original path rows after pullback form a basis of the annihilator of that equality space. Each has the same nonzero mask on the two endpoints and zero elsewhere. Two different pairs cannot be handled by the same tree, since its fixed root would have to have both supports. Equal or complementary outputs would deviate from their respective yes values at the same witnesses, so their trees could not be selected for different pairs either.

All the equality spaces contain the all-zero free list. On the single input $E(0)$ every indicated path is therefore taken. Identical original linear parts have identical pullbacks, regardless of constants. The disjoint sets of nonzero masks give $`b\binom{s}{2}\ge bP`$ distinct original linear parts. This counts actual queries, without asserting their joint linear independence or a cost for circuit redesign.

The input quantifier matters. Use the equality indicator for every pair, testing their bit differences in the same order and stopping at the first difference. Here $K=1$. Reaching all $bP$ queries requires every word to agree on the first $b-1$ bits. Only two different words are then possible, so no distinct list suffices.

## Pinned argument, provenance and verification

The pinned proof uses a different two-word test. In `image.md` the untouched row and column exist because fewer than $m$ words were frozen. Excluding their union still leaves a pivot pair at each step. The resulting $b$-cube has just one collision. In `boundary.md` the invertible matrix on the moving half-words comes from this unique exception. For each other word, more than half its choices force the solved half-words to remain at the intersection. Affineness eliminates that word's coefficients globally. For uniform remaining half-words each solved endpoint hits $B$ with probability at most $`|B|/m`$. Since $`2|B|/m\lt1/2`$, affine agreement holds everywhere. The use of one embedding, disjoint leaves and one common input is valid. I found no unsupported step in the two assigned assertions.

[Efremenko and Itsykson, CCC 2025, Theorem 17](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/LIPIcs.CCC.2025.8/LIPIcs.CCC.2025.8.pdf#page=11) gives the independent representatives criterion used above. [Besselman et al., CCC 2025, Appendix A.1, Lemma 37](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/LIPIcs.CCC.2025.16/LIPIcs.CCC.2025.16.pdf#page=32) treats parity certificates for separate copies. Here the pairs overlap and we count distinct literal queries. The local program search and citation checks were partial (S2AG 2026-11-10, Crossref 2026-07, arXiv through 2026-12-25). The local graph resolved the latter paper’s preprint only. Priority remains open.

[Punctured.lean](Punctured.lean) checks the choice of $z$ and the full two-word flat assertion for finite additive abelian groups. `DistinctLists.small_punctured_flats` and `DistinctLists.diagonal_leaf` both report only `propext`, `Classical.choice` and `Quot.sound`. Image isolation, pivot selection, the path application and the simultaneous count are hand proofs. No verdict is given on other applications. Replay from the repository root with Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
file="$PWD/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-check-depth/Punctured.lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file")
```
