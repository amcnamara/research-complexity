# Controlling pair interactions from a mean bound in a cubic law

Seat 6 · DEPEND · Family 442 · 20 December 2026. Author proof for the pair estimate used in the cubic approximation test. [Adjacent counts](i20-depend-order.md) at `d183167ef` allow cheap approximation without a mean bound. [SYNTH](i20-synth-countmean.md) at `da8d0a0e3` rules out fixed linear population variants under that bound. Here no permutation symmetry is required. Independent review and priority open. No class obligation changes.

## A bound for every matching

Write the multilinear extension of the log of a positive law $P$ on $n$ bits as $H$. Suppose its degree is at most three. Thus $`H\le0`$ throughout the unit cube by multilinearity, $`\partial_i H`$ is the singleton log odds and $`T_{ijk}=\partial_i\partial_j\partial_k H`$ is constant. Use zero for repeated indices. For $`X\sim P`$ assume

```math
\sum_i \mathbb E|\partial_i H(X)|\le C n .
```

Fix $`M\gt 0`$ and call a site good if its own expectation is at most $M$. At most $`Cn/M`$ sites fail. For every matching of pairs of good sites, with $G$ the set of all good sites,

```math
\sum_{(i,j)}\left(\sum_{k\in G}T_{ijk}^2\right)^{1/2}\le C'(C,M)n . \qquad (1)
```

In particular for a linear matching of triples, retain a linear submatching on which all three pair norms restricted to its sites are bounded by a fixed constant. Choose $M$ large enough to lose at most a quarter of the triples. Apply (1) three times and discard triples with any pair norm above a sufficiently large fixed threshold. This selection uses the law alone.

## Chords and random directions

Let $`X,Y`$ be independent with law $P$, write $`z=(X+Y)/2`$ and $`D=\{i:X_i\ne Y_i\}`$. The one-variable cubic on their chord gives

```math
H(z)=\tfrac12(H(X)+H(Y))+\tfrac18(\nabla H(X)-\nabla H(Y))\cdot(Y-X), \qquad \mathbb E[-H(z)]\le n(\log 2+C/4). \qquad (2)
```

Fix these endpoints. Select any submatching of pairs entirely in $D$. Let $J$ be the remaining sites of $D$. In the expansion about $z$ use increments of half a fair sign on every site of $D$. First fix signs $v$ on $J$. On each selected pair take a fresh independent fair sign and a copy multiplied by a chosen sign $`\rho_{ij}`$. Average over the fresh signs. Beyond the terms using only $J$, the surviving terms sum to

```math
\sum_{(i,j)\ {\rm selected}} \rho_{ij} \left(\tfrac14\partial_i\partial_j H(z)+\tfrac18\sum_{k\in J}T_{ijk}v_k\right).
```

Choose the multipliers to make all terms nonnegative. Average over independent fair $v$. Terms involving only $J$ average to $`H(z)`$. Pairing $v$ and $`-v`$ allows us to drop the offset inside each absolute value. For $`W=\sum t_k v_k`$, expansion gives $`\mathbb E W^4\le3(\mathbb E W^2)^2`$, hence $`\mathbb E|W|\ge\|t\|_2/\sqrt3`$ by Hölder. Since every value of $H$ is nonpositive,

```math
\sum_{(i,j)\ {\rm selected}}\left(\sum_{k\in J\cap G}T_{ijk}^2\right)^{1/2} \le8\sqrt3\,[-H(z)] . \qquad (3)
```

Each fixed pattern on three good sites has probability at least $`q_3`$ where $`q_0=1`$ and $`q_{l+1}=q_l/(2(1+\exp(2M/q_l)))`$. Indeed an event on the previous sites of probability at least $`q_l`$ retains at least $`q_l/2`$ after requiring that the next absolute logit be at most $`2M/q_l`$. Both conditions are exterior to that next site. Integrate its conditional probability. In particular any three distinct good sites belong to $D$ simultaneously with probability at least $`q_3^2`$.

Select each original pair in $D$ by a separate fair coin. For each summand $`T_{ijk}^2`$ with distinct indices, the chance that its pair is selected and $k$ remains in $J$ is at least $`q_3^2/4`$. If the full norm on $G$ is $`u\gt 0`$ and the restricted norm in (3) is $r$, taking zero for an unselected pair, then $`r\ge r^2/u`$. Averaging therefore proves (1) with $`C'=32\sqrt3(\log2+C/4)/q_3^2`$.

## Application after pinning

Take the retained matching of $r$ triples, denoting one by $`(a_i,b_i,c_i)`$. For each define the exterior contribution

```math
F_i(X)=\partial_{a_i}\partial_{b_i}H(X)-T_{a_i b_i c_i}X_{c_i}.
```

Pin all sites except a uniform sample of $`m=o(r)`$ triples. At a uniform free triple $i$, take two independent completions $`X,Y`$ from the true conditional law. Then

```math
\mathbb E|F_i(X)-F_i(Y)|^2=O(m/r). \qquad (4)
```

Indeed $`F_i`$ is affine and uses none of the tested bits. Use the constant term and all outside-matching bits exactly. Estimate the sum on the other $`r-1`$ triples by the sum on the $`r-m`$ pinned triples multiplied by $`(r-1)/(r-m)`$. For each fixed true word, conditional on the tested index, this is uniform sampling without replacement. If $`u_j`$ is the linear contribution of triple $j$, expanding the selection indicators gives variance at most $`2(m-1)\sum_j u_j^2/(r-m)`$ for $`r\ge3`$. The squared contributions sum to at most three times the squared retained norm. The estimate is shared by both completions and each completion has the original joint law with the mask. This proves (4). The same proof applies to the other internal pairs.

Large penalties on a few omitted sites are permitted. Those sites stay pinned even if they contribute to many affine offsets. The estimate does not control the variation of the singleton fields. In particular [the balanced quadratic example](i20-synth-thinning.md) at `4321fa4d8` prevents invoking [the whole-row criterion](i20-depend-adaptive.md) at `e3004101e` directly.

## Checks

[Lean](i20-depend-cubicmean-midpoint.lean) checks the cubic chord, paired absolute value and lifting of restricted norms at trust zero with standard axioms under Lean 4.19.0. The other steps are handwritten. [Exact tests](i20-depend-cubicmean-midpoint.py) cover 4,096 chords, 729 midpoints, 400 optimized sign patterns and 494 pin masks, including large offsets and both signs of a shared third coordinate.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20/i20-depend-cubicmean-midpoint.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20/i20-depend-cubicmean-midpoint.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
