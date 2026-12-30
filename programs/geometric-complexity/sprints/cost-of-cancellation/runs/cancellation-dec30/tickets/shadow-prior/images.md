# Which dimension bound survives a change of lift?

**Priority finding.** The [archived polygon argument](polygon.md) already has the constant and the coupling of two dimensions. For arbitrary output dimension the coupling follows by applying [Petkov's Lemma 2.1](https://hexagonmath.org/pdf/2612.02365v1#page=4) twice, then using the rank of the slack matrix. Combining this with [Dewez, Gillis and Glineur, Lemma 3.1](https://orbi.umons.ac.be/bitstream/20.500.12907/42335/1/53_A_geometric_lower_bound_on_the_extension_complexity_of_polytopes_based_on_the_f-vector.pdf#page=7) gives the small-output exponent even for the total nonempty face count. I did not locate that general conclusion as a stated theorem. The following is a deduction from the sources, with a distinction between replacing the extension and retaining it.

Compare [the assigned estimate, (1)–(4)](../negative-winners/polarity.md) at `4cb5ab3928c775cc0931806366a393e3fc04393d` and the later [sum over ties, (16)](../negative-winners/ties.md) at `6879ef46cbdd8272a5f5318c6a24e85335d4124b`. This is a literature comparison. It supplies no independent review of either file.

## The budget

Let $P$ be a nonempty bounded affine image of a real polyhedron described by $a$ inequalities, with equations free. Write $`k=\dim P\le D`$ in its own affine hull. If $`k=0`$ there is just one nonempty face, and a segment has three. Assume $`k\ge2`$ below. Redundant rows, lineality, unbounded fibers and degeneracy are allowed.

**No additional inequality is needed.** [Fiorini, Kaibel, Pashkovich and Theis, v2, p. 2](https://arxiv.org/pdf/1111.0444v2#page=2) first remove lineality by a complementary slice. Every recession direction maps to zero. If the resulting pointed polyhedron is unbounded, take a functional positive on its nonzero recession directions and set it **equal** to a level above every vertex. Each vertex can move along a recession ray to that level with its image unchanged. The slice is bounded and its image contains the convex hull of the vertex images, hence all of $P$. This works once for the entire output before any further projection. The slice can change the dimension. The extra cap row in the assigned proof is optional.

For exact cost in inequalities use [their Theorem 2.6 and the preceding qualification](https://arxiv.org/pdf/1111.0444v2#page=7) ([journal](https://doi.org/10.1016/j.disc.2012.09.015)). This formulation of Yannakakis's theorem counts inequalities alone. The older variables-plus-constraints comparison would lose the constant.

## From the same factorization

Translate to an interior origin. Write $`S_{ij}=1-u_i^\top v_j`$ with $`u_i`$ the vertices of $`P^\circ`$ and $`v_j`$ the vertices of $P$. Its rank is $`k+1`$ since both lists affinely span. Its transpose is the polar slack matrix. As in the [polygon test](polygon.md#arbitrary-polygon-shadows), both weighted normalizations and both orthant identities hold in every dimension.

Fix one minimum real nonnegative factorization $`S=WH`$ of inner dimension $`s\le a`$. There are no zero summands. Apply Petkov's lemma to this factorization and to $`H^\top W^\top`$. The resulting bounded extensions of $P$ and $`P^\circ`$ have at most $s$ facets each, with

```math
d=\mathrm{rank}(H)-1,\qquad e=\mathrm{rank}(W)-1,\qquad
d+e\le s+k-1. \qquad (1)
```

The inequality is Sylvester's for **these very factors**. Equality holds exactly when $`\ker W\subseteq\mathrm{im}\,H`$, by rank-nullity on $`\mathrm{im}\,H`$. [Ranks.lean](Ranks.lean) checks this comparison. For a test of the equality condition, start with the square's slack matrix $`S=I_4S`$ of rank three. Split the first summand into two halves by duplicating a column of the identity and using two copies of half the corresponding row of $S$. The ranks stay four and three, all summands are nonzero and $`s=5`$. The dimensions sum to five, below six. This example concerns nonminimum factorizations. The inequality suffices even if the original extension has been replaced.

## Retaining one specific bounded extension

There is a second way to read the older proofs that recovers the actual multiplier polytope. Use [Fiorini et al., §2.2, pp. 4–5](https://arxiv.org/pdf/1111.0444v2#page=5) on a redundant description of the polar. Compare [Gouveia, Parrilo and Thomas, v2, Theorem 2.4, pp. 4–5 and Proposition 2.8(2)](https://arxiv.org/pdf/1111.3164v2#page=4) ([journal](https://doi.org/10.1287/moor.1120.0575)). Their forward proof takes dual certificates from a given proper conic lift. The converse imposes slack equations indexed by extreme points. The polarity proposition alone specifies the dual cone. It gives no formula for the sum of two affine dimensions.

In this paragraph $s$ and $d$ are the actual facet count and dimension of a fixed bounded extension. In affine coordinates write $`Z=\{x:Ax\le\mathbf1\}`$ with interior origin and $`P=TZ`$, translating the output accordingly. Here $A$ has $s$ rows and $T$ is onto the output span. Let $`x_j`$ run over **every vertex of the lift**, allowing repeated and interior images. Use $`(Tx_j)^\top w\le1`$ to describe $`P^\circ`$. The $s$ vectors of original row slacks, evaluated across this list, generate every polar slack vector by polarity of $Z$. The coefficient formulation of §2.2 is

```math
\lambda\ge0,\qquad
\lambda^\top(\mathbf1-Ax_j)=1-w^\top Tx_j\quad\text{for every }j.
```

As the $`x_j`$ affinely span, comparing coefficients gives exactly $`\mathbf1^\top\lambda=1`$ and $`A^\top\lambda=T^\top w`$. The equations have rank $`d+1`$ because the rows of $A$ affinely span. The origin is interior to their convex hull, so positive coefficients for zero make every inequality strict at $`w=0`$. Thus the dimension is exactly $`s+k-d-1`$. The simplex bounds $`\lambda`$ and injectivity of $`T^\top`$ bounds $w$. Selecting just one lift per image vertex can lose the affine span, for instance the midpoints of the four vertical edges of a cube projected onto its base. This identifies the extra choice needed for equality in the fixed-extension construction.

## Which faces to count

Return to either pair above and put $`r=k-1`$. For $`0\le i\le r`$ put $`j=r-i`$. Use [Dewez et al., Lemma 3.1 and its proof, pp. 7–8](https://orbi.umons.ac.be/bitstream/20.500.12907/42335/1/53_A_geometric_lower_bound_on_the_extension_complexity_of_polytopes_based_on_the_f-vector.pdf#page=8) ([journal](https://doi.org/10.1016/j.dam.2020.09.028)) on each projection. Their proof uses an $i$-face of the lift inside the preimage meeting a fiber over the relative interior of the target face. This suffices for an injection. No assumption that each such face maps onto the entire target face is needed. By polarity $`f_i(P)=f_j(P^\circ)`$. Apply [McMullen's upper bound theorem](https://doi.org/10.1112/S0025579300002850) on each side. Only the dual cyclic comparators need be simple. Vertex incidence gives

```math
f_i(P)\le\min\left\{V(s,d)\frac{\binom di}{i+1},\space
             V(s,e)\frac{\binom ej}{j+1}\right\}. \qquad (2)
```

In particular the polar side must count faces of dimension $`k-1`$ for a vertex bound. Counting only its vertices would bound $`f_{k-1}(P)`$ instead. For instance a cube has $`2^k`$ vertices but its polar has only $`2k`$.

Write $N$ for the number of nonempty faces including $P$. Take geometric means in (2). Cauchy–Schwarz and Vandermonde give the following version of the [sum over ties](../negative-winners/ties.md), also when (1) is strict. Indeed $`\sum_{i=0}^r 1/((i+1)(k-i))\le1`$ since each denominator is at least $k$.

```math
(N-1)^2\le V(s,d)V(s,e)\binom{d+e}{r}
\le V(s,d)V(s,e)\binom{a+r}{r}. \qquad (3)
```

For a uniform refinement of the polynomial factor, each binomial $`\binom pq`$ of [the dual cyclic formula, Burton v2, Theorem 2.3](https://arxiv.org/pdf/1004.2605v2#page=9), after complementing the lower index, has $`p\le s-h/2`$, $`q\le h/2`$ and $`p\ge(s-1)/2`$ in dimension $h$. The ratio to $`(3/2)^p 2^q`$ is a binomial point probability with parameter $`1/3`$. Its maximum is $`O(p^{-1/2})`$ by Stirling at the mode $`\lfloor(p+1)/3\rfloor`$. Hence

```math
V(s,h)\le C s^{-1/2}(3/2)^s(4/3)^{h/2}.
```

Use (1) and (3), then increase $s$ to $a$ in $`s^{-1/2}2^{\gamma s}`$, which is increasing for positive integers. With binary logs this yields

```math
\begin{aligned}
N-1 &\le C a^{-1/2}2^{\gamma a}(4/3)^{r/4}\sqrt{\binom{a+r}{r}},\\[0pt]
\log N &\le \gamma a-\tfrac12\log a+\tfrac r2\log(1+a/r)+O(k),
\qquad \gamma=\tfrac14\log(27/4).
\end{aligned}
```

Thus for $`k\le D=o(a)`$ the leading exponent is at most $`\gamma`$. For polygons the sharper [earlier bound](polygon.md) avoids the binomial loss altogether. For an additional affine projection, every supported face upstairs on a pulled-back price is the full inverse image within the polytope of the exposed face downstairs. Consequently ties do not require a choice of one maximizing point. All these bounds hold separately for every redesign of the original lift.
