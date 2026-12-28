# The prefix chosen before any matching information

Use [the first and second read bound (9)](charges.md). Put $`\alpha=1-1/\sqrt2`$ and

```math
C=\frac{\alpha a_V+(1-\alpha)a_I}{2}
=\frac{a_V}{2}+\frac{a_I-a_V}{2\sqrt2}
=4.1511325589\ldots . \qquad (14)
```

Write $`T_{\rm all}`$ for the optimum over all matching labels of the permitted size, and $`T_{\rm dir}`$ for the optimum using the first $`n/4`$ pairs in least-unmatched order. We prove that for each positive tolerance, for every sufficiently small slack and then every sufficiently large multiple of four,

```math
C-o(1)\le \frac{T_{\rm all}}{mL}
\le \frac{T_{\rm dir}}{mL}\le C+o(1). \qquad (15)
```

Here the two vanishing errors can be made smaller than the tolerance in that order. In particular either inner lower or upper limit gives the same leading coefficient. No comparison of the two finite optima in the opposite direction is required.

## Arbitrary labels

The first count $k$ at a crossing determines a weight $`z=\min(1,(a_I L-k)_+/(dL))`$ with $`d=a_I-a_V`$. Let $`u_i`$ be the average of these weights over the $`N=B-1`$ crossings on ladder $i$. These weights can be arbitrary functions of the original tape. They are fixed before the label. If $D$ is the right cost in (9),

```math
k+D\ge a_I L-dLz+2dLz\,\mathbf 1\{i\notin V\}. \qquad (16)
```

This is an identity for $`k\le a_I L`$. On marked ladders $`k+D=\max(k,a_V L)`$. On unmarked ladders with $`k\le a_I L`$ the lower bound prices the missing first investment and **also** the penalty for not knowing which design to use in advance.

We next bound the expected saving for any fixed set $A$ of $`sn`$ ladders, conditional on the tape. Each crossing in (16) belongs to one ladder. Let $I$ be the number of true pairs touching $A$. Since the matching is uniform and independent of the first design,

```math
\mathbb E I=sn-\frac{sn(sn-1)}{2(n-1)}
\ge n(s-s^2/2).
```

Every incident pair outside the marked set leaves at least one vertex of $A$ unmarked. Also each marked edge accounts for at most two vertices. Apply (1) with $`\xi=\eta^2`$ to get

```math
\frac{\mathbb E|A\setminus V|}{n}
\ge \max(0,s-s^2/2-1/4,s-1/2)-2\xi. \qquad (17)
```

If the chosen label channel itself varies with an independent design tape, apply the refinement per tape. The bounds are uniform. Neither the marked subset nor the choice of its endpoints has been assumed independent of $M$.

Subtracting twice the maximum on the right of (17) from $s$ gives

```math
\begin{cases}
s & 0\le s\le\alpha,\\[0pt]
s^2-s+1/2 & \alpha\le s\le1/\sqrt2,\\[0pt]
1-s & 1/\sqrt2\le s\le1 .
\end{cases}\qquad (18)
```

This is at most $`\alpha`$ throughout. The convex middle expression attains that value at both endpoints. Apply this to the nested sets $`A_t=\{i:u_i\ge t\}`$ and integrate from zero to one. The expected value of $`n^{-1}\sum_i(u_i-2u_i\mathbf 1\{i\notin V\})`$ is at most $`\alpha+4\xi`$. This step covers heterogeneous first counts and arbitrary randomized designs.

By (9) and (16) the mean paid cost per crossing is at least $`(a_I-d\alpha-4d\xi)L-o(L)`$. There are $`nN`$ crossings and each horizontal read pays once. The uniform-word experiment (8) never costs more than the original path cap. Dropping the nonnegative anchor and rung costs in the lower bound and using $`N/B\to1`$ proves the first inequality in (15).

## How the direct label fits

At step $j$, starting at zero, the least unmatched ladder is determined by earlier pairs and only the partner needs to be specified. There are exactly

```math
\prod_{j=0}^{n/4-1}(n-2j-1)
\le n^{n/4}\exp(-n/16)
\le 2^{\lfloor(n/4)\log_2 n\rfloor} \qquad (19)
```

possibilities, with the last inequality for $`n\ge12`$. The first inequality uses $`1-u\le\exp(-u)`$ and the sum of the first $`n/4`$ odd integers. For four and eight the counts are $3$ and $35$, within $4$ and $64$. Use a single mixed-radix index, avoiding a separate rounding loss for every partner. The reader never receives this index.

## A fixed first list for the direct label

