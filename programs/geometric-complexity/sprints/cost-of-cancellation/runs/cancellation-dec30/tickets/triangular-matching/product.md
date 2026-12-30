# Nearly cubic ancestor incidence against one opposing price

**Candidate for unrestricted sharing.** Use an arbitrary exact homogeneous matching graph on even $N$ labels with $`G\le N^a`$ physical comparisons, for fixed $a$. Write $`D=\binom N2`$. A comparison is counted here only if the gradients of its preactivation across open pieces span at least $`D-O_a(D/\log N)`$ dimensions in the original edge space. Consequently **each counted comparison** has at least $`D-O_a(D/\log N)`$ distinct proper ancestors.

For all but a vanishing fraction of matching vertices $M$, there exists an open comparison cell uniquely exposing $M$ with the following properties. On every compatible fractional mask there are at least

```math
\Omega_a\left(\frac{N\log\log N}{\log^5 N}\right)
\quad\text{counted comparisons with negative backward coefficient}. \qquad (46)
```

Moreover there exists a **single** opposing price, possibly depending on that mask, meeting at least

```math
\Omega_a\left(\frac{N\log\log N}{\log^6 N}\right)
\quad\text{such comparisons at a strictly opposing factor}. \qquad (47)
```

The exact meaning is $`y_{i,\sigma}\lt0`$ at the source and $`f_{i,\sigma}\gt0`$ at the opponent for some endpoint of that same physical comparison. The opponent may be chosen in another open comparison cell from one fixed finite list for the selected face. Thus even on one ordered pair of prices the count of distinct pairs of a contracting comparison and its proper ancestor is $`\Omega_a(N^3\log\log N/\log^6 N)`$. As in [the example at twice minimum cost](charge.md#a-strict-common-opposing-price-at-twice-minimum-cost), the same ancestor may recur many times. We charge it **once** in $G$.

The proof uses a product of matching faces, with just one random row and one random column in each block. It improves the single-invocation conclusion of [the earlier single subdivision](restriction.md#open-cells-and-individual-ancestry). It needs neither uniform compilation premise.

## One block under the tight row law

Use $`k=1001`$, an odd $`m=\Theta(\log(2GN))`$ with a sufficiently large multiplier, $`b=3m(k-3)+2k`$ and $`t=(m+1)(k-3)/2+3`$. Use precisely $b$ labels and the laws $`\mu_j`$ in [the rectangle inequality (14)](simultaneous.md#the-rank-test-for-a-dense-row-set). If the slack on $`E\times\mathcal C`$ has a nonnegative approximation of nonnegative rank at most $2G$ with entry errors at most $`\tau=1/(1024G\log(2GN))`$, then

```math
\mu_1(E\times\mathcal C)\le C/b. \qquad (48)
```

Here a small block is used directly. No projection or exterior completion is needed in (48). For nonempty $`\mathcal C`$ let $\rho$ be its density. Write $`p_j=\mu_j(E\times\mathcal C)/\rho`$. Apply [the last-pair comparison (40)](coverage.md#quantitative-column-coverage) with $`d=128k\log(1/\rho)/b`$. The exposure indices now go up to $`(t+k)/2\le b/8`$ for large $b$. The bound [from (16)](simultaneous.md#sampling-a-few-edges-of-a-conditioned-perfect-matching) still holds through $b/8$. For any such index the following $`\lfloor b/64\rfloor`$ steps all have at least $b/2$ remaining labels, so the same lower bound of $3/4$ on the product and the same sum argument apply.

The [leakage proof](interaction.md#the-rectangle-estimate-tolerates-small-leakage) with two-sided errors, keeping the row and column restrictions, gives

```math
(31/32)\rho p_3\le(1/4)\rho p_k+2GN\,2^{-\delta_0 m}.
```

Use the last linear comparison of [Coverage.lean](Coverage.lean) with the additive term divided by $\rho$. Multiplying back, we get $`\rho p_1=O(\rho\log(1/\rho)/b+GN\,2^{-\delta_0 m})=O(1/b)`$. The empty column case is immediate. This proves (48).

## A single neighborhood for many independent blocks

Put

```math
q=\left\lfloor\frac{N}{\log^4 N}\right\rfloor,\qquad
p=q\binom b2,\qquad
l=\left\lfloor\frac{N}{128p}\right\rfloor,\qquad
d_0=8192Np\log(N(G+2)).
```

Use [the product in (22)](directions.md#near-cubic-incidence-with-overlap) consisting of $q$ disjoint complete graphs on $b$ branches each, with $4l$ private internal vertices on every edge, random labels and a random fixed exterior matching. In particular $`p=O_a(N/\log^2 N)`$, $`qb+4lp\le N/16`$ and $`d_0=O_a(D/\log N)`$. By [the switch argument (19)](individual.md#a-random-matching-face-avoids-many-given-spaces), with failure probability at most $`2Gp[N(G+2)]^{-8}`$ the direction space of this product face misses every preactivation gradient span of rank at most $`D-d_0`$, except at zero. The switch argument fixes all other paths before testing any single path, so the counts of branches and paths above suffice.

Fix such a good face. As in [the generic exposure step](ancestors.md#local-slack-on-a-face), take a price $w_0$ exposing it and a neighborhood in which every comparison of rank at most $`D-d_0`$ has a fixed strict sign or vanishes identically, and no previously losing vertex can win. Call the other indices high rank.

On each block independently draw $`(U_j,M_j)`$ from $`\mu_1`$. On the original prices add two digits per block to $w_0$, in order. They are the indicator of internal edges of $`U_j`$ and then the indicator of $`M_j`$, each placed on the first edges of the corresponding paths. The joint vertex with those block matchings maximizes each digit and uniquely maximizes their sum with positive scales. Use scales $`a_i=\epsilon A^{1-i}`$ for $`1\le i\le2q`$, with $`A=\lceil256(D+1)/\tau\rceil`$. Choose $\epsilon$ small enough for the entire construction to stay in the neighborhood. For each terminal sequence perturb further in infinity norm by less than $`a_{2q}/(4DA)`$ into a full-dimensional open comparison cell preserving the unique winner. There are only finitely many sequences. Perturbations may depend on the graph. This experiment concerns existence of cells.

## Bounding sets with no opposing factor

On any set $X$ of terminal sequences mark one compatible mask per sequence. Suppose no negative leg at a high-rank index on any marked mask encounters a strictly positive factor on any terminal price in $X$. Then

```math
\Pr(X)\le(C/b)^q. \qquad (49)
```

Indeed clip every negative leg in [(3)](faces.md#resolutions-and-a-signed-identity) to zero. By the hypothesis and the stability of the other comparisons, nothing changes on this whole matrix of terminal prices against marked columns. Open cells ensure each marked column represents the actual winner. Thus the resulting nonnegative factorization is exact and has at most $2G$ terms.

For any fixed prefix of complete blocks let $E$ be the possible next rows and $`\mathcal C`$ the possible next matching columns among sequences in $X$ extending the prefix. Use **one** sequence per available column independently of the row and one per available row independently of the column. Divide the row factors by the scale of the next internal-edge digit. The common base and every earlier digit have equal scores on both winners. The current digit gives exactly the matching slack of the row and column in this block. The tail and final perturbation in the row price have infinity norm at most twice the current scale divided by $A$. Thus the normalized entry differs from the block slack by at most $`2D/A\le\tau`$. Apply (48). Conditional on the prefix, the next pair has law $`\mu_1`$ and must lie in this rectangle to stay viable. Iterating gives (49).

## One source and one opponent

For (46), restrict to sequences having a mask with at most $s$ negative high-rank indices. Mark one such mask and group by the exact set of negative endpoint slots at high rank. A common set gives no opposing factor by compatibility. There are at most $`(3G+1)^s`$ choices. By (49) the probability is at most $`\exp(-\Omega(q\log b))`$ for $`s=\lfloor c_3 q\log b/\log(G+2)\rfloor`$ with sufficiently small $c_3$. For synchronized masks the existence of either negative leg is equivalent to a negative backward coefficient, including at fractional ties.

For (47), mark one mask per failing sequence. Use its negative high-rank slots as source marks and all strictly positive high-rank factors as destination marks. At most one slot per physical index can hit. Apply [the directed count (43)](crossing.md#a-count-for-directed-intersections) and then (49) to each class. Failure with at most $r$ hits against every opponent has probability at most

```math
(2G+1)^{r\log_2(2G+1)}(C/b)^q.
```

Taking $`r=\lfloor c_4 q\log b/\log^2(G+2)\rfloor`$ with sufficiently small $c_4$ again gives $`\exp(-\Omega(q\log b))`$. We may exclude both failure events. On each successful sequence the source cell works throughout, since compatibility and backward coefficients depend only on signs and the chosen fractions. The available opponent cells are fixed before those fractions.

Finally, before restricting to good faces the resulting vertex is uniform by permutation invariance of the labeling and exterior pairing. Add the bad-face probability to the preceding bounds. Every vertex with no such cell always fails, giving the stated fraction. All arguments for this product and its correlated source and destination quantifiers are by hand. The two Lean calculations used for (48) and (47) concern only the indicated local inequalities.
