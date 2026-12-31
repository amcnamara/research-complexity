# Which witnesses have to close around an exchange cycle?

**EXCHANGE · First adverse test for [faces](../../../../../../OBLIGATIONS.md).** Fix one pair as in the [brief](../../../../SPRINT.md) at a given length. Write $`\Delta_S=\mathrm{conv}\{f(x):x\in S\}`$ for a set of words. Each visit has a real price $w$ with exactly $`k=2^{\lfloor\log_2 n\rfloor}`$ winners $S$. Require equality of entire faces

```math
R^w=\Delta_S+Q^w. \qquad (1)
```

Nothing requires the same translating point at different visits. In fact, even **existence** of a common optimizer at two different lists can be destroyed simultaneously for all such pairs at polynomial overhead.

## What survives

At visits indexed cyclically by $t$, take $`x_t\in S_t\cap S_{t+1}`$. Make independent choices $`q_t^-,q_t^+\in Q^{w_t}`$ and choose fresh preimages of them and of $`r_t^-=f(x_{t-1})+q_t^-`$, $`r_t^+=f(x_t)+q_t^+`$. Then

```math
\sum_t (r_t^+-r_t^-)=\sum_t(q_t^+-q_t^-).
```

Both sides can be nonzero. The identity just telescopes the word differences. It requires the same word across each link. With independent words at the ends of a link the uncancelled differences must be retained.

There is a stronger, exact intersection test. For any nonempty finite set of visits $I$,

```math
\bigcap_{t\in I}R^{w_t}
   =\Delta_{\bigcap_{t\in I}S_t}+\bigcap_{t\in I} Q^{w_t},\qquad
\Delta_\varnothing=\varnothing.
```

Indeed decompose any common point once at the first visit as $u+q$. At every visit its loss is the sum of two nonnegative losses, since (1) gives equality of support values there. Both vanish. Any convex expression for $u$ uses only winning words at each visit. This holds for **every** initial decomposition. Conversely all the displayed sums win by (1). In a lift of either body the intersection of the maximizing preimages is simply the preimage of the intersection. This argument neither fixes a lift section nor assumes unique decomposition.

## Three exchanges that defeat stronger conclusions

Take $n=k=2$. Use coordinates $`e_i=f(i)`$ for $`i=0,1,2,3`$ on their span. They are independent and all score vectors are possible because the indicators modulo $5$ contain the identity. Set $`T=\{0,1,2\}`$, $`A=\Delta_T`$ and use the following finite adverse example.

```math
\begin{aligned}
b&=3e_3-e_0-e_1-e_2,\qquad Q=A+(-A)+[0,b],\\[0pt]
y&=(5/2)e_0-(3/4)e_1-(3/4)e_2,\qquad
R=\mathrm{conv}((U_2+Q)\cup\{y\}).
\end{aligned}
```

To check every real eligible price let $`d_i=\max_j w(e_j)-w(e_i)`$. The excess score of $y$ over the maximum word score is $`-(5/2)d_0+(3/4)(d_1+d_2)`$. If both winners belong to $T$, just one loss there is positive. The excess is strictly below $`\max_{i\in T}d_i`$, the contribution from $A+(-A)$. If word $3$ wins, at least one loss on $T$ is positive and $`w(b)=\sum_{i\in T}d_i`$ strictly exceeds the excess. Thus $y$ always loses strictly. Both inclusions on all eligible faces follow by additivity.

Visit the lists omitting $`i=0,1,2`$ from $T$ in turn and return to the first list. Use scores zero except $-1$ at $i$ and $-L$ at word $3$ with $L\gt1$. Write $a=i+1$, $c=i+2$ cyclically modulo three, the incoming and outgoing words. With $`E=\Delta_{\{a,c\}}`$ the two winning faces are $`E-e_i`$ and $`2E-e_i`$. Coordinate $i$ is $-1$ throughout and is nonnegative on the other two visits. Neither body allows a common point across even one exchange. At every visit $`e_a+e_c-e_i`$ has two different winning word decompositions.

