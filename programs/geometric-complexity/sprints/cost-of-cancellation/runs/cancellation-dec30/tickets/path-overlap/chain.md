# The same optimal path on disjoint exposed faces

**REUSE · signed · author counterexample to adding depths.** At the actual balanced ordered-prefix prices and a fixed conflict price, depth, disjoint exposed faces and separately visible output walls do not suffice for a work bound beyond $`D\log D`$. The control below is one rational support function, **different from** $`h_{C_n}`$. Its restrictions are taken from one graph. Every restriction needs all $p$ nonlinear gates even after redesign, yet the same $p$ original maxima suffice for all their directional computations. Arbitrary fractional charges on the surviving paths total at most $p$ at unit capacity per physical gate.

For $`n=2m\ge6`$, let $`D=n(n+1)/2`$, $`E=\binom n2`$, $`c=\binom m2`$ and $`\ell=\lceil\log_2(m+2)\rceil`$. Use every balanced split with independent orders, and the conflict test described below. Let $k$ denote the number of distinct central prices. For any integer $`p\ge2`$ the control has the following costs.

| Quantity | Guarantee |
|---|---|
| Central prices | $`k\ge\binom{2m}{m}(m!)^m`$. All $k$ whole exposed faces are pairwise disjoint. |
| Global scalar work | $`p+\log_2 k\le G_{\min}\le p+(\ell+2)E`$ binary maxima, signed affine gates free. |
| Each cross-price derivative | Exactly $p$ binary maxima at minimum. At budget $H$ and maximum depth $d$, $`p\le d\log_2(1+H/d)`$. |
| One graph attaining the local minima | All $p$ surviving physical IDs agree across all $k$ restrictions. Each individually changes a scalar slope. The remaining maxima compare strictly at every center. |

Take $`p=n`$ to obtain the sprint's depth scale at polynomial budget. Even $`p=\lceil D\log_2 D\rceil`$ keeps total work of order $`D\log D`$, with depth $`\Omega(D)`$ per restriction at any polynomial budget and $`\Omega(D\log D)`$ at linear cost in $p$. These estimates concern deterministic real circuits on all scores. They use neither a negative summand nor the hardness of a conflict graph.

## One comparison per fold

Write $`d_j=2^j-1`$. For real $X,Y$ put

```math
S_j(X,Y)=\max_{0\le i\le d_j,\ i\in\mathbb Z}(iX+i^2Y),\qquad S_0=0 .
```

For $`j\ge1`$ use the **one** physical gate $`h_j=\max(0,X+d_jY)`$. The recursion is

```math
S_j(X,Y)=d_jh_j+S_{j-1}(X-2h_j,Y). \qquad (1)
```

Pair $`i\le d_{j-1}`$ with $`d_j-i`$. Their score difference, reflected minus original, is $`(d_j-2i)(X+d_jY)`$. The multiplier is strictly positive. Both branches survive an equality. The two halves have no common integer endpoint. This proves (1) for all signs, also in [Lean](Fold.lean).

In $`S_p(X,-1)`$ the $`2^p`$ lines all win strictly near $`X=2i`$ by completing the square. At $`X=d_j`$ the scalar slope jumps from $`(d_j-1)/2`$ to $`(d_j+1)/2`$. In the original graph the larger levels have strictly negative tests, level $j$ ties, and if $`j\ge2`$ the next test is strictly positive and leaves first argument $`2d_{j-1}-d_j=-1`$. All remaining tests are strict. Thus **this particular gate** produces an isolated output kink. A reflected midpoint that was itself a vertex could have masked the switch.

The dependencies $`h_p,\ldots,h_1`$ give a path through distinct maxima. There are also skip wires. The price $Y$ feeds every comparison, and expanding the updated first argument brings in the raw $X$ and each earlier hinge separately. Output terms from the early folds bypass later comparisons. Nothing in the count requires every path to visit every level.

## The centers and the shared graph

