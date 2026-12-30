# Charging the part invisible to the assignments

**Signed · author deduction.** Here is a way to apply [the scalar bound (35)](scalar.md) after allowing an arbitrary set of gates, such as **all** gates admitting nonzero calibrations, to contribute at no cost. A constant bound on the angle cosines at each binary merge of the remaining groups suffices for a polynomial improvement over counting. The groups can be chosen after seeing the responses.

## Remove the actual contributions

Fix one reference and actual table as in [(8)](advantage.md) and [(35)](scalar.md). Write $`N=de`$. Choose any set $`A\subseteq J`$ of participating labels to exempt. Measure the dimension $u$ of the span in $`\mathbb R^{d\times e}`$ of the matrices

```math
             \sum_{g\in A}(\Pi v_g)(w) u_g^\top
```

as the bank pair $w$ varies. This permits cancellations within the exempted sum. For the remaining labels $`B=J\setminus A`$, the scalar space $`E_B`$ contains an $`(N-u)`$-dimensional subspace $`W'`$ of the sign space $W$. Indeed test the centered identity $`\Pi M=Z/4`$ against an orthonormal basis of the orthogonal complement of the exempted span. Only the remaining scalar functions occur on the gate side. On the target side the same coefficient matrices give orthonormal functions after multiplying by four.

In the [folded product](folds.md), one can take every assignable gate, or even the entire first bank among the participating gates. Then $`u\le e`$ by the common output direction. Thus at least $`(d-1)e`$ orthogonal scalar directions must be carried elsewhere. This step uses the dimension of the **exempted aggregate**. The earlier upper bound on the optimized reading uses no such argument.

## Local angle losses and exceptions

Assume $`u\lt N`$ so $B$ is nonempty, and require the $K$-line condition only on $B$. Use $H$ of [(35)](scalar.md). Take any rooted binary tree with these $`|B|`$ labels as leaves. At every node $v$, put $`E_v`$ equal to the scalar space on the labels below it. At an internal node let $`P_0,P_1`$ be the orthogonal projectors for the two child spaces. Choose $`0\le c_v\lt1`$. Let $`b_v`$ count with multiplicity the eigenvalues of $`P_0+P_1`$ **on** $`E_v`$ below $`1-c_v`$. The operator is positive definite there.

Equivalently, $`b_v`$ counts principal cosines strictly between $`c_v`$ and one. To see this, if $x$ is a unit vector in the first child with $`P_0P_1x=a^2 x`$ for $`0\lt a\lt1`$, then $`x-P_1x/a`$ is a nonzero eigenvector for $`1-a`$. Conversely an eigenvector $y$ for $`1-a`$ has $`P_0 y\ne0`$ and $`P_1 P_0 y=-a P_1 y`$, $`P_0 P_1 y=-a P_0 y`$. Thus $`P_0y`$ is in the indicated cosine space and the two constructions are inverse up to a factor. Exact intersections give eigenvalue two and incur no exception.

Let $`L_v`$ be the product of $`(1-c_z)^{-1}`$ over the **strict** ancestors of $v$, with $`L_{\rm root}=1`$. Then

```math
        \boxed{\displaystyle
            N-u\le H\sum_{v\ {\rm leaf}}L_v
                       +\sum_{v\ {\rm internal}} L_v b_v .}                 \qquad (45)
```

Indeed $`T_v=\mathop{\mathrm{tr}}(P_{W'}P_{E_v})`$ is at most $H$ at a leaf. At each internal node spectral decomposition gives

```math
         T_v\le \frac{T_0+T_1}{1-c_v}+b_v .
```

On the good eigenspaces scale the sum of child projectors by $`(1-c_v)^{-1}`$. On the remaining subspace add its projector at trace cost at most $`b_v`$. Iterate from $`T_{\rm root}=N-u`$. This proves (45), with one leaf per physical label, including when two subtrees have identical spaces.

## Consequences

In a tree of height at most $`\lceil\log_2 |B|\rceil`$, set $`c_v=1-2^{-\alpha}`$ with $`0\le\alpha\lt1`$. Then

```math
                N-u\le(2|B|)^\alpha
                         \left(H|B|+\sum_v b_v\right).                     \qquad (46)
```

For balanced sizes and polynomial $K$, suppose $`N-u=\Omega(n^4)`$ and the sum of exceptions is $`O(|B|\log^2 n)`$. This gives

```math
                G\ge |B|=\Omega\left(
                       (n^4/\log^2 n)^{1/(1+\alpha)}\right).
```

For every fixed $`\alpha\lt1`$ there is a polynomial gain over counting. For example the local threshold $`1-2^{-1/3}`$ gives $`\Omega(n^3/\log^{3/2}n)`$. Conversely at counting cost, **every** such balanced merge tree and every fixed $`\alpha\lt1`$ require $`\sum_v b_v=\Omega(n^{4-2\alpha}/\log^\alpha n)`$ under the same retained-dimension assumption. This counts directions at merges with their multiplicity in the tree. They need not be distinct across nodes.

The choice $`A=\varnothing`$ is always available and has $`u=0`$. Exempting assigned labels isolates a different question when they supply little of the centered observation. A maximum count alone gives neither a small value of $u$ for those labels nor a tree with few angle exceptions on the others. The scalar function spaces can be dense, and all comparisons are made anew after a change of graph.
