# What one path can expose about a repeated pair

**Density · intermediate hand argument.** Fix $`m=2^w`$ positions, word width $`b=2w`$, alphabet size $`Q=m^2`$ and $`P=\binom m2`$. Let $U$ be the law of independent uniform words and $D$ the event of distinctness. Write $`p=U(D)`$. For pair $e$ let $`H_e`$ be its equality subspace and $`V_e`$ the uniform law on it. The planted experiment first chooses $e$ uniformly and then samples $`V_e`$. Other coincidences are allowed.

Fix a seed, so all bit trees are deterministic. Count each distinct nonaffine output once up to complement. Use $W$ for this count. The decoder may also see any affine outputs. Suppose the set $A$ of accepted lists satisfies $`A\subseteq D`$, $`U(A)=p(1-\alpha)\gt0`$, and at most $K$ images occur there.

## An exposure bound

Write $`L_e=H_e^\perp`$, the space of linear forms that put the same mask on the two words of $e$ and vanish elsewhere. A subspace $S$ of dimension $d$ in the dual meets at most $`\binom{d+1}2`$ such spaces nontrivially. Indeed, draw all such edges and take a spanning forest. Choose one nonzero form in $`S\cap L_e`$ per forest edge. These forms are linearly independent by deleting leaves, since the coordinate block at a leaf appears on just one edge. The forest therefore has at most $d$ edges. A component with $j$ forest edges contributes at most $`\binom{j+1}2`$ edges to the graph. Summing proves the bound.

For a parity tree of depth $r$, mark a path for $e$ as soon as the linear parts of its queries span a space meeting $`L_e`$ nontrivially. On a path avoiding this event, the affine system defining the leaf has exactly the same probability under $U$ and $`V_e`$. Indeed, restriction to $`H_e`$ preserves the rank of those rows. Constants and dependent queries cause no problem, since the set of possible linear answer vectors is unchanged. This equality on each unmarked leaf gives equal total marked masses under the two laws. The total variation distance of the path laws is at most the marked mass. Averaging first over the uniform-input paths and using the forest bound gives

```math
\frac1P\sum_e \left\Vert
\mathcal L_{V_e}(\mathrm{path})-\mathcal L_U(\mathrm{path})
\right\Vert_{\mathrm{TV}}
\le\frac{\binom{r+1}2}{P}.\qquad (1)
```

For $W$ trees, the chance that **some individual tree** is marked in the planted experiment is at most $`W\binom{r+1}2/P`$. Independence between trees is unnecessary. For a *prescribed* $e$ this can fail completely. The first query can already ask for one bit difference on that pair.

## Consequences and scope

The affine outputs have joint rank $`a\le\log_2(K/U(A))`$. Indeed every affine image has probability $`2^{-a}`$ and the accepted inputs occupy at most $K$ such images. They can all be supplied by $a$ parity queries. Suppose a decision derived from the seed and the outputs inspects at most $q$ of the nonaffine bits, adaptively, with affine outputs free. Apply (1) to the concatenated tree, since the full decision must always reject under planting. Then

```math
\binom{a+qr+1}2\ge P\, U(A).\qquad (2)
```

Taking $`q=W`$ and a seed with $`\alpha\le m^{-3}`$ gives $`W=\Omega(m/w)`$ for $`K\le2^{w^4}`$ and $`r=2w-1`$. This only uses the conditional average under uniform distinct lists. A seed exists by averaging the pointwise guarantee and excluding the null union of all false acceptances on the finite domain.

A stronger result applies if each rejected collision has a local certificate among a fixed collection of $B$ tests. Each test reads at most $q$ output functions, possibly adaptively, plus the affine outputs. Suppose every test returns zero on every accepted image. If on each collision at least one test returns one, a union bound and (1) give

```math
1\le B\left(1-U(A)+\frac{\binom{a+qr+1}2}P\right).
```

This last inequality alone is weak because the baseline law already has many collisions. Instead compare against **distinct** inputs on paths whose span misses the planted edge. This works when the planted input has a unique collision and the path has no other forced equality. The next calculation gives the quantitative version.

## Restriction to unique collisions

Write $`D_e`$ for the lists with just the one repeated pair $e$. On a leaf cell $C$ of codimension $d$, collect a set $S$ of at most $`2d`$ **positions** as follows. Start with no positions. Project the span of the defining rows onto the remaining coordinate blocks. While this projection has a nonzero vector supported on at most two remaining positions, move those positions to $S$. Each move decreases the projected rank by at least one. No assumption on the supports of the original queries is needed.

Condition within $C$ on any feasible labels on $S$. The remaining variables are uniform on the residual affine space, whose constraint rows are precisely the projected span. Every one or two remaining words are jointly uniform, as no nonzero constraint is supported on just those words. Hence if the labels in $S$ are distinct, any pair with an endpoint outside $S$ agrees with probability $`1/Q`$, and a union bound gives conditional probability at least $`1-P/Q\ge1/2`$ of distinctness. For any $e$ with an endpoint outside $S$, membership in $`D_e`$ requires distinct labels in $S$ as well as equality on $e$. Therefore

```math
V_e(C\cap D_e)=Q\,U(C\cap D_e)\le 2U(C\cap D).\qquad (3)
```

For the exceptional pairs inside $S$, the needed averaging is over **planted** paths. If the path is unmarked, $`V_e(C)=U(C)`$, so averaging over $e$ charges at most $`\binom{2d}2/P`$ for those exceptional pairs. The entire marked mass is controlled separately by (1)'s proof. Consequently for any event $E$ determined by a tree of depth $h$,

```math
\frac1P\sum_e V_e(E\cap D_e)
\le 2 U(E\cap D)
+\frac{\binom{h+1}2+\binom{2h}2}{P}.\qquad (4)
```

The average on the left for the whole space equals the distinctness probability for $`m-1`$ words, at least $`1/2`$. Applying (4) to the certificates with $`h=a+qr`$ yields

```math
\frac12\le B\left(2p\alpha+
\frac{\binom{h+1}2+\binom{2h}2}{P}\right).\qquad (5)
```

For $`\alpha\le m^{-3}`$ and $`q=m^{o(1)}`$ this forces $`B\ge m^{2-o(1)}`$ when $`a,r`$ are polynomial in $w$. In particular if one test per nonaffine output suffices, even with that entire affine sketch, this forces the requested width. Each test may use a different decision rule and several output bits.

## Why the decoder matters

For an arbitrary decoder, there need not be a small **family** of local tests. A query of a parity on the first word and a query of the same parity on the second word each have identical laws under $U$ and under planting this pair. Together their answers determine a parity of the difference, constant after planting. Even the two individual paths are unmarked. Disagreement with one common output has an immediate test per bit. Disagreement with every string in a large allowed set can require comparisons across many bits. Equations (1) and (5) do not allow adding individual exposure probabilities to bound arbitrary joint decisions.

The support count is for the map fixed at a seed. Different nonaffine functions require different output gates even if complements and fan-out are free. The $`n^2`$ De Morgan decision slice at polynomial length has at most $`2^{O(w^2\log(w+2))}`$ yes tables by a gate listing, so the same $K$ bound applies eventually. None of the gate counts here can be imposed on a circuit redesigned to compute only the composite decision.
