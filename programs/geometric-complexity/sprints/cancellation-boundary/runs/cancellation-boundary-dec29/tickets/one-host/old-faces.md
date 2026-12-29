# Covering a new exposed face with old objectives

**A bound after arbitrary common addition.** On the specified mixed display, reveal $`r\ge1`$ third products. A single score using them selects an exposed face. After deleting those products, covering even the **vertices** of the projected face with faces exposed by old scores, without overshooting one signed test by more than $`\delta\in[0,r]`$, needs at least

```math
2^{r-\lfloor\delta\rfloor}
```

old faces. This holds after any Minkowski addition, with the bound attained for zero addition. Covering the entire projected face as a set forces overshoot at least $r$ even with unlimited old faces. This is a constraint on reusing optimizing faces with fixed observations. It applies on the matching control too.

## Objects and test

Use the [retained lists](faces.md) or their reduced coordinates. Let $P$ be the mixed two-port hull with those $r$ products restored, $`\pi`$ their deletion and $`P_0=\pi P`$ the two-port hull. Index the active bits by $`i=1,\ldots,r`$, relabeling for this note. Write $`x_i`$ for the bit, $`y_i`$ for its own-exit flag on the third row and $`w_i=x_i y_i`$ on configurations. Maximize

```math
a=\sum_{i=1}^r (2w_i-x_i-y_i).
```

Each summand is minus the XOR. Thus the winning configurations have $`x_i=y_i`$ for every $i$. Let $Q$ be **any nonempty polytope** in the coordinates of $P$ and write $`R=P+Q`$. For any polytope $K$ let $`F_K(u)`$ denote the maximizing face in direction $u$ and $`h_K`$ its support function. Put

```math
A=\pi F_P(a),\qquad B=\pi F_Q(a),\qquad
D=\pi F_R(a)=A+B,\qquad S=\pi R=P_0+\pi Q .
```

The face formula follows by separate maximization. In old coordinates choose a single test $`\psi=\sum_i \eta_i(x_i-y_i)`$ with any fixed signs $`\eta_i=\pm1`$. It vanishes on $A$, so $`h_D(\psi)=h_B(\psi)`$. Let $`G_1,\ldots,G_L`$ be exposed faces of $S$, allowing the whole polytope. These are precisely projections of optimizing faces in $R$ for old scores, since pulling a direction back along $`\pi`$ preserves every tie. Require

```math
\mathrm{vert}(D)\subseteq\bigcup_{j=1}^L G_j,\qquad
h_{G_j}(\psi)\le h_D(\psi)+\delta\quad\text{for each }j .
```

Only this one upper bound on extraneous answers is needed. Exact containment of the old faces in $D$ would imply it with $`\delta=0`$. The old scores may be chosen after seeing $Q$ and may use every retained auxiliary weight. There is no bound on their magnitudes or any requirement of a single decoder for the different faces.

## Why the summand cannot erase the vertex count

Choose no internal row pairs, fix the other bits, and fix each undesignated row's exit. On each active third row choose either its own label or a fixed alternative. With $`x,y`$ varying independently this gives $`2^{2r}`$ configurations. By the row table every old coordinate on them is affine in $`(x,y)`$. The two old cross products per active bit use fixed flags. The third rows have **no** old cross product. The singles recover $`x,y`$. Thus these old vectors span an affine copy of the full cube, regardless of what other choices the old hull permits.

For every binary word $z$ of length $r$, take the diagonal label with $`x=y=z`$ and denote its old vector by $`p_z`$. It is a vertex of $A$, because it is a binary point in a hull of binary points. There exists a vertex

```math
d_z=p_z+q_z\in D,\qquad q_z\in F_B(\psi).
```

Indeed $`F_D(\psi)=A+F_B(\psi)`$. A direction exposing $`p_z`$ uniquely on $A$ exists, for example by signing the coordinates of that binary point. Perturb within that open set to expose a unique point on $`F_B(\psi)`$ as well, avoiding the finitely many proper tie hyperplanes. This gives a vertex of the face and hence of $D$. Exposed sum vertices have unique decompositions because a direction exposing one point forces both component faces to be singletons. In particular all $`d_z`$ are distinct. The points $`q_z`$ can differ with $z$. Picking a single point of the summand beforehand might not give sum vertices.

Now fix $`G=F_S(u)`$ and the nonempty set $W$ of words whose $`d_z`$ lie in $G$. For every such word,

```math
p_z\in F_{P_0}(u),\qquad q_z\in F_{\pi Q}(u).
```

Otherwise the score of that sum would be strictly suboptimal. The restriction of $u$ to the cube has form $`\text{constant}+\alpha\cdot x+\beta\cdot y`$. If a bit varies on $W$, both corresponding coefficients must vanish since both values of each variable occur at a maximum on a cube. Let $k$ count all indices where both coefficients vanish. Then $`|W|\le 2^k`$. Keep one covered diagonal label on the other coordinates. At each of these $k$ indices choose $`(1,0)`$ for positive sign or $`(0,1)`$ for negative sign. The resulting old vector still maximizes $u$ on $`P_0`$ by equality with the diagonal maximum. Add **any one** of the $`q_z`$ already in the old summand face. This point belongs to $G$ and has $`\psi`$-score $`k+h_B(\psi)`$. It follows that

