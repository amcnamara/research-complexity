# When the linear exponent fails

Write $`L(G,b)=\log_2(2C_1(G,b)+1)`$ and use the [excess upper bound](upper.md) with binary logarithms. On a uniform simple four-regular graph of order $v$, with probability tending to one the graph has fixed positive edge expansion and

```math
L(G,b)=O\left(\log v+\frac{b}{\log(2v/b)}\right)
\qquad (1)
```

for **all** $`1\le b\le v`$ and every choice of the one charged vertex. This is an existence result also for a fixed sequence chosen before the budget. It needs no circuit hardness assumption. In particular if $`\log v=o(b)`$ and $`b=o(v)`$, then $`L(G,b)=o(b)`$ on such a sequence. Fixed expansion alone cannot force a linear exponent throughout that range.

## A bound simultaneous in the set size

Adapt the [switching count for a fixed excess fraction](https://github.com/amcnamara/research-complexity/blob/dd6c9ec0d10e7effb775679bb932fa2f0b3ad55d/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-products/regular.md#why-almost-every-regular-graph-qualifies). For any prescribed $`\ell\le v/2`$ distinct edges on the labeled vertices, their joint inclusion probability is at most $`(8/v)^\ell`$ for all sufficiently large $v$. Indeed, condition on any possible prefix and inspect the next edge $xy$. In a graph containing it, switch it and an oriented edge $ab$ outside the list to $xa$ and $yb$. Require four distinct vertices and both new edges absent. Of $4v$ oriented edges at least $`4v-2\ell-O(1)\ge2v`$ are usable, since only a bounded number touch an endpoint or one of its neighbors. The prefix remains. In a graph missing $xy$ at most $16$ pairs consisting of a neighbor $a$ of $x$ and a neighbor $b$ of $y$ can undo the switch. Double counting gives conditional probability at most $`16/(2v)`$. Multiply along the list. An impossible prefix contributes zero.

For $`1\le s\le v/4`$ put $`t=\lfloor 12s/\log(v/s)\rfloor+1`$ and $`\ell=s+t`$. The event that some set of size $s$ spans at least $`\ell`$ edges is impossible for $`t\gt s`$. Otherwise $`\ell\le2s\le v/2`$ and its probability is at most

```math
\binom{v}{s}\binom{\binom{s}{2}}{\ell}(8/v)^\ell
\ \le\ (ev/s)^s(4es/v)^{s+t}
\ \le\ [e(4e)^2]^s(s/v)^t
\ \le\ 2^{-s}.
```

Here $e$ is the base of natural logarithms. For each fixed $s$ the penultimate expression tends to zero since $`t\ge1`$. A summable tail bound therefore gives simultaneous success with probability tending to one. On success, $`e_G(S)-s\le12s/\log(v/s)`$ for all these sets. Since $`\log(v/s)\ge2`$, we may use $`18s/\log(2v/s)`$ instead. The latter also bounds the excess for $`v/4\lt s\le v`$ by degree alone and increases with $s$. In particular

```math
D_G(b)\le\frac{18b}{\log(2v/b)}.
```

By [Bordenave's version of Friedman's theorem, Theorem 1](https://arxiv.org/pdf/1502.04482v4#page=2), with probability tending to one the second adjacency eigenvalue is at most $`2\sqrt{3}+0.1\lt4`$. The centered indicator vector of a set of size $s$ gives boundary at least $`(4-\lambda_2)s(1-s/v)`$ by the Laplacian quadratic form. Intersect these two high probability events and apply the upper bound to obtain (1).

## A deterministic girth test

The same upper bound on circuits gives a different obstruction on **any** graph here with girth $`g\ge5`$. Let $`h=\lfloor(g-1)/2\rfloor`$. Then

```math
D_G(b)\le \frac{2b\log b}{h-1}.
\qquad (2)
```

Here is the short argument using the [irregular Moore bound](https://web.math.princeton.edu/~nalon/PDFS/ahl1.pdf) method of [non-returning walk entropy](https://arxiv.org/abs/1011.1058). If the excess $D$ is positive choose a smallest attaining set, of size $s$. The induced graph has minimum degree at least two since deleting a vertex of degree at most one preserves or increases excess. Write $`m=s+D\le 2s`$ for its edge count. Choose a uniformly random directed edge, then extend the walk uniformly without immediate reversals to length $h$. Each directed edge along the way is uniform, since each possible next edge with tail of degree $d$ has $d-1$ possible predecessors each giving it probability $`1/(d-1)`$.

At each extension the probability of degree at least three is at least $`(2m-2s)/(2m)=D/m`$ by summing degrees at such vertices. Each such extension contributes at least one conditional bit. The walk has entropy at least $`\log(2m)+(h-1)D/m`$. Its ordered endpoints determine the path because $`2h\lt g`$. Thus its entropy is at most $`2\log s`$, which implies (2). For example girth $`\Omega(\log v)`$ alone guarantees polynomial circuit size through $`b=O(\log^2 v/\log\log v)`$. The simultaneous sparsity estimate in (1) gives a larger polynomial range without requiring large girth.

## Consequences and the remaining interval

Combine (1) with the [two lower bounds](lower.md), conditional here on sparse matching separation and the expander minor theorem. For the following statements fix positive expansion uniformly, allowing a sufficiently small common constant for the exhibited families. Constants in lower bounds for arbitrary hosts may depend on expansion.

* **Worst case.** One fixed family attains $`L=\Theta(\log v+b)`$ for every budget. The upper bound on all hosts uses $`D_G(b)\le b`$. Polynomial size on all hosts along a budget sequence is equivalent to $`b=O(\log v)`$.
* **Sparsest behavior through polynomially sublinear budgets.** For each fixed $`0\lt\delta\lt1`$ and $`1\le b\le v^{1-\delta}`$, every host has $`L=\Omega(\log v+b/\log v)`$ and the sequence from (1) has $`L=\Theta_\delta(\log v+b/\log v)`$. In the upper bound use $`\log(2v/b)\ge\delta\log v`$.
* **Polynomial threshold.** The sequence from (1) has polynomial size for $`b=O(\log^2 v)`$. A polynomial bound on even one expander sequence forces $`b=O(\log^2 v)`$ by the every-host lower bound. For $`b=\omega(\log^2 v)`$ all these hosts have superpolynomial cost. This distinguishes failure of a uniform polynomial bound on oscillating sequences from convergence to superpolynomial cost.

For $`b=v^{1-o(1)}`$, including a linear budget, the two estimates for the smallest possible exponent can still differ, with terms $`b/\log v`$ and $`b/\log(2v/b)`$. The positive answer about one hard family and the obstruction on sparse sets do not determine the minimum there. In particular the girth argument does not supply an upper bound sublinear in $v$ when $`b=v`$. All deductions here are hand arguments.
