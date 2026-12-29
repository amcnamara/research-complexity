# Two ports admit a fixed matching comparison. Three expose cubic stable sets

FACE author evidence for `boundary`. The [experiment](../../../../EXPERIMENT.md) at `593791253085194913075760c5943cce04cd0b15` already proposed both comparisons and the signed weights. The useful strengthening for the next test is a **single choice of matching per configuration, independent of every coefficient**, including the sign of the second difference. This will let one compare zero patterns across all directions.

## Model and accounting

Use $`4\mid m`$, $`m\ge4`$ and $`s=9m/2`$. Fix arbitrary disjoint port row labels $`j(i,t)`$ for $`1\le i\le m`$ and $`1\le t\le3`$ once. For a subset $T$ of labels let $`P_T`$ be the convex hull of the following binary records in order.

1. All $m$ independent bits $`x_i`$.
2. All $`\binom s2`$ indicators of a partial matching on the rows.
3. All $`sm`$ exit indicators $`y_{ji}`$. Each uncovered row chooses exactly one exit. A covered row chooses none. Repetition of the same exit index across rows is legal.
4. All $`z_{it}=x_i y_{j(i,t),i}`$ for ports one and two, also port three exactly for $`i\in T`$.

Within a block use lexicographic order. The length is $`D_T=3m+\binom s2+sm+|T|`$. Here $`P_\varnothing`$ and $`P_{[m]}`$ are respectively the two and three projections in the assignment. All arguments take place in these coordinates. No geometric realization, complexity conjecture or external compilation is assumed.

## Two ports

Take any real linear score. For a bit with coefficient $c$, product coefficients $a,b$ and corresponding exit flags $u,v$, define

```math
f_{uv}=\max(0,c+au+bv),\qquad h=f_{00},\qquad
\delta=f_{11}-f_{10}-f_{01}+h.
```

Let $L,R$ be the raw exit weights plus $`f_{10}-h,f_{01}-h`$, respectively. After the bit is maximized, its contribution including these exits is $`h+Lu+Rv+\delta uv`$. Keep the sum of the $h$ terms separately.

Make one graph layer with the real rows, one private dummy **per row** and one shared dummy **per bit**. Keep each original row pair with its raw weight. Each exit has its own labeled edge to its row's private dummy, even for non-port rows and exits to other bits. Only the designated flags get special weights and alternatives.

| Decoded choice | Edges and weights |
|---|---|
| A non-designated exit | Its private edge at raw weight |
| Flag of adjusted weight $W$ | Private at $`W+\min(0,\delta)`$ or to its bit's shared dummy at $W$ |
| Both flags | An additional row pair at $`L+R+\delta`$, decoded as two exits |

The additional row pair is distinct from the original pair. Duplicate the layer with zero weights, then connect corresponding dummies across layers at zero weight. Require a perfect matching. Every covering of all real rows in the first layer extends by copying it in the second layer and joining each unused dummy to its twin. Conversely, real rows have no vertical edges, so every perfect matching decodes in the first layer. This uses $`2(2s+m)=20m`$ vertices and

```math
E=2\left(\binom s2+sm+3m\right)+s+m
```

labeled edges. For a simple graph implementation one may replace every labeled edge by its own path of length three, putting the weight on the first edge. The two internal vertices force either the middle edge alone or both end edges. This costs $`2E`$ vertices and gives $`3E`$ edges.

For a fixed original matching and exits choose the shared edge for a lone flag and the additional row pair for two flags. Use ordinary edges everywhere else and the twin completion above. Call this matching $M$. Its score plus the constants equals the best score for these rows and exits. Indeed a singleton private edge cannot improve on shared. When two flags use separate edges at least one must be private, so their total is at most $`L+R+\min(0,\delta)\le L+R+\delta`$. Disjoint port rows and separate shared dummies allow all canonical choices at once. No selection depends on the weights. For $`(c,a,b)=(0,1,-1)`$, the second difference is $-1$. Replacing it by its positive part on the additional pair overpays by one when both flags are set.

Every original optimum maps to a maximum perfect matching. Every maximum perfect matching decodes to optimal rows and exits, with each bit set by the sign of $`c+au+bv`$, either way at zero. All tied original optima are covered, with no claim of a bijection. More precisely for a generator $p$ and score $w$, write $W$ for the compiled edge weights, $K$ for the perfect matching polytope and $`g_i=c_i+a_i u_i+b_i v_i`$. Then

```math
h_{P_\varnothing}(w)-w\cdot p
=h_K(W)-W\cdot M(p)+\sum_i\left(\max(0,g_i)-x_i g_i\right).
```

