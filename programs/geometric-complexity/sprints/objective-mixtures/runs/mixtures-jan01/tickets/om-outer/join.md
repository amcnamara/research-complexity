# An outer lift for every segment from a convex family to a pure mask

**OUTER · [faces](../../../../../../OBLIGATIONS.md) · author candidate.** In the [direct model](../../../../MODEL.md), let $`\mathcal A`$ be the convex hull of the retained order arrays from [blocks.md](blocks.md) and their pure anchor. One fixed pair of lifts at total cost $`\Theta(D\log D)`$ handles

```math
       (1-\theta)\rho+\theta e_A,\qquad
       \rho\in\mathcal A,\quad 0\le\theta\le1,\quad
       A\ \text{any mask}.                                        \qquad (1)
```

This includes **all pure masks**, the whole convex family, and every indicated segment. Both lifts stay fixed, with every word and negative vertex paid at all weights. Exact support allows extra outer optimizers. This is a union of segments. The full simplex is still open.

A second arbitrary pure addition, even at tiny weight, already forces $`\Omega(n^3)`$ at a pure anchor for **every** body whose vertex reading differences use just the singleton means. The body below is in this class. More additions give exponential cost there. Thus this route fails for a precise reason even after it passes (1).

## 1. A general extension of the tested price family

In fact let $`\mathcal A`$ be any nonempty family of model mixtures with the following properties.

* Its singleton means $`x_i=\Pr(i\in A)`$, $`1\le i\le k`$, lie in a fixed affine space $E$ of dimension $d$ in $`\mathbb R^k`$.
* Its **target-only** loss table $`-u_\rho(p(w))`$ on every word $w$ has one nonnegative factorization of width $`b_0`$ throughout the family. For instance an outer lift for a point body gives this by support duality.

For (1) take $`M\le 2^{d+1}`$. The construction will use at most $`2Mk`$ negative inequalities and joint width at most

```math
      b_0+2Mk+2^d+M\left(1+2k+4\binom{k}{2}\right).                 \qquad (2)
```

Every reading in the added body vanishes on $`\mathcal A`$. No bound on the number of masks in the support of $`\rho`$, their weights or the rank of the pair statistics is used.

### A box of affine readings

Choose $d$ coordinate positions whose projection is injective on $E$, using a full-rank minor of its direction space. The projected affine space is all of $`\mathbb R^d`$. Denote the unique affine completion of a vector $z$ on these positions by $`p^*(z)\in E`$. Write $`x_*`$ for the restriction of $x$ to the positions, and use the affine residuals

```math
                 R_i(x)=x_i-p^*_i(x_*) .
```

These vanish on $E$. For each binary choice $z$ on the positions put $`p=p^*(z)`$. Construct at most two blocks of $k$ affine readings. The purpose is that for every pure membership vector $a$ outside $E$, a block $B$ has the following property in each coordinate,

```math
        a_i=1\ \Longrightarrow\ L_{Bi}(a)\ge k,\qquad
        a_i=0\ \Longrightarrow\ L_{Bi}(a)\le-k .                     \qquad (3)
```

* If some $`p_j\notin\{0,1\}`$, fix such a $j$. Use two blocks indexed by $`b=0,1`$ with
  $`L_{Bi}(x)=2k^2(R_i(x)+(p_i-1/2)R_j(x)/(b-p_j))`$.
  At $`a_*=z`$ use the block with $`b=a_j`$. This gives $`2k^2(a_i-1/2)`$ even when the affine completion has entries outside the unit interval.
* If $p$ is binary, use one block. Put $`H(x)=\sum_i(1-2p_i)R_i(x)`$ and
  $`L_{Bi}(x)=2k^2(R_i(x)+(2p_i-1)H(x)/(2k))`$.
  At $`a_*=z`$ the value $`H(a)`$ is the Hamming distance from $p$. Outside $E$ it lies in $`[1,k]`$, giving (3) on matching and differing coordinates alike.

The only exceptions are pure points in $E$, at most one per binary choice $z$. All the readings vanish at every such exception. Denote the total number of blocks by $M$.

