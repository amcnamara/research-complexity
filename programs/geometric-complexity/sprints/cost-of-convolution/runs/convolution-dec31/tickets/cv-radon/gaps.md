# Relative incidence data with the exact original price

**RADON · Candidate structural comparison.** No numerical endpoint of the target is required in this test. It does require the full sets of directions on which specified top and bottom labels can coexist, and equality of relative changes in the two factors there. With a single extra comparison in both orientations, the minimum joint price is **exactly** $`V(C_n)`$. Keeping only whether faces meet in each factor costs $`\Theta(D)`$ under the same calibration and a full-dimensional positive image. This separates the two tests by at least a logarithmic factor. The unrestricted lower bound remains at the earlier order.

## Observations and cost

Use $`n\ge2`$, $`D=n(n+1)/2`$ and the labels $`p_i`$ of [the width argument](widths.md), one for every binary word $i$. Charge one pair of lifts of nonempty polytopes $R,Q$ fixed before all real objectives. Count the total weak inequalities, with free affine equations, arbitrary real affine images and arbitrary fibers. Both bodies and lifts may be redesigned. Require $R$ to have dimension $D$, which is necessary for the original pair since zero, the singletons and the two-bit labels affinely span. Write $`V(C_n)`$ for the minimum combined count under $`R=C_n+Q`$.

For distinct labels $i,j$ let

```math
 N_{ij}=\{u:(p_i-p_z)\cdot u\ge0,\ (p_z-p_j)\cdot u\ge0
              \ \text{for every label }z\}.
```

Use the closed cones including every tie. For a body $K$ put $`g_K(x,y)=h_K(x)+h_K(y)-h_K(x+y)`$. This gap is nonnegative and vanishes precisely when $`F_K(x)\cap F_K(y)\ne\varnothing`$, by summing the two deficits. Consider the following requirements.

1. For every $`i\ne j`$ and every $`x,y\in N_{ij}`$, require $`g_R(x,y)=g_Q(x,y)`$.
2. With $`e_{12}`$ the unit pair coordinate and $`e_1`$ the first singleton, take $`s=4e_{12}+e_1`$, $`t=4e_{12}-e_1`$. Require
   $`g_R(s,t)=g_Q(s,t)`$ and $`g_R(-s,-t)\gt g_Q(-s,-t)`$.

The first requirement concerns the **whole projected intervals**. If $`J_K(x)`$ denotes the closed projection onto price $x$, it is equivalent to the Minkowski interval equality

```math
 J_R(x)+J_R(y)+J_Q(x+y)=J_Q(x)+J_Q(y)+J_R(x+y)
 \qquad(x,y\in N_{ij}). \qquad (11)
```

The right ends express the displayed gaps, and the left ends use the reverse pair in $`N_{ji}`$. This does not assume any endpoint of $`C_n`$. It also does not make relative equality computable for free.

## Exact price theorem

**Claim.** The requirements hold if and only if

```math
 R=Q+d+\alpha C_n\qquad\text{for some }d\in\mathbb R^D,\quad\alpha\gt0.
 \qquad (12)
```

Translation and common positive rescaling of visible coordinates preserve the two inequality counts. Thus the minimum is $`V(C_n)`$, with no additive or multiplicative loss, and the same conclusion about the minimum relative to the original sum test holds if both lifts are required to be bounded.

