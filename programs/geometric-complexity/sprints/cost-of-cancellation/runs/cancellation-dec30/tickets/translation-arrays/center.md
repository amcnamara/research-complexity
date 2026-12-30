# Isolating the remaining width question

**Author reduction.** This is a refinement of [(4)](transfer.md) in the same exact test. The minimum positive width differs by at most $pq+2+2tp$ from that of the following problem with only two signs per output entry. In particular a diverging gain over $`D\log D`$ is equivalent in the two problems. There is no assertion here that such a gain exists.

## A common center and signed differences

As in (1), use all rows $w=w(A,X)$ and all binary tuple labels $B$. Choose vectors $`\alpha_B`$ in the original $D$ coordinates. Seek nonnegative row vectors $f(w)$ of length $s$, nonnegative column vectors $`g_B`$ and signed column vectors $`v_{Bij}`$ satisfying

```math
 \begin{aligned}
 h(w)&=w\cdot \alpha_A,\\[0pt]
 f(w)\cdot g_B&=h(w)-w\cdot \alpha_B,\\[0pt]
 f(w)\cdot v_{Bij}&=((A-B)X)_{ij},&
 |v_{Bij}|&\le g_B \quad\text{coordinatewise}.
 \end{aligned}                                                     \qquad (16)
```

Only the centers, indexed by tuples, enter $h$. In particular the first two lines cannot be replaced by unrelated nonnegative constants on pairs of tuples. The actual column factors for the two signs can be $`g_B\pm v_{Bij}`$. Even $`2g_B\pm v_{Bij}`$ work with doubled centers. For this latter choice the support is constant across **all** $`(i,j,\pm)`$ at each $B$. These are algebraic data. The construction below specifies a single preimage for each actual sum.

Write $`s_*`$ for the least feasible width. With the two minima defined in the transfer,

```math
 s_*\le r_0\le r_*\le s_*+pq+2+2tp .                                \qquad (17)
```

Unlike the hull in (4), the last upper bound in (17) also pays for a negative lift of size at most $`2D+2tp+2tq s_*`$. This is a polynomial cost at polynomial width. It can be too large if the negative side must itself stay near counting size. All cost statements are for nonuniform real lifts.

### From tight columns

Take the smaller table with factors $f,g$. For each $B$ use all $t(q+1)$ sums $`c_{Bi\eta}+z_B`$ for $`\eta`$ zero or a singleton. Let $`\alpha_B`$ be their sum and $`g_B`$ the sum of their column vectors. Evaluating at the price of $B$ gives zero slack on every summand. Thus $`h(w)=t(q+1)(P+h_Q(w))=w\cdot \alpha_A`$ at the row of $A$, and the sum of the slacks at $B$ is $`h(w)-w\cdot \alpha_B`$. Take $`v_{Bij}`$ to be the column vector at $`(B,i,e_j)`$ minus that at $(B,i,0)$. Formula (2) gives the required value, and the two nonnegative terms are included in the common sum. This proves the first inequality with no extra width.

Compare [variation (3)](../dense-mixtures/variation.md) at `25079de5effcb086fa39e8cff71314ca447e56bd`. The same column subtraction appears there. Here we keep the actual nonnegative row functions, a shared dominating vector per tuple and the linear readings of **differences** of its costs. Keeping these conditions enables a converse without passing through a signed change of basis.

### From the centered system to every sum

Take feasible data of width $s$. Use variables $`\alpha\in\mathbb R^D`$ in a coordinate box containing all centers, and $`B\in[0,1]^{t\times p}`$, now allowed to be fractional. For each $`i,j,\epsilon`$ with $`\epsilon=\pm1`$ require one vector $`u_{ij\epsilon}\in\mathbb R_+^s`$ satisfying the simultaneous equations

```math
 f(w)\cdot u_{ij\epsilon}
   = h(w)-w\cdot\alpha+\epsilon ((A-B)X)_{ij}
                \quad\text{at every tested row}.                    \qquad (18)
```

These are affine equations on the variables. At every binary label the pair $`(\alpha_B,B)`$ is feasible using $`g_B+\epsilon v_{Bij}`$. Adding the two signs gives $`h(w)\ge w\cdot\alpha`$ throughout. Write $`h_{ia}`$ for the reading vector of $`2b_{ia}-R_a`$ as in the transfer, where the second subscript denotes the left label. Define

```math
 H(B)=-L\sum_{ia} B_{ia}h_{ia},\qquad
 Q'=\{2tq\,\alpha+H(B): (\alpha,B)\ \text{admit the lifts in (18)}\}.
```

Choose the same large $L$ as for (6). This is the projection of a polyhedron, bounded in visible coordinates, with the stated negative cost. At $w(A,X)$ the point $`2tq\,\alpha_A+H(A)`$ simultaneously maximizes both terms. The deficit at any feasible pair is exactly

```math
 2tq\,(h(w)-w\cdot\alpha)+L\sum_{ia}|A_{ia}-B_{ia}|R_a.                 \qquad (19)
```

The second term uses only that $A$ is binary. This explains why fractional labels in the negative lift cause no additional loss.

For a word $c(y,x,v)$ use the **same** $s$ row factors with one nonnegative column vector

```math
 \sum_{ij,\epsilon}\left(1+\epsilon y_i v_j/2\right)u_{ij\epsilon}.
 \qquad (20a)
```

