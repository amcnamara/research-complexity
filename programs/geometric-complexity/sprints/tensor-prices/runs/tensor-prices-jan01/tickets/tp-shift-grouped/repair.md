# Why cancellation cannot be repaired in small groups

This strengthens [the directional condition](directions.md) for **arbitrary grouped products**. It allows a signed contraction to be repaired by replacing whole groups of labels with arbitrary nonnegative products. The replacement factors need not be linear functions of the old ones. We also allow mistakes on a small fraction of the vertices.

Take $`M=2^n`$, $`K=2^{n/3}`$, any fixed $`C\ge1`$, $`R=\lceil CK\rceil`$ and

```math
 \eta=\frac{1}{4096(C+1)^2},\qquad t=\lfloor\eta K\rfloor .
```

Use the exact grouped list (19) with $`r\le R`$, any $n$ row probes $L$ and the same $`a_i(x),d_i,D`$ as in [the rank test](directions.md). Thus $`D=\sum_i\dim\mathrm{span}\{L f_i(x,\cdot):x\in A\}`$. This theorem uses the slightly smaller $t$ displayed above. As there, the starting list and the shift can depend arbitrarily on the cut. Fixing a direction $`h\in\mathbb R^n`$ and column weights $`k\in\mathbb R^B`$ produces signed vectors

```math
 \alpha_i(x)=h^{\mathsf T}a_i(x),\qquad
 \beta_i(y)=g_i(y,\cdot)^{\mathsf T}k .
```

**Theorem.** Outside a fraction $`2^{-\Omega(M)}`$ of labelings, for every such list and $L$ there is a single subspace $`S\subseteq\mathbb R^n`$ of dimension at most $`(D+n+1)/t`$ with the following guarantee. Choose **any** $`h\perp S`$ and $k$ with $`h^{\mathsf T}LXk\gt0`$. Omit vertices from $A$ and $B$ at will, at most $`M/64`$ in total. Partition the labels into any disjoint groups $G$. Suppose each subtotal on the remaining rectangle satisfies

```math
 \sum_{i\in G}\alpha_i(x)\beta_i(y)
 =u_G(x)\cdot v_G(y),\qquad
 u_G(x),v_G(y)\in\mathbb R_{\ge0}^{s_G},
 \qquad \sum_G s_G\le R. \qquad (28)
```

Then

```math
 \max_G(|G|+s_G)\gt \eta K . \qquad (29)
```

In words, a repair at the same order of cost must combine a linear share of the original labels in one group or use a linear share of the target budget in one replacement. Taking a larger fixed $C$ covers different constant factors in the two budgets. Taking the entire set as one group is allowed and does not contradict (29).

If the sum of the internal matrix ranks of the row factors is $`o(nK)`$, we have $`\dim S=o(n)`$. When $`LX`$ has rank $n$, a choice of $k$ with the required positivity exists for every nonzero $h$ orthogonal to $S$. Thus either a substantial number of the row factors exploit large internal rank in the tested projections, or this constraint on joint repair holds throughout a large space of row directions. With $`D\ge nt`$ the subspace bound can be vacuous. The result also holds with the copies exchanged, or on columns by transposing and complementing the predicate.

## Encoding the replacements by spans

