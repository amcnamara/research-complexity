# How many output directions can survive deletion?

**SPAN · partial coverage estimate.** The [pair criterion](overlap.md) extends to lists answering only some queries, even when those queries retain different output directions. It bounds the expected **maximum** dimension left by any deletion meeting a specified pair condition. A common space is allowed for free, charged only by its dimension. It can absorb all special columns of the [graph example](relative.md). The remaining lower thresholds are open.

## Estimate

Use the full uniform query grid and $`d=u(u-1)`$. As before let $`U_i`$ be a finite collection of fixed subspaces of dimension $`d_i`$, $`J_a`$ activated labels with probabilities $`p_i`$, $`s=\sum_i p_i d_i`$, and $`H=\sum_i p_i d_i\log(2e/p_i)`$. Drop unused labels. No coverage is required. Fix a matrix subspace $B$ before the query. Choose any $`I_a\subseteq J_a`$ after seeing $a$ such that for all distinct labels

```math
       \Pr[i,j\in I_a]\le\beta p_i p_j .                            \qquad (19)
```

The right side uses the **original** marginal probabilities. Let

```math
 k_a=\dim\left\{z:az^\top\in B+\sum_{i\in I_a} U_i\right\},\space
 \qquad \varepsilon=u^{-1/2}+(s/d)^{1/3}\space
                   +\sqrt{H/d}+s\sqrt{\beta/(du)} .
```

Then

```math
 \boxed{\displaystyle\frac{\mathbb E k_a}{u}\space
      \le \frac{\dim B}{u^2}+36\varepsilon .}                     \qquad (20)
```

For example join labels $i,j$ if $`\Pr[i,j\in J_a]\gt\beta p_i p_j`$. Take $`I_a`$ maximizing $`k_a`$ among independent sets in this graph inside the list. It satisfies (19). Equivalently one can delete any vertex cover of the induced graph, optimizing the survivors separately for every query. With $`s=o(u^{3/2})`$, $`H=o(u^2)`$ and constant $`\beta`$, the last term in (20) is $`o(1)`$. Even allowing any fixed $`o(u^2)`$-dimensional space, such survivors then give only $`o(u)`$ mean output dimensions. The fraction answering all outputs is at most the same right side of (20). For the actual grid the zero query is counted as answering all outputs.

