# The width floor persists around each pure price

DUAL · [slack](../../../../../../OBLIGATIONS.md) · Fixed reversed-slot [SWITCH body](../om-switch-local/local.md), the [direct simplex](../../../../MODEL.md) with its known zero winner, and [loss conventions](payment.md). Take $`r=\lfloor n/12\rfloor\ge3`$, $k=3r$, $`d=\binom k2`$, $`C=32dU_0+2`$. The floor uses just the [regional premise](../om-check-local/review.md) of [the boundary volume proof](volume.md) at `700ee43c77b819e7151c358449b89f45ed569bf9`.

Fix a pair $V$ and an actual law $`\lambda_0`$ supported on masks hitting $V$. Write $`w_0`$ for its pair vector and $`v=w_0/\|w_0\|_\infty`$. Assume $`Dv`$ is integral for some integer $`1\le D\lt C`$. For example any pure mask qualifies with any pair it hits. Write $`F=H^{w_0}`$.

**Claim.** Keep only the zero word and the boundary-only vertices of this **one** face $F$ of $H$. Keep only actual laws supported on masks hitting $V$, within any prescribed relative neighborhood of $`\lambda_0`$. At every real $`\gamma\gt0`$ their joint nonnegative rank is at least

```math
       \frac{(d-3)(d-2)(2d-5)}6\log_2(C/3)-O(d^2\log d)
                 =\Omega(d^3\log d).                               \qquad (1)
```

In particular $`\mathrm{xc}(F)`$ itself satisfies (1). This gives a polynomial lower bound even with arbitrary redesign, valid within arbitrarily small neighborhoods. No quantitative radius or uniform strict margin is required.

## 1. The table intrinsic to an exposed face

For any anchor law, without the denominator or pair condition, consider the tight words $`X_0=\{x:G_x(w_0)=0\}`$. Use on all original prices the table

```math
                 G_x(w)+\gamma(h_F(w)-w^\top z)
                     \quad(x\in X_0,\ z\in\mathrm{vert}(F)).         \qquad (2)
```