Apply the common projection of [(23)](directions.md#proof-by-projecting-both-column-inputs-together) with the new $t$. Take no remainder initially and use $d=n+1$ features. In what follows, $p$ is a candidate word, $w_i$ are the free coordinates of a candidate row and $B_i$ is the chosen basis of the projected row span, exactly as in that proof. The test starts with $`Z(p,w)T=0`$. By construction it follows that $`h^{\mathsf T}Z(p,w)=0`$ on **all** columns, including the columns not supplied to the test.

For each group store the subspace

```math
 E_G=\mathrm{span}\left\{
       \big((\alpha_i(x))_{i\in G},u_G(x)\big):
         x\ \text{a retained accepting word}
       \right\}\subseteq\mathbb R^{|G|+s_G}.
```

For the candidate row require additional nonnegative witnesses $`b_G\in\mathbb R^{s_G}`$ with

```math
 \big((h^{\mathsf T}B_iw_i)_{i\in G},b_G\big)\in E_G \quad\text{for every } G. \qquad (30)
```

An actual retained accepting word can use its own coefficients and replacement vector. For any retained rejecting $y$, (28) makes the linear form with coefficient vector $`((\beta_i(y))_{i\in G},-v_G(y))`$ vanish on $`E_G`$. Consequently (30) gives

```math
 \sum_{i\in G} (h^{\mathsf T}B_iw_i)\beta_i(y)
   =b_G\cdot v_G(y)\ge0 .
```

At $y=p$ this is incompatible with the value $`-e h^{\mathsf T}LXk\lt0`$ required of the sum over all groups. This proves separation on retained words. Only the subspace equations and the projected test are needed to recognize those words.

## Cost and exceptional sets

If (29) fails the subspace equations cost at most

```math
 \sum_G (|G|+s_G)^2\le 2R\eta K
```

real parameters. Describe each subspace by a padded square system. Its coefficients multiply fixed linear forms in $w$ using at most $D$ more parameters for the vectors $`h^{\mathsf T}B_i`$. Together with the projected data this gives

```math
 v_0\le nD+D+tR+ntd+2R\eta K
       \le 5(C+1)\eta K^2
```

eventually. The system uses at most $`nt+2R`$ equations, at most $R$ nonnegative variables, any required free variables and entries of degree at most two. The [Gram determinant count](directions.md#counting-equations-with-many-free-variables) and [sign bound with zeros](https://arxiv.org/pdf/2105.11996v1#page=7) give at most $`3R v_0\le15(C+1)^2\eta M`$ bits for the sign patterns for large $n$. The choices of $r$, the $`d_i`$, groups and integer replacement widths cost $`O_C(R\log R)=o(M)`$ bits. Omitted vertices can be recorded with their correct colors in a number of ways bounded by

```math
 \sum_{j\le M/64}\binom Mj2^j\le 64^{M/64}(1+2/64)^M\lt 2^{M/6}.
```

Thus fewer than $`2^{M/4}`$ labelings admit a violation. There is no union bound over real probe coefficients or factorizations. As in (22), this proof allows an extra subtotal linear in fixed features of the first word with $`d\le K/n^2`$ whose extension vanishes at $x=y$. In fact for the rejecting-word contradiction it suffices that $`\sum_v h^{\mathsf T}D_0(y,y,v) k(v)\ge0`$ for the chosen direction and each retained rejecting $y$. With this more general remainder use the dimension bound $`(D+d)/t`$.

## Two other consequences

**Many different negative pairs.** Form a bipartite graph of those $`(x,y)`$ at which some $`\alpha_i(x)\beta_i(y)\lt0`$. Any maximal matching has more than $`M/128`$ edges. Otherwise omit all its endpoints. The remaining graph is empty, so singleton groups and the absolute values of the vectors obey (28), contradicting (29) for large $n$. Each label has at most two rectangles of negative pairs, according to orientation of the signs. Assign the matching edges to these $2R$ rectangles. A rectangle assigned $j$ matching edges has at least $`j^2`$ pairs. Thus even counting just one witness per matching edge forces more than $`M^2/(32768 R)`$ negative label-entry incidences over the original rectangle by Cauchy–Schwarz.

**Sparse linear changes of coordinates.** Suppose instead that a real matrix $P$ with at most $R$ rows satisfies $`P\alpha(x)\ge0`$ on the retained accepting words and that every $`\beta(y)`$ on retained rejecting words is a nonnegative combination of its rows. Then $P$ must contain more than $`\eta K^2`$ nonzero coefficients on the typical cuts. Indeed replace (30) by $`P(h^{\mathsf T}B_i w_i)_i\ge0`$ with at most $R$ slacks. This suffices for the same rejecting-word contradiction. At most $`\eta K^2`$ real entries fit the parameter budget above, and even specifying their support in an $`R\times R`$ array adds only $`R^2=o(M)`$ bits. This includes invertible changes taking row and inverse-transposed column factors to nonnegative ones. Unrestricted dense changes or a repair acting on one large group are not excluded.

**A limit of the sign test alone.** Splitting a constant product into all four bit pairs at each of the $`n^2`$ pairs of positions of the second copy can create both signs after a nonconstant signed probe. Such extra terms can sum back to a constant with a small group. Equations (28)–(30) charge for the grouped repair and therefore still apply in the presence of this kind of padding.
