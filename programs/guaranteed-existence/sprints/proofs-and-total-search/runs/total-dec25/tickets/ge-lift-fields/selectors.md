# Odd imbalance on a subcubic graph

Use odd primes $`p\ge17`$. Start with $`K_{p-1,2p-1}`$, with $`E=(p-1)(2p-1)`$ edges and $u=3p-2$ vertices. Split a vertex of degree $D$ in any public incidence order into a path

```math
A_1,B_1,A_2,B_2,\ldots,B_{D-1},A_D .
```

The $A$ vertices have the old color. Attach old incident edge $i$ to $`A_i`$ and keep every old edge between its two new endpoints. Write $`G_p`$ for this connected simple bipartite graph. Its degrees are two or three. Each split adds $D-1$ vertices on each side relative to the original counts. Thus its two side sizes are $`2E-(2p-1)`$ and $`2E-(p-1)`$, with the same right excess $p$. This path operation is also used for splitting vertices in [the local matching draft, §3.2](https://github.com/amcnamara/research-complexity/blob/85d512c6e3b3d84fba48c1e200c0ba73aa1ce186/preprints/CubicMatching.pdf).

**Logical labels.** Give every edge a selection bit and every incidence a prefix bit, with arbitrary public orders in the new graph. At a site with bits $`x_1,\ldots,x_d`$ use the two clauses for $`s_1=x_1`$. At each later position use the three clauses for $`s_i=s_{i-1}\lor x_i`$ and the exclusion $`\neg s_{i-1}\lor\neg x_i`$. Require $`s_d=1`$. These are [Braulov, Filmus and Smal, v1, §2.5](https://arxiv.org/pdf/2612.37676v1) on the split graph. Output the site and clause index of **any** violation. The graph has unequal sides, so this is total. There are

```math
V=4E-u,\quad M=5E-2u,\quad N=3M\lt30p^2,\quad
|\mathcal C|=8M-V=36E-15u \qquad (1)
```

vertices, edges, logical bits and clause labels respectively. The last count uses $4d-1$ clauses per site. Each logical bit occurs only constantly often. No assignments or labels are discarded in the following logical degree test.

## A design over the varying field

For every prime above there is a linear functional $P$ on functions of these $N$ bits over $`\mathbb F_p`$ with $P(1)=1$ that kills **every literal refinement of a violation fixing fewer than $p$ bits**. Thus an exact sum of such refinement indicators equal to one requires width at least $p$. This statement uses coefficients in the indicated field without sign or magnitude constraints.

Use the matching moments in [Braulov, Filmus and Smal, v1, Lemma 5.3](https://arxiv.org/pdf/2612.37676v1#page=15) on the original complete graph. For clarity the whole substitution follows. Use indeterminates $`X_e`$ there. Reduce powers by Booleanity. Send a squarefree monomial to zero for a nonmatching and to $`c_j`$ for a matching of size $j$ below $p$, where

```math
c_0=1,\qquad (-1-j)c_{j+1}=c_j\quad(0\le j\le p-2).
```

Call this operation $Q$ through degree $p-1$. None of the divisors vanish. At any old star, $Q$ kills $`(1-\sum X_e)q`$ for $`\deg q\le p-2`$. For a monomial of $q$ that is a nonmatching every term is zero. For a matching covering the center, just the covering edge survives in the sum and gives the original moment. An uncovered center has $`-1-j`$ possible extensions in the field since both old sizes are minus one modulo $p$.

Consequently, if a polynomial $g$ on one old star vanishes on every exactly-one word, $Q(gq)=0$ whenever $`\deg g+\deg q\lt p`$. Multilinearize $g$. Each term of degree at least two contains a collision. Its affine part is a multiple of $`1-\sum X_e`$ by evaluation on singleton assignments. A constant that vanishes is zero. Multiplication by $q$ preserves the collision property, and the affine case uses the preceding identity.

At a split star set $`S_i=\sum_{j\le i} X_j`$. Substitute $`X_i`$ on its external edge, $`1-S_i`$ on $`A_iB_i`$, and $`S_i`$ on $`B_iA_{i+1}`$. Use the sums of incident substituted edges up to each position for the new prefixes. These are affine forms. The two ends agree on each external edge. On every exactly-one assignment at the old star all its split sites are covered exactly once, and their new prefix checks all pass. Indeed the internal edges pair towards the left up to the selected position and towards the right after it. The incident selected counts at the successive $A$ sites are $`S_{i-1}+X_i+1-S_i`$ for $`i\lt D`$ with $`S_0=0`$, and $`S_{D-1}+X_D`$ at the last site.

For a squarefree monomial of fewer than $p$ target bits define $P$ by expanding these affine substitutions and applying $Q$. Extend on higher squarefree monomials arbitrarily, for instance by zero. This gives a functional on the full Boolean function space by the multilinear basis. A literal refinement uses each fixed bit only once. Its substitution therefore factors as the substituted falsifier $g$ at one split site times the remaining literal product $q$. All bits in $g$ depend on just that old star and $g$ vanishes on every exactly-one word there. The total degree budget is at most the width. The conclusion follows from $Q(gq)=0$. No claim of a Boolean projection for arbitrary values of $X$ is needed.

## The uncompressed fixed-alphabet obstruction

On $`G_p`$ itself, lifting each of the $N$ logical variables independently by a constant-size Index table cannot give linear PPAD communication. In fact **ordinary deterministic communication is $`O(p\log p)`$** on input length $`\Theta(p^2)`$, for every order. This also bounds PPAD by running the protocol at each implicit vertex and choosing a path to the answer. The next argument uses only logical bit queries, each costing a constant number of bits.

At an old star write $`a_i,b_i`$ for the actual bits on $`A_iB_i,B_iA_{i+1}`$ respectively, and set formal boundaries $`b_0=0,b_D=1`$. At any site where the selected count differs from one, reading all incident edges and its own prefixes costs at most six queries and exposes a true clause failure.

* Find a transition $`b_{j-1}=0,b_j=1`$ by bisection, always retaining endpoints of opposite value. There is no monotonicity assumption. If $`j\lt D`$ and $`a_j=1`$, site $`B_j`$ is wrong. Otherwise $`A_j`$ has no active internal edges. Its external bit must be selected or the site is wrong.
* Two selected external edges at $`i\lt j`$ in the same old star force a local fault. If $`b_i=0`$, inspect $`a_i`$ to find a conflict at $`A_i`$ or a vacancy at $`B_i`$. If $`b_{j-1}=1`$, site $`A_j`$ has a conflict. Otherwise $`b_i=1,b_{j-1}=0`$. A second bisection gives $`b_{\ell-1}=1,b_\ell=0`$. Depending on $`a_\ell`$ there is a conflict at $`A_\ell`$ or a vacancy at $`B_\ell`$.

Apply the first test at any $p$ original right vertices. Unless an answer was already found, they name $p$ incident left vertices with repetition among only $p-1$ possibilities. Apply the second test at a repeated vertex. Each test costs $`O(\log p)`$ queries. The proof allows arbitrary faults anywhere including prefix faults. It bounds the direct lift of this entire path-split family. It gives no upper bound for all bounded-degree bipartite graphs.

This motivates sharing bits across logical coordinates. The compressed construction uses a different base input map and will charge every bit of that map's independent domain.
