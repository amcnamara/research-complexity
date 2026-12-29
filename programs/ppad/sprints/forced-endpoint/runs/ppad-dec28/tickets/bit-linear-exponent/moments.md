# Concentration with a fixed total number of coordinates

Use the [printer parameters](printer.md#parameters). This is the step that avoids multiplying the largest moment order by the largest arity. All constants can depend on $`a,w,d,h`$ and on fixed bounds in the hypotheses below. The estimates are uniform in the chosen finite families, including their weights.

## Coordinates used by a summand

Work first under a reference law of independent coordinates. They will be **entries** or **whole records**, never individual points of an entry. For a kernel $f$ on a set $U$ of coordinates let $F(V)$ denote its average with the coordinates in $`V\subseteq U`$ held fixed. Write

```math
f_I=\sum_{V\subseteq I}(-1)^{|I|-|V|}F(V),\qquad
f=\sum_{I\subseteq U}f_I .
```

This is the finite Hoeffding decomposition. A coefficient of $F(V)$ in the second sum cancels by pairing on an element outside $V$ unless $V=U$. For each $`x\in I`$, integrating $x$ gives zero in $`f_I`$ by the same pairing. The empty projection is the reference mean. [Projection.lean](Projection.lean) checks the inversion, cancellation given the coordinate average identities and the repeated-coordinate count below.

For a weighted sum of kernels with at most $h+1$ coordinates each, group nonempty projections by $`j=|I|`$. Use the **different even orders**

```math
t_j=2\lceil P/j\rceil,\qquad 2P\le jt_j\lt 2P+2j .
```

Expand the power of each group separately. A product with a coordinate occurring just once among the active sets has zero mean. A surviving equality pattern with $`f'`$ distinct coordinates has

```math
D=jt_j-f'\ge jt_j/2\ge P
```

old occurrences, counting each use after the first. There are only boundedly many equality patterns at fixed parameters. These identities use at most $`jt_j`$ different coordinates per monomial since the other coordinates are **integrated out in the definition** of the projection. They apply unchanged to laws agreeing on that many coordinates. The pointwise decomposition itself uses no independence. Only after singleton cancellation will we use absolute values.

## Entry estimate

Set $`u=z/m,\ \lambda=r_* u=z^{-5}`$. Work before the three catalog checks. We may fix the contents of up to $3h$ specific entries by exposing their evaluation pairs. For unused indices any $`D_0-3h`$ pairs still have the independent law. Use only these unused indices for the following estimate.

Consider a nonnegative measure $`\nu`$ of total mass at most $c_0$ on requirements. Each requirement has a fixed bounded list of vertex roles taking labels. Assume that specifying arbitrary labels at $q$ distinct roles among those used for membership demands costs mass at most

```math
c_0 z^{-Aq/2}. \qquad (1)
```

A finite number of role types is harmless. For each requirement sum signed kernels over ordered assignments of $`b'\le h+1`$ **distinct** entry indices. The allowed assignments may depend on the requirement and fixed data. They are determined independently of the remaining entry values. A kernel has magnitude at most $`\prod_i I_i`$, with $I_i$ the indicator that assigned entry $i$ contains one demanded label in a usable entry. One role can be demanded at most twice. Extra conditions within these entries are allowed. Integrate the sum against $`\nu`$ to obtain $X$. For every fixed $`c\gt0`$,

```math
\Pr\{|X-\mathbb E X|\gt c\lambda^{b'}\}=O(z^{-P}). \qquad (2)
```

For $b'=0$ this is deterministic. Otherwise take a degree $j$ group. The projection of one signed kernel is bounded in magnitude by

```math
u^{b'-j}\prod_{i\in I}(I_i+u).
```

Indeed one membership has probability at most $u$ and each term of the projection averages the unused coordinates independently. Put $t'=t_j$. Fix a surviving equality pattern on the $jt'$ active positions. For concrete assignments the inactive positions have at most $`((h+2)r_*)^{(b'-j)t'}`$ choices. The active positions have at most $`((h+2)r_*)^{f'}`$ choices including all levels. Keep distinctness for independence and upper bound the counts by these products.

For this pattern, integrate and sum from the last factor backwards. At a factor with $`l'`$ old active indices keep their values fixed. Each fresh active index integrates to at most $2u$ in the bound. In the remaining product, a term choosing $`j'`$ actual indicators on old entries specifies at least $j'/2$ distinct roles, with at most $`z^{j'}`$ label choices. By (1) the sum of its weights, including the other old factors, is bounded by

```math
c_0 z^{j'-Aj'/4} u^{l'-j'}\le c_0 z^{-200l'}.
```

This also covers $j'=0$ since $`u\le z^{-200}`$. The bound is uniform in all earlier values and indices. Thus after summing the finitely many types, the absolute contribution to the degree moment divided by $`\lambda^{b't'}`$ is at most

```math
O\left(\frac{r_*^{(b'-j)t'+f'}u^{(b'-j)t'+f'}z^{-200D}}{\lambda^{b't'}}\right)
=O(z^{-195D}).
```

Indeed there are $`f'`$ fresh active uses. The reverse summation removes the last factor's fresh entries before proceeding, so correlations at old entries are fully allowed. Markov at a fixed fraction of the displayed scale per group proves (2). Here $`3h+jt_j\le10P`$.

## Record estimate

Fix a retained catalog tuple. Let $`\nu`$ now be a probability measure on placed patterns of $`r\le h`$ literals as in [the record rule](printer.md#choices-at-one-record). A literal specifies an absolute name at one map, position and slot. Assume that for every set $`B'`$ of $`b'`$ literals,

```math
\nu\{e': B'\subseteq e'\}\le c_0 (m z^{A-5})^{-b'}. \qquad (3)
```

Fix also any request $`C'`$ on at most $h$ literals whose **records** are disjoint from those of every pattern in this measure. Write $`p_C`$ for its realization probability with independent uniform selectors and uniform inner indices, including $`p_C=1`$ for the empty request. Under the actual conditional printer law,

```math
\Pr\{C'\text{ realized and no pattern realized}\}
\le O(z^{-P}) p_C + O(m^{20P}\beta_*). \qquad (4)
```

To prove this use the reference law on records, each consisting of a selector and its three indices. Sum the realization indicators with weights $`\nu`$, dividing by $`\rho^r`$ with $`\rho=z^5/m`$. The mean is bounded below by a positive constant from (2) of the printer note, multiplying across records. A request for $l$ literals in one record has indicator $I$ and mean $`O(\rho^l)`$. Consequently a projection supported on $j$ records of a pattern is bounded after normalization by a constant times

```math
\prod_{\text{active records}}(1+I/\rho^l).
```

The reference averages for inactive records have already been divided by the appropriate powers of $`\rho`$. Use the same moment orders and singleton cancellation, multiplying also by the indicator of $`C'`$. Under the reference law the latter factors out as $`p_C`$. The actual selector polynomial with uniform inner cube agrees on every monomial since $`h+jt_j\le G`$.

Fix a surviving equality pattern of the active records. The record addresses are now determined by the requirements, so there is no separate count of index assignments. Sum backwards as before. Once the earlier factors are fixed, integrate the new records, each for bounded cost. Suppose the old records in the current factor number $`l'`$ and carry $`b'`$ literals. Expand their factors. If $q$ literals are on records where the indicator term is chosen, their labels are determined by old values, for boundedly many choices of slots. The other $b'-q$ literals have at most $`m^{b'-q}`$ label choices since all these addresses are fixed. Using (3), including on records where the constant term is chosen, the weight times normalization is at most a fixed constant times

```math
m^{b'-q}(m z^{A-5})^{-b'}\rho^{-q}
= z^{-(A-5)b'-5q}\le z^{-200l'}.
```

One may fix the maps, slot counts and correspondence of old records first, at bounded cost. Drop restrictions on the new choices after integrating their indicators. This yields a normalized moment bound $`O(p_C z^{-200D})`$ summed over the surviving types with $`D\ge P`$.

For the actual inner sample compare the **whole** moments including the monomials that canceled. Conditional on outer choices a product of projections and the request indicator uses at most $`3jt_j+h`$ slot indices. Each projection has absolute value bounded by a constant times $`m^{3j}`$, by the displayed product bound. The total variation estimate obtained by summing individual affine errors over those index strings costs at most

```math
O\big(m^{3jt_j}z^{3jt_j+h}\beta_*\big)=O(m^{20P}\beta_*).
```

The weights of pattern choices in each factor sum to one, with at most $`2^h`$ projection choices per pattern. This avoids counting all possible patterns once per factor without their weights. If none is realized some degree group must deviate from zero by a fixed positive constant, since the constant projection is the reference mean. Applying the even moment bounds to these groups with the request indicator proves (4).
