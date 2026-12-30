# Two mixed layers suffice for a subcubic partial product

**BRIDGE · [signed](../../../../../../OBLIGATIONS.md) · author candidate.** Use $`p=m=n\ge2`$ here, so $n$ denotes the order of a square matrix. For $`B\in[0,1]^{n\times n}`$ and any $`Z\in[-1,1]^{n\times n}`$ compute all rows of $T$ subject to the simultaneous requirement

```math
 B_j=q\in\{0,1\}^n\quad\Longrightarrow\quad T_j=q^\top Z . \qquad (1)
```

The other rows are completely arbitrary. The entry bound includes every table of sum norm one and both signs. A single deterministic acyclic graph handles all inputs including ties. Allow real signed affine operations, constants and fanout. Count every physical binary maximum once, including preprocessing. After arbitrary preprocessing of the flags **alone**, the graph below has one parallel layer of maxima, another parallel layer with affine access to all earlier values, then affine outputs.

The count is $`O(n^{2.827})`$ using the real matrix multiplication exponent specified below. Even the elementary seven-product recursion gives a strict power saving over cubic. This answers the question about beating cubic order in this interface. The stronger $`o(n^{5/2})`$ target does not follow from this bound.

## 1. One possible ambiguity per row

Write $`[x]_+=\max(x,0)`$, $`s(x)=\min(1,[x]_+)`$. Prepare

```math
 \tau_j=\min_{1\le a\le n}|2B_{ja}-1|,\qquad
 U_{ja}=\min\{s(n\tau_j-a+1),s(n(2B_{ja}-1))\},\qquad
 Q_{ja}=s(3U_{ja}-1). \qquad (2)
```

When the input bit is at most $`1/2`$, $`U_{ja}=0`$. Otherwise the second argument of the minimum is at least $`s(n\tau_j)`$, so the first one prevails. Only one index in a row can have $`0\lt n\tau_j-a+1\lt1`$. Thus at most one entry per row of $U$ is strictly fractional. All binary rows are preserved in both $U$ and $Q$. This costs $`O(n^2)`$ maxima, with no decisions external to the graph.

Use square blocks of side $b$, padding with zeros to a multiple of $b$ at most $`2n`$. There are $`L=\lceil n/b\rceil`$ groups of $b$ output rows. Within one such group write $`\ell`$ for an inner block, so the left blocks are $`b\times b`$ and the corresponding table strips have $b$ rows and all output columns. Write $i$ for a row within the group, $a$ for a local inner index and $t$ for an output column. Define

```math
 x_\ell=\max_{i,a}\min(U_{i,\ell a},1-U_{i,\ell a}),\qquad
 H_\ell=1-s(8x_\ell-1).
```

At most $b$ of the $`x_\ell`$ are positive within the group. A positive $`H_\ell`$ implies $`x_\ell\lt 1/4`$, so every entry of this block of $Q$ is binary. An amplitude $`x_\ell\le1/8`$ gives $`H_\ell=1`$.

## 2. The only first-layer mixed comparisons

For each group and table entry form

```math
 C_{\ell at}=[Z_{\ell a,t}+H_\ell]_+-[Z_{\ell a,t}-H_\ell]_+-H_\ell,\qquad
 R_{\ell at}=Z_{\ell a,t}-C_{\ell at}. \qquad (3)
```

These are clipping to $`[-H_\ell,H_\ell]`$ and its signed remainder. Each has absolute value at most one. A nonzero remainder anywhere in a strip implies $`x_\ell\gt1/8`$. All downstream uses share the very same two maxima per entry and group, costing $`O(n^3/b)`$. No materialization of a distinct shifted table per output row is needed.

## 3. Fast products with the clipped strips

Apply a square real bilinear matrix product decomposition to each block of $Q$ and each square column block of $C$. We only require correctness on binary left operands, or at a zero right operand. These alternatives cover every case by the choice of $`H_\ell`$.

