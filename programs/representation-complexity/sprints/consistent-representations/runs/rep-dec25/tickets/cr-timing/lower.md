# Lower bounds from seven-site blocks and the full transcript

For the [pinned timing question](https://github.com/amcnamara/research-complexity/blob/f811b73867047803d167a13f3fec04392fc4fefd/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-early/converse.md), let $D$ denote a policy's worst expected duration with the balanced partition known from the start. I obtain

```math
 D=\Omega\left(\max\{d^2 n^2/T^2,\ d n^2/T\}\right)
```

throughout the assigned range $`0\lt\varepsilon\le1/4096`$. This suffices for fixed tolerance. I use a different input, a symmetric binomial score and a single information budget for the complete experiment. No posterior stopping theorem is needed.

## Different masses with equal expected counts

Fix any one allowed partition. Pair its $d$ cells into $`g=d/2`$ pairs. In each cell reserve $`b=\lfloor n/(7d)\rfloor`$ blocks of seven positions, making all remaining masses zero. This fits even the smaller cells. Put $`\lambda=2/(119db)`$. Each cell pair contains one cell of type A and one of type B. Independent fair signs $\sigma$ choose the order. Each block independently draws a uniform four-subset, even conditional on all signs. Denote these hidden assignments by $S$ and their restriction to pair $j$ by $`S_j`$. With damping $`3/2`$ throughout, use the following parameters.

| Positions | A, mass and efficiency | B, mass and efficiency | Score |
|---|---|---|---|
| Four selected | $`(9\lambda,1/2)`$ | $`(8\lambda,9/16)`$ | $3$ |
| Other three | $`(8\lambda,3/4)`$ | $`(9\lambda,2/3)`$ | $-4$ |

Block masses are $`60\lambda`$ and $`59\lambda`$, giving exact normalization. Since $`db\asymp n`$, active masses are of order $`1/n`$ and meet the cap. Use efficiency one half on zeros. The product $`\eta p`$ at a fixed position is invariant under reversal. Also the sum of efficiencies at mass $`9\lambda`$ is two in each block, and that at $`8\lambda`$ is $`9/4`$. Thus the **entire expected count curve** of a block agrees between types. This argument never replaces a count by its mean.

For $`u=t/n\le1`$, active response probabilities are in $`[cu,\min(Cu,1/2)]`$, and reversing a type changes any one by $`O(u^2)`$. Indeed the [integrated oscillator equation](../cr-late/exposure.md#physical-experiment) has kernel integral comparable to $t$, the slow decay rate is $`O(1/n)`$, and replacing the solution inside the integral by one costs $`O(u^2)`$. Matching $`\eta p`$ cancels the first term. By the exact mean match, the two changes are multiples of $3$ and $-4$ by the same factor. In one pool let $k$ count active positions and $`k_j`$ count those belonging to pair $j$. Let $`V_j`$ sum their scores, negating the second cell's scores. For reversal of sign $j$ the change in pool mean is $`O(u^2)|V_j|`$ in absolute value.

## Controlling a whole count law

Write $P$ for the count generating polynomial, and $`P_{-A}`$ for the product omitting positions in $A$. For $`h=|A|\in\{1,2\}`$ and indeterminate $z$ we need

```math
 \|(z-1)^hP_{-A}\|_P^2\le C(ku)^{-h},
 \qquad \|v\|_P^2=\sum_l v_l^2/P_l .
```

Here $k$ is positive and only active sites matter. Along straight interpolation under a sign flip there are at most eight distinct Bernoulli means. Choose the most common mean $v$ outside $A$, or any active mean if the outside is empty. Change the denominator's designated $h$ bits to mean $v$. Their outcome likelihood ratios are bounded in both directions, so this costs only a constant factor. Reveal all labels outside the resulting equal-mean group of size $`m\ge h+(k-h)/8`$ in addition to its count. Forgetting observations contracts this squared norm by Cauchy–Schwarz.

Within the group, set $`Z_i=(X_i-v)/(v(1-v))`$ for its Bernoulli bits. The signed density of the numerator before observing the count is $`\prod_{i\in A}Z_i`$, by expanding the generating function. Conditional on the count it equals the average of these products over all $h$-subsets by exchangeability. Different subsets have orthogonal products by independence and centering. Its mean square is therefore

```math
 \binom mh^{-1}[v(1-v)]^{-h}\le C(ku)^{-h}.
```

Let $`w_j=k_j/k`$ and omit empty pools. On the straight segment between neighbors with the same assignments write $`D_i=(z-1)P_{-\{i\}}`$. The derivative $`\sum_i\Delta_i D_i`$ has norm at most $`Cu^2 k_j/\sqrt{ku}`$. For cancellation, subtract one anchor $`D_l`$ from each $`D_i`$. Each difference is the second-deletion polynomial times a current probability difference, bounded in magnitude by $Cu$ for that multiplier. The remaining anchor coefficient is the mean change. The sharper norm bound is

```math
 C\left(u^2|V_j|/\sqrt{ku}+u^2w_j\right).
```

Integrate the derivative of the square-root probability vector, whose Euclidean norm is half the derivative norm above. With $`H^2=\sum_l(\sqrt{P_l}-\sqrt{P'_l})^2`$, we have both bounds

```math
 H^2\le C u^3 k_j^2/k,\qquad
 H^2\le C u^3 w_j(1+V_j^2/k_j).
```

A zero numerator count $`k_j=0`$ contributes zero. Conditional on the history, signs and assignments, the two disjoint pools are independent and their squared Hellinger costs add as an upper bound.

## Adaptive choice with a single information budget

Fix the independent tapes and a finite shot horizon, padding after stopping. Let $Y$ be the full observable record including designs. Work at fixed signs. The information in nats about **all** hidden assignments satisfies

```math
 I(S;Y)\le C\,\mathbb E[\text{duration}]/n .
```

To see this, use independence to bound it by the sum of the informations for each block conditional on all other blocks. By convexity in the reference law each is at most the mean KL to an independently replaced block. For a pool, one changed assignment position has mean change $`O(u)`$. Its count chi-square cost is $`O(u/k)`$ by the first-deletion estimate. Telescope at most seven such changes for a block. All intermediate count laws have bounded likelihood ratios with respect to the final law by pointwise comparison on those bits. Cauchy–Schwarz in the common denominator costs only a constant, and KL is at most chi-square. At most $k$ blocks touch this pool. Sum the chain rules on the same original histories to obtain the asserted rate for both counts. The hidden assignments are not included in $Y$.

For the comparison at pair $j$, charge an occurrence of a pool by $`c=t w_j`$. Keep both occurrences of a shot up to, but excluding, the first shot whose addition would exceed a quota $R$ for this pair. Ignore later charges. This is predictable because the locations of active sites are fixed and independent of assignments. For a fixed complete record, all kept occurrences are fixed. Under a **fresh** draw of $`S_j`$ from its prior, each such score $`V_j`$ sums independent centered block contributions. A block with $l$ chosen positions has range at most $7l$, with $`l^2\le7l`$. Hoeffding and tail integration give, for an absolute $K$ large enough,

```math
 \mathbb E_{\rm prior}\exp\left(V_j^2/(K k_j)\right)\le 3 .
```

At that same record $y$ let $`p_y`$ be the actual posterior of $`S_j`$ and $\pi$ its prior. For each occurrence with $`f=V_j^2/(K k_j)`$, the log tangent gives $`\mathbb E_{p_y} f\le\ln 3+\mathrm{KL}(p_y\Vert\pi)`$. Multiply by the corresponding charge, add one occurrence with score zero to use any spare quota, and average over the **original complete** transcript. [Selection.transcript](Selection.lean) verifies precisely this finite step. Summing over pairs gives

```math
 \mathbb E\sum_j\sum_{\rm kept} c(1+V_j^2/k_j)
 \le C R\left(g+\sum_j I(S_j;Y)\right)
 \le C R\left(g+I(S;Y)\right).
```

The last step follows from independent priors and conditional entropy subadditivity. No assumption that high-score selections are unlikely under the posterior enters this argument.

## Two duration constraints

For testing a sign reversal, compare joint records including $S$ as well as the tapes. This enlargement is only for the distance calculation. The policy still sees neither signs nor assignments. At a node with endpoint masses $p,q$, the loss of affinity on continuing one step is $`\sqrt{pq}`$ times the local affinity loss. Hence squared Hellinger distance telescopes, with weights bounded by $`(p+q)/2`$. At the first over-quota nodes the entire remaining squared distance costs at most $`p+q`$ per node, by dropping their remaining overlap. These first nodes are disjoint within each comparison.

Average over all signs and all $g$ choices of the reversed sign. Relabel the second endpoint by reversal so that both endpoint bounds have the same average. Integrate over tapes. On every path the untruncated charges sum over all pairs to at most twice the duration. Therefore the mean over-quota cost is at most $`4D/(gR)`$. For the other nodes use $`u^3\le tT^2/n^3`$ and the full-record bound just proved. Writing $\overline H^2$ for mean squared distance, this gives

```math
 \overline H^2\le\frac{4D}{gR}
 +C\frac{T^2 R}{n^3}\left(1+\frac{D}{gn}\right).
```

Choose $`R=\rho n^2/T`$. If $`D\le cgn^2/T`$, the right side is at most $`4c/\rho+C\rho(T/n+c)`$. First take $\rho$ small and then $c$ small to make it at most $`1/64`$. Separately, without any truncation, the first local bound and $`\sum_j k_j^2/k\le14b`$ give

```math
 \overline H^2\le C DT^2/(d^2n^2).
```

This too is at most $`1/64`$ if $`D\le c' d^2n^2/T^2`$. These inequalities are uniform in the horizon. For finite expected duration the probability of unfinished work tends to zero, so the same testing bounds apply at termination.

Either small-duration assumption implies mean neighbor TV at most $`1/8`$ since $`\mathrm{TV}\le H`$. After forgetting assignments and averaging the remaining signs, binary testing gives expected sign error fraction at least $`7/16`$. But two candidate lists of union masses differ in sup norm by the Hamming fraction of sign flips divided by 119. Each flipped pair contributes $`2/(119d)`$ on its positive cell, and all those cells may be included together. Choose a nearest list to the actual joint answers. On success it misdecodes fraction at most $`238\varepsilon`$. Its expected fraction is at most $`1/3+238/4096\lt7/16`$, a contradiction. This proves both constraints, with no consistency assumption on the decoder's answers.

## Check against the pinned converse

The [pinned nine-site proof](https://github.com/amcnamara/research-complexity/blob/f811b73867047803d167a13f3fec04392fc4fefd/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-early/converse.md#how-much-can-adaptive-selection-gain) uses scores $`4,-5`$ and block totals $`100,98`$. Both efficiency sums at fixed mass agree and the products are preserved positionwise. Its nonzero fillers can be revealed separately for an upper bound on distinguishability. Its sum of two-deletion scores is valid by splitting the independent pool in halves and conditioning on their total. For the posterior quota step the conditioning filtration excludes the assignments. The posterior is a martingale under the fixed-sign mixture and its divergence to the prior a submartingale. Predictable charges and the pathwise quota justify passing to the terminal posterior. This agrees with the direct complete-record test above. Restoring the stopped comparison by two excess probabilities costs at most the stated average. I find no failure in these steps for the assigned range.