```math
|W|\le 2^{\lfloor\delta\rfloor},\qquad
L\cdot 2^{\lfloor\delta\rfloor}\ge 2^r .
```

For $`Q=\{0\}`$, fix both $`x_i`$ and $`y_i`$ to the same prescribed bit on $`r-\lfloor\delta\rfloor`$ indices. Use all words on those indices. Each fixing is one old face by adding signed singleton scores. They cover every vertex of $A$ because that vertex comes from a winning binary configuration. The free indices allow excess at most $`\lfloor\delta\rfloor`$. At zero tolerance the union is contained in $A$, since every contributing generator satisfies all equalities. The upper bound uses an exponential family of directions, each with coefficients of magnitude one.

## Covering mixtures is stronger

Suppose the old faces cover **all points** of $D$. A face containing any relative interior point of $D$ contains $D$ by the maximizing equality along line segments. This already forces $`k=r`$ and hence excess at least $r$. In fact such a face contains $`P_0+B`$.

To see the stronger claim, its exposing direction $u$ must maximize on all of $A$ in $`P_0`$ and on all of $B$ in $`\pi Q`$. For each active bit its slope in the reduced old score, with choices fixed, is an affine function of its first two own-exit flags only. Repeat the diagonal cube argument with any pattern of these two flags by adjusting the fixed exits on their disjoint rows. All such patterns are feasible with no row pairs. The slope vanishes for each pattern, hence also with arbitrary internal pairs. From any old configuration, setting the active bits to their third flags brings the point into $A$ without changing $u$. Therefore $u$ is constant on all of $`P_0`$. This proves the inclusion, even when the summand has extra dimensions.

## What can and cannot change under redesign

* The bound applies to every $Q$, hence also after adding the same arbitrary polytope to $Q$ and $R$. If both lifts are supplied, common addition of a rational simplex uses its barycentric variables, simplex equations and linear addition on each side. The **existence** of a cover at the lower bound need not survive. Take a triangle with old projections $`\pm M e_{x_1}`$ and zero and corresponding new coordinates zero, zero and $`M e_{w_1}`$, respectively. The apex alone wins $a$ for $`M\gt0`$, giving $`B=\{0\}`$. Any old face meeting $`D=A`$ has to optimize at the middle of that projected segment. Hence it includes the full segment on the summand side and has excess at least $M$. This three-vertex example costs $`O(\log(2M))`$ bits per nonzero entry for integer $`M\ge1`$.
* The same lower bound holds after changing coordinates by invertible affine maps if deletion and both directions are transported along with them. For product versus normalized XOR, $a$ is just minus the sum of the new XORs, and $`\psi`$ uses old singles only. The maps in [the dictionary](faces.md#objectives-and-ties) have polynomial bit cost. Here $a$ and $`\psi`$ have $`O(r)`$ nonzero reduced entries with absolute coefficients at most two. In the full host list zero-fill all other weights using the corresponding selectors.
* On the [matching block control](width.md#controls-on-the-inference), the old observation is a square per block, the new one adds a diagonal-edge indicator equal to the product. All hypotheses of the cube argument hold, including independent labels. The matching graph uses $6r$ vertices and $8r$ allowed edges. Indeed on the old square product the diagonal set itself is given by the $r$ **section equations** $`x_i=y_i`$. Requiring an exposed face in the old directions is stronger than taking a section. Allowing the third score directly already uses just one exposed face. The same issue arises on adding a second port to a one-port projection.
* The adversary uses a classical [diagonal fooling set for rectangles](https://www.tcs.tifr.res.in/~prahladh/teaching/2011-12/comm/lectures/l02.pdf#page=1). The extra steps here use affine prices on a cube, charge every free coordinate to one signed excess, and choose actual vertices after arbitrary addition. [LOCAL's deletion comparison](https://github.com/amcnamara/research-complexity/blob/db568d297e5399fc30471f78b873e7aecfed7b97/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/local-classes/fibers.md) studies a cubic face. The current test uses only the independent third ports. No implication that a cheap pair must cover the projected face by few old faces is known. This remains true even if the cover is only asked to reproduce the support of $D$ exactly, since equality of the convex hull of the union with $D$ still requires every vertex of $D$.

## Checks

[OldFaces.lean](OldFaces.lean) proves the count and existence of a maximizing corner with excess $k$ for an arbitrary real linear price on the two sets of cube coordinates, given a nonempty set of maximizing diagonal words. It uses positive contrasts. Swapping the coordinates in the negative slots gives the signed version. The only printed axioms are `propext`, `Classical.choice` and `Quot.sound`. The old affine restriction, sum vertices, covering and matching realization are outside Lean.

[old_faces.py](old_faces.py) verifies the entire old affine table on 256 actual configurations in the 22-row case, with 16 diagonal winners. On the four-block square control it tests 6561 old face choices, then 28561 after adding a product of diagonal segments of length three in each coordinate. The latter summand lifts with each new coordinate increasing along with its two old coordinates, so the whole summand ties for $a$. The sum vertices require different summand choices. The respective largest counts of covered words at excess zero through four are $`1,2,4,8,16`$ in both tests.

```sh
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/one-host
python3 -B "$d/old_faces.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/OldFaces.lean"
)
```

Use the [pinned toolchain and Mathlib](width.md#replay-and-formal-boundary).
