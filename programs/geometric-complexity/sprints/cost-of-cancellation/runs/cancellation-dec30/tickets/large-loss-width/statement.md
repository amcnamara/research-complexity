# Large losses and positive lifts

This is a statement for independent testing. Work with $`C_n=\mathrm{conv}\{(x_i,x_ix_j)_{i,\ i\lt j}:x\in\{0,1\}^n\}`$ in the singles and all distinct pairs. Write $`D_n=\binom{n+1}2`$. Cut coordinates are $`z_{0i}=x_i`$ and $`z_{ij}=x_i+x_j-2x_{ij}`$, using $`x_{ij}`$ for a product coordinate. Prices are linear functionals. All unit vectors and widths below use the Euclidean metric in the cut chart. Deficit at price $u$ and point $q$ of a polytope $Q$ means $`h_Q(u)-u\cdot q`$.

Let $`b_+(j)`$ be the minimum number of inequalities in a real polyhedral lift of $`C_j+Y`$ over all nonempty polytopes $Y$ with **no** budget on $Y$. Equations are free and fibers may be unbounded.

Choose one nonempty polytope $Z$ in the source space and count the inequalities in its lift. Allow any finite sequence of whole exposed faces and real affine maps taking $`C_n`$ exactly onto $`C_m`$. Apply the same exposures and linear parts to $Z$, giving $Z'$ up to translation. A budget $M$ allows any nonempty terminal polytopes $Y_1,Q$ such that $`h_{Z'}+h_{Y_1}-h_Q`$ has at most $M$ affine pieces on each affine line. Zero correction includes $`Q=Z'`$ with $`Y_1=\{0\}`$. Every test is after the choice of $Z$.

**Quantitative sufficiency.** Given $`n\ge4`$, integer $`M\ge1`$, $`W\ge1`$ and $`0\lt\theta\le1/2`$, some integer

```math
N=O\left(D_n^4\left(D_n\log(2D_n)+\log(2M/\theta)\right)^2\right)
```

suffices for one $Z$ of cost at most $`b_+(N)`$ with both properties below for **every** such chain and correction with $`4\le m\le n`$.

1. Width of $Q$ exceeds $2W$ in every unit direction.
2. For every two unit prices at Euclidean distance at least $`2\theta`$ no point of $Q$ has deficits at most $W$ on both.

**Two-row test.** For $`m\ge4`$ let $`\ell=m-3`$ and $`P=\ell^2+1`$. Use one row for each chosen triple of selectors, with an arbitrary order of the remaining payload labels for each selector. In the binary chart put single and within-group pair coefficients $P,-2P$ on selectors and $1,2$ on payloads. Give each cross pair coefficient $`-(2a-1)`$ for its payload rank $a$ starting at one in that selector's order. Divide the entire functional by $P$. For each terminal word choose a single $`q_x\in Q`$ shared across rows. For each row take the mean deficit at $`q_x`$ under independent bit probability $`p=1/3072`$, conditional on exactly one selected bit of the triple being one. Require that the average of these means exceed $1/48$ for every choice of two distinct triples, their orders and the shared points. The sufficiency statement implies this test with $`\theta=1/64`$ and $`W=1/(3p(1-p)^2)`$.

**Quantitative necessity.** Suppose a lift of $Z$ costs $b$ and take just zero correction and one terminal size $`4\le m\le n`$.

* Positive width on every image implies $`b\ge b_+(n-m+1)`$. So does exclusion of simultaneous exact optimizers for orthogonal unit price pairs.
* The two-row test on every image implies $`b\ge b_+(k)`$ whenever $`m+r+2rk\le n`$ and $`k\ge1`$, with $`r=1+\lceil\log_2(4P)\rceil`$. This holds even for the weaker requirement that the two rows have no common optimizer.

**Family statement.** At the threshold $`m\ge\max(4,\lceil n^{3/4}\rceil)`$, polynomial cost of any one of these tests is equivalent to polynomial $`b_+(j)`$. This holds for existence in the nonuniform real model, both without correction and for each fixed budget sequence with $`\log M`$ polynomially bounded, chosen before the additions. For separation use $`\theta=1/64`$ and any fixed $`W\ge1`$. No claim of polynomial growth or superpolynomial growth of $`b_+`$ is part of the statement.
