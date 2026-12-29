# A sufficient approximation using a light set of complemented inputs

**PRODUCT · circuit · candidate.** Here is a more concrete constructive route through [the average comparison](laws.md) at `1fc08feefef269682029e9d81547580ee59227a2`. It permits distribution-dependent choices of *which* ports can be used negatively. It has a matching order of cost on a family of many independent hard pieces with one varying piece. The result on all remaining inputs is conditional.

## The target on every pair of laws

Use $`X=U\cap Z`$, $`Y=V\cap Z`$ and the fixed host and gates as in [the full return](return.md) at `ee958e882af4c8bdeb1493d3672acc638de13ac8`. Let $`1\ll W=O(\ell)`$. Suppose the following holds.

For every two probability laws $\mu,\nu$ on $X,Y$ and **every** probability vector $\lambda$ on the $P$ ports, there is a set $S$ and a positive AND/OR circuit $F$ on raw ports and the complements of just $S$ such that

```math
 \lambda(S)\le 1/(2W),\qquad
 \Pr_\mu[F=0]+\Pr_\nu[F=1]\le1/128,\qquad
 \text{total size}\le P^4. \qquad (14)
```

Include the $`|S|`$ physical NOTs in this auxiliary price. The laws may correlate all pieces and padding within each sign. The circuit and $S$ can depend on all three distributions. Error is allowed **only here**.

Then (9) holds for $`s=P^5`$. Consequently the exact shared min/max program at $`w=\lfloor W/2\rfloor`$ and both reviewed outputs fit $P^8$ together. The selector costs $`\ell-\log_2 W+O(1)`$ NOTs. This includes the halfway target at $`W=\Theta(\sqrt{\ell})`$ and the rival upper at $`W=\Theta(\ell)`$. The proof converts the tests back to one decision. The complemented inputs of the auxiliary circuits are never given to that decision.

## A common price obstructing all such classifiers

If (9) fails, take its laws, $`t=\delta_s`$ and $`\Delta`$. Since every positive has at least $`P/16`$ enabled ports, $`\Delta\ge-15P/16`$. Thus

```math
 1-t\gt\frac{P}{16(P+W)}\ge1/32
```

for large orders. Assign every port $i$ a nonnegative price

```math
 c_i=t+\mathbb E_\nu y_i-\mathbb E_\mu x_i,\qquad
 \sum_i c_i=\Delta+Pt\lt W(1-t). \qquad (15)
```

For **any** circuit of the form in (14), without the error or set restrictions, put $`e=\Pr_\mu[F=0]+\Pr_\nu[F=1]`$. Then

```math
 \sum_{i\in S}c_i\ge 1-t-e. \qquad (16)
```

Indeed let $`r=\sum_{i\in S}x_i`$. Each cut at $`1\le j\le|S|+1`$ of $`r+F`$ is a cheap monotone Boolean test. Return zero for $`r\lt j-1`$, one for $`r\ge j`$, and on the one intervening layer replace $`1-x_i`$ by $`[r-x_i\ge j-1]`$ for $`i\in S`$. The replacements count the other positions directly. A separate threshold table per missing input costs $`O(P^3)`$ per test even without sharing. Including the positive computation, each fits $P^5$ eventually. The difference of expectations of each cut is at most $t$. Sum these inequalities to obtain (16).

Take $\lambda$ proportional to (15), or arbitrary if their sum is zero. Under (14) the left side of (16) is at most $`(1-t)/2`$ while the right side is strictly larger. This contradiction proves the criterion. Zero total price would already contradict the ordinary signed span decision with every input complement. One can restrict (14) to weights obtained by this normalization on law pairs that would violate (9).

The same argument works for complementary reads of increasing signals $`H_1,\ldots,H_m`$ produced from the input by a common positive circuit. Count $`r=\sum H_i`$ and use the threshold on the other signals for each opposite input. If the common producer, table and positive continuation fit $s$ per cut, their prices $`c(H_i)=t+\mathbb E_\nu H_i-\mathbb E_\mu H_i`$ obey (16) in place of the raw prices. Drop constant signals first. For a pair of nonconstant increasing functions these prices are conserved under taking their AND and OR, by the sum identity at every input. An individual such signal computed on a support $S$ at the indicated budget has price at most $`\sum_{i\in S}c_i`$ by sharpening the cut count for its complement. Indeed for a nonconstant increasing $H$ on $S$, the score $`r+1-H`$ lies between one and $`|S|`$ inclusive because $H$ is zero at bottom and one at top. Its first and last cuts among the $`|S|+1`$ cuts are constant. Their gaps are zero, so the sum of the gaps is at most $`(|S|-1)t`$. Rearrangement gives $`c(H)\le\sum_{i\in S}c_i`$. This includes raw bypasses and nonlinear aggregation, with no assumed tree structure.

