# Opposite strict comparisons at two prices with exactly the same winners

**Candidate for `faces` and `signed`.** Let $`D=n(n+1)/2`$. At **each** edge $e$ of $`C_n`$ fix the nonzero price $`w_0=-\Delta`$ in [the recoded coordinates](edge.md#an-exposed-join-at-any-two-words), pulled back to the original display. This price exposes a larger face containing $e$. It is chosen before the graph. Suppose one acyclic graph with $G$ physical binary maxima and arbitrary real signed affine gates computes $`h_{C_n}`$ exactly in a neighborhood of $`w_0`$. Allow biases, unrestricted depth, bypass wires and fan-out.

In every neighborhood of $`w_0`$ there are two prices $`w,w'`$ exposing **only** $e$ for which the following bounds hold. A counted maximum must strictly prefer its first slot at one price and its second at the other. A zero comparison at either price earns no credit. In particular each counted maximum ties at $`w_0`$ in the construction below.

| Hypothesis | Number of different physical maxima forced to reverse strictly on one pair of prices |
|---|---|
| $`G=O(D\log D)`$ | $`\Omega(D\log D)`$ |
| $`G=(1/4+o(1))D\log_2 D`$, if attainable | $`(1-o(1))G`$ |
| $`G\le n^p`$ for any fixed $p$ | $`\Omega_p(n^2/\log^2 n)`$, even counting only the comparisons feeding a specified negative expression below |
| Same polynomial budget, with the earlier conflict-matrix premise | $`\Omega_p(n^2/(\log n\log\log n))`$ in that negative expression |

The two methods can select different price pairs. The full segment joining either pair stays in the same open wall. The output on the segment is linear, and centered at either endpoint vertex of $e$ it is identically zero. The reversals need not occur at different times. For bounded absolute error on all real scores these conclusions apply to the graph after dropping biases by scaling. They make no assertion about the signs in the biased approximation.

## The common restriction

Use $`s,t,z,a,c`$ as in [the exposed join](edge.md#an-exposed-join-at-any-two-words). On its face apply the linear readout

```math
 \Pi p(s,t,z)=(s,t,p(z)-s p(a)-t p(c)).
```

This gives $`J=\mathrm{conv}(\{e_1,e_2\}\cup(\{(0,0)\}\times C_{n-2}))`$ in $`d=2+(n-2)(n-1)/2=D-O(n)`$ coordinates. Here $`e_1,e_2`$ are coordinate units. The image is full dimensional and the readout is injective on the face, since the weights of its two endpoints are exactly the first two coordinates and the remaining base vector is recovered with its total weight. Write $`e'=[e_1,e_2]`$. Let $W$ be the hyperplane of equal first two prices and $U$ the relatively open cone in $W$ where this common price strictly beats the entire base.

Take the directional graph at $`w_0`$ with input directions $`\Pi^\top v`$ in recoded prices, followed by the transpose of the recoding if needed. Translate the scalar by the corresponding linear form for the affine coordinate change. At affine nodes drop biases. At strict comparisons follow the winner. At ties keep the binary maximum of the directional inputs. Along each fixed ray this calculates the first-order change **exactly** for small positive steps, by induction, since a strict inequality survives for sufficiently small steps. The output is $`h_J(v)`$ by the face formula. Write $`g\le G`$ for the retained physical maxima. For any finite set of directions choose one common sufficiently small positive step. Strict directional signs at retained maxima become the same strict signs in the original graph. For $`v\in U`$ the original maximizing face becomes exactly $e$. This argument needs no lower bound on the step size.

## The geometric counting input

Use the homogeneous graph on $J$. Its refined facets between labels $`e_1,e_2`$ cover the closed wall by their closures. All are of dimension $`d-1`$ in $W$. By the [cover and section argument](incidence.md#counting-the-pieces-of-a-cover), if there are $M$ such facets then

```math
 M\,U_d(g)\ge (m!)^t,\qquad
 t=\lfloor(n-2)/2\rfloor,\quad m=n-2-t.                           \qquad (7)
```

In (7) $t$ denotes the number of prefix selectors. Indeed each prefix face of the base joins with the endpoint pair to give a different larger face. This uses the same old prefix count once. At $`G=O(D\log D)`$,

```math
 \log_2 M\ge (1/4-o(1))D\log_2 D.
```

The same localization works for (4) of [the lift comparison](incidence.md). First expose $`w_0`$ in both terms and project by the same $`\Pi`$. The preimage of the exposed positive face costs one equation. Rows tight throughout it become equations and may be removed. The projected pair has target $J$. In the proof of (4) replace $D$ in the section bound by $d$, and use the same $`(m!)^t`$ as in (7). Thus the $`\Omega(D^{3/2})`$ conclusion needs simplicity and few projected negative winners only on this restricted pair. A face of a simple polytope is simple. No simplicity of a general projection follows from that fact.

## Why ties cannot explain the separation

Choose one relative-interior point per facet counted in (7). Regard its comparison record as a string in $`\{-,0,+\}^g`$. Say a binary choice vector is compatible if it respects all strict signs. Any two of these points must have opposite strict signs somewhere.

Indeed, otherwise a common compatible vector exists, by choosing either strict sign when present and breaking double ties arbitrarily. Substituting that vector makes every comparison a fixed linear form in the input. Each ternary record is constant on its whole facet interior, so these same substitutions apply throughout both relatively open patches of $W$. Any substituted form zero on either patch vanishes on $W$. All zero positions therefore agree and all strict signs agree as well. A ternary record describes one relatively open convex cell, since the previous choices fix the forms for the equalities and strict inequalities at each step. Identical records cannot belong to distinct facet interiors. This proof uses the common hyperplane and full relative dimension there. Simply counting zeros would fail.

For $N$ strings with this incompatibility property in $h$ positions, let $k$ be the largest number of strict oppositions on a pair. Each coordinate gives a biclique between its positive and negative sets, ignoring ties. Every pair of strings is covered between one and $k$ times. [Alon, Theorem 1.1(ii) and Proposition 1.2](https://web.math.princeton.edu/~nalon/PDFS/gp.pdf#page=2) give, for $`N\ge2`$,

```math
 N\le\sum_{j=0}^k 2^j\binom hj\le 2(2\mathrm e h/k)^k.              \qquad (8)
```

This is the classical neighborly-box bound. Its role here is to count strict oppositions despite arbitrary zero slots. To see the sum directly, for each pair let $s$ be its number of opposing positions. Evaluating $`\prod_{j=1}^k(1-s/j)`$ entrywise gives the identity matrix. Expand in the Boolean indicators of opposition, reducing their positive powers to the first power. A monomial on $j$ positions gives a matrix of rank at most $`2^j`$, by listing the two orientations per position. Rank subadditivity proves the first inequality. For the limiting case use [Alon, Grytczuk, Kisielewicz and Przesławski, v4, Corollary 1](https://arxiv.org/pdf/2212.05133v4#page=2) ([journal paper](https://doi.org/10.1016/j.ejc.2023.103797)). For every fixed $`\varepsilon\gt0`$, $`k\le(1-\varepsilon)h`$ forces $`N\le(2-\delta)^h`$ for some $`\delta\gt0`$. This last inference uses that external theorem.

Apply (8) with $`N=M`$, padding by zeros to length $G$. If $`G=O(D\log D)`$, then $`k=o(D\log D)`$ along any subsequence would make the logarithm in (8) $`o(D\log D)`$. If the leading constant in the second row of the table is attained, then $`\log_2 M\ge(1-o(1))G`$, so the cited corollary gives $`k=(1-o(1))G`$. This is a necessary condition at that scale, with no upper construction asserted.

## Larger polynomial budgets

This part counts only certain original comparisons, trading a smaller rate for a larger class of graphs. The shift is the one in [Hertrich and Loho, Theorem 4.1 and proof](https://arxiv.org/pdf/2411.03006v4#page=12) and [the earlier directional choices](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/choices.md) at `2acd587993a19a7d62c8701be9da2260efed4273`. Here is the binary version with the charge specified.

Normalize the directional graph as hinges $`z_i=\max(0,\ell_i(v)+\sum_{j\lt i}c_{ij}z_j)`$ and a last linear output. Collect coefficients on each physical signal, retaining its identity. For previously formed $`z_j=A_j-B_j`$, split the comparison argument as $`P_i-N_i`$. Put its direct linear form in $`P_i`$. For each positive coefficient put that coefficient times $`A_j`$ in $`P_i`$ and times $`B_j`$ in $`N_i`$. For a negative coefficient swap $`A_j,B_j`$ and use the magnitude. Set

```math
 A_i=\max(P_i,N_i),\qquad B_i=N_i .
```

This preserves every strict comparison and tie. Apply the same split, without a maximum, to the final linear output, giving $`A_o-B_o=h_J`$. Both are convex supports. Charge only those physical comparisons $i$ for which $`A_i`$ feeds $`B_o`$ along some path of positive coefficients in the expanded graph, allowing either slot at a maximum. Denote their number by $h$.

Each support has a real lift with at most $`2g`$ inequalities. To see this, replace the maxima by the two lower bounds per $`A_i`$, keeping equations for $`B_i`$, and minimize the chosen final expression. Nonnegative dependence proves exactness by induction, even with many consumers. The LP dual has two nonnegative variables per hinge and free variables for equations. The dual constraints are price-independent and its objective is linear in prices with coefficients linear in the dual variables. Feasibility, finite attainment and LP duality give the chosen support. Its coefficient image is a polyhedron bounded in every direction, hence a polytope. Call the images $R'$ and $Q'$ for the positive and negative terms. Then $`J+Q'=R'`$. This proof imposes no bit or uniform generation assumption.

Project $Q'$ orthogonally to $W$ and take the $N$ projected vertices uniquely winning somewhere in $U$. The [strict menus](edge.md#strict-integer-tests-and-the-lost-zeros) give $`\log_2 N=\Omega_p(n^2/\log n)`$. In detail the prices on $J$ are $`(L+1,L+1,Lv)`$ for the base menus $v$ and budget $`2g`$. These lie in $U$ and give exactly the translated surpluses (3) on base columns. One preimage per such projected vertex meets every test face by perturbation within $U$. No unique winner on the test prices is required. With the [separate conflict-row premise](edge.md#stronger-rate-on-real-prices-conditional-on-the-conflict-rows) the log improves to $`\Omega_p(n^2/\log\log n)`$, using $`(B+\eta,B+\eta,v)`$ and then a limit from $`\eta\gt0`$.

For each vertex pick one direction in $U$ exposing it uniquely after projection. The $h$ charged ternary signs at any two such directions must oppose strictly somewhere. Otherwise resolve their signs compatibly and substitute those same branches in $`B_o`$. Only charged maxima are needed. The resulting linear function underestimates $`B_o`$ everywhere by nonnegative dependence and attains it at both directions. Its coefficient is a point of $Q'$ by separation. Its projection would be both distinct unique winners. This argument is why the counted set must feed the negative expression and why taking arbitrary representatives of a nonunique projected optimum would be unsafe.

By (8), $`k=\Omega(\log N/\log(2G))`$. The polynomial budget gives the last two rows of the table. The selected prices can be real and arbitrarily close. The estimates on strict oppositions concern those prices, with no precision bound. The finite integer statement in [the list test](edge.md) concerns coverage, a different guarantee.

## What this forces

In each case the two directions can be brought back by a common small step to the original graph. The counted comparisons are physical maxima of that graph. Simultaneous reversals along a segment on which the answer is linear are hidden work. They are compatible with extensive sharing across different edges. For instance adding and subtracting one shared sum of hinges can create arbitrarily many reversals on one matching wall at no cost in the redesigned scalar. The lower bounds here quantify what **every** representation in the stated budgets must still do. Summing them over edges would require a new bound on reuse. The proofs are author arguments, with the external and conditional steps identified above.

## Tie check

Run `python3 -B reversals.py` here. The [control](reversals.py) joins a segment with a cube and adds the same cube support to both terms. Each hinge feeds a second hinge taking its positive part again. On the segment wall, $r$ binary price signs give $2^r$ records. Across two such records differing in $k$ price signs, $2k$ ternary entries change but only $k$ comparisons reverse strictly. Through dimension $r=8$ the check tests every pair and all compatible choices of the second hinges, including ties on open sets. At a cross edge the strict cube signs are fixed instead.

[Records.lean](Records.lean) proves compatibility in the absence of strict opposition and the two separation steps given, respectively, unique projected winners for compatible choices and propagation of zeros across a common wall. Use the [Lean command](edge.md#boundary-and-replay) with `Records.lean`. All three axiom lists use only `propext`, `Classical.choice` and `Quot.sound`. The geometry giving these hypotheses, the network-to-lift argument, the box estimates and asymptotics remain human or cited arguments.
