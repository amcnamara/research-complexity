# From a rectangular mean to a square worst case on signs

**TRANSFER · author argument.** Write $S(n)$ for the [sprint minimum](../../../../SPRINT.md) with the same cubic storage and full real square data, replacing the integer grid by all sign words. Keep $T(n)$ for the original grid.

Take a real linear space $E$ of $`m\times j`$ matrices of dimension $`d\gt0`$. On $E$ store $L$ fixed real linear measurements. At each sign word $x$ of length $m$ a single list must recover the entire $`W^\top x`$ linearly for **every** $`W\in E`$. Measure its mean distinct size $s$ under uniform signs. Both the list and coefficients depend only on the design and the word. There are no free data, bit bounds or conditioning assumptions. Signs span, so $`d\le L`$.

Set $`q=\max\{m,j,\lceil L/d\rceil\}`$. The main quantitative result is

```math
 \boxed{\quad n\ge 128 q \quad\Longrightarrow\quad
       S(n)\le 512 n^2 s/d .\quad} \qquad (1)
```

In particular a uniform inequality

```math
                  d\le C s\sqrt q \qquad (2)
```

is **equivalent to the worst-case sign milestone** $`S(u)=\Omega(u^{3/2})`$, and sufficient for $`T(u)=\Omega(u^{3/2})`$. This remains a conditional route. Neither milestone is proved.

Indeed, use $`n=128q`$ in (1) for necessity on signs. A lower bound for all sufficiently large $n$ extends to smaller positive $n$ by reducing its constant, since even one sign answer on full data has rank $n$. Conversely the full square has $`d=u^2`$ and $`q=u`$ under the cubic cap. Its mean is at most its maximum. Moreover $`S(u)\le 2T(u)`$ by [the two complementary requests](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/TRANSFER.md). The alphabet distinction matters in the reverse direction.

## 1. Grow the dimension without changing the sign law

Pad $E$ by zeros into $`q\times q`$. The extra signs can be ignored and outputs padded by zero. Let $`N=q^2`$, $`p=\lceil N/d\rceil`$. We can choose $p$ pairs of signed permutation matrices $`P_l,Q_l`$ so that

```math
 F=\sum_{l=1}^p P_l E Q_l^\top,\qquad
                      \dim F\ge N/2 . \qquad (3)
```

In the Frobenius inner product let $B$ project orthogonally onto the span so far, of dimension $w$. For one new copy let $A$ be its orthogonal projector. With independent uniform row and column permutations and independent fair signs on all rows and columns, $`\mathbb E A=(d/N)I`$. Indeed this is conjugation of a fixed projector by an orthogonal action. Two different matrix positions differ in at least one index, whose independent sign kills that off-diagonal entry. All diagonal means agree by transitivity and their sum is $d$.

The intersection of the two ranges has dimension at most $`\mathrm{tr}(BA)`$. In an orthonormal basis of the new copy starting with the intersection, this trace sums squared projection lengths, one on each vector of the intersection. Its expectation is $`wd/N`$. Choose a copy with intersection no larger. Until half the space is reached the gain is at least $`d/2`$ per copy. This proves (3), allowing extra copies if the threshold is reached early.

Choose a fixed linear section of the sum map by lifting a basis of $F$. Thus every $`U\in F`$ has the linear decomposition $`U=\sum_l P_l W_l(U)Q_l^\top`$. Store the old readings on each $`W_l(U)`$. A query $x$ uses the old lists at $`P_l^\top x`$ and sums their answers after applying $`Q_l`$. Storage is at most $pL$, mean cost at most $ps$, since each transformed word is uniform. Independence across the $p$ queries is unnecessary. The projection calculation is only an existence proof for the copies. It puts no metric condition on the stored forms.

## 2. Extract all the entries of a smaller square

Let $`k=\lceil 2q/7\rceil`$. In $F$, first impose zeros on rows preceding $i$, then take the image of row $i$ in $`\mathbb R^q`$. Denote this space by $`H_i`$. Its dimension is exactly the drop on imposing one more zero row. The dimensions sum to $`\dim F`$. At least $k$ have dimension at least $k$, since otherwise the sum is at most $`(k-1)q+(q-k+1)(k-1)\lt 24q^2/49\lt q^2/2`$.

Choose $k$ such rows $I$ in increasing order. There is **one** matrix $`C\in\mathbb R^{q\times k}`$ sending every chosen row space onto $`\mathbb R^k`$ by right multiplication. Pick $k$ independent vectors from each space. The determinant on their images is a nonzero polynomial in $C$ since that one set can be sent to a basis. Their product is nonzero and has a nonzero evaluation over the reals.

It follows that $`U\mapsto U_{I,:}C`$ is onto the entire $`k\times k`$ matrix space. Correct the rows in increasing order using elements vanishing on all earlier rows. Choose a linear right inverse $`M\mapsto U(M)`$, and store the readings of the first step on it. Other rows of $U(M)$ can be nonzero.

For $`y\in\{-1,1\}^k`$, query two extensions with $y$ and $-y$ on $I$ and the **same** fill $b$ elsewhere. Half the difference, multiplied on the left by $`C^\top`$, gives $`M^\top y`$. For uniform independent $y,b$ the expected union size is at most $`2ps`$. Fix a fill with this mean bound over $y$. The two answers use the same bank. This two-query cost avoids assuming the support of a preimage lies on the selected rows.