Thus on lists originally covering $`E_a`$ the deleted part must carry $`u-o(u)`$ dimensions on average modulo these survivors. This statement is about individual losses. It does not add their costs across queries. [RIGIDITY's matching argument after (7)](https://github.com/amcnamara/research-complexity/blob/bc6bd222944c6dd6aea8e0ddb52e36ccf52a8717/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-rigidity/rank.md) already gives a linear matching requirement when a cheap complete scheme is assumed. Here the output is a dimension estimate on arbitrary partial coverage, with a leading charge for $B$ and query-dependent grouping.

## Proof

Assume $`s\gt0`$ and fix $`0\lt\xi\le1`$, $`b\ge1`$. In [the first balancing argument](overlap.md#1-balance-the-available-subspaces-after-a-common-deletion), quotient out $B$ as well as the equal-row space before optimizing. Use the same weights and $`c=2s/(\xi d)`$ in place of $`8s/d`$. The additional quotient in the optimization has dimension at most $`\xi d`$. The map $T$ so obtained kills $B$ and the equal-row space, has rank at least $`d-\dim B-\xi d`$ and gives

```math
 \sum_i p_i P_i\preceq c I,\qquad\space
 \sum_i p_i\log(2e/p_i)P_i\preceq (2H/(\xi d)) I.                  \qquad (21)
```

Use $`M_j z=T(e_j z^\top)`$. In [the second balancing argument](overlap.md#2-normalize-the-query-maps-without-assuming-good-conditioning) minimize $`\dim(\sum_j M_j F)-2b\dim F`$ over output subspaces $F$. On the complement $Z$ of a minimizer each prefix of $t$ independent directions has joint image dimension at least $`2bt`$. The minimizer has image dimension at most $`2bu`$, so $`r=\dim Z`$ satisfies

```math
 u-r\le 1+\dim B/u+\xi u+2b .                                     \qquad (22)
```

If $`r=0`$ this alone suffices. Otherwise restrict to $Z$ and minimize $`\log\det(I+\sum_j M_j X M_j^\top)-b\log\det X`$. The same prefix-minor proof bounds this objective below on an escaping subsequence by a constant plus $`b\sum_j|\log\lambda_j(X)|`$. Define $`C=(I+\sum_j M_j X M_j^\top)^{-1/2}`$ at the minimum and $`N_j=C M_j X^{1/2}/\sqrt b`$. Differentiation gives

```math
 \sum_j N_j^\top N_j=I_r,\qquad\space
 \sum_j N_jN_j^\top=(I-C^2)/b\preceq I/b,\qquad\space
 \mathrm{tr}(I-C^2)=br .
```

For the centered standardized coordinates $`x_j`$ put $`Y=\sum_j x_j N_j`$. In (8) of the overlap proof the adjacent pairing involving the right covariance gives $r$, and each of the other two costs at most $`r/b`$. Hence

```math
                    \mathbb E\|Y^\top Y-I_r\|_F^2\le2r/b .
```

Use $`G_0=\sum_{i\in I_a}P_i`$, $`G=C G_0 C`$, $`m=\mathrm{tr}(G_0)`$, $`o=\mathrm{tr}(G_0^2)-m`$ and $`\delta=m-\mathrm{tr}(G)`$. By (19), (21) and the tail integration of (9) in the overlap proof,

```math
 \mathbb E o\le \beta c s,\qquad\space
 \mathbb E\delta\le cbr,\qquad\space
 \mathbb E\,\mathrm{tr}(YY^\top G)\le (12 H/(\xi d))r .             \qquad (23)
```

For the last estimate it suffices to use the larger events $`i\in J_a`$, since every contribution is nonnegative. Up to this point the normalizations use no successful output.

Let $R$ be the orthogonal projector in $Z$ onto the inverse image, under the invertible $`X^{1/2}`$ on $Z$, of the recovered output directions intersected with $Z$. Its trace is at least $`k_a-(u-r)`$. Write $`A=Y R Y^\top`$ and let $P$ project onto the range of $G$. Then $`AP=A`$ since $T$ kills $B$ and the common centering direction. Also $`PG=G`$, $`\mathrm{tr}(P)\le m`$ and $`\mathrm{tr}(G^2)\le m+o`$. Expanding the nonnegative trace of $`(P-G-A)^2`$ gives

```math
           2\mathrm{tr}(A)-\mathrm{tr}(A^2)\space
           \le 2\mathrm{tr}(AG)+o+2\delta .
```

By cyclicity the left side is $`\mathrm{tr}(R)-\|R(Y^\top Y-I_r)R\|_F^2`$. Projection contracts the Frobenius norm, and $`A\preceq YY^\top`$. Combining these facts with (22) and (23) yields

```math
 \frac{\mathbb E k_a}{u}\le \frac{\dim B}{u^2}+\space
 \frac{1+2b}{u}+\xi+\frac{2}{b}\space
 +\frac{24H+4sb}{\xi d}+\frac{2\beta s^2}{\xi d u}.               \qquad (24)
```

If $`\varepsilon\ge1`$ the result is trivial. Otherwise set $`\xi=\varepsilon`$ and $`b=1/\varepsilon`$. The five terms after the dimension charge are at most $`3\varepsilon,\varepsilon,2\varepsilon,28\varepsilon,2\varepsilon`$, respectively. This proves (20). If $`s=0`$, take only the initial quotient and use zero projectors, so the proof of (24) goes through without weights.

## How far the deletion test reaches

For a fixed small space $B$, group and charge only the readings retained outside it. In the graph construction one can take $B$ to be all special columns. The forced overlap of the colored graph then contributes nothing to the necessary test on the ordinary readings. More generally (20) applies after discarding *any* fixed span of $`o(u^2)`$ dimensions, even when insisting on only a fixed positive fraction of the original output directions on a fixed positive fraction of the queries. A sufficient next step would be to extract this much response under (19) after such a quotient, with $`H=o(u^2)`$ and $`\sqrt\beta s=o(u^{3/2})`$ from any putative scheme of worst cost $`o(u^{3/2})`$. The graph layer can be removed, but there is no such extraction here for the remaining arbitrary dictionary.

[Partial.lean](Partial.lean) checks the compressed trace identity and the pointwise square estimate including the trace and range hypotheses, for rectangular real matrices. The axiom reports for those two lemmas contain only `propext`, `Classical.choice` and `Quot.sound`. The choices of projections, two minimizations, moment estimates and consequences are hand proofs. Use the adjacent Mathlib build from the checkout root.

```sh
d=programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-span
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Partial.lean")
node graph/github_math.cjs "$d/partial.md"
```
