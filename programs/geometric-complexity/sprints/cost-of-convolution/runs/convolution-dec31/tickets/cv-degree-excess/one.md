# Which changes to a minimum lift create the gap?

Use the body, coordinates, direct budget and widths of [the two-row example](two.md). Keep the positive description at $`2q`$ throughout. Compare the following **same negative body** controls.

| Negative description | Both lifts | Coverage and flag widths | Degree width |
|---|---:|---:|---:|
| Direct minimum | $`4q`$ | $1$ | $1$ |
| Minimum with paired states | $`4q`$ | $`k+1`$ | $`k+1`$ |
| Any single inequality appended to that paired lift retaining the image | $`4q+1`$ | $h$ | $h$ |
| Both specified layer rows appended | $`4q+2`$ | $2$ | $`k+1`$ |

Here $`2\le h\le k+1`$ can depend on the inequality. Thus **two is the first possible number of appended inequalities** creating a gap on this fixed minimum lift. The third line allows cutting off some old lifts of a point.

## Removing both rows

Take the displayed lift in [the construction](two.md#the-supplied-lift) and discard exactly $`v+T\ge 2Z`$ and $`v+p-T\ge 2Z`$. Keep $V$ and all the other inequalities. Its projection is still $Q$ because the box and dependent bounds still hold, $`v\ge Z\ge0`$, and the smaller lift already projects onto $Q$. The signed switch certificate applies to this $`2q`$-row budget.

Write $`F=\{v=0\}`$ in $Q$. At any lift of a relative interior point of $F$, all $`z_i=0`$. Only their lower rows, $V$ and possibly some of the last four table rows are tight. Any list of length at most $k$ tight here admits a perturbation into the visible interior. Keep all coordinates of the last table fixed. If $V$ is absent, raise $v$. If $V$ is present, raise a missing $`z_i`$ and keep $`v=Z`$. The dependent upper bounds relax. All other cells of that triple had positive margin. This proves $`h_c\ge k+1`$. The full inverse facet lists still work at $`k+1`$. Thus even at zero excess the **absolute** degree width can be arbitrarily large while a relift at the very same minimum has width one.

## Adding any one row

Intersect this minimum lift with a single affine inequality $`A\ge0`$ in its coordinates, retaining projection $Q$. Always-tight rows are excluded from lists as before. Every other visible facet has full inverse at width at most two and $F$ at width at most $`k+1`$ even after the cut. If some defining row becomes identically tight one may just omit that equality from a list.

If $`h_c=k+1`$ there is nothing left to show. Suppose $`h_c\le k`$. We allow rows that have become redundant on the cut lift.

On every lift over $`\mathrm{relint}(F)`$ that belongs to $`Y_{h_c}`$, the added inequality must be tight. Otherwise the perturbation just given preserves its strict margin, contradicting eligibility. On $F$ the first cells are zero, so the restriction of the added slack there has the form

```math
 A=L(x,y,b,p,r,l)+\alpha T .
```

If $`\alpha\ne0`$, coverage would furnish the affine choice $`T=-L/\alpha`$ on the whole relative interior and by continuity on all of $F$, since the table inequalities are closed. This is impossible. Fix the earlier triples and $`l=0`$. For $`r=0`$ we must have $`T=0`$, and for $`r=1`$ we must have $`T=p`$. The difference of these two affine values would be independent of $p$ for $`0\le p\le1/2`$.

Thus $`\alpha=0`$, and coverage implies $L$ vanishes on an open set in all its variables. The added slack is globally a homogeneous linear form in $`v,z_1,\dots,z_k`$. Take any eligible list hitting the relative interior of $F$ at the coverage width. Retain only the entries involving those variables alone. The shorter list still forces $`v=0`$. Indeed, if a feasible point for it had positive height, scale that point's $`(v,z)`$ by a small positive scalar and substitute into the original lift of the relative interior point. This respects $V$, nonnegativity, the added row and their listed equalities by homogeneity. It leaves the last table fixed, keeps the other cells nonnegative by strict margin and gives an interior image. This contradicts the original list. All retained equalities hold everywhere over $F$, giving its full inverse at the coverage width.

Finally, $`h_c=1`$ cannot occur in this case. The new row ignores the last table. At a relative interior point of the visible side $`r=0`$ with $`0\lt p\lt1`$, a single row outside the last table can stay tight while moving $r$ into the interior. For a single tight row of the last table, either $`T=0`$ or $`r-T=0`$, take a small positive $r$ and respectively keep $`T=0`$ or put $`T=r`$. In each case the resulting table is feasible and the image interior. Therefore $`h_c\ge2`$, so the other full inverse facets fit as well. A continuous section of the full boundary preimage exists by triangulation. This proves $`h_c=h_f=h_d`$.

For instance, appending just one of the two specified inequalities has a nonzero $T$ coefficient, so all widths remain $`k+1`$. Appending the direct inequality $`v\ge0`$ gives widths two. The argument prices additions to this lift. It covers neither arbitrary simultaneous replacements of rows and equations nor all minimum lifts of other bodies. No optimization over unknown descriptions is used.
