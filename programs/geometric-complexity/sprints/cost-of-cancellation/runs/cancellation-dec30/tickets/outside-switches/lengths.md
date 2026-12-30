# Absolute lengths on a negative face

**COVER · author deduction.** This quantifies the missing-single argument of [Triple prices, `1](../../reports/2026-12-30-105327-triple-prices.md) at `60edc445c23fad3256b618e0290fdee4c149c10f`. We lose more dimensions to obtain lengths independent of the input coefficients.

Let $`C_n`$ be the convex hull of the binary words with all pair products adjoined, $`C_n+Q=R`$ for nonempty real polytopes, and let $R$ have a real lift with $`b\ge1`$ inequalities. Arbitrary free equations, affine output and unbounded fibers are allowed. Write $`F_X(a)`$ for the entire maximizing face at price $a$. Suppose $`F_{C_n}(a)`$ fixes all but $`t\ge1`$ bits, leaving **all** assignments on those $t$ bits. Project $`F_Q(a)`$ onto those $t$ single coordinates and call this image $K$.

Take the least positive integer $m$ with $`(3/2)^m\gt b+1`$ and set

```math
       j=m(m+1)/2,\qquad k_*=j-1,\qquad
       \delta=\frac{1}{4b^2 m^4},\qquad \rho=\frac{\delta}{t^3}.
```

**Claim.** There is a linear subspace $`U\subseteq\mathbb R^t`$ of dimension at least $`t-k_*`$ such that

```math
                \rho\,\{\xi\in U:\|\xi\|_\infty\le1\}
                    \ \subseteq\ K-K.                                     \qquad (1)
```

If $`t\le k_*`$ use $`U=\{0\}`$. Otherwise the radius is inverse polynomial in $`b,t`$ even if the lift and the negative body have arbitrarily bad conditioning. This is a difference body statement. The two endpoints realizing each difference may change with $`\xi`$.

## 1. A space of narrow forms would expose a correlation polytope

Suppose there were a $j$-space of linear forms such that every form in it with coefficient maximum norm at most one had width at most $`\delta`$ on $K$. Choose $j$ pivot coordinates of that space by a maximum absolute minor. As in [the payment lemma, `2](payment.md), the space has a basis of forms that is the identity on those pivots and whose coefficients are all of modulus at most one.

Index the pivots by $m$ bits $`x_i`$ and $`\binom m2`$ bits $`y_{ih}`$. On the target face fix the other free bits to zero and impose $`y_{ih}=x_i x_h`$. This is one further exposure. Subtract each nonpivot free bit and subtract for each pair the nonnegative binary penalty

```math
          x_i x_h - 2 x_i y_{ih} - 2 x_h y_{ih} + 3 y_{ih}.
```

For inputs of weight zero, one and two this is respectively $`3y_{ih}`$, $`y_{ih}`$ and $`1-y_{ih}`$. All terms are available because the original coordinates include **every free pair**. Maximize this secondary price within the old faces. Exposed faces of sums add, and a sufficiently small positive perturbation gives exactly the secondary maximizers, by finiteness of the vertices. Write $T$ for the new negative face inside $`F_Q(a)`$.

Read the $j$ chosen forms on the free singles. The target image is $`C_m`$, because the nonpivot bits are zero. The new positive image is $`C_m+Y`$ for the image $Y$ of $T$, with each coordinate of this $j$-dimensional image of width at most $`\delta`$. Its lift still costs at most $b$, by adding exposing equations and composing the output.

## 2. The small errors cannot support the missing rectangles

For each nonempty $`S\subseteq[m]`$ use the row price $`c_S`$ giving score

```math
                 \sum_{i\in S} x_i-2\sum_{i\lt h\ \mathrm{in}\ S} y_{ih}.
```

The maximum on $`C_m`$ is one. Add **one** $`v\in Y`$ to all binary generators. On the column for $`B\subseteq[m]`$ the positive slack is

```math
       (1-|S\cap B|)^2 + \alpha_S,\qquad
       0\le\alpha_S=h_Y(c_S)-c_S\cdot v\le m^2\delta .
```

Optimal LP multipliers and one preimage per column give a nonnegative factorization of width $b$. Strong duality applies because each maximum is finite and attained. On every disjoint pair some rank-one term contributes at least $`1/b`$.

Within the disjoint pairs so covered by **one** term, neither cross of two pairs can have intersection size one. Otherwise the product of the two crossed entries of that term is at most

```math
               (m^2\delta)(m^2+1) \le 1/(2b^2) \lt 1/b^2 ,
```

contradicting equality of the two diagonal products. This is precisely the validity condition in [Kaibel and Weltge, v6, pp. 2–3, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) ([journal](https://doi.org/10.1007/s00454-014-9655-9)). Their bound gives at most $`2^m`$ disjoint pairs per term. Omitting the empty row leaves $`3^m-2^m`$ disjoint pairs, contrary to $`b+1\lt(3/2)^m`$. This excludes the proposed space of forms. The threshold argument uses actual magnitudes, since the shifted rows may have no zeros.

## 3. Recovering lengths

Let $`d=\dim(K-K)`$. In its span choose $d$ vectors of $K-K$ of largest absolute determinant, possible by compactness. Assemble them as columns of $`H\in\mathbb R^{t\times d}`$. Symmetry and convexity give the first inclusion below, and determinant replacement gives the second.

```math
       H\{z:\|z\|_1\le1\}\ \subseteq\ K-K\space
                     \subseteq\ H\{z:\|z\|_\infty\le1\}.
```

Count left singular directions in the ambient $t$-space, including all zeros. If $j$ singular values are at most $`\delta/t^2`$, take their left singular space of dimension $j$ (choosing a subspace if necessary). Every coefficient vector $c$ there with $`\|c\|_\infty\le1`$ has width on $K$ at most

```math
       \|H^\top c\|_1\le \sqrt{d}\,(\delta/t^2)\sqrt{t}\le\delta.
```

This is impossible by Sections 1–2. On the remaining large singular directions, any $`\xi`$ of maximum norm at most one has a preimage under $H$ of Euclidean norm at most $`t^2\sqrt{t}/\delta`$, hence of sum norm at most $`t^3/\delta`$. The first inclusion gives (1).

For qualitative dimension alone one can use the smaller loss $`k=O(\log(b+2)\log\log(b+4))`$ of the preceding triple-price argument. With zero widths, penalizing the edges of any graph on the pivots instead of imposing the product penalties projects the positive face onto its independent-set polytope up to translation. Thus every such graph would have that lift budget. Apply [Göös, Jain and Watson, v1, Theorem 1, p. 3](https://arxiv.org/pdf/1604.07062v1#page=3) ([journal](https://doi.org/10.1137/16M109884X)), using isolated vertices for padding. That step supplies no explicit radius here. The absolute bound above uses only the valid-set count.

## 4. Formal coverage

[Lengths.lean](Lengths.lean) checks the binary penalty, the threshold contradiction with one small cross, the empty-row correction and the final scaling of a payment budget by the radius. The reported axioms are a subset of `propext`, `Classical.choice`, `Quot.sound`. The face, LP, valid-set, determinant and singular-value arguments remain on paper.

```sh
t=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/outside-switches
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j1 --trust=0 -DwarningAsError=true "../$t/Lengths.lean")
```
