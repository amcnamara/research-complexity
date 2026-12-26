# Cost of the full functional identity

[Surplus register](../../../../../../OBLIGATIONS.md) · [Parent estimate](../ge-surplus-transition/maps.md) · [Exact checks](price.py)

**Correction.** At revision `6c9d3e0b911e08837d0b3c859dd98504831aac74`, the step from (13) to the functional upper bound in (12) dropped a factor of $`m/n`$. The ratio of the within-row charge to the collision charge tends to $`1/2`$ throughout that range. In particular the bound obtained at $`m=2n`$ is $`3/2+o(1)`$ times the map cost. This supersedes the $`5/4`$ comparison in that ticket and its handback. The finite upper bound in (13), the map analysis and the all-count order comparison do not use that step.

## Conventions

Let $`m=n+d`$ with $`n\ge 2`$ and $`d\ge1`$. A board is an arbitrary Boolean array on $m$ pigeons and $n$ holes. A source is an empty row, two marked cells in distinct rows in one hole, or two marked cells in distinct holes in one row. Allow every product of a source indicator with a conjunction of positive and negative literals on board entries, including the empty conjunction. These are the columns. Charge the sum of absolute real coefficients of a linear combination equal to one pointwise. Boolean and twin identities vanish on evaluation. Use no auxiliary variables, degree bound, approximation or prescribed order of inspection. The same coefficients serve all inputs.

Write $`T_F`$ for this minimum on the whole cube and $`T_{\rm map}`$ for the minimum when equality is required only on maps, with exactly one mark per row. Only the collision columns survive on maps. Restricting an identity gives $`T_{\rm map}\le T_F`$. For either domain a single signed measure with positive mass $M$ and peak absolute column mass $b$ forces cost at least $`M/b`$ by linearity. This lower argument also applies to integer coefficients.

## Counting compatible terms

Use the construction of [Tripodo, Proposition 14](https://hexagonmath.org/pdf/2611.01187v1#page=6). If there are $S$ total marks, $p$ nonempty rows and $z$ empty holes, column excess plus empty rows minus row excess is

```math
(S-n+z)+(m-p)-(S-p)=d+z.
```

Count each mark after the first in its line by specifying the first and the later mark, excluding positions before the first. Use increasing position order. The count holds even when empty and multiple rows occur together. Multiply by

```math
\frac1{d+z}
=\sum_{H\subseteq[n]}\frac{(-1)^{|H|}}{d\binom{d+|H|}{|H|}}
 \mathbf1_{\text{all holes of }H\text{ empty}},
\qquad I(d,q)=\int_0^1 u^{d-1}(2-u)^q\,du .
```

This expands the integral of $`u^{d-1}u^z`$ using $`u=1-(1-u)`$ in the last $z$ factors. With $q$ holes eligible for $H$, the sum of absolute multipliers is $`I(d,q)`$ by the same expansion with positive signs. Collisions exclude one hole and within-row pairs exclude two. Thus the unmerged costs after removing contradictions give

```math
T_{\rm map}\le C=n\binom m2 I(d,n-1),\qquad
T_F\le C+L+mI(d,n),\qquad L=m\binom n2 I(d,n-2). \qquad (1)
```

The map bound drops both kinds of vanishing rows. There are at most $`2^n(m+n\binom m2+m\binom n2)`$ terms of degree at most $mn$. Each coefficient has magnitude at most $`1/d`$ and denominator dividing $`m!`$. Dense masks take $`O(mn)`$ bits per term, with $`O(m)`$ bits for the individual rational coefficients. The bounds charge all terms even if cancellations are possible.

## The missing factor

Set $`F_j=\Pr[\mathrm{Bin}(m-j,1/2)\le n-j]`$, $`r_0=n/m`$ and $`\beta=\binom{m-2}{d-1}/(n^2 2^{m-2})`$. Substitution $`u=2v`$ and the beta integral, or [parent (3)](../ge-surplus-transition/boundary.md), give

```math
I(d,n-j)=\frac{2^{m-j} F_j}{(m-j)\binom{m-j-1}{n-j}},\qquad
\beta C=\frac{F_1}{r_0}.
```

Consequently

```math
\frac{L}{C}
=\frac{n-1}{m-1}\frac{I(d,n-2)}{I(d,n-1)}
=\frac{n-1}{m-1}\frac{m-1}{2(n-1)}\frac{F_2}{F_1}
=\frac{F_2}{2F_1}. \qquad (2)
```

For $`1\le d\le n+O(\sqrt n)`$, $`F_1`$ is bounded away from zero by monotonicity and the central limit theorem. Adding a single trial gives $`0\le F_1-F_2=O(n^{-1/2})`$ by the largest atom. Also $`mI(d,n)/C\le4/(n(m-1))`$. Thus (1) gives $`T_F\le(3/2+o(1))C`$ uniformly here. At $`m=2n`$ one has $`F_1=r_0=1/2`$, $`C=1/\beta\sim\sqrt\pi\, n^{5/2}`$. Equations (1)–(2) alone leave open whether any other identity can do better.
