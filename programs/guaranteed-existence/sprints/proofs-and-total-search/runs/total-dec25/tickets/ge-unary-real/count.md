# One signed test prices every real identity on the count chain

**Candidate for the simulation obligation.** Take the shrinking block $A$ alone, with the original two-bit XOR lift in [the simultaneous construction](../ge-synth-simultaneous/product.md) at `0678f4e969e162e882d25e0ae2932376702c2740`. For $`n\ge32`$ write $`L_{\mathbb R}`$ and $`L_{\mathbb Z}`$ for the minimum absolute coefficient sums over real and integer identities. Then

```math
2^n\ \le\ L_{\mathbb R}\ \le\ L_{\mathbb Z}\ \le\ O(n^2 2^n).
\qquad (1)
```

There is a binary integer proof of degree at most eight with $`O(n^3)`$ terms and $`O(n^4)`$ bits. In (1) **neither degree nor support is bounded**. A list with arbitrarily many tiny real coefficients is covered. The earlier restriction argument needed a small support to kill all large terms simultaneously. Here a single functional works for all lists, before seeing any coefficients.

A list sums to one on every Boolean assignment. A term is a clause violation times a conjunction of any further input literals, with both polarities available. Drop conflicts, collapse repetitions, merge equal cubes and retain any legal source. This can only decrease absolute mass and degree. No extension variables occur in the proof. The signed test may use latent random variables internally. It induces weights on actual formula assignments. These conventions implement [the program ledger](../../../../../../STRATEGY.md) and the [dual principle of Potechin and Zhang, Definitions 5–9 and Proposition 12](https://doi.org/10.4230/LIPIcs.ICALP.2024.117). An absolute bound $`\epsilon`$ on each legal cube for a normalized linear functional immediately gives $`L\ge1/\epsilon`$ by linearity and the triangle inequality.

## Sufficient condition for completion

Let $`\mu`$ be normalized on raw multilinear polynomials through degree $q$. Define $`\chi_S=\prod_{i\in S}(1-2x_i)`$. Suppose $`|\mu(\chi_S)|\le C_j`$ when $`|S|=j\le q`$, and every raw violation refinement on $`k\le q`$ bits has absolute value at most $`E_k`$.

Extend by giving every higher character value zero. The characters form a basis, and the extension agrees with every tested polynomial. For any raw cube on $k$ bits its value in this extension is bounded by

```math
M_k=2^{-k}\sum_{j=0}^{\min(k,q)}\binom{k}{j} C_j.
\qquad (2)
```

Indeed the sign expansion of each literal has two coefficients of magnitude one half. Each retained character occurs once up to sign. When all $`C_j\le C`$ this gives $`M_k\le C`$ for **every** width, regardless of how many possible input bits there are.

Replace each bit by the parity of $b$ bits and forbid each full preimage of a violation. Conditional on the raw assignment, use independent uniform completions of its parities. A cube fixing $k$ entire blocks and $p$ additional individual bits in partial blocks has value exactly

```math
2^{-p-(b-1)k}\,\mu_{\rm ext}(W)
\qquad (3)
```

where $W$ fixes the $k$ specified raw values. Every proper subset of a uniform parity word is uniform, and each full word costs $`2^{-(b-1)}`$ on the right parity. A lifted violation forces a raw violation in $W$. Thus (3) uses the bound $`E_k`$ for $`k\le q`$ and $`M_k`$ thereafter. For generic tests use $`M_k`$ throughout. This is a sufficient condition on one completion. Arbitrarily chosen high moments need not obey (2).

In particular, take $q=n$, $C=2$, $`E_k=2^{k-n}`$ and $b=2$. A lifted violation has absolute price at most $`2^{-p-n}`$ since $`2^{1-k}\le 2^{-n}`$ for $`k\gt n`$. Any other cube has price at most one by normalization for $k=0$ and $`2^{1-k}\le1`$ otherwise. This last bound permits mixed tests with other independent blocks.

## Formula and low moments

Write $`C_i`$ now for the sum of the $2n$ activity bits at layer $i$, with $`C_0=n+1`$. Use disjoint links with port lists $`(C_{i-1}+n,2C_i)`$ for $`1\le i\le n`$ and $`(C_n,n)`$ at the end. A constant means that many always active ports. Doubling means distinct ports using the same activity bits. Each port has a cut with first bit its activity $`X_u`$, last bit zero, and one step per opposite port. Forbid each ascent and each complete local pattern where the descents of the facing steps disagree. When constants occur, remove impossible patterns and fixed bits. The raw width is at most four. The signed sum of descents minus ascents on a cut is its activity. Subtracting over a link expresses the difference of its totals as signed bare violations. Hence

```math
1=\sum_{i=1}^{n}2^{i-1}(C_{i-1}+n-2C_i)+2^n(C_n-n).
\qquad (4)
```

Each link uses $`O(n^2)`$ terms, so geometric summation gives the upper mass in (1). Two-bit parity takes at most 16 preimages per term. The input has $`\Theta(n^3)`$ variables and clauses, with $`O(n^3\log n)`$ indexed bits. The list is polynomial-time constructible, charging $O(n)$ bits per coefficient and $`O(\log n)`$ per name. Formal twins can be completed by replacing barred factors successively by complements and retaining the complement-axiom multiples. This uses fewer than $`2^8`$ side occurrences per upper term without increasing degree, by multilinear uniqueness. All side equations vanish on evaluation of any competing proof.

Use the inclusion moments of [the original test](../ge-synth-simultaneous/product.md#the-two-matching-tests) with the following change of range. Write $`(x)_{\underline d}`$ for the falling product starting at $x$ with $d$ factors and $`\delta=2^{-n}`$. Independently in each layer set the moment of $r$ distinct ones to $`(c_i)_{\underline r}/(2n)_{\underline r}`$ with $`c_i=n+2^{-i}`$. Given the activities, give a set of $s$ latent edges in a link inclusion weight $`1/(H)_{\underline s}`$ when they form a matching on active ports and $`s\le n+1`$, zero otherwise. Here $H$ is the formal left total after evaluation at the $`c_i`$. The opposite total agrees except in the terminal link where $`H=n+\delta`$ faces $n$. The conditional link functionals multiply. Take ordinary finite inclusion-exclusion to realize these prescriptions as signed weights. Incompatible sets and all their supersets have zero weight of inclusion, so the support uses only partial matchings on active ports.

Map each internal cut bit to the sum of incident edges at slots strictly after that bit. Leave the endpoints unchanged. With $`e_{uv}`$ the common edge, let $`R_u=X_u-\sum_v e_{uv}`$. This is the indicator of an active unmatched port on the support. Cuts never ascend, and a descent at the slot for $v$ equals $`e_{uv}`$ plus $`R_u`$ if this slot is first. In particular, a nonzero mismatch requires a marked discrepancy after cancellation of the common edge.

Write $M$ for a monomial of required edges and activity literals. Each edge needs at most one bit per layer, including on doubled lists. Through $n$ factors these moments are nonnegative. Indeed $r$ distinct positive and $t$ distinct negative requirements on one layer have moment

```math
\frac{(c_i)_{\underline r}(2n-c_i)_{\underline t}}{(2n)_{\underline{r+t}}}
\qquad(r+t\le n)
```

by inclusion-exclusion, with all factors nonnegative. Requiring an additional activity cannot increase a nonnegative moment within budget. For a monomial with fewer than $2n$ required bits in that layer, multiplying by its total acts as $`c_i`$, by the ratio of consecutive falling moments and linearity.

If $u$ is unused by the $s$ required edges in its link, and $K$ is the opposite formal total, then for $M$ of at most $n$ factors

```math
\mu\left(M\sum_v e_{uv}\right)=\frac{K-s}{H-s}\mu(MX_u).
\qquad (5)
```

Each free opposite port contributes with denominator $H-s$ and its activity. The $s$ used ones are already active and are subtracted with multiplicity even if two share a bit. The layer recurrence applies since $`n+1\lt2n`$. A used port has discrepancy zero on the event. Thus the only possible nonzero discrepancy is on a terminal left port. For a fresh one it costs $`\delta\mu(MX_u)/(H-s)`$.

## The small violations, including the boundary

Expand any positive product of at most $n$ raw bits into latent monomials by replacing a cut test with its allowed edges. Branch weights are nonnegative and sum to at most one, since (5) has factor at most one, and a used port either keeps the monomial or kills it. For each resulting monomial at a fresh terminal left port,

```math
|\mu(MR_u)|\le\delta\,\mu(M).
\qquad (6)
```

For $`s\lt n`$ the denominator in (5) is at least one and $`\mu(MX_u)\le\mu(M)`$ for these positive products. At $s=n$ the denominator is only $`\delta`$. But all $n$ factors must be terminal edges, using $n$ distinct left activity bits. The next distinct bit has moment ratio $`(c_n-n)/(2n-n)=\delta/n`$. Thus even at full rank $`\mu(MR_u)=(\delta/n)\mu(M)`$.

For a width $`k\le n`$ raw mismatch refinement $W$, the two descents are fixed to opposite values. Multiply $W$ by their difference, up to sign, to leave its value unchanged. After cancellation at most one terminal discrepancy contributes. Expand the negative literals of $W$ into at most $`2^k`$ positive products and apply (6). This proves $`E_k=2^{k-n}`$, with zero for ascents. It also handles a complete violation at an endpoint of a cut.

## Controlling the characters without paying for every complement

The previous expansion would lose an exponential factor on a character. Instead observe any $`k\le n`$ raw bits. Record each queried activity, and for each distinct queried cut port record its incident edge, its inactivity, or that it is active and unmatched. This finer observation determines all the requested bits. The number of activity tests plus ports recorded is at most $k$.

For a fixed set $D$ of ports recorded active unmatched, a cell of the observation has value $`\mu(M\prod_{u\in D}R_u)`$. Here $M$ fixes the other outcomes with at most $`k-|D|`$ edge and activity literals. A required edge using any marked port makes the cell empty. If any marked port is outside the terminal left list, expand the other discrepancies and apply (5) to that port to get zero.

Otherwise let $`d=|D|`$ and let $s$ count the terminal edges in $M$. Then

```math
\mu\left(M\prod_{u\in D}R_u\right)=
\frac{(\delta)_{\underline d}}{(H-s)_{\underline d}}\,
\mu\left(M\prod_{u\in D}X_u\right).
\qquad (7)
```

For the induction, add a last marked port. Its activity term gets the factor at $d-1,s$. The subtracted edge terms get the factor at $d-1,s+1$ and sum by (5) to $(n-s)/(H-s)$ times the same active moment before this factor. These edges cannot use the other marked left ports. Subtracting gives the factor at $d,s$. For $`1\le d\le n-s`$ its magnitude is at most $`\delta`$ since the numerator is at most $`\delta(d-1)!`$ and the denominator at least $d!$.

For fixed $D$, summing the active moments on the right over the other records costs at most one. Start with its required activities. For each activity test branch on its two values. For each port branch on inactivity and every incident edge. The sum of the nonnegative child moments is at most the parent by (5) and the two complementary activity values, with equality for a used port. This accounting includes repeated activities and mutual choices of a common edge. Consequently the sum of absolute cell values is at most

```math
1+(2^k-1)\delta\lt2.
```

Every sign character on the observed bits has magnitude one on each cell, so its moment has absolute value less than two. This proves the remaining premise of (2). Use only these low moments of the latent law and complete in **raw signs**. The new high moments need not be the original latent moments. Equations (2) and (3) finish (1).

## Verification

[Count.lean](Count.lean) checks the scalar induction step of (7), the full-rank inequality, the absolute average estimate and the two ranges of the final parity price. All four print `propext`, `Classical.choice` and `Quot.sound`. [count.py](count.py) computes exact signed moments and the sign completion independently from the literal expansions. It checks all 14,029 sets of size at most two among 167 raw bits at $n=2$. On eight-bit panels at $n=2,3,4$ it checks every ternary mask, including the unprescribed degrees. The maximum priced values for the selected mismatch are $9/512$, $1/48$ and $1/64$. Direct discrepancy expansions test (7) and the extra full-rank case through selected sizes up to eight. The signed laws, charge of the observation cells and universal proof implications are hand arguments.

```sh
python3 -B count.py
file="$PWD/Count.lean"
cd "$(git rev-parse --show-toplevel)/lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```