Let $`b_F`$ be its minimum width over $`\gamma\ge1`$, and $`b_H(F)`$ the corresponding minimum for the original gaps against the vertices in $F$ with **all** words. Under the [normal-cone sign hypothesis](payment.md#2-one-orientation-per-word-on-each-normal-cone),

```math
                  b_F\le b_H(F)\le b_F+1+\mathrm{xc}(H).             \qquad (3)
```

Indeed at $`(1-t)w_0+tw`$ for all sufficiently small $`t\gt0`$, only points of $F$ can maximize on $H$. One choice of $t$ works uniformly by compactness and the strict gap at the anchor for every vertex outside $F$. The tight-word entries against its vertices are exactly $t$ times (2). This proves the first inequality even on a neighborhood and at fixed scale, without the sign hypothesis. The same rescaling applies on any sublist of tight words and face vertices.

Conversely add one common row factor $`\gamma(h_H-h_F)`$ to (2) for the original gaps. A nontight word is positive at the anchor, so it is nonnegative on every $`N_z`$ for $`z\in F`$ by uniform orientation. Thus one sufficiently large common scale $`\gamma'\ge\gamma`$ allows all displacements $`z-a_x/\gamma'\in H`$ on these words by the [tangent argument](tilt.md#2-one-common-refit). Use one lift of $H$ to pay those columns and the extra $`(\gamma'-\gamma)T_z`$ on tight words with the same support multipliers. This proves (3). No assertion that a union of arbitrarily many such lifts has small total price is used.

## 2. Eliminate the anchor from the volume calculation

Use the notation of [sections 1–2 of the volume proof](volume.md#1-from-volume-to-distinct-missing-vertices). The absent-pair normal $b$ has no zero entries. In $`W=b^\perp`$ let $P$ be the convex hull of zero and the tight mask vectors. Its intrinsic volume is at least $`1/(d-1)!`$. Take $`x\in P`$ and consider the ray through

```math
                              v+t x
```

for a single sufficiently small $`t\gt0`$. Normalizing pair mass gives actual laws arbitrarily close to $`\lambda_0`$ uniformly in $x$ by using its original representation for the first term. All winners belong to $F$. Genericity in $W$ is preserved up to null sets by this affine change. Thus almost every such point has a unique boundary-only winner alongside a full winner, by the same tight hyperplane argument.

On any positive-volume region of $x$ with a common boundary-only winner $z$, apply the common-label argument in [equation (2) there](volume.md#2-prefixes-in-a-fixed-optimizer-region) to the cone of tight mixtures winning at $z$. This cone has full relative dimension and contains $v$. In particular the first signed pivot is positive, say at coordinate $e$, with $`v_e=1`$. Its integer denominator $q$ and integer direction $a$ satisfy $`C\|qv-a\|_\infty\le1`$. Each nonzero difference would have magnitude at least $1/D$. Hence $a=qv$, and the first residual is

```math
        q(v+t x)-(1+t x_e)a=q t\, (x-x_e v).
```

All suffix identities therefore hold after division by $qt$ starting from $`X=x-x_e v`$, with $`X_e=0`$, $`X\in W`$ and $`\|X\|_\infty\le1`$. This uses the same integer label throughout the region. Nothing requires that $X$ itself be an actual price or carry an independent comparison guarantee.

Index just the next $m=d-3$ rounds by $`i=1,\ldots,m`$. For $`h\le m`$ let

```math
    S_h=\sum_{i=1}^h(d-i-2),\qquad
    Q_h=\prod_{i=1}^h q_i^{d-i-2},\qquad
    P_h=\prod_{i=1}^h q_i ,
```

where $`q_i`$ are suffix denominators. Omit one coordinate $l$ outside $e$ and all $h$ suffix pivots, using a fixed rule. As before, projection on $W$ loses a volume factor at most $C$. Keep $`x_e\in[0,1]`$ unchanged and subtract $`x_e v_j`$ from every other retained coordinate. This shear has determinant one. The suffix calculation now starts in $d-2$ coordinates. Each signed pivot removes one and scales the remaining block by $`q_i`$, giving determinant $`Q_h`$. The contracting box has inverse volume at most

```math
                    C\,2^{d-2-h} C^{-S_h}/Q_h .
```

There are at most $`d(2d)^h`$ choices of first coordinate and signed suffix pivots. Every suffix direction vanishes at $e$ and at all its earlier pivots. Its current pivot is fixed and orthogonality to $b$ fixes the omitted coordinate. This gives at most $`3^{S_h}Q_h`$ lists per denominator tuple as in [the determinant count](volume.md#3-the-determinant-and-the-count-cancel-once). The original $q$ cancels entirely.

Use $`J=1+d^2\ln C`$, $`B=2d^2(d-1)!\, C(4d)^d J^d`$. The [harmonic estimate](volume.md#4-typical-prefixes-and-the-final-volume) bounds the volume of all boxes with $`P_h\le(C/3)^{S_h}/B`$ by $`1/(2d(d-1)!)`$ at each length, allowing the extra factor $d$ for $e$. At least half the initial lower volume remains. Each region meeting it has one label with

```math
      Q_m=\prod_{h=1}^m P_h\ \gt\ (C/3)^{\sum_{j=1}^m j^2} B^{-m}.
```

There is only one region per winning vertex by convexity. Comparing with its final volume bound and taking logarithms gives (1) by distinct zero patterns. Here $`\log B=O(d\log d)`$. On these rows $`h_H=h_F`$ after normalization to the actual law because every winner belongs to $F$. Support multipliers of an arbitrary lift of $F$ therefore also imply the bound on its own lift size.

## 3. Overlap and checks

For a common example with [the polynomial upper bound](positions.md) at `6b77695415eec4a5cad02f7068a456006721facc` take four equally weighted masks each hitting one pin of $V$. The first three use the first pin and disjoint sets of $r-1$ fillers. The fourth uses the other pin, the one remaining filler and enough repeated fillers. All labels have probability at least $1/4$, and $`D\le4`$ suffices. One face thus has the unrestricted floor (1) and polynomial joint width on all actual prices. For a single pure anchor the upper bound from (1) of the positions note can be much larger.

[Angles.lean](Angles.lean) verifies six identities or inequalities for the scaling, addition, integral cancellation, residual, box and shear. At trust zero only `propext`, `Classical.choice` and `Quot.sound` occur. [Exact controls](angles.py) verify 302 angular calculations across three fixed tight laws with 20 choices of pivot and 120 Jacobians. They test determinant identities and fixed mask data without evaluating the physical graph. The geometric argument, counting and application are by hand. The [source and priority limits](volume.md#verification-and-limits) continue to apply. An additional program index comparison for tight anchors and angular volume supplied no priority verdict. Neither (1) nor (3) settles the full polynomial test.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual-losers
python3 -B "$d/angles.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Angles.lean")
node graph/github_math.cjs "$d/angles.md"
```