Here are details of the two-layer accounting. Use $`b=b_0^h`$ for a fixed base decomposition of order $`b_0`$ with $`r_0`$ terms. A leaf of its tensor power calls for a linear combination of left bits times a linear combination $v$ of table entries. If the base has $`s_0`$ distinct nonzero left coefficients over all terms, each coefficient at a leaf is determined by their multiplicities, so has at most $`(h+1)^{s_0}`$ possibilities. In each equal-coefficient group, prepare the count of set bits by a free sum. For each count, starting at $z$ equal to the sum and descending through binary weights $w$ from the largest power of two at most $`b^2`$, set $`f=s(z-w+1)`$ and replace $z$ by $`z-wf`$. On integer counts these give binary digits. All of this is pure flag preprocessing.

For each such digit the second mixed layer reads

```math
 [v+M(2f-1)]_+-[M(2f-1)]_+,
```

taking $M$ strictly larger than the sum norm of the fixed coefficients of $v$. This gives $`fv`$ for binary $f$. It gives zero for **every** $f$ if $`v=0`$. The subtracted hinge may be prepared with the flags. All bounds are exact, including zero and tied comparisons. Sum with weights, scale by the group coefficients and combine leaf answers by the fixed output maps. This is the integer read from [the earlier product, §3](../mf-bridge/proof.md) with a different simultaneous validity guarantee. It costs $`O(b^\rho(1+\log b)^{s_0+1})`$ per triple of blocks, where $`\rho=\log_{b_0} r_0`$. Across all triples the clipped part costs $`O(n^3 b^{\rho-3}(1+\log b)^{s_0+1})`$.

## 4. Repairing the remaining strips in parallel

The second mixed layer must also recover, for every intact row $i$ and every output column $t$,

```math
 \sum_{\ell,a} Q_{i,\ell a}R_{\ell at}. \qquad (4)
```

For a whole group at most $b$ strips can require repair, with positions depending on the flags. We use a fixed family of subsets $`S_1,\ldots,S_K`$ of $`[L]`$ with $`K=O(b^2\log(2L))`$. For every set of at most $b$ indices and any distinguished member, some subset meets the set exactly at that member. To see existence for $`b\ge2`$, include each index independently with probability $`1/b`$. A specified member is isolated from its at most $`b-1`$ peers with probability at least $`1/(4b)`$. A union bound over at most $`(2L)^{b+1}`$ specifications gives the assertion. For $`b=1`$ take the whole set. Fix one family before building the graph. The graph uses no random inputs.

For each $h$ and $`\ell\in S_h`$ prepare

```math
 c_{h\ell}=\min\left\{s(16x_\ell-1),\space
 1-s\left(32\max_{\ell'\in S_h\setminus\{\ell\}}x_{\ell'}\right)\right\},\qquad
 d_\ell=s(32x_\ell-1). \qquad (5)
```

Use zero for empty maxima and zero capacity for nonmembers. Positive capacity implies $`x_\ell\gt1/16`$, with every other member below $`1/32`$. Thus $`d_\ell=1`$ and all other $d$ in that subset vanish. Every strip with a nonzero remainder has some $`c_{h\ell}=1`$, by isolating it among the at most $b$ positive amplitudes. Put

```math
 P_{h\ell}=s\left(\sum_{u=1}^h c_{u\ell}\right),\qquad P_{0\ell}=0 .
```

Form two cutoffs in pure preprocessing for each subset, local row and local inner index, with $`r=h-1,h`$ respectively,

```math
 A^{r}_{hia}=\sum_{\ell\in S_h}
 \min(d_\ell,Q_{i,\ell a},P_{r\ell}).
```

The second layer has affine access to $`V_{hat}=\sum_{\ell\in S_h}R_{\ell at}`$. For each $`h,i,a,t`$ use four maxima giving

