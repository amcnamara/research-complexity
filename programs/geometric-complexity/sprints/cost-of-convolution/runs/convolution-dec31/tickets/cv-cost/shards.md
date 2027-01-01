# What the toric shard count measures

**Decision for this cost.** Fang, Liu, Treumann and Zaslow (FLTZ) use finite pieces of singular support called shards in [sections 5.1–5.2 and the proof of Theorem 5.2](https://arxiv.org/pdf/1007.0053v2#page=12). At a given height bound they count pieces of that height in a cover. Here we vary the real cover and charge every piece at or above a threshold. This gives actual subadditive costs with the [requested row bound](../../../../LITERATURE.md#5-decision-tests). They detect exactly truncated face counts on convex indicators. Even allowing arbitrary weights subject to a separate union inequality still leaves a ceiling of order $`D\log D`$ on binary hulls.

## Closed convex supports

Use a real vector space $E$ of dimension $D$ and bounded constructible complexes over $`\mathbb Q`$ with compact support. Write $`K_P`$ for the constant sheaf on a nonempty compact polytope $P$ extended by zero. For a cone $`\sigma`$ in the dual space and a point $a$ in $E$, the piece and its height are

```math
Z(\sigma,a)=(a+\sigma^\perp)\times(-\sigma),
\qquad \mathrm{ht}\,Z=\dim\sigma .
```

Allow **all closed real polyhedral cones with lineality**. This is a geometric covering cost. It does not require the pieces to be generators on a fixed lattice fan, or identify a cover with a sheaf resolution. In particular one piece covers a point's whole cotangent fiber.

For a nonempty face $F$ of $P$ let $`N_F`$ be the closed cone of objectives maximized throughout $F$. With this outward convention,

```math
SS(K_P)=\{(x,u):x\in P,\ u(y-x)\ge0\text{ for all }y\in P\}
=\bigcup_{F\ne\varnothing}F\times(-N_F).
```

Here are details of the signs and the upper inclusion. Use the local cohomology test in [Guillermou, Kashiwara and Schapira, Definition 1.1](https://arxiv.org/pdf/1005.1517v4#page=5). An inward covector passes the nonvanishing test using its own linear function, since the closed upper halfspace contains $P$. Outside $P$ there is no support. Suppose at $`x\in P`$ that a unit direction $e$ along a segment into $P$ has $`u(e)\lt0`$. Near $x$, rows inactive there stay strict. Translation by a small positive multiple of $e$ preserves all active inequalities and equations. This is valid for nearby points of $P$ too.

For any nearby base point $`z\in P`$ and smooth test function with differential at $z$ near $u$ (class $`C^1`$ suffices), shrink the neighborhood so the derivative along $e$ is at most $`-b\lt0`$ and the gradient norm at most $L$. Use arbitrarily small cylinders centered at $z$ of axial radius $s$ and transverse radius $`\epsilon s`$, with $`L\epsilon\lt b/2`$. Throughout the part with axial coordinate at least $`s/2`$ the test value is strictly below its value at $z$. This follows by first moving along the axis and then transversely. Inside the cylinder, the strict sublevel on $P$ retracts onto that upper part of $P$ by increasing the axial coordinate to at least $`s/2`$. The retraction stays feasible and decreases the test value wherever it moves. That part is nonempty and convex. Both the section of $P$ and its strict sublevel are thus contractible, and restriction on cohomology is an isomorphism. The supported local cohomology vanishes, as required. This proof includes lower-dimensional supports.

Let $`s_r(K)`$ denote the least number of shards of height at least $r$ in any finite cover of $`SS(K)`$, for $`0\le r\le D`$. Allow finitely many lower pieces for free. For closed supports,

```math
s_r(K_P)=\#\{F\ne\varnothing:\dim F\le D-r\}. \qquad (1)
```

Indeed $`F\times(-N_F)`$ is covered by the shard with base $`\mathrm{aff}(F)`$ and cone $`N_F`$. It has nonempty relative interior in the $D$-dimensional affine space $`\mathrm{aff}(F)\times\mathrm{span}(N_F)`$. Every shard also has affine dimension $D$. A finite union of proper affine subspaces cannot cover a relatively open set. At least one covering shard must therefore have the same affine span, in particular the same base and the stated height. Distinct faces have distinct affine hulls since $`P\cap\mathrm{aff}(F)=F`$. This proves necessity at every height simultaneously. A chosen toric refinement can require more pieces.

## Why this is a convolution cost

For sheaf convolution use derived pushforward with proper supports under vector addition. The exterior product and proper direct image estimates in [Guillermou and Schapira, Theorem 1.6(i)–(ii)](https://arxiv.org/pdf/1106.1576v2#page=8) give

```math
SS(K\star L)\subseteq
\{(x+y,u):(x,u)\in SS(K),\ (y,u)\in SS(L)\}.
```

The map is proper on the product of the compact supports and its cotangent pullback repeats the same covector. No lower inclusion is used. A pair $`Z(\sigma,a),Z(\tau,b)`$ contributes only inside $`Z(\sigma\cap\tau,a+b)`$ since both base displacements annihilate the intersection. Its height is no greater than either input height. Thus

```math
s_r(K\star L)\le s_r(K)s_r(L).
```

For clarity, the following checks specify the group on which we use this bound.

* Proper base change gives $`K_P\star K_Q\simeq K_{P+Q}`$. The natural map from the constant sheaf on the sum is an isomorphism on all stalks by compact convex fibers. For $`q=\dim Q`$ the inverse of $`K_Q`$ is $`K_{-\mathrm{relint}(Q)}[q]`$ using extension by zero. The stalk of the product before shift is compactly supported cohomology of $`\{v\in\mathrm{relint}(Q): v+t\in Q\}`$. At zero it has one class in degree $q$. Else it is empty or slices on lines parallel to $t$ have only empty or half-open intervals. Each such interval has zero compactly supported cohomology, so pushforward with proper supports along the line quotient vanishes by its stalks. This verifies the identity even for a point.
* On products of these factors the inverse is reflection of the Verdier dual. For $`K_Q`$ the dual is the orientation sheaf on the relative interior shifted by $q$ and extended by zero. Local homology gives zero on the boundary and the top orientation in the interior. Choose an orientation. Duality commutes with the proper pushforward on compact supports and with exterior products over a field. By [FLTZ, discussion preceding Theorem 7.3](https://arxiv.org/pdf/1007.0053v2#page=19) duality reverses the covector. The subsequent reflection therefore sends $`(x,u)`$ to $`(-x,u)`$, preserving shard counts in both directions. Applying the product inequality to a unit and its inverse shows $`s_r\ge1`$, since the unit at the origin needs one piece of height $D$.
* To evaluate on any compact PL constructible function unit $f$, take its [normalized support moment](diagrams.md#from-euler-convolution-to-a-real-fan) $`p_f`$. This is a difference $`h_P-h_Q`$ because a finite signed linear combination of supports splits into positive sums of dilates on both sides, with the origin for an empty sum. Set $`K(f)=K_P\star K_Q^{-1}`$. Equal differences imply equal cross sums of polytopes by uniqueness of support functions. Convolving with inverses then gives isomorphic complexes. Thus this assignment respects convolution and sends $`I_P`$ to $`K_P`$. This use of the moment does not assert an equivalence between all real-valued functions and sheaves.

It follows that $`J_r(f)=\log_2 s_r(K(f))`$ is nonnegative, subadditive and invariant under inversion. By (1) and the [original row injection](diagrams.md#price-of-one-fan), $`J_r(I_{U(A)})\le m`$ for any real affine image with a nonempty compact image and $m$ original inequalities. Neither unbounded lift fibers nor equations cause a loss. For **each** redesigned pair $`R=P+Q`$ with $a,b$ rows for $Q,R$ respectively we have $`J_r(I_P)\le a+b`$, simultaneously for all thresholds and signed objectives, including ties.

At $`r=D`$ this gives exactly $n$ on $`C_n`$ since all $`2^n`$ binary words are extreme by their singles. At $`r=0`$ it gives the logarithm of the nonempty face count, the largest value in this family. The [verified bounds](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `5aa35c204c8506f7b9f1e9c37dc2bd024b5a0a54` put that value at $`\Theta(D\log D)`$. The unlogged top count already fails the row estimate on a cube of dimension $D$ with $`2D`$ rows.

## A limit even for weighted covers

Here is a separate obstruction that allows sensitivity to position and orientation. Suppose $J$ satisfies the affine image bound with constant $c$ and this **additional** rule for finite covers of closed convex supports,

```math
SS(K_P)\subseteq\bigcup_i SS(K_{T_i})
\quad\Longrightarrow\quad
2^{J(I_P)}\le\sum_i2^{J(I_{T_i})}.
```

For instance a minimum additive cost of a cover by allowed pieces, with fixed nonnegative weights independent of the body being covered, satisfies the rule on the exponential scale by combining covers. The rule does not follow just from the convolution inequality.

For each nonempty face $F$ take a simplex $`T_F`$ in its own affine span containing all of $F$ in its relative interior. This exists by enlarging a simplex about an interior point. Use the point itself in dimension zero. At $`x\in\mathrm{relint}(F)`$, every direction toward a point of $`T_F`$ permits a sufficiently small positive step inside $F$. Thus every inward covector there for $P$ is inward for $`T_F`$. The relative interiors partition $P$, proving the required cover. Each simplex needs at most $`D+1`$ inequalities with free affine equations. Hence

```math
J(I_P)\le \log_2 N(P)+c(D+1).
```

For binary hulls this is again $`O(D\log D)`$. A charge requiring one simultaneous realization of the pieces can evade the union premise. The simplices are only an adverse cover of a subset of cotangent space. No formulation of $P$ or implication about its minimum is obtained from them.

## Evidence

[Shards.lean](Shards.lean) checks the covector and base calculation, the product of covers under the stated inclusion, the one-sided step implication for conormals, and the weighted comparison assuming the cover rule and individual budgets. The four axiom reports list `propext`, `Classical.choice` and `Quot.sound`. Sheaf theory, geometry of faces and simplices, height counting and asymptotics are hand arguments with the external inputs above. No finite data are used. The threshold and weighted-cover tests are author deductions. Priority and independent review are open.

```sh
d=programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-cost
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Shards.lean"
)
```
