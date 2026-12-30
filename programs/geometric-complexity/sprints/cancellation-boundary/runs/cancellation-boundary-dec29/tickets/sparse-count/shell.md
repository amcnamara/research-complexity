# Only the cross prices need vary, even with additive error

The exact [sparse count](count.md) leaves a measurement issue. Agreement **only at the displayed list of order prices** is vacuous as a size test. The input selecting the first selector and the empty payload gives one fixed generator maximizing at **every** listed price. Its singleton reproduces all these values with zero inequalities and free equations.

Here is a different guarantee. Vary just $K=tm$ individual old product prices at the selector–payload readers. Hold the aggregate price, row prices and all remaining product and bit prices fixed. It suffices to require accuracy at the centers and boundaries of disjoint boxes in these $K$ variables, with no agreement required elsewhere. The positive lift still requires

```math
 \binom b{\lfloor b/2\rfloor} \ge (m!)^t.
```

The negative term may even be any convex function finite on a neighborhood of each box, with no shared representation requirement between boxes. The positive representation uses the same lifted feasible polyhedron and affine objective dependence throughout. A related argument gives the same leading asymptotic on the number of physical binary maxima of a signed network approximating the target. This is an author strengthening of the supervisor's [exact and finite extrapolation arguments](../../reports/2026-12-30-025116-prefix-faces.md) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2`.

## The reduced price space

