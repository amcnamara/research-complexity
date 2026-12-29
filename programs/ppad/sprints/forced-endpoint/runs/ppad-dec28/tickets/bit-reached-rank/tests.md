# What the reached entries can certify

Companion to [the unrestricted one-trit bound](proof.md). Use its exact model, costs and graph. The first test concerns **actual completion rank** at a specified matching. The second works simultaneously for **all cuts and all transcripts** and limits methods that need a fully reached rectangle. The last bound allows arbitrary probes but restricts the completion. Logarithms are base two.

## A balanced probe really saves rank

Pin a crossing matching of size $k$, with its masks all on and everything else fixed as in [the cut restriction](proof.md#restriction-after-choosing-the-transcript). The bit here is equality of $k$-bit words. Use one trit

```math
q(x,y)=\sum_{i=1}^k (x_i\oplus y_i)\pmod 3.
```

This uses $k$ disjoint pairs of records. Its mixed matrix over $`\mathbb F_3`$ is the identity since $`-2=1`$ there. All diagonals give zero. For each fixed $x$, the three class sizes differ by at most one. Indeed for a primitive complex cube root $`\omega`$, their Fourier coefficient at frequency one is $`(1+\omega)^k`$ of absolute value one. Inverting gives each count within $`2/3`$ of $`2^k/3`$.

The other two responses have target zero. On the zero response the prescribed entries are the diagonal ones and zeros at every positive distance divisible by three. Write $`s=\lfloor k/3\rfloor`$. There are binary coefficients $`c_0,\ldots,c_s`$ such that

```math
F(w)=\sum_{j=0}^{s}c_j\binom wj\pmod 2,\qquad
F(3i)=[i=0]\quad (0\le i\le s).
```

Indeed the rows of the interpolation matrix are the coefficients of $`(1+T)^{3i}`$ modulo $`T^{s+1}`$. Write these polynomials as $`(1+U)^i`$ with $`U=(1+T)^3-1=T+T^2+T^3`$. The ordinary Pascal change of basis and the substitution of $U$ are both triangular with diagonal one. Thus the interpolation works for all $k$.

Complete by $`R(x,y)=F(|x\oplus y|)`$. Each binomial coefficient on a weight is an elementary symmetric function of the bits, here $`x_i+y_i`$ over $`\mathbb F_2`$. The total binary degree is at most $s$. In each monomial either the row degree or the column degree is at most $`\lfloor s/2\rfloor`$. Group short row monomials, then group the remaining terms by short column monomials. Consequently, with $`H_2`$ the binary entropy,

```math
2^{\lfloor k/3\rfloor}
\ \le\ \min_R\mathrm{rank}_2(R)
\ \le\ 2\sum_{j=0}^{\lfloor s/2\rfloor}\binom kj
\ \le\ 2^{H_2(1/6)k+1}.
```

The lower bound uses words constant within triples with the leftover bits zero. Every distance among them is divisible by three. For the entropy bound, sum the binomial probabilities at parameter $`1/6`$ and lower bound each weight factor through $`k/6`$ by $`2^{-kH_2(1/6)}`$.

Thus $`\log D\ge k-o(k)`$ cannot follow from this reached set, even at depth one and even if every diagonal survives. The upper exponent coefficient is about 0.6501. The completion can be implemented on the pinned problem by factoring it at the mandatory cut, building each side by balanced binary subdivision, passing one-hot word indices below the two side roots, then looking up their factors. The other bonds are at most $`2^{\lceil k/2\rceil}`$. Pinned inputs can be ignored by constant tensors. This still costs exponential space. On the whole domain the face table can always be extended by arbitrary correct values elsewhere, without a corresponding upper bound on the rank of the extension. The example does not give sublinear depth at polynomial bond.

The modular intersection constructions in [Lubetzky and Stav, Section 2.3, especially Observation 2.4](https://arxiv.org/pdf/0806.1919v1#page=8) also exploit binomial coefficients over different fields. Here the prescribed entries come from one Hamming distance trit on the entire Boolean cube. Invertibility on the progression and the completion above were derived directly.

## No large fully reached rectangles across any cut

The [previous counting obstruction](../bit-ternary-tests/tests.md#how-far-the-disjoint-blocks-can-go) at `a34a57f52c2a23aeea7aa1a7c23c9fe5da57fadd` bounds the number of independently flippable disjoint blocks at a specified matching by $`O(\sqrt{L\log L})`$ for $`L=k/t\ge2`$. First remove the disjointness condition.

At a fixed matched cut ask $t$ independent trits $`x^\top B_j(y-x)`$ with independent uniform ternary matrices. These cost at most $`2tk^2`$ pair occurrences and preserve every diagonal on the zero path. For a set $A$ with $`A\times A`$ fully reached, the span $U$ of differences in $A$ obeys $`B_j(U,U)=0`$ for every $j$, by subtracting opposite corners. A fixed $h$-space satisfies this with probability $`3^{-th^2}`$ by extending a basis and inspecting its leading square of coefficients. There are at most

```math
\prod_{i=0}^{h-1}\frac{3^k-3^i}{3^h-3^i}\ \le\ 2\cdot 3^{h(k-h)}
```

such subspaces before imposing the constraints. Count ordered bases, then use $`\prod_{i=1}^h(1-3^{-i})\ge1-\sum_{i=1}^h3^{-i}\ge1/2`$. With $`h=\lfloor k/(t+1)\rfloor+1`$ the union bound is below one. Projecting an affine space injectively to pivot coordinates shows that one system limits every such $A$ to $`2^{\lfloor k/(t+1)\rfloor}`$ Boolean words. At just two trits, the full-coset charge $`3^c`$ of [the label bound](proof.md#a-label-for-each-diagonal-word) can therefore exceed $`2^k`$ for every available $U$. This does not estimate the actual completion rank from above.

**Simultaneous version.** On the fixed wiring let $`b_0=8m`$ be the number of raw truth bits across both maps. Set

```math
p=\lceil\log b_0\rceil,\qquad t=\lceil b_0/p\rceil,\qquad h=p+2 .
```

There are $`t=o(r)`$ nonadaptive trits for which every constant-transcript rectangle at **every** raw bit partition has smaller side of size at most $`2^{h-1}\le4b_0`$. In the fixed-wiring universe this includes rectangles whose rows and columns vary masks, data or any other truth-table bits. The bound holds before imposing the endpoint promise.

For each trit take a homogeneous quadratic in the $`b_0`$ bits with an independent uniform ternary coefficient for every unordered pair of distinct bits. Each product uses a pair of records. For two bits of one record ignore the second record argument. This costs at most $`t\binom{b_0}2`$ pair evaluations. The random choice is for existence. After fixing the coefficients the control is deterministic.

At a partition with $u$ truth bits against $v$ truth bits, $`u+v=b_0`$, the mixed matrix in each trit is uniform and independent of the others. All name bits are fixed. If a rectangle has more than $`2^{h-1}`$ distinct words on each side, both difference spans contain an $h$-space. For any chosen pair of such spaces all $t$ mixed matrices must vanish between them, by the four-corner identity. This costs probability $`3^{-th^2}`$ as before, using separate bases on the two sides. Bound the number of choices of the two spaces just by lists of generators, at most $`3^{h(u+v)}`$. The union bound over even the choice of partition is at most

```math
2^{b_0}3^{hb_0-th^2}
\le 2^{b_0}3^{-2hb_0/p}\lt1.
```

There is no union over the base points, responses, trees, restrictions or permutations. All of those would still require the same vanishing between some pair of difference spaces. A rectangle after pinning bits embeds in the original partition. In particular even a triangular array requiring every entry strictly above the diagonal to be reached has order at most $`2\cdot 2^{h-1}+1`$, by taking the upper-right rectangle.

This applies to the **entire family of legal leaf choices**. The probes can precede any full truth-table representation with unrestricted bond. On their zero path, every matching extracted as in [the main proof](proof.md#restriction-after-choosing-the-transcript) still has a mask with at least $`2^{k-4t}=2^{k-o(k)}`$ reached diagonal words. Nevertheless no proof extracting a single fully reached identity square can force superpolynomial rank at this depth. The counting argument gives no cheap completion. Any proof that the same systems force superpolynomial bond would have to use additional structure, for instance simultaneous constraints on partially specified submatrices.

## Arbitrary probes with distance profiles that vary by row

Return to the [post-transcript matching](proof.md#restriction-after-choosing-the-transcript) and its set $S$ of reached diagonals. Suppose there is a **common** set $I$ of $`b\ge\delta k`$ active coordinates, for fixed $`\delta\gt0`$, with the following property. For each $`x\in S`$, the completed row on columns agreeing with $x$ outside $I$ depends only on the distance from $x$ inside $I$. The distance function can be chosen separately for every row and can take arbitrary values on layers missed by the transcript. There is no restriction on the probe matrices.

Under this hypothesis polynomial bond forces $`t=\Omega(r)`$. More quantitatively, along any sequence $`t=o(k)`$,

```math
\log D=\Omega_\delta\left(\frac{k\log(2+t)}{1+t}\right).
```

First fix the outside data on both sides to retain at least $`2^{b-4\ell}`$ diagonal words by averaging. Keep **all** $b$-bit columns. The matrix still has binary rank at most $D$. For each retained word $x$, write the row as

```math
R_x(y)=F_x(|x\oplus y|),\qquad
F_x(w)=\sum_{j=0}^{d_x} c_j(x)\binom wj\pmod2,\qquad c_{d_x}(x)=1.
```

Ordinary Pascal interpolation at weights zero through $b$ gives a unique expansion. The row is nonzero because $`F_x(0)=1`$.

### Every row needs high degree

Take $H$ the least power of three strictly above $`4\ell`$ and $L$ the least power of two strictly above $`d_x`$. If $`b\ge LH+H-1`$, then a column at distance $`LH`$ from this row must be reached. To see this, allow differences $`z=x\oplus y`$ on just $`LH+H-1`$ coordinates. The transcript indicator is a ternary polynomial in $z$ of degree at most $`4\ell`$ and constant term one, since toggling relative to fixed $x$ is affine. Sum it on the layer of weight $`LH`$. A multilinear monomial of size $`i\lt H`$ contributes its coefficient times

```math
\binom{LH+H-1-i}{H-1}\equiv [i=0]\pmod 3 .
```

This follows by the low base-three digits in Lucas's theorem, or by extracting the coefficient of $`T^{H-1}`$ in $`(1+T^H)^L(1+T)^{H-1-i}`$. The sum is one, so a reached column exists on the layer. This implication is also a special case of [Srinivasan and Venkitesh, Theorem 1.5](https://arxiv.org/pdf/2111.05445#page=3) on the finite-degree closure of one layer. It needs no symmetry of the ternary polynomial.

Yet $`F_x(LH)=F_x(0)=1`$ by the binary coefficient identity $`(1+T)^{LH}=(1+T^L)^H`$. Every reached entry on this positive layer must be zero. Hence $`b+1\lt (L+1)H`$ and

```math
d_x+1\gt\frac{b+1}{9(4\ell+1)}
```

by $`H\le3(4\ell+1)`$ and $`L+1\le3(d_x+1)`$.

### Eliminate the lower coefficients by pairs

Keep a most frequent value $d$ of $`d_x`$, leaving at least $`2^{b-4\ell}/(b+1)`$ rows. For any $`s\le d/2`$ and any $s$ disjoint pairs $`(u_i,v_i)`$ of positions, the column span of this submatrix contains the vector

```math
x\longmapsto\prod_{i=1}^s(x_{u_i}+x_{v_i}) .
```

Indeed, every column of coefficients of a fixed multilinear monomial in $y$ is a binary linear combination of evaluation columns by Boolean interpolation. For $`y^T=\prod_{i\in T}y_i`$, that coefficient in row $x$ equals

```math
\sum_{\substack{A\cap T=\varnothing\\ |A|\le d-|T|}}
c_{|T|+|A|}(x)\prod_{i\in A}x_i
```

by expanding the elementary symmetric functions of $`x_i+y_i`$. Choose any $`d-2s`$ fixed positions outside the pairs. Sum these coefficient columns over the $`2^s`$ ways of taking $T$ to be those fixed positions and one position per pair. A contributing $A$ has size at most $s$. If it misses a pair it cancels by the two choices there. The only survivors take exactly one position per pair, have a unique compatible $T$ and use $`c_d(x)=1`$. This proves the claim, even when all the lower coefficients vary freely across rows.

### From parity products to rank

Use $`m_0=\lfloor b/2\rfloor`$ fixed disjoint pairs and map each retained word to its $`m_0`$ pair parities. Each image has at most $`2^{b-m_0}`$ preimages, leaving at least $`2^{m_0-4\ell}/(b+1)`$ distinct patterns. When $`t=o(k)`$, some $`v=\lfloor m_0/4\rfloor`$ positions realize all $`2^v`$ patterns by the Sauer–Shelah bound. For completeness, any Boolean family shatters at least as many subsets of coordinates as it has words. Split on the last position and induct on the union and intersection of the two projected families. Sets shattered by the union are shattered without the last position, and those shattered by the intersection are shattered with it adjoined. The two sizes add to the original size. Here $`\sum_{i\lt v}\binom{m_0}{i}\le2^{H_2(1/4)m_0}`$ is smaller than the pattern count for large $k$.

The products on all $s$-subsets of these $v$ positions are independent for $`s\le\min(v,d/2)`$. Evaluate them on patterns of weight $s$ on the shattered positions to obtain the identity. This is a matrix of **linear combinations of columns**. The corresponding inputs need not be fully reached. Thus $`D\ge\binom vs`$. For $`t=o(k)`$ the degree estimate allows $`s=\lfloor c b/(1+t)\rfloor`$ for a sufficiently small absolute $`c\gt0`$, with $`s\le v/2`$. Using $`\binom vs\ge(v/s)^s`$ gives the displayed price. It exceeds every fixed multiple of $`\log k`$ in the exponent, by splitting at $`t=\sqrt k`$. A sequence violating linear depth would have a subsequence of this kind.

The symmetry assumption is substantive. For instance, a single probe asking whether the first pair differs sends its agreeing pairs to zero and every other pair to one. The zero leaf must give one on each diagonal and zero on all other agreeing pairs. It can independently fill the disagreeing entries with ones, giving different values at distance one in the same row. Averaging the tree over coordinate permutations need not preserve a ternary path, and division by the group order is unavailable in characteristic two.

## Verification, comparisons and what remains

I produced the earlier common-tree, paired-feature and ternary-test arguments. Before comparisons I predicted exponential minimum rank for one balanced trit and possible failure of any constant multiplicative rank loss per probe. Partitioning the words into classes with all distinct pairs off-path would have given a cheap diagonal-block completion. For the distance probe the triple construction already forces exponentially many classes, so the smaller upper bound instead uses interpolation. The prediction, the derivations here and the checks below are from the same producer.

[Layers.lean](Layers.lean) proves the ternary single-layer statement in `reachedLayer` for a multilinear presentation and the binary recurrence in `repeatProfile`. It also checks the individual binomial identities `binary` and `layerWeight`. All reports use only `propext`, `Classical.choice` and `Quot.sound`. The counting ceilings, Pascal substitution, degree grouping, elimination of lower coefficients, shattering and asymptotics are hand arguments. See [the main proof](proof.md#verification-and-attribution) for the subspace and completion formalization. Run these checks from the same checkout.

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-reached-rank
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Layers.lean")
python3 -B "$ticket/audit.py"
node graph/github_math.cjs "$ticket/proof.md" "$ticket/tests.md"
```

[The finite checks](audit.py) use only Python's standard library.

* Across all 81 two-site mixed matrices with the shift $`x^\top B(y-x)`$, 7,521 fillings of the free cells obeyed the occupied-class bound. The counts of matrices whose minimum rank was two, three or four were 10, 64 and 7 respectively.
* Direct binary elimination verified the interpolation system for every $`0\le s\le100`$. On 12 sites, the three class sizes per row were 1,366, 1,365 and 1,365. The binary rank of the zero-response indicator was 2,048. The interpolated completion had rank 92, below the proved upper bound of 158. The test also covers seven smaller widths. These are ranks of specific matrices.
* The replay checked 25 pairs of powers and 24,324 parity product identities for degrees through eight, varying the lower coefficients with the row.
* In a separate eight-bit example with four trits, 59,136 partition and direction-pair checks rule out a constant-response rectangle having two independent differences on each side. For each pair on the smaller side the common kernel on the other side has dimension below two. The asymptotic proof uses its own union bound.

Program and cumulative semantic searches covered characteristic-dependent rank, completion rank, bilinear isotropy, asymmetry and modular intersection. The history index indicated possible staleness. The academic comparison used arXiv 316 with updates through 25 December 2026, S2AG CS dated 10 November 2026 and Crossref-to-arXiv from July 2026. Title and reference searches included modular minrank, total isotropy, Hegedűs's lemma and weak modular representation. Citation and reference queries covered arXiv `0806.1919` and its [journal identifier](https://doi.org/10.1109/TIT.2009.2023702), arXiv `1311.0565` and its [journal identifier](https://doi.org/10.1016/j.laa.2013.11.010), and arXiv `2111.05445`. The publication record for the last work remains unresolved here. Preprint and conference coverage for index coding differed and the local citation tables lacked resolved S2AG endpoints for the asymmetry and layer papers. The linked primary statements were checked separately. These gaps leave priority open. No independent review is claimed.

**Decision for sharing.** Retain the linear price when the mixed forms admit a sufficiently large common subspace or when a common linear-size face has row distance profiles. At unrestricted overlap the [earlier depth bound](../bit-ternary-tests/proof.md#depth-and-bond) still applies. A constant-factor rank charge per trit fails even on one balanced test, and extracting larger fully reached rectangles alone cannot settle linear depth. The first missing implication is that for $`t=o(k)`$ the actual binary rank of every completion must exceed $`k^C`$ for each fixed $C$ on some allowed restriction, even for unrelated mixed forms and nonsymmetric rows. A focused next test is the minimum rank of the simultaneous random quadratic example at $`t=\lceil 8m/\lceil\log(8m)\rceil\rceil`$ using the partially specified entries directly. This concerns exact bit representations on the synthetic family. Its explicit Boolean conjunction already has linear formula size. No claim follows for general gate reuse, polynomial-time separation or endpoint search.
