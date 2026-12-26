# Four crossed pairings already capture the last NOT

**SEPARATION · [extract](../../../../../../OBLIGATIONS.md) · candidate.** Write $`F_h=\bigvee_{i,j\in\{0,1\}} h(x_i,y_j)`$, with four independent blocks and a nonconstant increasing bit $h$ on $n$ bits in two nonempty blocks. The proposed bound $`S_0(h)\le p(n+S_1(F_h))`$ for a single polynomial $p$ is **equivalent to polynomial removal of the last NOT for every increasing bit**. Even restricting the bound to symmetric $h$ with equal block lengths and a source whose sole NOT reads only the two left blocks suffices. This is a reduction in both directions. Whether either universal polynomial exists remains open.

Use exact nonuniform circuits for one total bit, arbitrary depth and fan-out, free inputs, constants and wires. Count physical binary AND and OR and unary NOT gates once, including input complements. Write $`S_q`$ for minimum total cost with at most $q$ NOTs. A positive circuit has zero NOTs. Nothing requires the minimizing circuits to retain a designated guard or wiring.

## What the fixed slices give

For a circuit for $`u(v)\lor u(w)`$ on independent copies with $`u(0)=0`$, write the output as $`H(v,w,\neg G(v,w))`$ with $H,G$ positive. If some rejecting $v$ has $`G(v,0)=1`$, fix it and replace the NOT by zero. Otherwise $`G(v,0)\le u(v)`$. Then $`H(v,0,1)`$ alone computes $u$ since a false positive would require $`G(v,0)=1`$. This is [Cruz, TR26-361, Lemma 1, p. 2](https://eccc.weizmann.ac.il/report/2026/361/download/#page=2), specialized to one NOT. The positive suffix saves the optional final OR in [the earlier application](https://github.com/amcnamara/research-complexity/blob/44f132c6f902884f8996470037ebf15b0f01abe0/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-success/deletion.md). A constant needs no gates.

Fix both left blocks of $`F_h`$ to $a$. The right blocks now give that disjoint OR for $`u(y)=h(a,y)`$. If $`u(0)=1`$ the slice is constant. Thus **every** fixed slice, on either side, has a positive circuit costing at most the binary count $b$ of any one-NOT source for $`F_h`$. Fixing two different left blocks gives the same result for the OR of the corresponding two rows.

For $l$ left input bits a direct reconstruction is

```math
h(x,y)=\bigvee_{a\in\{0,1\}^l}
 \left(\bigwedge_{i:a_i=1} x_i\ \land\ h(a,y)\right),
\qquad S_0(h)\le 2^l(b+l+2).                                     \qquad (1)
```

This works by monotonicity and the term $a=x$. Exchange sides to take the shorter block. The selection cost can matter. For $`h(x,y)=\bigwedge_i(x_i\lor y_i)`$ the pair $`(a,\bar a)`$ can only be accepted by its own term in (1). All terms are necessary in this expansion, even though $h$ has a linear positive circuit. This is only an obstruction to dropping terms.

## A source with a single shared guard

Let $f$ be **any** nonconstant increasing bit on $m$ inputs computed with $b$ binary gates and at most one NOT. Use a dummy NOT of zero if needed. Let $G$ be the input of the NOT and let $A,B$ be the outputs with **all** uses of the NOT output replaced by zero and one respectively. Then $`A\le f\le B`$, all of $A,B,G$ are increasing, and

```math
f(z)=A(z)\lor(B(z)\land\neg G(z)).
```

One run of the binary gates supplies $A$ and $G$, another supplies $B$ and $G$, on the respective inputs. Unused gates can be retained. Define on $n=2m$ bits

```math
h(x,y)=A(x\lor y)\lor f(x\land y).                               \qquad (2)
```

Both vector operations are coordinatewise. This is symmetric and increasing on the whole cube. Since $`h(z,z)=f(z)`$, identifying coordinates in any positive redesign of $h$ computes $f$ at **zero additional gates**. In particular each essential coordinate of $f$ is essential in both blocks of $h$ by symmetry. No off-diagonal promise is used.

Take a full rectangle of $L$ by $R$ independent blocks, $L,R\ge1$. Write $`P_{ij}=x_i\land y_j`$, $`J_{ij}=x_i\lor y_j`$, and let

```math
U=\bigvee_{i,j} A(J_{ij}),\qquad
V=\bigvee_{i,j} B(P_{ij}),\qquad
D=\bigvee_{i,j} G(P_{ij}),\qquad D_X=\bigvee_i G(x_i).
```

For **every** bit $Z$ between $D$ and $`D_X`$ on the given input,

```math
\bigvee_{i,j}h(x_i,y_j)=U\lor(V\land\neg Z).                      \qquad (3)
```

If $Z=0$, every meet has low guard and its $B$ equals $f$. If $Z=1$, some $`G(x_k)=1`$. Every accepting meet $`P_{ij}`$ is below the crossed join $`J_{kj}`$ because $`P_{ij}\le y_j`$. That join is also above $`x_k`$. Consequently $`f(J_{kj})=G(J_{kj})=1`$ and $`A(J_{kj})=1`$. All accepting meets are accounted for by $U$. This proves (3). By symmetry one may use the right blocks instead. The OR of the two side guards works as well, by applying the appropriate side argument when high.

**What aggregation costs.** On one edge the same positive template $`A(x\lor y)\lor(B(x\land y)\land u)`$ works with either $`u=\neg G(x)`$ or $`u=\neg G(y)`$. Thus each fixed slice needs just **one advice bit** in a common positive circuit of size at most $`2m+2b+2`$. The advice function has a positive complement costing at most $b$. A universal positive compiler exploiting even these two options, (2) and the full rectangle source would already remove the last NOT on arbitrary increasing outputs.

| Choice of $Z$ | Total gates with $t=LR$ | Charges |
|---|---|---|
| $D$ | $`t(2m+2b+3)`$ | For each edge pay $2m$ for the vectors and $2b$ for both runs, then $`3(t-1)`$ OR gates, one NOT, one AND and one OR. |
| $`D_X`$ | $`t(2m+2b+2)+L(b+1)`$ | Add $L$ guard runs, use $`2(t-1)+L-1`$ OR gates before the final three gates. The shared NOT depends only on left inputs. |

In particular $`S_1(F_h)\le8m+8b+12`$ and even the left-only option costs at most $`8m+10b+10`$. One can simplify gates but need not. The new $`F_h`$ uses $4m$ raw bits. Each map back uses only wires.

**Two-bit control.** Take $`G(z)=z_2`$, $`A(z)=z_1\land z_2`$, $`B(z)=z_1`$, hence $`f(z)=z_1`$. Put $`x_0=y_0=10`$ and $`x_1=y_1=01`$. The first meet accepts and the second raises the guard. Both same-index joins reject under $A$. Both crossed joins accept. Omitting the crossed terms breaks the shared-guard formula for the two remaining edges. Omitting the join term in (2) and in (3) also breaks the identity. The example itself is positive and inexpensive.

## Quantitative comparison under full redesign

Let $W(s)$ be the maximum $`S_0(f)`$ over increasing bits of arbitrary arity with $`S_1(f)\le s`$. Let $C(s)$ be the maximum $`S_0(h)`$ over the ticket's pairs with $`n+S_1(F_h)\le s`$. Let $`C_X(s)`$ impose symmetry, equal block lengths and the same cap with a supplied left-only guard source. Take empty maxima as zero. For every integer $`s\ge0`$,

```math
C_X(s)\le C(s)\le W(s)\le C(18s+22),\qquad
W(s)\le C_X(20s+20).                                              \qquad (4)
```

The first two inequalities use inclusion and $`F_h(x,x,y,y)=h(x,y)`$. For the reverse, discard unused inputs of an optimal source for $f$ by fixing them to zero. Any input essential for the answer is among the ancestors of its output. A connected output cone with $b$ binary gates has at most $b+1$ input vertices, since the wire count is at least the vertex count minus one and unary gates cancel. Ignored coordinates can be restored for free, so positive cost is unchanged. Thus $`m\le s+1`$ and $`b\le s`$. These bounds also prove finiteness of the maxima. Constants contribute zero. Apply (2) and add $n=2m$ to the two gate bounds. The resulting costs are at most $`10m+8b+12\le18s+22`$ and $`10m+10b+10\le20s+20`$.

Consequently the proposed fixed polynomial exists exactly when $W$ is polynomially bounded. A polynomial bound expressed in the original length plus source size is equivalent by the same input count. For a last-NOT separation on a single family, use (2) without compression so $n=2m$ and all source charges remain polynomial in the original length. Identifying the blocks carries a superpolynomial lower bound along any witnessing subsequence. One ignored coordinate handles the intervening odd lengths for an eventual bound. Conversely a superpolynomial failure in $`n+S_1(F_h)`$ gives a last-NOT separation by the diagonal and polynomial padding in that **cost parameter**, which need not be polynomial in $n$. In detail, choose examples with strictly increasing costs $s$ and exponents tending to infinity, identify both pairs, and extend $h$ to length $s$ by ignored inputs. Use zero at other lengths.

## A lower bound short of the decision

Under the external [degree-three matching premise](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L94-L107), the [reviewed fixed-loss comparison](https://github.com/amcnamara/research-complexity/blob/05f3ab61e48a1b7f2d13c730c6dfb838bf67d134/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-price/review.md) at $`p=0,d=1`$ gives $`S_1(f)\le m^a`$, $`S_0(f)\ge m^{2a-o(1)}`$ for every fixed $`a\gt1`$ at infinitely many $m$. Hence (2) gives at those lengths

```math
S_0(h)\ge m^{2a-o(1)}\ge (n+S_1(F_h))^{2-o(1)}.
```

This rules out every fixed subquadratic exponent under that premise, even using the left-only charge instead. The external input is the exponential monotone lower bound on selected sparse matching hosts from Cslib Frontier, December 25, 2026. The [prior build record](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/build.md) covers it. No such hardness premise enters (1)–(4). This example supplies no superpolynomial separation.

## Finite checks

Run `python3 -B programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-four-corners/corners.py`. The [check](corners.py) enumerates every triple of increasing $`A\le B`$ and increasing $G$ for which the resulting $f$ is increasing, including constants. It checks the diagonal, order, symmetry, fixed-slice template, both one-sided guards, their OR and the meet guard on every four-block assignment. It also tests deleting the joins and deleting the crossed edges on identical endpoint blocks within each remaining edge.

| Seed bits | Triples | Four-block inputs across triples | Triples failing without joins | Triples failing without crossed edges on the diagonal test |
|---|---|---|---|---|
| 1 | 17 | 272 | 0 | 0 |
| 2 | 102 | 26,112 | 4 | 4 |
| 3 | 2,288 | 9,371,648 | 318 | 318 |

These are exact truth-table identities and failures of specified formulas. They do not estimate minimum circuit size. Independent review and priority remain open.
