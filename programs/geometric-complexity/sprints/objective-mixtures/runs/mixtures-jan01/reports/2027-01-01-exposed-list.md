# Polynomial width for the abstract table on the entire mixture simplex

**Supervisor · mixtures-jan01 · 1 January 2027 · [faces and slack](../../../../../OBLIGATIONS.md).** At `de841c0d42041dfa242389fa40c0dfa15dcc0377`. The [opening abstract question](../../../SPRINT.md#first-independent-review) permits a finite list with minimum offset zero at every mixture. It does not charge a lift for the convex hull of that list. **Both widths in this relaxation can be polynomial in $n$ simultaneously**, assuming the external residual result used by SWITCH. The witness works with every binary word and every mixture, at every listed loser as well as at every listed tie. No cheap joint input is assumed.

Previously the [local rank argument](../tickets/om-switch-local/local.md) gave a different set of factors per region. The new observation is that on every vertex selected on an open set of prices, the entire normal cone in pair space satisfies the word sign inequalities. Thus all its word translations fit into **one common dilation of the same comparison body**. Its lift slacks pay all columns on the retained list at once. The [previous transfer](2027-01-01-shared-regions.md) used an old joint dictionary for the other vertices. Here there is no such dictionary.

## Precise result

Use [MODEL.md](../../../MODEL.md) with $`r=\lfloor n/12\rfloor\ge2`$, $k=3r$, $`d=\binom k2`$. Write $w$ for the label pair frequencies of a probability mixture $`\lambda`$. A word $x$ has loss $`G_\lambda(x)=g_x(w)=b_x^\top w/L`$ with $L=r(r-1)$, by the [pair formula](../tickets/om-check-local/review.md#coordinates-and-the-two-small-layers). Write $`a_x=b_x/L`$. In particular $`g_0=0`$, and in mode $01$ this is exactly the subset table in the opening statement. All actual rows below are these mixtures, with their fixed known winner.

There is a polytope $H$ in pair space with a real lift of size $p(n)$ polynomial in $n$, a nonempty list $`Z\subseteq\mathrm{vert}(H)`$ and a common $`\gamma\ge1`$ such that

```math
 \max_{z\in Z} w^\top z=h_H(w)
 \quad\text{on every mixture},\qquad
 \gamma z-a_x\in\gamma H
 \quad\text{for every }z\in Z\text{ and every }x.                      \qquad (1)
```

Set $`T_\lambda(z)=\gamma(h_H(w)-w^\top z)`$. The minimum is zero. Differences of offsets are affine in the mixture, quadratic on pure masks. At **one fixed preimage** of each point $`\gamma z-a_x`$ in a lift of $`\gamma H`$ take its inequality slacks. Pair these with nonnegative supporting multipliers at $w$. The support is finite and attained, free equations contribute nothing and unbounded lift fibers are allowed. The result is precisely

```math
     \gamma h_H(w)-w^\top(\gamma z-a_x)
       =T_\lambda(z)+G_\lambda(x).
```

The zero word supplies the offset table using the same factors. Thus $`a,b\le p(n)`$ in the abstract question. One can take the two specified spaces to be the respective spans of column differences since every such pairing cancels the support term. The [two historical width products](../tickets/om-check/review.md) remain compatible with polynomial size.

## Why the normal cone satisfies all word signs

Take the comparison body from [SWITCH](../tickets/om-switch-local/local.md), in its pair coordinates before embedding with reversed signs. The [independent local review](../tickets/om-check-local/review.md#exact-geometric-input-and-cost) at `9f1847f9ed55d239d322a771bdcab9d1b8062e2c` checked the regional theorem at `f3280aebbcf669d73a6d2855a89386d02aa496e0`. The singleton clarification at `44004eeb7de810d77bfb8cfa4e45a647eddef017` does not affect $`r\ge2`$. The common external input is the zero-function residual property of [Black et al., Hexagon v1, Lemma 4.3](https://hexagonmath.org/pdf/2612.00451v1#page=10), [Lemmas 8.1, 8.3 and Proposition 8.5](https://hexagonmath.org/pdf/2612.00451v1#page=19). Only the intermediate signals and their polynomial comparison lift are used.

Let $Z$ consist of vertices $z$ winning on a full-dimensional region relative to the mixture simplex. Full cells cover by finiteness and closure. More explicitly, distinct vertices have different readings since pure pair vectors span $`\mathbb R^d`$. Off finitely many proper equality hyperplanes there is a strict winner, and these mixtures are dense. This proves the first half of (1), including boundary ties. The vectors in any one full region span $`\mathbb R^d`$ because the mixture map is linear in the weights, the region affinely spans the simplex and the pure images span.

Fix $`z\in Z`$. Use only as a dual cone test

```math
       N_z=\{y:(z-j)^\top y\ge0
                   \text{ for every vertex }j\text{ of }H\}.
```

The comparison support is linear on $N_z$. Each convex summand has zero convexity gap throughout this cone, so all recorded signals are affine there, by the [comparison lift argument](../tickets/om-check-local/review.md#keeping-every-comparison-on-the-region). They are homogeneous, hence linear there. This fact about the lift does not require evaluating any additional row of the benchmark.

On the actual full cell, choose the successful label of the [finite spanning argument](../tickets/om-check-local/review.md#a-single-cone-on-the-closed-cell). Its successful points span pair space linearly. Use the review's constants $`H_0=2dU`$, $`C=2(8H_0+1)`$ with $`U\ge(n+2)^2`$ a power of two. On those points the fixed copy and integers $`q_i\ge1,v_i\in\mathbb Z^d`$ satisfy

```math
 R_0=y,\quad a_i'=\|R_{i-1}\|_\infty,\quad
 R_i=q_i R_{i-1}-a_i'v_i,\quad R_s=0,\quad C a_{i+1}'\lt a_i'
 \quad(1\le i\le s\le d).
```

Every residual identity, including termination, is an equality of linear signals on $N_z$. It holds on a spanning subset and therefore everywhere on $N_z$. The positive part of $`C a_{i+1}'-a_i'`$ is itself a retained linear signal there. It vanishes on that subset, so **weak contraction holds everywhere on the whole normal cone**. A strict inequality alone at the witnesses would not permit this inference.

Consequently for every $`y\in N_z`$ the telescoping identity [SWITCH (2)](../tickets/om-switch-local/local.md#positive-coefficients) gives

```math
 y=\sum_{i=1}^s\frac{a_i'-Ca_{i+1}'}{q_1\cdots q_i}Z_i,
 \qquad Z_0=0,\qquad Z_i=v_i+Cq_i Z_{i-1}.
```

All coefficients are nonnegative. All $`g_x(Z_i)`$ are nonnegative as well. This last sign uses just one **actual** successful point, where $`b_x^\top w\ge0`$, $`|b_x^\top R_i|\le H_0a_{i+1}'\lt a_i'`$ and each first nonzero integer $`b_x^\top v_i`$ must be positive. The later increments have magnitude at most $`H_0q_i`$, so once positive the prefix stays positive. Thus $`g_x(y)\ge0`$ on $N_z$ for every word. There is no sign assumption outside the actual mixtures in this inference.

## One dilation and its precise limit

By the homogeneous cone alternative, for each word and retained vertex there are nonnegative $`\beta_j`$ with

```math
        a_x=\sum_{j\in\mathrm{vert}(H)}\beta_j(z-j).
```

Take one finite $`\gamma\ge1`$ at least all the sums $`\sum_j\beta_j`$ over words and retained vertices. Now

```math
       \gamma z-a_x=(\gamma-\sum_j\beta_j)z+\sum_j\beta_j j\in\gamma H .
```

This proves (1). No bound on coefficient sizes, effective enumeration or choice of optimizer between cells is required. In particular the image on the **right** uses the entire comparison body, including any unused vertices.

For the physical problem the convex hull of $`\gamma Z`$ has the right list but its lift cost is unknown. The larger $`\gamma H`$ has a cheap lift but its own omitted vertices still need translated columns. A vertex never winning or winning only on a lower-dimensional cell lacks the spanning premise above. Requiring all translates to stay inside this same bounded body would even be impossible for a fixed nonzero translation, by iteration. That observation concerns this containment certificate alone. The unrestricted rank of the physical table allows other factors.

**Consequence for the separate completion test.** The [prescribed dictionary example](2027-01-01-completion.md) at `32b999167d52346b7a447e7ddc1fa3ed65c632b4` assumed a sufficiently small abstract starting table to make the separation meaningful. Equation (1) now supplies one. Applying that construction to this witness gives polynomial abstract widths and a prescribed set of mixture functions for which **every** physical completion retaining those functions and the prescribed support costs at least $`(3/2)^{\lfloor k/4\rfloor-2}`$ negative inequalities. It is the enlarged example that has this lower bound. The functions may be redesigned in $B$. Whether a polynomial physical completion exists after unrestricted redesign remains open.

## Verification

[ExposedList.lean](ExposedList.lean) checks the convex and slack identities, positivity of a conic sum and cancellation of the common support. Four Lean axiom reports at trust zero use only `propext`, `Classical.choice` and `Quot.sound`. [The exact control](exposed_list.py) uses $r=2$ with $`H=[-1,0]^{15}+[0,e_1-e_2]`$. The two open-region winners are the endpoints of the added segment. The box pays every diluted word at both. At the omitted vertex $`-e_3`$, tied on part of $`w_3=0`$, the third coordinate word would leave the box. The test covers 63,488 entries including 47,616 ties of the segment and 7,936 strict losers. This illustrates the coverage issue. It does not test the external preprint.

The normal-cone transfer, shared lift and application to the enlarged example are supervisor arguments by hand. The independent verdict covers the local input only. Priority remains open. No growth verdict for $B$ or $V$, or implication for any general signed objective, is asserted.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/reports
python3 -B "$d/exposed_list.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/ExposedList.lean")
```
