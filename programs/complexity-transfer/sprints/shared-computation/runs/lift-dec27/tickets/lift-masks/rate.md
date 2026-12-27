# The cost of eliminating one coordinate

The [mask proof](proof.md) answers the exact-layer question. How much stronger could its estimate be if the first letter were handled more carefully? This note gives the optimal factor for the following induction when the independent constant probability is small. It improves the finite bound, and explains why the cubic dependence on the desired codimension fraction persists in this method. All logarithms here are natural.

## The operation

Use the uniform row and orientation laws and independent constant flags of probability $`p\in[0,1]`$. Write $`\nu_p`$ for this **normalized** probability. Fix $`0\lt s\lt1`$. At a designated first coordinate, choose a rectangle of tails and one of the following requirements.

* Free the coordinate. For **every tail pair** in the chosen rectangle, both output bits must be attainable by prefixing that pair to form a member of the given rectangle. Put $e=0$.
* Fix a common output bit. For every chosen tail pair that bit must be attainable in the same way. Put $e=1$.

The prefix inputs may depend on the tail pair and requested bit. They may use any types of table, including different types for different witnesses. Let $M$ be the largest $`s^e\nu_p(R')`$ over these tail choices $`R'`$. Empty rectangles have score zero. Let $`D(p,s)`$ be the least factor such that $`\nu_p(R)\le D(p,s)M`$ for every dimension and rectangle at this designated coordinate. Positive parent mass gives positive score by taking any positive-mass pair.

Prefixing a cube as in the hand proof gives

```math
\nu_p(R)\le D(p,s)^n s^{k(R)}. \qquad (7)
```

The test is local. Replacing a tail pair by a different pair with the same decoded word, optimizing the order of elimination against the rectangle, or retaining a collection of rectangles could change the cost.

**Sharp factor.** Set $`r=\sqrt{1-s}`$. For $`p\le1/10`$ or $`r\le1/9`$,

```math
D(p,s)=\max\left\{1-p+\frac p s,\ \frac{1-pr}{s}\right\}. \qquad (8)
```

The lower bound holds for every $p,s$ in the stated domain of the operation. No lower bound on this factor is an upper bound on the complexity of the lifted relation.

## Two necessary costs

For each fixed tail of one party, its type is the set of first symbols with which that tail is accepted by that party. The following lists give relative masses of disjoint tail types on each side. Scale each side by any sufficiently small positive constant and use the empty type elsewhere. All ratios are unchanged. Dyadic approximations can be implemented by partitioning uniform tail bits, using only the orientation bits on Bob's side. Taking limits is valid because a maximizing tail rectangle may take whole types, so its score is the maximum of finitely many continuous expressions.

**First example.** All rows allow both prefixes. Bob allows all four tables on tails of mass $s$, only constant zero on mass $`1-s`$, and only constant one on a further mass $`1-s`$, up to the common scaling. Thus the mixed average is $s$ and the constant average is one. A free output can keep just the first class. Either fixed output keeps mass one. Hence $`M=s`$ in these units. The ratio is $`1-p+p/s`$.

**Second example.** Alice and Bob each have a flexible type of mass $`1-r`$ allowing every prefix. Each also has two rigid types of mass $r$ apiece. For Alice these allow just one of the two bits. For Bob they allow just one of the two mixed tables. The row average and Bob's mixed average are one, while his constant average is $`1-r`$. The parent mass is $`1-pr`$.

A free extension must use only flexible tails on at least one side, since any pair of rigid types determines the first bit. Its best score is $`(1-r)(1+r)=s`$. For a fixed bit, if both sides include rigid types, each can include at most one rigid type, since those two prefix bits must have the specified sum. Each then has mass at most one and equality is possible. If one side is entirely flexible, the mass before the charge is at most $s$. Thus $`M=s`$ and the second ratio follows.

## Sufficiency

Consider a rectangle of positive parent mass. Normalize the Alice tail masses so that the average mass of her two sections is one. Scale Bob's tail masses so that the best charged child has score one after both scalings. Write $`1+a,1-a`$ for the row union and intersection masses, and $`1+w,1-w`$ for the row section masses in decreasing order. Both $a,w$ lie in $`[0,1]`$.

