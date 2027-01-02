# Selecting one binary background for all separating directions

This is an independent check of the common encoding step in [the pinned argument](../cc-adversary/reservoir.md#one-fixed-encoding-for-every-functional) at `5a1c3017222ecbd6267711dcd65498134c97ef32`. It uses diagonal dominance and random multiples of tight cliques. The background may depend on the space of readings. It is fixed before choosing any separating inequalities.

## What the construction supplies

Use $`k=3r`$ labels, $`d=\binom{k}{2}`$ edges and two unsigned $w$-bit fields on each edge, the second subtracted from the first. Write $`v_A`$ for the edge vector of an $r$-clique. Pair the first $`2r`$ labels and leave $r$ neutrals. A row $S$ chooses one label of every pair. Every clique meeting $S$ once or twice is tight for that row, since its loss at hit count $j$ is $`(j-1)(j-2)/2`$.

Let $`\Phi`$ be a fixed linear map of the input bits into a real vector space of dimension at most $`a\ge1`$. A reading has linear part $`f\Phi`$. Take any positive integer $`t=O(\log k)`$ and $`T=2^t`$. In one block per field, a common offset is used across edges. Level numbers start at zero inside the block. The construction gives a required word $z$ whose decoding is a conic combination of cliques tight for **all** rows. One active block is empty. For any edge vector $y$ of integers in $`[0,T)`$, let $`z[y]`$ set its positive-field digits there. Let $`z_A`$ set just the positive-field bit at level $t$ there on the edges of $A$.

For every $f$ there is an edge functional $F$ and a number $`W\ge0`$ with

```math
\begin{aligned}
 f\Phi(z_A-z)&=F(v_A),\\[0pt]
 \left|f\Phi(z[y]-z)-F(y)/T\right|&\le W,\\[0pt]
 f\Phi(z-z')&\ge2W\quad\text{for some required encoding }z'\text{ of the same array as }z.
\end{aligned}
```

Only $`z'`$ may change with the reading among the background encodings used in these conclusions. In particular, an affine reading nonnegative on every required point has value at least $`2W`$ at $z$. The $`z_A`$ are all required. No positive separation margin has been assumed.

## Choosing the empty block

Use $`b=\lceil\log_2(d+1)\rceil`$ and $m$ disjoint blocks of $`t+1+b`$ levels per field, where

```math
 H=\lceil 10000\,a\log_2 k\rceil,\qquad m=4aH+1.
```

In each block $j$ and edge, write $`P_h,Q_h`$ for the columns of $`\Phi`$ on the two fields at level $h$, suppressing block and edge indices. Include both switch vectors at each $`0\le h\lt t`$,

```math
 E_h=P_h+Q_h,\qquad D_h=P_{h+1}-P_h+Q_h .
```

Write $`w_j(f)`$ for the sum of the absolute readings of these vectors over all levels and edges in this block, with multiplicities.

**Selection lemma.** For arbitrary such vector lists in dimension at most $a$, there is a block $i$ satisfying, simultaneously for all $f$,

```math
 \sum_{j\ne i}\min(w_j(f),w_i(f))\ \ge\ H w_i(f). \qquad (1)
```

Otherwise for each $i$ choose a violating $`f_i`$ scaled to $`w_i(f_i)=1`$. Choose a signed sum $`u_i`$ from its list with $`f_i(u_i)=1`$. Then $`|f_j(u_i)|\le w_i(f_j)`$. Form a matrix with zero diagonal and off-diagonal entries $`A_{ij}=\min(1,w_j(f_i))`$. Its total is strictly less than $`mH`$, so its average off the diagonal is below $`1/(4a)`$.

Delete a row and the corresponding column at a time, keeping this average below the same threshold until $`2a`$ indices remain. With $n$ indices each off-diagonal term occurs in exactly $`n-2`$ of the $n$ deletions, which proves the averaging step. The surviving total is below $a$. More than $a$ rows have sum below one. Keep those rows and the matching columns. There is no clipped entry in any such row. The corresponding matrix $`(f_i(u_j))`$ has diagonal one and off-diagonal absolute row sums below one. In any nonzero linear relation among the $`u_j`$, evaluating at the reading of a largest absolute coefficient gives a contradiction. This exceeds the ambient dimension.

[Block.lean](Block.lean) proves (1) with $`m\ge4aH+1`$ for real $`H\ge1`$. It handles zeros, repetitions and arbitrarily unbalanced widths.

Keep this block $i$ empty and take $`W=w_i(f)`$. Define $F$ by the top prices $`f(P_t)`$ on its edges. For one edge let $`x_h=f(P_h)-2^{h-t}f(P_t)`$. Then $`x_t=0`$ and $`x_{h+1}-2x_h=f(D_h)-f(E_h)`$. Summing $`2|x_h|\le |x_{h+1}|+|f(D_h)|+|f(E_h)|`$ and then summing over edges bounds all digit errors together by $W$. This proves the first two properties, regardless of the bits used by $y$.

## Equivalent encodings in the other blocks

For each edge $e$ fix a clique $`M_e`$ containing it and a whole pair. If an endpoint belongs to a pair, complete that pair. For two neutral endpoints add any pair. Fill to size $r$ with neutrals. This works for $`r\ge4`$. The clique has one or two hits on every row.

Independently in each other block take $`R=2^{t+1}`$ and sample all $`\lambda_e,n_e`$ independently and uniformly in $`\{0,\ldots,R-1\}`$. Encode

```math
 U=\sum_e \lambda_e v_{M_e},\qquad (p_e,n_e)=(U_e+n_e,n_e).
```

Both fields fit since $`p_e\lt(d+1)R\le2^{t+1+b}`$. Here $U$ denotes a local edge vector, separate from the grid size parameter. On each edge $`U_e\bmod R`$ is uniform because its own mask coefficient occurs with multiplier one. Consequently $`(p_e\bmod R,n_e)`$ is a uniform pair. Dependence between different edges of the block is allowed.

At level $h$ the following changes preserve the decoded array exactly. The bits in each pattern are listed in the order in the second column.

| Switch | Bits | Forward change | Probability of each orientation |
|---|---|---|---|
| $`E_h`$ | $`(p_h,n_h)`$ | `00` to `11` | $`1/4`$ |
| $`D_h`$ | $`(p_{h+1},p_h,n_h)`$ | `010` to `101` | $`1/8`$ |

For each enabled switch count its positive decrease under $f$, zero if it increases the reading. Split switches into three families, all $E$, even $D$ and odd $D$. Within each family the bit supports are disjoint. Thus every profitable switch in one family can be performed simultaneously. Let $`B_j(f)`$ be one third of the total positive decreases across families in block $j$. The best family can decrease the price by at least this much. Equal probabilities of the two orientations give

```math
 0\le B_j(f)\le w_j(f),\qquad \mathbb E B_j(f)\ge w_j(f)/24 .
```

## Simultaneity over real functionals

For a fixed $f$ with $`W\gt0`$ put $`X_j=B_j(f)/\max(W,w_j(f))`$ for $`j\ne i`$. These independent variables lie in $`[0,1]`$ and by (1) their expectations sum to at least $`H/24`$. The chord bound $`\exp(-x)\le1-x/2`$ on this interval and Markov's inequality give

```math
 \Pr\left(\sum_{j\ne i} B_j(f)\lt2W\right)
 \le \Pr\left(\sum_{j\ne i}X_j\lt2\right)
 \le \exp(2-H/48).
```

For zero $W$ failure is impossible. To make this uniform restrict functionals to the span of all switch vectors, of dimension $`s\le a`$. If $`s=0`$ every choice works. Otherwise the signs of the $`M=2dtm`$ switch readings give closed polyhedral cones, allowing zeros on either side. They are pointed since the vectors span. On each cone $`\sum_{j\ne i}B_j-2w_i`$ is linear for every sampled encoding. Only the extreme rays need testing. Indeed intersect the cone with $`\sum_j w_j=1`$. The slice is bounded since this sum is a norm, and a negative value there occurs at a vertex. At a vertex at least $`s-1`$ independent switch forms vanish, or a small perturbation within the slice is possible in both directions. Thus at most $`2\binom{M}{s-1}`$ fixed ray directions suffice, including both signs in dimension one. This list precedes all random choices.

The registered $`w=\Theta(k^7)`$ follows from $`\log_2 H_0=\Theta(k^3)`$, $`\log_2 U=\Theta(k^5)`$ in the grid formula. In the assigned range $`a\le k^4`$ eventually, so $`M\le k^{12}`$ eventually. Even $`2(M+1)^a\exp(2-H/48)`$ tends to zero. Some fixed choice succeeds simultaneously. For each $f$, make the profitable changes within the best family of each other block. This gives $`z'`$ and proves the third property. Unused bits stay zero.

The total field length used is $`m(t+1+b)=O(a^2(\log_2 k)^2)`$. Hence the assigned condition $`a^2(\log_2 k)^3\le c w`$ leaves room. The spare logarithm is a separate feature of this check. Randomness only proves the existence of a fixed word. The final tests and inequalities are exact.
