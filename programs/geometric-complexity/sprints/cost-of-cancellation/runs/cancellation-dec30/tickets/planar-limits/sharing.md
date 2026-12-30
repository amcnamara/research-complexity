# What one joint positive lift must pay to keep the sector sums

Fix local outer lifts as in [the extraction](sectors.md#cost-of-one-recombination). Index them by $s$. Each lifted polyhedron $`P_s`$ projects affinely onto a polytope $`T_s`$ by a map $`a_s`$. Write $`g_s`$ for its list of $`m_s`$ inequality slacks. The fibers can be unbounded. On the price box $W$ put $`h_s=h_{T_s}`$, including **off** the patch where $s$ was obtained. On the product $`P=\prod_s P_s`$ write $`a=\sum_s a_s`$, $`g=(g_s)_s`$, $`T=\sum_s T_s`$. All assertions here allow arbitrary extra variables and free equations. They are for the specified recombination, before a change of the sector heights.

**Joint multiplier count.** At each $w\in W$ choose local nonnegative optimal multipliers $`u_s(w)`$ so that identically on the affine equations of $`P_s`$,

```math
 h_s(w)-w\cdot a_s=u_s(w)\cdot g_s .                                  \qquad (9)
```

Choose equations defining the affine hull, adding implied equations for free. Optimal duality supplies these multipliers. Let $J$ be the minimum nonnegative rank of the matrix with rows $`u(w)=(u_s(w))_s`$ over all such choices. The **same** row generator must work for the entire concatenation. For a polytopal $W$ this is a finite test. Subdivide $W$ by all support regions of the $`T_s`$ jointly and take all vertices of the resulting cells. Within each cell extend by fixed convex interpolation since the left sides of (9) are affine there. This preserves (9), nonnegativity and the same rank bound. No subdivision size is charged.

Then $J$ is exactly the least number of inequalities in **one** outer lift with both of the following properties.

* It has support $`\sum_s h_s`$ throughout $W$.
* There is a single affine map of the original lifted product $P$ into the new lift preserving $a$.

In particular this tests sharing of actual inequalities, even when neither the sector decomposition nor the individual dual multipliers need be separately output.

**Proof.** Factor $u(w)=f(w)B$ at width $J$ with both factors nonnegative. Retain the product equations and replace all product inequalities by $Bg\ge0$. The identity map of $P$ is feasible. Summing (9) bounds the visible support by $`\sum_s h_s`$ on all the tested prices, with equality by containment of $T$. One combined inequality can involve any number of sectors.

Conversely take such an outer lift with $b$ inequalities and pull its slacks back by the affine map. Each pulled-back affine slack is nonnegative on the product. By affine Farkas they have the form $Bg+c$ on its affine hull with $B,c\ge0$. At $w$ choose nonnegative optimal multipliers $f(w)$ of the new lift. Then

```math
 \sum_s h_s(w)-w\cdot a=f(w)Bg+f(w)c .
```

At a product of optimizers the left side is zero, forcing $f(w)c=0$ and zero contribution from each block. Vary the point of one block at a time keeping every other block optimal. The corresponding block of $f(w)B$ satisfies (9) throughout $`P_s`$, hence on its affine hull. Thus $J\le b$. The argument uses only attainment of finite LP optima, with no boundedness of the preimages.

## Removing the affine requirement

Let $L$ denote the nonnegative rank of the **one** table

```math
 \sum_s h_s(w)-w\cdot z,\qquad w\in W,\quad z\in T.                      \qquad (10)
```

Equivalently use the same finite cell vertices and the vertices of $T$, by interpolation. Then $L$ is precisely the least size of a lift of an outer set containing $T$ with these supports on $W$, with arbitrary preimages. The inequality from lifts to rank uses optimal dual multipliers and fixed preimages. For the reverse take a rank factorization $f(w)\cdot c(z)$ and impose the equations $`w\cdot z+f(w)\cdot y=\sum_s h_s(w)`$ on $y\ge0$. A finite basis suffices. This is the tight case of the [sandwich comparison of Braun, Fiorini, Pokutta and Steurer, v3, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7).

For the actual target width $r(W)$ the [single addition (4)](sectors.md) gives

```math
 r(W)\le L\le J\le\sum_s m_s .                                        \qquad (11)
```

Indeed the column at each visible sum is the column of (10) at that point since $C+Q\subseteq T$ and $`h_Q=h_T`$ on $W$. Thus the loss from the net width $r$ can be bounded by a necessary resource of a single lift retaining the sum. The condition $J=O(r+D)$ suffices even for arbitrarily many sectors. For instance if every local lift is identical up to translations and relabeling, identical multipliers cost only one copy. More generally suppose for each original inequality index $i$ the sector copies of that coordinate in (9) can be generated as nonnegative combinations of $`b_i`$ scalar row functions, with the same multiplier choices throughout. Then $`J\le\sum_i b_i`$ by concatenating these generators, counting any extra cuts too.

For a lower bound on $J$, fix one feasible point per block. The functions $`h_s`$ on $W$, modulo affine functions of price, span a space of dimension at most $J$. This follows by evaluating (9) at the fixed points and factoring the concatenation. It holds also on any affine slice. A lower bound using this test can vanish upon allowing nonlinear lifts of the product. The weaker number $L$ only requires one support function. The [two-scale example](shadow.md) tests both requirements on the full tie slice. Neither number is a lower bound after discarding the specified addition and local heights.
