# Choosing even the initial mixed copy after seeing the addition

The [mixed path construction](../face-transfer/paths.md) at `7cecdb211e36eaa20dd5b92ace30cbc71a817810` can be chosen **after** the common addition. There is no need to print one addition per path, labeling, orientation or choice of readers. This strengthens [the all-selector result](windows.md) at `3f4cf0acfbd04c10782285618089db6f81e4c054` in the source space. The new cost depends on how the surviving points can be represented there.

## Mixed consequence

Fix a mixed hull with $`N=O(n^2)`$ labels and the given ports, in $`D=O(n^4)`$ coordinates. Allow a chain of whole maximizing faces and arbitrary real linear maps ending at the entire correlation hull $`C_m`$, $`m=n-k\ge2`$. It suffices that the chain begins by exposing **any** copy of $`C_n`$ with an affine inverse taking its generators to mixed configurations, and reading out that copy. In particular use whichever clique path copy is desired with $`n(n-3)`$ available thirds for $`n\ge4`$. The chain may then be chosen adaptively, with arbitrary ties and projections. The exposed copy and every subsequent choice may depend on the addition.

For $`k=O(\log n)`$ and $`p=n`$, a **single** polynomially printable full-dimensional indecomposable rational pyramid makes both supplied supports require maximum depth $`\Omega(n/\log n)`$ at polynomial comparison and final alternative budgets. This applies after every such chain. It permits unit error at integer prices of $`O(n)`$ bits for the restricted supports. Adding the pyramid to each side costs polynomially many lift inequalities, sparse terms and bits. The shared difference is unchanged. No lift for the target is supplied or presumed cheap.

