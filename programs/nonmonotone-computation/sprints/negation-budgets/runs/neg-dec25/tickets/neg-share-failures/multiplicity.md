# What a direct conversion to a signed list would have to fix

This is a separate test of the **conversion**, independent of the [circuit lower bound](result.md). The circuit proof imposes no conversion rule. Here we ask specifically about applying a universal rule to a **single draw** of filtered flags and then averaging its signed expansion.

## Expectation versus success

With a logarithmic cap on every cone, the [per-flag expansion](cones.md) yields a polynomial absolute mass list on the comparison bits for the expected valid count $`\mathbb E Z`$. Indeed there are polynomially many flags, each expansion has polynomial absolute sum, and weights of the draws are nonnegative and sum to one. Support can depend on the number of draws. Always $`\mathbb E Z\ge\Pr[Z=1]`$. No upper bound by a constant follows from success alone. Mixing a correct selector of arbitrary cost with the full bare cover in proportions $`2/3,1/3`$ already gives pointwise success at least $`2/3`$ and cubic mean on boards with cubic many cycles. This example concerns just the relation between the two guarantees. Its exact branch need not have cheap cones.

If $`\mathbb E Z\in[p,C]`$ everywhere with fixed $`0\lt p\le C`$, scaling by $`2/(C+p)`$ gives uniform error $`(C-p)/(C+p)\lt 1`$. The removed upper premise is used here. Simply capping $Z$ after evaluation generally changes the cost of a signed expansion.

## A lower bound for aggregation using products of asserted flags

Let $a$ flags be simultaneously valid. Write $`z\in\{0,1\}^a`$ for their filtered values. Consider the multilinear expansion

```math
G(z)=\sum_{\varnothing\ne S\subseteq[a]}b_S\prod_{i\in S}z_i.
```

These are products of **uncomplemented** flags with arbitrary real signs on the coefficients. Each product retains a valid witness. The absence of a constant is essential, giving $`G(0)=0`$. Suppose a fixed rule works at a fixed error $`0\le\epsilon\lt 1`$ on **every law of the mask** with $`\Pr[Z=1]\ge2/3`$, where $`Z=\sum_i z_i`$. Thus $`|\mathbb E G-1|\le\epsilon`$. Then for all sufficiently large $a$,

```math
\#\{S:b_S\ne0\}\ge2^{\Omega_\epsilon(\sqrt a)},\qquad
\sum_S|b_S|\ge2^{\Omega_\epsilon(\sqrt a)}. \qquad (12)
```

This also applies to a randomized single-draw rule after taking its own mean, provided its randomness is independent of the law being tested. The mass bound applies to expected expanded mass by the triangle inequality. A lower bound on the support of the mean alone need not bound expected support.

Only two types of tests are necessary. A point mass at a singleton $`e_i`$ gives $`1-\epsilon\le G(e_i)\le1+\epsilon`$. Mixing that singleton with an arbitrary mask in proportions $`2/3,1/3`$ gives $`|G(z)|\le3(1+\epsilon)`$ everywhere. Write $`\alpha=1-\epsilon`$ and $`B=3(1+\epsilon)`$. In particular nothing requires $G$ to be close to one at multiple hits. At $`\epsilon\lt 1/5`$ the assumptions already contradict each other by also testing the zero mask with probability $`1/3`$. At $`1/3`$ they are feasible, for example by taking the OR of the flags.

Here is a direct proof in the style of [Buhrman and de Wolf, Theorem 8](https://arxiv.org/pdf/cs/9910010#page=15) for Boolean approximation and the [Huang–Viola bound on the Boolean-basis weight of OR, Claim 1.8](https://www.khoury.northeastern.edu/home/viola/papers/Huang-Viola-degree-weight.pdf#page=3). We only use the singleton gap from zero and a constant bound at all other inputs.

Take $`k=\lfloor a/2\rfloor`$, and any set $U$ of $k$ labels. Set other bits to zero, then let retained bits be independent Bernoulli with common parameter $x$. For an integer $`d\ge1`$, truncate the mean polynomial to degree $d$. Its tail on $`[0,1]`$ is bounded by $`M_U=\sum_{S\subseteq U,\ |S|\gt d}|b_S|`$. The truncated polynomial $f$ has

```math
f(0)=0,\qquad f'(0)=\sum_{i\in U}G(e_i)\ge\alpha k,\qquad
\max_{0\le x\le1}|f(x)|\le B+M_U .
```

For completeness, interpolate at $`x_i=i^2/d^2`$ for $`0\le i\le d`$. For $`i\ge1`$ the derivative at zero of its Lagrange basis polynomial has magnitude

```math
\frac{d^2}{i^2}\prod_{1\le j\le d,\ j\ne i}\frac{j^2}{|j^2-i^2|}
=\frac{d^2}{i^2}\frac{2(d!)^2}{(d-i)!(d+i)!}
\le\frac{2d^2}{i^2}.
```

Factor $`|j-i|(j+i)`$ to obtain the equality. The node at zero contributes nothing and $`\sum_{i=1}^d i^{-2}\le2`$ by telescoping after the first term. Thus $`\alpha k\le4d^2(B+M_U)`$. Set $`d=\lfloor\sqrt{\alpha k/(4(B+1))}\rfloor`$, positive for sufficiently large $a$. Then $`M_U\ge1`$ for every $U$. In particular **at least one** nonzero term of degree above $d$ survives on every $U$. Choose $U$ uniformly. Each such term survives with probability at most $`2^{-(d+1)}`$ by sampling without replacement. Average the mass and separately the number to obtain (12).

## Scope of this obstruction

On a board with three equal parts oriented cyclically, every choice of one vertex in each part gives a valid flag. Use $`a=\lfloor n/3\rfloor^3`$ such labels and put any spare vertices at the bottom. All the masks in the two tests above can occur on this board. Even if pointwise success is required globally, one can patch the flags on this one board by an equality test and use an exact selector elsewhere, with polynomial total size. This observation has no cone guarantee. It illustrates the mask information available to a rule relying on success alone.

The prices in (12) are **before** substitution into comparisons, for one common multilinear aggregation of the masks. If complemented flags are treated as free factors, a priority list can implement the OR by one term per flag. Expanding those complements restores the price in (12). Taking further independent draws, exploiting restrictions on feasible unsuccessful outputs, inspecting circuit structure or canceling products after substitution are different operations. The argument gives no lower bound on every possible conversion using those operations. In particular, it neither assumes nor reproves an approximate static identity lower bound. The separate [nested-board argument](result.md#counting-successes-on-nested-inputs) already rules out the proposed logarithmic cones in the original model.
