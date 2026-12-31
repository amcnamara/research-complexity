# Exact moves through shared predecessors

For the smaller [apex-wall requirement](sections.md), the following are equivalent.

1. The exposed direction of the apex edge occurs at every generic price of every simple apex wall, using all physical maxima.
2. The pyramid $K$ is a Minkowski summand of $`P+C`$, where $P$ is the sum of the maximum-wire polytopes **once each** and $C$ is the ordinary base in the height-zero hyperplane.
3. At every vertex of $P$, either one upward move with a possibly fractional base point is feasible, or all downward moves with simultaneously exposed base vertices are feasible.

The third condition uses actual unit moves. For conic combinations of predecessor rows one can require **all** base vertices on the downward side. Their usable lengths may be exponentially small. Neither version by itself gives the requested gate lower bound.

## Domain and derivation

Let $`k=b-1`$, $`N=1+k+\binom k2`$, $`e=(1,0)`$, $`c_x=(0,p_k(x))`$, $`H_x=e-c_x`$, $`C=\mathrm{conv}\{c_x\}`$ and $`K=\mathrm{conv}(\{e\}\cup C)`$. Use the exact projected graph model of [the section argument](sections.md#quantitative-statement). At a wire take the convex hull of its formal slopes. A sum gives a Minkowski sum, a maximum the hull of a union. The tested direction space at a price $w$ equals the direction space of $`P^w`$, the face maximizing $w$ in $P$. This holds with repeated inputs and arbitrary sharing. Put

```math
 X=\{w:\langle e,w\rangle\ge h_C(w)\},\qquad E_x=\{w\in X:\langle H_x,w\rangle=0\}.
```

Use $`h_D`$ for the support function of a polytope $D$. Condition 1 implies that for **every** $`w\in E_x`$ there are $`q,q+H_x\in P^w`$. At a generic relative interior point, $`P^w`$ is a nontrivial segment parallel to $`H_x`$. Both endpoints are integral and the first coordinate of $`H_x`$ is one. The segment contains a unit copy. Pass to any limit in the closed wall using compactness, or the finite list of faces. No genericity at a multiple contact is needed.

Write $`U_p`$ for the open cone of prices uniquely exposing a vertex $p$ of $P$. It cannot meet the boundary of $X$, by the unit copies just proved. By connectedness it is entirely inside the interior of $X$ (call $p$ high) or entirely outside $X$ (low). Say that $c$ is **coexposed** with $p$ if some price in $`U_p`$ uniquely exposes $c$ on $C$. In this definition $c$ is a vertex. Here are the two alternatives in condition 3.

```math
 \begin{aligned}
 \text{low}\quad &p+e-d\in P\quad\text{for some }d\in C,\\[0pt]
 \text{high}\quad &p-e+c\in P\quad\text{for every }c\text{ coexposed with }p.
 \end{aligned}                                                               \qquad (1)
```

**Low.** Take $`w_0\in U_p`$. We show $`p+e\in P+C`$ by testing an arbitrary price $w$. If $`w\notin\mathrm{int}\,X`$, the support inequality is immediate. Otherwise the segment from $`w_0`$ to $w$ meets the boundary at $`w_s=(1-s)w_0+sw`$ with $`0\lt s\lt1`$. Take an active base vertex $d$ there, and $`q,q+e-d\in P^{w_s}`$. The linear form $`q-p`$ is nonpositive at $`w_0`$ and nonnegative at $`w_s`$, hence nonnegative at $w$. Thus

```math
 \langle p+e,w\rangle \le \langle q+e-d,w\rangle+\langle d,w\rangle\le h_P(w)+h_C(w).
```

The resulting membership gives **one** $d$ for the move, although the intermediate active base vertex could vary with $w$.

**High.** Fix a coexposed $c$ and use a common exposing $`w_0`$. Test $`p-e+c`$ at any $w$. Only $`\langle c-e,w\rangle\gt0`$ needs proof. Take the boundary crossing and $`q,q+e-d`$ as above. Now both $`q+e-d-p`$ and $`d-c`$ are nonpositive at $`w_0`$ and nonnegative at $`w_s`$, hence nonnegative at $w$. Consequently $`\langle p-e+c,w\rangle\le\langle q,w\rangle\le h_P(w)`$. This proves (1). Coexposure is used specifically in the initial sign of $`d-c`$.

**Exact summand.** Put $`Q=P\cap(P+C-e)`$. Then $`Q+K\subseteq P+C`$ by the two defining inclusions and convexity. Every vertex of $`P+C`$ is $`p+c`$ for a coexposed pair, by unique exposure. Under the first alternative $`p\in Q`$. Under the second $`p-e+c\in Q`$. Either gives $`p+c\in Q+K`$. Hence

```math
                              P+C=Q+K .                                         \qquad (2)
```

Conversely, if $K$ is any summand, take faces at a simple apex wall. The face of $C$ is a singleton while the face of $K$ contains the apex edge. This gives condition 1. In (2) the remainder is automatically a lattice polytope, since a generic exposure of each remainder vertex expresses it as the difference of two lattice vertices. This is an identity of polytopes. Neither $C$ nor $Q$ comes with a cheap graph. The extra base in (2) supplies the base directions that are absent from the test.

## Exact load accounting

For a vertex $p$ fix one consistent trace at an exposing price in $`U_p`$. Each maximum has a unique exposed slope because their sum does. Ties between identical winning slopes cause no problem. Use the chosen winning slope at every wire and add at sums. At a maximum $i$ let $`D_i(p)`$ be the opposite child's slope minus the chosen child's slope, **including strict comparisons**. This is a different use of rows from the tied-row direction basis. Consider real nonnegative loads subject to the following rules.

* Each physical maximum receives one direct unit. No other wire receives a direct unit.
* Merge loads from all uses at the physical wire before distributing them. At a sum send the total to each child, including both occurrences of a repeated input.
* At maximum $i$ send $`z_i`$ of its total to the opposite child and the rest to the chosen child, with both amounts nonnegative.

Then

```math
 P-p=\left\{\sum_i z_i D_i(p):\text{the loads above are feasible}\right\},\qquad
 \mathrm{cone}(P-p)=\mathrm{cone}\{D_i(p)\}.                                    \qquad (3)
```

To verify the forward accounting for a load assignment, use its fractions at each maximum, arbitrary fractions at zero load. Combine the two child slopes by that convex combination, and add at sums. The new slopes belong to their wire polytopes. At each gate the total load times the slope deviation equals the outgoing loads times the child deviations, plus $`z_iD_i(p)`$ at a maximum. Summing cancels all passed loads, leaving the deviations under the direct units. The right side of the first identity is convex by linear load constraints. It reaches the displacement of every vertex of $P$ by taking the coherent winners at a price exposing that vertex. This proves equality without selecting different values of one wire at different uses. For the second identity any single opposite move with unit load is feasible, since each maximum has its own direct unit.

In particular at a high vertex the following holds for **every** $`c\in C`$.

```math
                      c-e\in\mathrm{cone}\{D_i(p)\}.                              \qquad (4)
```

Indeed the polar of $`\mathrm{cone}(P-p)`$ is the closed normal cone of $p$, contained in $X$. Use polarity of a closed finitely generated cone. Conversely, if at every vertex one has either (4) or $`e-d\in\mathrm{cone}\{D_i(p)\}`$ for some $`d\in C`$, each unique-exposure cone lies strictly inside or strictly outside $X$. The moves are nonzero and have strictly negative pairing there. Thus no simple wall can expose a singleton, which suffices at generic points. This gives a second exact test, with no load caps. In particular $C$ is the intersection, over high vertices $p$, of the height-zero sets $`\{c:c-e\in\mathrm{cone}\{D_i(p)\}\}`$. The closed high normal cones cover $X$ by density from its interior, and testing against every $`w\in X`$ recovers $C$.

## Why the two unit moves have different quantifiers

The following adverse changes apply to **any supplied witness** of the smaller rank test for $`k\ge2`$. Their operation on prices is solely a test of certificates for a given graph. As in [the masking proof](contributors.md#disjoint-physical-witnesses-in-one-graph), represent signed expressions by pairs. For a shift $h$ substitute

```math
             X_j=\max(w_j+h,0)-\max(h,0)
```

at every raw input, forming the second maximum once. When $`h\gt\lVert w\rVert_\infty`$, all old rows and tested directions survive. When $`h\lt-\lVert w\rVert_\infty`$ the represented inputs have zero slope differences. If the shift's auxiliary comparisons have the same strict choices at two such prices, the whole masked copy has identical singleton faces at those prices. The argument at reconvergence is the slot induction of the masking proof. Either test can feed twice a sum with no additional maximum.

### At the bottom even a short mixture can fail

Let $`H_1,\ldots,H_N`$ here denote the basis columns for zero, singletons and pairs. Set $`L=16N!`$, $`U=\sum_{i=1}^N L^i H_i`$ and use the linear shift $`h=\langle U,w\rangle`$. Every raw coordinate unit $`f_j`$ is a combination of those basis columns with coefficients in $`\{0,1,-1\}`$ by first and second differences. Hence the shift is live on every nonzero point of $X$. It costs $`O(N\log L)`$ additional sums by successive multiplication by $L$ and addition. The old graph costs constant overhead per gate.

At price $`(-1,0)`$ all input selections are strictly on the zero side. Call the resulting aggregate vertex $p$. All displacements in $`P-p`$ lie in the cone generated by $U$ and $`U+f_j`$. Indeed these are the only auxiliary hinge displacements. Both slots of each represented input have the same reference slope. Inductively the slots of each represented wire have equal reference slopes. Thus at a represented maximum the two arms have a common reference and all their deviations belong to this same cone. Convex combinations and repeated sums stay in it.

Take any proper span of word columns. Extend an independent sublist to $`N-1`$ independent word columns. A nonzero integral normal $z$ perpendicular to these columns has coordinates bounded by $`(N-1)!`$ using cofactors. Each $`z\cdot H_i`$ is an integer of absolute value at most $`N!`$ and at least one is nonzero. Therefore $`z\cdot U`$ is a nonzero multiple of $L$, by reduction of the first nonzero digit modulo $L$. The same strict sign holds on all $`U+f_j`$. No nonzero displacement belongs to the chosen span.

In particular every feasible upward move $`e-d`$ at this vertex requires at least $N$ base vertices in **any** convex representation of $d$. This is attained. The single common shift hinge gives displacement $U$, so normalizing by its height gives a feasible move using the $N$ basis words. The conclusion survives arbitrary simultaneous choices of the other moves. It precludes demanding a single integral word at each low trace.

### At the top the unscaled direction need not fit

Write $`w=(\alpha,y)`$, $`l=-y_2`$ using the second singleton. Fix any integer $`M\ge1`$. Use

```math
 \begin{aligned}
 F&=\sum_j \max(0,4y_j+8M\alpha+l)+\sum_i\sum_{\epsilon=\pm1}\max(0,\epsilon w_i-4Ml),\\[0pt]
 h&=32MF-8Ml .
 \end{aligned}
```

The first sum uses ordinary prices and the second includes the apex. Add one separate maximum $`\max(\alpha,0)`$ for the zero word. At any nonzero contact of a nonempty word, $`\alpha\ge0`$ and at least one ordinary price is nonnegative. Thus $`F\ge l`$ and $`F\ge\lVert w\rVert_\infty-4Ml`$. With $`MF\ge F`$ these imply $`h\gt\lVert w\rVert_\infty`$. The zero-word contacts have the separate maximum. All ranks survive. Share the multiples of $`\alpha,l`$ and scale the sum once for total size $`O(s+N+\log(M+1))`$.

Use the two prices

```math
      w_*=(1,-4M,\ldots,-4M),\qquad v=(-1,M,-1,\ldots,-1).
```

Every reading in $F$ is strictly negative at both prices. The shift is $`-8Ml`$ and the masked copy is inactive at both. Therefore the vertex $p$ at $`w_*`$ is high, and only the separate maximum contributes to $`h_P(v)-\langle p,v\rangle=1`$. For the base point $c$ of the first singleton, $`\langle c-e,v\rangle=M+1`$. Although (4) holds,

```math
          p+\lambda(c-e)\in P,\quad \lambda\ge0
           \quad\Longrightarrow\quad \lambda\le\frac{1}{M+1}.
```

In particular $c$ cannot be coexposed with $p$. Even an exponential loss in length is possible with linear overhead by taking $`M=2^s`$. This disproves a uniform conversion of conic witnesses into bounded loads for all words on a supplied graph. The lower bound still allows a different graph.

## Evidence and scope

The criterion uses a special case of the classical relation between normal fans and Minkowski summands. Compare Shephard's criterion in Castillo et al., [Theorem 3.3 and its proof](https://arxiv.org/pdf/2009.07252v3#page=5). Weak summands allow scaling. Here the primitive integral apex steps give the exact unit in (2). The positive graph load identities are consistent with the epigraph and support formulation bounds of Hertrich and Loho, [Propositions 3.3 and 3.5](https://arxiv.org/pdf/2411.03006v4#page=9), [published edition](https://doi.org/10.1137/25M180130X). Neither a small formulation of $P$ nor (2) supplies a small formulation of $C$. The [signed direction comparison](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-110827-star-directions.md) section 4 uses joined backward loads at a price. The choices here can diverge from the exposing trace and use all wires, with no requirement on the output. The [prior controls](contributors.md#controls-comparison-and-coverage) apply throughout.

The investigation used the same index snapshot as the contributor test, with additional semantic paper searches for Minkowski summands and deformation cones. Reference and citation queries covered `arXiv:2009.07252`, DOI `10.1112/blms.12610`, `arXiv:2411.03006` and DOI `10.1137/25M180130X`. Several citation records were absent, including both direct citation lists for the cube paper in the local graph. A lead on assignment subtrahends under DOI `10.5281/zenodo.25446092` could not be checked in a primary text. No deduction relies on that lead. Priority and independent verification remain open.

[Lean](Moves.lean) verifies the crossing inequalities for both moves, local summand inclusion at a coexposed pair, the shared-load telescoping identity, the mask estimates, the bound on length and the signed-digit and shift inequalities. The axioms are at most `propext`, `Classical.choice` and `Quot.sound`. The geometric applications, integrality and cofactor arguments, graph induction and cost accounting are written proofs. [Exact replay](moves.py) checks the two unit exceptions on explicit planar aggregate polytopes, 324 shared fractional traces including a repeated input, all 28 six-word spans at $`k=3`$ and the upper mask through $`M=2^{200}`$.

```sh
D=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-sum-centers
python3 -B "$D/moves.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Moves.lean")
node graph/github_math.cjs "$D/moves.md"
```
