# Computing the matrices used by the path corrections

[The all-placement construction](allpaths.md) permits nonuniform path matrices for the discrepancy. Even the constants in these matrices can be found in polynomial time in $Q$ at the stated scale. The following count supplies them without enumerating $`Q^k`$ subsets.

Fix one term of (11), including the caps and positions in (10). An endpoint or unused table sees at most a singleton. Its position must be zero for the term to survive. On a path, every internal vertex sees $Q$ possible equal-label tuples. Order them by their order within its original table, indexing from zero. For a set $S$ of $w$ enabled labels, the binary entry of its selected vector at enabled position $p$, starting from zero, is

```math
 c(p)=\sum_{\ell=u}^{j-1}\binom{\ell}{u}\binom{p}{\ell},
 \qquad
 b_w=\sum_{p=0}^{w-1}c(p).
 \qquad (16)
```

Here $`j,u`$ are the fixed local cap and position and $`b_w`$ is the unary factor. Edges off the path can contribute further powers of this same bit. They do not change its value on Boolean settings, since there is already a unary factor. Let $`Y_i(S)`$ denote the selected bit at label $i$, zero for $`i\notin S`$. Expanding edge agreement gives at this vertex a transfer matrix indexed by incoming and outgoing labels $`i,l`$, namely

```math
 T_{il}=\sum_{w=1}^k
     \lambda_w b_w \sum_{|S|=w}Y_i(S)Y_l(S),
 \qquad
 \lambda_w=\sum_{e=w}^k \binom{Q-w}{e-w}.
 \qquad (17)
```

The weight $`\lambda_w`$ counts how often the point $S$ occurs in the subset expansion of the positive sparse filter. A blank contributes zero. All sums are binary. For $`i\lt l`$ the inner sum is

```math
 \sum_{0\le p\lt z\lt w} c(p)c(z)
      \binom{i}{p}\binom{l-i-1}{z-p-1}\binom{Q-1-l}{w-1-z}.
 \qquad (18)
```

Indeed, choose earlier labels, labels between the two and later labels. For $`i=l`$ use $`\sum_{p=0}^{w-1}c(p)\binom{i}{p}\binom{Q-1-i}{w-1-p}`$ and for $`i\gt l`$ exchange the two indices. Undo the local ordering when matching matrices on a common edge. Multiplication in path order sums exactly over the internal edge labels and gives the required path matrix.

One can tabulate binary binomial coefficients by Pascal addition through order $`\max(Q,ad)`$ in $`O((Q+ad)^2)`$ operations. For one term of (11), (16)–(18) and dense matrix products cost at most

```math
 O\!\left(d\left(k a d+k^3Q^2+Q^3\right)\right)
```

operations per layout, using each $`c(p)`$ for all weights that need it. Use a fixed tuple order such as lexicographic order. Even scanning a whole table to identify its retained coordinates is polynomial in $Q$. There are $`2^{O_a(d\log d)}`$ choices of layouts and terms together. Generating the matrices and then the constants in the band expressions is therefore polynomial in $Q$. This is an additional construction cost, separate from the binary gates counted for evaluation in [the main calculation](allpaths.md#accounting).
