# One table lookup per product in a block multiplication

**TENSOR · parallel author refutation of [equation (1)](../../../../SPRINT.md).** For every integer $`u\ge2`$ there is a fixed dictionary of at most $`u^3`$ real matrices for the entire grid $`\{0,\ldots,u^4-1\}^u`$. Its worst common list length satisfies, asymptotically,

```math
 T(u)\ \le\ O\!\left(u^2\left(\frac{\log\log u}{\log u}\right)^{3-\log_2 7}\right)
 \ =\ o(u^2).
```

[CONSTRUCT](https://github.com/amcnamara/research-complexity/blob/25edad1cd6c1e951330dc872b752f1312f198a32/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-construct/construction.md) published the same rate first. This derivation was recorded independently. See [the reuse test](reuse.md) for the distinct result about **every** alternative decoding and output basis on a supplied dictionary.

The idea is to give the digits of **one** query separate columns. A fast matrix product shares work between those columns and the output coordinates. Its small integer right factors are table addresses. Each matching left factor paired with an address is one fixed linear measurement. No other queries need to arrive.

## Tile and alphabet

Let $`k=2^d`$ be the least power of two with $`k^k\ge u^4`$. Set

```math
 M=k(k-1),\qquad Q=2M+1,\qquad
 g=\lfloor\log_Q u\rfloor,\qquad
 s=7^d\lceil u/k\rceil\lceil u/(kg)\rceil .
```

If $g=0$ skip the formula for $s$ and use the coordinate dictionary. Also use coordinates if $`s+1\gt u^2`$. This fallback stores and reads $`u^2`$ values. Both tests depend only on $u$.

Otherwise write $`a=A b`$, where $`A\in\{0,\ldots,k-1\}^{u\times k}`$ contains the base-$k$ digits, least significant first, and $`b_j=k^j`$ for $`0\le j\lt k`$. This includes $`u^4-1`$ and zero. Put $`X=W^\top`$. Pad the rows of $X$ to a multiple of $k$ and the shared dimension of $X,A$ to a multiple of $kg$ with zeros. Use tiles of $k$ output rows $I$ and $kg$ inner coordinates $J$. For each pair we need

```math
       X_{I,J} A_{J,:} \, b .
```

We sum these vectors over $J$ and concatenate over $I$, dropping padded outputs. The result must be $`W^\top a`$. All the padding is fixed and costs no reading.

## A scalar reading at each leaf

View the two tile factors as $`k\times k`$ arrays of blocks. An entry on the left is a row of length $g$ and an entry on the right is a column of length $g$. The pairing of entries is their dot product. Recursively halve **the arrays**, keeping the inner length $g$ untouched. In each step let the quadrant arrays be $`P,R,S,T`$ on the left and $`E,F,G,H`$ on the right, in row order. Use [Strassen's identity](https://doi.org/10.1007/BF02165411) (1969, pp. 354–355), in this convention

```math
\begin{aligned}
 p_1&=(P+T)(E+H),&p_2&=(S+T)E,\\[0pt]
 p_3&=P(F-H),&p_4&=T(G-E),\\[0pt]
 p_5&=(P+R)H,&p_6&=(S-P)(E+F),\\[0pt]
 p_7&=(R-T)(G+H).
\end{aligned}
```

The output quadrants are

```math
 \begin{pmatrix}
  p_1+p_4-p_5+p_7 & p_3+p_5\\[0pt]
  p_2+p_4 & p_1-p_2+p_3+p_6
 \end{pmatrix}.
```

Expansion gives $`PE+RG,PF+RH,SE+TG,SF+TH`$ in order. This uses bilinearity only, so the different shapes work down to the last pairing. The sum over the $k$ contracted blocks, each with $g$ coordinates, is ordinary multiplication over all $kg$ inner coordinates.

After $d$ steps there are $`7^d`$ leaves per tile. Write $`\ell`$ for a leaf path, $`L_\ell(X_{I,J})`$ for its left row and $`R_\ell(A_{J,:})`$ for its right column. Each expression is linear in its own operand. At each step the right operation adds or subtracts at most two blocks. By induction every coordinate at depth $t$ has absolute value at most $`2^t(k-1)`$. Thus every right leaf lies in $`\{-M,\ldots,M\}^g`$, including signed intermediate values.

**Dictionary.** For each $`I,J,\ell`$ and each $`h\in\{-M,\ldots,M\}^g`$ store the scalar

```math
       \langle D_{I,J,\ell,h}, W\rangle=L_\ell(X_{I,J})h .
```

Explicitly the entry of $D$ at $`(p,q)`$ is the right side with $W$ set to the matrix unit at $`(p,q)`$, including the transpose and padding. This defines the entire dictionary before $a$ and $W$. Repeated or zero matrices may keep their labels.

**Selection.** For each $`I,J,\ell`$ read just the label with $`h=R_\ell(A_{J,:})`$. Selection uses $a$ alone. Every leaf for every tile is charged once in a single list.

**Decoding.** Let $`C_\ell`$ be the $`k\times k`$ output obtained by applying the quadrant recombinations to unit value at this leaf and zero at all other leaves of a tile. Let $`U_I`$ insert a tile vector into its output rows and discard any padding. Multiply the selected scalar by $`v_{I,\ell}=U_I C_\ell b`$ and sum. These vectors are fixed. By induction up the recursion, this reproduces exactly the required tile products and hence $`W^\top a`$ for every real $W$. Taking the dot product with arbitrary $z$ and equating coefficients of $W$ yields

```math
 az^\top=\sum_{I,J,\ell}\langle v_{I,\ell},z\rangle\,
 D_{I,J,\ell,R_\ell(A_{J,:})}.
```

In particular, for $`z=e_j`$ all unwanted columns vanish on **the same list**. The decoding has no access to raw entries of $W$.

## Literal storage and asymptotics

There are $s$ selected labels and $`sQ^g\le su\le u^3`$ stored labels. This counts every pattern even on partial tiles. To see why the fallback eventually disappears, minimality gives

```math
 (k/2)\log(k/2)\lt 4\log u\le k\log k .
```

Thus $`k\to\infty`$, $`k=\Theta(\log u/\log\log u)`$ and $`g=\Theta(k)`$ since $`\log Q=\Theta(\log k)`$. In particular both tile dimensions are $`o(u)`$. For all sufficiently large $u$ the formula before the fallback gives

```math
 \frac{s}{u^2}
 \ \le\ \frac{4\cdot 7^d}{k^2 g}
 \ =\ O\big((7/8)^d\big)\ \longrightarrow\ 0 .
```

This proves the claimed bound with no external exponent assumption. Conventional block multiplication would use $`k^3`$ pairings per tile, losing exactly this vanishing factor.

## Dense readings, arbitrary output coordinates

For any fixed invertible real $`u\times u`$ matrix $B$, apply the construction to $`WB^\top`$ in preprocessing and decode with $`B^{-1}v`$ instead of $v$. This replaces each dictionary matrix $D$ by $DB$ and preserves all zero equations and costs. It requires no condition number bound.

One can even make all entries of all stored matrices nonzero and use each selected reading in every output. Here are details for the nonfallback sizes. Drop labels with zero decoding vector. Add one common reading with matrix $N$ and replace each retained $`D_i`$ by $`D_i+c_i N`$. Add the common reading with vector coefficient $`-\sum_{i\in S_a} c_i v_i`$. Choose nonzero $`c_i`$ so this vector is nonzero on every nonempty list. Each forbidden equality is a proper linear subspace, and the family is finite. Choose $N$ so neither it nor any replacement has a zero row. Finally choose $B$ so all the nonzero decoding vectors become entrywise nonzero under $`B^{-1}`$, and every nonzero row of a stored matrix becomes entrywise nonzero under right multiplication by $B$. These choices exclude only finitely many proper polynomial zero sets, clearing the determinant in the inverse. They are possible in any nonempty open set of invertible matrices, including ones with arbitrarily high condition number. Use the empty list if all vectors vanished. The counts are at most $`s+1`$ selected and $`su+1\le u^3`$ stored. The unmodified construction already suffices for the refutation.

## Controls and scope

* One output can use $u$ coordinates. Up to $`u^2`$ prescribed queries can be tabulated with $u$ values each. Here the same tables work for all $`u^{4u}`$ queries, and their union of selected labels per query pays for all outputs.
* The independent-list count in the brief already exceeds the grid at $`3u`$ since $`\binom{u^3}{3u}\ge(u^2/3)^{3u}\gt u^{4u}`$ eventually. The count gives no sufficiency test.
* For $`m=\lfloor u/2\rfloor`$ the fraction admitting a representation by at most $m$ dictionary columns for any corresponding output position is at most $`u(u^3)^m(u^4)^{m-u}\lt1`$ eventually, by projecting each span to pivot coordinates. Thus some query requires more than $m$ incidences per position. With at most $q$ nonzero columns per matrix this costs $`\Omega(u^2/q)`$. The original tiles permit $q=k$, and the dense version permits $q=u$. Neither contradicts this test.

**What fails.** The quadratic lower bound in (1) is false. The construction allows savings by a growing factor even with all simultaneous zeros imposed. It leaves the proposed lower bounds $`\Omega(u^2/\log u)`$ and $`\Omega(u^{3/2})`$ open. No upper bound for signed circuits or pairs of lifts follows. Those would require additional realizability conditions on the dictionary and lists. There is no class conclusion.

**Provenance.** The [RECURSE sign table](https://github.com/amcnamara/research-complexity/blob/2bd7508b0fec6dd454d9c441a1be88bca1313bd2/programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/subspaces.md) after (19) already batches short sign patterns. Compare [RECURSE (13)–(15)](https://github.com/amcnamara/research-complexity/blob/2bd7508b0fec6dd454d9c441a1be88bca1313bd2/programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/path.md) on column incidence and the [supervisor's grouped energy test (6)](https://github.com/amcnamara/research-complexity/blob/2bd7508b0fec6dd454d9c441a1be88bca1313bd2/programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/reports/normal-cost.md). The present use of digit columns applies the classical seven-product identity **before** tabulation. This is a hand derivation. Priority and independent review are separate questions.