For a total data predicate on $n$ free permissions instead, let $a_0$ be its least positive weight divided by $n$. On the connected socket graph $`a_0=|V(G)|/n`$ is bounded below by a fixed positive constant since the alphabet and degree are fixed. In the same calculation $`1-t\gt a_0 n/(n+W)`$. Use error sum at most $`a_0/8`$ and size $n^4$. Each cut fits $`s=n^{9/2}`$ eventually. This gives the enlarged-supplier version of (10) with exponent slack at the receiving cap, if the analogous distributional premise holds.

## A sharp scale on one family of laws

Use the [common path installation](../../reports/2026-12-29-003129-core.md#what-each-permission-word-means) at `570dc500ef509dfb9874f879449eeaba8e9ff428` with $`m=\Theta(P/\ell)`$ disjoint hard pieces as in [the product laws](../../reports/2026-12-29-013129-game.md) at `50c4c316df3d81fbb0cbc62e5b0a60cdf82dd815`. Each piece has between $`c\ell`$ and $`C\ell`$ variable positions for fixed positive constants. Fix the exterior. Let any one piece vary arbitrarily and set every other piece to the word with all permissions enabled. All these inputs lie in $Z$. The answer on the varying piece is its full tuple predicate. No position identifying the piece is supplied.

**Necessity for uniform prices.** Use the three Lift2 lower premises and take the piece constant large enough that each monotone task costs more than $P^8$. On each one there exist two laws against which every positive test of size $P^4$ has advantage less than $1/4$. Otherwise the finite minimax and sampling proof of (10), applied to ordinary bit advantage $1/4$ without the weight term, gives a mixture with a uniform gap, then $`O(P)`$ copies and one count threshold separating the entire piece in $`O(P^5)`$ gates. Use the uniform mixture of these law pairs over the $m$ choices of varying piece. With $S$ fixed, every piece untouched by $S$ sees a monotone test after pinning the other pieces. Thus the total advantage is at most $`1/4+3|S|/(4m)`$. Error sum at most $1/128$ requires $`|S|=\Omega(P/\ell)`$, even with arbitrary sharing.

**Sufficiency for every price vector.** For each piece compute the clipped decision for each possible interval of length at most $`\lfloor c_0\ell\rfloor`$ for a sufficiently small fixed $`c_0\gt0`$. The [cleared-set estimate](states.md#costs-and-adverse-tests) at `2c23d94f3a833c4a7a95e687c65ae2d1b9a9d047` gives fewer than $P$ gates per interval eventually. Indeed choose $c_0$ with $`c_0\log_2(e C/c_0)\lt1/2`$ and $`c_0\lt c/2`$. In each piece independently sample a fixed number $K$ of positions uniformly with replacement. From the signed sample estimate the fraction present. Select the interval centered at the resulting rounded count, of radius $`\lfloor c_0\ell/3\rfloor`$ truncated to the possible counts. A fixed truth table on $K$ sampled bits can select among these decisions by a positive circuit on both polarities. OR with the AND of all local positions and take the conjunction over pieces.

For a fixed word, every full piece passes irrespective of the sample. The sole varying piece is answered correctly when the fraction estimate is within $`c_0/(4C)`$. Take $K$ so large that twice the Hoeffding failure probability is at most $1/512$. The expected error sum for **any** two laws on these inputs is then at most $1/512$. The expected $\lambda$-mass of the union of the samples is at most $`K/(c\ell)`$, since the pieces are disjoint. Markov's inequality for both costs gives a fixed choice with error sum at most $1/128$ and mass at most $`4K/(c\ell)`$. Its total size including complemented positions is below $P^4$ eventually. This proves (14) on such laws at $`W=\lfloor c\ell/(8K)\rfloor`$. This restricted upper construction uses the piece geometry only.

The laws here do not challenge the reviewed logarithmic-piece upper. The point is to measure the new criterion against the known hard installation inside the remaining promise. With many nonfull pieces the error estimate can accumulate even on a positive. With a single **linear** piece the same count sampler at $`O(P/W)`$ reads need not localize the weight to a logarithmic interval. A proof of (14) must handle the actual laws on all remaining words. No claim about such a uniform-law guarantee follows from the one-varying-piece experiment.