Use $n=t+m$, $t,m\ge2$, $`p=m^2+1`$, and the mask and prices of [the exact proof](count.md#a-single-bounded-price-for-each-order-list) at `2ac8e21b356dfeedc154a99f09f68e9d0f3ff98f`. Denote the $K$ reader entries by $c(z)$ for a displayed record $z$. In the normal $w$ from that proof remove the $K$ negative odd coefficients, leaving a common price $a$. They were the only terms depending on the order. For a scale $`L\gt 0`$ use the scalar target

```math
 f(\theta)=\max_{z\in P}\big\{L\,a\cdot z+\theta\cdot c(z)\big\}.
```

The box for a list of orders has center $`\theta^*`$ equal to the removed coefficients multiplied by $L$, and radius $r$ in the infinity norm. Assume $`0\lt r\lt L`$. Different centers have distance at least $2L$. The dense vector of prices on this sparse display has magnitude at most $3L(p+1)+r$ and its aggregate coefficient is always $2L(p+1)$.

Equivalently, make one **additional fixed affine projection** first. Keep $c(z)$, the scalar $a\cdot z-2(p+1)U$ from the old coordinates alone, and $U$. This is a display of $K+2$ coordinates. It has that full dimension because the old scalar includes a spare flag and the $K$ readers and $U$ were independent coordinate functionals on a full-dimensional hull. The old $K+1$ coordinate projection still has the linear lift and matching graph by composing the readout. In the new display the two scalar prices are frozen at $L,2L(p+1)$. One could combine their two readings into one height for this particular family of prices. The $K+2$ version keeps the third sum separate. At a balanced split the lower bound here has leading order $`(1/2-o(1))K\log_2 K`$.

## A width bound on the tied list

At a center the maximizing inputs have exactly one selector, with its payload any prefix. Their **distinct slopes** in this price space are the zero vector and the $K$ nonempty prefix indicators, each supported on its own selector row. Denote the set by $S$ and the average of these $K+1$ slopes by $\mu$. The zero slope is counted once even though $t$ configurations give it. Consecutive differences, including from zero, give every unit vector. Thus these slopes form a simplex of dimension $K$.

For a displacement $d$, let $M$ be the largest $v\cdot d$ for $v\in S$. Two consecutive prefix sums differ by a coordinate of maximum magnitude. Thus the range of the evaluations is at least $`\lVert d\rVert_\infty`$. The sum of the nonnegative deficits from $M$ is at least that range. Since all these affine pieces attain the center value, for every $d$,

```math
 f(\theta^*+d)-f(\theta^*)-\mu\cdot d
 \ \ge\ M-\mu\cdot d\ \ge\ \frac{\lVert d\rVert_\infty}{K+1}.
 \qquad (1)
```

For the last inequality, a displacement of $-1,+1$ at consecutive first and second positions of a single row, zero elsewhere, attains equality. The bound uses all independent reader coordinates. If their price directions are restricted to a subspace, (1) still holds on that subspace, but the subspace must meet enough separated centers for the count. For example, tying all prices within each row of readers loses every ordering distinction in these centers.

## Robust positive cost

Suppose a polyhedron $V$ described by $b$ inequalities and free equations gives a finite support value on the boxes,

```math
 H(\theta)=\max_{y\in V}\big(\alpha(y)+\theta\cdot\beta(y)\big)
```

with fixed affine $\alpha,\beta$. Allow a subtracted term $g$ having an affine lower support at each center valid on its box. This includes every negative support term with arbitrary independent affine recoding. Suppose

```math
 |H(\theta)-g(\theta)-f(\theta)|\le\varepsilon
 \quad\text{at every center and on every box boundary},\qquad
 r\gt 2(K+1)\varepsilon .
```

For example, take $\varepsilon=1$, $r=3(K+1)$ and $L=6(K+1)$. These are bounded **real** price tests, with radius $`O(n^4)`$ in the original input coordinates. The number of tests is not charged as the size of a representation.

At a center take $\eta$ the slope of the lower support of $g$. Subtract the linear price $\mu+\eta$ from $H$, meaning replace its value by $H(\theta)-(\mu+\eta)\cdot\theta$. By (1) the boundary values now exceed the center value by at least $`r/(K+1)-2\varepsilon\gt 0`$. A small change in the subtracted slope preserves the strict margin, since the boundary is compact.

On the union of the boxes $H$ is the maximum of a finite family of affine functions. Indeed each finite optimum on a polyhedron is attained, and there are finitely many maximizing faces. To see finiteness, pick a relative interior point in a face and record its tight inequalities. Every feasible point satisfying them belongs to the face, since moving a short distance from the chosen point away from any other such point is feasible. Conversely those inequalities bind on the entire face. Thus we may choose one witness per maximizing face and retain only its affine function.

Perturb the subtracted slope slightly to avoid every proper affine span of a subset of this finite list of slopes. A minimum of the tilted function on the box occurs in the interior by the strict margin. There the perturbed slope belongs to the convex hull of the active slopes. Otherwise strict separation would give a direction decreasing all active tilted functions, and the finite inactive list would stay below the maximum on a short step. Consequently the active slopes span the entire $K$-space affinely.

Take the maximizing face of $V$ at one such interior point per box. No one of those faces can be contained in another. If it were, the differences of its active slopes would all annihilate the displacement between the points, by subtracting the two optimality equalities for each pair of witnesses. That displacement is nonzero by disjointness of boxes. This contradicts full affine span. The tight sets of the resulting faces are therefore incomparable by the relative interior argument. The [antichain count](count.md#incomparable-tight-sets) proves the stated bound.

This proof tolerates a different set of positive ties or no ties at the centers themselves. It uses no coefficient bound and no convexity of the difference of the two computed terms. Validity for arbitrary common additions follows because the proof starts with the resulting pair. Price-dependent changes to the positive feasible set or a nonlinear objective encoding need separate justification.

## Physical maxima with arbitrary signed reuse

Replace $H$ by a scalar network of arbitrary signed affine gates and maxima, including biases, and use the same error assumption. In particular set $g=0$ to test a network for $f$ itself. Split a maximum of arity $a$ into $a-1$ binary maxima, charging each physical gate once. Write $G$ for the resulting count. We claim

```math
 (m!)^t\ \le\ \min\left\{3^G,\ 2^G\binom GK\right\},
 \qquad G\ge K .
 \qquad (2)
```

Record the ternary comparison outcomes, including ties, at every binary maximum. A nonempty record defines one relatively open convex cell cut out by affine equalities and strict inequalities. Resolve tied gates to the left to substitute affine expressions through the directed acyclic graph. Every point satisfying the substituted comparisons realizes the same record by induction. The scalar output is affine on this cell.

For each box use the strict boundary margin as above. For every positive-dimensional cell choose one nonzero direction in its affine span of differences. Perturb the subtracted slope to avoid the finitely many affine hyperplanes on which the tilted output would be constant along a chosen direction of the respective cell. The network is continuous. At an interior minimum on the box a positive-dimensional cell would allow a short step of either sign in its chosen direction, contradicting nonzero slope. Thus the box contains a zero-dimensional cell.

Different boxes give different point cells, proving the ternary bound. For the second count resolve all ties and keep just the binary word of winners. That word fixes $G$ affine comparisons. At a point cell the normals of tied comparisons span the $K$-space, since a common nonzero kernel vector would preserve all ties and, on a short step, all strict comparisons. Select $K$ independent ones. Their affine equalities determine the point. The binary word and that subset suffice, proving (2).

At a balanced split put $`B=t\log_2(m!)`$. Either $G\ge B$, or $`\log_2\binom GK\le K\log_2(eG/K)=O(K\log\log(2n))`$ by $B/K=O(\log n)$. Hence $`G\ge (1/4-o(1))n^2\log_2 n`$. There is no bound on depth, intermediate magnitudes or fan-out in this real-box conclusion.

## Finite integral probes with a charged precision bound

Use any supplied upper bound $\Lambda$ on the Lipschitz constant of $H-g$ for the infinity norm on these boxes. For an integer $r$ and $L=2r$ the centers are integral. Each real boundary point can be rounded to a boundary lattice point within distance $1/2$ by keeping a boundary coordinate fixed. The target has Lipschitz constant at most $K$ since its slopes lie in $`[0,1]^K`$. Consequently error at most $\varepsilon$ on just the lattice boundaries and centers suffices when

```math
 r\gt 2(K+1)\big(\varepsilon+(\Lambda+K)/2\big).
```

One may first specify a uniform bound on $\Lambda$, then fix all prices using the next larger integer. It suffices to test integer inputs up to magnitude $(6(p+1)+1)r$. The real argument alone does not assert this discrete version without the additional accounting. Here are two sources of a uniform bound.

* For a signed affine and maximum graph computing the difference, multiply $`\max(1,\sum_j|a_j|)`$ over its physical affine gates with slot coefficients $`a_j`$. Induction over the gates bounds the largest Lipschitz constant so far by the partial product. A maximum does not increase that largest value. This counts each coefficient occurrence in an affine gate, including repeated slots. With expanded rational coefficients the logarithm of the product is at most linear in printed coefficient and wiring bits.
* For a supplied LP term use a standard form $`A y=c,\ y\ge0`$ with independent equations of rank $q$, integers of magnitude at most $J\ge1$ in $A,c$, and slope coefficients and constants of $\beta$ of magnitude at most $T\ge1$. One may take $`K T(1+q\,q!J^q)`$ for this term. At any finite optimum choose a maximizing point with minimal number of positive entries. Its supported columns are independent, since a dependence allows small steps of both signs. Those steps must preserve value and one direction reaches zero in a positive entry, contradicting minimality. Extend the columns to a basis. By determinants each coordinate has magnitude at most $`q!J^q`$, and at most $q$ are nonzero. This bounds a maximizing slope at each endpoint of any tested segment, giving the Lipschitz bound by evaluating each endpoint's affine witness at the other. Add the two bounds for a pair. Standard form conversion of rational data can split free variables, introduce slacks, clear denominators per row and retain independent equations. This is only for precision accounting. It changes no claimed lower bound on the original inequality count.

The scale has polynomial bit length in these descriptions. This argument neither fixes a universal small integer box for unrestricted real coefficients nor infers the desired accuracy from testing central values alone.

## Checks

[Shell.lean](Shell.lean) verifies the range-to-mean width estimate, the strict boundary margin from the two error inequalities and the two-sided flatness condition at a local minimum. All three declarations use `propext`, `Classical.choice` and `Quot.sound` under the [pinned invocation](count.md#reproduction-and-scope) with `Shell.lean`. The convexity, finite cell, counting and precision arguments are hand proofs.

Run `python3 -B programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/sparse-count/shell.py`. The [test](shell.py) checks the frozen price entries, a common maximizing singleton at all its centers, all prefix differences and the width estimate on $46210$ nonzero ternary displacements. There are $282$ sharp instances. The layouts use all lists at $(t,m)=(2,2),(2,3)$ and one list at $(3,3)$.
