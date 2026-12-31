# Positive losses on the decoded combinations

**DIMENSION · author reduction.** [Test and notation](loss.md) · [Selection lemma](exact.md#picking-one-reading-at-each-slot) · [Lean](Layer.lean)

Here the charge is the rank of the change on the **decoded outputs**, with no bound on how much the individual readings change. This gives an obstruction for small positive losses. It leaves the choice of a single good list per query open.

## The quantifiers

Use the definitions of $`E_a,A_s(D),B_i,T,U`$ and (1) in [loss.md](loss.md). Fix integers

```math
 u=3v,\quad h=v,\quad \lfloor\sqrt u\rfloor\le k\le\lfloor u/8\rfloor,\quad
 0\le\ell,\quad \ell+1\le k/4096,\quad p=64u(\ell+1).
```

For **every** old real dictionary $D$ of at most $`v^3`$ readings, at all sufficiently large $v$ we construct a strictly positive dictionary $Z$ of at most $`u^3`$ readings. Allow a single correction $`Z_i'=Z_i+C_i`$ with all $`C_i`$ in any common space. Allow arbitrary invertible row and output coordinates and fixed admissible $`B_i`$ chosen after the correction.

Require that for every inclusion-minimal grid list of length at most $`kh`$, the old decoder has residual rank at most $`\ell`$. Explicitly, for its nonzero query $a$ write

```math
 az^\top=\sum_{i\in S} c_i(z)Z_i,\qquad
 \mathrm{rank}\left(z\mapsto\sum_{i\in S} c_i(z)C_i\right)\le\ell. \qquad (5)
```

These lists are independent, so there is exactly one old decoder. The charge concerns the dimension of a space of **matrices**, not the ordinary matrix rank of any one change. We allow the actual loss used in (1) to be smaller than $`\ell`$, even using new coefficients if desired. An exceptional list fails (1) for every maximizing choice and every compression, at every valid loss for that list. The exceptional locus $X_t$ is the union of queries served by at least one such inclusion-minimal list at cost at most $t$.

* If $D$ covers its grid at cost $s$ and $`t=18s+p+2u\le kh`$, then $Z$ covers its grid at cost $t$. A single nonzero homogeneous form of degree $`u^2`$ vanishes on the **complement** of $X_t$ in the grid. In particular $X_t$ contains at least a $`1-u^{-2}`$ fraction of that grid. It admits no nonzero annihilator of total degree below $`u^4-u^2`$.
* Suppose (5) also holds for the real queries being tested. If $`t=9s+p+2u\le kh`$, one nonzero form of the same degree vanishes on $`A_s(D)^3\setminus X_t`$ for concatenated real queries. A homogeneous annihilator of $X_t$ of degree $`4u^2`$ would give a nonzero homogeneous annihilator of $`A_s(D)`$ of degree at most $`45v^2`$.

The first implication is conditional on the old cover at the indicated cost. The second needs no covering assumption. We prove neither lower milestone. A bound for all failed lists would have to account for this transfer. A proof covering only queries **without a passing list** could avoid it.

## Building independently testable lists

Pad the old dictionary with zeros and embed it in all nine tiles as $`F_i`$, with $`1\le i\le 9v^3`$. Let $`b_t`$ be the columns of the identity plus the all-ones matrix, $`b=b_1`$, and take a similar positive output basis $`f_l`$. Choose $p$ masks and $u$ auxiliary matrices $`R_l`$. Define

```math
 N_{jt}=\sum_{w=1}^t b_w x_{jw}^\top,\quad N_{j0}=0,\quad M_j=N_{ju},
 \qquad G_i=F_i+\sum_{l=1}^u i^{l-1}R_l .
```

All $`x_{jw}`$ and the entries of $`R_l`$ are jointly algebraically independent over the field of the old data and positive in sufficiently large open intervals. Thus the $`M_j`$ have jointly algebraically independent entries as well. Put

```math
 y_i=\sum_{l=1}^u i^{l-1} f_l,\qquad
 w_i=by_i^\top+\sum_{j=1}^p i^{j-1}M_j.
```

Store all nonempty prefixes, all $`R_l`$, all $`b f_l^\top`$, and both alternatives $`G_i+w_i,G_i+2w_i`$ for each $i$. The storage is $`pu+2u+18v^3\le u^3`$ since $`p\le ku/64`$. All entries are strictly positive, including on originally zero tiles. An arbitrary alternative per required slot suffices with one common bank of $`p+2u`$ readings for the masks, $`R_l`$ and $`bf_l^\top`$. This recovers every requested $`F_i`$ by linear subtraction. The nine tiles and, for a grid cover, two radix-$`v^4`$ digits per input block give the stated costs as in [exact.md](exact.md). The scalar readings used for subtraction are charged once on the same list.

We verify the auxiliary tests independently of this recovery procedure. Invertible changes of coordinates do not affect the ranks in (5).

1. At a fixed step $t$, **any** $u$ distinct indices $j$ give $u$ independent differences $`N_{jt}-N_{j,t-1}=b_t x_{jt}^\top`$ spanning $`E_{b_t}`$. Use both endpoints except the zero prefix. For $`t\gt1`$ the previous endpoints are independent modulo $`E_{b_t}`$ by their rows on $`b_{t-1}`$. Independence of either family of output rows follows from nonvanishing determinant polynomials. The list is independent and each difference requires its own endpoint or endpoints, so it is inclusion-minimal. Its length is at most $`2u`$.
2. Take **any** $u$ distinct slots $i$. Use both alternatives at each and all $p$ final masks, without the $`R_l`$ or the pure readings. Subtracting the alternatives and then the indicated mask combinations gives $`by_i^\top`$ for a basis of outputs by Vandermonde. This list of length $`2u+p\le kh`$ is independent. Indeed $`E_b`$ and the $p$ masks span dimension $`u+p`$. Modulo them the $u$ matrices $`G_i`$ are independent by genericity of the $`R_l`$ and the invertible coefficient matrix on the chosen indices. There is room since $`2u+p\le u^2`$. This proves independence by comparison with the span of the list. Every mask occurs with nonzero coefficient in the unique expression for each $`by_i^\top`$, and both alternatives occur for their own output. Thus the list is minimal for $b$.

All tests have grid queries. Such simultaneous choices are genuine even if the old dictionary was dependent, repeated or identically zero.

## Accumulation and uniform projection

Write $`C(X)`$ for the change at a stored label, with $`C(N_{j0})=0`$. At each fixed step, (5) gives rank at most $`\ell`$ on any $u$ of the differences of changes. The span of **all** these differences has dimension at most $`\ell`$. Otherwise one could extend $`\ell+1`$ independent ones to a tested set of $u$ indices. Telescoping and summing the dimension bounds over the $u$ steps gives

```math
 \dim\mathop{\mathrm{span}}\nolimits_j C(M_j)\le u\ell .
```

The declarations `layer` and `accumulate` in [Layer.lean](Layer.lean) check the short independent witness and the dimension of a sum of step spaces.

Write $`\Delta_i=C(G_i+2w_i)-C(G_i+w_i)`$. The second test gives the same rank bound $`\ell`$ on all the residuals

```math
 \Delta_i-\sum_{j=1}^p i^{j-1}C(M_j).
```

Consequently $`\dim\mathop{\mathrm{span}}\nolimits_i\Delta_i\le e=(u+1)\ell`$. Here the individual changes to both alternatives can be arbitrarily large and their combined span need not be small.

Fix any invertible coordinate changes and any admissible spaces. For any $W$ of dimension at most $`2u/3`$, fewer than $p$ slots have **both** alternative spaces contained in $W$. Indeed at $p$ such slots the corrected differences $`w_i+\Delta_i`$ would all have zero exterior projection modulo that same $W$. As in [the simultaneous argument](exact.md#spreading-the-alternatives), record the relative coordinate change and the pulled-back $W$ with at most $`2u^2`$ real parameters. Record the changes of differences by $e$ spanning matrices and their coefficients, using $`eu^2+pe`$ more. Once these are fixed the projected alternating entries at the $p$ slots are surjective affine coordinates on the masks by Vandermonde. Completing to an affine basis would save at least

```math
 p\binom{\lceil u/3\rceil}{2}\gt 2u^2+eu^2+pe
```

parameters, contradicting algebraic independence. For example the left side is at least $`3u^3(\ell+1)`$ eventually, while $`p\le u^2/512`$ and $`e=(u+1)\ell`$. The count allows every choice to depend on the dictionary.

## The exceptional union

Take any of the recovery sets of slots, with the common bank as singleton slots. Use the sum of both alternative spaces as $`L_i`$ on each pair and just the assigned space on a singleton. Every subset $J$ satisfies

```math
 |J|\le 3p+\lfloor k/2\rfloor\dim\sum_{i\in J}L_i .
```

For dimension at most $`2u/3`$ the bound follows from fewer than $p$ pairs and at most $`p+2u`$ singletons. For larger dimension use $`|J|\le kh`$, with $`3p`$ covering rounding. The [selection lemma](Choose.lean) gives a single option per pair preserving all these inequalities. Take a minimal serving sublist. Each maximizing subset $T$ on it has nonnegative objective, so

```math
 k\dim U\le |T|\le 3p+\lfloor k/2\rfloor\dim U,
 \qquad \dim U\le r=\lfloor 6p/k\rfloor\le 3u/32.
```

If this query is outside the exceptional union, (1) must pass on the selected list, forcing membership in such a $U$ after the row transformation. Each possible $U$ is generated by at most $r$ assigned spaces. A nonzero form of degree $`d=u^2`$ vanishes on all of them together, since

```math
 \frac{\binom{d+u-1}d}{\binom{d+r-1}d}
 =\prod_{j=r}^{u-1}(1+d/j)
 \gt u^{u-r}\gt (r+1)u^{3r}.
```

Undo the row transformation. Grid root counting gives the claimed fraction. Multiplication by any putative exceptional annihilator of degree less than $`u^4-u^2`$ would contradict injectivity of restriction to the entire grid. In the real case multiply the two forms and use the triple-product restriction argument of [exact.md](exact.md) in degree $`5u^2`$.

**Limit.** No step imposes relations on the corrections from a list merely because its query is cheap. We use (5) on every one of the specified minimal test lists. If a policy chooses only one witness for each query, those tests can disappear. If correction only preserves a subspace with new coefficients, even a one-dimensional residual in an auxiliary test can matter. See [the separate quantifier tests](residuals.md).
