# An independent construction for the interval claim

The [pinned statement](https://github.com/amcnamara/research-complexity/blob/6fca8b3ca759e71b0876dac3f0b02825c6762d67/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-update-choice/intervals.md#statement) holds. The proof below grows intervals from one seed, samples on the way out of each piece, and counts a label only on the side of the cut it enters. This last change makes it possible to check the conclusion using just the far-side equalities and the coefficient budgets from the two crossing assumptions.

## What must stay common

Let $`I_0`$ be a finite integer interval, $O$ a finite outcome set and $`\mu_{xq}`$ a subprobability law on $`I_0\times O`$ for every position $x$ and label $`q\in[W]`$, $`W\ge1`$. A set of positions in a restriction includes every outcome. At a cut $`b\mid b+1`$ write $`F_{b,z}`$ for the side containing the entry site $`z\in\{b,b+1\}`$. For every start $x$ on the opposite side and label $q$ use the given identity of measures

```math
\mu_{xq}|_{F_{b,z}}=\sum_j p_j\mu_{zj}|_{F_{b,z}},
\qquad p_j\ge0,\quad \sum_j p_j\le1 .
```

One choice of coefficients works on all atoms on that side. It may depend on the cut, source and label.

For a subinterval $I$ write $`c_b(I)`$ for the number of pairs $`(z,j)`$ at an internal cut with $`\mu_{zj}(I\cap F_{b,z})\gt\eta`$. Each such pair contributes to the count in the question. Thus $`c_b(I)\le r`$ for each internal cut. Use this last bound as the induction hypothesis on counts. Take $`0\lt\eta\lt1/4`$, nonnegative integers $r,t$, seeds $`P\subseteq I`$, and a nonempty finite family $`\mathcal F`$ of tests $`I_0\times O\to[0,1]`$. Put

```math
m=\left\lceil\frac{\ln(4|\mathcal F|)}{2\eta^2}\right\rceil,\qquad
B=2+\left\lceil\frac{2}{\eta^2}\right\rceil,\qquad
A(t)=1+(2t+1)B\,2Wm .
```

We seek one set $`P\subseteq S\subseteq I`$ of at most $`|P|A(t)^r`$ positions, with integer ranks $`0\le h_x\le t`$ equal to $t$ on $P$. Each positive-rank $x$ and each $q$ must admit a single law $`\nu_{xq}`$ on genuine atoms $`(y,o)`$ of $`\mu_{xq}`$ with $`y\in S`$ and $`h_y\ge h_x-1`$. Its mass must be at most $`\mu_{xq}(I)`$ and its integrals must be within $`(2+5r)\eta`$ of the integrals against $`\mu_{xq}|_I`$ for all tests simultaneously.

## Induction on the count

The claim for an empty seed set uses the empty set, including when $I$ is empty. At $`t=0`$ keep only the seeds with rank zero. At $`r=0`$ keep the seeds at rank $t$ and for each source retain exactly its mass at its own position with the original outcomes. Across each adjacent cut in $I$ the mass beyond the cut is at most $`\eta`$ by the crossing identity, since every entry law has that bound on the relevant side in $I$. A missing side costs zero. This also handles a singleton.

Suppose $`r,t\ge1`$ and we have the conclusion for $`r-1`$ with arbitrary seed sets and horizons. At level $r$ it suffices to work from one seed $p$. Union the single-seed solutions, giving a shared position the **maximum** rank assigned there. For each source take the laws from a solution attaining that maximum. Its targets can only move up in rank and the source has precisely its old rank in that solution. Every seed has rank $t$ and sizes add as upper bounds.

### Growing from the seed

Start with $`H_0=\{p\}`$. From $`H_i`$ form $`H_{i+1}`$ for $`0\le i\lt t`$ by extending both ends, using only sources in $`H_i`$. At the right end take the largest $`y\in I`$ beyond it for which some $`x\in H_i`$ and some $q$ give $`\mu_{xq}(I\cap[y,\infty))\gt2\eta`$. Keep the old end if no such $y$ exists. Use the smallest $y$ and the corresponding left tail on the left.

* For **every** such source and label, each tail of $I$ outside $`H_{i+1}`$ has mass at most $`2\eta`$. Otherwise the first omitted position on that side qualifies.
* Keep the singleton root and each nonempty interval added on either end as separate layers. There are at most $`2t+1`$. The layer added to form $`H_i`$ has birth $i$, and the root has birth zero. For each added layer choose a law witnessing its extreme endpoint. Its source was in the previous hull, and its significant tail lies on the far side of **every** internal cut of that layer, in the direction of extension.

### Splitting a layer and losing an entry

For an added layer take the cumulative mass of its witness from left to right within the layer, summing all outcomes at each position. For each positive multiple of $`\eta^2`$ reached by this cumulative mass, mark the first position reaching it. Make each distinct mark a singleton piece and take the nonempty runs of unmarked positions as the other pieces. Every unmarked run has mass strictly below $`\eta^2`$. Otherwise it reaches the first multiple strictly above the prefix before that run. Repeated marks cost one position. There are at most $`2\lfloor1/\eta^2\rfloor+1\le B`$ pieces per layer. The root is one piece.

At an internal cut of a nonsingleton piece $J$, let $z$ be the entry in the direction of the witness, $`F=F_{b,z}`$ and $`p_j`$ its crossing coefficients. Set $`a_j=\mu_{zj}(I\cap F)`$ and $`d_j=\mu_{zj}(J\cap F)`$. The same crossing identity on two subsets gives

```math
\sum_j p_j a_j\gt2\eta,\qquad
\sum_j p_j d_j\le\eta^2 .
```

If every $`a_j\gt\eta`$ still had $`d_j\gt\eta`$, then $`\eta a_j\le\eta^2+d_j`$ for every $j$. This uses $`a_j\le1`$ for active labels and $`d_j\ge0`$ for all others. Multiplying by $`p_j`$ and summing would give

```math
2\eta^2\lt\eta\sum_jp_ja_j
\le\eta^2\sum_jp_j+\sum_jp_jd_j\le2\eta^2 .
```

Thus one pair disappears, and restriction adds no pairs in either direction. The disappearing pair may depend on the cut. Consequently $`c_b(J)\le r-1`$ everywhere required. Singleton pieces have no internal cuts.

## Preparing samples before recursion

For a probability law on finitely many atoms there is a list of $m$ atoms of positive mass, with repetition allowed, whose empirical averages are within $`\eta`$ of all given test means. To see this, take independent draws. For one test value $X$, the log moment generating function of $`X-\mathbb E X`$ has value and slope zero at zero. Its second derivative at any real argument is the variance under exponential reweighting, at most $`1/4`$ since $`X^2\le X`$. Thus its value at $s$ is at most $`s^2/8`$. Exponential Markov bounds on the sum with $`s=\pm4\eta`$ and a union bound over tests give failure probability at most $`2|\mathcal F|\exp(-2m\eta^2)\le1/2`$. Each required law gets a separate list. The lists need no shared random draws.

For every piece $J$ of birth $`i\lt t`$ prepare samples for **outgoing** transitions. Take the two parts of $`H_{i+1}\setminus J`$, one on each side of $J$. For each nonempty part $D$ let $z$ be its position adjacent to $J$. For each label $j$ put $`M_j=\mu_{zj}(D)`$. If positive, take the list for the normalized restriction $`\mu_{zj}|_D/M_j`$ and write $`E_j`$ for its empirical probability law. If zero, use zero contribution and no samples. Keep each full list for reconstructing the law, but add only its **positions** as seeds in the pieces where they fall.

Prepare these lists even for potential source pieces that may ultimately have no selected positions. This avoids any circular dependence on the results of recursive calls. Including $p$, the total number of distinct seeds across the disjoint pieces is at most $`1+(2t+1)B\,2Wm=A(t)`$.

Recurse on every piece $K$ of birth $k$ with its collected seeds $`P_K`$, cap $`r-1`$ and horizon $`t-k`$. The original laws and tests stay fixed throughout. Use the returned ranks unchanged. The root keeps rank $t$. The total size obeys

```math
\sum_K |P_K|\,A(t-\mathrm{birth}(K))^{r-1}
\le A(t)\, A(t)^{r-1}= A(t)^r .
```

## Checking a returned source

Take any selected $x$ in $J$ of birth $i$ with $`h_x\gt0`$, and any label $q$. Then $`h_x\le t-i`$ so $`i\lt t`$. Start with the recursive measure for the restriction to $J$. On each exterior part $D$ use the crossing coefficients from $x,q$ at the boundary of $J$ and add

```math
\sum_{j:M_j\gt0}p_j M_j E_j .
```

This has exactly the original mass $`\mu_{xq}(D)`$ by the identity of measures on $D$. A positive summand at an atom requires positive coefficient and positive original entry mass there, hence positive $`\mu_{xq}`$ at that same position and outcome. Each such position was seeded in a piece born by $`i+1`$ and therefore has rank at least $`t-i-1\ge h_x-1`$. The recursive contribution already meets the rank and atom conditions.

The three regions are disjoint. The total mass is at most $`\mu_{xq}(H_{i+1})\le\mu_{xq}(I)`$. The exterior error per test on $D$ is at most $`\eta\sum_j p_j M_j=\eta\mu_{xq}(D)`$. Although the two coefficient sums might together exceed one, the two **mass-weighted** sums together cannot. The two omitted tails cost at most $`4\eta`$. Thus the overall error is bounded by

```math
(2+5(r-1))\eta+\eta+4\eta=(2+5r)\eta .
```

The error recurs only when passing to a lower cut count. Growing another layer spends no additional error. This completes the induction and the check of the stated bound.
