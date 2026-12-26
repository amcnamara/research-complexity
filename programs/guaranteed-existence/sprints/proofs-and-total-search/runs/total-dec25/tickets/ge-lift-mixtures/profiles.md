# Arbitrary cell masses and unequal blocks

LIFT · candidate extension of [the fixed-score comparison](ceiling.md) · the statement concerns the same certificates as (4)

Let $`r\ge1`$ disjoint blocks of $`n_i\ge1`$ signs have prescribed products defining $`D=2^r`$ cells. Write $`m=2^{\sum_i n_i}/D`$ for the number of words per cell. Let $P$ be uniform within each cell with arbitrary real cell probabilities $`p_i`$ (indices for cells are distinguished from block indices by context). Set $`H=\max_i p_i`$, $`h=H/m`$ and $`0\le\epsilon\le1`$. Keep all visible interactions and limits. Let $S$ denote (4) for this target and error. The answer at leading order depends only on $H$.

Define $`c_i=\lfloor n_i/2\rfloor`$, $`b_j=2^{-j}\binom j{\lfloor j/2\rfloor}`$ and

```math
T=\frac{1}{D\prod_i b_{n_i}},\qquad
U=\sum_{t\in\mathbb Z}\prod_{i=1}^r
\frac{\binom{n_i}{c_i+t}}{\binom{n_i}{c_i}},\qquad
\Lambda=\frac{2T}{U}. \qquad (9)
```

Use zero for an out-of-range binomial coefficient. Then

```math
0\le S-T\frac{(2H-1-2\epsilon)_+}{H}
\le D\Lambda+\frac{2T}{m}. \qquad (10)
```

Here $`x_+=\max(x,0)`$. For fixed $r$ and shortest block length $`n_*=\min_i n_i`$ tending to infinity, $`U=\Theta_r(\sqrt{n_*})`$. Thus the error divided by $T$ vanishes uniformly in the target and accuracy. At or below the heavy-cell boundary the statement is only an upper bound on certificate size. It need not identify the next scale. The explicit two-block estimate (5) has a smaller remainder.

## Testing cells singly and in pairs

Normalize the one-sided price to one and write $`A_i(v)=\sum_{z\in i} f_z(v)`$. A shifted central slice in each block and the incidence argument (6) give $`A_i(v)\le T`$ for $`0\le v\le h`$. The slice is inside one cell so its weight is at most $H$.

For two distinct cells, let $E$ be the nonempty set of blocks in which they differ. Fix the negative counts on blocks outside $E$ at their central integers. In $E$ require all negative counts **minus their respective central integers** to be equal to each other, leaving their common value free. These constraints are linear in the signs. Penalize the sum of their squared deviations from equality in the exponent, and take the limit. The resulting uniform support is contained in a pair of cells since all free parities change together. A sign translation puts it in the desired pair. This is a single component. For a singleton $E$ its count is simply unrestricted.

The support size is $`\prod_i\binom{n_i}{c_i}`$ times the sum in (9) with the product inside the sum restricted to $E$. Each ratio there is in $`[0,1]`$, so the sum is at least $U$. The smallest support in this family comes from changing every product together. Translations preserving the pair yield inclusion at least $`U/(2T)`$. Therefore

```math
A_i(v)+A_j(v)\le\Lambda
\quad\text{for distinct cells and }0\le v\le 1/(2m). \qquad (11)
```

