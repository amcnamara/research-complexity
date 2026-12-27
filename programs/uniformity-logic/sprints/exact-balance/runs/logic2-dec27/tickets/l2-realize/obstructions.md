# Edge agreement can give a wrong answer at the prescribed size

REALIZE · [realization](../../../../../../OBLIGATIONS.md) · [brief](../../../../SPRINT.md) · [checks](cycles.py)

Fix a radius $`R\ge1`$. Use **one** simple undirected graph of degree at most three. Its vector $h$ counts unmarked induced rooted $R$-balls up to isomorphism, exactly, with no boundary degree annotations. Write $`n=\sum_\tau h_\tau`$. The LOCAL interface takes smaller-radius counts by summing over truncations, then caps them. Write $a$ for all such capped data. For any correct finite table of root answers $`w_\tau(a)\in\{0,1\}`$, exact balance at positive size is

```math
2\sum_\tau w_\tau(a) h_\tau=n.
```

All these operations are Presburger by branching on $a$. Enlarge $R$ if necessary. I use only correctness on actual graphs. For example, a Hanf threshold $t$ at radius $r$ in the marked language suffices with $`R=\max(1,2r)`$. Only centers within distance $r$ see the singleton. The larger ball lists them and their entire old and new balls. Subtract their old contributions from the global unmarked totals and add the marked versions. A cap of $`t+3\cdot2^r-2`$ before subtraction preserves all comparisons to $t$. Compare [Dawar and Kopczyński, Theorem 5.1](https://arxiv.org/pdf/1609.01789v4#page=12) and the [prior two-name analysis](https://github.com/amcnamara/research-complexity/blob/fc49d11bdf3fbabbffe70ac59fdcfda44104bbb5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-degree/review.md). Neither the minimum radius nor the choice of caps is needed here.

## A simple incidence graph still misses closure

Give each prospective vertex a copy of its ball. Pair the incident ports by a simple graph on those vertices, using each port once. On each pair require that the two views can occur at the indicated ends of an edge in *some* graph, with the indicated ports and an isomorphism on the overlap. Require the reverse identification to be the inverse. This includes integral reverse counts and distinct neighbors. No simultaneous naming of third vertices in different overlaps is assumed.

The first prediction holds already at radius one. Put the rooted triangle at every vertex of a longer cycle with even order indivisible by three. Each pair can use a real triangle. Every realizing vertex would have two adjacent neighbors, themselves of degree two, forcing disjoint triangles. Divisibility repairs this particular vector.

Here is a failure even for **existence at that size**. Use a singleton $F$ and define

```math
\begin{aligned}
 N(x)&=\exists y\,(E(x,y)\land F(y)),\\[0pt]
 D(x)&=\neg F(x)\land\neg N(x)\land\exists y\,(E(x,y)\land N(y)).
\end{aligned}
```

Require at least two distinct members of $N$, no adjacency inside $N$, exactly one member of $D$, and

```math
\forall x\forall y\bigl(D(x)\to(E(x,y)\leftrightarrow N(y))\bigr).
```

Use existence and pairwise equality for uniqueness and shadow the other name in unary abbreviations. Everything uses only two names. The mark and the unique distance-two vertex now have the same neighborhood. Neighbors of the mark cannot exit this component, by the definition of $D$. The component is $`K_{2,k}`$ with $`k=2`$ or $`k=3`$ and the mark in a side of size two. Conversely every such mark passes. A four-cycle contributes four successes, $`K_{2,3}`$ contributes two and every other component contributes zero.

Take any odd $`m\ge5`$, $`n=2m`$, and $`R\ge3`$. Propose $m$ copies of the rooted four-cycle and $m$ isolates. The rule can be read directly at radius three. It scores exactly $m$. Even a table correct only on actual graphs gives these scores for all sufficiently large $m$ under fixed caps, by comparison with large disjoint unions of four-cycles and isolates having identical capped data.

Pair the ports on a length-$m$ cycle and leave the isolates alone. Number each local cycle modulo four with root zero. Identify each successive pair by subtracting one, so the outgoing neighbor becomes the new root and the old root becomes the incoming neighbor. Each overlap sees the entire four-cycle. After four steps these charts identify the root with itself but the incidence walk reaches a different vertex. At radius three the full component is forced. Moreover **no graph** can balance at this size since $m$ is odd. This refutes independent edge identifications. Requiring simultaneous witnesses for the identifications or simply counting these bounded components would exclude this example.

## Even giving the clock to a fixed arithmetic test

The next deduction uses the [proposed exact universal clock](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/inspection.md). It is conditional on its **exact yes and no equivalence** for a specified encoding. No assumption that the complexity classes differ is needed. The [current review](https://github.com/amcnamara/research-complexity/blob/094b6e5328474ac2c8a4dad5bc922814bd8c9f4c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-review/review.md) confirms the universal implication under the compiler premise. The [earlier review](https://github.com/amcnamara/research-complexity/blob/fc49d11bdf3fbabbffe70ac59fdcfda44104bbb5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-squares/review.md) covers the square compiler and excludes the universal step.

Use the permissible linear encoding with raw payload $x$ after length fields. For machine code $d$ write $`P(z)=1^{|z|}0z`$. Use either $`P(d)P(x)P(1^a)`$ as in the current review or $`P(d)P(x)1^a`$ as in the [CLOCK handback](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md). Fix one convention throughout each construction. Let $j$ be the integer with binary expansion one followed by this string. The relevant sizes are

```math
 T(j)=2j+3+(j+2)^D,\qquad n(j)=2c(T(j)+1)^2
```

with fixed positive integers $c,D$. Give the test even $j$ itself. Allow a **fixed one-parameter Presburger formula** in histogram and auxiliary integers with coefficients in $`\mathbb Z[j]`$, Boolean operations and arbitrary ordinary integer quantification. This includes multiplication of an unknown count by the exact side, time or area. It includes all fixed incidence balances, divisibilities by constants, bounded lists of overlap types, caps and the exact half equation expressible this way. It excludes products of two independent unknown counts, arbitrary preprocessing of bits and a formula growing with the input.

**Claim.** Any such relaxation retaining all actual yes instances accepts infinitely many **well-formed no instances at the correct time and square size**. If it includes the total, caps and score equation above, each accepted vector there is unrealizable.

Indeed the projected set of $j$ is eventually periodic by [Bogart, Goodrick and Woods, Theorem 1.15, Property 1](https://arxiv.org/pdf/1608.08520v2#page=6) (Discrete Analysis 2017, [published version](https://doi.org/10.19086/da.1254)). Apply the theorem to the family of possible histograms, with nonnegativity constraints. Let a positive eventual period be $p$. Fix a machine accepting exactly all-zero words in linear time. For every sufficiently large length $L$ compare $`0^L`$ with the $L$-bit zero-padded representation of $p$, using the same machine and $`a=L+3`$. The two integers differ by $`p\,2^{2a+1}`$ or $`p\,2^a`$, respectively. They lie past the threshold in the same residue class. One accepts and the other rejects within the budget. Thus both pass the relaxation and the latter contradicts exactness. Strict increase gives distinct sizes as $L$ grows. The argument works whenever the code has a common prefix and suffix around the raw equal-length field. For other encodings the required hypothesis is pairs of opposite answers congruent for every fixed modulus arbitrarily far out.

This rules out a restricted arithmetic representation even after an exact square and timer filter. Fixed Presburger incidence alone already fails on any infinite scaled-square spectrum by eventual periodicity. On an all-times square control a test supplied with a candidate side as parameter could verify the square equation and accept every genuine side. The two-word obstruction needs the payload. The proof gives no charge for a general unary algorithm, which for example could inspect the raw field in these pairs. Computing the two numerals costs polynomial time in $L$ for fixed clock and period. Writing the corresponding unary sizes costs their full length. The argument gives no small numerical bound on the period.

## Evidence

[The replay](cycles.py) enumerates all 12,911 labelled simple subcubic graphs through six vertices, comparing unary set evaluation with an independent component classification at every root. It checks 50 wrong cycles and the input arithmetic for periods one through 256 for each suffix convention. The mock code and exponent in the latter test illustrate the arithmetic only. The implications above are hand deductions. There is no independent review or priority claim.

[Kopczyński and Tan, Corollary 2.2 and Theorems 5.2 and 5.4](https://arxiv.org/pdf/1304.0829v4#page=4) treat ordinary two-variable counting spectra and regular incidence realizations. The proposed charts additionally demand shared vertex identities around cycles. [Csóka, Theorem 1](https://arxiv.org/pdf/1108.4995v3#page=3) concerns variable input sets of allowed rooted neighborhoods and limit or infinite objects. The examples here keep the rule fixed and prescribe the finite size. The one-parameter theorem was already in the [sprint search list](../../../../sources.tsv). Its application to two valid clock words is a deduction here.
