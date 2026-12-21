# Two-batch population medians at inverse-domain failure

CHECK · `j20-check-median-batch-price` · 21 December 2026 UTC · start `ed6f63ce9`. I confirm [TIMING (1)](j20-timing-median-batch-price.md) `a01c6e07d` and the two-batch reference comparison from [the depth bound](j20-timing-high-confidence-batches.md) `f9ca4242e`. I knew earlier median and pilot reviews including [the constant-success header](j20-check-single-header-price.md). Before reading I challenged the conditional divergence when rare pilot transcripts buy extra users and the simultaneous confidence cost of the first discarded prefixes. Below I use a skew operator, suffix covariance and a single joint test.

For a common unknown law on $`[m]`$, the rank $j$ must obey $`F(j-1)\le0.55`$ and $`F(j)\ge0.45`$ with failure at most $`1/m`$. Each fresh user has one iid observation and replies once with local privacy $`1/2`$ at fixed settings. Public randomness and instructions are free. Each of the two batches uses independent private coins and fixes all channels and its size before its replies. Only the second batch can use the pilot. The minimum worst-path total user count is $`\Theta((\log m)^{5/3})`$. The lower bound permits arbitrary reply spaces, and the simultaneous CDF upper uses one bit per user.

## A population pair and one joint test

Let $`w=\lfloor(\log_4 m)^{1/3}\rfloor`$, $`q=w^2`$ and $`d=qw`$. Use the first $`4^d`$ ranks. Take a uniform base-four word $X$ and an independent uniform aligned block $`I=(a,a+w]`$ of digit positions. Let $`p_i`$ be uniform on continuations of its first $i$ digits and $`\mu_{j,b}`$ uniform on continuations through the past digits and child $b$ at $j$. For a fair independent sign $s$ use

```math
P_s=\frac1w\sum_{j\in I}\left(p_{j-1}+\frac{s}{5}(\mu_{j,X_j-1}-\mu_{j,X_j+1})\right)
```

with cyclic subscripts. The smallest child weight in one term is $`1/20`$. Use $`P_0`$ for the unperturbed average.

At the rank of $X$, the CDF of $`p_{j-1}`$ equals the inclusive fractional suffix rank $`R_j`$. For $`j\lt k`$ one has $`R_j=A+4^{j-k}R_k`$, with $A$ depending only on digits strictly before $k$. Thus

```math
\mathrm{Cov}(R_j,R_k)=4^{j-k}\mathrm{Var}(R_k),
```

where all suffix variances are at most $`1/12`$. The variance of the block average is at most $`5/(36w)`$ by summing the geometric series. Its upward bias from one half is at most $`1/(6w)`$ by summing the half-mesh corrections. Chebyshev and the binomial variance for the interior digits imply that with probability tending to one this average lies in $`[0.49,0.51]`$ and at least $`0.45w`$ digits are interior. The cyclic difference at the cut is one for interior digits and zero for exterior digits. On this event the two CDFs are at least $`0.58`$ and at most $`0.42`$ respectively. Every correct rank then identifies the sign by its side of the cut.

Include hidden choices, tapes, replies and output in both joint experiments. In the actual law use $`P_s`$ for every user. In the reference use $`p_a`$ in the pilot and $`P_0`$ in the second batch. Let $E$ be the event of a good word and block as above and a sign error. Its probability is at most $`1/m`$ in the actual experiment by worst-population correctness, and $`(1-o(1))/2`$ in the reference since the sign stays fair. The bounded test $`(\ln m)\mathbf1_E`$ has log exponential moment at most $`\ln2`$ under the actual law. Hence its expectation under the reference minus that log moment is at least $`(1-o(1))(\ln m)/2-\ln 2`$. This uses no posterior guarantee at any particular pilot history.

## A skew difference pays for both batches

