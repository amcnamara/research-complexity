# Simultaneous endpoint lists for one crossing per pair

Use the actual open-patch definition in [loops.md](loops.md) at `40d12e06629791bd3d170fb2f43b9eeea364ee46`. Take any lattice $Q$ in $`P=C_n+2Q`$. Let $`m_x`$ count distinct internal directions at word $x$, with parallel lines counted once. We bound the **number of distinct endpoints needed**, even though the total number available on just one wall may be much larger. There is no circuit premise in this upper bound.

Choose an integer $`B\ge2`$. For each word let $`h_x`$ be the least nonnegative integer with $`B^{h_x}\ge4m_x`$. One simultaneous selection of a generic crossing on every wall uses at most

```math
          \min\{2^n-1,\ 2n^2(2(n-1)B+1)^{h_x}\}                       \qquad (11)
```

different representatives at **each** $x$. In particular one may use $`O(n^3(m+1))`$ at every word when $`m_x\le m`$ for all words, by taking $`B=\max(2,4m)`$. For nonuniform counts take any fixed positive integer $p$ and $`B=(2n)^p`$. The second term is then at most

```math
               2n^2\big(4B\max(1,m_x)\big)^{1+1/p}.
```

Thus even when the other words have no useful bound, one selection serves every word with polynomially many internal directions at polynomial endpoint cost. With zero directions one representative suffices.

## Proof

Use the [rank and unsplit-face argument](slices.md#2-when-internal-changes-are-absent-from-a-face) at `a3a5a482db943b07882616ae3289764caa3d4c33`. For each coordinate $j$ take $2n$ trials. Each trial supplies $`\max_x h_x`$ rows. In each row draw all entries except $j$ independently and uniformly from $`\{1,\ldots,B\}`$, independently between rows and trials. The same arrays will serve all pairs.

For a pair $x,y$, use its first differing coordinate $j$. Complete every row $a$ by choosing the unique pivot $`a_j`$ so that $`a\cdot(x-y)=0`$. This is an integer in $`[-(n-1)B,(n-1)B]`$. For each end $`z\in\{x,y\}`$ and each internal line $d$ there, the condition $`A_z(d)a'=0`$ from the rank proof has rank at least two on unrestricted rows. The sign change from $a$ to $`a'`$ is invertible. Imposing the one tie equation loses at most one rank. Thus even with the completed pivot there is a nonzero linear equation on the drawn entries, with probability at most $1/B$ of being met.

In a trial the probability some line at $z$ survives the first $`h_z`$ rows is at most $`m_z B^{-h_z}\le1/4`$. The trial works for both ends with probability at least one half. The probability of missing **some pair** in every trial is at most $`\binom{2^n}2 2^{-2n}\lt1`$. Fix successful arrays and one working trial per pair. Pair events need no independence.

Use the rows successively to refine faces. On each current face expose the price $`-L^2+LH`$ with $`L(u)=a\cdot(u-x)`$ and a sufficiently small generic affine $H$. Both ends remain. At each step choose the perturbation by the prefix of completed rows, their level values, the pivot index and the trial alone. This is possible because at any such node the previous faces are fixed, and the forbidden hyperplanes for the finite edge set do not depend on which future pair uses the node. A finite chain of face restrictions can be realized by sufficiently small successive perturbations of a single price. Edge directions of the new sum face annihilate the new tests as well as all earlier tests, by applying the genericity argument within the old face.

At depth $`h_x`$ no internal line at $x$ survives, so the current face has only one vertex over $x$. At depth zero this uses $`m_x=0`$. Every subsequent face retaining the word retains that same vertex. After reaching both depths, refine to just the pair on the target and take a generic patch on that wall. Both selected endpoints are therefore realized together.

For fixed $x$, there are at most $n$ pivots, $2n$ trials and $`2(n-1)B+1`$ choices at each of the first $`h_x`$ pivot positions. The other entries are predetermined and the levels are determined by $x$. This proves (11). The use of common prefixes matters. Independently minimizing the list at each end would not give one selection.

## What the lists do not imply

Equal lists at different words do not assert that one translation realizes all edges. Nor does the chosen endpoint at a word have to change whenever a different neighbor is visited. The proof only bounds the number actually needed. The [matching join](triangles.md#a-matching-control-with-exponential-splitting-at-every-word) fails the correlation rank premise and the [pair box](loops.md#cheap-splitting-on-every-actual-wall) shows the gap between a chosen list and every available endpoint.

[The nested test](comparisons.py) takes a fixed 4-bit example with all six segments between four specified words. At $x$ the internal directions are exactly the chords whose endpoints both differ from $x$, by triangle exposure and strictness. With $B=2$ the two depths are four and five. The test checks all conditional first rows, then uses a fixed list of trials with a deliberately repeated first equation, refining by the affine basis in order. It checks that all 120 paired crossings preserve the earlier fixed endpoints. The proof of existence above is separate from this instance.