Use that mixed point for both witnesses at the first visit, decomposing first with $a$ then with $c$. At the other visits use $`2e_a-e_i`$ then $`2e_c-e_i`$. Both sums of changes are $`2e_1-2e_2`$. In a simplex lift with a generator label for each summand tuple and one for $y$, the six unit preimages used on $R$ are distinct. Their signed sum has six nonzero entries, even though the corrected projected sum vanishes. A return can choose either decomposition again. This refutes forced closure of arbitrary physical coordinates.

Divide prices by $L$ and let $L$ grow. The limit scores are $`(0,0,0,-1)`$. All three words of $T$ win, so (1) does not apply. Here $Q$ exposes $A+(-A)$, and $R$ exposes the convex hull of $`2A+(-A)`$ and $y$. Coordinate zero is at most two on the expected sum but equals $5/2$ at $y$. Even scalar agreement at the limit does not repair this failure.

**Replay.** Run `python3 -B cycle.py` in this directory. It checks all winning generator labels at 84 eligible grid prices covering six lists, the cycle at three scales through $`10^{30}`$, the six physical rows, both drifts and the enlarged limit. The all-real argument above is separate.

## What if the cycle is chosen after both lifts?

The [earlier separation result](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-pin/faces.md) in Sections 1–3 at `c196584f8e55e25da36f050f5be18122e70b62f2` applies already to incomparable faces of **the positive body**. That part precedes the transfer to a full sum. Distinct eligible lists force incomparable positive faces. For $`x\in S_u\setminus S_v`$ any $`f(x)+q`$ with $`q\in Q^u`$ loses at $v$ by at least the positive word loss, and the reverse difference also exists. Hence the earlier common addition of cost $`O(b_R\log(2b_R))`$ per side for a positive lift of size $`b_R`$ separates all such visits, including prices chosen later.

Here is an independent elementary proof at higher polynomial cost. For a positive lift with $`b_R`$ inequalities and slacks $`s_j`$, consider copies cut by

```math
s_i+s_j\ge\epsilon\qquad(i\lt j).
```

Choose one positive $`\epsilon`$ small enough that each face of the lift where such a sum is somewhere positive retains a point in that copy. This uses finitely many faces and row pairs, with no bound needed on fibers. Ignore empty copies. Let $H$ be the sum of their images, or a point for an empty sum. Each image is a bounded polyhedron inside $R$.

For incomparable positive faces the two maximizing preimages are incomparable too. Each is determined inside the lift by its universally tight rows. To see this, average a point slack in each remaining row to get a face point slack on all remaining rows. From any feasible point satisfying the same tight rows the segment to that face point extends slightly beyond it while staying feasible. Optimality then holds at both endpoints. Thus one row is tight throughout the first face but loose somewhere on the second, and another vice versa. Their cut retains both optima but removes the intersection. A shared projected optimizer in that copy would have a single preimage winning at both, which is impossible. A common optimizer on a sum requires common optimizers on every summand, by nonnegative losses.

Adding $H$ to both sides of (1) preserves (1) at every eligible price and also preserves any full sum. The resulting two bodies separately have disjoint optimizing faces across **all** distinct eligible lists. With $a_Q$ negative inequalities the cost is at most

```math
a_Q+b_R+2\binom{b_R}{2}(b_R+1).
```

All these costs count physical inequalities once, with real coefficients, affine outputs, free equations and possibly unbounded fibers. Polynomial overhead preserves hypothetical polynomial size. It can exceed a particular finite cap. No small starting pair, bit bound or generator is presumed.

One can simultaneously force nonunique decompositions at **every** visit by also adding the original $R$ to both sides, as in the [positive padding test](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) at `c196584f8e55e25da36f050f5be18122e70b62f2`. Use $2R+H$ and $Q+R+H$, at most $`b_R`$ extra inequalities by scaling. For two winners $x,x'$ and fixed winning $q,h$ on $Q,H$, the point $`f(x)+f(x')+2q+h`$ can use either word. This uses only (1) on the relevant visit.

**Decision.** Requiring shared optimizers across replacements or closure of freely chosen physical rows cannot exclude polynomial families. A cost argument that works after redesign and without either requirement remains open. This test neither estimates the minimum beyond every polynomial nor decides the full sum or any complexity class.