Write a score as singles $`w_i`$ and pairs $`w_e`$. Use the [prefix construction](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2`. For $`P=m^2+1`$ the selector and payload singles cost $P$ and $1$, internal pairs cost $`-2P`$ and $2$, and each mixed pair costs $`1-2a`$ at its position $`a\in[1,m]`$ in that selector's order. The pair sum is $`T=2c-2Pc-m^3`$.

Also fix the [conflict price, equation (5)](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/rows.md) at `3fd99ebb189017c28d3c74b81a08be85f2eaead3`. Take $m$ selectors including label zero and at least one active payload label. Conflicts are all selector pairs, all pairs between payload blocks, and edges of the prescribed graph within blocks. Unused labels are allowed. Price the $`q\ge1`$ conflicts at $-1$ and everything else at zero. In fact take all relabelings preserving zero as a selector. Only $q$ and the distinguished selector are needed by the control. The directional readout keeps the selector times payload coordinates, over the active blocks for a conflict. Equal prices are counted once.

Use two linear signals

```math
s=\frac{\sum_i w_i}{m(P+1)},\qquad t=\frac{Ts-\sum_e w_e}{q}.
```

They take values $`(1,0)`$ at every prefix and $`(0,1)`$ at every conflict. Write $`[z]_+=\max(0,z)`$ and define

```math
\begin{aligned}
U_e&=S_\ell\left(w_e+(2m+1/2)s-t,-s-t\right),\\[0pt]
V_e&=[w_e+2s-t]_+,\qquad W_e=[w_e-3s+t/2]_+,\\[0pt]
a_0&=c(m+1)(m+3/2)+m\sum_{r=1}^m (r^2-r/2),\qquad b_0=4c+m,\\[0pt]
A&=\sum_e(U_e+W_e)-a_0s-(E-q)t/2,\\[0pt]
B&=\sum_e V_e+\sum_{e\ni 0}W_e-b_0s-mt/2 .
\end{aligned}
```

Feed the two outputs into **one** copy of (1). With $`M=d_p`$ the final scalar is

```math
F=A+(M^2+1)B+S_p(A,-B)
=\max_{0\le i\le M,\ i\in\mathbb Z}\big((1+i)A+(M^2+1-i^2)B\big). \qquad (2)
```

All coefficients in the final maximum are strictly positive on both signals. Since $A,B$ are convex homogeneous polyhedral functions, (2) is an ordinary support function. The separate sums use the same $`W_e`$ on common inputs. The shift is linear in $A,B$ and does not erase a kink on a line where they vary affinely.

### Strict comparisons before the common chain

At a prefix the $`U_e`$ winning indices are respectively $0$ for selector pairs, $`m+1`$ for payload pairs and $`r=m-a+1`$ for mixed pairs. The first arguments are negative, $`2m+5/2`$ and $`2r-1/2`$ respectively, at second argument $-1$. The maximum values sum to $`a_0`$. All internal folds are strict, as reflections about integer axes preserve nonintegrality of the first argument here. The $`V_e`$ are active precisely on payload pairs and first positions, summing to $`b_0`$. Every $`W_e`$ is strictly off.

At a conflict all $`U_e`$ use index zero with every test strictly negative, and all $`V_e`$ are strictly off. Exactly the $`E-q`$ nonconflicts turn on $`W_e`$, each with value $`1/2`$. Exactly $m$ of those edges touch label zero. Thus $`A=B=0`$ at **every** center. All remaining comparisons are precisely the $p$ folds in (2), all tied.

In the support interpretation, expand (2) using independent winners for summands with positive weights. A vertex common to two exposed faces would have one expansion optimizing at both centers. This follows since its fixed expansion has the same value as the vertex on every price, and any strict loss in either signal loses in (2). But the strict $`U_e`$ indices recover the entire prefix split and all orders, and distinguish every prefix from a conflict. The $`W_e`$ winners in $A$ distinguish different conflicts. Consequently the faces are disjoint even in the presence of nonunique expansions.

### Exact projections and physical IDs

At each center take the one-sided derivative in the designated cross coordinates. Every initial comparison has a strict sign, so it reduces to one linear slot for **all** directions. Denote the two resulting linear readings by $`A',B'`$. For arbitrary real $x,y$ they can simultaneously take values $x,y$.

* At a prefix vary only the first three positions of one selector by $`(y,x-2y,y-x)`$. Their sum is zero, so neither $s$ nor $t$ varies. The weights in $`A'`$ are $`m,m-1,m-2`$, and only the first position contributes to $`B'`$.
* At a conflict the $t$ derivatives in the active $`W_e`$ sums cancel exactly against the explicit linear corrections. The $s$ derivative is zero. Thus $`A'`$ sums the mixed directions, while $`B'`$ sums just the mixed row of selector zero. Put $y$ on that row and $`x-y`$ on another selector, using the same active payload label.

The tangent graph is (2) with inputs $`A',B'`$, retaining **every** base tie. This follows from (1) and linearity of the initial signals locally, with radius allowed to depend on the chosen direction. The right inverses show that every isolated kink above is visible on the actual directional input space. Each exposed face projects to a polygon with $`2^p`$ vertices. In particular the same comparison can account for a different physical wall at each center, even on pairwise disjoint faces.

## Lower bounds and the limit on charging paths

The following counts apply to arbitrary signed affine and binary maximum DAGs, including biases, constants, unrestricted fan-out and redesign. A fixed finite absolute error on all real inputs can first be removed by dividing the calculation at $`\lambda w`$ by $`\lambda`$ and letting $`\lambda\to+\infty`$. Induct through the finite graph to drop all biases. Gate IDs persist. The claim about ties at specific inputs is for the exact graph or the homogeneous limit, with no finite-box inference.

1. On the line $`(A',B')=(X,1)`$ there are $`2^p`$ distinct scalar slopes. At height $j$, defined as the largest number of comparisons on a path ending at a gate, let $`b_j`$ be the number of comparisons. Earlier heights partition the line into affine intervals. Each comparison at this height adds at most one cut per interval, including with skip inputs. Identical slots add none. For total budget $H$ and depth $d$,

```math
2^p\le\prod_{j=1}^d(1+b_j)\le\min\{2^H,(1+H/d)^d\}.
```

   This proves the local work and depth statements. Redesign of a global graph cannot evade them, since its derivative uses only original IDs. In fact at each center at least $p$ IDs must remain nonlinear. At exactly $p$ comparisons, all $p$ heights must be distinct.
2. Globally there are at least $`k2^p`$ distinct vertices by disjointness. Each strictly winning vertex requires its own binary record. Indeed one record specifies a convex set by weak affine comparisons, and along its segments the output is affine. Endpoints with different unique optimizers have a strict convexity gap on the open segment. This gives the global lower bound. The displayed graph proves the upper bound. The $`k`$ restrictions therefore have only **additive** logarithmic overhead above the individual work, up to constants in that overhead.
3. In the displayed graph choose one path per restriction, with at least $L$ surviving gates, and let $`\rho`$ be the maximum number of paths using one original maximum. Then $`kL\le p\rho`$. Taking the complete chain for each gives $`L=p,\rho=k`$. Bypassing gates cannot increase the ratio. Even if a proof selects many partial paths and distributes weights, summing charges over the $p$ IDs, each of capacity one, gives at most $p$. The capacity proof permits a separate real allocation per restriction and ID.

## Resources, dependencies and checks

There are $`p+(\ell+2)E`$ binary maxima and the same order of affine gates and wires with shared sums and bounded fan-in. Depth in maxima is $`p+\ell`$. Dyadic front coefficients and the two normalization denominators take $`O(\log n)`$ bits per occurrence, suffix coefficients $`O(p)`$ each. With $`G=p+(\ell+2)E`$, indexed description length is $`O(G\log(2G)+p^2)`$ bits, polynomial time to print in $n,p$. No advice depends on the incoming direction.

An ordinary real lift also has $`O(G)`$ variables, equations and inequalities. For the polygon of (1), start at $`(a,b)=(0,0)`$. At step $j$ append $`0\le z\le d_j-2a`$ and replace the point by $`(a+z,b+d_jz)`$. The two endpoint maps give the old half and its affine reflection on the parabola. Their convex hull is exactly the next polygon. Use two inequalities per hinge segment elsewhere, Cartesian products for sums, linear maps for substitutions and translations for linear corrections. For (2) map the polygon to the two strictly positive coefficients. Scale a lift for each signal by its own coefficient, multiplying the right sides by that variable, and add the outputs. Division by the positive coefficients proves exactness. This yields the same order of sparse encoding cost.

**Attribution.** The [prior matching and polygon calculation](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/deep-summand/depth.md) at `bb5e533ce46c6439ec5c783fd82d2e5d04d83891` already gives a depth estimate for two supplied terms and a fold with a shared midpoint. The [height repair](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-depth/review.md) at `3fd99ebb189017c28d3c74b81a08be85f2eaead3` controls paths skipping old layers. [Bogomolov et al., Lemma 1](https://arxiv.org/pdf/1401.8138v2#page=3) give a logarithmic lift for consecutive cyclic polygons. [Telgarsky, Lemma 3.2](https://arxiv.org/pdf/1602.04485#page=6) bounds univariate complexity for semi-algebraic gates. [Hertrich and Loho, Theorem 4.1](https://arxiv.org/pdf/2411.03006v4#page=12) give the factor-four virtual extension bound for rank-two maxout size. None of these comparisons is used as a premise. The point here is simultaneous, locally minimum work on disjoint faces at the specified prices, including the identity of every surviving scalar kink. Priority is open.

**Replay** from the repository root.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/path-overlap
python3 -B "$d/replay.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Fold.lean"
)
```

[Exact checks](replay.py) compare 4,046 fold values with the direct tiny polygons and isolate 247 switches through seven levels. For six labels and four suffix gates they test 4,320 prefix centers, 30 conflicts and 8,700 perturbations. [Fold.lean](Fold.lean) verifies the reflection identity, dyadic maximum by induction, right-inverse arithmetic and fractional capacity inequality. All four axiom lists contain only `propext`, `Classical.choice` and `Quot.sound`. The geometric construction, physical path and depth proofs are human arguments.

**Boundary.** A binary polytope cannot have one of these planar faces with more than four vertices. More generally projection onto a coordinate basis of the affine span bounds its vertices by two to the dimension of that span. The prescribed prefix face is a simplex, and a general conflict projection contains the independent-set data missing here. This example rules out a depth-only inference even with disjointness and wall visibility. A gain for the actual scalar target must use additional restrictions on the simultaneous directional functions.
