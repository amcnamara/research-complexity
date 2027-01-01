# The same inequalities must carry both kinds of connectivity

GLUE · [slack](../../../../../../OBLIGATIONS.md) · author proof. Use [the actual triple laws, common target and one-way transfer](contacts.md). The full slack space and its kernel under projection can have very different cuts. Large branchwidth of each separately would allow the two requirements to fall on disjoint sets of inequalities. Here both requirements hold on one large set, which also carries independent **visible** variation.

## Statement

Fix a constant $C$ and take $`a,H(R)\le C N^2\log N`$ for all the bounds below, with $N$ sufficiently large. Consider any lift of $R$ of size $a$. As in [the hidden cut bound](trace.md), let $M$ be the span of feasible inequality slack differences, $P$ their projection to physical edge differences and $`K=\ker P`$ in $M$. Let $I$ be the set of its $a$ inequality indices. For a space $L$ on these indices write $`L_J`$ for the subspace supported on $`J\subseteq I`$. Use the cut function

```math
                 \lambda_L(J)=\dim L-\dim L_J-\dim L_{I\setminus J}.
```

There exist $`W\subseteq B\subseteq I`$ with

```math
                    \dim PM_B-\dim PM_{B\setminus W}
                                    =\Omega(N^2).                      \qquad (1)
```

In particular $`|W|=\Omega(N^2)`$. At **every** cut of the original coordinates we have the following bounds with the indicated size limits and positive constants. Write $`L_0=1+a/N^2`$ and $`\ell=\log\log N`$.

```math
 \begin{aligned}
   \lambda_M(J)&\ge c\,\frac{|J\cap W|}{L_0\ell^2}
                          &&(|J|\le cN^2),\\[0pt]
   \lambda_K(J)&\ge c\,\frac{|J\cap W|}{L_0}
                          &&(|J|\le cN/L_0).
 \end{aligned}                                                        \qquad (2)
```

The complement may of course be used in place of $J$. Sizes refer to physical index sets, including indices outside $W$. One may thin $W$ to indices independent as coordinate functionals on $`M_B`$ with the same order of visible loss. In fact take the coordinate restrictions to $W$ of $`K_B\subseteq M_B`$. Extend a coordinate basis on the smaller image to one on the larger image. Keeping the whole extended basis preserves the kernel of restriction on $`M_B`$.

Thus even if every small piece of a partition uses **whichever cut charge is cheaper**, for pieces of size at most $`cN/L_0`$ the sum of $`\min(\ell^2\lambda_M,\lambda_K)`$ must be $`\Omega(N^2/L_0)`$. Any indices not touched by $W$ can be ignored in this sum. The proof does not require prescribed prices for different pieces to agree. It allows signed changes of multipliers, ties, arbitrary equations and unbounded fibers. The assertion uses the negative lift alone. There is a version for joint factors without any contact hypothesis at the end.

## Disjoint families and overlapping tests

For a space $L$ its cut function is nonnegative, symmetric and submodular. Indeed $`\dim L_J`$ is supermodular by the sum and intersection formulas. Submodularity at $`A,J^c`$ gives

```math
       \lambda_L(A\setminus J)+\lambda_L(J\setminus A)
                              \le\lambda_L(A)+\lambda_L(J).
```

Given a size cap $h$ and rate $`\rho\gt0`$, minimize over disjoint families of nonempty sets $A$ of size at most $h$, allowing the empty family,

```math
             \sum_A\lambda_L(A)+\rho|U|,\qquad
                         U=I\setminus\bigcup_A A .
```

The sum of charges is at most $`\rho a`$. For any $J$ of size at most $h$, insert $J$ and remove it from every old piece, discarding empty parts. The sum on the old pieces increases by at most $`\lambda_L(J)`$. Apply the difference inequality successively with the remaining part of $J$, using disjointness, then drop the last nonnegative term. Insertion itself costs $`\lambda_L(J)`$. Thus

```math
             2\lambda_L(J)\ge \rho|J\cap U| .                         \qquad (3)
```

We use independent minimizers for $M$ and $K$, with uncovered sets $B$ and $O$ respectively. The main issue is proving that $`B\cap O`$ is large. The two tests below use the **same fixed edge coordinates**. In them $`PM_B`$ must contain nearly every direction in a specified space, whereas $`PM_{I\setminus O}`$ must miss a positive fraction.

## Physical space and random signed blocks

Let $m$ be the smallest odd integer at least $`24\log_2\log_2 N`$, put $`p=2\lfloor(N-2)/(4m)\rfloor`$, $`n=mp`$, $`s=\lfloor n/3\rfloor`$. Fix $n$ pairs of labels with distinguished positive and negative members. At least two labels remain. Let $E$ be the space of edge arrays given by one entry per unordered pair of distinct pairs, repeated on its four physical edges multiplied by the product of the two signs. Put zero on other edges. In $E$ use these $`\binom n2`$ coordinates with their ordinary inner product.