Use the image of $`[0,1]^{Mk}`$ whose reading on a mixture with singleton vector $x$ is $`\sum_{B,i}L_{Bi}(x)y_{Bi}`$. This is a physical body $Q$. For each affine reading put its negated constant in the $t$ coordinate and its singleton coefficients in $`tv_i`$, weighted by the corresponding box parameter. All other coordinates are zero. This gives the asserted bound on $`\mathrm{xc}(Q)`$. Choose one binary preimage $y$ per vertex of $Q$, possible since the box is the hull of its binary points. Distinct box points may have identical images.

## 2. All columns of the joint table

Write $`G_a(w)`$ for the target loss on a pure mask, and use the same algebraic expression for any binary list $a$,

```math
   G_a(w)=t(1-s)+(s-t)\sum_i a_iv_i+\sum_{i\lt j}a_ia_jv_iv_j\ge0.
```

The inequality follows from the integer hit identity for $`g`$ even for a list of another cardinality. At a pure row the box loss is the sum of $`\max(0,L)-Ly_{Bi}`$ over slots $`L=L_{Bi}(a)`$. This holds for **every** binary preimage, including ties and strict losers.

For a nonexceptional row choose the designated block in (3). Write $`b_i=y_{Bi}`$ for that block of the column and $`m_i=|a_i-b_i|`$. Set aside $`k m_i`$ from each chosen slot. The residual box terms still need only two factors per slot across **all** rows. The column entries are $`1-y_{Bi}`$ and $`y_{Bi}`$. Their coefficients start at $`\max(0,L)`$ and $`\max(0,-L)`$. In a chosen slot subtract $k$ from the first for $`a_i=1`$ or from the second for $`a_i=0`$. Both remain nonnegative by (3). At exceptional rows no slot is chosen and a separate row indicator pays the target loss, using at most $`2^d`$ factors.

The remaining amount at a nonexceptional row is

```math
 \begin{aligned}
   G_a(w)+k\sum_i m_i
      &=G_b(w)+\sum_i\big(m_i+(a_i-b_i)(s-t)v_i\big)\\[0pt]
      &\quad+\sum_{i\lt j}
       \big(m_i+m_j+(a_i a_j-b_i b_j)v_iv_j\big).
 \end{aligned}
```

Each term is nonnegative since $`|a_i a_j-b_i b_j|\le m_i+m_j`$. Use a separate list of factors per designated block. Within that list the first term uses a single row indicator, each singleton uses the two indicators for its row bit and each pair uses four indicators for its two row bits. Their column entries are the displayed values with those bits fixed. This uses precisely the last allowance of (2). No column is chosen as a function of the row.

At $`\rho\in\mathcal A`$ all box points tie. Use just the $`b_0`$ target factors duplicated over the box. At (1) every box reading equals $`\theta`$ times the pure reading, so the **actual** box deficit has the same scaling. The joint row is the convex combination of the two endpoint rows with no further subtraction. Use the same combination of nonnegative coefficients. This includes $`\theta=0,1`$ and any coincident mixtures.