Fix $`0\lt\beta\lt\alpha`$ and designate the first $`\lfloor(\alpha-\beta)n\rfloor`$ ladders as a prefix. With probability tending to one all of them belong to disclosed pairs. Indeed, the algorithm completes all pairs incident to the prefix before starting a pair disjoint from it. The expected number incident divided by $n$ tends to $`s-s^2/2\lt1/4`$ for $`s=\alpha-\beta`$. The variance is $`O(n)`$. To see this, count internal edges using unordered pair indicators, each of mean $`1/(n-1)`$. Overlapping pairs have nonpositive covariance and the covariance of disjoint pairs is $`1/((n-1)(n-3))-1/(n-1)^2=O(n^{-3})`$. Chebyshev gives the claim. If coverage fails, stop after the first list and use a fixed report. This event is independent of the word and site and has probability at most $`\eta/32`$ for large $n$.

Use the [published block construction (6)–(11)](https://github.com/amcnamara/research-complexity/blob/15b4630b3f43ce363f7a0a2f74e4962d93e08242/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-shared-flip/construction.md) as follows. It partitions each ladder into $`b=\lfloor N/r\rfloor`$ blocks with $`r=\lceil L\rceil`$ and appends the remainder to the last. Strong votes have length $`g=\lceil4L/\log_3(2/\sqrt3)\rceil`$. First take strong votes on every anchor and every block boundary rung. Read each horizontal edge

```math
t_j=\left\lceil(a_jL+100\log_3 L)/2\right\rceil
\quad\text{times},\qquad j=V\ \text{inside the prefix},\quad j=I\ \text{outside}.
\qquad (20)
```

The letters in (20) specify first designs independently of the marks in the lower proof. This list is fixed before the matching is seen.

After receiving the label, use each disclosed pair as a unit of the visible construction. For both members use just the first $`t_V`$ horizontal votes, paying for all originals. This is possible since $`t_I\ge t_V`$. XOR of hints is exact on this unit. Treat every remaining ladder singly with $`t_I`$ votes and the independent construction. On coverage success none of them is in the prefix. Each has the correct marginal crossover and the required independent paid votes. The single-ladder error argument needs independence of the hint flip from its own paid observations. It never conditions on an individual hint being correct.

More explicitly, fit the two rows of each block by minimizing disagreement subject to its boundary parity constraint. Compare the XOR of the fitted top displacements on each unit to its combined hint. A disagreement or any gap at most $`wL`$ for changing a block displacement requests the whole unit. Otherwise request individual blocks with gap at most $`xL`$, using the thresholds of the corresponding row in [the table](charges.md). Replace all requested horizontal bits with strong fresh votes. Integrate from the estimated anchors and left rungs. Exact late parities can be ignored.

## One menu, one path cap, one report

Use all subsets of at most $`\lfloor n/L\rfloor`$ whole ladders and at most $`H=\lfloor m\sqrt\eta/(16L)\rfloor`$ individual blocks outside them. Include the empty choice for stops. No pair identities occur in this universal menu. Its logarithmic size in bits is at most

```math
n+H\log_2(\mathrm e\,nb/H)\le\lfloor m\sqrt\eta\rfloor
```

for large $L$ then $n$, by $`n=o(m\sqrt\eta)`$, $`H\le nb/2`$ and $`\log_2(\mathrm e\,m/H)\le2L`$. Abort with no second reads on overflow. For prefix fraction $`s_n`$ every path, even when extra first replies are discarded, pays at most

```math
2nN(s_nt_V+(1-s_n)t_I)+ng(b+2)+g(2N\lfloor n/L\rfloor+4rH).
\qquad (21)
```

The final two terms are $`O(m)`$ as in (11) of the block construction. Hence the upper coefficient is at most $`(s_n a_V+(1-s_n)a_I)/2+O(\log L/L)`$.

To bound error, condition on any matching with successful coverage. At fixed word the [local estimates (9)–(10)](https://github.com/amcnamara/research-complexity/blob/15b4630b3f43ce363f7a0a2f74e4962d93e08242/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-shared-flip/construction.md#the-cost-of-hidden-simultaneous-mistakes) apply before caps. Per unit the whole request probability is $`o(1/L)`$ and each block contributes $`O(L^{-8}\sqrt\eta)+O(B\eta^4)`$ to the individual request expectation. These estimates include the possible changes from faulty strong votes. Mean counts are below half their caps eventually. Group the two **undisclosed** singles of each true pair together for this variance calculation only. Different true pairs give independent contributions to the counts, each bounded for fixed slack. Thus overflow probability is at most $`\eta/32`$ for sufficiently large $n$, uniformly in that matching and word. A fixed site's uncapped estimate errs with probability $`o(\eta)\le\eta/32`$ by the same local estimates, uniformly in which role it occupies. No conditioning on successful caps is required.

Use a single [masked and cyclically shifted Hamming cover](https://github.com/amcnamara/research-complexity/blob/15b4630b3f43ce363f7a0a2f74e4962d93e08242/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-shared-flip/construction.md#the-late-report) at relative radius $`1/3-\eta/4`$ on the full estimate. Its padded index fits the one report floor for sufficiently large $n$. The additional error at every fixed site is at most the relative radius. There is no abort or role flag. The four contributions total at most $`1/3-\eta/4+3\eta/32\lt1/3`$. Taking $`\beta`$ arbitrarily small proves (15).