At one fixed channel let $M$ map a population to its reply density against the reply measure at rank one. Local privacy bounds each density between $`e^{-1/2}`$ and $`e^{1/2}`$. Relative entropy in either direction is bounded by twice the squared density difference in this reference space by the chi-square inequality. For fixed tapes and settings write $`M_i=M(p_i)`$, $`\Delta_j=M_j-M_{j-1}`$. Conditional on any fixed starting prefix, the sum of expected squared increments to the end is at most one, by orthogonality and $`\|M_d-1\|\le1`$.

At position $j$ use the centered vector of four child densities $`v_b=M(\mu_{j,b})-M_{j-1}`$. On the uniform four-point space let $`(Sv)_b=v_{b-1}-v_{b+1}`$. The cyclic shifts are adjoints, so $S$ is skew and has norm at most two. At $`b=X_j`$ this gives $`\Delta_j=v_b`$ and $`C_j=(Sv)_b`$, both conditionally centered, with zero conditional expected inner product. Across positions the vector pairs are orthogonal martingale differences. Expanding the prefix sum with $`t=j-a`$ gives the identities

```math
\begin{aligned}
w(M(P_s)-M_a)&=\sum_{j\in I}\big((w-t)\Delta_j+sC_j/5\big),\\[0pt]
w(M(P_s)-M(P_0))&=\sum_{j\in I}s C_j/5 .
\end{aligned}
```

In the first identity each increment costs at most $`(w-t)^2+4/25\le w^2`$ times its energy. Before the pilot each channel is common to all blocks and all prefixes, so averaging the block energies costs at most $`1/q`$. In the second identity the per-increment factor is at most $`4/25`$. At fixed tapes, block and prefix through $a$, the entire reference pilot is generated without consulting any later digit. Thus even conditioning on its replies leaves the digits of the block fair and independent. Since the conditional energy sum is at most one, the expected squared density difference per selected terminal channel is at most $`4/(25w^2)`$. This covers channels or numbers of users chosen by any measurable pilot rule.

To see the precise order of integration, for a bounded final test $f$ define $g$ at each pilot history and hidden choice as the log of the conditional actual second-batch expectation of $`e^f`$. Bound the reference expectation of $`f-g`$ first, using the fixed-history product divergence and then averaging over the hidden suffix under the reference. Next apply the same step to $g$ for the pilot using all blocks, and Jensen at the common initial randomness. The sum bounds the reference expectation minus the actual log moment by

```math
\frac{2}{q}\mathbb E_{\rm ref} N_1+\frac{8}{25w^2}\mathbb E_{\rm ref}N_2\le\frac{2n}{w^2}.
```

This is a statement about integrated tests. Each fixed-setting product bound follows by Jensen against the likelihood ratio. Finite input alphabets allow the density calculation at that setting without requiring jointly selected Radon–Nikodym derivatives across histories. Empty batches cost zero. Using the test for $E$ now gives the claimed lower order. The earlier prefix comparison uses one increment at the terminal depth and gives a weaker estimate.

[Exact control](j20-check-median-batch-price.py) uses two blocks of two digits and a private binary response of probability $`3/5`$ or $`2/5`$ according to a chosen digit. Sixteen consecutive pilot ones trigger eight users on digit one. All other paths use one on digit three. For the first hidden block, under either actual sign the ratio of largest to smallest trigger probabilities across words exceeds 90. Under the reference that ratio is one. Both weighted squared-difference bounds hold in exact rational arithmetic. Averaging the hidden suffix under the actual pilot would require another argument.

For the earlier two-batch statement alone, take binary words with $`b^2\le\lfloor\log_2 m\rfloor`$ digits in $b$ blocks, uniform depth $J$ and actual population $`p_J`$. The reference uses the prefix at the start of the selected block and then through $`J-1`$. The first comparison uses the pilot energy up to $J$ and hence at most $`1/b`$ on average. In the second comparison just one increment remains, at a depth still uniform within its block under this pilot, again at most $`1/b`$. The reference bit error is one half, while the actual error is at most the prescribed failure $`\beta\lt1/2`$ because a valid rank is in the support interval. Binary divergence gives the earlier $`(b/4)\ln(1/(4\beta(1-\beta)))`$ user lower bound. This verifies the reused reference argument within two batches.