**First step, one cone.** Write $`f=h_R-h_Q`$. All $`N_{ij}`$ have nonempty interior. Indeed the [three-label exposure](widths.md#why-an-actual-convex-body-with-these-widths-is-rigid) gives a two-way top tie containing $i$ with unique bottom $j$. A small perturbation toward $i$ breaks just the required tie, preserving strict inequalities to all other competitors. Choose $w$ in the interior avoiding the finitely many tie hyperplanes of distinct vertices of each visible factor. For any $`x\in N_{ij}`$, the first requirement gives

```math
 f(w+\epsilon x)=f(w)+\epsilon f(x)\quad(\epsilon\gt0).
```

At sufficiently small positive $`\epsilon`$ both supports on the left are given by the same two vertices as at $w$. It follows that $`f(x)=d_{ij}\cdot x`$ for a single vector $`d_{ij}`$ throughout the closed cone. No convexity of $f$ is assumed. Linearity there conversely implies the first requirement.

Equivalently, the first requirement is purely a family of translation tests. Put

```math
 B_{ij}=\mathrm{cone}\{p_z-p_i,\ p_j-p_z:z\text{ a label}\}.
```

For each ordered pair one must have $`R+B_{ij}=d_{ij}+Q+B_{ij}`$ for some vector allowed to depend on that ordered pair. Indeed $`B_{ij}`$ is a closed finitely generated cone. Its support is zero on $`N_{ij}`$ and infinite off it. The sums are closed and convex, so separation proves the equivalence. The translations are unique because the price cones have interior. These cones serve as tests only. They are not additional free summands of the compact pair.

**Second step, joint constraints.** For distinct $i,k,j$, the cones $`N_{ij},N_{kj}`$ meet along a relatively open piece of $`(p_i-p_k)^\perp`$. The same three-label exposure gives strict inequalities against every other competitor there, stable under perturbations in this hyperplane. Agreement of the two linear forms on that piece implies

```math
 d_{ij}-d_{kj}\in\mathbb R(p_i-p_k).
```

Reversing signs gives $`d_{ij}-d_{il}\in\mathbb R(p_l-p_j)`$ for distinct $i,j,l$. The [triangle and rectangle argument](widths.md#why-an-actual-convex-body-with-these-widths-is-rigid) uses only nonparallel chords and these proportionalities. It works for **arbitrary signed coefficients**. Each triangle forces one coefficient throughout its row or column. Comparing the two orders of taking differences on four distinct labels makes each family of coefficients constant. The common translation follows by connectivity off the diagonal. Therefore

```math
 d_{ij}=d+\alpha p_i-\beta p_j,\qquad
 f(x)=d\cdot x+\alpha h_{C_n}(x)+\beta h_{C_n}(-x)
 \qquad(\alpha,\beta\in\mathbb R). \qquad (13)
```

For the second equality, the cones cover the entire price space, including zero. This proves a signed version of the width rigidity step with no assumption about actual widths.

**Third step, calibration.** On the first two bits the three scores at $s,t,s+t$ are

| Bits | $s$ | $t$ | $s+t$ |
|---|---|---|---|
| $00$ or $01$ | $0$ | $0$ | $0$ |
| $10$ | $1$ | $-1$ | $0$ |
| $11$ | $5$ | $3$ | $8$ |

All remaining bits are free. The gap of $`C_n`$ at the forward pair is zero, and at the reverse pair it is one. By (13), subtracting the gaps of the two factors gives $`\beta`$ forward and $`\alpha`$ in reverse. Hence the second requirement fixes $`\beta=0`$ and $`\alpha\gt0`$. Support additivity and separation yield (12). Conversely (12) gives the first requirement because all prices in $`N_{ij}`$ have $`p_i`$ as a common maximizing point. The table gives the second. If the reverse gap difference is prescribed to be one, even the scaling ambiguity disappears.

## What is lost by keeping only common contacts?

Weaken requirement 1 to coincidence of the predicates $`g_R=0`$ and $`g_Q=0`$ on the same tests. One can even ask for coincidence of nonemptiness of the intersection of the whole exposed faces for **every finite list** in a cone. The exact test implies this version by successive addition within a cone and nonnegativity of the gaps. Retain requirement 2 unchanged.

Take the coordinate simplex $`K=\mathrm{conv}\{0,e_1,\ldots,e_D\}`$, indexing **all** coordinate axes, and $R=2K$, $Q=K$. The two lifts cost $`2(D+1)`$ rows together. All simultaneous intersection tests agree by homothety, even across cones. The gap difference is the gap of $K$. Its supports at $s,t,s+t$ are $4,4,8$, and at the negatives $0,1,0$. Thus even the unit calibration passes. Yet the two positive singleton prices $`e_1,e_2`$ lie in a common cone with top label $11$ and bottom label $00$ on these bits. Their gap difference is one, violating requirement 1. Conversely every full-dimensional positive image needs at least $D$ rows since its affine map factors through its slacks by boundedness. This proves the claimed order for the weaker test.

For the exact test, the [confirmed counting bound](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79` gives $`\Omega(D\log D)`$ on the positive side alone. The order separation uses the earlier lower bound. No new bound above it is obtained.

## Scope of the implication

The test replaces unknown target endpoint values with all ordered extremal **domains** and exact metric comparisons of the same two bodies. The index set has $`2^n(2^n-1)`$ pairs, each with inequalities against every label when literally listed. These predicates are universal mathematical conditions on the witness. Their expansion is not a lower bound on the inequalities of that witness. In particular (12) leaves open a superpolynomial bound for satisfying them together after arbitrary redesign. No finite test set, reconstruction, or efficient test of the domains is asserted.

The [earlier secondary-price example](../../../../../simultaneous-linear-queries/runs/queries-dec31/tickets/slq-heights/heights.md) at `6b848ff488c5466861bec3f0c42171743ec38d29` already used a subadditivity gap to reject a summand. The use of edge dependences is classical as discussed in [widths.md](widths.md). The comparison here uses all ordered pairs, signed relative translations, and the additional calibration. The [global witness control](../../../../../../GLN.md#a-six-point-control-against-reconstruction-by-spectra) motivates asking which information on joint incidences is retained. It is not an input to this proof.

[Lean](Rigidity.lean) checks the local scalar cancellation `coneValue` and signed propagation `signedScales` using the same general lemma as the segment version `commonScales`. Use the [width replay](widths.md#verification-boundary). The printed axioms are `propext`, `Classical.choice` and `Quot.sound`. Realization and dimension of the cones, the support and separation arguments, calibration and row costs are hand proofs. Independent review and priority remain open.
