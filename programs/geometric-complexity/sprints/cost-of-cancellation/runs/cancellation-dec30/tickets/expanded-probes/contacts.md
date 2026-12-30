# When local face tests can share one pair

**Decision for [faces](../../../../../../OBLIGATIONS.md).** For any polynomial list of binary face tests, a common polynomial pair exists exactly when the individually tested images have uniformly polynomial virtual extension complexity. This includes arbitrary overlapping test families with global containment as specified below. It is a statement about *sizes*. It assumes neither a uniform generator nor a proof of the existence of the individual pairs. The number of prices inside a family can be infinite.

There is a sharp distinction already at one nonempty conflict menu. Requiring its projected winning face costs, up to polynomial overhead, the virtual complexity of the underlying stable-set polytope when the degree is bounded. Requiring the entire winning face retains the products of a large independent set. The numerical score alone at this menu is one.

## Combining local pairs

Let $`P`$ be a nonempty polytope in $`D`$ real coordinates. For each member $`i`$ of a finite nonempty list suppose that nonempty polytopes $`Q_i,R_i`$ have lifts of $`c_i,b_i`$ inequalities and

```math
 P+Q_i\subseteq R_i .
```

On the price family of member $`i`$ require $`h_{R_i}=h_P+h_{Q_i}`$. When ties matter require also

```math
 \pi_i F_{R_i}(w)=\pi_i F_P(w)+\pi_i F_{Q_i}(w)
```

for a linear observation $`\pi_i`$, possibly the identity. $`F`$ takes all maximizers. One may specify a different observation on each tested price. No shared decoding of arbitrary independently selected maximizers is required.

Take $`Q=\sum_i Q_i`$. Form one positive output polytope

```math
 R=\left\{x+\sum_i q_i:
   q_i\in Q_i,\quad x+q_i\in R_i\ \text{for every }i\right\}.
```

The variables $`x,q_i`$ are bounded by the hypotheses. Lift each membership separately using the **same** $`x`$ for all $`i`$. We obtain

```math
 \mathrm{xc}(Q)\le\sum_i c_i,\qquad
 \mathrm{xc}(R)\le\sum_i(b_i+c_i),\qquad
 P+Q\subseteq R\subseteq R_i+\sum_{j\ne i}Q_j\quad(\text{every }i).
```

Indeed for $`x\in P`$ every decomposition of a point of $`Q`$ works. The other inclusion splits off $`x+q_i`$. At a tested price for $`i`$ the two endpoints of these inclusions have the same support. Their winning faces therefore bound the winning face in between. On applying the requested observation the endpoints agree because deficits on sums add. This proves the claim, including when several tests use the same price. For loose upper bounds the same argument gives the corresponding upper bound on the difference without claiming correct ties.

This also gives one fixed preimage per column $`p+q`$ across **all** rows. Choose a decomposition of $`q`$, take $`x=p`$ and choose all membership lifts once. Affine Farkas on these columns gives a single nonnegative factorization of width at most $`1+\sum_i(b_i+c_i)`$ for the positive slack table, including both terms of the defect. This argument does not extract an optimizer of $`Q_i`$ from the positive witness at a tie. The $`q_i`$ in that witness can be wrong. A different decomposition can certify membership in the true winning sum. [Contacts.lean](Contacts.lean) checks this replacement for full contacts.

The old outer intersection is the special case $`Q_i=\{0\}`$. The construction charges both lift budgets. A bound just on $`b_i`$ with unpriced $`Q_i`$ gives no such estimate. The global inclusions in the hypothesis are essential to this proof. Local scalar correctness in isolation says nothing about the feasibility of the shared columns.

## Cost of a neighborhood of a face

Write $`\mathrm{vxc}(A)`$ for the minimum sum of the two inequality counts in an exact identity $`A+B=C`$. Allow arbitrary real coefficients, equations for free and unbounded fibers of the lifts. Taking an exposed face or an affine image does not increase this cost. In the first case take the exposed faces of both summands using free equations. In the second, use the linear map on both terms and add the translation only on the positive side.

Let $`P\subseteq[0,1]^D`$ be a binary hull. At a price $`u`$ put $`h=h_P(u)`$ and $`F=F_P(u)`$. Suppose every losing generator scores at most $`h-\gamma`$ for $`\gamma\gt0`$. The results use these numerical data as hypotheses. For any $`\lambda\gt0`$ test prices

```math
 v=\lambda u+\pi^\top w,\qquad
 \|\pi^\top w\|_1\lt\lambda\gamma .
```

Require exact support differences and projected winning faces, including at $`w=0`$. Then **any** passing pair gives an exact pair for $`\pi F`$ by taking faces at $`u`$ and projecting. This necessity does not use global containment. For the identity observation even scalar agreement on an open neighborhood implies face equality by taking all one-sided directional derivatives. For a finite maximum of linear functions, the derivative in direction $`d`$ at $`u`$ is the support of its winning face at $`d`$, as every strictly losing vertex stays behind for sufficiently small positive steps.

