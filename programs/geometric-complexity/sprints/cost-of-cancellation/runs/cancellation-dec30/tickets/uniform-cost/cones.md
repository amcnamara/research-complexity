# How many entire vertex cones can an inner lift match?

This is a proposed extension of the [reviewed depth restriction](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-depth/review.md) at `8cc0adacd0a635709d6830de6c9320275e05a665`. That argument takes an exact Minkowski identity through every step. Here the positive image can be strictly too small. The aim is to tolerate failures outside a set of vertex cones whose density can itself be exponentially small.

## Partial agreement

Let $`C_N`$ denote the hull of $`p(x)`$ consisting of binary singles and unordered distinct pair products on $`N`$ bits. Let $`Q,R`$ be nonempty real polytopes with

```math
R\subseteq C_n+Q.
```

A word $`x`$ is **covered** if $`h_R=h_{C_n}+h_Q`$ throughout the closed normal cone of $`p(x)`$ in $`C_n`$. Equivalently, require equality everywhere that $`x`$ wins uniquely, by continuity. Assume $`R`$ has a real lift with $`b`$ inequalities, equations free, unbounded fibers allowed. Assume $`h_Q`$ has a signed affine and binary maximum DAG on all real prices with at most $`B\ge1`$ maxima and at most $`H`$ maxima on any path. Take integer budgets. Put

```math
K=12B,\qquad \ell=\lceil\log_2(2nK)\rceil,\qquad m=n-H\ell .
```

For $`m\ge1`$ the covered fraction $`\delta`$ satisfies

```math
\delta \le (b+1)(2/3)^{m-H}. \qquad (4)
```

Thus the cost of retaining relative density is at most one further bit in the exponent per layer, in addition to the stated register length. This says nothing about agreement on a single price in each cone.

## Conditioning the square on a surviving word

In one round write $N\le n$, $d=N-\ell\ge 1$, $M=2^\ell$. Split the bits as $(x,y)$ of lengths $d,\ell$. For a flip mask $f$ write $\rho_f(y)$ for the integer with bits $y_j$ flipped wherever $f_j=1$, least significant bit first. This is affine in $y$. Choose independently and uniformly

* $`a\in\{0,\ldots,K\}^d`$,
* $`s\in\{0,\ldots,M/2-1\}`$,
* all $`M`$ masks $`f`$ (choose one).

Take the price $`u`$ given by the nonconstant coefficients after reducing bit squares in

```math
-\big(s+a\cdot x-\rho_f(y)\big)^2. \qquad (5)
```

Since $dK\le M/2$, each $x$ has exactly one winning extension. The constant omitted in (5) changes no winner. Coordinate projection $\pi$ to the retained singles and pairs therefore gives $\pi F_{C_N}(u)=C_d$, where $F$ includes all maximizers.

At the first remaining maxima the slot differences are affine in prices. Call a comparison visible if some coefficient on a retained coordinate is nonzero. We want every visible comparison to be strict. For any **fixed word** $`(x^*,y^*)`$, there are exactly $`(K+1)^d M/2`$ trials where it wins, since $`a,s`$ determine the unique successful mask. To count failures inside these trials fix $`f`$ instead, and substitute

```math
s=\rho_f(y^*)-a\cdot x^* .
```

Ignore the range of $`s`$ for this upper bound. In the resulting centered square the coefficient of $`a_i^2`$ in the price vector occurs only on the retained single $`i`$ and there equals $`2x_i^*-1`$. The coefficient of $`a_i a_j`$ for $`i\ne j`$ occurs only on their retained pair and equals $`-2`$. This follows by expanding $`(x_i-x_i^*)^2`$ and $`(x_i-x_i^*)(x_j-x_j^*)`$. Consequently each visible difference remains a nonzero polynomial of total degree at most two, including with arbitrary biases and discarded-coordinate terms.

On a grid of side $`K+1`$ its zero count is at most $`2(K+1)^{d-1}`$. For the general degree bound, expand in the last variable to degree $`r`$. The leading coefficient has total degree at most the original degree minus $`r`$. Use induction on its exceptional slices, and at most $`r`$ roots elsewhere, starting with the univariate bound. A union bound over the comparisons and masks gives conditional failure at most

```math
\frac{2BM(K+1)^{d-1}}{(K+1)^d M/2}=\frac{4B}{K+1}\lt\frac13 .
```

This conditioning matters. An additive loss in the probability of survival could wipe out the entire covered set. Instead each covered word wins on a successful trial with probability at least $`2/(3M)`$. By summing these incidences, some successful trial retains at least two thirds of the old covered **fraction**, since the number of words falls by $`M`$. If the old fraction is zero the desired inequality is immediate. The averaging selects one common trial for the lift and the graph.

## Passing an inclusion through a tie

Use the successful trial with a surviving covered word. Equality holds at $`u`$ by coverage, so

```math
R'=\pi F_R(u)\subseteq C_d+Q',\qquad Q'=\pi F_Q(u).
```

