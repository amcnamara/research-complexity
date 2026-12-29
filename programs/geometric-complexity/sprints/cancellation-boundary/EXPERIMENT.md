# The same measurements, two faces and one extra interaction

[Spike mandate](SPRINT.md) · [Decision model](../../CONTROL.md) · [Finite checks](controls.py)

**Opening arguments for review.** The purpose is to separate what the space supplies from what the solver has to do. The fixed host, the two faces and the proposed transition below are starting controls. Independent confirmation, geometric implementation and priority are separate questions.

Run `python3 -B programs/geometric-complexity/sprints/cancellation-boundary/controls.py` from the repository root. The checks cover five finite layouts, endpoint readings for orders 4, 6 and 8, a forced negative interaction and 256 scores on the two-bit, four-row subproblem. They compare all 172 feasible states per score against a matching solver. The cubic incidence check compares all labeled simple cubic graphs on four and six vertices after forbidden choices are removed. The six-vertex cases test the unpadded incidence rule only. These checks provide neither a manifold generator nor an independent proof.

## One graph of measurements

Use even $n\ge4$. For each row $i$ list the other indices $j$ in increasing order. Place a bit $a_{ij}$ at each position and prefix bits $s_{i,0},\ldots,s_{i,n-1}$ along that row. Retain all singles and the following products, and no other products.

* For each unordered pair retain $a_{ij}a_{ji}$.
* Within a row retain products of successive $a$ bits.
* At position $t$ retain all pairs in the triple $(s_{i,t-1},a_{ij},s_{i,t})$.

Write $H_n$ for the convex hull of those readings over **all** binary assignments. A product is interchangeable with its XOR given the singles by $2uv=u+v-(u\oplus v)$. Projection that drops a product also drops its XOR. No information about the objective enters the host.

**Proposed routing.** Put the two directions of each pair in the same cell $(\min(i,j),\max(i,j))$ of a square grid. Row $i$ travels down its column and across its row via the diagonal. Put the prefix after a position in its cell and the initial prefix in the first cell. Neighboring positions are within two grid steps even at the bend. Use bounded clusters, connect each cluster to its grid vertex, and include the unused grid cells. A tree can contain all horizontal edges and the first vertical column. Add the other vertical columns in order, using three sides of a square each time. Add all measurement edges last via the grid. Check simplicity, duplicate edges, degree, ordering and constants before applying the previous reviews of [local readings](../marked-covers/runs/marked-covers-dec29/tickets/check-local/review.md) and [hyperbolic replacement](../marked-covers/runs/marked-covers-dec29/tickets/check-hyperbolic/review.md). Target one hyperbolic integral homology sphere with $O(n^2)$ tetrahedra and short disjoint marks. Bit complexity includes indices. Cover uniqueness needs additional evidence.

## Two faces of the very same hull

Every penalty below is nonnegative on the binary generators and linear in the retained coordinates after reducing squares of bits. Minimize their sum. Feasible zero generators span the entire exposed face. Do this before supplying the score, so there is no fixed large constant competing with unbounded coefficients.

**Correlation.** Set every prefix to zero and penalize unequal successive row bits by squared differences. Write $x_i$ for their common value. Each retained coordinate is zero, a single, or $x_ix_j$, with every such single and product present. The face is affinely isomorphic to $C_n$.

**Perfect matching.** Start every prefix at zero and end at one. At each position impose the squared penalty $(s_{i,t}-s_{i,t-1}-a_{ij})^2$. Impose $(a_{ij}-a_{ji})^2$ on every pair. Each row chooses exactly one neighbor, reciprocally. Prefixes are partial sums of a one-hot row. Products within a row are indicators of intersections of subsets of its options, hence linear in that row. The reciprocal product is its own edge indicator. Every original coordinate is therefore affine in the matching vector, and all edge indicators occur. This checks the **full face**, since an uncontrolled extra coordinate could change its optimization complexity.

