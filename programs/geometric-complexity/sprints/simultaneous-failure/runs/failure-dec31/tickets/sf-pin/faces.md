# Two incomparable rows can be separated on every encoded face

**PIN · Structural obstruction to the lower bound.** A single additional polytope can prevent even two incomparable rows from sharing a near optimizer at the actual supports. The obstruction survives arbitrary lift changes for the same bodies, auxiliary values, real projections, prices agreeing only at the tested columns and arbitrarily large perturbations invisible on those columns. It also works when translations are chosen separately for each column.

The price of this obstruction matters. From a positive lift with $b$ inequalities the additional polytope uses $`b+2s(b)`$, where $`s(b)=O(b\log(2b))`$ is a sorting network size. The logarithm can exceed the subcubic budget. Section 5 distinguishes the implication this refutes from the [unrestricted question](../../../../SPRINT.md).

The [ordinary padding bound](incidence.md) treats the cost gap for large groups. It gives a different conclusion at total cost at most $a+2b$.

## 1. A statement about faces

Write $`F_X(w)`$ for the whole face attaining support $`h_X(w)`$ of a nonempty polytope $X$ and $`L_X(w,x)=h_X(w)-w\cdot x`$. Suppose $`R=C+Q`$ for any real polytopes in the same space. Use any real lift of $R$ with $b$ inequalities, equations free, arbitrary affine output and possibly unbounded fibers. For all nonzero-dimensional $R$ there is a polytope $H$ of the cost above with this property for **all** real prices $u,v$.

```math
 F_H(u)\cap F_H(v)\ne\varnothing
 \quad\Longrightarrow\quad
 F_C(u)\subseteq F_C(v)\ \text{ or }\ F_C(v)\subseteq F_C(u).        \qquad (1)
```

In fact the same nesting holds for $R$. A common maximizer in $R$ alone need not give nesting. For example two adjacent edges of a square intersect but are incomparable.

An equivalent obstruction in terms of losses will be useful. Fix any finite $`W\ge0`$. One constant $`M\gt0`$ suffices so that **every** pair of prices admitting $`x,y\in C`$ with

```math
 L_C(u,x)=L_C(v,y)=0,\qquad L_C(v,x)\ge1,\qquad L_C(u,y)\ge1          \qquad (2)
```

satisfies

```math
 L_{MH}(u,z)+L_{MH}(v,z)\gt2W\qquad(z\in MH).                       \qquad (3)
```

Here (3) is the quantitative conclusion needed from (1). No lower bound on the angle of the two prices is assumed. In particular they can have a common leading component many orders of magnitude larger than their distinguishing components.

## 2. Why one list of ranks works

Parametrize the affine hull of the lift. Quotient by lineality by taking a linear complement. The output kills the discarded directions by boundedness. The resulting polyhedron $`Y=\{y:Ay\le g\}`$ is full dimensional, pointed and has output $`Py+p`$. Drop constant rows. We continue to denote the remaining count by $b$ and can pad the sorting network if needed. The rows span the dual of the lift space. There is a point satisfying all inequalities strictly.

Let $`\Pi_b`$ be the convex hull of all permutations of $`1,\ldots,b`$. Use a generic vector $`d\in\mathbb R^b`$ and a sufficiently small fixed $`t\gt0`$. Consider the set of outputs

```math
 H=\{Py+p:\ \exists r\in\Pi_b,\ Ay\le g+t d-t^2 r\}.                 \qquad (4)
```

