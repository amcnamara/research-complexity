# What one good minimizer would buy

Use the sizes, fractional assignment prices and penalty of [the height test](height.md). Write $K_s,K_n$ for the smaller and larger unit price families. For selector bits $y$, payload bits $x$ and selector count $k$, the loss is

```math
 L_w(c)=P(1-k)^2-\sum_{a,j} X_{aj}x_ax_j+\sum_{i,u}b_{iu}y_ix_u,
```

where $c$ is the vector of singles and unordered pair products. Extend by affinity to their convex hull. The maximum score is $P$, since a single selector pays at least the internal edges of the chosen payload, other selector counts lose by the penalty, and one selector with empty payload wins. Read the unit scale $\lambda$ from a selector price divided by $P$.

On a retained subfamily $K'\subseteq K_n$ a table of width $r$ with addition $Q$ means one nonnegative factorization

```math
 f(v)^\top g(c+z)=L_v(c)+h_Q(v)-v\cdot z,\qquad v\in K',\ z\in Q.    \qquad (7)
```

Use every word and **every** translation. One column per sum is fixed throughout. Word columns give the convex hull by mixing and choosing one presentation. The interpretation as a tested outer lift uses the equations $v\cdot y+f(v)^\top u=P+h_Q(v)$ for $u\ge0$, taking a finite affine basis. All sums have preimages by (7), and the upper bounds are attained at a winning sum. This permits unbounded fibers and every choice at ties.

## Charging the legal system

This extends [(2)–(4) of the hidden payment report](../../reports/2026-12-30-093827-hidden-payments.md) at `1c7abd7e9dd893c5ed20c993b38329caf076f9e7` to partial coverage. Compare also [the charged split test (4)](../payload-parts/splits.md) at `5e5b8a309cc519c5654923cc491c9f79b0e37a88`. Write the completion system as

```math
 v=Rw+B\beta,\qquad S=Aw+C\beta\ge0,\qquad Uw+V\beta=0.             \qquad (8)
```

There are $g_0$ scalar inequalities, including all box bounds. Constants use $\lambda$. Auxiliary variables can be included in $\beta$ with zero readout. The infimum (1) is finite at each $w\in K_s$ and hence attained by polyhedrality. Require **some** minimizer in $K'$ with identical losses for a fixed embedding $c\mapsto\widehat c$ of the smaller words. Even the following fixed column data suffice at that minimizer for all $c$ together,

```math
 L_w(c)=\sum_j \pi_{cj} L_v(c_j)+a_c^\top S,\qquad\space
 \sum_j\pi_{cj}=1,\quad \pi_{cj}\ge0,\quad a_c\ge0.                  \qquad (9)
```

Here $c_j$ range over larger words. Ordinary inclusion has one nonzero coefficient per word and $a_c=0$. Global feasibility of the other completions as fractional assignments may be imposed but is unnecessary for the implication. The minimum is over **all** of (8). No selection or restriction by retained membership enters (8) for free.

Then there is a smaller table of width at most $r+g_0$. If $Q$ has a lift with $b$ inequalities the smaller addition has one with at most $b+g_0+1$. In particular $m$ box coordinates with only free equations cost $2m$ extra products in the table.

Indeed use the dual feasible system

```math
 z\in Q,\quad p\ge0,\quad \xi\ \text{free},\quad\space
 B^\top z=C^\top p-V^\top\xi,\qquad\space
 z'=R^\top z-A^\top p+U^\top\xi.                                    \qquad (10)
```

Maximizing $w\cdot z'$ gives $F(w)$ by ordinary LP duality. In the primal epigraph use one inequality per vertex of $Q$ for this proof. Their dual coefficients sum to one and their average point is $z$. For all feasible points

```math
                 v\cdot z-w\cdot z'=p^\top S.                         \qquad (11)
```

Thus **every** dual maximum at $w$ supplies a single $z$ maximizing throughout **all** primal minimizing completions at $w$ and $p^\top S=0$ throughout. This does not say that every exposed optimizer of $Q$ at just one completion has this property.

Here is a bounded image without a boundedness assumption on any witness. Project $z'$ onto the span of $K_s$ for free, keeping its evaluations there. The feasible polyhedron of (10) has finitely many faces. Pick one point per nonempty face. All attained maxima on $K_s$ survive among these choices. Choose a basis $w_i$ from $K_s$ for the span. Impose a single sufficiently low lower bound on $\sum_i w_i\cdot z'$ retaining every choice. Each summand already has upper bound $F(w_i)$, so the resulting image $Q'$ is bounded. Polyhedral projection makes it a polytope. A lift of $Q$ instead of its vertices now suffices in (10). This is the one-extra-inequality idea of [the local outer comparison](../payload-parts/splits.md#prices-and-the-width-being-compared).

Choose **one** good minimizer for the row and use the vector $(f(v),S)$. For a smaller column given by $c+z'$ use a fixed presentation including (10) for the projected point, and take

```math
             \left(\sum_j\pi_{cj}g(c_j+z),\,p+a_c\right).             \qquad (12)
```

By (7), (9) and (11) the product is $L_w(c)+F(w)-w\cdot z'$. This computation always includes the larger deficit, even at a losing $z$. Choose once per visible sum at collisions since the scalar depends only on that sum. No precision, measurability or uniqueness assumption on the factor functions is needed. Each inequality of (8) contributes one product irrespective of its reuse. A separate lift of the new addition has its own copy of the $g_0$ nonnegativities in (10), giving $r+b+2g_0+1$ if summing the two lift budgets. The proof by faces adds no rows to either budget.

If a smaller valid penalty $P_s$ is required, pull back via the linear change of the penalty price using $\lambda$. Restrict the old word loss payment to $k=1$ and use its empty-payload winner to pay the entire deficit otherwise. At $k\ne1$ append the nonnegative terms

```math
       (P_s-\sum X_{aj})+P_s((k-1)^2-1)+\space
       \sum X_{aj}(1-x_ax_j)+\sum b_{iu}y_i x_u,                      \qquad (13)
```

masked to this case. This costs at most $3s^2+2$ products, by [the selector comparison (10)](../overlapping-columns/overlap.md). The pulled back addition is a linear image with no increase in its inequality count.
