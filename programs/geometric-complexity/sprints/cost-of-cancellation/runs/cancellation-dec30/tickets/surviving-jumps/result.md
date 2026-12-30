# One common path through many different scalar jumps

WALL · Author candidate for [signed](../../../../../../OBLIGATIONS.md) · No independent verdict

**Decision.** Distinct normals, strict switching, opposite signs and optimality of each local path together do not justify adding the path lengths. There is a fixed tractable image of a subface of the conflict face on $n$ labels with $K=2^{\Theta(n)}$ different prefix splits. Within every minimum exact signed scalar graph for that image, the **same** $L=\Theta(n/\log n)$ physical maxima occur in order on all these restrictions. Each of the $KL$ incidences witnesses a different scalar wall direction. The global optimum is linear in $n$. A shorter example works directly through the conflict projection, before adding any subface equations.

For the full correlation support there is a separate necessary condition. Any exact graph with $G$ physical maxima has a gate contributing positively after signed reconvergence at **at least $KL/G$ distinct wall directions** in this family, across at least $K/G$ splits. This is a lower bound on reuse required of a small graph. It gives no small graph for the full support. The [last section](#what-remains) specifies the missing implication.

**After redesign.** [The concentration theorem](concentration.md) shows how severe the limitation is. Every supplied convex signed circuit has a representation at quadratic cost in which one final maximum carries every generic scalar jump after signed aggregation. The cost is linear for the control here, even though all its size minimizers require a whole chain. Earlier comparisons can still switch with zero net contribution.

## Direct test on four conflict slots

Use [the conflict construction, equation (5)](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/rows.md) at `3fd99ebb189017c28d3c74b81a08be85f2eaead3`. Write $p(x)$ for the vector of all singles and pair products. The conflict price on $`C_n=\mathrm{conv}\{p(x)\}`$ is minus the number of forbidden pairs. Its maximizing words have none. Use one payload block, no internal edges and four mutually exclusive selectors $a,b,c,d$. Take an even pool $I$ of $r\ge2$ payload labels and four further payload labels $u,v,s,t$. The prescribed projection retains products of a selector and a payload bit. Within that projection use just the following fixed linear price map, with all other terms zero.

```math
\begin{aligned}
a&:\quad 2\sum_{i\in I}w_i x_i,& b&:\quad 2z x_u,\\[0pt]
c&:\quad \sum_{i\in I}w_i x_i+y x_v,&d&:\quad z x_u+y x_v .
\end{aligned}
```

Let $q=\sum_i\max(0,w_i)$ and $g=\max(q,z)$. Taking the maximum over the four branches and the zero branch gives

```math
\max(0,2q,2z_+,q+y_+,z_++y_+)=
g+\max(g,y)=2g+\max(0,y-g).
```

Here $z_+,y_+$ denote positive parts. The support identity holds for **all real prices** in these coordinates, including zeros and ties. It is $F_1$ in [the chain theorem](chain.md). The fixed projection costs $2r+4$ nonzero products with coefficients one or two. These are prices on existing coordinates. The optimum is $r+2$ binary maxima. The same calculation works in a larger conflict construction by choosing one block with these payload labels independent and four available selectors, ignoring unused coordinates. Extra completions can then tie. No hard row estimate is used.

### Change the split, keeping the same graph

Set $m=r/2$. For each $m$-set $A\subset I$, use payload $`A\cup\{u,v,s,t\}`$ and selectors $a,b,c,d$ together with $I\setminus A$. These are balanced. With $h$ payload labels, let $B=h^2+1$, let $k$ count active selectors, let $l$ count active payload labels and write $a_j(i)$ for the position of $i$ in selector $j$'s order. The [ordered-prefix price](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2` scores

```math
l^2-\sum_{j,i}(2a_j(i)-1)x_j x_i-B(k-1)^2+B.
```

For $k\ne1$ the score is below $B$. With one selector the cheapest $l$ odd weights sum to $l^2$, attained exactly at the prefix. Every such winner respects the original conflict. Fix the four orders to begin respectively with $A$, $`\{u\}`$, $`A\cup\{v\}`$ and $`\{u,v\}`$, using any fixed order within and after these sets. Other orders are immaterial.

Take $w_i=1$ on $A$ and $-1$ elsewhere, $z=y=m$. In a neighborhood the signs of the $w_i$ persist and $z,y$ are positive. The four indicated prefixes attain the four branch optima throughout. Consequently restricting to the prefix face preserves the support **on this open neighborhood**, hence all projected winners there. Indeed equality of supports locally gives equality of directional derivatives in every direction, which are the supports of the maximizing faces by comparing the finitely many vertices. No uniform agreement away from the neighborhoods is required.

One may also make the four representatives unique within their branches. Forbid $s,t$ by negative singles, forbid the pool in branches $b,d$, forbid $u$ in branches $a,c$ and $v$ in branches $a,b$ by negative pairs. Zero is the best such penalty and all four listed representatives attain it. This same extra price works on every split. It is optional and uses the original coordinates. Before it, a tied projected point need not identify a unique original word.

With $y\gt q$ and $z$ crossing $q$ just below $y$, the output changes from $q+y$ to $z+y$. The physical $g$ contributes $+2$ and $-1$ through the last display of the scalar graph. Both paths are active, giving one unit, even though the direct branch has weight two. With $z\lt q$ cross $y=q$ to see a second jump from $2q$ to $q+y$. The resulting $2\binom r m$ normals are all nonparallel. The chain theorem forces this second comparison in every size minimizer, and the same preceding gate for at least half of the first jumps. Representing only $\max(g,y)$ instead would erase the first jump here.

## A path of length comparable to the depth benchmark

The following larger control uses one extra **subface before projection**. The direct four-slot example above is separate. It would be wrong to impose the new equations using only the products retained in (5).

Take a conflict face with two selectors $a,b$, one edgeless block and $r$ core payload labels $I$, again $r=2m$. Put extra binary variables in this block as follows. Impose $d_i=a x_i$ for $i\in I$. Use nonnegative integer counts $c_1,\ldots,c_L$ and nonnegative slacks $s_1,\ldots,s_L$, each written in $\lceil\log_2(L+1)\rceil$ bits, satisfying

```math
\sum_{i=j}^L c_i+s_j=L-j+1 \quad(1\le j\le L),\qquad
c_0=L+1-\sum_{j=1}^L c_j .
```

The last count is an affine abbreviation and is at least one. Each equation with a slack is enforced by a negative squared residual. For the product use minus the penalty $a x_i-2a d_i-2x_i d_i+3d_i$. Checking $d_i=0,1$ gives nonnegativity and exactly the required zeros. Thus one fixed exposing price suffices, using singles and pairs after replacing squared bits by themselves and ignoring constants. All allowed core words extend. We use only a cube, two exclusive selectors and the elementary count constraints. In a larger conflict graph one may pin everything outside a sufficiently large independent block subset and the two selectors off.

Use the fixed affine image

```math
(c_0 d_1,\ldots,c_0 d_r,\ c_0(1-a),\ c_1,\ldots,c_L).
```

All entries use at most pairs. The multiplied base vector before scaling lies on the cube or its apex, exactly the base of (1) in [chain.md](chain.md). The image support at $(w,z,y)$ is $F_L$. To prove this, number the summands $0,\ldots,L$ of that sum. Each summand can choose the base or one of the prices with index at most its own. The count of choices for $y_i$ is $c_i$. The suffix inequalities are necessary. Conversely allocate choices in descending index order. The inequality at $j$ guarantees at least $c_j$ remaining summands with index at least $j$. All others choose the base. One common maximizing base vertex serves every one of its copies because all coefficients are positive there. This proves equality in both directions, also when several maximizing base vertices or several count vectors exist. Tied mixtures are included by taking convex hulls.

The counts are the reversed integer points of the all-ones [Pitman–Stanley polytope, introduction, page 2](https://arxiv.org/pdf/math/9908029v1#page=2). The allocation proof needs no integrality theorem. A small ordinary lift also follows directly. Use real counts with the $2L$ nonnegativity and suffix bounds and variables $X_i,Z$ for the scaled base, with $0\le Z\le c_0$ and $0\le X_i\le c_0-Z$. Fractionally allocate mass into unit summands in the same order, so this real relaxation has the same support. The cost is $2L+2r+2$ inequalities, with equations free.

Now vary the split only on the $r+2$ core labels including $a,b$, pricing no auxiliary variables at this stage. Use $A$ as payload and $`\{a,b\}\cup(I\setminus A)`$ as selectors, with arbitrary orders. Every core prefix winner is available with every feasible count. The full prefix at $a$ and the empty prefix at $b$ realize respectively the cube point for $A$ and the apex. Hence the image support on the prefix subface still equals $F_L$ wherever the signs agree strictly with $A$, for **every** $z,y$. The auxiliary equations and image were fixed before choosing $A$. This is a test after a face restriction and a common change of prices. The complete choice of split is not an additional free input to the graph.

At each center from [part 2](chain.md#statement), all $L+1$ alternatives beyond the winning cube point tie with it in the final maximum. Take the local scalar directional function there. Every minimum graph for $F_L$ has the same ordered path of $L$ tied comparisons across all $K=\binom r m$ centers. The switches described in the chain proof lie arbitrarily near each center, in the corresponding prefix neighborhood. For the shared preceding gate guaranteed on half of them, one can move $w$ generically with the same signs, retaining $z=y_j=\sum_{i\in A}w_i$, to avoid other base ties. Then the directional graph uses just $L+1$ tied maxima and has the minimum possible local depth at this size. This last assertion uses the third part of the chain theorem and the fact that strict comparisons become affine choices in a directional graph. The explicit graph achieves it on all $K$ centers.

Exactly $n=2+2r+2L\lceil\log_2(L+1)\rceil$ binary labels suffice. Taking $L=\lfloor r/\log_2 r\rfloor$ for large even $r$ gives the stated scales, since $K\ge 2^r/(r+1)$. The fixed exposing prices, each split price and the sparse image can be printed separately with $O(n^2\log(2n))$ indexed bits each. The squared residuals add at most $L$ products of coefficients of size $O(L+1)$ per monomial. No exponentially long split list is part of the circuit. All identities are structural, deterministic and exact over the reals. Only the priced image has the stated linear gate and wire cost.

## Charging a gate after opposite signs recombine

Here is the additional accounting for **arbitrary** size and degeneracy, including an original graph for $h_{C_n}$. Use the normalization (2) in [chain.md](chain.md#a-two-value-test-for-the-last-comparison). Pick a relatively open piece of a scalar wall with two full-dimensional comparison cells incident to it. Such pieces cover a dense subset of the wall, since the graph has finitely many affine pieces and can be refined successively by each comparison. Cross transversely from minus to plus. Choose binary activation bits $\sigma_i^-,\sigma_i^+$ on the two cells. If a comparison is identically tied in a cell, copy its bit from the other cell, using zero if both are tied. This selects the right affine formula throughout each cell.

Write $D_i^\pm$ for the one-sided directional slopes of $s_i$ along this crossing, $\Delta_i$ for the change of slope of $u_i$, and $B_{ij}=0$ for $j\ge i$. Then

```math
\begin{aligned}
\ell_i&=(\sigma_i^+-\sigma_i^-)D_i^-,&
T_{ij}&=\sigma_i^+ B_{ij},\\[0pt]
\Delta_i&=\ell_i+\sum_j T_{ij}\Delta_j,&
\lambda_j&=d_j+\sum_i\lambda_i T_{ij},\\[0pt]
J&=\sum_i d_i\Delta_i=\sum_i\lambda_i\ell_i .
\end{aligned}
```

The first recurrence subtracts the two products of bit and slope. The second collects signed downstream coefficients in reverse order. Substitution cancels the double sums in the last equality. A nonzero $\ell_i$ requires strict opposite signs, and is positive since the preactivation vanishes at the crossing. Its minus-side affine gradient is a nonzero normal to this same wall. For a convex support with genuine jump $J\gt0$, some gate contributes at least $J/G$ after signed aggregation. Charge one such gate. This is a one-sided decomposition, not a canonical attribution independent of orientation, slot conventions or the cell chosen. It does prevent charging a term with zero collected contribution. For a single switch it recovers the whole jump.

For a fixed gate with $h_i$ distinct maximum ancestors, fixing the minus-side bits on these ancestors fixes its comparison gradient. Thus it carries at most $2^{h_i}$ pairwise nonparallel directions under this rule. This recovers the size of the [FAN first-switch bound](../merged-fan/adjacency.md#what-a-facet-costs) at `17bc72a9e0d8286f4cb675324ae07df50a6c9c53` with **positive collected contribution** as the criterion. For example, put two copies of the same hinge first, subtract the first from itself and return the second plus this zero. First change alone can charge a gate with zero net coefficient. The derivative recurrence also works when several switches coincide and later comparisons tie on an entire side.

### Ambient witnesses

For each split and each of the $L$ walls choose a nearby price exposing the displayed edge of the image of that split's subface, with no other distinct image winners. This is possible by the two affine formulas on its two sides. Pull that price back. In the original coordinates this exposes a face mapping onto the segment. There is some edge of the face whose image is nonconstant, since its vertex graph is connected (follow an improving edge toward a generic unique optimum). Such an edge is an original edge, and its projected direction is parallel to the indicated normal. For clarity, one may instead join the regions of two different endpoint winners by a generic price path on the face. It crosses a codimension-one change with distinct images, giving such an edge.

Use sufficiently small successive perturbations, in order of the conflict price, auxiliary face, split, terminal price and finally exposure of that edge. Each earlier strict loss persists because there are finitely many words. Within the relatively open cone exposing this original edge, choose a generic wall piece for the supplied circuit. This can be done arbitrarily close to the nested probes. The charge is for the scalar on original prices. The same image map is used for every split, so nonparallel image directions require nonparallel original directions. In fact perturbations after the split may be taken inside a single directional experiment at the conflict price. There is no claim that the switch must be identical at every point of the same original wall.

We have $KL$ distinct original wall directions. Charge each once. Some gate gets at least $KL/G$ different directions, from at least $K/G$ different splits since each split contributes $L$. In particular its ancestor count is at least $\log_2(KL/G)$ when this is positive. This applies even for a redesigned full graph, including one that computes a scalar difference. For the direct four-slot test the analogous count is $2K$ with its own splits. For bounded absolute error on all real prices the statement applies to the homogeneous limit only.

## What remains

The upper cap $2^{h_i}$ cannot force a large number of distinct gates at the target scale. In the image example with $L=\Theta(n/\log n)$, even all minimum global designs admit the same suffix on the $K$ tests. Thus the multiplicity $\rho$ of a gate on those paths can equal $K$ and $KL/\rho=L$. This obstructs the proposed inference even with exact projected ties and nearby separate visible jumps. It does **not** show that all paths in an arbitrary graph for $h_{C_n}$ must overlap that much. Such a graph need not induce a size minimizer on an image. Also, the full conflict face, the four-slot image and the larger subface image are different price domains.

A distinct next test would have to control how many *other* directions must be processed by the ancestors supplying those changing normals, using prices outside the common projected neighborhoods. A direct bound only on the largest number of distinct normals per gate in a polynomial graph for the full support would already have to accommodate the ambient pigeonhole bound above. No improvement over the $D\log D$ count or transfer to arbitrary lifts is claimed.

## Checks

Run `python3 -B check.py` here. [The replay](check.py) checks 150 price and split combinations over all six balanced splits of the four-label pool, with and without the prefix and extra pin. It checks all projected winners, the pinned completions and 12 distinct wall normals. It compares all maximizing count vectors on 1,089 price tuples through $L=5$ with independent summand choices. At $r=L=4$ it checks the unique normalized two-value reading among 512 possibilities on 272 gradients. These are finite tests of the controls.

[Residual.lean](Residual.lean) checks the local product subtraction, finite forward and backward cancellation given the two recurrences, and existence of a positive term. Use the [Lean command](chain.md#comparison-and-checks) with `Residual.lean`. The three axiom lists contain only `propext`, `Classical.choice` and `Quot.sound`. The geometry, application of the recurrences, quantitative averaging, graph rigidity and asymptotics are human proofs. See [source comparisons](sources.md) for attribution.
