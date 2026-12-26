# Changing the order of the two tests

LIFT · [lift](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC

## Pins and receiving decision

The fixed-score theorem is [equations (4)–(8)](https://github.com/amcnamara/research-complexity/blob/fc7e769ce2aab2a6a17b744871884ecd9065b868/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift-mixtures/ceiling.md) at `fc7e769ce2aab2a6a17b744871884ecd9065b868`. Its signed direction uses [the ordering witness](https://github.com/amcnamara/research-complexity/blob/94ce9877b6949f6ea80780128499609032b110fd/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-order/five.md) at `94ce9877b6949f6ea80780128499609032b110fd`. The receiving pin is [reuse](https://github.com/amcnamara/research-complexity/blob/f58f52fcf891c10e613f490d27153018a5a28f02/programs/representation-complexity/OBLIGATIONS.md) at `f58f52fcf891c10e613f490d27153018a5a28f02`.

**Adoption received for fixed scores.** The [receiving report](https://github.com/amcnamara/research-complexity/blob/d202cfc79c4486de7a25c06ac74e549f3598f4fb/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/reports/2026-12-26-081053-lift.md) at `d202cfc79c4486de7a25c06ac74e549f3598f4fb` accepts the limitation as guidance under the exact two-tilt model. It leaves the verified label bounds unchanged. The receiver replayed Python and Lean after seeing the derivation. This gives neither independent CHECK credit nor a priority finding. The adaptive verdict remains pending.

## Model and weak duality

There are two disjoint blocks of $n$ signs with products $X,Y$. Let $P$ have density $`(1+X/2)(1+Y/2)`$ relative to uniform. There are $`m=4^{n-1}`$ words in each cell. Write $`C=\{X=Y=1\}`$, $`H=P(C)=9/16`$, $`h=H/m`$ and $`\epsilon=1/100`$. Put

```math
B_n=\binom n{\lfloor n/2\rfloor},\quad b_n=B_n/2^n,\quad
N=B_n^2=4m b_n^2,\quad T=m/N .
```

An individual label $q$ is a normalized exponential of any real quadratic on all visible signs, or a pointwise limit. Its fields and interactions may vary freely, including across blocks. No auxiliary sites or free shared randomness. A law with a prechosen list of $K$ labels is $`Q=\sum_{j=1}^K w_jq_j`$ with $`w_j\ge0`$ summing to one. Let $`\mathcal B`$ contain **all** probability laws within $`\|Q-P\|_1/2\le\epsilon`$. No conditional accuracy or flatness is imposed.

Use $`F(u)=\sum_z f_z(u_z)`$ with arbitrary real functions on $`[0,1]`$, vanishing at zero and subadditive for sums up to one. Require $`F(wq)\le1`$ for every allowed component and every $`0\le w\le1`$. For each given $Q$, any chosen $F$ must meet that universal price. It follows pointwise that

```math
 F(Q)\le\sum_j F(w_jq_j)\le K,\qquad
 S_n=\sup_F\inf_{Q\in\mathcal B}F(Q)
 \le A_n=\inf_{Q\in\mathcal B}V(Q),\qquad V(Q)=\sup_F F(Q).
 \qquad (1)
```

Thus $`A_n\le K`$ for every feasible list. The score may see the law, with no access to the sampled label. A point mass is in closure by a linear field. Each $`f_z(v)\le1`$ follows by testing one weighted point, so the supremum is finite. The argument does not multiply the unit price by $`w_j`$.

## Unconditional interval

The fixed theorem gives $`S_n=7/(150 b_n^2)+O(\sqrt n)`$. Its lower direction uses the reviewed one-sided estimate

```math
 \Phi_t(u)=\sum_{z\in C}\min(u_z,t)-\sum_{z\notin C}u_z,\qquad
 \Phi_t(wq)\le tN . \qquad (2)
```

With $`t=h`$ the worst TV loss is $`2\epsilon`$ and the margin is at least $`21/200`$. In the opposite direction the receiver's uniform control uses one law $`Q_{\rm flat}`$ with cell masses $`(221,79,75,25)/400`$, uniform inside each cell. Its TV distance is exactly $`\epsilon`$. The receiving proof works for every score simultaneously at this particular law. Thus for $`n\ge3`$,

```math
 \frac7{150 b_n^2}\le S_n\le A_n\le V(Q_{\rm flat})
 \le \frac{21}{442 b_n^2}+\frac{154}{2b_n}+\frac{25}{2b_{2n}} .
 \qquad (3)
```

For clarity set $`v=1/(400m)`$ and $`a_i(x)=\sum_{z\in C_i} f_z(x)`$ in cell order $`++,+-,-+,--`$. A shifted central count in each block, averaged over signs preserving $C$, gives $`a_0(221v)\le T`$. A shifted central count in the common block or, for the opposite pair, on all signs gives $`a_i(v)+a_0(v)\le L_i`$ with $`L_1=L_2=1/(2b_n)`$, $`L_3=1/(2b_{2n})`$. These are weighted labels of height equal to the test argument on the slice, realized by quadratic count penalties. The probabilities of inclusion in the three types of test are $`4b_n^2,2b_n,2b_{2n}`$, respectively. Subadditivity at the integer multiples gives $`a_i(rv)\le r(L_i-a_0(221v)/221)`$. This leaves $`(42/221)a_0(221v)`$ and the three pair costs in (3). At $`t=221v`$ the lower score in (2) actually gives $`V(Q_{\rm flat})\ge21/(442 b_n^2)`$.

**Control.** If only heavy-cell uniformity is imposed throughout the TV ball, every heavy atom reaches $`221v`$. The same fixed score proves the larger leading term in both orders. Without that premise one may empty $`\lfloor\epsilon/h\rfloor`$ heavy words, remove a remainder from one more and make the same uniform addition to the second cell. This keeps both the TV and the cell masses but the smaller cap loses $`1/225+o(1)`$ in the coefficient after multiplication by $`b_n^2`$. This control and the flat comparison are credited to the receiving report. The geometry of the emptied words is free.

## What ordering still buys

The [matched source expansion](https://github.com/amcnamara/research-complexity/blob/fc7e769ce2aab2a6a17b744871884ecd9065b868/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift-mixtures/expansion.md) remains valid at a given law. Choose any permitted $F$ with $`F(Q)\gt0`$. Copy the ordering partition of mass $27$ once per label with scalar $`\max(0,F(w_jq_j))`$. The sum of the scalars dominates $`F(Q)`$ by subadditivity. Scale the whole list down to $`F(Q)\mathbf1`$ exactly. This uses at most $`27K`$ terms of total absolute mass at most $`27K`$, while the signed source functional gives $`27F(Q)`$. Cancellation gives precisely (1), even for an adaptive choice of direction. The approximation allowance now enters through the outer infimum. No uniform bound on the discrepancy of an adaptive score between $P$ and $Q$ is assumed.
