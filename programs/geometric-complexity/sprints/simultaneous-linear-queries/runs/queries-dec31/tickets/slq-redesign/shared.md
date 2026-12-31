# Dense replacements using a shared collection of real coefficients

**SPAN · stronger adverse test.** The [sparse obstruction](obstruction.md) survives repeated substitutions even when each final reading mixes **all** the available columns. The new restriction is on the number of adjustable real coefficients in the formulas for the changes. The formulas may have arbitrary finite degree. The bound applies to adaptive choices made after seeing the masks and the common map. The shared coefficients may themselves be arbitrary functions of the whole dictionary.

## Allowed changes

Use (1)–(2) of the obstruction, including the option of borrowing other blocks and adding vectors from $`F_a`$. Replace the assumption of $k$ nonzeros per coefficient column by the following one.

At fixed size choose any finite menu of vector-valued rational formulas **before** choosing the masks. Its constants may include every original signal entry. The following choices are free after the masks are known.

* a common tuple of $g$ arbitrary real numbers for the whole grid,
* a separate choice of formula and at most $k$ additional arbitrary real numbers per new reading on each query.

The formula returns the coefficients of a linear combination of the available masked readings. Only defined evaluations are used. There is no sparsity requirement or restriction on the magnitudes, number of new readings or selection work. This version uses lines as the final readings. In treating a higher-dimensional projector its orthonormal basis representatives must meet the same rule.

Examples include any prescribed finite number of layers of additions, differences and scalar multiplications with reuse and arbitrary support choices. All finite discrete choices can be included in the menu. Arbitrary real constants chosen from the masked dictionary to run these operations count toward the tuples. A real used in many places need be paid only once in the common tuple. Intermediates do not have to be observed. The resulting equations are linear in the stored values throughout.

With $`1\le k\le h/4`$ and $`8k\le r\le D/2`$, the bound (2) still holds with the following **additional term** on its right:

```math
                         16\pi g\left(\frac1r+\frac1{3h}\right).   \qquad (23)
```

In particular use the [cubic example](addresses.md) with $`h\ge u/(\log_2 u)^8`$ and $`h=O(u/\log^4 u)`$. For the displayed lists $`\pi=O(1/(u\log u))`$. Take $`k=\lfloor h/4\rfloor`$ and $`r\ge 2h`$, increasing $r$ to at least $`\lceil\sqrt{u(L+1)}\rceil`$ if needed. For $`L=o(u)`$ and a common map of rank $`D-o(D)`$ we therefore have

```math
 \mathbb E O_a\ge \mathbb E d_a-o(u)\space
 \qquad\text{whenever}\qquad\space
 g=o(u^2 h\log u).                                                 \qquad (24)
```

This includes $`g=o(u^3/\log^7 u)`$. For example, all dense linear circuits of any fixed polynomial size bound with at most $`u^{3-\delta}`$ distinct adjustable shared real scalars, $`\delta\gt0`$ fixed, fit after including their finite topologies and bounded-bit rational constants in the menu. Arbitrarily many uses of a paid scalar cost nothing more. The interpretation of size here concerns formulas for changed readings, with a fixed finite bound on the encodings of unpaid constants at each length.

This is a realizable obstruction under enlarged permissions. It is **not** a charge in the original model, which allows each coefficient to be an arbitrary function of the dictionary and query. The common tuple is a description restriction used only to test this proposed method of changing the readings. Unlimited precision is compatible with (23). Arbitrary operations decoding a real number into an unbounded sequence of separate constants are outside the rational formula test.

## Why sharing does not multiply the parameter charge

