# Charging a reading only once

**TENSOR · strengthening of (8).** Even an unbounded number of overlapping, cancelling pieces does not improve the [matched rate for constant-size pieces](digits.md). The cost below is the union of the chosen labels, counted once per query. The hypothesis is carry-free additivity of the **projected pieces**, with ordinary additions required only for their total.

Use the notation of [the digit test](digits.md). For each $a$ all pieces use a single set $`S_a`$ of at most $s$ labels. Each $`B_a^t`$ can use at most $p$ of them. The same label can occur arbitrarily often. There is no bound on the finite number $m$ of pieces. It suffices to assume the size bounds and piece additivity on the low-digit cube $`\mathcal X`$. Then

```math
 d_* \le s\left(1+2p+\frac{2p\log(L+1)}{\log(1/\alpha_B)}\right)
       =O\left(s p\frac{\log u}{\log\log u}\right). \qquad (10)
```

For fixed $p$ and $`\pi=D`$ the optimum in this class is therefore $`\Theta(u^2\log\log u/\log u)`$ by [CONSTRUCT's upper bound](https://github.com/amcnamara/research-complexity/blob/3c37c6027079c26f98b873eb820c34210e9ec46d/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-construct/rectangular.md) with [Lee's multiplication input](https://arxiv.org/pdf/2612.07975v2#page=7). See [the carry test](splitting.md) for the credit and formal scope. The same lower estimate applies if the projection retains a constant fraction of the total dimension. More generally the hypotheses with $`p=O(\log\log u)`$ would imply the near-quadratic target, and $`p=O(\sqrt u\log\log u/\log u)`$ would imply the smaller target. Neither hypothesis is established for unrestricted schemes.

## Order the pieces and measure what they add

For the low digits $`x=(x_{bi})`$ of a query write $`Y_t(x)=\pi B_a^t=\sum_{b,i}x_{bi} F_{tbi}`$. As before $`r_{tb}=\max_z\dim\mathrm{span}_i\{F_{tbi}z\}`$ and $`\bar r_t=B^{-1}\sum_b r_{tb}`$. Applying the [layer concentration argument](digits.md) with the hard cap $p$ in place of the Markov cutoff gives

```math
              1\le (L+1)^p \alpha_B^{\bar r_t-p},\qquad
              \bar r_t\le p+\frac{p\log(L+1)}{\log(1/\alpha_B)}. \qquad (11)
```

Choose any fixed order of pieces. For each $x$ let $`A_t(x)`$ be the span of images of the first $t$ evaluated maps $`Y_j(x)`$. Start at $`A_0(x)=0`$ and define

```math
 q_t(x)=\dim A_t(x)-\dim A_{t-1}(x),\qquad
 \sum_t q_t(x)=\dim A_m(x)\le |S_a|\le s .
```

Indeed, every one of these images is spanned within the same projected label space of dimension at most $`|S_a|`$. We prove the stronger intermediate inequality

```math
                   d_*\le\sum_t(1+2\bar r_t)\mathbb E q_t(x). \qquad (12)
```

This avoids multiplying the cost of a label by the number of pieces using it.

**Fix one layer.** For layer $b$ let $`V_t^b=\sum_{j\le t,i}\mathrm{im}\, F_{jbi}`$ and start at zero. At step $t$, the space already collected is

```math
                  U=V_{t-1}^b+A_{t-1}(x).
```

Condition on every digit outside layer $b$. Then $U$ is **fixed** as the bits in layer $b$ vary. In fact the earlier maps change only by maps into $`V_{t-1}^b`$. In the quotient by that fixed space the earlier evaluated images do not change at all. This point is necessary for toggling bits in a common quotient.

**Add the current layer columns.** Write $R$ for projection modulo $U$. The increment from adjoining all $`F_{tbi}`$ images is at most $`r_{tb}\max_i\mathrm{rank}(R F_{tbi})`$ by [the contraction lemma](Local.lean), since projecting cannot increase any contraction rank. Choose a maximizing $i$, fixed under the conditioning. Flipping $`x_{bi}`$ to get $`x'`$ gives

```math
 \mathrm{rank}(R F_{tbi})
 \le \mathrm{rank}(R Y_t(x))+\mathrm{rank}(R Y_t(x'))
 \le q_t(x)+q_t(x').
```

The first inequality uses subtraction up to a sign. The second holds since $U$ contains the earlier evaluated space at both points. Thus the current layer columns cost at most $`2r_{tb}\mathbb E_{x_b} q_t(x)`$ dimensions, with the conditional expectation over the uniform layer.

**Add the evaluated columns.** Adjoining the actual image of $`Y_t(x)`$ now costs at most $`q_t(x)`$ further dimensions. The space reached is precisely $`V_t^b + A_t(x)`$. Taking expectations and summing over $t$ gives

```math
 d_*\le\dim V_m^b\le\mathbb E\dim(V_m^b+A_m(x))
       \le\sum_t(1+2r_{tb})\mathbb E q_t(x).
```

The first inequality uses $`\sum_t F_{tbi}=2^b\pi B_{e_i}`$ from all additions of the total decoder. Average over $b$ for (12), then use (11) and the common-list rank budget for (10).

Simply projecting off every earlier bit image from **all** layers at once would lose the first inequality. For example, if the first piece handles only the low bit of a scalar and the second only twice its next bit, the second piece vanishes after removing the first image. The proof instead adjoins the earlier columns from the current layer and only the earlier **evaluated** images from the rest.

## Further consequence for arbitrary reselection

The [masked dictionary estimate (6)](colors.md) also works with unlimited pieces, replacing $m$ there by $`m_0=\lceil2s/p\rceil`$ for $`1\le p\le\min(s,\sqrt u)`$. This only needs disjoint Boolean additions, and retains the hypothesis that the projection kills the **entire** dictionary kernel.

For this assertion use just the low Boolean layer. As in Test B of that proof, project each piece modulo all earlier coordinate images. For piece $t$ write $`h'_t`$ for its maximum singleton rank in that quotient and $`r'_t`$ for its maximum contraction rank there. The total image dimension grows by at most $`h'_t r'_t`$, and $`0\le h'_t\le p`$. Since there is only one layer, the earlier evaluated images always belong to the earlier coordinate space. Flipping a maximizing bit as above gives $`h'_t\le2\mathbb E q_t`$ on the Boolean cube. Consequently

```math
          \sum_t h'_t\le 2s,\qquad
          d'\le\sum_t h'_t r'_t\le p\sum_{t\in I}r'_t,
```

where $I$ selects the $`m_0`$ largest $`r'_t`$ with zero padding if needed. For the last inequality move weight to the largest ranks, up to $p$ per term. The selected independent values remain jointly independent. Only those families are needed in Test B, since arbitrary Boolean subset sums within each selected family still have lifts of sparsity $p$. The rest of its mask and counting argument gives

```math
           d'=O\left(pu^{15/8}+s p\log(2+p^2 n/s)\right). \qquad (13)
```

For instance, even at the credited cost $`s=O(n\log\log u/\log u)`$ and $`p=o(\log u/(\log\log u)^2)`$ the surviving dimension is $`o(n)`$ for **every** such split with arbitrary reselection in that dictionary. For any fixed $p$, retaining a constant fraction requires $`s=\Omega(n)`$ there. The example in [the last section of the color test](colors.md) explains exactly how a change of representatives can evade the full-kernel premise. In particular this obstruction does not prohibit the pruned table rate on a redesigned dictionary.

## Checks and first gap

[Overlap.lean](Overlap.lean) verifies one full step in the joint dimension calculation with an arbitrary finite sample space. Its inputs are the earlier evaluated spaces inside a fixed $U$, the bit-flip image containment, and the contraction bound for the maximizing bit modulo $U$. Its conclusion sums the new joint dimension over that layer with factor $`2r+1`$ on the actual incremental ranks. [Local.lean](Local.lean) and [Layers.lean](Layers.lean) prove the underlying contraction and dyadic concentration steps. The axiom reports use `propext`, `Classical.choice` and `Quot.sound`. Their application, the conditioning, the final averaging and the masked consequence are hand proofs.

```sh
d=programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-additive
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Overlap.lean")
```

The remaining issue for an unrestricted lower bound is to find an economical family of projected contributions whose average contraction ranks in (12) are small on the pieces accounting for the incremental dimensions. They need not have few labels individually if another argument controls those ranks. With the trivial single piece the contraction rank can equal $u$ in every layer. Then (12) gives only a linear lower bound.