Finally take the [outer equations](outer.md#1-the-exact-outer-price) at the resulting coefficients, with one nonnegative variable per joint factor. A basis including right sides suffices. The fixed column vectors witness containment of every sum $`p(w)+q`$, hence $`C_n+Q`$. Equality of the required supports follows from the zero word and an actual optimum of the box. This proves both prices in (2) even with arbitrary unbounded hidden fibers. There is no assumption about interpolation working in a different dictionary.

## 3. Application and first failure

For [the retained arrays](blocks.md) at `c0215547d2eb374eded68467e5f9a26c0a99c3b7` the singleton means are fixed within each of the $L$ stages, with one further vector for the anchor. Thus $`d\le L`$. With $L$ fixed the extra costs are $`O_L(k)`$ and $`O_L(k^2)`$, respectively. The lower bound on every redesign already holds on the retained arrays. In particular all of the following can occur together at the counting cost.

* The corresponding polar passes every pure ray, including (3) of [outer.md](outer.md#3-the-cost-after-deletion) on the expense of deleting one vertex.
* It passes all segments (1), including the successive tests with large drops in active facet dependencies proved in [flags.md](flags.md#4-what-changes-in-the-polar-lift) at `69ec92a07b346b2de3e70ae309c6d63206fe70d2`.
* The outer set contains every translated word. Extra maximizers are still allowed.

For sufficiently large sizes let $F$ be the prescribed anchor of size $r$ and use the $`2r`$ outside labels in pairs. For each binary list $z$ of length $r$ take a mask using label $`z_i`$ in each pair, and the opposite mask. Mix their midpoint with $F$ at any fixed positive weight on the midpoint. All these mixtures have the same individual frequencies. Whenever reading differences on $Q$ use only those frequencies, one vertex wins throughout.

Take mode $`(0,1)`$ and turn on one label of $F$ and one label per pair on three outside positions. The anchor loss is zero. At the midpoint the two hit counts are $j$ and $`3-j`$, so the loss is one when the three choices agree up to simultaneous complementation and zero otherwise. Thus [the triple rectangle count](../om-kernel/triples.md#four-columns-per-triple) at `9d84989ccc4c1601f8964398bae3daea0d3bc1ea` forces at least $`(8/5)\binom r3`$ factors after scaling. In particular the counting-size box construction fails on adding **two** arbitrary masks at the same time, even arbitrarily near $F$.

For $`1\le l\le r`$ another test uses $`l+1`$ masks in addition to $F$. Take one label in each of the first $l$ pairs, real or dummy according to an arbitrary subset of $`[l]`$, and pad to size $r$ inside $F$ avoiding the chosen pin. For each of the $l$ positions add a mask with the opposite choice there, the pin and $`r-2`$ other members of $F$. Average uniformly and mix a fixed positive weight of this average into $F$. Individual frequencies again stay fixed. Take words with the pin and any subset of the real labels, all other labels off. The balancing masks and $F$ have zero loss. At the common optimum the target-only subset table remains with a positive scale, so [the rectangle count](outer.md#3-the-cost-after-deletion) forces $`(3/2)^l`$. This one-block specialization of [the balancing argument](grid.md) already gives exponential width at $`l=r`$.

These failures apply to every choice of joint factors for the specified class of $Q$, including signed changes in the full kernel. Pair-dependent redesign of the negative readings is the first missing case. The unproved step for a full upper bound would have to pay the support loss between **different** last masks on all mixtures. Convexity of the family's hull supplies no such payment.

## 4. Checks and comparison

[DENSE](../om-dense/repair.md) at `9e50589c39af2a7ebf3a599c8d320eb132e7b60e` treats special uniform anchors with any last mask at specified weights in a construction also covering all two-mask mixtures. [The earlier sparse failure](../om-dense/anchors.md) at `a5c3942d72adfdf450b195b9f7eb35d55a29e8e1` uses few masks for two supplied bodies. The transfer here assumes only a cheap target table and the dimension of the affine span of singleton means, allows arbitrary weights on (1), and pays for every vertex of its new box. It cannot cover all two-mask mixtures at the claimed price. The slot estimates refine the [binary box control](outer.md#5-a-small-polar-passing-the-pure-rays-and-failing-every-proper-blend). The local prior comparisons and [literature coverage](outer.md#6-scope-attribution-and-checks) leave priority open.

[Tilt.lean](Tilt.lean) checks the sign margins, the single-slot residual, the elementary product split and the blend identity. All six declarations use at most `propext`, `Classical.choice` and `Quot.sound`. [join.py](join.py) checks two affine lines including a fractional completion and one leaving the cube. It tests 1,792 chosen block cases on all six-bit word labels at the three mode offsets, for 344,064 loss identities. It also checks 5,120 triple and 8,064 balancing cases at $`r=6`$. Geometry, simultaneous factor counts, asymptotics and general statements are hand proofs pending review.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-outer
python3 -B "$d/join.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Tilt.lean"
)
```