Conversely take any identity $`\pi F+B=C`$ with negative and positive costs $`c,b`$. We produce the inequalities of a local size bound. Let $`L=\pi(\ker u)`$, viewing $`u`$ as a functional. Project $`B`$ onto $`L`$ along any complement. Apply the same projection to $`C`$ and add back the common complementary coordinate of $`\pi F`$. This keeps the identity and the costs, so assume $`B\subset L`$. Choose a linear right inverse $`\iota`$ on $`L`$ into $`\ker u`$ and extend linearly to the observation space. Use $`Q_0=\iota B`$. A bounded positive branch $`A`$ is specified by

```math
 u\cdot z=h,\quad \pi z\in C,\quad
 z-\iota\pi z=x-\iota\pi x,\quad x\in[0,1]^D .
```

It contains $`F+Q_0`$ by taking $`x`$ in $`F`$. Its image is exactly $`C`$, by the inclusion just proved and $`\pi Q_0=B`$. Boundedness follows from the last equation and bounded $`\pi z`$. Put

```math
 U=\{x\in[0,1]^D:u\cdot x\le h-\gamma\},\qquad
 R_0=\mathrm{conv}\big(A\cup(U+Q_0)\big).
```

If $`U`$ is empty omit its branch. Every target generator plus $`Q_0`$ belongs to $`R_0`$. At any tested price the second branch loses strictly by the norm bound, comparing with a point of $`F`$ with the same added point. The first branch optimizes exactly over $`C`$ at $`w`$ plus the constant $`\lambda h`$. Its projected winners are $`F_C(w)`$, precisely the required sum. The negative cost is at most $`c`$ and the positive cost at most $`b+c+4D+3`$. For full observation simply take $`A=F+Q_0`$ using the given pair for $`F`$, after projection of its negative term to $`\ker u`$ as above. This saves $`2D`$ inequalities.

The disjunction uses two nonnegative weights summing to one and the given lift systems with right sides and affine output constants scaled by their weights. At zero weight only recession directions remain and their displayed outputs vanish by boundedness of the image. This also handles unbounded auxiliary fibers. For a list, apply the preceding combination to these local pairs, charging at most $`\sum_i(b_i+3c_i+4D+3)`$ in total for both lifts, against the lower bound $`\max_i\mathrm{vxc}(\pi_iF_i)`$. Any additional prefix controls with negative point cost only their own inequalities. All choices precede the tested secondary prices. For rational supplied systems the equations can use one intermediate variable per partial output with a linear number of copies of the systems and $`O(D)`$ additional variables per member for full or coordinate observations. General maps require their matrices, projections and right inverses. Rational choices by basis selection have polynomial bit length by the determinant bound, given polynomial input lengths including heights and gaps. These size comparisons give no circuit depth, scalar gate or uniform construction lower bound.

## One nonempty conflict menu

Use [rows, equations (5) and (6)](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/rows.md) at `3fd99ebb189017c28d3c74b81a08be85f2eaead3`. Let $`n=gr+t`$ with positive parameters, $`g`$ payload blocks of $`r`$ labels carrying the same simple graph $`H`$, and $`t`$ selectors. Use no spare labels. Price each graph edge inside a block, each pair crossing blocks, and each selector pair at $`-1`$, all else zero. At this price $`u`$ only one block and one selector can be active, and the active set in a block is independent. The projection $`\pi`$ reads all block-selector products in $`gt`$ slots. Thus $`\pi F_{C_n}(u)`$ is the hull of one embedded $`\mathrm{STAB}(H)`$ per slot with common zero. The gap to a losing generator is at least one.

Fix a vertex $`a`$ and put the singleton $`\{a\}`$ in **every** slot of the binary menu $`w`$. Let $`v=(n^2+1)u+\pi^\top w`$. Every winner uses exactly one slot with an independent set containing $`a`$. Its value is one, since one conflict loses strictly. Only **this** price and its complete projected tie are needed for the lower implication below. One can also use the projected secondary face if a lexicographic test was specified. There is no assumption that $`v`$ acts lexicographically on arbitrary added terms.

Suppose $`\pi F_R(v)=\pi F_{C_n}(v)+\pi F_Q(v)`$ and the total lift cost is $`B_0`$. The left and last terms give an exact virtual pair for the projected target tie. On that target expose one slot by pricing its copy of $`a`$ at one. Drop $`a`$, its neighbors and all other slots. This gives exactly $`\mathrm{STAB}(H-N[a])`$, where $`N[a]`$ is the closed neighborhood. Every independent set there extends by $`a`$. Taking the same face and projection of the pair gives