Its value is the first term of (19) plus $`\sum_{ij}((A-B)X)_{ij} y_i v_j`$. Add the $pq+2$ terms of (3) with the penalty terms. These remain nonnegative by convexity in $B$. Finally add

```math
 \sum_{ia}\big[
 b_{ia}B_{ia}(L+y_ix_a)+(R_a-b_{ia})(1-B_{ia})(L-y_i x_a)
 \big].                                                           \qquad (21a)
```

These are $2tp$ nonnegative products. They give the second term of (19) minus $`\sum_{ia}(A_{ia}-B_{ia})R_a y_i x_a`$. By (11) this is precisely the correction needed. Thus the factors give the full table, including all original ties and all added points.

At the designated translates always use the binary witnesses first. Since $L$ separates their scores by more than the word range, no two designated sums conflict. For each remaining sum choose any one of its decompositions and a feasible witness, shared across all rows. This proves (17). In particular one can impose a polynomial negative budget at the displayed size even when (16) came from an addition with no such bound. This conclusion concerns the tested table. For genuine pairs the separate transfer in (7) starts from an actual pair.

## When the original box suffices universally

Suppose for each tested row $w$ the **values** of $`w\cdot z_B`$ of the selected optimizers in the original full table are affine in the bits of $B$. Invisible coordinates of the points may still vary arbitrarily. Write $`w\cdot z_B=d(w)+\sum_{ia}d_{ia}(w)B_{ia}`$. Since the maximum is at $B=A$, changing one bit shows that each coefficient is weakly positive for $`A_{ia}=1`$ and weakly negative otherwise. Thus

```math
 E(w,z_B)=\sum_{ia}|d_{ia}(w)|\,|A_{ia}-B_{ia}|.
```

Replace the entire addition by the prescribed box in (11), increasing $H$ until $`e_{ia}\ge |d_{ia}(w)|`$ everywhere and $`2H\gt1`$. Such a finite choice exists by the positive uniform margin and bounded prices and points. Keep the old columns at $`z_B`$ for the new corner $B$ and add $`(e_{ia}-|d_{ia}(w)|)|A_{ia}-B_{ia}|`$ by two oriented products per bit. The corner and coincidence argument after (15) applies verbatim. Hence the minimum for the prescribed box, optimizing its scale, exceeds the minimum for affine visible optimizer values by at most $2tp$, with only $2tp$ negative inequalities. There is no uniform bound here on the scale needed to replace arbitrary old points.

The affine restriction is substantive even for a short negative lift. For $`tp\ge2`$ take two distinct tuple positions. Add the segment $[0,d]$ where $d$ reads the sum of their two left totals minus $`q_-\lambda/2`$, with $`q_-`$ and $`\lambda`$ as in (11). The endpoint $d$ wins unless both bits are one. Zero wins then. Every choice is strict throughout the sign cube. At a fixed tested price the four values have nonzero mixed difference, so no choice of its optimizers satisfies the affine condition. This example tests the hypothesis only. It gives no lower bound against a different redesign.

## The width versus average comparison

At the selected translates (20a) has support independent of the word, since every coefficient is positive. Hence (8) applies at this width too. More quantitatively, for any $`1\le k\le t`$, use $k$ groups of selectors of size at most $`\lceil t/k\rceil`$. Replace the $pq$ edge coordinates in (3) by $kpq$ products. When $`u\ge1`$, the column coefficient for a group $I$ is

```math
 \sum_{i\in I}y_i\big((1-B_{ia})x_a+B_{ia}v_j-x_av_j/u\big).
```

When $u=0$, give $`1-x_av_j`$ to the first group only. These coefficients are nonnegative and sum to (3). At each selected translate the group's array uses only $`B_{ia}`$ for $`i\in I`$. The logarithmic cost summed over groups is at most $`t\ln 2`$ per edge. Consequently at width at most $`s_*+kpq+2+2tp`$ we can enforce $`\max_\ell\ln M_\ell\le\lceil t/k\rceil\ln2`$. This is a bound on a designed representation, with no assertion about a given section.

For balanced sizes at a width budget $W$ exceeding a sufficiently large constant times $`r_*+D`$ and at most order $`n^3`$, take $k$ of order $`\min(t,W/(pq))`$ within budget. The best possible maximum logarithm, and also the best average logarithm, among feasible redesigns of width at most $W$ then obey the following bounds, using [contrast (20)](../dense-mixtures/contrast.md) for the lower estimate.

```math
 c_\delta\,\frac{n^3}{W\log^3 n}
 \ \le\ 1+\text{best logarithmic count}
 \ \le\ C\left(1+\frac{n^3}{W}\right).                            \qquad (22a)
```

Here each best value is taken separately. The lower bound holds for every choice, including widths smaller than $W$. The upper bound controls the maximum itself, without inserting unused coordinates to dilute a mean. For the average alone, (8) already gives the upper bound at the actual output width of the additive-cost transfer.

In particular, **if** width $`O(D\log D)`$ is feasible, at a sufficiently large constant times that width these estimates run from order $`n/\log^4 n`$ to order $`n/\log n`$. A cap $`o(n/\log^4 n)`$ at every such budget would contradict (20) and give the requested gain. Neither (9) nor (22a) resolves feasibility there. By (17), the exact missing implication is to exclude width $`O(D\log D)`$ in (16), or exhibit such data. Every coordinate in the doubled signed system can already have at most two support patterns across tuples. Thus trying to recover word dependence **only on the inherited coordinates** cannot close this gap. The separately charged edge terms carry all of it in the reverse transfer.
