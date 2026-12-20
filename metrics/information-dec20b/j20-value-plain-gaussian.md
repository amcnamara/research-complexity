# Splitting the projection tests among finitely many record pairs loses the obstruction

**VALUE · j20-value-plain · 20 December 2026 · failed lower-bound mechanism.** [The decoder-only observation example](j20-value.md) at `25f91fea0` tested three different pairs of Gaussian projections on the **same** pair of latent indices. [The local record reduction](j20-value-plain-records.md) at `f1ee096ec` suggests using different pairs of indices in a finite table instead. The following dimension-uniform construction defeats this transfer even if the projection spaces have arbitrarily high dimension and are chosen freely.

## Interface and theorem

In the announced-pair problem, Alice sends a single advance message, Bob has no observation here and can make an arbitrary joint choice at two distinct positions, with unrestricted private and shared coins. The error is worst-input pair TV to the product target after averaging randomness. The baseline is constant. This note concerns a proposed **necessary condition on the auxiliary lottery**, not a conversion of arbitrary protocols.

Call the $m$ possible local record indices roles. For each unordered pair $`i,j`$ including equal indices, fix one pair of mutually orthogonal subspaces of a common finite-dimensional real Euclidean space $E$, with corresponding orthogonal projections $`P_{ij},Q_{ij}`$. Order the two ends once and use the reversed test when the order reverses. For a loop the two copies are still independent conditional on the branch. A pair may have trivial projections. Also specify $r$ unit root vectors $`h_a`$.

The benchmark uses one standard normal vector $Z$ in $E$ at both ends. Observe the two projections $`P_{ij}Z,Q_{ij}Z`$ and the signs of all the root coordinates $`\langle h_a,Z\rangle`$ at both ends. A **replacement** chooses one common lottery branch. Given that branch, the two ends independently sample vectors according to their own roles. The conditional distribution for each role is fixed before the partner is known. Each site is observed only through its own projection and its root signs.

**For every $`\epsilon\gt0`$, a lottery of size depending only on $`m,r,\epsilon`$ attains TV at most $`\epsilon`$ to every such pair law.** In particular any finite quantization of these observations is covered, even for the full matching vectors of `25f91fea0`. If separate tests of the entire one-site index are wanted, its marginal can also be approximated to that accuracy. The statement preserves no joint law across different pairs.

The key is to adjust each cross covariance separately. The same block would have to meet several incompatible corrections in the hidden-observation argument. The construction needs only boundedly many latent Gaussian coordinates. A final approximation makes the shared branch set finite.

## A finite-rank operator almost commuting with all projections

Fix a positive integer $L$. Let $`F_0`$ be the span of the root vectors. Make $`F_{s+1}`$ by adding to $`F_s`$ its images under all the projections. Thus

```math
\dim F_L\le r(1+m(m+1))^L .
```

Let $`D_s`$ project onto $`F_s\ominus F_{s-1}`$ for $`0\le s\le L`$, with $`F_{-1}=0`$. Put

```math
N=L+4m+6,\qquad A=\sum_{s=0}^{L-1}\frac{L-s}{N}D_s .
```

For each given projection $P$,

```math
\|AP-PA\|\le 2/N . \qquad (1)
```

