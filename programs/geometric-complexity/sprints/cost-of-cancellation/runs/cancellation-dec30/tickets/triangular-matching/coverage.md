# Weighted projected columns give a sharper test

**Candidate for the same scalar graph and one moving facet.** Keep $`N,B,D,t,b,k,m,T,A`$ from [the restriction experiment](restriction.md) with $`\log(B+2)\le c\sqrt N`$ and $N$ sufficiently large. Increase the constant in $m$ as needed and change the noise radius in [(28)](finite.md#the-price-distribution) to $`R=4DA\,t^T`$. Define

```math
L=T\log t=\Theta\left(\frac{N\log\log(2BN)}{\log(2BN)}\right).
```

The price coordinates still have $O(N)$ bits since $`T\log t=O(N)`$. For a single graph of at most $B$ binary maxima attaining absolute error at most one on this finite support, every fixed list [(27)](finite.md) can occur under **some** compatible mask on a set of probability at most $`\exp(-\Omega(L))`$. Thus every tie policy has at least $`\exp(\Omega(L))`$ different lists. Except on a set of probability $`\exp(-\Omega(L))`$, every compatible mask has

```math
\Omega\left(\frac{L}{\log(B+2)}\right)
\quad\text{distinct physical comparisons with an interaction in (27)}. \qquad (38)
```

This improves (30) and (31). The corresponding open-cell bound also improves. The new estimate uses the same family of matched pairs to compare three different crossing counts. The probability of one of these row events may be very small.

## Quantitative column coverage

Use $`n\in[N/2,N]`$ even free labels. On $`E\times\mathcal C`$ assume the same nonnegative rank at most $2B$ and additive tolerance $`\tau`$ as in [the column lemma](restriction.md#column-coverage-lemma). Let $`\mathcal A\subseteq\mathcal C`$ be **any** nonempty subfamily of density $`\exp(-h n)`$ among all free perfect matchings. Put $`p_j=\mathbb E_{\mathcal A}q_j(M)`$, with uniform columns and uniform $t$-sets given exactly $j$ crossings. For an absolute constant $K$,

```math
p_1\le K(h+1/t). \qquad (39)
```

First expose $`(t-k)/2`$ whole pairs from a uniform ordered member of $`\mathcal A`$. Use the next $k$ pairs to finish the $t$-set. For $`j=1,3,k`$ take the first $`(k-j)/2`$ whole pairs of those $k$, followed by one fair independent endpoint of each of the next $j$ pairs. Ignore any leftover pairs. These laws have the specified crossing counts and are uniform given the matching by symmetry. Under a reference law with the **same first pairs** and the last $k$ replaced by uniform disjoint pairs on the remaining labels, the added labels form a uniform $k$-subset for every $j$. Write $r$ for the common reference probability of $E$.

The chain rule and [the early exposure bound (16)](simultaneous.md#sampling-a-few-edges-of-a-conditioned-perfect-matching) give relative entropy at most $`d=128kh`$ for this replacement, measured from the true law to the reference. Put $`a=\log 2`$. For the event $E$ use a multiplier $f$ equal to two or one half on the event and one elsewhere. The bound $`\mathbb E_{\rm true}\log f-\mathbb E_{\rm ref}(f-1)\le d`$ follows termwise from $`x\log x\ge x-1`$ applied to the likelihood ratio divided by $f$. This gives

```math
r/2-d\le a p_j\le r+d. \qquad (40)
```

The common reference matters. An additive square-root bound on each probability separately loses information for rare rows.

## Applying the rectangle lemma with bounded column weights

As in [the projection step](restriction.md#project-the-columns-before-applying-the-rectangle-lemma), keep the first $b/2$ pairs on the labels $W$ with their matching $J$. Use the uniform reference $\mu$ on such pairs $(W,J)$ and write $x$ for the likelihood ratio of the resulting law under $`\mathcal A`$. Then $`\mathbb E_\mu x\log x\le64hb`$ by (16) and the chain rule. Write $`Q_j(W,J)`$ for the fraction of $j$-crossing rows *inside* $W$ belonging to $E$. By the same invariance under permuting pairs and their endpoints,

```math
p_j=\mathbb E_\mu x Q_j.
```

Let $`H=2^{\delta_0 m/2}`$ with $`\delta_0`$ from [Rothvoß, v4, Lemma 7](https://arxiv.org/pdf/1311.2369v4#page=8), and set $`y=\min(x,H)`$. Since $`0\le Q_3\le1`$,

```math
p_3-\mathbb E_\mu y Q_3\le\frac{64hb+1}{\log H}.
```

Indeed $`(x-y)Q_3\log H\le x\log x+1`$ pointwise, splitting at $H$. A large density in some projections poses no problem.

For each $W$, keep the columns with $`y\gt0`$. Each $J$ has an extension in $`\mathcal A`$. Use one such extension per column for **all** rows in $E$ contained in $W$. Exterior completions may differ across columns. On this submatrix keep the level rectangles from [the leakage estimate](interaction.md#the-rectangle-estimate-tolerates-small-leakage), using the two-sided error as in (33). Only after removing the small products, weight each column by $y$. Intersect a retained rectangle with each positive level set of that column weight and integrate the levels from zero to $H$. Every rectangle still avoids one crossing, and the total coefficient mass is at most $2BNH$. Therefore [(14)](simultaneous.md#the-rank-test-for-a-dense-row-set), averaged over $W$, gives

```math
\frac{31}{32}\mathbb E_\mu y Q_3
\le \frac{400}{k^2}\left(\frac{k-1}{2}+\tau\right)\mathbb E_\mu y Q_k+2BN\,2^{-\delta_0 m/2}.
```

Here the row and column restrictions remain inside the term with $k$ crossings. Dropping the row restriction would lose the comparison. Thus

```math
\frac{31}{32}p_3\le\frac14 p_k+e,\qquad
e=\frac{64hb+1}{\log H}+2BN\,2^{-\delta_0m/2}=O(h+1/t).
```

The final estimate uses $`b,m=\Theta(t)`$ and a sufficiently large fixed multiplier in $`m\asymp\log(2BN)`$. Combining with (40) gives $`a p_1\le7d+5ae`$, proving (39).

## The probability of a complete path

For $`p=3K\log(t)/t`$, the columns of $`\mathcal C`$ with $`q_1(M)\gt p`$ have full density at most $`\exp(-n\log(t)/t)`$. Otherwise (39) applied just to those columns contradicts their average. Use these columns as the exceptional event in [the previous conditioning argument](restriction.md#the-full-price-experiment).

For a marked set with no large interaction between any two prices, the noise discard fraction is now at most $`t^{-T}`$. Each next-row viability probability conditional on the final matching is at most $p$ outside the exceptional prefixes. Adding the exceptions with their probabilities conditional on the past alone gives

```math
\Pr(X)\le t^{-T}+T\exp(-N\log(t)/(2t))+p^T=\exp(-\Omega(L)).
```

This proves the fixed-list estimate. Cover lists on at most $s$ physical comparisons by at most $`(3B+1)^s`$ choices as in [the finite argument](finite.md#from-marked-sets-to-simultaneous-negative-comparisons), proving (38).

For the exact open-cell result discount each unquiet step by $p$ in [the persistence argument](simultaneous.md#a-chain-that-records-distinct-comparisons). The probability of failure for at most $s$ indexed comparisons is at most

```math
(B+1)^s\left(T\exp(-N\log(t)/(2t))+p^{-s}(2p)^T\right).
```

The conditional multiplier is at most $`p+(1-p)p`$. We have $`B\ge D-N`$ by the raw span bound for an exact graph, so $`\log(1/p)=O(\log(B+2))`$. For $`s=\lfloor c_1 L/\log(B+2)\rfloor`$ with sufficiently small $`c_1\gt0`$, failure is at most $`\exp(-\Omega(L))`$. Thus all but this fraction of vertices have an open cell with that many interactions [(25)](interaction.md) on **every** legal witness, hence at least that many simultaneous contractions on every synchronized mask. The open-cell prices need not be drawn from the finite distribution.

At a fixed polynomial budget this gives $`\Omega(N\log\log N/\log^2 N)`$ comparisons. Within the good subdivision of [(35)](restriction.md#open-cells-and-individual-ancestry) the same proof gives $`\Omega(\sqrt N\log\log N/\log^3 N)`$ contracting indices on a common cell for each of all but a vanishing fraction of the original vertices. Each has at least $`D-O(D/\log N)`$ distinct proper ancestors. The ancestor sets may overlap.

[Coverage.lean](Coverage.lean) proves the finite multiplier inequality, the cap loss and the last linear comparison from their numerical hypotheses. The three printed theorems use `propext`, `Classical.choice` and `Quot.sound`. Use [the Lean command](ancestors.md#limits) with `Coverage.lean`. The sampling laws, entropy budgets, extension of projected columns, rectangle argument, graph application and asymptotics here are hand proofs subject to the indicated external lemma.
