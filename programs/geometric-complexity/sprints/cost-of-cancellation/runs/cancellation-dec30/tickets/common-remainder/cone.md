# The optimization on a fixed set of rows

Use the full unit fractional price family with $s$ selectors and $s$ payload labels in each of two parts. Put $h=s^2$ and $D=3s(3s+1)/2$. Each selector independently splits the same positive weights $`X_{aj}\in[1-\delta,1+\delta]`$ between their endpoints, with fixed $0\lt\delta\le1/128$. Only the weights and resulting totals $`b_{iv}`$ are observed. The loss of the singles and unordered pair point $c$ of a word with selector bits $y$, count $k$ and payload bits $x$ is

```math
 L_w(c)=P(1-k)^2-\sum_{a,j}X_{aj}x_ax_j+\sum_{i,v}b_{iv}y_ix_v,\qquad\space
 P\gt s^2(1+\delta).                                                 \qquad (1)
```

One selector and empty payload always win. The model requires one addition $Q$ and one table

```math
 L_w(c)+h_Q(w)-w\cdot z=f(w)^\top g(c+z),\qquad z\in Q,\quad f,g\ge0. \qquad (2)
```

All losing translations occur, and equal sums use the same column. See [the predecessor, (7)–(12)](../minimizing-completions/transfer.md) at `9c39c51734b482e5356a60784e8af08e22c50a91`. In the plain embedding version take the rows at the retained choices and the embedded word columns. The shift for fixed translation is then computed at the larger price.

## Exact dual for one class

Fix any nonempty finite class with probability weights $\mu$, row matrix $F$ of the actual nonnegative factors, and one translation. Write $L_c$ for the vector of word losses, $\Delta$ for the common shift in (2) and $C=F\mathbb R_+^r$. Allow new simultaneous nonnegative columns on these rows. Subtract the payment of one common nonnegative vector as in [equation (27)](../minimizing-completions/means.md#subtracting-contributions-that-already-have-their-own-factors). The minimum mean remaining shift is

```math
 \begin{aligned}
 R&=\min_d\{\mu\cdot d:\ \Delta-d\in C,\ L_c+d\in C\ \text{for every }c\}\\[0pt]
 &=\max_{\nu_c,\xi\in C^*}\left\{-\sum_c\nu_c\cdot L_c-\xi\cdot\Delta:\space
               \sum_c\nu_c=\mu+\xi\right\},                           \qquad (3)\space
 \end{aligned}
```

where $`C^*=\{\nu:F^\top\nu\ge0\}`$. The entries of a dual vector may have either sign. Indeed if $Fo=\Delta-d$ and $Fg'_c=L_c+d$ with all these coefficient vectors nonnegative, use $o+g'_c$ as the column before subtraction. The converse follows by subtracting $o$ from each new column. The common winner forces $d\in C$ and thus $d\ge0$. Zero subtraction is feasible. This finite LP attains its optimum, and dualizing the two kinds of cone constraints gives the displayed signs, with $d$ free.

At one translation the distinct word points give distinct sums. Duplicate sums with the same loss vector use just one presentation. For translations outside this test, keep existing columns on all other sums and let the new choice take priority at a collision. This implements the formula on the class. If a reading is required to keep columns fixed even across different classes or to meet further simultaneous conditions, (3) is a relaxation giving a lower bound. Convex combinations of word columns allow all word-hull points. The objective in (27) can also include slack from replacing a mean lifted price by a minimizing completion. At exact optimal coverage this is nonnegative, so a lower bound on the actual mean residual still applies.

## A certificate independent of the translation

One can discard the restriction $\Delta-d\in C$. This sets $\xi=0$ in the dual. In particular, whenever $\nu_++\nu_-=\mu$ with $F^\top\nu_\pm\ge0$,

```math
         \mu\cdot d\ \ge\ -\nu_+\cdot L_c-\nu_-\cdot L_{c'}            \qquad (4)
```

for any two words required to have simultaneous nonnegative representations after the same shift $d$. This follows by evaluating the new columns against the two signed measures. It applies even if $d$ is an arbitrary function of the sample, possibly signed, and only the two displayed shifted columns are required. All other factorization conditions can only strengthen it.

In particular, if $\alpha$ is a signed vector and $K\gt0$ obeys

```math
          2K |F^\top\alpha|\le F^\top\mu                              \qquad (5)
```

coordinatewise, take $\nu_\pm=\mu/2\pm K\alpha$. Both orientations work. This gives

```math
 \mu\cdot d\ \ge\ K|\alpha\cdot(L_c-L_{c'})|-\mu\cdot(L_c+L_{c'})/2.    \qquad (6)
```

Thus exact refactorization cannot exploit near dependence of the *actual* rows if the associated signed test still detects an original loss difference.

If $F$ has full column rank on a class, there is a useful opposite case. The coefficients of $L_c$ are then unique as signed vectors $u_c$, including $`u_{c_*}=0`$ at a common winner. Write the unique coefficients of $\Delta$ as $v$. At this translation the best offset is exactly $v+\min_c u_c$, by coordinatewise minima. Since the same $u_c$ work for every translation, the residual $-F\min_c u_c$ is independent of the size of the added deficit at a specified translation. Full rank by itself gives no bound on the size of these signed coefficients.
