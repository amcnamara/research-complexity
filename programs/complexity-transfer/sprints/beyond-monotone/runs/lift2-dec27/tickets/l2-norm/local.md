# A first-moment bound for arbitrary mixtures of local equations

Use [the same law and cost model](rounding.md). This application of [the demand estimate](demands.md) permits exponentially large supports, exponentially small nonzero coefficients and arbitrary sharing. It includes the [rare conjunction example](tails.md).

Allow a set $Z$ of $K$ arbitrary frequency vectors across the circuit, including zero. In this note a local equation has a normal supported on one vertex star, with any nonzero subset of that star allowed. A space $W$ is local here if it is **generated** by such normals, possibly on many different stars. No disjointness or common vertex order is required. Let $`U_{a+W}`$ denote the uniform probability on a coset.

**Theorem.** Suppose that on each wire $i$ the absolute coefficients are bounded pointwise by a nonnegative mixture

```math
|\widehat f_i|\ \le\ \sum_\ell b_{i\ell}U_{a_{i\ell}+W_{i\ell}},
\qquad \sum_\ell b_{i\ell}\le B,\qquad a_{i\ell}\in Z,
\qquad W_{i\ell}\text{ local}.
\qquad (11)
```

There is no bound on the number of terms. We take $`B\ge1`$. Constants $`c,C\gt0`$ depending only on degree and expansion give

```math
p\le C e^{-cv}\big(K^4+(P+2s+2)(B+1)^3\big). \qquad (12)
```

For example, any signed sum of the indicators of systems of local equations with sum of absolute multipliers bounded by $B$ qualifies with $`K=1`$. The terms may also be multiplied by characters from $Z$. Indeed a nonempty affine solution set is a translate of the annihilator of the space spanned by its equations. Its indicator has absolute coefficients uniform on that space, by character orthogonality. Empty sets contribute nothing. Equation (11) requires only domination of magnitudes and permits arbitrary cancellations.

If the absolute coefficients **are** such a mixture, its mass is their first moment. Then take $`B=A`$ in (12). The same polynomial conclusion holds when the domination cost and $K$ are polynomially bounded in $`P+s+A+1`$. This additional hypothesis concerns the actual functions on rows. It does not assume a prescribed form for the circuit off those rows.

## Why high rank helps

Fix a local space $W$ of dimension $k$. Take a basis of $k$ local normals from the generating set. At least $`k/\Delta`$ different vertices occur, since one star spans at most $`\Delta`$ dimensions. Greedily keep at least $`k/(\Delta B_{2R})`$ of these vertices at distances greater than $`2R`$ from each other, retaining one basis normal per vertex. Here $`R,B_j`$ are from the [star law](../l2-mass/stars.md) at `84b18df185282c0c292a9ef0d58d37215e8b0882`.

Each retained vertex has probability at least

```math
\eta=\frac{2^{-B_R}}{2^\Delta-1}
```

to be selected and have incident active mask exactly its basis normal. These events are independent, using disjoint mark balls and independent mask choices. Each success puts that basis normal in $`K_D`$ as a singleton cut. Write $`j=\dim(W\cap K_D)`$. It is at least the number of successes. Every occupied cut coset has exactly $`2^j`$ elements of $`a+W`$. Hence

```math
J_D(U_{a+W})=2^{-j/2},\qquad
\mathbb E_D J_D(U_{a+W})\le
\exp(-\lambda k),
\quad
\lambda=\frac{\eta(1-2^{-1/2})}{\Delta B_{2R}}.
\qquad (13)
```

This estimate uses no union bound on terms. It applies to every affine shift. For coordinate conjunctions the basis consists of the tested edge bits. Even if the fixed edges are a matching, a selected endpoint can retain just that one edge.

## The low ranks and the price of physical gates

Use $`\gamma=\tau\beta/6`$ of the rounding proof. Choose a fixed $`\kappa\gt0`$ so small that $`4\Delta\kappa\lt1/2`$ and $`4\Delta\kappa\log(e/(8\kappa))\lt\gamma/2`$. In the frequency cube let $L$ be the union of the Hamming balls of radius $`\Delta\kappa v`$ centered at $Z$. For large $v$ it includes all star frequencies. Each local space of rank at most $`\kappa v`$ has its stated translate in $L$ because the union of the basis supports has size at most $`\Delta\kappa v`$.

Retain the **actual** coefficients in $L$ on each wire, writing $`g_i`$ for the retained array and $`h_i`$ for the rest. Only higher ranks are needed on the right of (11) outside $L$. Monotonicity of $`J_D`$ in absolute values, its triangle inequality and (13) give

```math
\mathbb E_D J_D(h_i)\le B e^{-\lambda\kappa v}.
```

Every sum of four frequencies in $L$ is within distance $`4\Delta\kappa v`$ of a sum of four centers. The number of such frequencies is at most

```math
K^4\sum_{j\le 4\Delta\kappa v}\binom mj
\le K^4\exp\left(4\Delta\kappa v\log\frac{e}{8\kappa}\right).
```

For the ball bound, with $`t=4\Delta\kappa v\le m`$, multiply each term by $`(t/m)^{j-t}\ge1`$ and use $`(1+t/m)^m\le e^t`$, then $`m\le\Delta v/2`$. A fixed frequency has probability at most $`e^{-\gamma v}`$ to be an active cut with both shores of size at least $`v/6`$. Thus the exceptional probability in (10) is at most $`K^4e^{-\gamma v/2}`$. Apply (10) with norm budget $`B+1\ge M`$ and the preceding expected tail estimate. This proves (12), for example with $`C=128`$ and $`c=\min(\gamma/2,\lambda\kappa)`$ for sufficiently large graphs.

## What this covers

The result applies to an AND of any set of literal tests on edge addresses and to an AND of arbitrary local parity requirements, including every intermediate conjunction. Each nonempty such wire uses one term of mass one. For the circuit in [the example](tails.md), include also the parity vectors of the running full-star sums and the intermediate products of two parity indicators. These have at most four frequencies per gate and can be included in $Z$ as individual centers. The initial ORs on a single star cost a bounded amount in (11), and the output on rows is constant. Thus (12) handles the **entire circuit** at polynomial cost, while (5) fails its tail premise and the center condition fails on the all-zero conjunction.

A single arbitrary dense parity may also be used as a center at unit spectral cost. A conjunction of many unrelated dense parities need not have a locally generated space. Establishing (12) solely from the budget $A$ for unrestricted wires would require another argument.
