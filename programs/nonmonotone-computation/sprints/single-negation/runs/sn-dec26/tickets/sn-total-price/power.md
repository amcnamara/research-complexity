# Eliminating the number of lists

There is a bound independent of $t$ with exponent $`4/3`$ in place of the requested exponent one. For a deduction using only the graph properties tested here, even an arbitrarily small fixed improvement in this exponent is impossible.

## The price inequality for actual lists

Use the [model in (2)](bound.md#model-and-estimate), with $`U=\sum_i T_i`$, $`T=(1+b)U`$, $`d=m+1`$ and $`a=S_1(h)+1`$. Then

```math
\begin{aligned}
M &\le O\left(d^{11} T+d^{25/3}\left(\frac{U^2R^2}{a}\right)^{1/3}\right),\\[0pt]
\frac{M}{a} &\le O(d^{11})\left(\frac{T+R}{a}\right)^{4/3}.
\end{aligned}
\qquad (20)
```

Both bounds hold on arbitrary promises with $M$ the separator price and $`a\ge1`$ fixed throughout.

**Proof.** For each individual list the [rank-zero case of the previous (2)](https://github.com/amcnamara/research-complexity/blob/a33ddcf932b8f380013be616967ee01561fd107b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-reverse/rank.md#model-and-estimate) gives $`M\le B T_i^2/a`$ with $`B=C_1d^3`$. Indeed take the zero approximating matrix. The weighted row error is at most the mass, which is at most $`T_i/a`$. Use $`T_i\ge a`$ and $`1+d^2/a\le2d^2`$ in that result. Equivalently the ordinary inverse-square sampling bound suffices.

Summing the resulting lower bounds on **each** list and combining with [the new (2)](bound.md#model-and-estimate), choose $`A=C_2d^{11}\ge B`$. We have

```math
a M t^2\le B U^2,\qquad M\le A(T+tR).
\qquad (21)
```

Either $`M\le2AT`$ or $`M\le2AtR`$. In the latter case square the bound and multiply by $`aM`$. This yields

```math
aM^3\le 4 A^2 B U^2 R^2 .
\qquad (22)
```

Taking cube roots proves the first line of (20). In either case $`aM^3\le 8A^3(T+R)^4`$ using $`a\le U\le T`$, which gives the second line. In particular, if $`M/T`$ grows faster than any polynomial in $m$, eventually one eligible product needs positive price

```math
R\ge \Omega\left(\frac{M\sqrt{aM}}{d^{25/2} U}\right).
\qquad (23)
```

Its price then exceeds $`\sqrt{aM}`$ by a superpolynomial factor. Neither the number of lists nor a cap on individual test sizes enters (23).

## A sharp exponent for the graph argument

Keep the source-charged promise of [the matching experiment](graphs.md#parameters-and-a-genuine-price-for-comparison), but now choose a different number of matchings. In its notation take

```math
F=M/a,\qquad r=\lfloor F^{1/4}\rfloor,\qquad t=2kr,\qquad b=1.
```

Use $d$ for the base length plus one in this paragraph. The tagged length plus one is within an absolute constant factor of $d$. The same per-list budget $P$ and the same bound for holes in [the matching proof (18)](graphs.md#matchings-as-a-test-of-the-estimates) give

```math
\frac{T}{a}=\frac{2tP}{a}\le O(d^{9/2}r\sqrt F),\qquad
\frac{\widehat R}{a}\le O(d^7 F/r),\qquad
\frac{T+\widehat R}{a}\le O(d^7 F^{3/4}).
\qquad (24)
```

Here $T$ is the aggregate **reference** price and $`\widehat R`$ uses the prescribed graphs in place of the exceptional pairs. This choice still has $T$ below the direct circuit threshold. The list lower bound in (21) holds for this reference price because genuine lists on the same promise attain it. The graph argument for bounded degree still gives the second bound in (21) with $`\widehat R`$. Both probability estimates, the one-sided corrections and the ordering wires continue to hold.

Since $F$ grows faster than every polynomial, any estimate

```math
F\le\mathrm{poly}(d)\left((T+\widehat R)/a\right)^\alpha
```

with fixed $`0\le\alpha\lt4/3`$ fails on (24). The original calibration in (17) made $T$ negligible compared with the product term. This calibration balances their upper bounds to test the exponent. [The realizability lower bound (19)](graphs.md#the-cost-of-actually-causing-these-exceptions) still excludes these graphs at the reference price. Thus (24) makes no lower-bound claim about the best exponent for actual prescribed lists.

## Formal scope

[Price.lean](Price.lean) verifies the dichotomy giving (22) and the fourth-power inequality used for (20) from the two assumptions in (21) and the indicated scalar inequalities. The circuit bounds, the cube roots, the graph example and the asymptotic comparisons are hand deductions. The [pinned replay](checks.md#replay) also checks this file if `Price.lean` is substituted for `Rates.lean` in the last command. Lean 4.19.0 accepts both declarations with warnings as errors. The printed axiom sets contain only `propext`, `Classical.choice` and `Quot.sound`.