Each term is nonnegative. The nonlinear choice of matching coordinates and the local gaps matter for a formulation claim.

For signed integers of absolute value bounded by $`B\ge1`$, each $f$ is at most $`3B`$, each adjusted weight at most $`4B`$ in absolute value, $`|\delta|\le6B`$, and each compiled weight at most $`14B`$ in absolute value. The constant and the totals need $`O(\log(2B)+\log m)`$ bits. The labeled input graph takes $`O(m^2(\log m+\log(2B)))`$ bits, including indices. [Edmonds, Sections 4 and 7 and Theorem P](https://www.math.u-szeged.hu/~hajnal/courses/MSc_Optimalizalas/Edmonds.pdf) supplies weighted matching and its polytope. To use maximum weight matching add a constant greater than twice the sum of absolute edge weights to every edge, enforcing maximum cardinality, then subtract the known shift. This and comparison with the supplied signed threshold take polynomial binary cost, including the unary size, port list if supplied and threshold. Negative weights have no effect on feasibility.

## Three ports

Given any simple cubic graph on the labels, sort the three neighbors at each label and assign its incidences to its three existing ports in that order. Assign sorted edges to the sorted $`3m/2`$ non-port centers. Allow only center-to-incident-port pairs and only a port's own exit. Let $H$ sum all forbidden pair and exit indicators **once** each plus

```math
\sum_{i=1}^m\sum_{t=1}^3 (x_i-z_{it}).
```

Every term is nonnegative on generators. Maximize $-H$. The all-zero bit vector extends at zero cost. Each center must take exactly one incident port, leaving the opposite port to exit. Every selected bit requires all three exits. Thus its support is stable. Conversely orient each center away from a selected endpoint, with either choice when neither is selected. These are all the completions. For a stable set $S$ their exact count is $`2^{|E(G[V\setminus S])|}`$. In particular the empty set retains every choice. The maximizing generators span the full exposed face, so bit projection gives exactly $`\mathrm{STAB}(G)`$.

The normal uses coefficients of absolute value at most three and one face equation $H=0$. Its dense list takes $`O(m^2)`$ bits plus $`O(m\log m)`$ for the incidence dictionary. For a signed secondary score $w$ on any retained coordinates set $`A=\sum_k |w_k|`$. The range on binary generators is at most $A$, while positive penalties are at least one. Therefore $`w-(A+1)H`$, writing $H$ also for its linear functional, selects precisely the maximizing face within this face. The on-face score and threshold are unchanged. Weights require $`O(\log(2+A))`$ bits each. This preserves all secondary ties. Weights on auxiliary coordinates can distinguish completions. Only a score factoring through the bit projection is automatically constant over a stable set's fiber.

A cubic order is even. If it is two modulo four take two disjoint copies. The stable-set hull is a Cartesian product, and projecting to the first block retains the original hull. Duplicating a signed vertex score and threshold doubles both optimal value and threshold, including for negative entries. Alternatively use a zero second score to leave the full second fiber tied. [Alimonti and Kann, Theorem 3.2 and the end of Section 3](https://doi.org/10.1016/S0304-3975%2898%2900158-3) give the bounded-degree hardness and discuss cubic regularization. The exact regular case also follows for the hull by attaching to each missing incidence a fresh copy of a once-subdivided $`K_4`$ via its degree-two vertex. This makes every degree three. The added vertices can all be left unselected and deletion projects exactly to the original stable sets. This is the known hardness comparison only.

## Checks

From this ticket directory run `python3 -B controls.py`. The two-bit, four-row restriction tests all 43 row configurations, all 138 compiled first-layer coverings and all four bit choices for 300 scores, including simultaneous ties and large signed integers. It checks every fiber optimum and the endpoints of the canonical twin completion. The cubic part enumerates only allowed center choices after the zero restrictions and verifies multiplicities for every bit vector on $`K_4`$ and two copies of $`K_{3,3}`$ with shuffled labels. The totals are 96 and 894916 completions. The [opening controls](../../../../controls.py) also passed.

Run `(cd lean && ~/.elan/bin/lean ../programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/Ports.lean)` from the root. [Lean 4.19](Ports.lean) proves the integer singleton and separate-edge inequalities, exact local gap and the paired-row identity. `#print axioms` reports `propext` and `Quot.sound` for the first three, `propext` for the last. Graph assembly, the polyhedral arguments and complexity estimates are human derivations. This is author verification. Priority and independent review are separate.
