# A uniform radius for all fractional preimages

This strengthens the local claim in [the matching projection, sections 1–2](projection.md#2-which-face-wins) at `c458f12f5b10af9fd7189ddad128f38151a58c61`. Use its notation with $`N=2m\ge6`$. One explicit choice works for all matching permutations $P$ at once. Put

```math
 \eta=\frac1{1024N^3},\qquad
 \|\lambda-\mu_P\|_1\le\frac1{16N},
```

where $`\mu_P`$ is uniform on the triples containing a matched pair and $`\lambda`$ is any actual triple law in this ball. Write $`L_\lambda`$ for the expectation of the sum of a reading over a triple's three edges. Given **any feasible lifted point** with image $q$ and $`\rho=\sum_i (1-D_{i,P(i)})`$, there exists a lifted point at $`D=P`$ with the same $w$ and image $`q'`$ such that

```math
                L_\lambda(q'-q)\ge\frac{5\rho}{32N}.                \qquad (1)
```

Thus every maximizing preimage has $`D=P`$ even for tied objectives at the threshold of [the switching formula](projection.md#3-all-apex-edges-are-needed-locally). The radius concerns the whole probability vector. The conclusion also holds at any law with identical pair readings to one in the ball, since the linear functional is identical.

## Quantitative return through the wires

Write $`x=D(1,\ldots,N)^\top`$ and $`p_i=P(i)`$. Since $D$ has stochastic rows, $`\sum_i |x_i-p_i|\le N\rho`$. Sum over the actual gates of any allowed network lift. The sum of squares on the wires telescopes, giving

```math
 T=\sum_{\text{gates}}(a-c)(b-c)
   =\tfrac12\sum_i(p_i^2-x_i^2)\le N^2\rho.                         \qquad (2)
```

First suppose $`\rho\le 1/(16N^2)`$. Compare every wire with its value in the ordinary forward comparisons on $p$. Prior to each comparator the maximum error is bounded by $`N\rho`$ plus twice the sum in (2) over previous gates. Indeed, this bound is at most $`3N^2\rho\le3/16`$, so two true integer keys remain in their original order and separated by at least $`1/2`$. Writing $`u=\min(a,b)-c\ge0`$, we have $`u\le2(a-c)(b-c)`$. The smaller input decreases by $u$ and the larger increases by $u$ at this gate, proving the induction.

By [the transport inequalities](projection.md#1-one-lift-transports-the-same-matrix-in-both-coordinates), the backwards data on each of the two wires differ from the corresponding returns in that same gate order by at most $u$ in each entry. Hence each complete backwards pass differs from its exact permutation on the **supplied** data by at most $`2T`$ in maximum entry norm. Now $`A`$ differs from $`(I-P)Z`$ by at most $`2T`$. Its error contributes at most $`4T`$ to the second difference, and the second transport contributes at most $`2T`$. Thus

```math
     \|B-\bar B\|_{\max}\le6T,\qquad
     \bar B=(I-P)Z(I-P)^\top .
```

The entries of $`\bar B`$ have absolute value at most $w$. They have the opposite signs required within pairs in both coordinates. Symmetrize by averaging with its transpose. This preserves both properties and the error bound since $B$ is symmetric. Replace each within-pair block by its prescribed values $`-w/2`$ on the diagonal and $`w/2`$ off it. The change has size at most $`6T`$ because the actual $B$ already has the prescribed diagonal and each symmetrized block has opposite rows and columns. The resulting matrix $`B'`$ is feasible at $P$ by taking $`Z'=B'/4`$. Its distance from $B$ is at most $`12N^2\rho`$.

If $`\rho\gt1/(16N^2)`$, use the same prescribed blocks and zero cross entries at $P$. The wire bounds imply $`|B_{ij}|\le1`$, so the distance is at most $`2\lt32N^2\rho`$. The bound $`32N^2\rho`$ therefore works throughout.

## Comparing the readings

In each row the gap between a matched frequency and any other frequency, including the zero diagonal, is at least $`(N-4)/(m(N-2))\ge1/N`$. After the factor $`1/2`$ in the symmetric reading this gives a gain of at least $`\rho/(2N)`$ at $`\mu_P`$. The correction changes any triple's value by at most $`3\eta\cdot32N^2\rho=3\rho/(32N)`$ since $w$ stays fixed. This leaves at least $`13\rho/(32N)`$. The symmetric term also changes each edge by at most $`\rho`$, so the whole difference on any one triple has absolute value at most $`4\rho`$. Moving to $`\lambda`$ costs at most $`4\rho/(16N)`$, proving (1).

For the fixed-single rows in [section 5](projection.md#5-the-missing-cost-on-this-projection), take a positive tight law $`\mu`$ within $`1/(32N)`$ of uniform and use $`0\lt\epsilon\le1/(256N)`$ with $`4\epsilon\lt\min_f\mu(f)`$ on all tight atoms. Each signed displacement before scaling has norm at most eight, with negative part of mass at most four. This yields legal rows in the ball. A further strict decrease of $`\epsilon`$ can retain any specified strict pair order of $`\mu`$. No lower bound on a newly positive frequency is needed.
## The smallest possible change with fixed singles

One can sharpen [the sparse test](projection.md#5-the-missing-cost-on-this-projection) from eight weights to **four**. Given any moving triple $`abc`$ on three distinct matched pairs, write $`a',b'`$ for the mates of $a,b$. Add to $`\mu`$ the signed change

```math
 \epsilon\left(\delta_{abc}+\delta_{bb'a'}-\delta_{aa'b}-\delta_{bb'c}\right).
```

Every changed mask contains $b$. The last three triples are tight. The total mass and all singles are unchanged. In edge readings the displacement divided by $`\epsilon`$ is precisely

```math
                 e_{ac}+e_{a'b'}-e_{aa'}-e_{b'c}.
```

Both decrements are legal for $`\epsilon\lt\min_f\mu(f)`$ on the tight list. Use the previous explicit bound on $`\epsilon`$ as well and twice $`\epsilon`$ smaller than the least strict pair gap. This stays in the same strict order. For the matched face all tight atoms have the same reading, equal to one. Their losses on the selected words are zero. Thus both the support changes and the target losses are exactly as in the original test. Convex combinations of these rows realize all the local switches. For the lower bound take the rows with three positive representatives. Each **individual** row of that cubic witness uses only the four changes above, however small the common scale. The separate correction affine in singleton frequencies from section 5 remains available when testing supplements.

These two sparsities are sharp even before imposing the contact conditions. Three distinct binary incidence vectors cannot be collinear. On a coordinate where two differ, a binary point on their line must have parameter zero or one. A nonzero difference of laws with zero singleton changes is therefore supported on at least four masks. Likewise any change of pair readings with fixed singles is a symmetric edge array with every row sum zero. Every incident vertex of its support has degree at least two. With at most three nonzero edges only a triangle could remain, and alternation around an odd cycle forces all three weights to vanish. This proves minimality for a nonzero change of price. Attaching the fixed core preserves all these counts.