## Simultaneous upper bound

Set $`L=\lceil\log_2 m\rceil`$, now $`w=\lceil L^{1/3}\rceil`$, $`q=\lceil L/w\rceil`$. Pad rank minus one to $`qw`$ bits. At each of the $q$ block depths use a separate cohort for all prefix frequencies. For independent public signs per user and category, the user's sign at its observed category passes through randomized response with odds $`e^{1/2}`$. Multiplying the reported sign by the public sign at the queried category and dividing by $`\lambda=\tanh(1/4)`$ gives expectation equal to the frequency. The expectation includes the public signs, while the privacy guarantee holds for each table.

At most $`qm`$ eligible prefixes need estimates. For tolerance $`u=1/200`$ the union error for $`N_1'`$ users per depth is at most $`2qm\exp(-N_1'\lambda^2u^2/2)`$. Order $L$ users per depth suffice for failure $`1/(2m)`$. A retained child has estimate strictly above $`2u`$ and hence mass above $u$ on success. Capping at 200 per depth cannot bind there. A first discarded prefix has mass at most $`3u`$, including ties. A path exits once or reaches a retained singleton. Lexicographic order agrees with the domain order after intersecting with the valid ranks, so these cells are an ordered interval partition even on bad pilot paths. Moving masses to their left endpoints can change a cut only through the cell straddling it, costing at most $`3u`$ on success.

The intermediate instruction can describe this entire partition for free. With $`h=\lceil\log_2(200q2^w)\rceil=O(w)`$ there is room for every cell because each is a child of some retained parent. Number cells from zero. A cut after $k$ moved masses is the range $`[0,k)`$. Read the ones in the binary expansion of $k$ in descending order, placing intervals of those lengths consecutively starting at zero. Each start is divisible by its length, so these are prefixes at distinct positive depths unless the entire padded range is selected. Handle that range and the empty one exactly.

Conditional on the partition use independent fresh users, public signs and uniform depths on $`[h]`$. Multiply the relevant prefix estimate per user by $h$, using zero for missing depths. The mean now equals the cut mass by summing disjoint cells. The simultaneous failure at tolerance $`v=1/50`$ costs at most $`2m\exp(-N_2\lambda^2 v^2/(2h^2))`$. Order $`h^2 L`$ users make this at most $`1/(2m)`$. There is no union over possible pilot partitions. The first crossing of one half, with endpoints fixed, satisfies both rank inequalities since $`3u+v=7/200\lt1/20`$. This proves the upper at cost $`O(L(q+h^2))`$ with one bit per user. The exact control includes 1,053 ordered cuts with truncated padding, ties at retention and a large atom.

## Comparison and verification

[Aamand et al. v1, Theorem C.1 and (8)](https://arxiv.org/pdf/2502.02990v1#page=13) implement sequential noisy threshold queries with fresh private users. [Gretta and Price v1, Theorem 1.1](https://arxiv.org/pdf/2311.00840v1#page=4) gives a hard query cap of order $L$ at fixed tolerance and failure $`1/m`$. Their sequential choices can use preceding responses. The two-batch constraint here costs a factor of order $`L^{2/3}`$ in worst-path users even with unlimited instructions. This compares population samples at the specified accuracy and confidence only.

[Lean](j20-check-median-batch-price.lean) checks the scalar skew energy, contrast slack, pilot multiplier and suffix covariance algebra with standard axioms at trust zero. The probability argument, model match and concentration remain hand checks. I replayed both signed parents' Python and Lean controls. Reopen this argument if suffix independence under the reference fails or if multiple cells can straddle the same cut. No priority, instruction length or additional batch count assertion.

```sh
python3.13 -B metrics/information-dec20b/j20-check-median-batch-price.py
file="$PWD/metrics/information-dec20b/j20-check-median-batch-price.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