## 3. Make the list bound pointwise

The words costing at most $`4ps`$ form more than half the cube. Indeed if at least half cost strictly more, the mean bound fails. Some $`h=\lceil k/2\rceil`$ coordinates realize all $`2^h`$ patterns in this cheap family.

For completeness, identify words with subsets. A family realizes all patterns, or *shatters*, at least as many coordinate subsets as its own size. Split on the last bit into families $A,B$ on the shorter cube. Every set shattered by $`A\cup B`$ is shattered without the last bit. Every set shattered by $`A\cap B`$ gives a shattered set with the last bit adjoined. Induction from the empty ground set gives the count since $`|A\cup B|+|A\cap B|=|A|+|B|`$. At most half the subsets have size below $h$ by complementation. Restrict a larger shattered set if necessary.

Now the data are **full**. Insert any $`h\times h`$ data in these rows and the first $h$ columns of $M$, setting all other entries of $M$ to zero. Fix a cheap extension for each shorter sign request. Its first $h$ answers are exact on the inserted data. This gives a full square of side $`h\ge q/7`$, storage at most $pL$, worst cost at most $`4ps`$. No additional masks or independent copies of the bank were used in this step.

## 4. Restore the cap

Tile a full square of side $n$ by these squares, with zeros on both incomplete edges. Use any fixed signs on padded rows. Sum outputs across row tiles and discard padded outputs. Each tile uses its own fixed bank. For an arbitrary request the union over tiles is a single data-independent list.

Since $`n\ge q`$, we have $`\lceil n/h\rceil\le 7n/q+1\le 8n/q`$. Thus

```math
 \left\lceil n/h\right\rceil^2 p
      \le (8n/q)^2(2q^2/d)=128n^2/d .
```

Storage is at most $`128n^2 L/d\le n^3`$. The cost is at most $`512n^2s/d`$, as required. All choices made using means, sections, shattering and real polynomials are fixed before storage. Only the lists and decoders use the request.

One can replace $m,j$ in $q$ by $`\min(m,d),\min(j,d)`$ at an extra factor two in (1). Keep rows and columns of $d$ coordinate pivots on $E$. Restriction has an inverse on its image, so old readings are still fixed linear forms there. Apply the same two extensions and cancel the discarded rows as in step 2. This is the crop in [CONSTRUCT, first step of (12)](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-union/average.md).

## 5. What the full alphabet costs in this argument

A second direct inequality is

```math
          T(n)\le (1+\lceil 4\log_2 n\rceil)S(n).
```

Convert each binary digit vector to a sign word, sum with half the binary place weights and add the appropriate multiple of the all-ones answer. Use one bank throughout. Consequently the grid milestone **implies** $`d=O(s\sqrt q\log(2q))`$ by (1). It is (2), without that extra logarithm, that **suffices** by square specialization. An unbounded violation of the former would beat the milestone along unbounded sizes. No violation of either estimate is given.

The loss is real for the following specific operation. Allow at most $`n^C`$ fixed linear preprocessings into sign instances, each of input and output length at most $`Cn`$ for a fixed $`C\ge1`$. Give the decoder the **whole answer** of each of at most $b$ chosen sign queries, and allow arbitrary query-dependent linear recombination of those answers alone. Pad shorter schedules. There are at most $`(n^C2^{Cn})^b`$ tuples. One fixed tuple gives at most $`Cnb`$ scalar linear forms on the original data. If it serves $r$ independent grid requests their simultaneous demand spaces have direct sum dimension $nr$, so $`r\le Cb`$. Projection to pivot coordinates shows that a rank-$r$ family of requests contains at most $`(n^4)^r`$ grid words. Therefore

```math
 n^{4n}\le (n^C2^{Cn})^b n^{4Cb},
 \qquad b\ge\frac{4n\log_2 n}{C(n+5\log_2 n)} .
```

This rules out a constant number of such complete answers at comparable sides. It gives **no** lower bound on the number of indices in their union, or on schemes that remix intermediate scalar readings. In particular the [checked grid design](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-check-address/review.md) uses many paths and tabulates final addresses. Its $`O(u^2/\log u)`$ cost is consistent with both milestones. The [earlier binary amplification](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-union/binary.md) changes the side polynomially. Such a change preserves a logarithm up to constants but cannot simply be absorbed in a square root.

## Attribution and scope

The [earlier mean reduction (12)–(14)](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-union/average.md) uses signed permutations, projection averaging and linear sections. [TENSOR, (3)](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-additive/amplification.md) gives exact spanning by bounded integer changes on the grid. The change here is to accept half dimension with sign-preserving maps, then obtain a full square by triangular row correction and shattering. The latter count is classical, see [Bollobás and Radcliffe, p. 2](https://www.math.unl.edu/~aradcliffe1/Papers/sauer.pdf#page=2) and [Alon, p. 201](https://www.cs.tau.ac.il/~nogaa/PDFS/Publications/On%20the%20density%20of%20sets%20of%20vectors.pdf#page=3). The counting obstruction for whole answers uses the standard independent-output and grid pivot bounds.

All steps above are hand proofs. The only unconditional change claimed is the transfer, with no priority claim. There is no inference from a fast dictionary to a physical construction.
