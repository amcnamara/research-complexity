# A tradeoff that applies to every nonlinear policy

**Unrestricted author finding.** Put $`n=u^2`$ and $`\ell=\log_2 u`$. On the full grid, choose *any* exact scheme of mean access $`o(n)`$ with the [sprint's observation rules](../../../../SPRINT.md). Give each query any tag $J$ as a function of the query and the design. Within a tag, order the selected matrices arbitrarily at each query and pad by zeros. Measure the smallest common space one must discard to make **every position** affine in the query on this tag. Denote its dimension by $`f_J`$. Under uniform queries we have

```math
                 \frac{H_2(J)}{4u\ell}
                 +\frac{\mathbb E f_J}{n}\ge 1-o(1).                \qquad (40)
```

Here $`H_2`$ is Shannon entropy in bits. The leading bound is attained at **every** division of the two terms with actual cubic storage. The inequality holds even for arbitrary reorganizations stated below, including reselecting all lists in a changed dictionary. This gives a resource requirement on two quantities that the original model allows to be large. It gives no new exponent for $`T(u)`$.

## What gets discarded?

Use an affine embedding of rank $m$ as in [the subset bound](entropy.md) and a uniform word $`X\in\{0,\ldots,Q-1\}^m`$. Write $`R=\log_2 Q`$, $`B=\log_2(2L)`$. On a tag fiber $A$, permit any family of functions $`g_i:A\to V=\mathbb R^{u\times u}`$, with no regularity condition. The family can change from one tag to another. Assume the following only on that fiber.

* The values $`g_i(x)`$ at a single input have joint span $`Y_x`$ in the paid common span. Each value is separately expressible with at most $k$ cells from a fixed dictionary of length $L$, which can depend on the function and the tag. Coefficients, addresses and overlaps are unrestricted.
* At every nonzero query $`a(x)`$, the space $`Y_x`$ contains at least $p$ independent directions of $`E_{a(x)}`$. The directions can vary with the query.

These requirements apply automatically with $`p=u`$, $`k=1`$ to the padded lists of *every* full scheme. They allow reordering differently at each input, and also taking any number of different sparse combinations which together recover the required directions. One can use all the readings, or remove any that are redundant for that purpose.

Define $`F_A`$ to be the span of all vectors of the following form over all positions $i$ and all choices of the displayed coefficients.

```math
        \sum_{x\in A} c_x g_i(x),\qquad
        \sum_{x\in A} c_x=0,\qquad
        \sum_{x\in A} c_x x=0.                                     \qquad (41)
```

Set $`f_A=\dim F_A`$. This space records failures of affine relations, including relations with arbitrary real coefficients. An affine function preserves every such relation, so any space to be discarded must contain $`F_A`$. Conversely, take the map sending each $`(1,x)`$ to $`g_i(x)+F_A`$ in $`V/F_A`$. Extending linearly on their span is well defined because all relations vanish there. Extend to the whole augmented input by completing a basis. This gives an affine function on the original inputs with the prescribed quotient values. Thus $`F_A`$ is minimal. It only decreases on restricting a tag fiber. There is no need for $`F_A`$ to be spanned by stored values from a short list.

## Proof and quantitative form

For $`z\ge0`$ set

```math
    D(z)=\int_0^R\min\{m,z(1+B/t)\}\,dt,\qquad
    D(z)\le zR+zB\big(1+\ln^+(mR/(zB))\big) \quad (z\gt0).
```

This function is nondecreasing and concave by its integral definition. Suppose first that $`\dim Y_x\le s`$ throughout a given fiber, with $`s\ge1`$. In the quotient by $`F_A`$ the sparse representations persist by projecting their dictionaries. The [maximizing subset proof of (31)–(33)](entropy.md#a-family-of-restrictions-chosen-by-dimension) applies to the resulting affine maps. At affine dimension $r$ of the maximizing subset, before projection there are $pr$ independent output directions as in that proof. After projection there remain at least $`pr-f_A`$ such dimensions **in total**, even if the projection has a large kernel at particular queries. Thus (33) becomes

```math
         r\le f_A/p+\min\{m,(3ks/p)(1+B/t)\}.
```

Integration gives a fiber bound that makes the cost of sacrificing dimensions explicit.

```math
            \log_2|A|-\frac{R f_A}{p}\le D(3ks/p).                  \qquad (42)
```

For a worst-case bound $s$, average (42) over the tags. The mean log fiber size is $`H_2(X\mid J)=mR-H_2(J)`$, with $`f_J`$ the defect dimension on the sampled tag. For mean rank $`\bar s=\mathbb E\dim Y_X`$, refine the tag by the least power of two at least $`\max(1,\dim Y_X)`$. This adds at most $`\log_2(1+\lceil\log_2 n\rceil)`$ bits of entropy. On each refined fiber use the indicated power as the cap. Its expectation is at most $`2(\bar s+1)`$. The refined defect spaces are contained in the original ones. By concavity we obtain

```math
     mR-H_2(J)-\frac{R\,\mathbb E f_J}{p}
       \le D\!\left(\frac{6k(\bar s+1)}{p}\right)
           +\log_2(1+\lceil\log_2 n\rceil).                         \qquad (43)
```

For (40) take $`m=p=u`$, $`a(x)=x`$, $`Q=u^4`$, $`k=O(1)`$ and $`L=u^{O(1)}`$. We have $`B=O(R)`$ and $`z=6k(\bar s+1)/p=o(u)`$. Hence $`D(z)=o(uR)`$ by the elementary limit used in [the entropy estimate](entropy.md). At $`\bar s=O(n/\ell)`$ the error in the normalized bound is $`O((1+\log\ell)/\ell)`$. If there is only one tag, use the full grid directly at $`t=R`$. Under the uniform law every affine subspace of codimension $b$ has mass at most $`2^{-Rb}`$ by pivot projection. Using [the weighted mean charge](Escape.lean) with (32) gives the stronger $`n-f_A\le 3k(1+B/R)\bar s`$ in this case.

## Matching all divisions at the cubic cap

Fix $`0\le r\le u`$. Divide the rows into the first $r$ and all others. Use [CONSTRUCT's signed address dictionary](../slq-address/proof.md) from `84a8bc0ff1f7e18ee6de67e9da1d918967d9bace`, as [confirmed at its handback](../slq-check-address/review.md) in `abd149c26812e2b05651285c69e6307c2260ebcd`. Use two copies, restricting the measurement matrices in each to its own rows. For that copy use the query zeroed outside those rows. The outputs add to the exact answer. If the original access cap is $`s_0=O(n/\ell)`$, even counting formal positions the storage is at most $`2u s_0\le u^3`$ eventually, and access at most $`2s_0`$ in a single common list.

Take $J$ to be the actual first $r$ entries of the query and pad the two parts separately in a deterministic order. Then $`H_2(J)=rR`$. All readings in the first part are constant given the tag. All defects of the second part are supported on the remaining rows. Hence $`f_J\le (u-r)u`$ and the left side of (40) is at most one. To impose dense cancellation, replace each matrix by itself plus one common matrix chosen to avoid every zero coordinate, store that dense matrix as well and read it once. The coefficient sum in (41) is zero so every offset vanishes in the defects. Use fixed slot schedules, keeping transformed zero forms as necessary. The extra reading is constant. The storage and access estimates have room for it. By (40) the two normalized terms tend respectively to $`\alpha`$ and $`1-\alpha`$ whenever $`r/u\to\alpha`$. Using the [earlier reviewed table](../slq-check-query/review.md) instead also matches the leading tradeoff at its slightly larger access bound.

## The remaining step on a Boolean cube

Use $`m=p=u`$ and $`Q=2`$. Suppose a full scheme could be redesigned on the identity cube or any embedded cube with $u$ independent generating directions to exhibit a fiber of mean rank $`O(s)`$, with $`k=O(1)`$ and polynomial storage, such that

```math
              \log_2|A|-f_A/u\ \ge\space
              \begin{cases}
                 c\sqrt u\,\log^2 u &\text{for the smaller milestone},\\[0pt]
                 c u &\text{for the sharper one}.
              \end{cases}                                          \qquad (44)
```

Here $`c\gt0`$ is fixed. Then (42), applied to the half with at most twice that mean, rules out respectively $`s=o(u^{3/2})`$ and $`s=o(u^2/\log u)`$. Restricting loses at most one bit and cannot increase the defect. An average version with the left side of (43) also suffices. Thus it is enough to save more query information than is lost to nonaffine directions. Full-grid recovery at the original cap is the starting hypothesis. Only the witnesses to this implication may use polynomial storage. For the original sparse-section question without the output condition, [the dimensional calculation](cost.md) still applies.

**How close can an unconditional redesign get?** Leave $r$ arbitrary binary row coordinates free and zero out the others. Use a binary block table on just the $r$ rows, of width $`b=\lfloor\ell/2\rfloor`$. This gives $`f_A=0`$, $`\log_2|A|=r`$, and active sections at cost $`u\lceil r/b\rceil`$ with at most $`u\lceil r/b\rceil 2^b`$ extra storage. For a hypothetical cost $`s\ge u`$, take $`r=\min(u,b\lfloor s/u\rfloor)`$. This gives order $`\min(u,s\ell/u)`$ bits at cost at most $s$ on the fiber, keeping the original dictionary for every other query. The intermediate storage is $`u^3+o(u^3)`$. At the smaller scale this gives order $`\sqrt u\log u`$ when $`s\asymp u^{3/2}`$, short of (44) by a logarithm. For genuinely smaller $s$ the guaranteed number drops further. At the larger scale the full binary block lookup already matches the dimensional requirement at that cost. No extraction achieving (44) from a hypothetical violation is known here.

## Comparison with additive splitting

[TENSOR's split quotient](../slq-additive/splitting.md) at `010c8c1fafeb896569572497e13442d45470f03f` charges carry-free defects of pieces in the label space. The [overlap bound (10)](../slq-additive/overlap.md) at `b8f90ba67b7c6e84a9742ed14da3f0fe0a8915e2` allows repeated labels and arbitrary numbers of pieces and exploits many full digit layers to obtain a stronger rate under digit additivity. The [direction test (14)](../slq-additive/directions.md) at `01e4ca966ea539be37a1adacc01324fce3dcdd54` uses the average rank over digit layers instead of a sparse representation. Equation (41) is taken **after evaluation as actual matrices**. It tests all affine dependencies in each freely chosen tag fiber. Even coefficients combining the sections into answers may vary arbitrarily across the fiber. On the full grid affinity in the query is more demanding than affinity in its binary digits. The entropy loss for arbitrary subsets and the matching division in (40) concern the former. We use none of the splitting assertions as assumptions. The proof here is by hand, with only the weighted charge imported from [the preceding verification](entropy.md#comparison-and-verification).