Write $m,c$ for the mixed and constant section averages in the new units, and $u$ for the mass of Bob tails allowing both mixed prefixes. The scaled parent is $`(1-p)m+pc`$. The four choices in the hand proof, including the free extension from both mixed prefixes, give

```math
sm\le1,\quad (1-a^2)m\le1,\quad s(1+a)c\le1,\quad (1+a)u\le1 . \qquad (9)
```

We also have

```math
c-u\le 4(1/s-m). \qquad (10)
```

To see this, for a fixed Alice prefix $i$ and desired output $z$, take every Bob tail allowing *some* first table with entry $z$ at $i$. Average this mass over the two choices of $z$ and write it as $`m+e_i`$. The baseline $m$ uses just the mixed tables. Thus $`e_i\ge0`$. Order the two prefixes as for the row sections. Then

```math
s(1+w)(m+e_0)\le1,\quad s(1-w)(m+e_1)\le1,\quad c-u\le e_0+e_1 .
```

For the last inequality, inspect a single tail. With both mixed tables the left contribution is nonpositive. With neither, each constant table adds its bit for both Alice prefixes. With just one mixed table, each available constant adds a new bit at exactly one prefix, contributing half a unit after averaging over $z$.

Put $`x=sm`$. If $`x\le3/4`$, (10) follows from $`sc\le1`$. Otherwise $`wx\le1-x`$, so $`w\le1/3`$. Now $`se_0\le1-x`$ and $`(1-w)se_1\le 1-x+wx\le2(1-x)`$. Hence $`se_1\le3(1-x)`$, proving (10).

First suppose $`p\le1/10`$. Compare the scaled parent to the two terms of (8).

1. If $`a\le p`$, use (9). Multiplying the desired first bound by $`1-a^2`$, the difference between its right side and the resulting upper estimate on its left is

```math
(1-a^2)(1-p+p/s)-\big((1-p)+p(1-a)/s\big)
=\frac a s\big(p-a((1-p)s+p)\big)\ge0 .
```

2. For $`a\ge p`$, (10) bounds the parent by $`(1-5p)m+pu+4p/s`$. If $`a\ge r`$, use $`m\le1/s`$ and $`u\le1/(1+r)`$. This gives $`(1-p)/s+p/(1+r)=(1-pr)/s`$.

3. For $`p\le a\le r`$, use $`m\le1/(1-a^2)`$ and $`u\le1/(1+a)`$. Subtract the resulting estimate from $`(1-pr)/s`$ and multiply by $`s(1-a^2)`$. The difference becomes

```math
(r-a)\big((1-5p)(r+a)-p(1-r)(1-a)\big)\ge0 .
```

Indeed $`1-5p\ge1/2`$ and $`r+a\ge2p`$. This proves the upper bound in the first range.

The two costs in (8) agree at $`p_*=r/(1+r)`$. For $`r\le1/9`$ we have $`p_*\le1/10`$. From $`p_*`$ to one the first cost dominates. Use the bound at $`p_*`$ on the **same scaled section masses** and $`c\le1/s`$ at one, then interpolate linearly. The estimates did not impose any particular distribution on the tail types. This proves the second range.

## Consequences for the ticket

For $`q=t/n\le9/89`$, with $`0\lt t`$, choose the unique $`0\lt r\le1/9`$ satisfying $`q=r/(1+r-r^2)`$. The right side increases from zero to $`9/89`$ on this interval. Use $`p=p_*`$, $`s=1-r^2`$ and $`D=1-p+p/s`$. Then $`p/(sD)=q`$ and $`(1-p)/D=1-q`$. Dividing (7) by $`D^n`$ therefore gives the weighted inequality (2) of the hand proof with this larger $`r\gt q`$ in the charge. Conditioning as before yields

```math
\mu_t(R)\le(n+1)(1-r^2)^{k(R)-t} . \qquad (11)
```

