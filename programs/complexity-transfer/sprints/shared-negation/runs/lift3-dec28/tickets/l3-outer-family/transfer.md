# One output on both full closures

Keep the [fixed comparison](../../../../SPRINT.md#one-fixed-comparison) at `c060812c806717c8acbca153a2de1d39121b3dfc` and [exactly the middle promise (1)](obstruction.md#statement-and-quantifiers) at the specified $`M=16P`$, $`h=g`$, $`m=M+2g`$ and growing integral $`16\le g\le\ell=\log_2 P`$. Freeze the labelled ordered split graph, matching, split trees, requests, constants and first-core singleton charge of Lift2 before the circuit. Use $`P=16v`$ ports at order $v$. All circuits are deterministic nonuniform. Include each unary NOT, including an input complement if used, in the same physical convention as [the positive charge](price.md). Zero error on the full promise is required. The gap is free.

## Shared selector and witnesses

Use [the port columns](../l3-interfaces/columns.md#the-forced-vector) at `f710864360bdd4f45e268026587e9a4e263757d2`. Take the matrix $A$ with column $`c_i e_*+\sum_{e\ni i} e_{e,z_e}`$ at star $z$ of vertex $i$, and target $`e_*`$. A coherent assignment contributes both ends at the same address of every edge. Its row of columns sums to the target by the single charge, so every superset accepts. On a covering word take the functional with value one at the target and the common two-entry tables on address coordinates. Each enabled column is killed by the parity equation, also on every subset, so the entire negative closure rejects.

For raw count $x$ define

```math
  D=1+\lfloor P/g\rfloor,\qquad k=\lceil\log_2 D\rceil,\qquad
  j=\lfloor x/g\rfloor,\qquad p=P-gj .
```

Compute all thresholds of the raw weight in $`O(P^2)`$ positive gates by the prefix recurrence for whether a further permission raises the count to a given threshold. Use $`2^k`$ leaves for the quotient, treating padded midpoints past the last possible index as false. With $l$ parents at a level, AND each active flag with its midpoint threshold $`[x\ge g j_{\rm mid}]`$. OR the $l$ results. The unique active parent's comparison is the next binary digit of $j$. Negate that bit once and use both signs to form all children. This costs at most $`l+(l-1)+1+2l=4l`$ gates per level. The unique live leaf enables exactly the first $p$ padding columns by shared initial-segment ORs on leaf indices. The actual ordered NOT-input word is binary $j$ including leading zeros. No other NOT is used. Thus

```math
       x+p=P+(x\bmod g),\qquad k=\ell-\log_2 g+O(1).                \qquad (21)
```

## Using only promise (1)

Apply the [pinned middle conversion](../../reports/2026-12-29-044629-masks.md#from-the-raw-word-to-two-intervals) at `1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2`. This is also the [earlier two-grid calculation](../l3-priced-ties/transfer.md#how-the-original-reduction-preserves-the-promise) at `3360f8fd0728743eb8c1719fd08db7f99eb595ee`. The following checks specify exactly where (19) is used.

Take $`A_*=\mathrm{diag}(A,I_P)`$, target $`(e_*,0)`$, with the first $p$ new units enabled. Call this set including the raw input $U$, write $`y=|U|`$, $`r=\mathrm{rank}((A_*)_U)`$, $`R_A=\mathrm{rank}(A)`$. The extra coefficients are forced to zero in any solution. The kernel on $U$ has dimension $`d_0=y-r`$, and the row space supported on the complement has dimension $`d_1=R_A+P-r`$ by projection. Ranks are used in analysis only.

For guesses $`q=0,g,\ldots,g\lfloor P/g\rfloor`$ put $`T_q=R_A+q+2g`$. On the complementary mask use a matrix with kernel the full row space of $`A_*`$, append $j'$ fair rows with right side the first unit and use zero on the original rows. Use indices $`j'=R_A+2g,R_A+3g,\ldots`$ through $`2P`$. Vote separately at each index. Take the suffix OR through the indices $`j'\ge T_q`$, empty if necessary. Dualize the whole positive construction including votes and constants by swapping AND and OR and interchanging constants. On $U$ this gives the complement of the suffix OR on the complement, called the guard. On the target side append $`l=(q-g)_+`$ fair rows to $`A_*`$ with right side zero after the original target.

* On feasibility take $`q=g\lfloor(P-r)_+/g\rfloor`$. Then $`d_1\le T_q-g`$ and $`q\le d_0\lt q+2g`$. For a nonempty suffix, failure of injection through row $`T_q-1`$ costs at most $`2^{1-g}`$ and hitting the specified unit through $`T_q`$ costs at most $`2^{-g}`$ by counting vectors. Thus the complementary tests there should reject at nullity zero. On the target, the appended rows are vacuous or attain all $l$ bits on the supported kernel, except with probability at most $`2^{-g}`$ by counting functionals. Adjust the witness in this kernel, leaving nullity below $`3g`$.
* On infeasibility consider **every** guess. If $`d_1\ge T_q+g`$, the last complementary grid point through $`d_1-g`$ lies in the suffix. Surjectivity fails with probability at most $`2^{-g}`$, so a hit with nullity in $`[g,2g)`$ forces guard failure after correct voting. Otherwise $`d_0\lt q+4g`$ and $`d_0-l\lt5g`$. The expected homogeneous count $`1+(2^{d_0}-1)2^{-l}`$ bounds the chance of nullity above $`6g`$ by $`2^{1-g}`$. The extra equations cannot make the target feasible. This covers the entire ambiguous guard range.

Each required test has enabled size in $`[a,a+g)`$ for $`a=P`$ or $`P-g+1`$. Add $g$ enabled zero-bottom columns and $`K=M-a-g`$ enabled top units. Give independent fair top parts to the other columns and mark. The units absorb arbitrary top parts. Count enters $`[M,M+g)`$, nullity increases by exactly $g$ into $`[g,7g]`$ on the required trials. A uniform map to $m$ rows preserves the enabled span together with the target except with probability at most $`2^{-g}`$ by dimension at most $`M+g`$. Supply $`J=2M-2P-g-K`$ independent disabled filler columns.

For the global tests, the units lose independence with probability at most $`2^{K-m}`$. Given the projection with independent unit images, in adapted coordinates all remaining top parts are still independent uniform, including that of the mark. Apply [the same three estimates](obstruction.md#verification-of-the-large-matrix) with $`m-K=a+3g\le P+3g`$ and $`m-K-J=-M+2P+3g`$. This gives the required full rank, both support bounds above $`M/32`$ and rank at least $`\min(m,|J'|)-P-3g-\lceil3\sqrt M\rceil`$ on every augmented subset $`J'`$, except for exponentially small probability after conditioning. Hardwire a constant on a globally invalid draw. Thus conversion has error at most $`3\cdot2^{-g}`$ per required word. There is no validity test, rank, basis, weight or sign advice at the supplier input.

Per required index and fixed mask the combined error is at most $`8\cdot2^{-g}`$. The least odd $`H\ge16P/g`$ independent trials give error at most $`2^H(8\cdot2^{-g})^{H/2}\le2^{-4P}`$. Union over $`2^P`$ words and $`O(D)`$ indices fixes all choices. AND each dual guard with its target majority and OR the results. The $`O(D)`$ positive majorities each cost $`O(D^2)`$, and all suffixes share their gates. With the **whole** supplier size $`S=S(2M,g)`$ from (19), including every repetition,

```math
 \begin{aligned}
 S&\le P^{7/2}2^{g+O(\sqrt\ell)}\le P^{9/2+o(1)}=O(M^6),\\[0pt]
 O(D^2(S+1)+D^3+P^2)
    &\le P^{11/2}2^{g+O(\sqrt\ell)}/g^2+O(P^3)
      \le P^{13/2+o(1)}=o(P^8).                                    \qquad (22)
 \end{aligned}
```

Replacing (19) with just the first option of (20) gives at most $`P^{7+o(1)}`$ through the grid. Even $`S=o(P^6g^2)`$ would suffice. The strict margins absorb all constants at the literal cap.

## Direct placement and endpoints

For the arbitrary-nullity extension of (19), replace the new units by $P$ zero columns and use one supplier on $`2P`$ columns at interval start $P$. This preserves membership. It is outside (1), for instance the empty negative mask gives padded nullity $P$ and the coherent row of weight $v$ has at least $`P-v`$ active zeros. Including (21), the joint price here is at most

```math
                  P^{7/2}2^{g+O(\sqrt\ell)}+O(P^2).                   \qquad (23)
```

For $`g=\lfloor c\ell\rfloor`$, $`0\lt c\le1`$ fixed, the exponents in (22) and (23) are at most $`11/2+c+o(1)`$ and $`7/2+c+o(1)`$ respectively. For each fixed degree above the corresponding baseline choose $c$ strictly smaller than the degree slack. This gives $`\ell-L+O(1)`$ NOTs with $`L=\log_2\ell`$. At eight this includes the entire specified logarithmic range. Width $`\Theta(\sqrt\ell)`$ gives $`\ell-L/2+O(1)`$, and any slower divergence saves $`\log_2 g-O(1)`$ at the same fixed degrees. These are all-order consequences of the candidate, without a degree depending on a desired saving. They do not attain degree $`7/2`$ itself.

A separate implementation already escapes the small-family restriction. The [review of coded single-position exchanges](../l3-review-sharing/review.md#direct-receiver-and-literal-caps) at `32caac989876363cf7284d1ffa17d79a2432ab55` covers the construction at `29430da2b56417c05437786e7d5366bf33cabd8d`, with direct price $`P^{15/4}2^{g+O(\ell/\log_2\ell)}`$ and the same selector. It uses order $`n/s`$ trials at its own block scale. Even the [reviewed full-image method](../l3-review-width/review.md#separate-full-decision-and-cap-checks) at `799403e877bde559ed06c6eb1d52d21765f54b8e` gives $`P^4 2^{g+O(\sqrt\ell)}`$ directly without the blocked outer certificate.

Keep [the three lower inputs](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) of induced packing at the prescribed scales, full Index lifting at $`2^{32784}`$ and connected odd rational Tseitin degree. Under them the lower comparison at eight is $`\ell-L-O(1)`$. The reviewed upper already precludes either $`\ell-L/2-O(1)`$ or $`\ell-O(1)`$ as a universal lower there. No lower premise is needed for the upper side.

The new savings in (14) and (18) are in repetitions, with different requirements. Neither supplies any new NOT savings, even on a subsequence. A promise restricted to a subsequence would give the corresponding upper result only there. A host-specific method might avoid the constructed matrix, and a guarantee only for the padded host images could suffice directly. The one-matrix obstruction is to a universal certificate for (1), with no conclusion that this matrix must occur inside any particular receiver.