Indeed the [mixed coordinates](../face-transfer/boundary.md#model-and-accounting) give at most $`N+9N/2+3N`$ ones per configuration. A row pair uses two rows, an exit one. An affine inverse on singles and pairs has coordinate degree at most two in the binary input. Thus the following general result applies. The starting face need not be unique over its projection if a section of the stated kind exists.

## General statement with a cost

Use a starting polytope $`P\subseteq[0,1]^D`$ in dimension $`D\ge2`$ with all vertices on the grid of denominator $`g\ge1`$. Use integer parameters $`n\ge m\ge2`$, $`p\ge1`$, $`a\ge n-m`$, $`s\ge2`$ and $`C\ge1`$. A chain as above ends in $`C_m`$. Pull the scores back to the starting space, call their successive maximizing face $F$ and the composite map $A$. Require that **at least** $`2^{n-a}`$ distinct terminal generators each have a preimage in $F$ among the values of one map

```math
\phi:\{0,1\}^n\longrightarrow \{0,1/g,\ldots,1\}^D .
```

Require degree at most $s$ for each coordinate on the cube and $`\sum_j\phi_j(x)\le Cn^2`$ for every $x$. Only the selected values need to be in $F$. Different chains can have completely different maps. If $H$ such maps cover all terminal vertices by surviving preimages, use $`a=n-m+\lceil\log_2 H\rceil`$ by pigeonholing. Even covering a fraction $`\delta`$ this way suffices with $`a=n-m+\lceil\log_2(H/\delta)\rceil`$. This is a per-chain cover price. The total family of maps allowed across chains can be arbitrarily large.

For an initial surjection onto $`C_n`$ and a section at all its vertices, each surviving intermediate vertex stays represented by its section point. Pulled prices after the surjection see only that vertex. Extreme terminal points have surviving intermediate vertices over them, by convexity. Thus for a single section use $`a=k`$. This explains why multiplicity elsewhere in the initial face does not enter.

Write $`q=2^a`$, $`V(b,u)=\sum_{j=0}^u\binom b j`$, and $`E=\binom s2 4^s g^2 C`$. Let $`r,t`$ be the least radii satisfying

```math
V(\lfloor n/2\rfloor,r)\ge 2q,\qquad
V(\lfloor n/4\rfloor,t)\ge 40q^2.
```

If both exist, put $`h=\min(D,128Ert)`$. Otherwise put $`h=D`$. With $`M=2^p`$ one pyramid $T$ works for all choices above. It has a lift of at most

```math
2D+2+(2p+2)J,\qquad
J=\left(\sum_{i=1}^{h}\binom D i 4^i g^i\right)^3
```

inequalities. For its restricted image $`T'`$ and any terminal polytope $S$, approximating $`h_{T'+S}`$ to unit absolute error throughout the terminal integer box of radius $`48M+24`$ forces

```math
1+2^{p-1}\le L\prod_{i=1}^{d}(1+B_i)
```

with the [same signed network and slot costs](windows.md). For fixed $`s,g,C`$ and $`a\le c\log_2 n+O(1)`$ the radii are bounded by constants depending on $c$ for sufficiently large $n$. Take any fixed integers greater than $c$ and $`2c`$ respectively and use the leading binomial term. This gives the polynomial price for polynomial $`D,p`$. On the path copies alone one may replace $`128Ert`$ by $`4rt`$, as only one reader coordinate carries each pair.

## Finding short differences in unknown coordinates

For each source coordinate $j$ expand $`f_j=g\phi_j`$ in products of the signs $`2x_i-1`$. The usual multilinear coefficients in bits are integers by taking differences at zero. Substituting half the sum of the sign and one shows that every nonzero sign coefficient has magnitude at least $`2^{-s}`$. By [Parseval on the cube](https://arxiv.org/pdf/2105.10386#page=25), or just squaring and canceling unequal products by symmetry, their squared sum across all coordinates is at most

```math
\mathbb E\sum_j f_j(x)^2\le g^2 Cn^2.
```

Charge one incidence to the unordered pair of bit positions $`i,l`$ for each nonzero sign monomial in each coordinate involving both. The total incidence weight is at most $`En^2`$. This also bounds the number of possible affected coordinates, with multiplicity, when alternating differences require such a pair.

Choose $`\lfloor n/2\rfloor`$ row positions, each of weighted degree at most $`8En`$. At most $`n/4`$ positions violate the bound since the sum of degrees is at most $`2En^2`$. All remaining positions form the column block. Choose a distinct word for each represented terminal generator. The set of these marked words has density at least $`1/q`$.

1. Take any $`2q`$ distinct row masks of weight at most $r$. Translate them together by a uniform row word, using bitwise addition modulo two. With $b$ the number of column words, the expected number of marks over these rows is at least $`2b`$. Fix a translate attaining this.
2. At most $b$ of the marks have no other marked row in their column. Each remaining mark records its own row and another marked row in that column. Some ordered pair occurs in at least $`b/(4q^2)`$ distinct columns. These two rows differ on a set $I$ of at most $`2r`$ positions.
3. The total weight from $I$ to column positions is at most $`16Ern`$. Hence at least $`\lfloor n/4\rfloor`$ column positions have weight at most $`64Er`$ from $I$. Only now choose $`40q^2`$ distinct masks of weight at most $t$ supported there. Translate them by a uniform full column word. At least ten common marked columns occur on average. Keep ten in one translate.

[Sections.lean](Sections.lean) checks the translation count and the common-column bound for arbitrary finite types. In the latter take $`d=\lfloor(b-1)/(4q^2)\rfloor`$. The two translations are existential counts. They require neither a random evaluation nor knowledge of the winning section when printing the lift.

For rows $`i=0,1`$ and columns $`j=0,\ldots,9`$ write $`X_{ij}`$ for the corresponding values of $`\phi`$. Form the nine integer directions

```math
U_j=g(X_{0j}-X_{1j}-X_{00}+X_{10}),\qquad 1\le j\le9 .
```

An alternating difference of a sign monomial vanishes unless it touches both $I$ and the positions where columns $`j,0`$ differ. There are at most $`2t`$ such column positions, each charged at most $`64Er`$ for interactions with $I$. Consequently every $`U_j`$ has at most $`128Ert`$ nonzeros of magnitude at most $`2g`$. All pulled scores annihilate every $`U_j`$. For paths the only interactions are the single copies of the requested pair products, giving the smaller count above.

## Why the third direction survives

Let $`Y_{ij}=AX_{ij}`$. The ten vectors $`Y_{0j}-Y_{1j}`$ are distinct by [four-point independence](windows.md#a-small-library-of-directions), since all twenty terminal generators are distinct. Each vector has entries in $`\{-1,0,1\}`$. An affine space of dimension at most two has at most nine such vectors. Indeed some at most two coordinates are injective on it, by choosing independent rows on its direction space. Thus among the $`U_j`$ there are three, relabeled $`U,V,W`$, for which $`AU/g,AV/g,AW/g`$ are independent integer columns with entries of magnitude at most two. Two rows and just four columns would not suffice. Splitting the full three-bit cube into its first bit and the remaining two gives affine dimension two for the four differences.

## One pyramid for all these triples

Give $`\ell`$ the coefficients $`(2g+1)^i`$ in ambient order starting at $`i=0`$ and let $e$ be the first unit vector. For any nonzero integer vector with entries of magnitude at most $`2g`$, its leading term dominates all smaller ones, so its value under $`\ell`$ has magnitude at least one.

Enumerate all ordered triples $`U,V,W`$ of nonzero integer vectors of support at most $h$ with entries of magnitude at most $`2g`$. Repetitions may stay. Install [the folded polygon](../deep-summand/depth.md#a-folded-lift) for each triple on

```math
U-\frac{\ell(U)}{\ell(W)}W,\qquad
V-\frac{\ell(V)}{\ell(W)}W .
```

The sum lies in $`\ker\ell`$. Add the image of $`[-g-2,g+2]^D`$ under $`z\mapsto z-\ell(z)e`$ and take the pyramid over this base with apex $e$. As in [the pyramid argument](windows.md#installing-every-plane-and-ruling-out-the-apex), the projected box spans the hyperplane and the full pyramid is indecomposable up to homothety and translation.

For any two distinct surviving starting grid points take their difference scaled by $g$, say $u$. A nonzero pulled score kills $u$ and hence ties the apex with $`e-u/\ell(u)`$, an interior point of the box relative to the hyperplane. The score cannot be constant there because $`\ell(u)\ne0`$. So the first nonzero score strictly removes the apex. The chosen pair of corrected directions is annihilated by every pulled score. Its whole polygon survives in the base.

On three terminal coordinates with nonzero minor $H$ of $`(AU/g,AV/g,AW/g)`$, use the price

```math
v(j)=\mathrm{sign}(\det H)\,\mathrm{adj}(H^\top)(6j,-3,0)^\top,\qquad 0\le j\le M
```

and zeros elsewhere. The cofactors have magnitude at most eight. The price kills $`AW`$ and gives $`g|\det H|(6j,-3)`$ on the corrected pair. If all earlier pulled scores were zero, two of the twenty vertices agree on these three coordinates. Their scaled preimage difference is killed by the nonzero pulled price, so the same base argument applies at every probe. The surviving polygon contributes $`3g|\det H|j^2`$ plus convex contributions from all other terms. This proves the claimed bound by the [integer line count](windows.md#integer-probes).

If either radius is unavailable, use the same enumeration with $`h=D`$. Pick four surviving starting grid vertices over the terminal words $`00,10,01,11`$ on two bits with the rest zero. They exist even without a section since $P$ has grid vertices. Use their three differences from the first scaled by $g$ for $`U,V,W`$ respectively. The prices $`6j,-3,-6j+3`$ on those bits and their product annihilate $`AW`$ and give $`g(6j,-3)`$ on the corrected directions. The difference defining $W$ serves also to exclude the apex at the probes.

## Accounting and limits

The box and folds share the homogenizing mass of the pyramid. Separating coefficients and corrected directions take $`O(D\log(2g))`$ bits per entry. A sparse readout uses $`O(D+J(h+p))`$ terms with shared doublings for the fold constants, paying an extra $`O(\log(2+D+p+J))`$ bits per index. Enumeration and printing take polynomial time in these description bounds and the parameters. These are deterministic setup costs for the addition alone. The grid, degree and weight tests are premises on the geometry. They are never imposed on the unknown auxiliary variables of the supplied lifts.

An arbitrary starting surjection need not come with a low-degree section, or with any known short cover by such sections. An uncontrolled denominator can destroy the polynomial bound. The result does not convert a general small lift to a shallow support computation. Even an indecomposable common pyramid can be removed whole in a redesign.

Run `python3 -B sections.py` here with [windows.py](windows.py) and [the path witness functions](../face-transfer/paths.py) at `7cecdb211e36eaa20dd5b92ace30cbc71a817810`. [The checks](sections.py) test all 6561 functions on three bits with values in the half grid, the eight-word rank failure, and 24 rectangles with mixed rows and additional half-grid coordinates. These include genuine duplicate-bit fixing faces and abstract tables with no exposure claim. They check the corrected directions and integer probes. The spectral estimate, rank argument, universal quantifiers and lift proof remain human arguments.