```math
 \mathrm{vxc}\big(\mathrm{STAB}(H-N[a])\big)\le B_0 .
```

For **full** ties the same argument also keeps the singles and within-block pair products outside $`N[a]`$. Denote this independent-set moment hull on graph $`J`$ by $`M(J)`$. In particular projection to an independent set of $`H-N[a]`$ of size $`d`$ gives $`C_d`$ with $`\mathrm{vxc}(C_d)\le B_0`$. If the maximum degree is $`\Delta`$, greedy selection deleting at most $`\Delta+1`$ labels per selection gives $`d\ge (r-\Delta-1)/(\Delta+1)`$. No full moment conclusion follows from the specified projection.

### Matching the cost up to polynomial factors

For any finite collection of nonempty polytopes $`P_j`$ one has

```math
 \mathrm{vxc}\left(\mathrm{conv}\bigcup_j P_j\right)
 \le \sum_j \big(1+\mathrm{vxc}(P_j)+\mathrm{xc}(B_j)\big),
 \qquad P_j+B_j=C_j,
```

where the pairs attain the indicated minima. Indeed take negative sum $`\sum B_j`$. Use weights $`\alpha_j\ge0`$ summing to one. Sum points of $`\alpha_j C_j`$ and $`(1-\alpha_j) B_j`$ over $`j`$. For fixed weights the image is $`\sum\alpha_jP_j+\sum B_j`$, since scaled copies of each convex $`B_j`$ recombine exactly. The same scaled-lift argument applies. This proof is just the convex-hull and Minkowski sum identities with the copies counted.

Let $`K(J)`$ denote either $`\mathrm{STAB}(J)`$ or $`M(J)`$ with the same choice throughout. Fix the subset selected within $`N[a]`$. For each independent choice there, the remaining hull is a face of $`K(H-N[a])`$ with coordinates at the additional forbidden neighbors set to zero. Restoring the fixed bits is affine, also for pairs since at least one bit of each restored pair is fixed. Taking a hull over at most $`2^{1+\deg(a)}`$ choices proves

```math
 \mathrm{vxc}(K(H))\le 2^{1+\deg(a)}(1+2 B_0).
```

In the other direction the projected primary face is a hull of $`gt`$ copies of $`\mathrm{STAB}(H)`$. The full primary face is a hull of $`g(t+1)`$ affine copies of $`M(H)`$, including a no-selector choice. Empty payloads already occur in every copy. Thus a bound on the corresponding $`K(H)`$ gives a bound on the primary face by the union inequality and on all the ambient menu tests by the neighborhood bound. For the full case $`M(H)`$ is itself a face of $`C_r`$ by setting the sum of the graph-edge products to zero.

For bounded degree this places the single repeated singleton **tie** and all the local tests in the same polynomial size regime for the respective observation, with sizes measured in $`n`$. For $`r=\Theta(n)`$ the full-tie implication already retains a correlation family of linear dimension in labels. With $`H`$ edgeless and one block and selector, the projected primary face is just a cube even though a full tie at the singleton retains $`C_{r-1}`$. Projection can lose essentially the entire obstruction. The singleton test need not belong to a prescribed high-rank subfamily in (6). The argument does not settle that table using scalar values alone.

For the scalar value alone, the unit cube cut by $`v\cdot x\le1`$ with zero added term already passes. All $`r`$ repeated singleton values together require at most $`2D+r`$ inequalities this way. This outer description can have spurious ties. For example take one block with one selector, an edgeless graph and set just the tested cross coordinate to one with all singles zero. This point reaches one even though the two corresponding singles must be one at a true winner.

## Verification and prior scope

[Hertrich and Loho, v4, Lemma 4.4](https://arxiv.org/pdf/2411.03006v4#page=14) supplies face addition. [Conforti, Di Summa and Faenza, v1, Theorem 1](https://arxiv.org/pdf/1711.00891v1#page=1) states the Balas union construction. We use both as established tools. The comparison here is the shared positive image with cost linear in the sum of both budgets and its application to projected contacts. [The launch intersection](../../../../SPRINT.md) handles outer polytopes with zero negative term. [The numerical criterion](../paired-slack/cone.md) at `38a04aaa192211b9f34e02caa11ada000835d92c` asks about rescaling one prescribed summand and prices valid on its support graph. Here the designer can change both terms and the tests can require exact exposed images. The first missing inference to an unrestricted lower bound is a cost for a surviving individual virtual face, or a family too large to pay for by this sum. No such implication follows from completion counts.

From the repository root run

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/expanded-probes
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Contacts.lean")
```

Lean 4.19.0 checks `contains` with `propext` and `Quot.sound`, and `split` and `contact` with those axioms and `Classical.choice`. These are the printed axiom lists. The geometry, cost and graph arguments are human derivations. Independent verification and priority are open.
