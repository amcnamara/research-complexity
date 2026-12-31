# A color that cannot disappear in a small-rank change of slopes

This lemma concerns the [sprint's all-price correlation hull](../../../../SPRINT.md). The term *color* means a class of parent words, determined before any prices or projections. We need a separate class of winners even when an altered signed circuit supplies formal slopes that need not belong to the hull.

Fix $`c\gt0`$ and take $m$ sufficiently large. Put

```math
 K=\lceil (c+1)\log_2 m\rceil,\qquad b=512K,\qquad r=32K,\qquad s=m^2.
```

On the first $b$ labels write the spin pattern as $`a\in\{-1,1\}^b`$ and on the remaining labels write $`u\in\{-1,1\}^{m-b}`$, using $`2x_i-1`$ for a bit $`x_i`$. The mixed spin products of the word form $`au^\top`$. Color the patterns with $`0,\ldots,s`$.

**Claim.** There is one coloring with the following property. Let $T$ be the zero set on the spin cube of any one real polynomial of degree at most eight, with $`|T|\ge 2^{m-K}`$. Let $W$ be **any** space of mixed matrices of dimension at most $`mK`$. For each color $j$ there are at least $`2^{m-b-K-2}`$ words $`(a,u)\in T`$ of color $j$ for which

```math
 au^\top-tv^\top\in W,\qquad t\in\{-1,1\}^b,\qquad v\in\mathbb R^{m-b}
 \quad\Longrightarrow\quad t\ \text{has color }j.                       \qquad (1)
```

The right factor $v$ can be different for every word. The guarantee is simultaneous in $T$ and $W$. The proof is nonuniform and uses no distributional promise on prices.

## How many patterns can a matrix space confuse?

For each word admitting a witness of a *different* color pick one such $`(t,v)`$. Call the ordered pair $`(a,t)`$ frequent if it occurs at least $`2^{m/2}`$ times. Fewer than or equal to $`2^{2b+m/2}`$ words use other pairs.

Start with the zero subspace $U$ of the left factor. While some frequent pair has $`a\notin U+\mathbb Rt`$, adjoin both $a$ and $t$ to $U$. Each step increases the dimension of the span in $W$ of discrepancies from the selected pairs by at least $`m/2`$. Indeed, apply a functional equal to one on $a$ and zero on $`U+\mathbb Rt`$ before the step, column by column. All previous discrepancies give zero. The new ones give the vectors $u$ themselves. There are at least $`2^{m/2}`$ distinct such sign vectors since $a$ is fixed. A linear space of dimension $d$ contains at most $`2^d`$ sign vectors, by projection to $d$ independent coordinates. [Mixed.lean](Mixed.lean) checks this rank increment given the functional and the span of the right vectors.

Consequently at most $`2K`$ steps suffice. A space $U$ spanned by at most $`4K`$ sign vectors satisfies $`a\in U+\mathbb Rt`$ for **every** frequent pair. Requiring only that the plane of a pair meet $U$ would be insufficient when $`t\in U`$.

For each such possible $U$ define $`E_U`$ to be all patterns $a$ for which $`a-\alpha t\in U`$ for some sign pattern $t$ at projective Hamming distance greater than $r$ and some real $`\alpha`$. This distance is the smaller of the distances to $t$ and $`-t`$. For $`d=\dim U`$,

```math
 2^{-b}|E_U|\le (4b+1)4^d 2^{-b}+3^d 2^{-r}\lt 2^{-K-2}.              \qquad (2)
```

For $`\alpha=\pm1`$ absorb the sign into $t$. The difference has entries in $`\{0,\pm2\}`$, hence at most $`3^d`$ possibilities. Each fixes $a$ at more than $r$ coordinates. Otherwise choose pivot coordinates of $U$ and prescribe both patterns there in at most $`4^d`$ ways. Extending those coordinates linearly gives $`a_i-\alpha t_i=A_i-\alpha B_i`$ with $`A_i,B_i`$ fixed. Either all pairs equal $`(A_i,B_i)`$, or some coordinate determines $`\alpha`$ in at most $`4b`$ ways in total. For any such fixed $`\alpha\ne\pm1`$ the value $`a_i-\alpha t_i`$ determines $`a_i`$, including at zero scale. This proves (2).

## Choosing the colors once

For each color independently sample $`2^{4K}`$ uniform centers on the block with replacement. With positive probability the following two properties hold.

1. All centers are at projective distance greater than $`2r`$ from each other. For a pair the failure probability is at most $`2^{1-b}\sum_{i=0}^{2r}\binom bi\le 2^{1-b}(8\mathrm e)^{b/8}`$, by weighting the binomial expansion at $`1/8`$. Even the square of the total sample size times this bound tends to zero.
2. For **every** color, every $U$ above and every degree-eight-or-lower real zero set on the block of density at least $`2^{-K-1}`$, some center of that color lies in the set outside $`E_U`$. By (2) a fixed test misses with probability at most $`\exp(-2^{3K-2})`$. There are at most $`(4K+1)2^{4Kb}`$ choices of $U$. The zero sets number at most $`2^{O(b^9)}`$. Indeed the multilinear evaluation vectors through degree eight have length $`L=\sum_{i=0}^8\binom bi`$. The span of the vectors at zeros determines exactly which vectors are zeros, since the polynomial defines a linear functional killing that span. Choose at most $L$ vectors from $`2^b`$ to specify it. The union bound tends to zero.

Color each closed projective ball of radius $r$ by its center, assigning unused patterns color zero. The first property makes the assignment consistent. The second property is needed even for the space selected **after** the coloring. Merely subtracting the density of the exceptional patterns from the global density of the centers need not work.

Slice $T$ by fixing $u$. At least $`2^{m-b-K-1}`$ slices have density at least $`2^{-K-1}`$, by averaging. For each color take a center outside $`E_U`$ in each such slice, using the terminal $U$ of the selection. If this word had a chosen different-color witness with a frequent pair, the distance would be at most $r$, contrary to the coloring. Discarding at most $`2^{2b+m/2}`$ infrequent words leaves the claimed number, since $`b=O(\log m)`$. This proves (1).

## Applied to every complete child

Let $q$ expose $F$ and $`P(F)=C_{m-k}`$ with $`1\le k\le c\log_2 m`$. Use the linear part of $P$ for differences. One can also allow a translation, with its known linear price correction. Take $T$ to consist of all parent words in $F$ projecting to child vertices. It contains at least $`2^{m-k}`$ words. It is a degree-at-most-eight zero set. Impose the winning score equation, the binary equations on the projected singles and equality of each projected pair to the corresponding product. Each equation has degree at most four on the parent cube. Sum their squares. The same observation works with arbitrary real coefficients.

Write $L$ now for the linear difference map to the mixed spin entries. On an actual word its affine version reads $`4x_ix_j-2x_i-2x_j+1`$. The child hull is full dimensional by testing zero, singleton and two-element words. Thus $`W=L(\ker P)`$ has dimension at most $`D_m-D_{m-k}\le mK`$. By (1) each color has at least $`2^{m-b-K-2}`$ parent words all of whose fellow preimages of the same child vertex have that color.

There are exponentially many **distinct** such vertices for each color. In any fiber of $P$ a set of $h$ parent words has affine span of dimension at most $`mK`$ in the singles and pairs. Here is a short bound. Scan the squarefree monomials in order of degree, breaking ties lexicographically, keeping an evaluation column exactly when independent on those words. The kept sets are downward closed. If one set was skipped, multiply its earlier expansion by a disjoint monomial and reduce squares. Every term is still earlier than the enlarged set, by a drop in degree or preservation of lexicographic order under disjoint union. All monomials together span all functions on the words by point indicators. Thus there are $h$ kept sets. A kept set of size $a$ forces all its pairs to be kept, whence $`\binom a2\le mK+1`$ by the affine bound. Consequently

```math
 h\le \sum_{i\le 2+\sqrt{2(mK+1)}}\binom mi=2^{o(m)}.
```

So each color has $`2^{m-o(m)}`$ exclusive vertices. In particular for **each** red color $`j\ne0`$ there is an edge to a blue (color zero) vertex such that no projected parent word in $F$ lies in the relative interior. Any two child vertices form an edge. Penalize disagreeing with their common bits and enforce all varying bits to agree up to the prescribed flips, by negative squared differences. The winners are exactly the two words. The $`2^{2m-o(m)}`$ candidate edges for this color have disjoint relative interiors and there are only $`2^m`$ parent words.

## Scope and checks

This is a separation of **patterns**. A single signed comparison can use many patterns. There is no lower bound on the number of comparisons from (1) alone. The proof also controls a common low-dimensional span of artificial slope errors without requiring a common projection for their specialized values.

At repository revision `81a9c69df9ff40ecefe28213ffb707354b12f65e` compare the [two-bank selection](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-cut-sum/review.md) and the [downward-closed projection argument](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-winner-count/review.md). Here a chosen left pattern must be separated from both the earlier space and an arbitrary substitute. The down-set argument is reused for fiber sizes. The [weighted gate elimination paper](https://eccc.weizmann.ac.il/report/2015/170/) studies dispersers for systems of quadratic equations over the binary field. Here the sets are real zero sets, and separated balls must still hit after discarding the exceptional patterns for any space in (2). Priority is open.

Run from the root with the pinned Lean 4.19.0 and built sibling Mathlib packages.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-simplify
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Mixed.lean")
node graph/github_math.cjs "$d/colors.md"
```

`MixedDiscrepancy.step` uses only `propext`, `Classical.choice` and `Quot.sound`. The functional's existence, selection, counting, coloring and geometry are hand arguments.
