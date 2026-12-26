# Four separate parity tilts cost order $`n^{3/2}`$ labels

DEPEND · `cr-four-marks` · `reuse` · candidate hand proof. This extends [the capped parity bound for two tilts](../cr-two-marks/product.md) at `6c8cbb8285bd7143e23ab6545c28192e712507d1`. The proof below is self-contained.

## The price

Let $A$ be uniform on four disjoint blocks of $n$ signs each, $`n\ge1`$, and $`X_i`$ the product of block $i$. Write

```math
 P=A\prod_{i=1}^4(1+X_i/2),\qquad \epsilon=1/100.
```

A known list has one hidden label drawn with prechosen probabilities. It selects a normalized visible law proportional to the exponential of a real quadratic on **all** $`4n`$ spins. Each label can change every field, interaction and strength. No auxiliary sites, observations or free shared seed. The cost is the minimum label count $`K_n`$ at whole-word total variation at most $`\epsilon`$. The result also holds allowing limits of components. No time or learning bound is involved.

Write $`B_r=\binom r{\lfloor r/2\rfloor}`$, $`b_r=2^{-r} B_r`$, and $`\rho=(3/4)^4=81/256`$. Then

```math
 \frac{4\rho-1-4\epsilon}{48\rho\, b_n^4\sqrt{4n-1}}
 \le K_n\le 120(200\sqrt n+1)^3. \qquad (1)
```

The numerator on the left is positive. As $`b_n=\Theta(n^{-1/2})`$, the order is $`n^{3/2}`$, giving fixed address cost $`(3/2)\log_2 n+O(1)`$ bits. This leaves room for reuse relative to imposing all four counts. It rules out any smaller order from redesigning the list jointly.

## A common list from pairs of cells

