# Checking the posterior agreement bound

This tests [the planted-row step](https://github.com/amcnamara/research-complexity/blob/9d2a042ca014227960b6ca9a2b84ef120a6c7afb/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-certificates/proof.md#L81-L99) in the assigned argument. Given the observed set $Q$ of orientation cells, consider rows that have **no** witness sharing fewer than $k$ positive cells with them. Two such rows, even two equal ones, have at least $k$ positive agreements. The proof needs their conditional probability under the ambient planting experiment to be at most $`2^{-k}`$.

The [Lean check](Agreement.lean) uses a recurrence on pairs of rows. It works directly on the posterior support, without passing through a mixture of uniform alphabets. The extra factor in its estimate is only used to check this step.

## What is being conditioned on

Plant a uniformly random signed row $X$ from the entire product by adding all its positive cells to a set with independent inclusion probability $`1/4`$. Within one block let $h$ be the number of observed cells and $`D_i=M+4h`$, with $`M\ge16`$ pairs per letter. Each negative symbol has posterior probability $`1/D_i`$. Each of the $h$ available positive symbols has probability $`4/D_i`$. Indeed planting a present cell multiplies the likelihood of that observation by four, while planting an absent cell is impossible. The law factors because both initial draws and observations factor by block.

Write $`p_i`$ for this strictly positive law on its support. Set $`\lambda_i=4/(D_i-4)`$ when $`h\gt0`$ and zero otherwise. In the first case $`D_i\ge20`$. In either case $`0\le4\lambda_i\le1`$. For row symbols $u,v$ use the kernel

```math
c_i(u,v)=\lambda_i\left(\frac{\mathbf1_{u=v}}{p_i(u)}-1\right).
```

A shared positive symbol gives $`c_i=1`$. No claim about shared negative symbols is needed. The matrix with entries $`1+4c_i(u,v)`$ is nonnegative and averages to one in the second argument under $`p_i`$. These properties are checked by `positive_hit`, `nonnegative` and `normalized`. The derivation of the posterior from the sampling experiment is by hand.

## The recurrence

Restrict the rows to the family $F$ being tested. For matrices $A,B$ on $F$ write $`A\preceq B`$ if $`|v^\top A v|\le v^\top B v`$ for every rational vector $v$. Products of kernels below are entrywise. Multiplication by $`c_i`$ preserves this comparison. For each symbol $j$ set $`g_j(x)=\mathbf1_{x_i=j}/p_i(j)-1`$. Then

```math
c_i(x_i,y_i)=\sum_j\lambda_i p_i(j)g_j(x)g_j(y).
```

Apply the comparison to $`v(x)g_j(x)`$ for each $j$ and use the triangle inequality with these nonnegative weights. This is `centered` using `gram`.

On an empty list of coordinates take $`B=R_0`$ to be the all-ones matrix, and $`R_a=0`$ for $`a\ge1`$. When a coordinate with kernel $c$ is added, update simultaneously by

```math
B'=(1+4c)B,\qquad R'_0=1,\qquad
R'_{a+1}=R_{a+1}+c(3R_a-R_{a+1}).
```

All the $`R_a`$ satisfy $`R_a\preceq B`$ by induction. Indeed $`3R_a-R_{a+1}\preceq4B`$, and the entrywise multiplier preserves the comparison. For the zeroth score use $`0\preceq4B`$ for the extra term. Also $`R_a(x,y)=3^a`$ as soon as at least $a$ processed coordinates have kernel entry one at that pair. A new entry one makes $`R'_{a+1}=3R_a`$ there. If the old threshold was already attained, the correction vanishes. These are `compare_scores` and `score_of_hits`.

Finally use $`p(x)=\prod_i p_i(x_i)`$, keeping the original masses on $F$ and writing $`b=\sum_{x\in F}p(x)`$. At threshold $k$ the score is constant on all pairs in $F$. Since each nonnegative budget row averages to one on the full product, the formal conclusion `posterior` follows from

```math
3^k b^2 \le \sum_{x,y\in F} p(x)p(y)B(x,y)
\le b,\qquad b\le3^{-k}\le2^{-k}.
```

The empty family is allowed. This bound concerns the ambient posterior conditional on $Q$. Conditioning on membership in the compressed row family comes **after** averaging over $Q$ and costs the reciprocal of its density once.

## Replay and limits

From the repository root, Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` runs as follows.

```sh
set -e
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-certificates/Agreement.lean")
```

The printed dependencies are `propext`, `Classical.choice` and `Quot.sound`. The theorem `PositiveAgreement.posterior` takes rational probability vectors on finite coordinate supports, bounded nonnegative kernel parameters and a family with at least $k$ entries equal to one for each pair. It proves $`3^k b\le1`$, including the product summation. The identification of the bad rows with such a family, the planting law, compression, the spread estimate and the DAG simulation are outside this Lean statement.
