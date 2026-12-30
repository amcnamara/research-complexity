# Geometry · Quadratically many bits of location information at positive tolerance

**Supervisor candidate for [cover and slack](../../../../../OBLIGATIONS.md), 30 December 2026.** Main evidence at `c2bd3aac4a38a22a45be0fc449674805487c8973`. The [earlier join](2026-12-30-062327-disjoint-fibers.md) gives disjoint negative faces at identical target winners. The [metric estimate](2026-12-30-063827-fiber-width.md) permits a different high-rank projector for every cluster. This argument trades that generality for a quadratic exponent. It uses [COVER's two-point test](../tickets/tied-parity-cost/locations.md) at the stated pin. The change is to force large displacements on a positive fraction of the observed coordinates, then retain that information under error.

## Statement and units

Write $`D_i=i(i+1)/2`$, $`n=q+m+1`$ with $`q,m=\Theta(n)`$. Take a fixed partition of the bits into $`q`$ groups, and let $`E`$ be the copy of $`C_q`$ with equality within groups. Fix the exposed join from [REUSE](../tickets/wall-reversals/common.md) at `5db491d41715f366ace6b3a2d2549f4790895f11`. It has one part $`E`$ and another part affinely isomorphic to $`C_m`$. A linear height $`z`$ and base readout $`\beta`$ vanish on $`E`$ and give height one and the binary singles and pair products on the other part. Call its exposing price $`w_0`$.

Fix $`A\gt0`$. Let $`C_n+Q=R`$ be any exact sum of nonempty real polytopes with a lift of $`R`$ using $`b\le n^A`$ inequalities. Allow arbitrary equations, unbounded fibers, and arbitrary redesign of the pair. Use [the same list](2026-12-30-062327-disjoint-fibers.md#two-parts-of-a-join) of disjoint faces of $`Q`$ over projected vertices orthogonal to $`\mathrm{span}(E-E)`$. Retain only whole fibers that lie in $`F_Q(w_0)`$ and are exposed by some price exposing exactly $`E`$ on the target. The values of $`(z,\beta)`$ are constant per fiber. Let $`\mathcal Y`$ be the set of their $`\beta`$ values, with duplicates removed.

For some $`c_A\gt0`$, suppose $`\mathcal Y`$ is covered by the Euclidean neighborhoods of radius $`c_A/(\log_2 n)^{22}`$ of $`J`$ affine spaces, each of dimension at most $`p`$. The spaces may depend on the pair and have unrelated directions. Then

```math
 p+\log_2 J=\Omega(m^2). \qquad (1)
```

The claim also holds if distances are measured in the cut coordinates on $`m+1`$ labels defined in the metric estimate. In particular at least $`2^{\Omega(m^2)}`$ locations have pairwise distances greater than the displayed radius. Take a maximal separated subset and use its balls as a cover with $`p=0`$. Every location still carries a residual positive face $`E+F`$ with the original lift budget and $`\dim F\ge D_q-O(q\log q\log\log q)`$ by the earlier join and its one-space premise. That last dimension estimate is unnecessary for (1).

The point here is a tolerance in the measured coordinates. Distinct vertices of a real projection need have no specified separation. Our argument uses the numerical slack on one positive lift to force detectable changes. An unrestricted negative term can have large diameter. The conclusion alone gives no bound above counting order on either inequality budget.

## Real displacements on a binary face

We first give a variant of [COVER's displacement lemma](../tickets/tied-parity-cost/spread.md). We can spend many more coordinates per input here. This allows a quantitative threshold and an elementary proof.

Let $`g=\lceil C_A\log_2 n\rceil`$, for a sufficiently large fixed constant to be chosen, and $`r=g(g+1)/2`$. Start with $`r`$ binary coordinates. Using $`n^{o(1)}`$ further bits and homogeneous linear equations, every binary input extends. For **every real solution** with an input coordinate of magnitude at least $`\tau\gt0`$, at least a fraction $`1/256`$ of the final coordinates have magnitude at least $`\tau/r^{10}`$. The equations are fixed independently of $`\tau`$.

Here is one step. The current list has length $`l`$ and at least a fraction $`1/K`$ of its coordinates have magnitude at least $`a\gt0`$, where $`256\lt K\le l`$ is integral. Draw $`l^3`$ independent rows. Each row takes $`K`$ independent uniform indices, with replacement, and independently includes each occurrence with probability one half in an ordinary sum. For any fixed vector as above, a row has absolute sum at least $`a/2`$ with probability at least $`(1-e^{-1})/2`$. Indeed with probability at least $`1-e^{-1}`$ it samples a large coordinate. Condition on the sampled indices and all inclusion choices except the first such occurrence. The two possible sums differ by at least $`a`$.

One choice of rows works simultaneously for all these vectors, with at least $`1/8`$ of rows successful. Scale to $`a=1`$. Among all possible rows there are at most $`(l+1)^K`$ forms. Whether each reaches absolute value $`1/2`$ is fixed by signs, including zeros, at twice that many affine hyperplanes. In dimension $`d`$ the number of such patterns for $`H`$ hyperplanes is at most

```math
 B(H,d)=\sum_{j=0}^{\min(H,d)} 2^j\binom Hj.
```

Indeed adding a hyperplane creates at most two extra patterns per cell of the induced arrangement on it. Each old sign region is relatively open and convex, so only a region cut through its relative interior and not contained in the hyperplane can split. Constant and redundant forms cause no increase. The recurrence gives the bound. Here the log count is $`O(l^2\log l)`$. For one representative per possible pattern satisfying the density hypothesis, the independent bounded-sum tail is at most $`\exp(-c l^3)`$ for falling below an eighth. A union bound works for large $`l`$, since the starting $`r`$ grows.

For each row equate its sum to the binary place-value sum of $`s=\lceil\log_2(K+1)\rceil`$ fresh bits. Every binary input extends as the sum is in $`[0,K]`$. For any real solution a successful row has some new coordinate of magnitude at least $`a/(4K)`$, since the place values sum to $`2^s-1\le2K`$. Use these new bits as the next list with parameters $`l'=s l^3`$ and $`K'=8s`$.

Start with $`l=K=r`$ and stop as soon as $`K\le256`$. While continuing, $`K'\le K^{7/8}`$ and $`4K\le K^{5/4}`$, so the product of the losses is at most $`r^{10}`$. For the first inequality use $`8(\log_2 K+2)\le K^{7/8}`$ from $`256`$ onward by monotonicity of the ratio. There are $`O(\log\log r)`$ steps with $`l'\le l^4`$. The total length is at most $`\exp((\log r)^{O(1)})=n^{o(1)}`$. This proves the assertion. Make $`u=\lfloor m/4\rfloor`$ distinct output bits $`Y_j`$ by repeating entries of the last list with multiplicities differing by at most one, with equality constraints. At least a fraction $`1/512`$ then meet the threshold for large $`n`$.

## Many choices inside one fixed join

On the $`m`$ base bits take $`t=\lfloor m/4\rfloor`$ selectors $`s_i`$ and the $`u`$ outputs above, with another $`u`$ bits $`Z_j`$. Take as the input $`X`$ the list of $`g`$ bits and all their products in **separate bit positions**, $`r`$ in all. This and the remaining intermediate bits fit since $`t+2u\le3m/4`$. Pin any unused bit to zero. Each product bit $`c=ab`$ is enforced by the zero set of the nonnegative binary penalty $`ab-2ac-2bc+3c`$. Enforce exactly one selector and all homogeneous equations by zero squared residuals. Enforce $`Z_j\le Y_j`$ by $`Z_j(1-Y_j)`$. All penalties are quadratic on bits, hence affine on the base display. Set all of them to zero by a single exposure.

For **every** array $`\sigma\in\{0,1\}^{t\times u}`$, refine by minimizing

```math
 \sum_{i,j}s_i\big[\sigma_{ij}(Y_j-Z_j)+(1-\sigma_{ij})Z_j\big].
```

The terms are nonnegative after the first exposure and the minimum is zero. All input words still occur with any active selector. Denote by $`X_i,Y_{ij},Z_{ij}`$ the base pair coordinates multiplying the indicated bits by $`s_i`$. With selector $`i`$ active, $`X_i=X`$ and all other input slots vanish. On this face, $`Z_{ij}=\sigma_{ij}Y_{ij}`$, and all homogeneous list equations, multiplied by the same selector, hold for the corresponding slot coordinates. These equalities hold first on vertices and then on the entire linear span. They involve only linear readings of the original base chart. In particular they hold on differences. All $`2tu`$ readings of $`Y,Z`$ are distinct coordinate positions.

Use these refinements on the joined face, keeping $`E`$ tied. For an affine base score, extend its linear part by $`\beta`$ and add its constant times $`z`$, after normalizing its best value on the current base face to zero. Each successive refinement can be implemented on the original polytopes by taking sufficiently small positive steps, keeping strict losers out by finiteness. The resulting target face $`S_\sigma`$ consists of the hull of the surviving base and $`E`$. Use a generic exposing price $`w_\sigma`$ for this face still refining $`w_0`$ on $`Q`$. All differences on $`F_Q(w_\sigma)`$ then lie in $`\mathrm{span}(S_\sigma-S_\sigma)`$, by avoiding the finitely many proper hyperplanes of vertex differences outside that span in its orthogonal complement. Thus all the slot equations apply to these negative differences, since the readings on $`E`$ vanish.

## A quantitative version of the two-point test

For each $`I\subseteq[g]`$ take the functional $`\eta_I`$ with single weights one on $`I`$, pair weights minus two within $`I`$, and all other weights zero. On a word supported on $`T`$, $`1-\eta_I(X)=(1-|I\cap T|)^2`$. Test each menu of $`t`$ rows by refining $`w_\sigma`$ with the functional

```math
 L=\sum_i\eta_{I_i}(X_i)-z.
```

It has target maximum zero on $`S_\sigma`$ because $`E`$ is present. Use one step size $`\epsilon\gt0`$ for all these finitely many menus, preserving the strict losses on both sides. Choose one point of the listed negative fibers winning at each menu. This is possible because one can refine further toward exactly $`E`$ by minimizing $`z`$, then remove projected ties with a generic price constant on $`E`$. All previous strict losses persist. The whole winning fiber belongs to $`F_Q(w_\sigma)`$ and maximizes $`L`$ there.

A fixed point $`v\in F_Q(w_\sigma)`$ can serve every menu at which its deficit on $`L`$ in this face is at most one. For **each slot**, the rows occurring in such menus have nonnegative rank at most $`b+1`$ in the single-slot matrix

```math
 M(I,T)=1+(1-|I\cap T|)^2.                                      \qquad (2)
```

Indeed fix one surviving base word for each slot and $`T`$, then a single feasible preimage in the positive lift after adding $`v`$. Keep these preimages across all rows, reusing them on duplicate sums. At the menu price the positive slack divided by $`\epsilon`$ is $`(1-|I_i\cap T|)^2`$ plus the same nonnegative deficit of $`v`$ throughout that row. Before the perturbation both points win. By LP duality the exact scaled slacks have a common nonnegative factorization with $`b`$ factors using the lifted column slacks. Equality terms vanish. Add a single factor for the nonnegative row correction to bring each deficit to one. Choose a realizing menu for each local row. This proves the rank assertion, including with free equations and unbounded fibers.

By [Braun, Fiorini, Pokutta and Steurer, v3, Theorem 5(i), p. 16](https://arxiv.org/pdf/1204.0957v3#page=16), (2) has nonnegative rank $`\rho\ge2^{c g}`$ for an absolute $`c\gt0`$, because disjoint and singleton intersections have entries two and one. Choose $`C_A`$ large enough that $`2g(b+1)/\rho\le1/8`$ for large $`n`$. Use the [row selection argument](../tickets/tied-parity-cost/locations.md#why-some-two-points-must-differ-in-many-slots). For the rank $`f(H)`$ on row set $`H`$, maximize $`f(H)^g/|H|`$ over nonempty sets. Comparing with all $`2^g`$ rows gives $`f(H)\ge\rho/2`$. Removing a subfamily of rank at most $`b+1`$ leaves rank at least $`f(H)-(b+1)`$ by stacking. By maximality its removed fraction is at most $`1-(1-(b+1)/f(H))^g\le1/8`$.

Fix one of the chosen points $`v_0`$. Some other chosen point differs from it by at least

```math
 \tau=1/(4tr)
```

in maximum norm in at least $`t/2`$ of the $`X_i`$ slots. Otherwise group points by the set $`B`$ of slots reaching that threshold. Draw the menu independently uniformly from $`H`$ in each slot. For each nonempty group condition on the rows in $`B`$. Choose a point in this group maximizing the terms of $`L`$ on $`B`$ together with the full $`-z`$. On each outside slot any two members have distance at most $`2\tau`$ in maximum norm. Hence this one representative loses at most $`4rt\tau=1`$ at every menu whose chosen point is in the group. The fixed-point rank assertion bounds the conditional probability of the group by $`(1/8)^{t-|B|}`$, since each outside row must come from its own small subfamily. The sum over all $`|B|\lt t/2`$ is at most $`2^t(1/8)^{t/2}\lt1`$, a contradiction.

Consequently for every $`\sigma`$ there is a difference $`v`$ of two locations in $`\mathcal Y`$ with $`Z_{ij}(v)=\sigma_{ij}Y_{ij}(v)`$ everywhere and

```math
 |Y_{ij}(v)|\ge \tau/r^{10}=4\theta
 \quad\text{on at least }\gamma M\text{ positions},\quad
 M=tu,\quad\gamma=1/1024,\quad\theta=1/(16tr^{11}).
```

Here the functions of a base location are the coordinate readings just defined. The real-solution guarantee is essential. Differences of fractional points in the negative face need not be differences of binary generators.

## From measured displacements to many locations

Allow distance $`W=\theta\sqrt{\gamma M}/16`$ to the listed spaces. Since $`t=u`$ and $`r=O_A(\log^2 n)`$, this suffices for the radius in (1). If two locations are approximated in specified spaces, their approximating difference belongs to an affine space of dimension at most $`2p`$. Its error in the combined $`Y,Z`$ readings has norm at most $`2W`$, because all the coordinates are distinct. In cut units one can instead use *exact* single-bit entries in reconstructing each pair product as half the sum of its two singles minus half the cut entry. This adds at most $`m`$ free dimensions for the single differences. The error from the remaining pair entries is at most $`W`$. Thus in both cases the approximating readings lie in a fixed affine space of dimension at most $`2p+m`$ for the ordered pair of spaces.

For an approximating difference mark positions with $`|\widetilde Y_{ij}|\gt3\theta`$ and predict a one there if $`|\widetilde Z_{ij}|\gt\theta`$. At most $`\gamma M/64`$ positions have error at least $`\theta`$ in either reading, by the squared norm bound. Elsewhere all positions with $`|Y_{ij}|\ge4\theta`$ are marked. On a good marked position, if $`\sigma_{ij}=0`$ then $`Z_{ij}=0`$ and $`|\widetilde Z_{ij}|\lt\theta`$. On every good marked position $`|Y_{ij}|\gt2\theta`$ and a true one implies $`|\widetilde Z_{ij}|\gt\theta`$.

For a fixed pair of spaces, marking and prediction use the signs of at most $`4M`$ affine forms (the two marking thresholds and $`\widetilde Z_{ij}\pm\theta`$). Hence at most $`B(4M,2p+m)`$ patterns occur. Keep only patterns marking at least $`\gamma M/2`$ places. A uniform array $`\sigma`$ disagrees with a fixed such prediction on at most $`\gamma M/64`$ of those places with probability at most $`2^{-c_0 M}`$ for an absolute $`c_0\gt0`$, by the independent fair-bit lower tail. Every array has at least one qualifying prediction by the preceding argument. Consequently

```math
 1\le J^2 B(4M,2p+m)\, 2^{-c_0 M}.
```

For sufficiently small fixed $`\delta\gt0`$, if $`p\le\delta M`$, the binomial bound gives $`\log_2 B(4M,2p+m)\le c_0 M/2`$ for all large $`m`$. Indeed with $`d=2p+m\le3\delta M`$, bound $`B`$ by $`2^d(4\mathrm e M/d)^d`$. This proves (1).

**Dependencies and limit.** The repeated row selection, conditioning on the exceptional slots, and information from two negative optimizers are due here to [COVER](../tickets/tied-parity-cost/locations.md). The local table uses the published fixed-shift theorem in place of any graph preprint. The quantitative threshold uses real equations on a small input, additional ordinary product bits and a single exposure valid for each entire family of menus. All choices are existential. No extraction algorithm, uniformity, or objective bit bound is claimed. The [path control](../tickets/tied-parity-cost/example.md) realizes large *counts* with linear lifts on a different projected target. Even a cube can carry a constant-distance exponential packing. An inequality argument must exploit how one lift realizes the residual sums. These are hand arguments. Priority and independent verification of the combined bound remain open.
