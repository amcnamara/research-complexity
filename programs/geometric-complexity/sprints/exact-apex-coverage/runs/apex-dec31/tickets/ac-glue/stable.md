# One stable comparison for all incident identities

**Claim.** Start with the first-stage covering graph of [the link argument](links.md#the-graph-and-the-two-stages). Keep its first physical supplier $Z$ on every generic simple wall. At polynomial additional cost, append a graph with stable nonnegative identities on **all** high chambers and one fixed final comparison $T$. On the high side adjoining any generic simple patch of word $x$, the whole identity for $x$ uses $T$ alone. This comparison switches strictly across the patch. Its inputs can already bend. The earlier unique-supplier statement belongs to the graph before augmentation.

## Stable identities used as input

Let $g$ count the first-stage maxima, with absolute input gaps $`r_i`$. Use $z$ for the index of $Z$, $`r=r_z`$ and $f$ for its signed gap, positive on the immediate high side by (1) of the link argument. In the common fan of all maximum polytopes a high chamber is a closed full-dimensional chamber whose interior meets the interior of $X$. Coverage keeps each high chamber in $X$. On it one can write $`H_x w=\sum_i\lambda_i(x)r_i`$ with nonnegative coefficients for every word $x$. Indeed the chosen-minus-other comparison inequalities define the chamber, so this follows by polyhedral cone duality. Use zero coefficients at identically zero gaps. The **support** of a label on a chamber is its set of words with positive coefficient. Stability means equality of this set across a common facet where its gap stays positive in the relative interior.

Use the [published stability proof, equations (4) and (5)](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-sum-links/stability.md#physical-comparisons) with its [review](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-check-links/review.md). Here $K$ denotes its separation constant, not the pyramid. Retain the constants of that proof, in particular $`K\ge g`$, $`M\ge2g`$. With $`0=y_0\le y_1\le\cdots\le y_g`$ the sorted gaps with an initial zero, it installs comparisons of gaps

```math
 \begin{aligned}
 b_j&=(y_j-Ky_{j-1})_+,& c_{ji}&=\min\{b_j,(r_i-Ky_{j-1})_+\},\\[0pt]
 p_i&=2g r_i-\sum_j c_{ji},&
 F_{ji}&=\min(p_i,M b_j),& G_{ji}&=M b_j-F_{ji}.
 \end{aligned}                                                              \qquad (1)
```

The review gives simultaneous stable identities using these dedicated comparisons alone. In particular $`g r_i\le p_i\le2g r_i`$. Coefficients at group $j$ for a word can be positive only if $`b_j\gt0`$ in the chamber interior and the group at or above $`y_j`$ contains some positive $`\lambda_i(x)`$. We use the exhibited coefficients. The new graph refines these chambers, so start by restricting them to each full refined chamber. Two adjacent full chambers have either the same old chamber or old chambers sharing a facet.

## Removing a common part on a separated rank

Let $`H=(M+1)K+2g`$. Define

```math
 t_j=\min\big((r-Hy_{j-1})_+,(y_{j+1}-Mr)_+\big),\qquad t=\sum_j t_j .          \qquad (2)
```

Omit the second argument for $`j=g`$. A positive $`t_j`$ forces $`r=y_j`$ uniquely, since the preceding gap is smaller and the following gap larger whenever present. Thus at most one such $j$ exists and $`0\le t\le r`$. This handles any number of flat earlier comparisons. On $`t_j\gt0`$ use the following coefficients $`a_{ji}`$ for $F$ and $`M-a_{ji}`$ for $G$.

| Position | $`a_{ji}`$ | $`M-a_{ji}`$ |
|---|---|---|
| $`r_i\lt r`$ | $0$ | $M$ |
| $`i=z`$ | $2g-1$ | $M-2g+1$ |
| $`r_i\gt r`$ | $M$ | $0$ |

Install two new dedicated comparisons per pair whose gaps are

```math
                   F_{ji}-a_{ji}t_j,\qquad G_{ji}-(M-a_{ji})t_j.              \qquad (3)
```

The products with $`t_j`$ are zero on inactive ranks. For $`i\ne z`$ compute $`a_{ji}t_j`$ directly as $`M\min(t_j,(r_i-r)_+)`$. Indeed an upper gap exceeds $`Mr\ge2r`$ and $`t_j\le r`$. Thus there are no discontinuous choices in the graph.

**Nonnegativity of (3).** Fix an active rank and write $`y=y_{j-1}`$. We have $`t_j\le r-Hy\le b_j=r-Ky`$. For a lower gap $`p_i\le2g y`$, so $`G_{ji}\ge M b_j-2g y\ge M t_j`$. For an upper gap $`p_i\ge g r_i\gt M r`$, hence $`F_{ji}=M b_j\ge M t_j`$. For $`i=z`$, the term $`c_{jz}`$ is $`b_j`$, earlier terms are at most $y$ each and later ones vanish. Hence

```math
          (2g-1)r\le p_z\le(2g-1)r+Ky .
```

This gives $`F_{jz}\ge(2g-1)t_j`$. Also $`G_{jz}\ge(M-2g+1)r-(M+1)K y\ge(M-2g+1)t_j`$, as required.

## Stability after the split

Use the final physical comparison $T$ with signed gap $`\max(-t,\min(t,f))`$. This is realized by comparing the two slots of that signed expression. Its absolute gap is $t$ because $`|f|=r\ge t`$. All operations, including the additional maxima that compute this signed expression, are paid. The extra cost after (1) is $`O(g^2(1+\log M+\log K))`$ by signed slot arithmetic and binary addition chains. The entire augmentation has the same coarse fifth-power bound in first-stage size as the cited review.

On a full high chamber transfer the old coefficients at $`F_{ji},G_{ji}`$ to the two corresponding residuals (3). Give the old labels zero. Where $`t\gt0`$ in the interior, use the unique active rank $j$ and give $T$ the sum of these old coefficients multiplied respectively by $`a_{ji},M-a_{ji}`$ over $i$. Otherwise give $T$ zero. As usual discard coefficients at identically zero residuals, **after** forming the sum. Each assignment is nonnegative and the terms subtracted in (3) are exactly restored by $T$. The identity extends to the closed chamber by continuity.

If a residual stays positive at a link, the corresponding old gap does too, so its support is stable. At a link where $t$ stays positive, the same rank is active on both sides and the lower and upper labels are the same by strict separation. For each positive multiplier in the table, the old gap is at least that multiplier times $t$ there. Thus the new support at $T$ is a union of the same stable supports on the two sides. Auxiliary supports are empty. This proves stability on every strict link, even away from the required walls.

## The whole incident identity

Take a simple $x$ wall point generic for this extended graph. Among the first-stage comparisons, all except $Z$ are strict or local identities. On the nearby high side, $`r=m_x H_x w`$ is arbitrarily small and positive. Let $j$ be its rank there. There are only zero gaps below it and any gaps above it stay bounded away from zero as we approach this point. Thus $`t_j=b_j=r`$ near the point on both open sides. The signed gap of $T$ equals $f$ there. It switches strictly with the orientation of $Z$.

Evaluate the original first-stage identity of $x$ at the wall from the incident high chamber. Nonnegativity forces zero coefficients at every strictly positive gap, leaving only $`\lambda_z(x)=1/m_x`$ by (1) of the link argument. In the published assignment, only group $j$ can then carry $x$. Smaller ranks have zero $b$ and larger active groups exclude $Z$. At group $j$ the lower gaps have $`p_i=0`$, upper ones have $`p_i\ge M r`$ sufficiently close to the wall, and $`p_z=(2g-1)r`$. Thus **all** residuals (3) at this rank vanish on a high-side open set. They vanish throughout its full refined chamber by linearity. The entire identity of $x$ there is

```math
                              H_x w = t/m_x.
```

The conclusion applies to every incident full high chamber by the same neighborhood calculation. The index $j$ can change between patches. The paid comparison $T$ is fixed. This does not bound how many sets it carries on separated regions or how its own antecedents are shared.

## Checks

[Bands.lean](Bands.lean) checks the inequalities in the three cases from the displayed bounds, the rank-side formula, signed clipping, the finite sum of transferred weights and the support union. [The replay](links.py) also checks the split for 343 exact gap tuples with four labels, including ties. Counts by isolated rank were 8, 24, 24 and 8. All eight cases with $`t=r=1`$ exhausted both members of each pair at that rank. Only the scalar inequalities were tested on arbitrary tuples. The physical graph, links and application of the published stable choices are written proofs. [Replay commands and verification limits](links.md#evidence-boundary) apply to both notes. Independent review and priority remain open.
