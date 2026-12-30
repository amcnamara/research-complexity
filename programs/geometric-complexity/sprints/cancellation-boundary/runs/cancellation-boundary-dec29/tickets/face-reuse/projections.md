# Changing the output projection

[One old face](cycle.md) now gives a second way of charging recovery. Here the projection may discard or change every old answer. The price is a hypothesis on the negative summand. This test uses only the old-coordinate target $`D_\sigma=\pi F_{P+Q}(a_\sigma)`$. All newly scored products have vanished from that target.

Fix $`N\ge4`$, $`r=N(N-3)`$ active labels and $m$ as in [the placement](cycle.md). This uses $r$ quadratic in the number of inputs, with no requirement to fix the copy order before the display is chosen. In fact the family of scores $`a_\sigma`$ is independent of the placement. For each sign query allow $L$ pieces whose convex hull is $`D_\sigma`$. A piece can do the following.

1. Take at most $`a\ge1`$ old faces $`G=F_S(w)`$ with independent old prices on $`S=P_0+\pi Q`$. The entire old hull is permitted.
2. In the old points and arbitrary shared variables, impose any equations and at most $k$ additional inequalities.
3. Return an arbitrary affine image in old coordinates. It need not be a recorded old point. There is no bound on dimension or precision. Affine images, sections and prices may be completely different from one piece to the next and between signs. Each piece is fixed for the entire tied set of the query.

Allowing fresh copies and systems also covers one common auxiliary polyhedron and using a variable repeatedly in the same piece. The bound counts the number of convex pieces and gives each its entire supply of $k$ inequalities, with no discount needed for the proof if the pieces share them. Each old polytope constraint sees the displayed old coordinates. An arbitrary unrelated lift whose hidden variables are reused elsewhere must be charged for that use.

## Bound

Let $`\rho(X)`$ denote the least uniform bound on the number of positive rectangles covering the positive entries of every finite matrix of affine functions nonnegative on $X$ evaluated at points of $X$. It counts no zero entry. Include rows that are strictly positive everywhere. Write $`q_0`$ for any upper bound on $`\rho(\pi Q)`$, for instance one plus the number of inequalities in any ordinary lift of that projection. Put

```math
 s=9m/2,\qquad E=2\left(\binom s2+sm+3m\right)+s+m,\qquad
 K=1+E+\binom E2+8m .
```