We give the additional proof. Keep the notation and limiting contradiction from [the sparse argument](obstruction.md#3-uniform-control-of-unbounded-coefficients). Use as base field $E$ the rationals extended by the unmasked signal entries and the constants in the finite menu. It is countable. Choose all $`W_j,M_j`$ jointly algebraically independent over $E$. Suppose the shared tuple along a violating sequence is $`z_n\in\mathbb R^g`$.

After a subsequence, every rational function over $E$ of this tuple is either eventually undefined or eventually defined with a limit in the extended real line. Indeed take a diagonal subsequence over the countably many expressions, using compactness of the extended line and a separate isolated point for an undefined value. Let $`E_*`$ consist of all finite limits obtained this way. It is a field, since a nonzero finite limit has an eventually defined reciprocal. Also

```math
                          \mathrm{trdeg}_E E_*\le g .              \qquad (25)
```

Every $`g+1`$ rational functions of $g$ variables obey a fixed nontrivial polynomial relation over $E$ on their common domain. Pass to finite limits in that relation.

Now normalize the independent transformed readings as in the sparse proof. This may introduce a new scalar for each column. It does not affect the span of any subset of coefficient columns. For each query fix along a further subsequence the formulas used for the $b$ columns giving the limiting plane $U$ in (8). There are only finitely many such choices at the fixed grid size after selecting at most $D$ independent images per query. Use the **unnormalized** columns to write the orthogonal projector onto those coefficient columns as a rational expression in the common tuple and at most $`kb`$ local variables. Its limit is the projector onto $U$.

We claim that $U$ has a basis $X$ costing at most $`kb`$ parameters **over** $`E_*`$. To see this take $`kb+1`$ entries of the projector. Regard them as rational functions of the local variables with coefficients rational in $`z_n`$. The degrees are bounded independently of $n$, and a common denominator nonzero at the actual evaluations can be used by clearing the formula and projector denominators. The monomials in these entries of total degree at most $m$, multiplied by the $m$-th power of that common denominator, are polynomials of degree $`O(m)`$ in $`kb`$ variables. For large fixed $m$ there are more of them than coefficient positions. Their linear dependence gives a polynomial relation.

For precision about the limit, choose a maximal nonsingular minor of this coefficient array at each $n$ and one extra column. Solving on the minor gives a nonzero vector of relation coefficients rational in $`z_n`$. Divide by an entry of largest magnitude and pass to a subsequence fixing the minor and both column choices, including the normalizing entry. The coefficients are bounded, so they converge in $`E_*`$, with one limit equal to one. This produces a nontrivial polynomial relation on the limiting entries. It follows that the projector, and hence some basis of $U$, has the asserted parameter count. The argument avoids assuming stability of coefficient fields under arbitrary limits.

## Charging the two arrays separately

Write $`\Delta_W(A)`$ for the deficit of the entries of the $`W_j`$ with $`j\in A`$ conditional on $`E_*`$. Write $`\Delta_M(A)`$ for the deficit of $`M_A`$ conditional on $`E_*`$, all the $W$ arrays and the limiting top right singular rows $`R_0`$. The tower argument (3) gives

```math
         \mathbb E\Delta_W(A_a)\le\pi g,\qquad\space
         \mathbb E\Delta_M(A_a)\le\pi(g+rD).                        \qquad (26)
```

Indeed conditioning additionally on the $W$ arrays costs nothing against $M$ before using $`E_*`$, by the original joint algebraic independence. The same shared field works for all the queries.

With $`p=\mathrm{rank}(W_A X)`$, the row count proving (4) now gives

```math
             h(b-3p)\le kb+\Delta_W(A),\qquad\space
             p\ge b/4-\Delta_W(A)/(3h).
```

The low-rank limit in (8) did not use sparsity. For $`\ell_a\le r/4`$ its rectangle count yields

```math
 \Delta_M(A)\ge (r-\ell_a)(p-\ell_a)-kb\space
       \ge rb/16-r\ell_a-\frac r{3h}\Delta_W(A) .
```

Thus (7) increases by at most (23). The exact rank test (5) still conditions only on the kernel of the actual $T$, since it involves the original signal space and the fixed blocks. It is uniform even when selecting the extra blocks uses the shared coefficients. All remaining estimates apply unchanged. This proves (23) and (24).

The same proof gives a menu version on the [lift of a hypothetical smaller counterexample](addresses.md#keeping-a-hypothetical-saving). With $`r\ge2h`$ and $`r=o(u)`$, the extra term is negligible for $`g=o(uh/\pi)`$. For instance $`g=O(D)`$ is allowed there since $`\pi=o(1/u)`$ and $`h\to\infty`$.

## Boundary

The list-local rule matters. A new dictionary may contain entirely unrelated measurements. Even within each block, one can use $`h+1`$ freely chosen coefficients to undo the masks. A menu with enough shared coefficients can also tabulate all the block inverses. There is no single smallness threshold for $`\epsilon`$ proved here over infinitely many choices of unbounded formula formats. At every size the menu is fixed first, then a common dictionary works against **all** choices of paid real constants, formula selections, free spaces and common maps. The additional field and rank arguments are hand proofs. They use the same [Lean checks](Change.lean) for the unchanged rank and trace steps.