A cell records the four parities as bits, zero for a positive sign. The sixteen cell masses of $P$ are at most $`\rho\lt1/2`$, with conditional uniformity. Any probability vector with entries at most one half is a convex combination of vectors uniform on two entries. Indeed, at a vertex of the capped simplex two strictly intermediate entries would permit opposite perturbations. There cannot be exactly one such entry by the sum constraint. This is the [single-parity mixture argument](../cr-two-marks/cells.md#sharp-obstruction-to-sharing-via-one-parity) on a larger simplex.

Use the supervisor's [overlap construction](../../reports/2026-12-26-060558-overlap.md#achievability-with-a-common-list) at `2198493fab89bbff9470f241f13eb6dc98616256`. For a pair $`u,v`$ choose a coordinate $j$ where they differ. For each $`i\ne j`$ take the negative-spin count in block $i$, adding the negative-spin count in block $j$ if $`u_i\ne v_i`$. The three prescribed parities of these counts are those produced by $u$. Exactly $u$ and $v$ satisfy them, according to the free bit at $j$. The uniform law on this pair of cells has density eight on its support relative to $A$.

Under $A$ each count has variance at most $`n/2`$. Restrict all three to distances at most $`100\sqrt n`$ from their fair means. By Chebyshev and a union bound the omitted probability under the pair law is at most $`8\cdot3/20000`$. Each retained joint tuple imposes a single uniform conditional law in closure, by subtracting a common large multiple of the sum of the three squared count deviations from that tuple. The score is quadratic even with shared spins. Use the conditional tuple probabilities after truncation. The remaining positive TV slack suffices for finite penalties. Include the pair and tuple in **one** global label. Convexity bounds the total error, and there are at most $`\binom{16}2=120`$ pairs. This proves the upper bound.

## A bound at one quarter

Allow arbitrary block lengths $`\mathbf r=(r_1,\ldots,r_m)`$, including zeros. The parity vector of a word is in $`G=\mathbb F_2^m`$, using the same bit convention. Write $`N=\sum_i r_i`$,

```math
 B(\mathbf r)=\prod_i B_{r_i},\qquad H(N)=\sqrt{\max(1,N-1)},\qquad
 M(\mathbf r)=B(\mathbf r)H(N).
```

For a nonnegative weight $f$ let $`p_i`$ denote its **total** mass on cell $`i\in G`$. For any unnormalized $`f=\exp(q)`$ with $q$ quadratic, any desired cell $c$, and any set $T$ of at most two other cells, put $`l=3-|T|`$. We prove for every $`t\gt0`$,

```math
 \sum_{x\text{ in }c}\min(f(x),t)
 -\frac1l\sum_{i\notin T\cup\{c\}}p_i
 \ \le\ M(\mathbf r)t . \qquad (2)
```

Only words in the desired cell are capped. Cells in $T$ are ignored altogether. These additional tests let the proof handle concentrated mass outside the desired cell.

**Application.** For the four blocks take $c$ to be the all-positive cell, $`T=\varnothing`$ and $`t=16\rho\,2^{-4n}`$, the target probability of each word of $c$. Apply (2) to every positive weighted summand of the candidate $Q$. The sum of the capped contributions is at least $`\sum_{x\text{ in }c}\min(P(x),Q(x))\ge\rho-\epsilon`$. The full mass outside is at most $`1-\rho+\epsilon`$. Thus

```math
 \rho-\epsilon\le(1-\rho+\epsilon)/3+K_n\,16\rho\, b_n^4 H(4n).
```

This proves (1) once (2) is established. No accuracy conditional on the label or on a rare cell is assumed.

## Removing mass to achieve balance

Call a weight balanced if every cell has at most a quarter of the total mass. Suppose a finite nonnegative weight satisfies all tests (2) with coefficient $R$ in place of $`M(\mathbf r)`$. It can be made balanced by removing fractions $`0\le\alpha_x\le1`$ of individual weights, supported on at most three cells, with

```math
 \sum_{x\text{ in }i}\alpha_x\le R\quad\text{for each cell }i. \qquad (3)
```

Here the cost counts fractions of atoms, regardless of their masses.

Start with no selected cells. When the selected set $J$ has size $s$, compute $`u=\sum_{i\notin J}p_i/(4-s)`$. Select another cell if its mass exceeds $u$. This strictly lowers $u$ and cannot continue past three selections since then the denominator is one. At termination all selected cells have mass above the final $u$, all others at most $u$. Trim every selected cell down to $u$, leaving total mass $`4u`$. This also works if $`u=0`$.

In a selected cell $c$ remove mass from largest to smallest, using a fraction of the last atom if needed. At its positive size $t$, the capped mass in $c$ minus $u$ equals $`t\sum_{x\text{ in }c}\alpha_x`$. Indeed each completely removed atom contributes $t$ to this difference, each untouched atom zero and a partially removed atom its removed fraction times $t$. Use (2) with $`T=J\setminus\{c\}`$, for which the comparison mass is precisely $u$. This proves (3).

## Multiplying two parts

Suppose weights $f,g$ on disjoint sites with cell group $G$ admit the preceding removals at costs $R,S$, respectively. The combined cell of $`(x,y)`$ is the sum of the two parity vectors. Then $`f(x)g(y)`$ satisfies every test (2) with coefficient **at most $`2RS`$**.

Write $`f=f_0+f_1`$, where $`f_1(x)=\alpha_x f(x)`$ is removed. Likewise write $`g=g_0+g_1`$ with fractions $`\beta_y`$. The weight $`f_0g+f_1g_0`$ is balanced, since fixing a word of either factor translates cells in the other factor. For any balanced weight of total mass $W$, the desired cell has mass at most $`W/4`$, and the comparison cells outside $`T\cup\{c\}`$ have mass at least $`lW/4`$. Thus the balanced part contributes at most zero to the signed test even without capping.

For a desired word pair of product weight $w$, use

```math
 \min(w,t)\le (1-\alpha_x\beta_y)w+\alpha_x\beta_y\min(w,t).
```

It remains to bound the second contribution, subtracting the **full** comparison mass of $`f_1g_1`$ divided by $l$. The removed cells that can hit $c$ match one-to-one, each first cell $i$ with second cell $`c+i`$. Each such match contributes at most $`RSt`$ by (3), and also at most the product of its removed cell masses. If there are at most two matches we are done.

For three matches, name their first cells $`i_1,i_2,i_3`$ and write $`A_j,D_j`$ for the removed masses on $`i_j,c+i_j`$. Put $`z=\min_j A_j D_j`$. The three unordered pairs $`j\ne k`$ give three **distinct** non-target cells $`c+i_j+i_k`$. Each receives both crossed products and hence mass at least

```math
 A_j D_k+A_k D_j\ge 2\sqrt{A_j D_j A_k D_k}\ge2z.
```

At least $l$ of these cells are outside $T$. Their contribution after division by $l$ is at least $`2z`$, enough to cancel the smallest match, whose capped contribution is at most $z$. The remaining two matches cost at most $`2RSt`$. This proves the asserted product estimate, including the case of different prices or support sizes in the two parts.

## Pairing two words

Let $`R(\mathbf r)`$ be the supremum of the left side of (2) divided by $t$ over all allowed scores, caps, desired cells and ignored sets. It is finite, bounded by the largest cell cardinality, and nonnegative since the weights can be scaled toward zero. We claim for $`N\gt0`$,

```math
 R(\mathbf r)^2\le
 2\sum_{D\text{ even in every block}}
 R(\mathbf d)R(\mathbf r-\mathbf d),\qquad
 d_i=|D\cap\text{block }i|. \qquad (4)
```

Fix a test. Write $a$ for the desired capped mass and $b$ for the total comparison mass. Before squaring, if some comparison cell has mass larger than $`b/l`$, add it to $T$. This decreases the average $`b/l`$, increasing the test value. Such a step is impossible at $`l=1`$. Using the final $T,b,l$, we therefore have

```math
 \sum_{i\notin T\cup\{c\}}p_i^2\le b^2/l .
```

Assume $`a\gt b/l`$, as only positive excesses need an upper bound. Then

```math
 (a-b/l)^2\le a^2-(b/l)^2
 \le a^2-\frac1l\sum_{i\notin T\cup\{c\}}p_i^2 . \qquad (5)
```

Expand the last expression over ordered pairs. Each square uses two words in the same parity cell. Their disagreement set $D$ has even size within each block. Conversely every word $x$ and such $D$ determine a same-cell ordered pair $`(x,x^D)`$ where the second word flips $D$. In the positive square, the product of two capped weights is at most the product capped at $`t^2`$. Hence (5) is bounded by a sum over these $D$ of tests (2) at cap $`t^2`$ for the weights

```math
 f(x)f(x^D)=\exp(q(x)+q(x^D)).
```

For fixed $D$, each interaction crossing between $D$ and its complement cancels. The weight factors into two unnormalized exponentials of quadratics, with block sizes $`\mathbf d`$ and $`\mathbf r-\mathbf d`$. Their parity vectors add to that of $x$. Use (3) and the product bound just proved. Divide by $`t^2`$ and take the supremum to obtain (4). This uses the [two-draw split](../cr-two-marks/product.md#two-draws-and-cancellation-of-the-cross-interactions) without a restriction on signs of couplings.

## Closing the bound

The [central subset identity (14)](../cr-two-marks/product.md#counting-the-cuts-and-closing-the-induction) gives

```math
 \sum_{D\text{ even in every block}}
 B(\mathbf d)B(\mathbf r-\mathbf d)= B(\mathbf r)^2. \qquad (6)
```

In each block count pairs of subsets of size $`\lfloor r_i/2\rfloor`$ by their symmetric difference. Choose half of that difference for the first subset and a common part of size $`\lfloor(r_i-d_i)/2\rfloor`$ from the remaining sites. The choices multiply over blocks.

For $`N\ge5`$ and any $`0\le j\le N`$,

```math
 2H(j)H(N-j)\le H(N)^2=N-1. \qquad (7)
```

For $`2\le j\le N-2`$ use twice the geometric mean bounded by the sum $`N-2`$. At $`j=1,N-1`$ use $`2\sqrt{N-2}\le N-1`$. At $`j=0,N`$ use $`2\sqrt{N-1}\le N-1`$.

Induct on $N$. For $`N\le4`$ the largest cell cardinality is at most $`M(\mathbf r)`$. Indeed each nonempty block contributes $`2^{r_i-1}`$, equal to $`B_{r_i}`$ for sizes one and two. At most one block has size three or four, with ratio $`4/3\le\sqrt2`$. The empty instance has one word.

For $`N\ge5`$, suppose $`\lambda=R(\mathbf r)/M(\mathbf r)\gt1`$. Each product on the right of (4) costs at most $`\lambda M(\mathbf d)M(\mathbf r-\mathbf d)`$. Both instances are smaller for proper nonempty cuts. Only one can have the original size for the empty or full cut. By (6) and (7) we get

```math
 \lambda^2 M(\mathbf r)^2\le\lambda H(N)^2 B(\mathbf r)^2=\lambda M(\mathbf r)^2,
```

a contradiction. This proves (2). In particular the factor two in the product bound is what permits a square-root loss in total length over the central product. For four equal growing blocks the result is strong enough to match the pair-of-cells upper construction.
