# Exposed edge samples on nearly balanced graphs

A comparison used below needs a score estimate **after the sampled positions are revealed**. Exchangeability by itself gives an equality of unconditional means, which does not justify taking positive parts per draw.

Use the [source and data placement](support.md) with the [partitions and comparison yes](tags.md#many-mutually-exclusive-no-markers) at `dc0dd2b6f272485182054974ce1132bb8d59c48a`. Fix any middle weight $`r`$ on the $`V`$ data vertices. Let $`\mathcal A`$ be the distribution there from $`Y_*`$ and $`\mathcal B`$ from any one of the $`2m`$ named tag no graphs. Each includes the uniform order conditioned safe at the largest prefix and the fresh uniform data permutation. Put $`p=r/Q`$ and $`\psi(x)=(x-p)/\sqrt{p(1-p)}`$.

Let $`I=(I_1,\ldots,I_L)`$ be any number of independent uniform data edges sampled with replacement. Let $`g`$ be **any** fixed function of $`L`$ bits with values in $`[0,1]`$, independent of their position identities. Define

```math
P_{\mathcal A}(I)=\mathbb E_{X\sim\mathcal A} g(X_{I_1},\ldots,X_{I_L})
```

and likewise for $`\mathcal B`$. Uniformly in the number of slots, response, weight and tag,

```math
\mathbb E_I\big(P_{\mathcal A}(I)-P_{\mathcal B}(I)\big)^2
       =O(V^{-9/2}). \qquad (7)
```

Thus their expected absolute difference is $`O(V^{-9/4})`$. Slots may be ignored, repeated by wiring or consulted adaptively inside $`g`$. Their identities must be used only to obtain the bits. In the neutral exterior version condition on the exterior choices, the mask of slots hitting data and all other sampled positions. The remaining positions are still independent uniform data edges. At fixed data and ambient counts the pinned bits enter only as constants. The assertion in that version averages over the position list, with all other fixed choices as stated.

## Orthogonality and overlap

For fixed data words $`X,Y`$ of weight $`r`$ let

```math
\rho(X,Y)=Q^{-1}\sum_e\psi(X_e)\psi(Y_e)
   =\frac{Q|X\cap Y|-r^2}{r(Q-r)} .
```

For $`d\ge0`$ put

```math
D_d=\mathbb E_{\mathcal A,\mathcal A}\rho^d
        -2\mathbb E_{\mathcal A,\mathcal B}\rho^d
        +\mathbb E_{\mathcal B,\mathcal B}\rho^d,
```

where even the same-law pairs are independent. Under product bias $`p`$, expand $`g`$ in the orthonormal basis of products of $`\psi`$ over subsets $`S`$ of slots. For fixed $`X,Y`$, on averaging over $`I`$ a pair of different basis terms vanishes by the mean-zero slot in the symmetric difference. Equal subsets contribute $`\rho^{|S|}`$ by independence, even with possible index collisions. Hence

```math
\mathbb E_I(P_{\mathcal A}-P_{\mathcal B})^2
    =\sum_{S\subseteq[L]}\widehat g(S)^2D_{|S|},\qquad
\sum_S\widehat g(S)^2\le1 . \qquad (8)
```

This is the product-basis calculation underlying [O'Donnell, Proposition 8.28](https://arxiv.org/pdf/2105.10386#page=214). The direct derivation allows negative $`\rho`$ here. It suffices to bound every $`D_d`$ separately.

## Large degrees

For any fixed words, keep one fixed and permute the vertices of the other uniformly. The overlap has mean zero by transitivity of edges. A transposition changes at most $`2V`$ edge indicators, hence changes $`\rho`$ by $`O(1/V)`$ uniformly in $`r`$. In the exposure martingale for the images of successive vertices, the completions after two different next images correspond by swapping these images. Thus each difference has absolute value $`O(1/V)`$. The bounded-difference martingale inequality gives

```math
\Pr(|\rho|\ge x)\le 2\exp(-c V x^2),\qquad
\mathbb E|\rho|^9=O(V^{-9/2})
```

by integrating against $`9x^8`$. As $`|\rho|\le1`$ by Cauchy–Schwarz, this handles all $`d\ge9`$. The random relabelling may be taken last and independent, so neither the rest of the graph law nor conditioning on safety changes this argument.

## Degrees up through eight

For an ordered $`d`$-tuple $`E`$ of edges allowing repeats define

```math
M(E)=(\mathbb E_{\mathcal A}-\mathbb E_{\mathcal B})
         \prod_{e\in E}\psi(X_e),\qquad D_d=\mathbb E_E M(E)^2. \qquad (9)
```

The identity follows by expansion, taking $`E`$ to be independent uniform edges. For $`d=0,1`$ the difference vanishes. We first show, uniformly for $`2\le d\le8`$,

```math
|M(E)|=O(V^{-7/4}). \qquad (10)
```

All these products are bounded by a constant since the bias is interior. Removing the safety conditioning costs only $`2^{-\Omega(V)}`$. Compare with unconditioned uniform prefixes at the chosen weight.

1. For calculation only, erase the one added edge of $`Y_*`$ without moving the optional count. Its image is among the tested edges with probability at most $`d/Q`$. Keep $`\psi`$ unchanged.
2. Match the optional counts by changing just one prefix. The number of edges in the complete multipartite join equals $`\binom a2-\sum_i\binom{a_i}2`$ for core size $`a`$. At a fixed sum the difference in the sums of squares depends only on the squared deviations from the common average. Thus at most $`O(1+b^{1/4})`$ optional edges change, including the correction for the extra edge in the previous step. Under a common random order the chance of seeing a changed edge is at most $`O(d(1+b^{1/4})/J)=O(V^{-7/4})`$.
3. At identical optional counts compare the two part vectors. For the at most 16 distinct endpoints of $`E`$, sum over assignments to universal, outside and the $`l`$ individual parts. For an assignment using $`n_i`$ endpoints in each cell of size $`s_i`$, the probability is $`\prod_i(s_i)_{n_i}/(V)_{\sum_i n_i}`$, with falling factorials. The conditional expected product is bounded and depends only on the assignment, the incidence pattern, the fixed optional count and $`p`$. Indeed the values on the distinct optional positions are drawn without replacement, regardless of which parts are represented. Averaging gives a symmetric polynomial in $`a_i/V`$ for the $`l`$ parts. Its second derivatives on the unit cube are bounded uniformly in $`V`$ by dividing each falling factorial by the corresponding power of $`V`$. The number of terms and degrees are bounded, and the normalized denominator is bounded below. At the real vector with all parts equal the first derivatives agree. Their linear term vanishes because the sum of the part sizes is fixed. Taylor expansion from this common point to each vector costs $`O((b^{1/8}/V)^2)=O(V^{-7/4})`$. This proves (10).

For $`E`$ with all endpoints distinct, $`M(E)`$ has one common value by vertex symmetry. The other tuples have probability $`O(1/V)`$ by a union bound on collisions. On returning to the original distributions, $`\mathbb E_E M(E)=0`$ exactly since the mean of $`\psi`$ on **every** weight-$`r`$ word is zero. Thus the common value on disjoint tuples is $`O(V^{-11/4})`$ by (10). Consequently

```math
D_d=O(V^{-11/2})+O(V^{-1}V^{-7/2})=O(V^{-9/2}).
```

Combining with the large degrees proves (7). The improvement on disjoint tuples is needed before squaring and summing. This estimate is for fixed responses to independent slots. It makes no indistinguishability assertion for a circuit allowed to inspect the whole graph via additional inputs.

## Checks

[Overlap.lean](Overlap.lean) verifies the diagonal sum, the disjoint-mean bound, the first-derivative cancellation and the mass inequality in (8). All four declarations passed under [the pinned settings](support.md#actual-band-scale), reporting only propext, Classical.choice and Quot.sound. [overlap.py](overlap.py) uses a six-vertex example with one joined vertex, three source vertices and two outside vertices. It conditions the order on safety at weight six and reads at weights five and six. It checks (8) by exact enumeration for all 256 Boolean responses on three positions at both weights, with 496 nonzero cases in total. It also checks symmetry and nonnegativity through degree twelve. The basis expansion, concentration and uniform asymptotic bounds are hand arguments.