The weight is at most one even for short blocks, since the support is in two cells. This construction uses the same freedom to mix counts as the receiving [overlap argument](https://github.com/amcnamara/research-complexity/blob/2198493fab89bbff9470f241f13eb6dc98616256/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/reports/2026-12-26-060558-overlap.md) and [pair construction](https://github.com/amcnamara/research-complexity/blob/f58f52fcf891c10e613f490d27153018a5a28f02/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-four-marks/quarter.md). Here one tuple of centered differences tests a charge on two cells. There is no count window or simulated mixture in the upper bound on $S$.

For the size estimate drop all the ratios except that for a shortest block to get $`U\le1/b_{n_*}`$. Conversely take $`0\le t\le\sqrt{n_*}/8`$. In the product formula for each ratio, the factor at step $`1\le j\le t`$ is $`(n_i-c_i-j+1)/(c_i+j)\ge 1-4j/n_i`$. The total of the losses in each block is at most $`2t(t+1)/n_i`$, at most $`1/2`$ for sufficiently large $`n_*`$. Hence every such summand is at least $`2^{-r}`$. This proves the stated order by the central binomial estimate.

## Comparing heights without continuity

Suppose $`0\lt v\le h`$. Write $a,b$ for two subadditive cell sums on $`[0,h]`$ with $`a(0)=b(0)=0`$, $`a(x)\le T`$ there and $`a(x)+b(x)\le L`$ on $`[0,v]`$ for $`L\ge0`$. Then

```math
v a(h)+h b(v)\le(h+v)L. \qquad (12)
```

Take an interval of length $`Rh`$ for a positive integer $R$. Partition it into $R$ intervals of length $h$, and separately into $`k=\lfloor Rh/v\rfloor`$ intervals of length $v$ plus a possible shorter tail. Cut at all endpoints from both partitions. There are at most $`R+k`$ pieces. The tail, if present, lies in the last heavy interval since its length is less than $`v\le h`$.

Bound $`R a(h)`$ above by the sum of $a$ on all piece lengths. Bound $`k b(v)`$ above by the sum of $b$ on all pieces except the possible tail. The paired terms cost at most $L$ each. The single tail costs at most $T$. Thus $`R a(h)+k b(v)\le(R+k)L+T`$. Divide by $R$ and use $`k/R\to h/v`$. No evaluation of either function at a limiting argument is needed. When $`h/v`$ is an integer the partitions are nested and $`hL`$ alone suffices on the right of (12), as in (7).

[The Lean proof](Comparison.lean) uses a second argument. Put $`g(x)=v a(x)-x(L-b(v))`$. This subadditive function has $`g(v)\le0`$, is bounded above and satisfies $`g(t)+g(v-t)\le vL`$ on $`[0,v]`$. It is bounded below there by subadditivity at $h$ and the upper bound on $`g(h-t)`$. For each such $t$ remove whole copies of $v$ from $`h-t`$ to leave $`s\in[0,v]`$, so $`g(h)\le g(t)+g(s)\le g(t)+vL-g(v-s)`$. Taking $`g(t)`$ down to its infimum gives $`g(h)\le vL`$, equivalent to (12).

## The error budget and the boundary

The lower estimate in (10) follows from the receiving [clipped inequality (11)](https://github.com/amcnamara/research-complexity/blob/df4df2948be8e3da92dc80d242db77afa661c38e/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-two-marks/product.md). Clip hits on a heaviest cell at $h$ and subtract the entire complement. The target score is $`2H-1`$, the TV loss is at most $`2\epsilon`$, and the upper price is $`h\prod_i\binom{n_i}{c_i}=H/T`$. One may always use the zero score with unit price.

**Positive excess.** If $`H\gt1/2+\epsilon`$, call the heavy cell zero. Delete all mass on $`j=\lfloor\epsilon/h\rfloor`$ uniformly sampled distinct heavy words, adding $`\delta=jh`$ uniformly to one other cell. All light cells are now uniform at heights $`v_i`$ with $`m\sum_{i\ne0} v_i=1-H+\delta\lt1/2`$. The TV distance is $`\delta`$. Apply (12) with $`a=A_0`$, $`b=A_i`$, $`L=\Lambda`$ and $`v=v_i`$ for each positive light height. Taking the expected score gives

```math
\begin{aligned}
R(F,1)&\le(1-j/m)A_0(h)+\sum_{i\ne0} A_i(v_i)\\[0pt]
 &\le \frac{2H-1-2\delta}{H}A_0(h)+D\Lambda\\[0pt]
 &\le \frac{2H-1-2\epsilon}{H}T+\frac{2T}{m}+D\Lambda .
\end{aligned} \qquad (13)
```

The sum of the ratios $`v_i/h`$ is less than one. The heavy coefficient is nonnegative and $`\epsilon-\delta\lt h`$.

**Zero excess.** If necessary transfer $`H-1/2`$ out of a heavy cell into any other cell, uniformly within each, to obtain a law in the ball with every cell mass at most one half. Arrange the resulting masses as consecutive half-open arcs of the unit circle. Pair each point with its antipode. The two cells in a pair differ. For each unordered pair $`i,j`$, let $`t_{ij}`$ be the length of arc in $i$ paired to $j$, equal to the length in $j$ paired to $i$. At most $D$ distinct pairs have positive length. Indeed the endpoints modulo half a turn divide the half-circle with identified ends into at most $D$ intervals on which the unordered pair is constant up to endpoints.

Each cell's word height is now the sum of its incident $`t_{ij}/m`$. By subadditivity the score is at most the sum of the corresponding pair scores at these heights. Each costs at most $`\Lambda`$ by (11). This proves (10) also at exact equality in the TV boundary.