Partition the $n$ pairs uniformly into $p$ groups of size $m$. Give each pair an independent uniform sign. Assign its positive member the group's literal with that sign and the negative member its opposite. Use both signs of one extra independent bit on the remaining labels. Write $`S\subseteq E`$ for the space with one free entry per pair of distinct groups repeated across their pairs with the products of the random signs, zero elsewhere. Write $`d=\binom p2`$. The orthogonal projector $`\Pi_S`$ satisfies

```math
           \mathbb E\Pi_S=\frac d{\dim E}I_E .                        \qquad (4)
```

Each basis array has disjoint support of size $`m^2`$. Off-diagonal expectations vanish by independent signs, even for two different edges sharing a position. The diagonal entries have equal means by permutation symmetry. Their sum is $d$.

Take a generic strictly positive law on the permanently nonmonochromatic triples of this labeling. Let $Y$ be the direction space of its entire winning preimage in slacks. It is a support restriction of $M$ by the tight inequalities. All tight readings vanish on $`PY`$. The full space of arrays vanishing on them contains $S$ and has dimension $`d+p+1`$ by the [opposite-copy calculation](incidence.md#why-the-dimension-bound-survives-on-every-branch), including the extra bit and the common opposite entry. The same dimension test there gives

```math
              \dim(PY\cap S)\ge d-D_p,\qquad
       D_p=O((p+1)(1+H(R))^{1/3}\log N)=o(d).                         \qquad (5)
```

Indeed $`p/((1+H(R))^{1/3}\log N)\to\infty`$, so the signed identification argument applies directly on $`p+1`$ free bits. All choices of the partition and signs satisfy this bound. No assumption on the number of walls is used.

### A symmetric version of the signed block estimate

For every fixed $`V\subseteq E`$ of dimension at most $`n^2/1024`$ we have

```math
      \mathbb E\dim(V\cap S)\le
       2(m+1)(2^{-m}+2^{-(m+1)/2})(p/2)^2 .                         \qquad (6)
```

Split the groups uniformly into two equal banks. Conditional on the signed grouping, a pivot coordinate of $`V\cap S`$ in the group entries is retained across the split with probability at least half. The rank retained is at least the number of retained pivots, by independence of their coordinate functionals. On the other hand, conditional just on the split of the $n$ positions, each bank has an independent uniform grouping and independent signs. The cross restriction of $V$ is now fixed, of dimension at most $`(n/2)^2/256`$. Apply the [rectangular estimate of DENSE](../om-dense/directions.md#why-the-intersection-estimate-applies) at `3f3376a4f86bde944fa91a25a657cf7ba607685d` to get (6).

Here are details of the rectangular estimate. Write $`b=n/2`$, $`r=p/2`$ and $`\eta=2^{-m}+2^{-(m+1)/2}`$. For one random signed grouping matrix $X$ of $b$ rows by $r$ columns, each row a signed unit vector, consider $`b\times q`$ matrices in a fixed subspace determined by at most $`b/16`$ observed rows. The expected dimension of the possible $`r\times q`$ matrices $Z$ with $`XZ`$ in that space is at most $`\eta r q`$. Each group has probability at most $`2^m(1/16)^{m/2}=2^{-m}`$ of placing more than half its members among observed rows, by sampling without replacement. Set the corresponding rows of $Z$ to zero at a loss of at most $q$ dimensions per such group. Given the partition and observed signs, every unobserved row has a linear prescription from observed rows. In each of $`(m+1)/2`$ rounds, use one fresh unobserved row per remaining group. Opposite sign choices throughout the round leave survivor spaces intersecting only at zero, since each remaining row would have to equal its own negative. Hence the conditional expected dimension halves each round. If observation has kernel dimension $f$, splitting off that kernel adds at most $f$ to the bound, by injectivity of $X$.

For the rectangular subspace filter by successively setting rows to zero. The dimensions of available rows when all earlier rows vanish sum to at most $`b^2/256`$. Observe the at most $`b/16`$ rows with available dimension above $`b/16`$. Fix the column grouping matrix $Z_0$. On the space of matrices $A$ with $`AZ_0^\top`$ in the rectangular subspace, observation has kernel dimension at most the sum over the unobserved rows of the dimensions of their available spaces intersected with $`\mathrm{im}\,Z_0`$, by the same filtration. Each such available space is determined by at most $`b/16`$ coordinates. The one-bank estimate with $`q=1`$ bounds the expected sum by $`b\eta r`$. Apply the one-bank estimate on rows with $`q=r`$ to add at most $`\eta r^2`$, for a total of $`(m+1)\eta r^2`$. This proves the needed bound with one common grouping on each side.

## What survives after removing pieces with small full-space cuts

Use (3) on $M$ with

```math
              h_M=\lfloor n^2/1024\rfloor,\qquad
              \rho_M=d/(10^5 a).
```

Here $`a\gt0`$ by (5). Merge the paid pieces, never including $B$, into sets $A$ of size at most $`h_M`$ until no two can be merged. At most one has size at most half the cap. Thus their number is $`O(1+a/n^2)=O(\log N)`$. Subadditivity preserves the total charge bound $`d/10^5`$.

For the partition into these $A$ and the remainder $B$, the dimension of $Y$ modulo its supported parts is at most $`\sum_A\lambda_M(A)`$. Indeed map each $`y\in Y`$ to its restrictions to the $A$, padded with zeros, modulo $M$. On $M$ each map has rank $`\lambda_M(A)`$ by its kernel. If every restriction belongs to $M$, all lie in $Y$ since $Y$ itself is a support restriction, and the remainder is also in $Y$. This proves the claim. Each projected part $`PY_A`$ lies in $`PM_A`$ and in the full space of dimension $`d+p+1`$ containing $S$ above. Its dimension is therefore at most

```math
                       \dim(PM_A\cap S)+p+1 .
```

Consequently

```math
 d-\dim(PM_B\cap S)
   \le D_p+d/10^5+\sum_A\big(\dim(PM_A\cap S)+p+1\big).
```

This uses (5) and the dimension of $`PY`$ modulo $`PM_B`$. Apply (6) to the fixed $`V=PM_A\cap E`$, of dimension at most $`|A|`$. Since $`m\ge24\log_2\log_2 N`$, the entire sum has expectation $`o(d)`$.

Now set $`U=PM_B\cap E`$. We have $`\dim(U\cap S)\le\mathop{\rm tr}(\Pi_U\Pi_S)`$ by using an orthonormal basis of $S$ starting with one of the intersection. Taking expectations and using (4) shows

```math
        \dim E-\dim(PM_B\cap E)
            \le (10^{-5}+o(1))\dim E\le s^2/100 .                    \qquad (7)
```

This passage to the **whole** space is important. One favorable signed grouping would provide only $`\Theta(N^2/\ell^2)`$ directions in a space depending on that grouping.

## What must be missing on the pieces with small kernel cuts

Independently use (3) on $K$ with

```math
         h_K=\lfloor s^3/(16a)\rfloor,\qquad
         \rho_K=s^2/(64a).
```

Keep its paid pieces separate, with union $`D=I\setminus O`$. In the fixed pairs defining $E$, use the first $`3s`$ pairs in three banks of size $s$ as in [the signed matching test](trace.md#a-normal-space-from-each-signed-matching). Put all labels outside these banks on both signs of one extra bit. The physical space $`X\subset E`$ used now has two independent $`s\times s`$ tables across the first and third and across the second and third banks, zero elsewhere. Identify $X$ with the tables. The extra labels contribute zero here. For a signed permutation $Q$ assigning the second bank from the first, and independent third-bank bits, the tight equations inside $X$ give exactly the graph $`G_Q=\{(U,QU)\}`$. The additional bit only increases the dimension allowance from (2) of that proof to $`D_*=O((2s+1)(1+H(R))^{1/3}\log N)`$. In particular $`D_*=o(s^2/\log^2 N)`$.

Write $`r_D=\dim X-\dim(PM_D\cap X)`$. In [the partition calculation](trace.md#arbitrary-groups-and-their-boundaries) take the fixed linear section on $`X\cap PM`$ by first lifting $`X\cap PM_D`$ inside $`M_D`$, then extending to $`X\cap PM`$ and by zero on a complement in $X$. The coordinate functionals on $O$ pull back to a span of dimension at most $`r_D`$. Keep $O$ as **one extra group**. Send the paid pieces independently to $`g=\lceil32a^2/s^4\rceil`$ groups as before. The contribution of $O$ to the intersection term in (3) there is at most $`r_D`$ even after the common quotient and scaling. No distributional condition on $O$ is needed. The sum of cut charges of the random groups is at most the original sum $`\rho_K a`$ by subadditivity. The charge of $O$ is that of $D$, also at most $`\rho_K a`$. Thus [the variance and reflection estimate](trace.md#price-of-the-cuts) gives

```math
       s^2/2\le (g+3)D_*+2a^2/(g s^2)+ah_K/s
                              +2\rho_K a+r_D.
```

The random part still has expected group size at most $`a/g`$, and all of its pieces have size at most $`h_K`$. The first term is $`o(s^2)`$, the next two terms are each at most $`s^2/16`$ and the fourth is $`s^2/32`$. This proves

```math
                         r_D\ge s^2/4 .                                \qquad (8)
```

## Intersection and scope

Put $`W=B\cap O`$. Since $`X\subseteq E`$, (7) leaves at least $`\dim X-s^2/100`$ dimensions of $X$ in $`PM_B`$. By (8), at least $`s^2/4-s^2/100`$ of these dimensions survive modulo $`PM_D`$. But $`B\setminus W\subseteq D`$. This proves (1). Taking out $W$ loses at most $`|W|`$ dimensions by restricting the slack coordinates on $`M_B`$. Applying (3) separately with $B$ and $O$ proves (2) because $`s=\Theta(N)`$, $`d=\Theta(N^2/\ell^2)`$ and $`W\subseteq B,O`$. The constants work for each fixed counting budget for sufficiently large sizes.

**Joint factors.** Use their width for $a$, take $M$ the span of column differences and $K$ the directions in $M$ invisible to all rows. Assume only $`a\le C N^2\log N`$. In (5) take $Y$ the support restriction of $M$ vanishing on the union of supports of row factors for a sufficiently small relative neighborhood of the generic tight law on its tight simplex. As in [the joint graph test](trace.md#a-normal-space-from-each-signed-matching), row evaluations of a difference determine a unique physical edge array, vanishing on the tight triples for $Y$. At one common negative winner for that neighborhood, take all assignment columns of the stated labeling. Their row values are zero throughout the neighborhood, hence their differences lie in $Y$ by nonnegativity. Average the columns with weights four times the product of the two sign variables of any two distinct groups. This produces the signed block basis in $S$, by the pair expansion of monochromaticity. Thus $`D_p=0`$. In the graph test use one first-bank and one third-bank variable for the product to get $`D_*=0`$. No negative lift is used in this version. Arbitrary final factorizations must meet the same bounds on their own coordinates.

**Remaining obstruction.** The proof rules out concentrating the full-space and hidden cut costs on disjoint pieces. The requirements on $W$ concern cuts only up to specified sizes. For example abstract generic nested real subspaces with dimensions around one third and two thirds of the number of coordinates have both cut charges equal to $`|J|`$ on every set of size less than one third. Indeed one may use evaluation of successively longer lists of monomials at distinct real numbers, taking both dimensions between one third and two thirds. Every restriction has rank the smaller of its length and the dimension by the Vandermonde determinant. These cut counts alone give no triple geometry or winning faces for those spaces. The open step is to exclude the high simultaneous connectivity case using the actual exposed faces or to realize all required contacts economically. The unrestricted verdict remains open.

## Verification and related statements

The full-space charge follows [the partition proof reviewed by CHECK](../om-check/review.md#tree-cuts-and-the-first-selection) and [SPLIT's support restrictions](../om-split/cuts.md#exact-hypotheses-and-width), with the signed block estimate from [DENSE](../om-dense/directions.md#why-the-intersection-estimate-applies). The large-mask selection is unavailable on the present triple restriction. The averaging step (7) and section choice (8) compare two different cuts on a common space of actual triple readings. Separate branchwidth lower bounds would not give (1).

For terminology compare [Grohe, Definition 4.1, page 25](https://arxiv.org/pdf/1605.06704#page=25). A well-linked set there requires the smaller side's count for **all** cuts with coefficient one, for one connectivity function. Here the size range is restricted and the coefficients are smaller, with a shared visible-rank conclusion for two functions. No external theorem on well-linked sets is used. The local semantic shortlist for connectivity systems, well-linked sets and branchwidth did not identify a direct equivalent. In the [partial snapshots](contacts.md#evidence-and-scope) the preprint `arxiv:1605.06704` and its repository DOI `10.48550/arxiv.1605.06704` both gave seven S2AG and four linked Crossref citing records, zero references each. I checked the definition in the primary survey. The title check did not give a separate publication identifier. Edition coverage and priority remain open.

[Common.lean](Common.lean) proves posimodularity from symmetry and submodularity, the clipping estimate for a disjoint family, its penalty implication, the common rank comparison and the support restriction dimension charge given the splitting condition. All five printed results use only `propext`, `Classical.choice` and `Quot.sound` under Lean 4.19 at trust zero with warnings as errors. [common.py](common.py) checks (4) on all 27,888 signed groupings of sizes four, six and eight with group size two, including every off-diagonal entry. Over binary subspaces on four coordinates it tests 55,744 clipped families, 3,333 minimizing cases and 131,328 comparisons of image dimensions for nested spaces and independent choices of $B$ and $O$. The binary tests concern only linear dimensions. Use [the earlier commands](contacts.md#evidence-and-scope) with these filenames. The signed block estimates, contact implications, selection of sections and subspaces, trace averages, joint application and asymptotics are hand proofs.
