# Statement for a separate check

Write $`E_N=\mathbb R^{\binom N2}`$ in the unordered edge basis with Euclidean norm. Take integers $`2\le h\le\sqrt N`$, $`t=\lfloor N/h\rfloor`$, $J\ge1$, and $J$ arbitrary real symmetric operators $`0\preceq M_j\preceq I`$ on $`E_N`$. Assign each of $N$ labels $a$ to a group $`g(a)\in[t]`$ of size $h$ or $h+1$ and a sign $`s_a\in\{-1,1\}`$. Define $`U:E_t\to E_N`$ on edges by $`(Ux)_{ab}=s_as_b x_{g(a)g(b)}`$ across groups and zero within groups.

1. Does there exist an absolute $C$ such that some single choice of groups and signs satisfies the following inequality simultaneously for all $j$ in spectral norm?

```math
\left\|U^\top M_j U-\frac{h^2\,\mathrm{tr}(M_j)}{\binom N2}I\right\|
\le C h^{3/2}\log^{3/2}(2NJ).
```

2. Independently, let $`C_n`$ be the complete cut polytope on $N=n+1$ labels in these coordinates, $`D=\binom N2`$. Fix constants $`A\gt0`$ and $`0\lt\alpha\le1`$. For arbitrary real polytopes $`C_n+Q=R`$, suppose $R$ is the projection of a polyhedron with at most $`n^A`$ inequalities, free equations and possibly unbounded fibers. Must the Euclidean diameter of **every** orthogonal projection of $Q$ onto at least $`\alpha D`$ dimensions be $`\Omega_{A,\alpha}(n/\log^2 n)`$?