```math
 [V_{hat}-A^{h-1}_{hia}]_+-[V_{hat}-A^{h}_{hia}]_+
 -[-V_{hat}-A^{h-1}_{hia}]_++[-V_{hat}-A^{h}_{hia}]_+ . \qquad (6)
```

If no capacity is positive in that subset, the two cutoffs agree and (6) is zero even if the sum contains several large residuals. Otherwise there is one candidate $`\ell`$, and all peers have zero remainders. Then $`V_{hat}=R_{\ell at}`$. For a binary row the cutoffs both vanish when the desired bit is zero, and are exactly $`P_{h-1,\ell},P_{h\ell}`$ when the bit is one. The contributions for that strip telescope, since a step with unchanged prefix contributes zero. For a nonzero remainder the prefix runs from zero to one. Thus the positive reads sum to $`[R_{\ell at}]_+`$ and the negative reads to its negative part before subtraction. Summing (6) gives (4). All transitions use continuous maxima, so simultaneous changes and boundary equalities require no choice of a branch. The same subsets and first-layer values are used for all rows.

## 5. Count and conclusion

For each subset the maxima excluding each member in (5) use linear cost in its size by prefix and suffix maxima. The cutoffs cost at most $`O(L K b^2)`$ per group, even counting each possible membership. Across $L$ groups this is $`O(n^2 K)`$. The four signed reads in (6) cost $`O(L K b^2 n)=O(n^2 b^3\log(2n))`$ overall. This counts physical gates including the preprocessing of the controls. Forming subset sums, recombining clips with residuals and fanout are affine operations.

The intact outputs of the two parts add to (1) by (3). With fixed $`\rho\lt3`$ we have total cost, suppressing only fixed polylogarithmic factors,

```math
 \widetilde O\left(n^2+n^3/b+n^3 b^{\rho-3}+n^2 b^3\right).
```

Round $b$ down to a base power at order $`n^{1/(6-\rho)}`$. The resulting exponent is $`2+3/(6-\rho)`$. With $`\rho=\log_2 7`$ from [Strassen, pp. 354–355](https://doi.org/10.1007/BF02165411), this already beats cubic. For the stated sharper count use a fixed real base with $`\rho\lt2.372`$, as in [the earlier proof, §3](../mf-bridge/proof.md), from [Alman et al., v2 §1 and §3](https://arxiv.org/pdf/2404.16349v2#page=2) and the asymptotic rank characterization. Then $`2+3/(6-\rho)\lt2.827`$, absorbing the polylogarithms. This is the only advanced numerical premise. The construction is nonuniform and makes no assertion about bit costs.

**Convex transfer.** The [charged two-copy reduction, (8)–(11)](../mf-convex/completion.md) uses the weaker sum-norm-one version of (1). Its hypotheses allow arbitrary outputs at other rows. Two copies with the common height substituted for the bias unit, together with $`O(n^2)`$ further comparisons, give a convex positively homogeneous majorant on the full projected price space equal to support in neighborhoods of every mixed test. Both copies count. The wrapper need not have only two mixed layers. Its convex guard can strictly exceed support away from those neighborhoods. This is no all-price identity for the projected or original polytope.

## 6. Checks

[tiles.py](tiles.py) verifies the sign and collision formulas with exact rational arithmetic, including partial use of a subset followed by later steps, simultaneous close amplitudes, both signs, zeros and equality at thresholds. It also implements the two-by-two seven-product version in a graph of order eight with both unit-norm and general bounded tables. The run covered 16,900 signed repair cases and 2,048 intact output coordinates. Run `python3 -B tiles.py` in this directory.

[Windows.lean](Windows.lean) checks the separation and full-capacity inequalities of (5), the zero step and the telescoping signed identity for any finite sequence with the isolated value whenever the prefix advances. All five declarations checked under Lean 4.19 with trust zero and warnings fatal. The only reported axioms were `propext`, `Classical.choice` and `Quot.sound`. The coding construction, rank decomposition, simultaneous validity, size and transfer are hand arguments. No independent verdict is claimed.
