# Complementary face classes and an expensive vertex deletion

**OUTER · [faces](../../../../../../OBLIGATIONS.md) · author argument.** Here is a dual version of [the complete cut](carriers.md). Translate $P$ so zero is interior and take its polar $`D=P^\circ`$. This note uses $D$ for the polar body. Let $W$ be the cone of [actual pair prices](incidence.md#1-which-supports-are-charged) and $`C=\{w:w^\top a_x\ge0\text{ for every direct word }x\}`$. For $`w\ne0`$ put $`u(w)=w/h_P(w)`$, the boundary point on its ray.

The indicator price $h$, up to additive $`O(p)`$ at outer lift size $p$, is the least lift size of a polytope $`R\subseteq D`$ subject to both requirements below.

1. Every vertex of $D$ outside $C$ lies in $R$.
2. For each nonzero $`w\in W`$, the **entire minimal face** of $D$ through $`u(w)`$ is disjoint from $R$.

The second requirement is about faces. Disjointness at a single point does not by itself give disjointness on its face. Deleting the vertices in $R$ and taking the hull of the rest gives exponential lift cost **already if the second requirement holds just at all pure prices**. This is compatible with $`O(d)`$ for both original polytopes, even with $`d=\binom{3r}2`$ and contacts extending to all the [rank-two patches](patches.md). Below we also give the deletion lower bound for a continuous family of convex hulls of set differences.

## 1. A simultaneous duality for the face class

For a nonempty proper face $K$ use $`K^\triangle=\{u\in D:u^\top z=1\ \forall z\in K\}`$. This reverses the face order. For an upward class $`\mathcal H`$ containing $P$, take $`\mathcal H^\triangle`$ to contain $D$ and precisely the nonempty proper $`K^\triangle`$ with $`K\notin\mathcal H`$. Then for $`\Phi`$ from [carriers, (1)](carriers.md#1-the-face-class),

```math
           |\Phi_P(\mathcal H)-\Phi_D(\mathcal H^\triangle)|\le p+2 . \qquad (1)
```

Given $Q$ touching exactly the specified faces of $P$, put

```math
                   R=D\cap\{u:h_Q(u)\le1-\delta\}
                                                                   \qquad (2)
```

with $`0\lt\delta\lt1`$ sufficiently small. If $Q$ meets $K$, then $`h_Q=1`$ everywhere on $`K^\triangle`$. Otherwise every point in the relative interior of $`K^\triangle`$ has $`h_Q\lt1`$, since it exposes exactly $K$ on $P$. Choose one such point for each negative face and use finiteness. This proves the membership claim on all faces, and zero belongs to the crop. A lift of $D$ costs at most $`p+1`$ and the extra constraint in (2) at most $`\mathrm{xc}(Q)+1`$, by supporting duality with one inequality for the objective bound. This permits arbitrary affine lifts with unbounded fibers. Apply the same argument in reverse using $`D^\circ=P`$ at cost $p$ for that body. Neither inner body has to be centered or full dimensional.

The vertices in the first requirement correspond exactly to marked facets. The minimal face in the second is $`(P^w)^\triangle`$. Each $`P^w`$ contains an open winner, so $`(P^w)^\triangle`$ lies in the facet dual to that vertex. Conversely each such facet occurs, by taking a strict winning price. Thus requirement 2 is equivalent to avoiding all facets dual to the required vertices. The class of faces touched by $R$ is upward, so (1) and the [indicator implication](carriers.md#4-the-original-indicator-price-and-one-strictly-positive-subtraction) give the stated dual price. More explicitly, from an indicator lift take $Q$ at cost $`h+p`$ by (7) there. Then (2) costs at most $`h+2p+2`$. From $R$ take $Q$ at cost at most $`\mathrm{xc}(R)+p+1`$. It includes the required vertices and avoids every mark. The [single shift](incidence.md#1-which-supports-are-charged) or [carriers, (4)](carriers.md#1-the-face-class) gives $`h\le\mathrm{xc}(R)+5p+1`$.

For any physical pair satisfying the translations and agreeing just on a restricted set of prices, (2) still gives requirement 1 and requirement 2 **on that set**. In the opposite direction the reverse crop touches the original exposed face at every such price, hence agrees on those supports. A common dilation pays all words as before. This distinction matters even when every required price lies in a family of open neighborhoods.

## 2. Deletion already costs exponentially much at the pure contacts

Assume requirement 1 and just the pure instances of requirement 2. Write

```math
       K=\mathrm{conv}\{v\in\mathrm{vert}(D):v\notin R\}.
```

Then $`K\subseteq C`$ by convexity. Every face of $D$ disjoint from $R$ lies in $K$, so $`u(w_A)\in K`$ for every pure mask $A$. Consequently

```math
                        \mathrm{xc}(K)\ge(3/2)^r-1 .                  \qquad (3)
```

Indeed duality on any lift, using the inequalities $`a_x^\top v\ge0`$ and preimages of the radial points, gives a nonnegative factorization of their evaluations of width at most the lift cost plus one. Positive column scaling gives the pure word table up to transpose. Apply [the direct last-bit count](translations.md#3-lift-cost-and-robustness). No lower bound from a larger benchmark enters.

For $`0\lt t\lt1`$ consider the convex hull after deleting a whole enlarged region,

```math
      R_t=(1-t)D+tR,\qquad K_t=\overline{\mathrm{conv}}(D\setminus R_t).
```

The cost of $`R_t`$ is at most the sum of the two input costs. Every removed vertex of $D$ belongs to $`R_t`$ and every surviving vertex stays outside by extremality. Thus $`K\subseteq K_t`$. Moreover

```math
                          K_t\subseteq (1-t)K+tD .                    \qquad (4)
```

In fact, in a convex presentation of a point outside $`R_t`$ by vertices of $D$, total weight on vertices in $R$ must be less than $t$. Otherwise splitting off weight $t$ on those vertices gives membership. Hence at least $`1-t`$ weight lies on the remaining vertices. Closed convexity proves (4). Each $`K_t`$ is a polytope since deleting the intersection of finitely many closed halfspaces gives a finite union of relatively open cuts of $D$, whose nonempty closures are polytopes.

For all sufficiently small positive $t$ at fixed size, (3) also holds for $`K_t`$. By (4), all word pairings on $`K_t`$ are at least $`-tM`$ for one finite constant $M$. If a smaller lift existed along a sequence tending to zero, duality at the radial points would give the same smaller width bound plus one for the evaluation matrices shifted up by $`tM`$. Nonnegative rank bounded by a fixed integer is closed here. Normalize the nonzero left factors to sum to one. Each right entry is then bounded by the corresponding column sum, and compactness after zero padding applies. The limit contradicts the rectangle count. No quantitative lower bound on $t$ is needed.

## 3. Small inputs meeting the exact hypotheses of the deletion argument

Use [the zonotope and parallelotope](translations.md) with support equality **only on pure rays**. After a common translation centering the outer body, take (2). All vertices of $D$ except the pure radial points can be kept in $R$ by the finite positive gaps. The pure points are vertices, by the [pure facet span](anchor.md#1-there-is-always-a-facet) applied at their actual contacts and translations. Thus here the surviving hull is precisely the hull of the rescaled pure points. Both $D$ and $R$ have lift cost $`O(d)`$. This does not supply full admissibility.

Alternatively use [the two-direction refinement](patches.md#3-every-short-flag-in-one-projection) with $`s=2`$. The larger set of required prices still gives $`O(d)`$ lifts for $D,R$. In taking (2), avoiding all dual faces at the designated prices is automatic from support equality there, even though the price set is infinite. In this version the omitted mixture avoiding two labels has positive gap. The crop can be chosen to include its radial point as well, so requirement 2 fails for this particular pair.

**Unpaid condition.** The full question concerns two small original bodies and all faces through actual radial mixtures at once. It does not charge the convex hull after deleting one body from another. Both (3) and (4) concern that extra operation. The proof is confined to the [same direct model](incidence.md#scope-and-comparison). It is independent of external comparison bodies, with no independent verdict or priority claim.
