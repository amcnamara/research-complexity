# Counting active terms when the output basis can follow the query

**TENSOR · complementary test on the original tables.** The [high-rank perturbation](reuse.md) forces linear average reuse in a modified dictionary. Here we keep the [original tile readings](proof.md), without its optional dense modification. For a fraction tending to one of the grid queries, **every** basis and every exact common decoder using at most $s$ labels have at least $`u^2/(3s)`$ paired incidences per reading on average. This diverges even on these original tables. The elementary fixed-column union bound alone would leave open the possibility of picking a better output basis *after* seeing the query.

## A uniform projection test

Partition the output coordinates into nonempty blocks $I$ of size at most $k$. Fix a subspace $`U\subseteq\mathbb R^u`$ of dimension $t$ with $`k+t\le u/5`$. For each of $`L\le u^3`$ labels fix

```math
        D_i=B_i+F_i ,
```

where $`B_i`$ is supported on columns of a single assigned block $`I(i)`$ and every column of $`F_i`$ belongs to $U$. These choices precede the query. A dense matrix with unrestricted columns need not admit this decomposition. Put $`K=u^4`$ and $`h=\lfloor u/3\rfloor`$.

For all but an $`o(1)`$ fraction of the $`K^u`$ grid vectors $a$, the following holds simultaneously. Take **any** $`z,x\in\mathbb R^u`$ and coefficients $`c_i`$ satisfying

```math
            az^\top=\sum_i c_i D_i .
```

For **each** block $I$ with $`z_I^\top x_I\ne0`$, more than $h$ labels assigned to $I$ satisfy both $`c_i\ne0`$ and $`D_i x\ne0`$. We only need one rank-one equation for this assertion. The common list requirement enters when summing it over outputs.

**Proof.** Multiply the matrix identity by $x$ restricted to $I$ and extended by zero, then work modulo $U$. Only the $`B_i`$ assigned to $I$ can survive. If $`D_i x=0`$ then $`B_i x\in U`$ as well. As $`z_I^\top x_I\ne0`$, divide by that scalar. If at most $h$ labels qualify, this gives

```math
 a=\sum_{j=1}^h \lambda_j (B_{i_j})_{:,I} y+\sum_{l=1}^t \mu_l w_l ,
```

where $`w_l`$ form a fixed basis of $U$, $`y=x_I`$ and we pad with a dummy zero matrix. For fixed labels and block this is a polynomial image in at most $`h+k+t`$ real parameters of total degree at most two. The parameter $y$ is shared across the terms. We do not assume it belongs to a finite set.

A quadratic map of $d$ real parameters meets the grid in at most $`(2uK+1)^d`$ points. For each grid point $a$ in the image take the polynomial

```math
 \prod_{p=1}^u\ \prod_{\substack{0\le j\lt K\\[0pt] j\ne a_p}} (X_p-j).
```

It vanishes at every other grid point and survives at $a$. Pull these polynomials back by the map. Evaluating at one preimage per point proves linear independence. Their total degrees are at most $`2u(K-1)`$, so allowing degree up to $`2uK`$ in each parameter gives the stated dimension bound.

There are at most $u$ blocks and $`(L+1)^h`$ padded lists per block. The exceptional fraction is at most

```math
 \frac{u(L+1)^h(2uK+1)^{h+k+t}}{K^u}
 \ \le\ u^{(8/3+1-4+o(1))u}=o(1).
```

This counts all choices of the two directions and decode coefficients, even when they depend arbitrarily on $a$.

## Applying the test

Use any output basis $`z_j`$ and its dual $`x_j`$. Since $`z_j^\top x_j=1`$, at least one block has a nonzero pairing. Use $`c_i=v_i^\top z_j`$ from any joint decoder, zero off its list. More than $h$ terms in that test make a nonzero contribution $`c_i D_i x_j`$. Thus any list of length at most $s$ has at least $`u(h+1)/s`$ incidences per label on average. Arbitrary invertible right mixing of the stored matrices gives the same assertion. Indeed a representation of $`az^\top`$ using $`D_i H`$ yields one using $`D_i`$ for $`H^{-\top}z`$, with contracting vector $`Hx`$ and unchanged pairing and contributions.

The original digit tables satisfy the hypotheses with $`t=0`$ since each matrix uses a single output tile of width at most $k$. The original order therefore forces average use at least $`\Omega((\log u/\log\log u)^{3-\log_2 7})`$ even on minimum lists and with arbitrary adaptive mixing. In the original coordinate basis there are at most $k$ paired uses per label. These bounds leave a gap. The same test covers a common rank-one offset with $`t=1`$ and one extra reading, using $`s+1`$ in the denominator and assigning the pure offset an arbitrary block. It does not cover an arbitrary full-rank offset. [CONSTRUCT's parallel tables](https://github.com/amcnamara/research-complexity/blob/25edad1cd6c1e951330dc872b752f1312f198a32/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-construct/construction.md) also have one output tile per label by their equation (3).

[Grid.lean](Grid.lean) proves the grid intersection estimate for arbitrary quadratic coordinate polynomials, including the pullback separation and monomial count. The application to projected matrices, parameter count and asymptotics are hand arguments. The axiom report uses only `propext`, `Classical.choice` and `Quot.sound`.

```sh
d=programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-tensor
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Grid.lean")
```
