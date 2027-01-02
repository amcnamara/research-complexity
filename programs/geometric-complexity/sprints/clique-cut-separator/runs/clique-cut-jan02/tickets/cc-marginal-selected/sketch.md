# Few affine readings of all bits per private lift

MARGINAL · [cover](../../../../../../OBLIGATIONS.md) · candidate under [the same signed promise](../../../../MODEL.md). In [the dense-row result](dense.md) direct inequalities read every bit but had no private variables. Here the whole private polyhedron, with unrestricted real choices, also gets a few arbitrary linear readings of the entire input. This permits [a shared switch that enters dense rows](#freely-chosen-switches).

## Result

Use the [selected-law quantifiers](dense.md#result). The entire vector $w$ shared across blocks is prescribed by linear statistics of **one** realizing measure per required input, plus an affine constant. It can include every true inclusion mass on unordered masks. Every other feasible vector is unrestricted. All forbidden inputs must exclude every vector.

Give each private block the decoded array and both raw fields on its arbitrary fixed graph of at most $`r^{2-\delta}`$ edges, $`0\lt\delta\le1`$ fixed. At each observed pattern the block is a polyhedron with arbitrary private real lift on these data and $w$, **also** using the values of $k$ fixed linear readings of all the raw bits. The readings can be different in every block, with arbitrary real coefficients. They enter affinely. Write $`s=\sum_j(1+s_j)`$ charging the block and its private inequalities. Put $`l=\lfloor r^{\delta/27}\rfloor`$. Then

```math
        k\le l^{1/4}\quad\Longrightarrow\quad
        s\ \ge\ \exp(\Omega(\sqrt l)).                             \qquad (1)
```

When each observed graph has a vertex cover of size at most $`l/32`$, one may instead take $`l=\lfloor r^{1/14}\rfloor`$. Both conclusions hold already for completeness on rigid arrays of one mass with support $`O(l^{24})`$. In particular each direct row allowed previously is one block with one such reading. Arbitrary direct equations are treated [below](#freely-chosen-switches). The previous proof gives better estimates when only those rows need dense observations.

One linear reading can distinguish all binary inputs numerically. This theorem charges the inequalities needed to use it. It would be false to infer that a block can choose a separate polyhedron at each possible value of such a reading.

## What must be reconstructed

Use the distribution and notation of [the carry box](band.md) at `73aa4d0703ab72403d488c88589d6e8a8882d4b9`. Write $`\widehat q=E(Kq+CZ)`$, with $`m=l/4+O(1)`$ old variable groups. The old signed measures $Q$ of [the comparison](dense.md#test-points-locations-and-scale) are indexed by disjoint pairs $x,y$ in $[m]$. Their images have loss $`-KL^2`$ on the old cut. Each reference edge has one common value or depends on **one** orientation bit $`x_i`$ only. This is because the orientation trades use disjoint groups and an extended pair reads at most one old pair. Choose the signed bits randomly as specified below, once per edge and possible value. Thus no encoding depends on $y$.

Apply [the matching placement](dense.md#test-points-locations-and-scale) to all observed graphs, assuming $`s\lt\exp(c\sqrt l)`$ for a sufficiently small positive constant $c$. In each block freeze the old groups associated with an observed vertex cover of size at most $`l/32`$ on the variable physical labels. We will also freeze some extra groups, in all at most $`l/16`$. Write $I$ for their indices, $J$ for the rest. Freeze disjoint $`x_I,y_I`$. Use the [common old columns](../cc-marginal-coupling/coupling.md#common-columns-for-one-private-lift) $`P_z`$ and [repairs](../cc-marginal-coupling/coupling.md#the-two-integral-repairs) $`R_0,R_1`$ with all hidden trades supported on $J$. Every observed edge has the same reference reading on all these points and on $Q$. This includes observed edges incident to a fixed label by singleton preservation. Copy the same observed bits everywhere.

For this block we will assign an **affine prediction** of its vector of $k$ raw readings on the old measures. At $Q$ this must equal the actual vector on the chosen binary input. At each positive comparison it suffices that the block accepts the prediction at the actual extended pair array and statistic vector. It need not be the vector of any one encoding. We prove acceptance by taking convex combinations of genuine rigid inputs at the fixed observed pattern. Crucially the prediction for each column can be used independently of $`x_J`$.

Here is the criterion for such averaging. Fix a positive comparison and take the convex hull of the mean reading vectors available by averaging calibrated rigid inputs with the desired average measure and observed bits. It is compact, since there are only finitely many inputs and each law used is unique. The predicted vector belongs if for **each** linear price direction there is such an average with price at most its predicted price, by separation. The direction can choose a different average. This proves simultaneous projected feasibility, including all equations. We use two disjoint edge sets.

* The edges $`\mathcal F`$ where the [rigid states](states.md) may change the pairs have fixed reference values throughout. Charge these by the affine-mean price rule below.
* The edges $G$ where the comparisons can change reference pairs use the [carry box](band.md#a-box-from-the-carries). No rigid calibration changes these readings from their individual comparison values. Their encodings can be chosen edge by edge independently of the rigid component.

Elsewhere keep constant encodings. Observed edges are always left untouched. The two price estimates therefore add for each direction.

## Correlation edges in every direction

Use the [compressed affine means](dense.md#the-cost-of-varying-only-the-correlation-edges) of width $`W=32l^4`$ on $`\mathcal F`$, sampling independently and uniformly from the reduced supports for the reference bits. Predict these bits unchanged throughout. Ignore observed edges in the price calculation, and allow only choices of the rigid construction missing the observed cover. There are at least $b/2$ such choices with $`b\ge l^6`$ since a cover label rules out at most three. Edges with fixed endpoints need no attention.

For one direction use minima over the **reduced reference supports** in the proof of [the simultaneous price inequality](dense.md#the-cost-of-varying-only-the-correlation-edges). The affine-mean cost still dominates those minima. The same proof, now with the remaining choices, fails with probability at most $`\exp(-\Omega(l^2))`$. It pays for a rigid average under the minimizing choice, at every positive comparison, using the actual full affine-mean distribution on the edges that may change.

Only $`r^{O(k)}`$ directions need be checked. First subdivide price space by comparisons of costs within each edge's reduced support. On each resulting cone the minima are linear. Subdivide again by comparison of the total excesses over minima under each allowed choice. Then both sides of [the price inequality (3)](dense.md#the-cost-of-varying-only-the-correlation-edges) are linear in the direction, whatever reference samples are drawn. Both subdivisions use polynomially many hyperplanes per stage, all fixed before sampling. For clarity, adding $n$ hyperplanes in dimension $k$ gives at most $`\sum_{i=0}^k\binom ni`$ full-dimensional regions by induction, since a new plane cuts at most the regions seen on that plane. Include coordinate planes for pointed cones. An extreme ray of a full-dimensional cone lies on $k-1$ independent bounding planes, so there are only $`r^{O(k)}`$ rays also after two stages. Check all rays and use continuity on shared boundaries. Zero-dimensional cases are immediate. This gives the simultaneous claim by a union bound.

## Which old groups to freeze for the remaining prices

Write $`a\gt0`$ for the absolute radius in [the band lemma](band.md#spacing-and-stability). On each **unobserved** edge $`e\in G`$, applying the $k$ readings to the centered coordinates of (1) in that lemma gives a fixed linear map $`A_e`$. For a price vector $\theta$ put

```math
        M_e(\theta)=\|A_e^\top\theta\|_1
                =\max_{\|v\|_\infty\le1}\langle\theta,A_ev\rangle .
```

At every comparison, the mean contribution plus any centered price between $`-aM_e`$ and $`aM_e`$ is available by averaging encodings. Every actual centered price has magnitude at most $`M_e`$. Use $`k\ge1`$ by padding a zero reading if necessary.

Form $`H=\lfloor l^{3/4}/128\rfloor`$ batches of protected edges. In each round take the union of images under the remaining $`A_e`$ of the corners of their unit boxes. In its span of dimension at most $k$ take a basis of maximum absolute determinant in any fixed coordinates. Remove the edges supplying its vectors as that batch. Stop if the span is zero. Each remaining image vector is a linear combination with coefficients of magnitude at most one, by replacing one basis vector at a time. Consequently in **each** full batch some edge has $`M_e\ge T/k`$, where $T$ is the maximum $`M_e`$ on all the finally unprotected edges. This is true in every direction. If the process stops early, $T=0$.

Freeze both old endpoint groups of each removed edge. This costs at most $`2Hk\le l/64`$ additional groups. Those edges keep their signed reference values throughout this block's comparisons. Although we predict their actual chosen bits, their unobserved encodings may vary to lower the price. The sets of protected and remaining unobserved edges are denoted by $P$ and $U$. This choice depends only on the reading maps and graph.

## Affine prediction on the moving edges

At each possible signed value of each edge in $G$, represent its affine-mean bit vector on at most $2W+1$ actual encodings in the carry band by dropping affine dependencies. Sample **with the convex weights**, independently across edges and distinct values. Write $`Z_e(0),Z_e(1)`$ for the resulting centered vectors of readings under the two orientations when there are two values. At a single value use the same sample for both. The vector maps can differ by block, but all use the very same sampled bits. The centered vectors have mean zero.

On observed and protected edges use the fixed signed bits. On the remaining edges start with the mean vector of the actual comparison value in the band, an affine function of that value. Add the constant sampled deviation if the signed value is constant. For a varying edge in group $i$ add

```math
                    Z_e(0)+\lambda_i(q)(Z_e(1)-Z_e(0)).           \qquad (2)
```

For the old measures take $`\lambda_i`$ to be the reading of the marker to negative literal edge minus its value in the old array $`H_{\rm base}-\Delta`$, divided by $B^{11}$. Here $`H_{\rm base}`$ denotes the universal old base array. The orientation trade $`E_{i,0}`$ uses the negative literal. Thus $`\lambda_i(Q)=x_i`$. In the common column it equals $`x_i`$ for frozen indices and differs from zero by $`O(B^{-5})`$ at a free index. This uses [formula (3)](../cc-marginal-coupling/coupling.md#common-columns-for-one-private-lift). On either repair it differs from $`x_i`$ by $`O(B^{-3})`$ by [formula (5)](../cc-marginal-coupling/coupling.md#the-two-integral-repairs). Frozen values remain exact. The bounds are uniform over columns. All predictions are affine on the comparisons, and at every signed example they are exact. No predicted bit on its own is imposed as a constraint.

## Paying simultaneously on the moving edges

Fix $x$ for the probability calculation. Suppress the price direction $\theta$ in $`M_e`$. Write $`z_e(\xi)=\langle\theta,Z_e(\xi)\rangle`$ for the reference deviation at an orientation, using the associated index. In the following estimates $\xi$ denotes either the full $x$ or its modification setting the free indices to zero. Write $`D=\sum_{e\in U}M_e`$. It suffices for both choices that

```math
 \sum_{e\in P}\max(0,z_e(x)+a M_e)
           +\sum_{e\in U} z_e(\xi)+aD/2\ \ge\ 0 .                 \qquad (3)
```

Indeed at a protected edge the savings against its prediction are at least the maximum shown, using the better of copying and the negative endpoint of the box. On $U$ one can save $aD$ against the affine means. The discrepancy in replacing (2) by the appropriate sampled deviation costs at most $`O(B^{-3})D\le aD/2`$ for large $l$. This proves the direction criterion on **all** the columns and repairs, without a union bound on their number.

For fixed direction, if $T=0$ the estimate is automatic. Otherwise in each of the $H$ batches choose a largest $`M_e`$. Since the centered price is mean zero and bounded in magnitude by $`M_e`$, the probability of $`z_e(x)\ge-a M_e/2`$ is at least $`p_0=a/(2+a)`$. Independently over batches, at least $`p_0H/2`$ successes occur except with probability $`\exp(-\Omega_a(H))`$. For example apply Markov to two to the negative success count, whose expectation is at most $`(1-p_0/2)^H`$. The protected sum on success pays at least

```math
                        V=a p_0 H T/(4k).
```

For either $\xi$ the independent centered prices on $U$ have sum of squared bounds at most $TD$. The probability that their sum falls below $`-aD/2-V`$ is at most

```math
                \exp\left(-\frac{(aD/2+V)^2}{2TD}\right)
                         \le\exp(-\Omega_a(H/k)).
```

This follows by bounding the exponential moment of a mean-zero variable in $`[-M,M]`$ by $`\cosh(tM)\le\exp(t^2M^2/2)`$ using the endpoint chord and the power series, then minimizing the exponential estimate. The last inequality uses just the cross term.

Again $`r^{O(k)}`$ predetermined directions suffice. Subdivide first by signs of every coordinate of $`A_e^\top\theta`$. On each cone $`M_e`$ is linear. Subdivide next at zeros of $`z_e(x)+aM_e`$ for all possible samples on each protected edge. There are only polynomially many such forms by the compressed supports. Equation (3) is linear on each final cone. The same ray argument applies. Since $`H/k=\Omega(\sqrt l)`$ and $`k\log r=o(\sqrt l)`$, the failure probability per block is $`\exp(-\Omega_a(\sqrt l))`$, including the correlation estimate.

## From predictions to a common accepted point

With $c$ small enough, for each fixed $x$ the probability some block fails the estimates is $o(1)$, uniformly. Average over the uniform disjoint pairs. There exists **one choice of the encoding tables** good in every block for a fraction $`1-o(1)`$ of the pairs. This is less demanding than success on every possible orientation at once. We use only the good pairs.

In any block and frozen pattern containing a good pair, every common column prediction has a private lift at the predicted readings, decoded pairs and prescribed vector by the direction criterion. Fix these lifts once. The prediction depends on the column, frozen pattern and encoding tables, independently of the unfrozen row. For each good pair, both repair predictions also pass. The affine identity [giving the strict slack comparison](../cc-marginal-coupling/coupling.md#the-two-integral-repairs) therefore holds with all these added readings. A separating inequality at a rejected signed point yields the same strict slack ratio $B^3$ on the common columns. By [the physical score and prefix argument](../cc-marginal-coupling/coupling.md#from-private-choices-to-physical-inequalities) the block rejects good pairs numbering at most

```math
             3^m\cdot 3(s_j+1)\rho^{-(m-l/16)},
                         \qquad \rho=3/2^{3/2}.
```

The sum over blocks misses a good pair under the assumed cost bound. Its real signed vector passes simultaneously, with exactly the actual input readings in every block. The old cut on it has negative loss. This proves (1).

## Freely chosen switches

Allow $b_0$ extra shared coordinates with **no** relation to a generating measure, even in dense direct inequalities. For fixed input and prescribed vector the projections to those coordinates are convex. Test every subfamily of at most $`b_0+1`$ blocks separately, with private copies of those coordinates. Helly's theorem gives equivalence. The inequalities and equations of each combined block read the union of the raw graphs and at most $`(b_0+1)k`$ affine readings. A direct row is one block with $k=1$ and no raw graph. With $q_0$ original blocks of size $s$ and the combined observations within the hypotheses, (1) gives

```math
                (1+s)(1+q_0)^{b_0+1}\ge\exp(\Omega(\sqrt l)).
```

For physical affine systems, eliminate private variables of equation-only blocks, yielding direct equations. Among all direct equations retain a basis for their raw bit coefficients and coefficients of the extra coordinates together, at most $`N+b_0`$ rows. Subtract their combinations from the remaining equations and put the residual equations on $w$ alone in one zero-reading block. This accounts for arbitrary free equations, even at unbounded statistic dimension. Only polynomial overhead is used for polynomially many extra coordinates.

In particular, take polynomially many polynomial-size one-edge blocks and arbitrary direct affine rows, all allowed to use the extra coordinates. With $`l=\lfloor r^{1/14}\rfloor`$, if $`b_0+1\le l^{1/4}`$ then unions use at most $`2(b_0+1)\le l/32`$ anchors for large $l$, and $`(b_0+1)\log r=o(\sqrt l)`$. This contradicts the last display. Therefore the number of unrestricted shared coordinates must be $`\Omega(r^{1/56})`$. This weaker exponent than in [the one-edge switching bound](thin.md#extra-unrestricted-shared-coordinates) pays for the additional dense rows. It concerns one polyhedron with a genuine common vector chosen separately on each required input. A disjunctive lift with freely shared scaled input copies pays outside that interface.

## Checks, comparison and limits

[sketch.py](sketch.py) uses two readings with one edge scaled by $`2^{50}`$. It checks maximum-determinant batches, both orientation choices and the linear tests on all candidate break rays in 16 samples, 38,292 tests in total. Forcing each edge to minimize one price instead makes (3) fail in that direction in every sample. [Sketch.lean](Sketch.lean) verifies affine interpolation on the repair identity, the price budget, success probability implication and squared tail calculation. Lean 4.19 at trust zero reports `propext`, `Classical.choice` and `Quot.sound`. The simultaneous argument and application to arbitrary private lifts are manual. These are author checks.

```sh
D=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-marginal-selected
python3 -B "$D/sketch.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Sketch.lean")
```

Compare [the global observation argument](../cc-adversary/slots.md) at `9cd78648e89e0183a125fb7d30eaf6f0ab508d8a` and [mixed changes and the canonical redesign](../cc-adversary-sharing/result.md) at `3678d171c5a2102aae677fbbe34890b9e9513b8b`. Here the raw readings may jointly span the entire input space, but different blocks must communicate through the prescribed statistics and the budgeted extra coordinates. The affine predictions concern only the calibrated comparisons. They assert nothing about the actual hidden law or other feasible vectors at a general input. I searched the shared index for observations, encoding carries and projected normals and used [the earlier source and snapshot comparisons](dense.md#conclusion-and-checks). Priority is open. Precision and generation time of the separator were unrestricted. The argument supplies no uniform construction and leaves the unrestricted price open.
