# Independent check of triangular lifts and shared maxima

**Confirmed separately** for the dimension bound, bounded error, cube face lattices, common normal fan upstairs and common normal fan after projection. Here a tie concerns the whole maximizing face. Two labeled lifted vertices can have coincident images for just one cap, even while both maximize at both caps.

The linked parent is `uniform-cost` under `compile`. The pin is `4448b49025b64b90868e8493df51e546f64e0346`. I checked the [triangular proof](../uniform-cost/cubes.md), the [ray argument](../uniform-cost/audit.md#failure-tests) and [support certificate](../uniform-cost/Widths.lean) there. The pin records the full parent. The verdict covers only the assigned structural statement. It excludes encoding, uniform compilation, finite boxes and downstream influence.

I previously reviewed [the face count](../check-four/review.md), saw the sprint and opening assignments, and used ray limits, weak comparison cones and signed sharing. I disclosed that background and froze my tests before opening this proof. My checks use interval elimination for the value and feasible displacements for the normal fans.

## Dimension — confirmed

Fix a nonempty polytope $`P\subseteq\mathbb R^D`$ containing zero, with support $`h_P(w)=\max_{x\in P} w\cdot x`$. Let $G$ count the fewest physical binary maxima in any finite acyclic circuit of real affine operations and binary maxima computing this support on all real inputs. Affine operations, including arbitrary signs and biases, and reuse are free. Let $K$ be the least positive $k$ admitting one linear map $`\pi`$ with $`P+\pi(T_1)=\pi(T_2)`$, where

```math
T_c=\{t\in\mathbb R^k:0\le t_i\le U_i=b_i+\sum_{j\gt i}a_{ij}t_j\text{ for all }i\}.
```

All data are common except $`b_k=c\in\{1,2\}`$. Each $`U_i`$ must be at least one throughout the feasible suffix in each system. The coefficient $`a_{ij}`$ is $`A_{ji}`$ in the parent. Write $`v_i=\pi(e_i)`$. Both systems are nonempty and bounded by backward induction. Each feasible suffix permits every point of a nonempty compact interval for the next earlier coordinate, and the endpoints vary continuously over a compact suffix.

**Eliminate the coordinates in increasing order.** Start with $`u_j=w\cdot v_j`$. At step $i$ let $`z_i`$ be the current coefficient of $`t_i`$ and put $`r_i=\max(0,z_i)`$. For any fixed later suffix, maximization in $`t_i`$ gives exactly

```math
b_i r_i + \sum_{j\gt i} a_{ij} r_i t_j .
```

This adds the first term to the constant and updates each later coefficient. Every suffix is still available after elimination. All maximizers lift back by choosing the upper endpoint for positive $`z_i`$, the lower for negative $`z_i`$, and any feasible value for zero. Thus

```math
z_j=u_j+\sum_{i\lt j}a_{ij}r_i,\qquad
h_{\pi(T_c)}(w)=\sum_{i\lt k} b_i r_i+c\,r_k .
```

The $`r_i`$ are common to both caps. The difference costs just the $k$ physical maxima computing $`r_k`$, regardless of fan-out. If the Minkowski identity holds then $`h_P=r_k`$, so $`G\le k`$. This argument does not require solving either lift as a separate primitive.

**Reverse direction.** A finite exact circuit exists by taking the maximum over the vertices. Choose a circuit attaining the minimum and remove biases as proved below. Process its $G$ physical maxima once in topological order. At a gate with operands $A,B$ retain the linear expression $B$ and one new value $`\max(0,A-B)`$. Every affine wire is now linear in the raw input and earlier retained maximum values. Substitution stops at these values. In particular, bypass paths, repeated inputs and opposite signs only change coefficients. The last linear readout $f$ can also use raw inputs. Append $`\max(0,f)`$, which equals $f$ since $`0\in P`$. These $`G+1`$ rows have the displayed recurrence, with the raw coefficients giving the columns of one linear map.

To check common padding independently, take $`M_k=2`$ and use the two signs separately, working backwards with $`s_+=\max(0,s)`$.

```math
b_i=1+\sum_{j\gt i}(-a_{ij})_+ M_j,\qquad
M_i=b_i+\sum_{j\gt i}(a_{ij})_+ M_j .
```

Every feasible suffix in either system satisfies $`0\le t_j\le M_j`$ by induction, whence $`1\le U_i\le M_i`$ even away from optimizing corners. The parent's symmetric padding also works by the triangle inequality. The support difference is therefore $`h_P`$ in every direction, giving the Minkowski identity by separation of compact convex sets. This proves existence and $`G\le K\le G+1`$.

**Boundary cases.** For $`P=\{0\}`$ take $`G=0`$, $`K=1`$ and the zero map. The segment $`[0,1]`$ attains $`G=K=1`$. The centered segment $`[-1,1]`$ has $`G=1`$ since its support is $`\max(w,-w)`$ and is not affine. Dimension one would give the difference $`\max(0,vw)`$, which vanishes on a half-line. Hence $`K=2`$. One witness uses $`a_{12}=b_1=1`$ and $`\pi(t)=2t_1-t_2`$. The extra row is sometimes necessary even for nonzero output.

## Bounded error on all real inputs — confirmed

For any such circuit divide every signal at $`\lambda w`$ by $`\lambda\gt0`$. Inputs become $w$, affine biases become the bias divided by $`\lambda`$, and binary maxima commute with positive scaling. Finiteness, acyclicity and continuity give the graph with all biases removed in the limit, even when comparisons converge to ties. The output error is at most $`E/\lambda`$ by homogeneity of support, for the fixed finite bound $E$. Thus an exact graph exists at the same physical count. Every exact graph already meets the error requirement, proving equality of the minima.

## Cube structure and normal fans — confirmed

The following checks work without assuming a target identity. For each coordinate prescribe a fraction in $`[0,1]`$ of its current width. Back substitution realizes every such pattern. Strictly positive widths ensure the fractions $`0,1/2,1`$ realize exactly lower, neither or upper tight. Thus every consistent selection of endpoint equalities defines a distinct nonempty face, and requiring both endpoints at one coordinate is impossible. These exhaust faces because a polyhedron face is given by its tight rows. Inclusion reverses addition of requirements. With the empty face this is the cube lattice, and the all-interior choice gives full dimension.

**Normal cones including ties.** Match a feasible point $x$ at one cap to a point $y$ at the other with the same fractions. They have identical active rows and all row normals are unchanged. For any feasible $z$ in the second system, $`z-y`$ points inward or along every active row at $x$. All other rows have slack. Thus $`x+\epsilon(z-y)`$ is feasible in the first system for sufficiently small $`\epsilon\gt0`$. If a linear price is maximized at $x$, it must give $z$ no more than $y$. The converse follows by swapping the systems. This proves equality of normal cones at matched points without any genericity assumption.

Let $`F_c(u)`$ denote the whole exposed face of $`\pi(T_c)`$ at price $u$. For all prices $u,v$,

```math
F_1(u)\subseteq F_1(v)\quad\Longleftrightarrow\quad
F_2(u)\subseteq F_2(v).
```

Indeed take any lift of a maximizer for $u$, match it by fractions and use the price $`u\circ\pi`$. Apply the assumed inclusion in the other image and transfer back with $`v\circ\pi`$. A projected maximizer makes every lift optimal for the composed price. No injectivity is needed. For fixed $u$, the admissible $v$ form the closed normal cone of the face. Hence the projected normal fans agree, including lower-dimensional cones and lineality. The identity map gives the same conclusion upstairs.

## A projection that changes coincident points

[Exact endpoint tests](endpoints.py) use the following widths in order and a common map to the plane.

```math
U=(4+t_2-t_3+t_4,\ 1+t_4,\ 3-t_4,\ c),\qquad
\pi(t)=(t_1-t_4,\ t_2-t_3-t_4).
```

The minimum of each width over both systems is at least one, using $`0\le t_4\le2`$ and $`t_3\le3-t_4`$. At price $`(x,y)`$ the first three maxima are $`a=x_+`$, $`b=(y+a)_+`$ and $`d=(-y-a)_+`$. The shared value $a$ enters with opposite signs. The last maximum is $`(a+b-d-x-y)_+=|x|`$ because $`b-d=y+a`$. The difference is support of a horizontal segment. Adding one inside the second maximum changes the output by at most one. On every positive multiple of $`(1,-1)`$ that comparison is then strict, while its homogeneous limit ties.

Label corners by lower or upper choices in coordinate order. At $`(-1,0)`$, labels `0001` and `0111` both maximize for both caps. At cap one their images coincide at $`(-1,-1)`$. At cap two they are $`(-2,-2)`$ and $`(-2,0)`$ on the same maximizing edge. Here the common endpoint rule preserves all maximizing corner labels, and the fans preserve face incidences. Coincidences among projected points can change.

The script prescribed each of the $`3^4`$ adjusted sign patterns and checked both sets of 16 corners by direct dot products. On $`\{-2,-1,0,1,2\}^2`$ it found nine exposed image faces and checked all 625 ordered price pairs for face inclusion. These are finite tests. The arguments above cover arbitrary real prices.

## Formal coverage and replay

[ProjectedFaces.lean](ProjectedFaces.lean) formalizes suffix realization, matching, small feasible displacements and equality of the two image face inclusion tests. `projectedFans` assumes common linear width coefficients, suffix dependence, strictly positive widths on feasible suffixes and any common linear projection. It needs neither the value recurrence nor a full-rank map. The assigned width bound implies its strictness hypothesis. The interpretation as a cube lattice, circuit conversion, minimization and ray limit are hand arguments.

I also replayed the pinned `Widths.lean`, which verifies the gap, endpoint criteria and shared cancellation given the gate equations and feasibility. On Lean 4.19.0 both checks passed at trust zero. All printed declarations in both files use only `propext`, `Classical.choice` and `Quot.sound`.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets
rev=4448b49025b64b90868e8493df51e546f64e0346
python3 -B "$d/check-triangular/endpoints.py"
(
  set -e
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/check-triangular/ProjectedFaces.lean"
  git show "$rev:$d/uniform-cost/Widths.lean" | "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin
)
```

## Comparison and remaining gap

[Black et al., Hexagon v1, Proposition 10.2](https://hexagonmath.org/pdf/2612.00451v1#page=23) gives a conversion for bias-free rational rank-two networks. Its dual systems in [equation (35)](https://hexagonmath.org/pdf/2612.00451v1#page=24) already share a map and differ in the right side. At the last node the sum of its two nonnegative dual variables is one in one system and zero in the other. That step alone gives no strictly positive width in both. [Hertrich and Loho, arXiv v4, Theorem 4.1 and Proposition 4.2](https://arxiv.org/pdf/2411.03006v4#page=12) give the earlier size comparison via two monotone networks. The present check counts signed shared maxima against the dimension of this specific strict pair in both directions. Neither source is needed as a premise.

The comparison used program and semantic searches, the primary texts and a sample of local citation and reference records under `arxiv:2411.03006` and `doi:10.1137/25M180130X`. Coverage includes arXiv 316 through 29 December 2026, S2AG CS of 10 November, July Crossref links and selected December refreshes. The journal lookup gave incoming links only. The Hexagon comparison is version-specific. Priority remains open.

The reverse estimate uses the common triangular coordinates, common projection and single last displacement. It gives no conversion from arbitrary real pairs at comparable cost. A separate test for that transfer would have to price the change to these coordinates, including any increase in dimension. The result here counts physical maxima and dimension only.