For instance $`r=1/10`$ gives $`q=10/109`$ and $`s=99/100`$. This strengthens (1) when $`k(R)\gt t`$. The earlier bound works on every interior layer and has a separate Lean proof.

**Rate in this induction.** Return to arbitrary $p,s$ and $`D=D(p,s)`$. Let $`\delta=h/n`$ and $`\lambda=-\ln s`$. Summing (7) over a cover with minimum valid codimension $h$ gives a log lower bound per coordinate of $`E=\delta\lambda-\ln D`$. If $`E\gt0`$, the first necessary cost in (8) and weighted arithmetic-geometric mean imply $`p\lt\delta`$. The second cost implies

```math
1-pr\lt s^{1-\delta}\le 1-(1-\delta)r^2,\qquad
r\lt\frac p{1-\delta}.
```

Here take $`0\lt\delta\lt1`$ and use the tangent inequality for the concave power. Uniformly as $`\delta\to0`$,

```math
E\le(\delta-p)\lambda
\le(\delta-p)p^2(1+O(\delta))
\le(4/27+O(\delta))\delta^3 .
```

The last maximum uses $`p=2\delta/3`$. The original proof attains the leading constant by (6) with $`q=2\delta/3`$. Thus changing only the prefix choice and the independent mask bias cannot remove the cubic loss within this multiplicative induction.

For the **prescribed layer**, put $`\rho=t/n\lt\delta`$. The exponent per coordinate furnished by (7) on the layer is $`E+n^{-1}\ln\Pr_p[|C|=t]`$. It loses at least

```math
J(\rho,p)=\rho\ln(\rho/p)+(1-\rho)\ln((1-\rho)/(1-p)),
```

by comparing to the same binomial atom with bias $`\rho`$, whose probability is at most one. Take $`0\lt\rho,p\lt1`$. If the exponent is positive, $`p\lt\delta`$ and $`J(\rho,p)\le E=O(\delta^3)`$. As a function of its first argument, $J$ has value and derivative zero at $p$, and second derivative $`1/(x(1-x))\ge1/\delta`$ between $p$ and $`\rho`$. Hence $`|p-\rho|=O(\delta^2)`$. The layer exponent is then at most $`(\delta-\rho)\rho^2+O(\delta^4)`$. For a fixed ratio $`\rho/\delta\in(0,1)`$, first taking the large-dimension limit, (1) already attains the leading term. Taking $`\rho=\theta\delta`$ gives leading coefficient $`(1-\theta)\theta^2`$. Its supremum under the ticket's strict $`0\lt\theta\lt1/2`$ is $`1/8`$. The polynomial factor $`n+1`$ and integer rounding do not affect that limit.

## Reproduction and scope

[Sharp.lean](Sharp.lean) checks the arithmetic for the upper bound at $`p\le1/10`$ over the rationals. Its inputs $`x,y,d`$ are $`sm,sc,su`$ and the extra terms are $`se_0,se_1`$. `Masks.sharp` reports only `propext`, `Classical.choice` and `Quot.sound` with Lean 4.19.0 and the [same Mathlib](checks.md). This check takes the section inequalities as hypotheses. The tail constructions, interpolation, and rate comparisons here are hand arguments.

[prefix.py](prefix.py) independently computes the best extension from all available prefix types. It tests all 10,200 pairs of populations of four row tails and three column tails, each with a nonempty prefix set, allowing repeated types, at 17 parameter choices. All 173,400 comparisons pass. Both lower examples give their stated ratios exactly at 78 parameter pairs. The extra test matters. At $`p=1/11`$ and $`r=1/10`$ the script realizes a parent whose ratio to the best of the four original choices is $`31616/31581\gt1090/1089=D(p,s)`$. Allowing the larger unions of prefixes passes. This obstructs reuse of those four choices alone at the stronger charge.

```sh
d="$PWD"/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-masks
python3 -B "$d/prefix.py"
(cd ../math && lake env lean -j 1 -DwarningAsError=true "$d/Sharp.lean")
```