Indeed the matrix of $P$ in the successive layers, including the remaining complement, only connects equal or adjacent layers, by the construction and self-adjointness. Its strictly upper and strictly lower parts each have norm at most one since each uses disjoint input and output layers. The differences of neighboring coefficients are $`1/N`$ or zero. The idea of almost commuting positive contractions is classical. Compare [Arveson 1977, Theorem 1](https://www.isibang.ac.in/~soumyashant/misc/collected-works-of-arveson/1970s/1977_Notes_on_extensions_of_Cstar_algebras.pdf#page=2). We need a rank estimate uniform in the ambient dimension as well as separate exact covariance cancellations.

## Simultaneous covariance correction

For each role $i$ let $`S_i`$ project onto

```math
F_L+P_{ii}F_L+Q_{ii}F_L .
```

This space is invariant under both loop projections by idempotence and orthogonality. Thus $`P_{ii}S_iQ_{ii}=0`$. Merely using $`F_L`$ need not do this, as seen by a tree edge crossing the final level.

Define a self-adjoint block operator $K$ on $`E^m`$. Begin with $A$ in every block and add $`(4m/N)S_i`$ to block $`i,i`$. For each $`i\le j`$ subtract $`P_{ij}A Q_{ij}`$ in block $`i,j`$ and its adjoint in block $`j,i`$. Apply both subtractions on a loop. Then

```math
P_{ij}K_{ij}Q_{ij}=0,\qquad K\succeq0,\qquad
K_{ii}\preceq(1-2/N)I. \qquad (2)
```

The first identity uses orthogonality. By (1) each subtraction has norm at most $`2/N`$, since $`PAQ=P(AQ-QA)`$. It and its adjoint are supported in $`F_L`$ as $A$ has range in $`F_{L-1}`$. With $`a_i=\|S_i x_i\|`$, the total correction by subtraction in the quadratic form is bounded in absolute value by

```math
(4/N)\left(\sum_i a_i\right)^2\le (4m/N)\sum_i a_i^2 .
```

The diagonal additions pay this amount, and the original constant block form is positive because it applies $A$ to the sum of the vectors. The diagonal upper bound follows from $`(L+4m+4)/N=1-2/N`$. The rank of $K$ is at most $`3m\dim F_L`$.

Take a centered shared Gaussian vector with covariance $K$, thus using at most this rank many independent standard normals. For role $i$ take its component and add independent centered Gaussian noise of covariance $`I-K_{ii}`$ at **each use**. Each resulting vector is standard normal. On a tested pair the cross covariance is $`K_{ij}`$ even for a loop, since the noises are fresh. Hence the two projected outputs are independent with their exact benchmark law.

## Include the root signs in the comparison

Let $`\alpha=(8m+12)/N`$, choosing $L$ large enough that $`\alpha\le1`$. For each ordered block including its transpose and any $`u\in F_1`$,

```math
\|(K_{ij}-I)u\|\le\alpha\|u\| . \qquad (3)
```

Indeed the difference for $A$ costs at most $`(4m+7)/N`$, the addition at most $`4m/N`$ and subtractions at most $`4/N`$.

On one pair realize the two standard vectors using isometries $`T_1,T_2`$ from $E$ into the space of Gaussian coefficients, so $`T_1^*T_2=K_{ij}`$. These refer to the two actual copies, including for a loop. A vector of coefficients defines a centered Gaussian scalar by inner product with a standard Gaussian. Write $`P=P_{ij},Q=Q_{ij},R=I-P-Q`$. Let $B$ project onto the orthogonal sum of the images of $`T_1 P`$ and $`T_2 Q`$. With $W$ an isometry to an extra orthogonal copy of the coefficient space, define

```math
T=T_1 P+T_2 Q+(I-B)T_1 R+W B T_1 R .
```

The last two terms preserve squared norm on the third summand by orthogonality. Hence $T$ is an isometry, giving an ideal standard vector with **identically matched** observed projections. For each unit root vector $h$, the vectors $`Ph,Qh,Rh`$ belong to $`F_1`$. Equation (3) gives

```math
\|(T_2-T_1)Qh\|^2\le 2\alpha,\qquad
\|BT_1Rh\|=\|QK_{ji}Rh\|\le\alpha .
```

The component along $`T_1 P`$ vanishes in the last equality. Thus $`\|(T-T_1)h\|\le\sqrt{2\alpha}+\sqrt2\alpha\le4\sqrt\alpha`$. Also $`\|(T_1-T_2)h\|\le\sqrt{2\alpha}`$. Two unit coefficient vectors give different signs with probability equal to their angle divided by the circle constant by planar rotational symmetry. This is at most half their chord length by concavity of sine on the first quadrant. A union bound costs at most $`5r\sqrt\alpha`$ in TV including both sites. Choose $L$ so this is below $`\epsilon/2`$.

## Finite support

Write the shared component at role $i$ as $`M_i G`$ with $G$ a standard normal of the stated bounded dimension. Each $`M_i`$ has operator norm at most one by (2). Approximate $G$ by a finite-valued $`\widehat G`$ with $`\mathbb E\|G-\widehat G\|\lt\epsilon/(2\sqrt N)`$. Truncation to a large cube followed by a fine grid suffices, with sizes depending only on dimension and tolerance. Rank zero uses one branch.

For two fixed values of the shared draw the relative entropy in nats between the corresponding noisy pair laws is at most $`(N/2)\|G-\widehat G\|^2`$ by the Gaussian shift formula, obtained by expanding the two quadratic log densities and using the noise lower bound in (2). Pinsker and averaging cost less than $`\epsilon/2`$ in TV. This holds prior to any projection, so the same finite lottery works for every pair and every one-site marginal. Applying any finite endpoint quantizations preserves the estimate.

## Exact checks and scope

[Python](j20-value-plain-gaussian.py), run with `python3.13 -B metrics/information-dec20b/j20-value-plain-gaussian.py`, uses rational elimination on the three tree matchings assigned to two, three or four roles. It checks positivity of the common covariance and noise margin, root bounds and 3,864 entries of the projected cross covariances. The respective common ranks are 41, 61 and 39. The control needs the loop enlargement above at the cutoff. It checks small depths, not the asymptotic sign error. [Lean](j20-value-plain-gaussian.lean) checks the block quadratic estimate and the final scalar bound for orthogonal replacement. In project Mathlib, `--trust=0 -DwarningAsError=true` prints only `propext`, `Classical.choice` and `Quot.sound` for both statements. The operator, Gaussian and approximation arguments remain by hand. Author checks only, priority open.

The result excludes a family of projected-law obstructions for a bounded set of record roles. Applying it requires each unordered pair to use a single pair of orthogonal linear projections. It says nothing about arbitrary nonlinear tests of the underlying vectors, extra information constraints on how a role is selected, or unboundedly many roles. No finite-support theorem for arbitrary joint decoders follows.
