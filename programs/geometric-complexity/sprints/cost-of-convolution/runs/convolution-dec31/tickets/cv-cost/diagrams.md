# Counting all order-preserving diagrams on one fan

**Candidate, structural scope.** Here is a real cost satisfying all three inequalities in [section 5](../../../../LITERATURE.md#5-decision-tests), with constant one, even for unbounded lifts of bounded images. The cost counts inclusions among cones using **every finite test poset** on a single fan. It attains exactly the old order on the correlation hull. More generally, for any $D$-dimensional binary hull $P$ with $N(P)$ nonempty faces and $`\phi(P)`$ complete flags,

```math
\log_2 N(P)\le J(I_P)\le D+\log_2\phi(P)
\le D+\log_2(D!(D+1)!).
```

The first two inequalities apply to arbitrary polytopes of dimension $D$. The last uses the binary hypothesis. This rules out one whole family of counts. It does not compare the costs of realizing particular labeled diagrams.

## From Euler convolution to a real fan

Take compactly supported PL constructible functions on the ambient real vector space, with integer or real coefficients, using compactly supported Euler integration. A finite polyhedral cell decomposition and subtraction of boundaries express such a function as $`f=\sum_i a_i I_{P_i}`$ for nonempty closed compact polytopes. Write $`s(f)=\int f\,d\chi_c=\sum_i a_i`$. Closed convex indicators convolve to the indicator of the sum by compact convex fibers, so $s$ is multiplicative. In particular units have nonzero mass.

For nonzero mass put

```math
p_f(u)=\frac{\sum_i a_i h_{P_i}(u)}{s(f)},
\qquad h_P(u)=\max_{x\in P}\langle u,x\rangle.
```

This is intrinsic. For each fixed $u$ the Euler integral of $f$ on the closed halfspace $`\langle u,x\rangle\ge t`$ equals the sum of $`a_i`$ over indices with $`h_{P_i}(u)\ge t`$. Its value at a jump minus its right limit gives the total coefficient there, including cancellations. The numerator is the first moment of these signed jumps. This argument only identifies a mathematical quantity. It requires no computation of unknown endpoints.

Support functions add on Minkowski sums. Expansion and division by $`s(f)s(g)`$ give $`p_{f\star g}=p_f+p_g`$, whence $`p_{f^{-1}}=-p_f`$. A sign does not affect it. The inverse of $`I_Q`$ is $`(-1)^{\dim Q}I_{-\mathrm{relint}(Q)}`$ by [Pukhlikov–Khovanskii, Theorem 2, English translation pp. 343–344](https://www.math.toronto.edu/askold/1992-Alg-An-2-english.pdf#page=7). Their Corollary 2 already uses support functions on integral units. The calculation above avoids needing a classification for other coefficients.

A permissible fan is a finite complete polyhedral fan in objective space on whose cones $`p_f`$ is linear. Allow a common lineality space, including the whole space for a linear function. One exists by intersecting normal fans of the finitely many closed terms. There is no integrality, smoothness or pointedness requirement.

## Price of one fan

For a finite nonempty poset $H$, let $i(H)$ count its upper sets, including the empty set. Equivalently count lower ideals by complementation. Write $`W_H(\Sigma)`$ for the number of weakly order-preserving maps from $H$ to the cones of $`\Sigma`$ ordered by inclusion. Define

```math
L(\Sigma)=\sup_H\log_{i(H)} W_H(\Sigma),
\qquad J(f)=\inf_{\Sigma\text{ permissible for }f} L(\Sigma).
```

This order of quantifiers keeps one fan for all tests. Every finite poset embeds in a Boolean lattice by principal downsets, so $`W_H(\Sigma)\le i(H)^{|\Sigma|}`$ by recording one upper set per Boolean coordinate. The costs are finite and nonnegative.

**Subadditivity.** The common refinement of two fans consists of their cone intersections. To see closure under faces, take a relative interior point of a face of an intersection. Intersect the minimal faces of the two cones containing that point. This gives a face of the intersection with the point in its relative interior, hence the desired face. Intersections between refinement cones are faces in each by the original fan axioms.

Send each refinement cone to its two carriers, the smallest original cones containing it. These exist by finite intersection. Both maps preserve inclusion, and intersecting the carriers returns that cone since it was already an intersection. Composition injects the full set of weak diagrams into pairs of weak diagrams. Thus

```math
W_H(\Sigma\wedge\Gamma)\le W_H(\Sigma)W_H(\Gamma).
```

The refinement is permissible for the convolution. Taking logs, supremum and then the two infima gives $`J(f\star g)\le J(f)+J(g)`$. Negation of $`p_f`$ preserves every permissible fan, so $`J(f^{-1})=J(f)`$. No assumption about lifting a diagram of a coarser fan into a refinement is used.

**Image estimate.** Suppose a polyhedron given by $m$ real inequalities and free equations has nonempty bounded affine image $P$. Use the normal fan of $P$, with cones corresponding in reverse inclusion to the nonempty faces. For each cone, pull back its entire face to the lift and mark every row tight throughout that preimage. The preimage maps onto the face. The marked set determines the preimage. Indeed choose a point $z$ there strict in all unmarked rows by averaging one witness per such row, taking any point if there are none. For any feasible $y$ satisfying the marked equalities, a small step from $z$ along $`z-y`$ is feasible. If $y$ missed the maximizing face the step would improve the composed objective. This is impossible.

Cone inclusion therefore gives inclusion of marked sets and the code is injective. Every diagram uses one upper set of $H$ for each original row. Hence $`W_H\le i(H)^m`$ on this same fan for all $H$, proving $`J(I_P)\le m`$. This includes points with zero rows, arbitrary lift kernels, unbounded fibers, ties, always-tight and repeated rows. For any fixed pair $`R=P+Q`$ with $a,b$ inequalities for $Q,R$ respectively,

```math
J(I_P)=J(I_R\star I_Q^{-1})\le J(I_R)+J(I_Q)\le b+a .
```

There is also the one-sided estimate $`J(I_P)\le b`$ because the normal fan of $R$ refines that of $P$. On a cone where the sum of the two convex supports is linear, each has zero convexity deficit on every segment in the cone. Homogeneity gives linearity there. All estimates allow arbitrary redesign of both lifts.

## Where growth stops

**Lower check.** Taking $H$ a singleton counts all cones. On the relative interior of each cone of linearity of $`h_P`$ the entire exposed face is constant. For a maximizer $x$ at any such price, the nonnegative function $`h_P-\langle\cdot,x\rangle`$ is linear on the cone and vanishes at a relative interior point, hence throughout. Apply this in both directions. Every nonempty face occurs, including $P$ at zero. This gives $`J(I_P)\ge\log_2 N(P)`$.

**Upper check for arbitrary patterns.** Use the normal fan. Partition $H$ into $w$ chains where $w$ is its largest antichain size, by [Dilworth, Theorem 1.1, 1950](https://mathweb.ucsd.edu/~asuk/dilworth.pdf#page=2). Taking upward closures of all subsets of that antichain gives $`2^w\le i(H)`$. The cone rank is its dimension minus the common lineality dimension, ranging from zero to $D$. Encode any diagram as follows.

1. Record the $D$ upper sets where the rank exceeds each successive threshold from zero through $`D-1`$.
2. For each chain of the partition choose a complete flag containing its image. Repetitions are harmless. The flag and the already recorded ranks identify every cone in that image.

Consequently

```math
W_H(\Sigma_P)\le i(H)^D\phi(P)^w
\le i(H)^{D+\log_2\phi(P)} .
```

The same bound holds even if redundant comparisons or incomparable tests are allowed in $H$. For a binary hull use the [volume estimate](counts.md#flag-counts-and-the-prism-operation), projecting first to $D$ independent original coordinates if needed. This proves the displayed bounds. The [reviewed prefix faces](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) give $`\log_2 N(C_n)=\Omega(D\log D)`$ for $`D=n(n+1)/2`$. Thus **even the supremum over all these calibrated counts has order** $`\Theta(D\log D)`$.

**Calibration control.** A simplex of dimension $r$ has a normal fan containing the Boolean lattice on $r$ elements as the subposet of cones inside a single vertex cone. It supplies at least $`i(H)^r`$ diagrams for every $H$ at $`r+1`$ rows. In particular, taking $`r=\lceil D+\log_2\phi(P)\rceil`$ dominates the entire vector of counts at once. This last control changes dimension, so the comparison of raw vectors tests only charges monotone across dimensions. The calibrated ceiling itself is in the original dimension. The [separate smooth example](counts.md) controls flag and toric statistics without changing dimension.

## Verification and priority

[Diagrams.lean](Diagrams.lean) proves the joint carrier inequality, the row code, the antichain bound and the flag code for finite posets. The last proof takes a chain partition, a monotone bounded rank and flags extending chains as inputs. The carrier geometry, row labeling, Dilworth's theorem, normalization, logarithms, volume bound and convolution statements are outside the formal proof. The four axiom reports use `propext`, `Classical.choice` and `Quot.sound`. No numerical sampling is used in this argument.

```sh
d=programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-cost
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Diagrams.lean"
)
```

The [weak chain count](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-wall/flags.md) at `956855956ba62438e8c567841a136bcb8dd5faf2` uses a flag and thresholds for a single chain in an interval. The [earlier binary ceiling](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/full-reading/projection.md) at `5d05c21279c8f12e482f4054f6b169ffebb8042c` concerns particular forward rules. The [counting review](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `5aa35c204c8506f7b9f1e9c37dc2bd024b5a0a54` already handles the face lower bound and row recovery. The common-fan cost and the simultaneous poset test here are author deductions. Priorities and independent verification remain open. The missing implication is a charge for realizing specific incidences across prices that cannot be bounded by these numerical counts alone.