The equality at this base price is necessary to take faces in the inclusion. Add one free equation fixing the objective value in the old lift and project. This uses no further inequalities.

For a surviving covered $`(x^*,y^*)`$ and any $`v`$ at which $`x^*`$ wins on $`C_d`$, the old word wins at $`u+t\pi^\top v`$ for all sufficiently small positive $`t`$. The finite losers at $`u`$ have strict gaps and ties there are resolved within its face. Differentiating the equality on this ray gives $`h_{R'}(v)=h_{C_d}(v)+h_{Q'}(v)`$, because the right derivative of support is support of the full exposed face in that direction. Thus each retained word is covered on the new cone. There is no double counting since extensions are unique.

For $`Q'`$ use the reviewed slope network. Pass linear parts through affine nodes and keep all slots tied at each maximum. Every first maximum can be replaced by one fixed winner, since ties there have identical projected slopes. Heights measured in maxima from inputs or constants fall from $`h`$ to at most $`\max(0,h-1)`$ at each node by induction, even for skip wires. Costs never increase under reuse. Repeat $`H`$ rounds, even if the network becomes affine sooner. At the end the negative support is linear, since it is affine and zero at the origin. The corresponding summand is a point by testing opposite directions. Translating gives a polytope $`T\subseteq C_m`$ of lift cost at most $`b`$ containing a fraction at least $`(2/3)^H\delta`$ of its binary generators. In fact a covered word is attained at its uniquely exposing signed single prices, and inclusion forces the attaining point to be that generator.

## Terminal estimate with missing columns

Suppose $`T\subseteq C_m`$ contains the generators indexed by $`V`$. For each subset $`A`$ of the $`m`$ labels use the valid bound one on the sum of singles in $`A`$ minus twice the sum of internal pairs. On column $`X\in V`$ the slack is $`(1-|A\cap X|)^2`$. This includes the empty row. Rows can be loose even when nonempty. LP duality on the lift, using one fixed preimage per column, writes each row as a nonnegative combination of its $`b`$ constraint slacks plus a nonnegative constant (one minus the row optimum). Equations have zero slack. Thus $`b+1`$ rectangles cover all disjoint pairs present and avoid singleton intersections.

By [Kaibel and Weltge, Theorem 1 proof and Lemmas 1–2](https://arxiv.org/pdf/1307.3543v6#page=3) ([journal](https://doi.org/10.1007/s00454-014-9655-9)), one such rectangle contains at most $`2^m`$ disjoint pairs, also after deleting columns. Indeed partition disjoint pairs by last bit absent, on the left, or on the right. After deleting it, the latter two classes are disjoint by the cross-intersection condition. Union either with the absent class and apply induction to the two unions, starting with one pair at zero bits. Hence

```math
\sum_{X\in V}2^{m-|X|}\le (b+1)2^m.
```

The same inequality holds after **any** bit flips, since complementing bits acts by an affine automorphism on the singles and products and transports the lift. Over all flips each word contributes $`3^m`$ in total. Therefore $`|V|/2^m\le (b+1)(2/3)^m`$. Combining with the retained fraction proves (4). Only the rectangle bound is imported in this step.

## A price distribution with a different guarantee

There is also a one-price test that does not assume agreement throughout cones. Allow any integer $`K\ge1`$, set $`\ell=\lceil\log_2(2nK)\rceil`$ as before, and require $`m=n-H\ell\ge1`$. Draw the $`H`$ nested prices by (5) independently **without inspecting either representation**. Finish with independent uniform signs on the remaining singles, zero pair prices. Prioritize earlier prices lexicographically, padding by zeros on discarded coordinates. More precisely, add the successive prices with factors $`1,t,\ldots,t^H`$ and ask for equality for arbitrarily small $`t>0`$. Then

```math
\Pr[\text{equality}]\ \le\ \frac{2BH}{K+1}+(b+1)(2/3)^m. \qquad (6)
```

For unconditioned sampling, fix $`s,f`$ and use the same quadratic argument with single coefficient $`-1`$ instead of $`2x_i^*-1`$. The chance of any failed separation is at most $`2BH/(K+1)`$ by conditioning on earlier choices. A strict support gap at any priority rules out equality at later priorities by finiteness of the polytopes' vertices. Otherwise take faces in the inclusion successively, as above. The terminal uniform signs independently select one of $`2^m`$ generators uniquely. Equality requires that it belong to $`T`$, so the terminal estimate applies. Finitely many direction tuples are tested, but the sufficiently small scale may depend on the pair. This is neither a fixed-radius integer test nor a volume estimate on a standard price distribution.

[Density.lean](Density.lean) checks the conditional loss arithmetic, incidence averaging and terminal double count given the corresponding numerical hypotheses. The centered polynomial, grid zero bound, geometry, rectangle argument and lexicographic test are hand proofs. The square register, slope rule and height repair are inherited from the review cited above. The proposed additions are relative retention under conditioning, partial agreement, and their use for negative sensitivities. No independent verdict or priority claim.