This is an adversarial test of a geometric lower-bound step. Its definition uses the given lift, including its actual inequality normals. The $b$ displayed inequalities and [Goemans, Theorem 3, p. 4](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4) ([journal](https://doi.org/10.1007/s10107-014-0757-1)) give the stated count. The latter charges two inequalities per comparator and includes the asymptotic sorting network bound.

For every row basis $B$ write $`A_B`$ for its invertible matrix. The candidate vertex for that basis is $`A_B^{-1}(g_B+t d_B-t^2 r_B)`$. At every row $`i\notin B`$ its slack has constant term and linear coefficient

```math
 g_i-A_i A_B^{-1}g_B,\qquad d_i-A_i A_B^{-1}d_B.                   \qquad (5)
```

Take $d$ so all the latter coefficients are nonzero, possible since the coefficient of $`d_i`$ is one. There are finitely many bases and rows, and the quadratic coefficients are bounded over $`\Pi_b`$. Hence a single positive $t$ fixes each sign by the first nonzero term in (5), uniformly in $r$. Strict feasibility also persists. Thus any basis feasible at one $r$ is feasible at every $r$, has no other tight rows there and was feasible at $`t=0`$. Original degeneracies are allowed. The recession cone of each fiber stays the same, and the joint recession directions have zero $r$ component and zero output. This proves that $H$ is a nonempty polytope, since projections of polyhedra are polyhedra.

Suppose $u,v$ share an optimizer of (4). Fix one preimage including the same $r$ for both prices. In that fiber the common maximizing face contains a vertex by pointedness. Let $B$ be its basis. Write $`P^\top u=A^\top\lambda`$ and $`P^\top v=A^\top\mu`$ using nonnegative multipliers supported in $B$, by the normal cone formula. These vectors are independent of $r$ for this basis. Against **every** other $`r'\in\Pi_b`$ the same basis is feasible, so its objective value at $u$ is

```math
 u\cdot p+\lambda^\top(g+t d)-t^2\lambda^\top r'.
```

Consequently $r$ minimizes both $`\lambda^\top r'`$ and $`\mu^\top r'`$. Any permutation in a convex decomposition with positive weight minimizes both. Under that strict ranking every positive coefficient precedes every zero coefficient, since exchanging an inverted pair strictly decreases the corresponding cost. The two positive supports are initial segments of **the same** order.

Back at $`t=0`$ the old vertex for $B$ is feasible. The maximizing face at $u$ in $Y$ is exactly the simultaneous tight set of the rows with $`\lambda_i\gt0`$, by summing the nonnegative slacks. The analogous assertion holds at $v$. These original faces are nested in reverse support order. Taking their outputs preserves inclusion. Finally $`F_R(u)\subseteq F_R(v)`$ implies $`F_C(u)\subseteq F_C(v)`$ by adding any maximizer of $Q$ at $u$ to each maximizer of $C$ there and using nonnegative deficits at $v$. This proves (1) including prices in lower-dimensional cones. It makes no simplicity assumption on the starting presentation or its image.

## 3. Uniform loss even under changes of scale and display

The least joint loss in $H$ is

```math
 J(u,v)=h_H(u)+h_H(v)-h_H(u+v).
```

It is nonnegative, with zero exactly for common optimization. In (2) one may replace $x$ by a vertex of $C$ winning at $u$ and losing at least one at $v$. Use a convex decomposition of $x$ and take a vertex with at least its average loss. Do the same for $y$. For each of finitely many vertex pairs the constraints on the two prices now give a closed polyhedron, since both support values of $C$ are specified by winners. Further split according to winning vertices of $H$ at $`u,v,u+v`$, using weak inequalities. On each nonempty piece $J$ is linear and bounded below. It attains its minimum there even if the price set is unbounded. This minimum is positive by (1) and (2). The least such value $`\eta`$ over the finite list is positive. Take $`M\eta\gt2W`$. If (2) is impossible, any $`M\gt0`$ works.

Apply any finite sequence of common exposed faces and linear maps to $`C,Q,R,H`$, allowing translations assigned consistently. Pull back the terminal prices and earlier exposing prices to the original space. Combine in lexicographic priority, with the terminal price last at coefficient one. This uses finite positive weights on the earlier prices. On the finite generating sets of all bodies choose each preceding coefficient large enough to dominate every later comparison that could reverse a strict earlier comparison. This can be done backwards for both terminal prices at once. Projected optimizers and columns can be lifted to points surviving all earlier ties. At each such point the terminal loss equals the original loss for the combined price, because every preceding term is constant on the surviving set. For a common terminal point choose **one** preimage. Affine constants cancel. Thus (2) still implies (3) at the terminal display with the very same $M$. The argument also permits distinct large terms added to the two prices whenever their resulting actual supports and column gaps satisfy (2).

## 4. Consequence for the adaptive embedding test

Take $`C=C_n`$, the hull of the singles and pair products of all binary words. Use $`D=n(n+1)/2`$. Begin with any pair and apply the following adversarial padding before any group choices.

```math
 Q'=Q+R+MH,\qquad R'=2R+MH=C+Q'.                                    \qquad (6)
```

The $R$ in $`Q'`$ ensures a copy of the target survives as a summand after **every** common exposure and projection. In particular the negative term is full dimensional whenever the terminal target is. The conclusion below only uses the $`MH`$ component. Each group may choose a new sequence of these operations and new data after seeing both lifts. Use the resulting bodies in that group.

Take all nonempty rows $`A\subseteq[k]`$, with any real prices and positive scales. On the terminal target use points $`c_B`$ fixed within a group and normalized target support slacks zero at a single hit and at least one on disjoint pairs. No other entries are required. Allow **one negative point per column** $`q_B`$, also fixed within a group. Require only that the actual negative support deficit divided by the row scale be at most $W$ on the single hits. This is necessary for the usual bounded loss on translated points $`c_B+q_B`$ in target units. A signed common offset outside the body or a new support after tightening is a different test.

Suppose two assigned rows $`A,A'`$ are incomparable. Choose $`i\in A\setminus A'`$ and $`j\in A'\setminus A`$. After dividing the prices by their respective scales, the two singleton points $`c_{\{i\}},c_{\{j\}}`$ give exactly (2). But $`B=\{i,j\}`$ hits **each** row once. Decompose its one $`q_B`$ according to (6) in the terminal bodies. The same component in $`MH`$ has both losses at most $W$ since all component losses are nonnegative. This contradicts (3). One needs just the singleton and doubleton columns, so the same argument applies to sparse panels with the empty word and extra origin allowed.

Hence each group is a chain, containing at most one row of each cardinality. In particular

```math
 L\ge \binom{k}{\lfloor k/2\rfloor}\ge\frac{2^k}{k+1}
 \quad(k\ge2).                                                       \qquad (7)
```

This also holds for fractional covers by weighting the middle layer. For a fraction $`1/D`$ of the $`2^m-1`$ rows of a panel one needs at least $`(2^m-1)/(Dm)`$ groups by the chain length. These costs already exhaust the [grouped lower bound](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-check/review.md) at its stated scales. One cannot absorb the loss by changing the auxiliary equations or choosing the encoding after the price tests. Even a formulation with separate factor blocks or a different lift of the same two bodies has the same obstruction.

## 5. Physical costs and the unresolved step

With starting costs $`a,b`$, (6) pays at most $`a+b+(b+2s(b))`$ and $`b+(b+2s(b))`$, respectively. The total is

```math
 a+4b+4s(b).                                                        \qquad (8)
```

The argument disproves a budget-independent geometric pinning implication even with column-dependent near optimizers. It also shows that the raw obstruction can occur at subcubic order **if** there is any sequence with $`a+b\log(2b)=o(n^3)`$. In particular this would apply at the counting scale. It does not exhibit a subcubic pair. With only $`a+b=o(n^3)`$, (8) may be too high. For example the number $`n^3/\sqrt{\log n}`$ passes the latter test as a putative positive budget. Sorting that many slots would exceed cubic order.

There is a reason to distinguish truncating the lift from separating prices in the output. On the positive orthant in $b$ dimensions, a polytope whose minimizing faces can intersect only for costs with nested positive supports needs at least $`b!`$ vertices. Indeed for each permutation use a cost with that strict order, with successive positive coordinates decreasing on successively smaller scales. The optimizing vertex is then common to the successive lexicographic prefixes in the following sense. For each prefix use its own cost, with all later coefficients zero. Finite vertex comparisons allow one sufficiently small geometric ratio so that every final minimizer minimizes each prefix. A vertex used for two permutations would then minimize for two distinct equal-size prefixes, which have incomparable supports. This gives the factorial count and at least $`\log_2(b!)`$ inequalities by counting tight sets. The argument charges a device that handles **all** coefficient orders. The pullbacks of output prices form a much smaller set, so this is no lower bound on the cost of a general separation in the output.

The cubic decision remains open. To use the exposure approach on arbitrary cheap pairs one needs a step using the actual budget that defeats this obstruction, or a way to move beyond original support deficits. In particular the product presentation of (6) allows one to fix the same point of the extra factor in all preimages. Simultaneous right-side tightening then freezes its image. Each inequality of that factor is tight there after tightening, so any further feasible displacement is a recession direction of its original system and has zero output. This is why the result gives **no** impossibility claim for the signed offset test, for reoptimized supports after tightening or for removing a common summand.

## 6. Comparison and verification

* [Earlier padding](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) at `9a6915411e271543cc4797fdfd0969ec83aba1d9` preserves old tightening witnesses. [The count encoding](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-geometry/motion.md) at `af6431a02646610fb66bba03ae6e403016e486a1` defeats comparisons of the **output coordinates**. Here comparisons involve multipliers for lifted inequalities and the whole old face is ordered. [Earlier angular protection](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/large-loss-width/balls.md) at `0c9e1b4bd51109481d149f2e6f002753c13f4946` uses a positive lift at a polynomially larger number of labels. The present obstruction uses one at the original size and needs crossed winners. It permits collinear prices with the same face to share an optimizer. The [grouped review](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-check/review.md) cited for comparison is at `b68593cc3391d01059190648b0045c729fdae37e`.
* The external cost input is [Goemans](https://link.springer.com/article/10.1007/s10107-014-0757-1), published online 14 February 2014, volume 153 (2015), Theorem 3 in the author copy cited above. I checked its statement, without auditing the sorting network bound. Generic right-side perturbation and full truncation are classical. Compare [full truncation and the dual barycentric subdivision](https://page.math.tu-berlin.de/~joswig/teaching/VL%2BSE-Convex%2Bgeometry%2Brelated%2Bto%2BHamiltonian%2Bgroup%2Bactions-WS17/BMS%2BIMPAN-Exercises.pdf#page=4), [Kaibel and Walter on simple extensions](https://arxiv.org/pdf/1311.3470v2#page=2) and [the weak summand criterion, Theorem 2.4](https://arxiv.org/pdf/1904.11029v2#page=5). Our perturbation need not preserve the projected polytope. It preserves the implications about its original optimizing faces by (5).
* Search on 31 December 2026 covered the program and local history, semantic search, the academic graph and public sources for incomparable faces, normal fans, truncations, extension complexity and permutahedra. Snapshots include arXiv 316 through 29 December, CS S2AG of 10 November and Crossref to arXiv of July. Citation and reference searches included the Goemans DOI, both editions of Kaibel and Walter and arXiv 1904.11029. No matching arXiv edition of Goemans surfaced, the last identifier had no resolved S2AG corpus link, the history index warned of staleness, and some reference lists were empty. Priority and independent review are open.

Run from the root with $D$ in the shell denoting the ticket directory.

```sh
D=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-pin
python3 -B "$D/check.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Orders.lean")
node graph/github_math.cjs "$D/faces.md"
```

[Lean](Orders.lean) checks the exchange, support nesting, old weighted gaps, impossibility of crossed old gaps from a shared optimal permutation, loss scaling and label inclusion. All six declarations passed Lean 4.19.0 at trust zero with only `propext`, `Classical.choice` and `Quot.sound`. The parametric polyhedral argument, uniform minimum, projections, counting and resource bounds remain hand proofs.

[Integer checks](check.py) use all 720 permutations for a nonsimple square pyramid with a hidden ray, checking basis stability and the crossed gaps for 7,188 incomparable and 3,987 nested price pairs. They include leading coefficients of magnitude $`10^{30}`$ on the base exposure. The label check covers 145,750 incomparable pairs through nine bits and their two crossed singleton gaps. These finite examples cannot establish the asymptotic statement.