Let $u$ be the **same** old direction for every sign from [the cycle placement](cycle.md#routing-the-flags) and $`T_\sigma`$ the linear part of its affine decoding $`\Gamma_\sigma`$. Form just this negative output

```math
 Z_\sigma=T_\sigma F_{\pi F_Q(a_\sigma)}(u).
```

Assume its support on all real directions is given by a finite acyclic network of signed affine gates and maxima, with biases, constants and arbitrary reuse. Charge depth $d$ by maximum gates on a longest path counting also paths from constants. Let $`B\ge1`$ bound the sum over physical maximum gates of $`\binom{s_g}{2}`$ for arity $`s_g`$ including repeated slots. Take $`\ell=\lceil\log_2(2NB+1)\rceil`$. Then

```math
 N-d\ell\ge1\qquad\Longrightarrow\qquad
 L\big(a(K+q_0)+k\big)\ \ge\ (3/2)^{N-d\ell}. \qquad (1)
```

Only this projected tied part of the negative summand needs the network. A network for the entire negative support implies the assumption by successively taking one-sided derivatives and pulling directions back through the displayed linear maps. There is no implication from an arbitrary short LP to this assumption.

In particular with $`Q=\{0\}`$, even **one** projected diagonal query at minimal padded order forces $L$ or $k$ exponential in $`\sqrt r`$ for polynomial $a$. The claim applies simultaneously to every sign. It requires neither output fidelity nor a restriction of the old sources to the preparing face. With polynomial $`m,a,q_0,B`$ in $N$, this conclusion persists at $`d=o(N/\log N)`$. It includes adding any polynomial number of segments to both sides, of any directions and lengths. Each segment uses two ordinary inequalities and a maximum of two linear forms. Under common addition, $`Z_\sigma`$ adds the corresponding projected face of the added summand by separate maximization twice. Networks run in parallel, with comparison counts adding and depth the larger of the two. The old rectangle budgets also add. Adding an arbitrary cheap LP preserves [the earlier inequality bound](sections.md) in its faithful model, while (1) needs the separate negative premise.

## Upper price of all the pieces

Positive rectangles have the following elementary accounting.

* Faces and affine images cannot increase $`\rho`$. Pull functions back and choose one preimage per column. On a face extend the affine function to the whole ambient space, adding a sufficiently large multiple of the exposing slack to make it nonnegative on all remaining vertices. A Minkowski sum costs at most the sum of the two counts. Split the linear part across the summands, shift each by its own minimum and assign the remaining nonnegative constant to one side. Fix one decomposition per column.
* The convex hull of a union of $L$ polytopes costs at most the sum of their counts. Each column is one mixture of points from the polytopes. Use rectangles per component restricted to columns with positive coefficient there. A sum of nonnegative terms is positive exactly when some term is positive.
* Intersecting a product of polytopes and free variables with equations and $k$ inequalities, then projecting to a nonempty polytope, costs at most the sum of the input counts plus $k$, when there is at least one input polytope. Choose one feasible witness per output column. By affine Farkas on the full linear system, each pulled-back valid row is a sum of nonnegative multiples of the local inequalities and the $k$ extra slacks, an equation term and a nonnegative constant. Group the local contributions by input and absorb the constant into one such group. Each extra inequality contributes just one rectangle on rows with positive multiplier and columns with positive slack. This works for unbounded auxiliary variables and fractional couplings. With no polytope input use one extra rectangle for constants. This last argument proves the advertised bound on $`q_0`$ and handles pieces with no old constraint since $`a\ge1`$.

For the old display $`\rho(P_0)\le K`$ by [FACE's positive rectangles](https://github.com/amcnamara/research-complexity/blob/31e6f84c55f6f7cfd5fabf987014f16ff606865a/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/count.md#proof) and [the fixed matching identity](https://github.com/amcnamara/research-complexity/blob/6923aa97f56a7d0b3c994c195ac0594f4dca76ad/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/boundary.md#two-ports). In brief, the latter uses a direction-independent matching on $E$ labeled edges per configuration. A generator's old support deficit is the matching deficit plus nonnegative one-bit deficits depending on that bit and the first two flags. For the matching term one edge or two edges certify positivity by [Yannakakis, after Corollary 4](https://www.tcs.tifr.res.in/~prahladh/teaching/2011-12/comm/papers/Yannakakis1991.pdf#page=19). A tight nonnegativity row is violated as an equality by using the edge. A universally tight odd cut crossed more than once is witnessed by any two crossing edges used together, by odd parity. The bit terms need at most eight triples per bit. Include a rectangle for nontight valid rows. Extend the resulting cover to mixtures by marking a column wherever some positive-mass generator is marked, using a fixed decomposition independently of the row. Thus $`\rho(S)\le K+q_0`$. The rules give $`\rho(D_\sigma)\le L(a(K+q_0)+k)`$.

## Lower price through the old coordinates

Take the face of $`D_\sigma`$ exposed by $u$ and then apply the decoder. With the affine shift included only on the first component,

```math
 \Gamma_\sigma F_{D_\sigma}(u)= C_N+Z_\sigma .
```

The argument below uses the restriction in [the independent depth review](https://github.com/amcnamara/research-complexity/blob/8cc0adacd0a635709d6830de6c9320275e05a665/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-depth/review.md) with its path correction. That review concerns the cited depth result. For this application we track positive rectangles directly under the same faces and projections.

At a stage with $j$ inputs and positive remaining depth, retain $`j-\ell`$ bits $x$ and use the others as a binary register $y$. Choose the normal given by the multilinear expansion of

```math
 -\left(\sum_i w_i x_i-\sum_{t=0}^{\ell-1}2^t y_t\right)^2,\qquad
 w_i\in\{0,\ldots,2B\}.
```

Every word $x$ extends with zero deficit by the register range. Projection to singles and pairs of $x$ after maximization therefore leaves the smaller correlation polytope. Each first maximum, meaning one without a maximum ancestor, receives affine inputs. For comparisons whose slope difference remains visible on the retained coordinates, the corresponding difference on this grid is a nonzero polynomial of degree at most two. Its quadratic coefficients are the visible differences up to sign and factors of two. The register part has degree at most one. At most $B$ such polynomials occur. Their product has degree at most $2B$ and cannot vanish everywhere on this grid by the univariate root bound in successive variables.

At a surviving normal take the face of the **sum** and project. On the negative support take the one-sided directional derivative along pulled-back inputs. It equals the support of the projected negative face by maximizing first the intercept and then the slope among all tied vertices. Along each ray the same rule differentiates the network. Use the linear parts at affine nodes and maxima over all winning slots at maximum nodes. Each first maximum becomes linear because surviving slopes agree. The new height at a node of old height $h$ is at most $`\max(0,h-1)`$ by induction, even on wires skipping a maximum. The comparison count does not increase. This decreases the depth and cannot increase the positive rectangle count.

After at most $d$ steps the negative support is linear by homogeneity, so the final output is a translate of $`C_j`$ with $`j\ge N-d\ell`$. By [Kaibel and Weltge, Lemmas 1 and 2](https://arxiv.org/pdf/1307.3543v6#page=3), $`\rho(C_j)\ge(3/2)^j`$. Indeed the rows $`(1-\sum_{i\in A} x_i)^2`$, multilinearized on the correlation coordinates, are nonnegative, positive at disjoint pairs and zero at single intersections. The empty row is the constant one and is allowed in $`\rho`$. Each rectangle avoiding the zeros contains at most $`2^j`$ of the $`3^j`$ disjoint pairs. This proves (1).

## Other tests of the negative premise

A second fully geometric version of (1) replaces $`d\ell`$ by the dimension $t$ of $`Z_\sigma`$, with $`N-t\ge1`$ and no network assumption. Choose $t$ coordinate forms independent on its direction space. In $`C_N`$ pin one incident bit to zero per chosen coordinate, including the bit itself for a single. The resulting face has at least $`N-t`$ free bits. Its direction space is zero on all selected coordinates, so intersects that of $`Z_\sigma`$ only at zero. First expose this pinned face on the sum, then choose a generic direction annihilating its space. The added component reduces to a point because every nonzero remaining difference can be separated by some such direction. Project to the free coordinates and use the same terminal bound. This is the binary pinning principle of [the local rank argument](https://github.com/amcnamara/research-complexity/blob/e0f51f10ec2fd7f33230d68b56eb276bbd3ff139/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/local-classes/rank.md). A box can defeat a low-dimensional premise while still passing the shallow support test.

On the prepared old face $H$ alone with zero addition, ordinary lift size already gives $`L(4\binom N2+k+1)\ge(3/2)^N`$ for one old input per piece by the tree description and the convex-hull union bound. The unrestricted old sources in (1) include the whole mixed two-port polytope with all matching choices. Using the tree count for those sources would lack justification.

The [coupled matching comparison](https://github.com/amcnamara/research-complexity/blob/3209fe62638f13a3b5c60df5588f16f8cdaa650b/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-29-193616-matching-sections.md) already addresses affine coupling and much more general positive blocks, including finite-error tests, for a supplied correlation output. The placement here supplies that output **after deleting every third product from one signed diagonal face**. The estimate uses exact real tests only. It does not bound arbitrary negative LPs by a shallow representation. One can always charge the entire supplied positive lift as the auxiliary system, take the old zero price and impose the maximizing equation for free. This gives one piece at full lift cost. Indeed with no old variables used the rectangular upper bound is just that cost plus one. A stronger transfer would have to control the restricted negative support or force reuse of the old output with significantly fewer extra inequalities than that full cost. Correspondence of exposed faces alone supplies neither.

There is no formal check of the application in this note. [The cycle replay](cycle.md#check) covers the placement arithmetic. The earlier depth review and the component checks linked in the references do not review the new placement or this implication.