[Rothvoß](https://arxiv.org/abs/1311.2369) gives exponential ordinary extension complexity for perfect matching. [Kolman, Koreček and Tiwary, Corollaries 1.3 and 1.5](https://arxiv.org/pdf/2612.21167v1#page=4) supply the polynomial virtual control subject to the preprint. An invariant of the ambient space alone takes the same value on both tests. A successful distinction must use the constraints, allowed objectives or how a shared representation handles them. The construction makes no claim that their virtual costs differ.

## The intermediate experiment

Designate rows as bit rows $I$ and matching rows $J$. Apply the correlation rule inside bit rows and the matching rule inside matching rows. Require reciprocity only for pairs within $J$. Each matching row either pairs with another matching row or chooses a bit row as its **exit**. Write $y_{ji}$ for choosing exit $i$ at row $j$. Multiple rows can use the same exit. Project away products between distinct bit rows and all cross products except a fixed list $D$ of $x_i y_{ji}$. Keep every single. All other surviving coordinates are affine in the bits, matching edges and exits.

Equivalently, choose a partial matching on $J$, give every unmatched row one exit, and choose all bits independently. Optimize an arbitrary signed integer linear functional of these coordinates and the listed products. The graph $D$ is public before the objective. The display, the mixed face and the feasible configurations stay identical when one more cross product becomes visible. We change the projection. The unprojected mixed face has a different set of allowed scores.

Use $m$ a positive multiple of four, $m$ bit rows and $9m/2$ matching rows, hence $n=11m/2$. Reserve three distinct matching rows per bit, indexed by its ports 1, 2 and 3. The remaining $3m/2$ rows are centers. Define $D_d$ to expose the first $d$ port products of every bit with its own rows, for $d=2,3$. All exits remain available in both cases. The change is exactly $m$ extra coordinates, one per bit. Every matching row occurs in at most one displayed cross product.

### Two interactions per bit

For fixed matching and exits eliminate one bit of weight $c$ with incident coefficients $a,b$. Its optimal contribution for the two corresponding exit flags $u,v$ is

```math
 f(u,v)=\max(0,c+au+bv)=f_{00}+p u+q v+\Delta uv,\quad
 \Delta=f_{11}-f_{10}-f_{01}+f_{00}.
```

Here $p=f_{10}-f_{00}$ and $q=f_{01}-f_{00}$. Missing terms can be omitted. Absorb the unary terms into exit weights. Represent each exit by a private dummy edge. Require each real row covered exactly once by an ordinary row pair or an exit.

* For positive $\Delta$, add an alternative edge joining the two real rows worth their two exit weights plus $\Delta$. Decode it as taking both exits. Keep the actual row-pair choice distinct.
* For $\Delta=-b'$ with $b'\gt 0$, subtract $b'$ from both exit weights and allow each adjusted exit also to use the same additional dummy at a bonus of $b'$. At most one can claim it. The net change is $-b'$ exactly when both are selected.

Complete unused dummies by zero-weight edges among them, adding a dummy if necessary for even total order. This allows every legal real covering. Check the treatment of parallel choices and zero gains, and distinguish preservation of support values from bijection of maximizers. For a **fixed** optimizing graph across weights, let $L,R$ be the exit weights after the unary adjustment. Use private weights $L+\min(0,\Delta)$ and $R+\min(0,\Delta)$, shared-dummy weights $L,R$, and joint edge weight $L+R+\Delta$ for **both signs**. Using $L+R+\max(0,\Delta)$ on the joint edge fails when $\Delta$ is negative. For example $f(u,v)=\max(0,u-v)$ has deficit one at joint selection. If both flags are forced, that erroneous edge pays one instead of zero. A proof of a value algorithm alone does not exhibit a cheap pair of fixed lifts. Price the conversion in the [program model](../../CONTROL.md).

### Three interactions per bit

Given any simple cubic graph on the $m$ labels, assign its three incidences at each vertex to that bit's three fixed ports. Assign one center to every edge. For each edge allow the center to pair only to one of its two incident ports. Forbid all other internal matching edges and center exits. A port may exit only to its own bit. These restrictions set nonnegative indicators to zero. Exactly one of the two ports then takes its exit. For each port require the nonnegative slack $x_i-x_i y_{ji}$ to vanish. Selecting a bit forces all its ports to exit. Adjacent bits cannot both be selected. Conversely any independent set extends by choosing the forced exits and either orientation on remaining edges.

Thus the projected bit vectors on this face should give precisely the stable-set polytope of the input graph. This is a projection, with possible extra choices over a bit vector. The graph is encoded only in the exposing direction. For a single optimization use a penalty coefficient larger than the range of the secondary integer score, and account for its bits. [Alimonti and Kann](https://doi.org/10.1016/S0304-3975%2898%2900158-3) give hardness on cubic graphs. Doubling a cubic graph by disjoint union if necessary doubles the optimum and gives order divisible by four. Compare also [matching with conflict pairs](https://doi.org/10.1016/j.cor.2012.10.022) and [real-weighted general factors](https://doi.org/10.1007/s10107-026-02416-3). Check their actual constraint languages before claiming novelty.

**What the boundary would mean.** Under the preceding deductions, one fixed family of projections would have polynomial-time weighted optimization at two and NP-hard optimization at three. This gives no unconditional superpolynomial virtual lower bound. The hard family can be used to test an explicit proposed construction or obstruction. A uniform cheap pair for it would yield P = NP. The converse needs the [compilation hypotheses](../../CONTROL.md). A different pair per cubic input does not suffice for the uniform claim.

## Push beyond the opening arguments

1. Give an explicit signed support circuit for two using one fixed matching primitive. Bound every additional gate and bit. Locate the exact step where that construction fails at three. Show why an alternative encoding can or cannot repair it. Direction-dependent rules for decoding optimal witnesses are admissible for value computation.
2. Exposing the third product for $r$ named bits gives an immediate $2^r$ baseline by conditioning on those bits and optimizing the rest at degree two. Seek a polynomial bound for a structured family with unbounded $r$, or a uniform reduction from all cubic instances after a substantial restriction. Replacing $r$ by a constant is insufficient.
3. Prove or refute a quantitative obstruction for a declared model allowing shared auxiliary vertices, signed weights and redesign. Compare against [common affine rules](../../SECOND-LOOK.md) and [added segments](../../PROBES.md). A failed three-port gadget needs a theorem relating that failure to the model before it can affect the large sprint.
4. Translate both projections into the same loop and, if justified, lifted-homology coordinates. Since XOR and product are linearly interconvertible given singles, a method that only reads those coordinates must survive that substitution. Seek extra structure with a priced relationship to a general lift, or prove a precise limitation.
