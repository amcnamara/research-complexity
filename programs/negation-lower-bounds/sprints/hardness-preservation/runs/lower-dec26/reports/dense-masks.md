# A limit on repeated additions with changing backgrounds

**Candidate for [family](../../../../../OBLIGATIONS.md).** Consider the [hour-two seed comparison](ballot-links.md). Even if the backgrounds may be replaced at every step, the number of direct additions of density $p$ is $`O(1/p)`$ when consecutive steps admit couplings with small total loss of ones. This removes the assumption in [the direct drift calculation](https://github.com/amcnamara/research-complexity/blob/d780ea26554ac68537ce405ca4f6ac5433af9634/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-ranks/sparse.md#host-and-the-extension-to-arbitrary-tests) that a constant fraction of the positions remains free in expectation. It requires a stronger condition on transitions than just small gaps against cheap positive tests. In particular the result does not bound arbitrary alternating laws or rank widths.

## Dense sets after arbitrary deletions

Use the same field image predicate $h$ on $m$ bits. The $`k=\Theta(\sqrt m)`$ evaluations of a uniformly chosen polynomial of degree below $`c=\Theta(k/\log m)`$ at distinct positions are uniform and $c$-wise independent by interpolation. The predicate accepts any set containing such an image with at least $`k/2`$ distinct values. We need only these properties of the images. Logs are binary.

There are fixed $`r_0\lt1`$ and $`\epsilon\gt0`$ such that a product subset $R$ of density $`r\ge r_0`$ satisfies

```math
\Pr_R\left[\text{every }B\text{ of size at most }\epsilon m/\log m
\text{ has } h(R\setminus B)=1\right]\ge 1-2^{-\Omega(k)}. \qquad (1)
```

The deletions may depend on the entire draw. A union bound over their locations would be too expensive. Instead we control the distribution of small lists of evaluations inside the random set.

### A conditional counting estimate

Write $`Z_a=\mathbf 1[a\in R]`$ and $`s=|R|/m`$. Fix any $`l\le c/4`$ evaluation positions and arbitrary prescribed values there. The remaining list $X$ has length $`u=k-l`$ and is at least $`(c-l)`$-wise independent, even if the prescribed values repeat. For some $`a_0\gt0`$, uniformly in these choices and $r$,

```math
\mathbb E_R\left(\mathbb E_X\prod_{i=1}^u Z_{X_i}-s^u\right)^2\le 2^{-a_0 k}. \qquad (2)
```

For the proof compare $X$ to $u$ independent uniform letters. Expand each factor as $`r+(Z_{X_i}-r)`$ in position order, **stopping each term at its $D$-th centered factor**, where $`D=\lfloor c/4\rfloor`$. Terms with fewer than $D$ such factors average identically for both lists, for every fixed $R$. The remaining terms, one for each $D$-set $S$ of positions with $`j=\max S`$, are

```math
r^{j-D}\prod_{i\in S}(Z_{X_i}-r)\prod_{i\gt j} Z_{X_i}.
```

For either list law, square the mean of this remainder using two independent lists. In each pair of terms the expectation over $R$ is zero if any of the $D$ marked positions in the first list has a letter occurring only once among all $2u$ positions. That centered factor would have independent mean zero. Otherwise there are at least $`b=\lfloor D/3\rfloor`$ disjoint pairs of equal letters. Indeed a letter of multiplicity $`t\ge2`$ gives $`\lfloor t/2\rfloor\ge t/3`$ pairs. The probability of so many pairs is at most

```math
\frac{(2k)^{2b}}{b!\,m^b}=2^{-\Omega(k)}.
```

For any proposed matching of positions at most $`2b\le c-l`$ letters per list are involved, giving probability $`m^{-b}`$. Also $`k^2/m=O(1)`$ and $`b\log b=\Theta(k)`$. Each summand is bounded by one in absolute value. Even after summing over $`\binom{u}{D}^2=2^{o(k)}`$ pairs of terms, both second moments are exponentially small. The independent list averages to $`s^u`$ for fixed $R$. This proves (2). The same pair count on one unconditioned list bounds the probability of fewer than $`k/2`$ distinct values by $`2^{-\Omega(k)}`$.

### Simultaneous avoidance of every small deletion set

Choose $`a\gt0`$ sufficiently small, then $`\lambda\gt0`$ sufficiently small. Let $J$ be the largest odd integer at most $`\lambda c`$. Except with probability $`2^{-\Omega(k)}`$ over $R$, the absolute discrepancy inside (2) is at most $`2^{-ak}`$ for **all** prescribed lists of length at most $J$. This follows by Markov's inequality since

```math
\sum_{i=0}^J\binom{k}{i}m^i\le 2^{O(\lambda k)+o(k)}.
```

Take $a$ small enough that invalid images also have mass at most $`2^{-ak}`$. Choose fixed $`1\gt r_0\gt s_0\gt2^{-a/2}`$. With exponentially high probability $`s\ge s_0`$ by the binomial tail bound. Fix a draw satisfying both conditions, any allowed $B$, and put $`z=|B\cap R|/m`$. For the original list require all entries in $R$ and exclude entries in $B$. In the inclusion-exclusion sum through order $J$, an intersection on $i$ specified slots has probability

```math
z^i(s^{k-i}\pm 2^{-ak}).
```

Indeed sum (2)'s simultaneous estimate over the possible prescribed values in $`B\cap R`$, each with probability $`m^{-i}`$. The odd truncation is a lower bound. Comparing with independent letters and using the next even truncation gives probability at least

```math
(s-z)^k - s^k\binom{k}{J+1}(z/s)^{J+1} - 2^{-ak}(1+z)^k .
```

Take $`\epsilon`$ small enough that $`kz/s\le (J+1)/(16\mathrm e)`$ throughout. The middle term is at most $`s^k16^{-(J+1)}`$, whereas the leading term is at least $`s^k\exp(-2kz/s)`$. The last error is $`2^{-ak+o(k)}`$. Since $`s\ge s_0`$ and $`z=o(1)`$, the lower bound exceeds the entire invalid mass. A valid image survives. The same good draw works for every $B$, proving (1).

## Consequence for consecutive comparisons

At step $i$ draw an arbitrary background $`X_i`$ and insert at most $k$ positions $`Y_i`$ for the yes law $`P_i=X_i\cup Y_i`$. For the other side use $`W_i=X_i\cup U_i`$ with a fresh product mask $`U_i`$ of density at least $p$, independent of the background. Allow a modified law $`N_i`$ coupled to $`W_i`$. Suppose there are also couplings from $`N_i`$ to $`P_{i+1}`$. On $`T=\lceil C/p\rceil`$ steps suppose

```math
Tk + \sum_{i=1}^T\mathbb E|W_i\setminus N_i|
 +\sum_{i=1}^{T-1}\mathbb E|N_i\setminus P_{i+1}|=o(m/\log m). \qquad (3)
```

Here $C$ is a fixed constant large enough that $`1-e^{-C}\ge r_0`$. Then $`N_T`$ accepts with probability $`1-o(1)`$. In particular it cannot be a no law.

To see this, glue the finite couplings successively. Given $`P_i`$ draw a corresponding background and insertion from their conditional law, then generate the new mask independently of the past. Use the specified conditional transitions from $`W_i`$ to $`N_i`$ and to the next yes word. This realizes the marginals with independent masks even though the backgrounds can depend on earlier draws. The accumulated union of masks loses at most the charged positions in (3) on its way to $`N_T`$. Indeed passing from $`P_i`$ to $`X_i`$ drops at most $k$ positions. By Markov's inequality the total loss is at most $`\epsilon m/\log m`$ with probability tending to one. The mask union dominates a product set of density $`1-(1-p)^T`$. Apply (1) and monotonicity.

For the [sparse step](https://github.com/amcnamara/research-complexity/blob/d780ea26554ac68537ce405ca4f6ac5433af9634/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-scalar/rise.md), $`L=\log n`$, $`\ell=\log L`$, $`m=\Theta(L^2\ell^3)`$ and $`p=\Theta_A(\ell^{-3/2})`$ at the fixed polynomial price. Thus $`Tk=O_A(L\ell^3)=o(m/\log m)`$. Conditioning away probability at most $`n^{-3}`$ per step costs at most $`mn^{-3}`$ in expected deletions per step. Upward couplings on bridges cost zero. Hence these transitions give at most $`O_A(\ell^{3/2})`$ additions, matching the order attained in [the hour-two argument](ballot-links.md). A general directed gap does not provide (3). Nor is arbitrary common positive preprocessing a union with a fresh mask.

**Checks.** The centered expansion here is over the random subset's coordinates. [HOST's centered calculation](https://github.com/amcnamara/research-complexity/blob/d780ea26554ac68537ce405ca4f6ac5433af9634/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-scalar/density.md#proof-of-the-estimate-for-short-terms) instead uses the evaluation slots for a different comparison. [Finite tests](dense_masks.py) cover 11,664 stopped expansions, 272 conditional averages, 10,368 truncation inequalities, 9,828 collision patterns and all 64 one-coordinate transition cases. Run `python3 -B programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/dense_masks.py`. The asymptotic bounds and coupling argument are hand proofs. No independent review or priority claim.
