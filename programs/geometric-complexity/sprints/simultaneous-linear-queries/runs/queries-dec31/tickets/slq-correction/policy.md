# A passing policy with genuine positive loss

**DIMENSION · author decision on the generic bank.** [Model](../../../../SPRINT.md) · [Corrected projection test](loss.md#the-test-with-a-decoder-loss) · [Lean](Policy.lean)

**Yes, positive rank can survive with a passing witness.** Even if all changes must lie in the original generic mask space, a single correction and a single deterministic choice of minimal list per query can pass on the family below. The change on the decoded combinations has rank $r$. Even with new coefficients, exactly $r$ dimensions of the output space are lost. One can take $r$ near $`u/4`$.

The quantifier is important. This is an existence result on an explicit family of **queries**, with room for an arbitrary other scheme at the same time. There is no assertion of passing on the whole grid. That would contradict the common degree-$`4u^2`$ equation for successes in [the earlier count](https://github.com/amcnamara/research-complexity/blob/3f06d40dc124651e9f89e850baff5b553f3ba8bf/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-dimension/masks.md#the-full-cap-and-the-degree-budget). The unknown in a lower bound is control of the queries **without any passing list**, after choosing the correction.

## Parameters and consequences

For sufficiently large $u$ use

```math
 \lfloor\sqrt u\rfloor\le k\le\lfloor u/8\rfloor,\quad h=\lfloor u/3\rfloor,\quad
 g=\lfloor k/32\rfloor,\quad b=\lceil u/g\rceil,\quad p=\lfloor ku/8\rfloor,
 \qquad 1\le r\le\lfloor(u-2g)/4\rfloor-1 .
```

Choose any integer $`1\le w\le\lceil\log_2 u\rceil`$ with $`g\binom{b+w}w\le u^2/4`$. The dictionary has at most $`u^3`$ strictly positive, full-rank real matrices. Every nonzero query of the integer simplex

```math
 \Sigma_D=\left\{a\in\mathbb Z_{\ge0}^u:\sum_i a_i\le D\right\},
 \qquad D=gw
```

has a passing minimal list at true cost at most $`2gu+p\le kh`$. All choices use the same $p$-dimensional correction space, fixed correction, coordinates and assigned spaces. The zero query takes no readings.

* At $`k=\Theta(\sqrt u)`$ take $`w=2`$ since $`g b^2=O(u^{3/2})`$. Then $`D=\Theta(\sqrt u)`$.
* At $`k=\Theta(u/\log u)`$, with any fixed positive constant in that order, $`b\le C\log u`$ eventually. Choose $`w=\lfloor\eta\log u\rfloor`$ for a sufficiently small fixed $`\eta\gt0`$. Indeed $`\binom{b+w}w\le(e(b+w)/w)^w\le u^{1/2}`$ eventually because $`\eta\log(e(C+\eta)/\eta)\to0`$. Then $`D=\Theta(u)`$.

Thus on the passing locus together with zero there is **no** nonzero polynomial of total degree at most $D$ that vanishes everywhere. The products of the univariate binomial polynomials $`\prod_i\binom{x_i}{j_i}`$ indexed by $`j\in\Sigma_D`$ have a unit triangular evaluation matrix in increasing total degree order. For homogeneous degree $`d\ge D`$ the restriction dimension on the passing locus is at least $`\binom{u-1+D}D`$. Use the points of sum exactly $D$, interpolate in the first $`u-1`$ coordinates and homogenize each monomial to degree $d$ with $`(\sum_i x_i)/D`$. These are lower bounds on this locus's richness, not a contradiction to its degree-$`4u^2`$ equation.

If $`u=3v`$, one may in addition take **any** old dictionary of at most $`v^3`$ readings, with arbitrary real precision and arbitrary shared decoding. If it covers its grid at cost $`s\le ku/128`$, the very same new dictionary covers the entire new grid at cost at most

```math
 p+\max(2gu,18s)\le kh .
```

One policy chooses the passing witnesses on $`\Sigma_D`$ and a transferred witness elsewhere. Every nonzero grid query then incurs exactly the same positive residual rank and actual loss $r$ under that policy. Passing outside the designated family is **not** required. This is a conditional transfer at small constants. The full-cover hypothesis is open at the small constants being targeted.

## The signal dictionary

Partition input coordinates into $g$ blocks of at most $b$ coordinates. Tabulate each nonzero integer direction supported on one block of mass at most $w$, using all $u$ pure labels $`x e_c^\top`$. These tables use at most $`u^3/4`$ labels. A query in $`\Sigma_D`$ splits blockwise into directions of mass at most $w$, using at most

```math
 \sum_{\text{blocks }J}\left\lceil\frac{\sum_{i\in J}a_i}{w}\right\rceil
 \le D/w+g=2g .
```

Choose an independent subfamily spanning the query and retain just the $q$ members with nonzero coefficients. Fix all tie breaking in advance. Their $`qu`$ labels are independent and minimal for this query. For any optional old dictionary include all nine embedded tiles as in [exact.md](exact.md). This uses at most $`9v^3=u^3/3`$ further labels. Two radix-$`v^4`$ digits per input tile recover the whole new grid with at most $`18s`$ signal labels if the old cover is given. Reduce each selected signal list to a minimal one. All representations are exact, depend only on the query and dictionary, and combine input-row blocks on one common list for every output.

## One overlapping mask bank

Pad to $`u^3-p`$ signal labels $`D_i`$ and append $p$ zero signals for cleanup. Choose distinct positive rational $`t_i`$ and positive multipliers $`\alpha_i`$. Store

```math
 Z_i=D_i+M(a_i),\quad
 a_i=\alpha_i(1,t_i,\ldots,t_i^{p-1})^\top,\quad
 M(y)=\sum_{j=1}^p y_j M_j,\quad H=\mathrm{im}(M).
```

All labels involve every mask. This also implements iterated masking with overlap. Split the bank into two parts, add fixed linear combinations of the second part to each member of the first and use those modified masks along with the second part. This invertible triangular mixing preserves the joint independence argument. The same holds for any finite sequence of fixed invertible rational mixings. Take nonnegative additions for positivity.

Take the cleanup multipliers equal to one and the other multipliers algebraically independent over the signal field. Take all mask entries jointly algebraically independent over the enlarged field in sufficiently large positive intervals, also allowing the fixed triangular mixing. Thus every stored matrix is positive and nonsingular, since its determinant is a nonzero polynomial in the masks. Cleanup readings recover all $p$ mask readings by Vandermonde inversion. They are charged once per list. This proves the true costs at the **exact** cubic cap.

For every set $S$ of at most $`kh`$ labels write $`L_S=\mathop{\mathrm{span}}\nolimits_{i\in S}D_i`$. For every grid query $a$,

```math
 H\cap(L_S+E_a)=0 . \qquad (9)
```

Indeed the fixed second space has dimension at most $`kh+u`$, leaving room for $p$ independent matrices. Extending a basis witnesses a nonzero minor, uniformly valid by genericity. Hence every true solution on $S$ computing an element of $`E_a`$ has zero mask sum and the same signal sum, even on dependent lists.

Adding all cleanup labels to each chosen nonzero minimal signal list gives an independent list by (9) and invertibility of the cleanup coefficients. Each signal label is needed. Each cleanup label is also needed. Expressing even one nonzero signal offset row in the cleanup basis uses all coordinates, since any $p$ rows are independent. In a nonzero output's unique signal representation, the required cleanup coefficients are therefore nontrivial linear combinations of the independent signal multipliers over the signal field, which includes the rationals. Each is nonzero. Thus these true lists are inclusion-minimal. This argument uses only grid queries and the original signal data for tie breaking.

## Direct erasure, then a controlled error

First consider subtracting $`M(a_i)`$ outright. By (9) this incurs zero residual on **every** short grid decoder. It restores the old signal readings. Give the cleanup labels space zero and retain the old assignments on signals. Every maximizing subset includes every selected cleanup label because adjoining one increases the objective by one. Deleting those labels leaves the old maximization, quotient and surviving map unchanged. Thus a chosen signal witness passes exactly when its lifted witness passes. In the reverse direction any true short list yields a signal cover on its noncleanup labels by (9), with the same pass test. Plain masking alone cannot rule out the old witnesses. These comparisons allow the stated $p$ overhead going forward and deletion of the selected cleanup labels going back.

Now let $R$ retain the last $r$ columns and set the others to zero. Choose **one** linear map $F$ from matrices supported in those columns to $H$. Set

```math
 Z'_i=D_i+F(RD_i),\qquad C_i=F(RD_i)-M(a_i)\in H .
```

The cleanup labels become zero. Choose $F$ injective on $`R E_a`$ for every nonzero grid query, and on the last $r$ columns of every chosen table span. These are finitely many spaces of dimensions at most $`\max(1,2g)r\le p`$, so generic coordinates of $F$ in the mask basis suffice simultaneously. There is no requirement that $F$ be injective on their sum.

On every true decoder for $`az^\top`$, (9) makes the residual **exactly** $`F(R(az^\top))`$. Its rank on the output parameters is $r$ when $`a\ne0`$. On the same list the replacement span is the graph $`\{X+F(RX):X\in L_S\}`$. For a true query $`E_a\subseteq L_S`$, so an element of $`E_a`$ belongs to that graph exactly when its error vanishes, by (9). Therefore the actual lost dimension is also $r$, with no rescue by new coefficients. This implication is [`graphLoss`](Policy.lean).

**Why the table lists pass.** Use identity coordinates. Give each unchanged table label on direction $x$ the space $`\mathbb R x`$, each changed table label the entire input space $V$, and each cleanup label zero. Use $V$ for all other signal labels. All assignments are admissible. On a table list a maximizing subset excludes each changed label since its inclusion would give objective at most $`kh-ku\lt0`$. It includes all cleanup labels and every unchanged group because each independent direction contributes $`u-r\gt k`$ labels. Hence the maximizing space $U$ is the $q$-dimensional span of the chosen directions.

Write $`n=u-q`$, $`m=\lceil3n/4\rceil`$. Fix for each such $U$ a rational rank-$m$ map $Q$ killing $U$ and inducing a surjection on $`V/U`$. The exterior compression $`X\mapsto Q(X-X^\top)Q^\top`$ is injective on $H$ simultaneously for these choices. Indeed it is onto the alternating matrices on the quotient of dimension $m$, and $`p\le\binom m2`$ eventually, so a nonzero minor suffices again. Only signal data determine these maps. The old terms of all $`qr`$ surviving table labels project to zero. Their error terms have independent compressed images by the two injectivities above. Thus the surviving map has zero kernel, as in [`survives`](Policy.lean). We have

```math
 0+r\lt\lfloor n/4\rfloor=n-m,
```

so (1) passes **with the full positive loss charged**. In particular no argument using the genericity of this bank and the size of the decoded change alone can exclude even a single passing witness at these budgets.

The corrections are label dependent and need not descend to an ambient linear map on measurements. For the policy here, the changed signals span a graph transverse to the bank on each short list, while the original dictionary spans all matrices through the block tables and cleanup. See [the relation cost](relations.md) for the distinction from [ambient erasure](erasure.md).

## Finite check

[policy_check.py](policy_check.py) tests the same mechanism on two coordinate directions at side 80 with a bank of 100 masks. It uses a direct skew minor instead of genericity. In the list of 260 labels, the two groups of 62 unchanged labels and the 100 cleanup labels leave 36 changed labels for projection. All 36 survive independently, and the residual rank and actual loss are both 18 against a strict threshold of 19. This small instance tests the mechanism without using the asymptotic block partition. The script also checks the inequalities at eight larger parameter choices.
