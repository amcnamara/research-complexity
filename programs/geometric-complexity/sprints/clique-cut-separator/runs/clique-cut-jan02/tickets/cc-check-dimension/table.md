# Forcing a single nonnegative table

This derivation uses [one common binary background](selection.md) and gives an independent check of both lift conclusions. It fixes two neutral labels in every designated column. A second difference then compares all disjoint entries directly. The final counting argument gives a weaker version of [Braun, Fiorini, Pokutta and Steurer, Lemma 4](https://arxiv.org/pdf/1204.0957v3#page=10) sufficient here.

## Normal spaces and readings

A required word decodes into the cone of edge indicators $`v_A`$ of cliques of size $r$. A row $S$ contains one of each of the $r$ pairs and no neutrals, as in the background construction. For a decoded array $x$ define the homogeneous loss

```math
 \ell_S(x)=\frac{\sum_{i\lt j}x_{ij}}{\binom r2}
  -\sum_{i\in S}\frac{\sum_{j\ne i}x_{ij}}{r-1}
  +\sum_{i\lt j,\,i,j\in S}x_{ij}.
```

On a nonzero nonnegative array its sign is the sign of the question's normalized test. On a clique with $j$ hits its value is $`1-j+\binom j2`$. Thus negative loss suffices for rejection.

In the first assertion, take a matrix $`\Phi`$ whose rows are a basis of the specified subspace. For each forbidden word the hypothesis supplies an affine reading with linear part $`f\Phi`$, nonnegative on $P$ and strictly negative on that word. In the second assertion take the linear part of the affine map, with codomain restricted to its image. A point outside $Q$ violates a defining inequality or one side of a defining equation. Pulling back this affine reading absorbs the translation into its constant. It is nonnegative on the cube intersection and strictly negative at the forbidden word. Its original version is nonnegative on $Q$. Thus the construction works on the observed columns in $Q$ as well as on the input columns. This requires neither boundedness nor full dimension of $Q$. At rank zero the separation premises are impossible since both promises are nonempty.

## A short list of tight columns

Fix distinct neutrals $p,q$ once for all rows. For each row choose distinct $`u,v\in S`$. In any disjoint clique $D$ containing $p,q$, use the swaps $`p\to u`$ and $`q\to v`$, indexed by 1 and 2. Their mixed second difference is independent of the other labels,

```math
 \Delta=v_D-v_{D_1}-v_{D_2}+v_{D_{12}}
       =e_{pq}+e_{uv}-e_{pv}-e_{qu},\qquad \ell_S(\Delta)=1.
```

Here $`e_{ij}`$ is the corresponding edge unit. For each hit count one and two choose any reference mask with that count. List all masks with the same count at distance at most two swaps from its reference, including the reference. Add two masks, allowing repetition. Starting with the set of all neutrals, use both swaps for the first mask and replace a third neutral by $u$ for the second. The two extra masks cover the positive edges of $`\Delta`$. Every listed mask is tight. Write $V$ for their sum of edge vectors and $m$ for the number of occurrences. Deleting and inserting at most two labels shows that

```math
 m\le 2\left(1+2r^2+\binom r2\binom{2r}2\right)+2\le m_0=4r^4 .
```

Use $`L=200r^2`$, $`t=\lceil\log_2(4(m_0+1)L)\rceil`$, $`T=2^t`$. Take the common word $z$ from the selection lemma with this $t$. The encoding of $`y=LV-\Delta`$ in the empty block is legal since all entries lie between zero and $`Lm+1\lt T`$. The resulting word $`z[y]`$ is forbidden. Its loss equals minus one times the positive physical scale of that block, with every other block contributing zero. In particular the decoded array is nonzero.

## From strict exclusion to a uniform gap

Choose a valid reading as above for $`z[y]`$. Write $`\alpha`$ for its value at $z$, and $`s_A=\alpha+F(v_A)`$ for its values at the common required words $`z_A`$. Use the discount and digit bounds from the selection lemma. Then $`\alpha\ge2W`$, every $`s_A\ge0`$ and

```math
 0\gt \alpha + (L F(V)-F(\Delta))/T + \xi,\qquad |\xi|\le W .
```

Hence

```math
 (T/2-mL)\alpha+L\sum_{A\ \mathrm{listed}}s_A\lt F(\Delta).
```

The right side is strictly positive. Divide the whole row by it. In these units every listed reading is below $`1/L`$.

For any other tight mask, match the differing labels of its reference to those of the target, matching within each side of $S$. These $`h\le r`$ disjoint swaps can be applied in any subset without changing the hit count. Each membership bit is affine in the chosen swap bits. The reading $R$ as a function of those bits is therefore quadratic, since it is affine in the pair indicators. At $`h\ge2`$ the exact multilinear interpolation identity is

```math
 R(\mathbf1)=\sum_{i\lt j}R(e_i+e_j)
       -(h-2)\sum_i R(e_i)+\binom{h-1}2 R(0).
```

It holds on the constant, singles and pairs separately. Every term on the right comes from the list. Dropping the nonpositive sum bounds the value by $`(h-1)^2/L`$. For zero or one swap use the list directly. Thus every tight reading is between zero and $`1/200`$.

For **every** disjoint $D$ containing the fixed two neutrals the mixed difference after normalization is one. Consequently

```math
 s_D=1+s_{D_1}+s_{D_2}-s_{D_{12}}
       \ \in\ [199/200,202/200].
```

The offset cancels exactly. Neither a small-angle assumption on the observation nor a prescribed positive margin on the exclusion was used.

## Cost of the table in each lift

Let $`l=\lfloor(r+1)/4\rfloor`$ and $`n'=4l-1`$. For each $l$-subset of the first $`n'`$ pair indices take the row choosing the first label there and the second label everywhere else. For a column $l$-subset take its first labels and a fixed padding of $`r-l`$ neutrals containing $p,q$. The hit count equals the intersection size of the two index sets. This uses one $`z_A`$ per column for every row.

For any one of the three polyhedra in the question, fix a lift with $s$ inequalities and **one preimage per designated column**. For $Q$ use the affine images of the columns and the original valid readings. In the other two applications use the bit columns and the corresponding valid readings in bit space. Farkas' lemma on a nonempty polyhedron writes a valid affine reading on a lift as a nonnegative combination of the $s$ inequality slacks plus a nonnegative constant and a linear combination of the equation residuals. The last terms vanish. This is valid for unbounded fibers. Evaluating all normalized rows on the same lifted columns gives at most $`s+1`$ nonnegative products. In particular the bound for $Q$ uses its own lift directly and incurs no cube cost.

## An elementary check of the exponential estimate

Let $`E_0,E_1`$ denote uniform means over pairs of $l$-subsets of $`[4l-1]`$ with zero and one intersection, respectively. For a nonnegative product $`R(A,B)=f(A)g(B)`$ let $M$ bound it on disjoint pairs. We show

```math
 E_0 R\le18 E_1 R+4M(2l+1)2^{-l/32}. \qquad (1)
```

Use the partition experiment of [Braun et al., v3, proof of Lemma 4, pp. 10–11](https://arxiv.org/pdf/1204.0957v3#page=10). Partition the ground set uniformly into $`U,V,\{i\}`$ of sizes $`2l-1,2l-1,1`$. Write $`f_0,f_1`$ for the means of $f$ on $l$-sets in $`U\cup\{i\}`$ omitting or including $i$, and $`g_0,g_1`$ analogously on the other side. By symmetry the means of $`f_0g_0`$ and $`f_1g_1`$ over partitions are precisely $`E_0R`$ and $`E_1R`$.

Fix $`W=U\cup\{i\}`$. The distinguished label is uniform in $W$ and $`g_0`$ is fixed. Write $`\bar f`$ for the unrestricted mean on $W$. If it vanishes this side contributes nothing. Otherwise let $`p_j`$ be the inclusion probability of $`j\in W`$ under weights proportional to $f$. Then $`f_0=2(1-p_i)\bar f`$ and $`f_1=2p_i\bar f`$. Call a label bad if $`p_j\lt1/4`$. If fewer than $`l/4`$ labels are bad, their contribution to the conditional mean of $`f_0g_0`$ is at most $`\bar f g_0/4`$.

If the bad set has size $`h\ge l/4`$, let $X$ count its labels in a sampled $l$-set. Under the weighted law $`\mathbb E X\le h/4`$. Convexity gives $`\mathbb E 2^{-X}\ge2^{-h/4}`$. Under the uniform law this same moment is at most $`(2l+1)(3/4)^h`$, by conditioning independent fair bits on exactly $l$ successes, an event of probability at least $`1/(2l+1)`$. Each $`f(A)g_0\le M`$ since every set averaged on the other side is disjoint. Converting the weighted moment to a uniform sum therefore gives

```math
 \bar f g_0\le M(2l+1)(2^{1/4}\cdot3/4)^h
 \le M(2l+1)2^{-l/32},
```

using $`4(3/4)^8\lt1/2`$. The conditional mean of $`f_0g_0`$ is $`\bar f g_0`$. Thus losing bad row labels costs at most one quarter of the disjoint mean plus this exponential error. The column calculation is identical after conditioning on $`V\cup\{i\}`$. Whenever both labels are good, $`f_1g_1\ge f_0g_0/9`$. Adding the two losses proves (1), including zero factors.

Each product of the lift decomposition is bounded by two on disjoint pairs by nonnegativity. Summing (1) and inserting the two entry bounds gives

```math
 \frac{199-18}{200}\le8(s+1)(2l+1)2^{-l/32}.
```

Since $`l=r/4+O(1)`$, one may take $`\eta=1/256`$ for all sufficiently large $r$. The same constants apply to both affine conclusions and the original subspace assertion. This argument uses no bound on entries with two or more hits.
