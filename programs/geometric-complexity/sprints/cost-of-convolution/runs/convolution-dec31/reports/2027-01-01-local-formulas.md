# Different formulas at different vertices still charge common rows

**Supervisor result · convolution-dec31 · 1 January 2027.** A local signed formula may now change from vertex to vertex. A fixed list of alternatives still requires order $`D\log D`$ marked negative inequalities, even if we ask for agreement near only a prescribed set of $`2^{O(\sqrt n)}`$ vertices. For $`r`$ alternatives the lower bound is $`\Omega(D\log D/r)`$ on the union of their marks. The choice at each vertex is free. The proof forces all the faces in one negative face to occur as joins of at most $`r`$ labels. A simplex control attains the exact product bound on the numbers of labels.

This changes the local test in [transfer](../../../../../OBLIGATIONS.md). The [review at one vertex](../tickets/cv-check-single/review.md), `5c6876a1`, confirms the order $`D`$ singleton estimate there. The [previous local jump comparison](2027-01-01-local-jumps.md) used one vector of coefficients on a whole price neighborhood. Neither is a review of the result below. There is no higher order lower bound on the unrestricted total.

## A finite statement

Let $`R=C+Q`$ be an exact sum of nonempty real polytopes for all signed prices and ties. Allow arbitrary real affine lifts with $`b`$ and $`a`$ inequalities respectively for $`R,Q`$, free equations, unbounded fibers and complete redesign. The test is applied anew after each redesign. In the negative lift $`W(B)=Q`$ mark a union $`K`$ of $`k`$ actual inequalities. For $`I\subseteq K`$ take the points of $`B`$ tight at every index of $`I`$, retaining **all** feasibility inequalities. Use only nonempty such faces. Write $`P_I`$ for their images, $`T_I=R+(-P_I)`$ and $`\tau(I)`$ for the least face of $`Q`$ containing $`P_I`$.

Fix any price $`w`$ and put $`F=Q^w`$, using the entire maximizing face. Suppose there are $`r\ge1`$ fixed real coefficient vectors. At each vertex $`x`$ of $`C^w`$ at least one vector $`i`$ satisfies

```math
      \sum_I c_{iI} 1_{T_I} = 1_C
       \quad\text{on an open neighborhood of }x .                    \qquad (1)
```

The indicators are closed. Both the chosen vector and the size of its neighborhood can depend on $`x`$. There is no joint selection rule or behavior required away from these neighborhoods. Count only labels with $`P_I\subseteq F`$ and nonzero coefficient in the vector in question. Let $`t_i`$ be their number in vector $`i`$ and $`t`$ the number of distinct least faces among the counted labels in the whole list. Write $`N`$ for the number of nonempty faces of $`F`$, including $`F`$.

Then every such face is the smallest face containing a nonempty selection of these labels, **at most one label per formula**. In particular

```math
 \begin{aligned}
 N+1&\le\prod_{i=1}^r(1+t_i),\\[0pt]
 N&\le\sum_{j=1}^{\min(r,t)}\binom tj\le t^r\le 2^{kr}.
 \end{aligned}                                                     \qquad (2)
```

The second estimate also gives $`k\ge \log_2 r+(\log_2 N)/r-\log_2 \mathrm e`$ when $`r\le\log_2(N+1)`$. Indeed then $`t\ge r`$ and the binomial sum including the empty set is at most $`(\mathrm e t/r)^r`$. Different formulas may share labels and actual rows.

### Proof of the join requirement

For every nonempty face $`G`$ of $`F`$ a sufficiently small perturbation $`u`$ of $`w`$ has $`Q^u=G`$ and $`C^u\subseteq C^w`$. Use a price exposing $`G`$ on $`F`$ and preserve the strict losses on both polytopes. Choose one winning vertex $`x`$ of $`C`$ and a successful formula there. For **this** $`G`$ we get

```math
          s_i(G)=\sum_{\tau(I)\subseteq G}c_{iI}=1 .                 \qquad (3)
```

Indeed all the summands' domains contain $`C`$. For a closed polyhedral domain containing $`x`$, the local membership identity passes to tangent cones by positive rescaling. Evaluate it at the origin and subtract its compact Euler integral on the part of a closed unit cube in directions $`d`$ with $`u(d)\ge\epsilon`$. Each cone intersects this cap in a compact convex set or the empty set. For all sufficiently small positive $`\epsilon`$ the difference picks out precisely the cones on which $`u`$ is nonpositive. This holds for the target. For $`T_I`$ the support deficit at $`x`$ is $`h_Q(u)-\min_{p\in P_I}u(p)`$, zero exactly when $`P_I\subseteq G`$. This is the [local polarity argument](../tickets/cv-one-vertex/cone.md#polarizing-the-local-equality), applied one price at a time. It never integrates over unbounded lift fibers.

The successful index may change even at adjacent faces. On the finite nonempty face list we nevertheless have

```math
                   1=1-\prod_{i=1}^r(1-s_i(G)).                    \qquad (4)
```

Expand the right hand side. Each nonconstant selection contributes a scalar times the indicator that $`G`$ contains the **join** of its least faces, since containing each is equivalent to containing their least common containing face. There is no constant selection left. In the basis of functions $`G\mapsto 1_{\{H\subseteq G\}}`$ on the nonempty faces, the coefficient of every $`H`$ in the constant one function is $`(-1)^{\dim H}`$. This follows from the Euler characteristic of each compact convex $`G`$ decomposed into the relative interiors of its faces. Uniqueness follows by subtracting all proper subfaces in increasing dimension. Thus each $`H`$ needs a nonempty selection with that join.

There are $`\prod_i(1+t_i)-1`$ choices. Ignoring duplicates, each join uses a subset of at most $`r`$ of the $`t`$ least faces. Every such nonempty subset can be encoded by sorting its elements and repeating its first element to fill $`r`$ places. Finally $`t\le 2^k`$. This proves (2).

More generally the second line of (2) applies with $`r`$ replaced by $`d`$ if there is **any** polynomial of degree at most $`d`$ in the containment bits, zero on every attained pattern and nonzero on the all-zero input. Subtract its normalization from one and expand as before. No such property is assumed for an arbitrary decoder of membership bits.

## How few vertex neighborhoods are sufficient?

For $`C=C_n`$ in dimension $`D=n(n+1)/2`$, suppose $`b\le n^A`$ for fixed $`A\ge1`$, without any upper bound on $`a`$. Put $`\ell=\lceil\log_2 n\rceil`$ and take an integer $`M`$ between $`\ell^6`$ and $`n/\ell`$. There is a **single prescribed face of the target**, chosen before seeing the pair, with at most $`2+n^2 2^M`$ vertices such that (1) at just those vertices forces

```math
           rk \ \ge\ \log_2 N
                 \ \ge\ D\big(\log_2 M-O_A(\log_2\ell)\big).         \qquad (5)
```

For example, $`M=\lfloor n^\alpha\rfloor`$ with fixed $`0\lt \alpha\lt 1`$ gives $`(\alpha/2-o(1))D\log_2 D`$. The choice $`M=\lfloor n/\ell\rfloor`$ retains the full leading coefficient $`1/2`$ from the earlier negative face count. At $`M=\ell^6`$ the proof gives at least $`(2-o(1))D\log_2\ell`$, with a quasipolynomial number of prescribed neighborhoods.

### The smaller exposed face

Use the [visible-chain argument, Sections 2–5](../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-100827-visible-chains.md) at `afe712a7` with a different block budget. The important change is to take $`w`$ **after the simultaneous mode restriction, before any tags are chosen**. We spell out why the earlier count then applies inside $`Q^w`$.

Start at the prescribed edge with words $`(1,0,0)`$ and $`(0,1,0)`$ on bits $`(s,t,z)`$. The negative of $`st+(s+t)\sum z_j`$ exposes these endpoints joined with the full base $`s=t=0`$. The affine height $`H=1-s-t`$ is zero on the edge and one on the base. Extend each base quadratic reading to vanish at the endpoints by multiplying its constant alone by $`H`$. Drop global constants when taking linear prices.

Set
```math
 g=\left\lceil\log_{3/2}(n^A+1)\right\rceil,\quad
 l=g(g+1)/2,\quad h=l\ell,\quad z_0=\lfloor M/h\rfloor,\quad
 p=\lfloor z_0/\ell\rfloor,\quad q=z_0-p,\quad m=h z_0 .
```

Use $`B_0=\lfloor(n-2)/(m+2+\lceil\log_2(m+1)\rceil)\rfloor`$ ordered blocks. Each has $`m`$ data bits, two mode flags and binary count bits. Use exactly one selector block and one later payload block, one data bit set in the selector, any data word in the payload and zero data elsewhere. The count bits record payload weight and vanish elsewhere. Unused bits vanish. This is a face. For selector and payload flags $`a_j,b_j`$, data counts $`u_j`$ and encoded counts $`c_j`$, minimize

```math
 (\sum a_j-1)^2+(\sum b_j-1)^2+\sum_{j\ge k}a_j b_k+
 \sum_j\big[(u_j-a_j-c_j)^2+(1-b_j)c_j\big]
```

plus unused bits on the base. Each term is nonnegative on words, and squares of bits are singles. The extension retaining the edge and a sufficiently small perturbation give $`w`$. Its face has exactly $`2+\binom{B_0}2 m 2^m`$ vertices.

### The count inside this negative face

Within each payload block take $`h`$ chains, each with $`p`$ anchor bits and $`q`$ item bits. A mode specifies the selector block, selected data bit and payload block. In each mode and chain tag each item independently by an anchor. Refine the face so the anchors form a prefix, and an item is on precisely when its tagged anchor is on. This is the simultaneous quadratic exposure of [equation (4) in the earlier proof](../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-100827-visible-chains.md#3-a-face-with-many-independent-chains). Indeed the anchor-item and anchor-anchor coefficients within a chain are independent of the tags. They vanish on a block with a single selector bit. The tag-dependent linear coefficients on a payload are available on its cross pairs with the selected data bit of the earlier block. Each such cross pair can be nonzero only in that mode. The empty and full prefixes are retained as well as the edge.

For each array of tags choose an exposing price giving precisely that target face while keeping the negative winners inside $`F=Q^w`$. Within its relative normal cone avoid every hyperplane of negative vertex differences outside the direction span of the target face. Each is a proper restriction there, so negative face differences belong to the target direction span. Write $`G`$ for this negative face. Therefore on its differences each selector-item product reading equals its tagged selector-anchor reading. These equalities hold on the target words, including all other modes where both sides are zero.

In every mode fewer than $`l`$ chains have two anchor readings equal on differences of $`G`$. Otherwise select $`l`$ such pairs. In a chain with offending pair $`a\lt a'`$ keep only lengths $`a-1,a`$ by fixing neighboring bits when present. Fix the mode, leave all other chains empty and retain the edge. The $`l`$ differences of offending readings now give free bits on the base. Take the first $`g`$ as inputs and constrain the remaining ones to their pair products by minimizing the binary penalty $`xy-2xz-2yz+3z`$ for $`z=xy`$. The free bits on that fixed base mode are raw anchor bits, so the penalties are available. All $`2^g`$ assignments and the edge survive.

These further refinements leave a nonempty negative face inside $`G`$. On that face all $`l`$ difference readings are constant. Fix one point minimizing the height reading there. For each $`I\subseteq[g]`$ perturb by the same sufficiently small positive multiple of the sum of its input readings minus twice its pair readings minus $`H`$. Every perturbation keeps the same negative point optimal. Target increments are zero at the edge and, after division by the step, $`-(1-|I\cap J|)^2`$ on the surviving base words indexed by $`J`$. This includes the empty row.

At every such word plus the fixed point take a common positive preimage. Nonnegative supporting multipliers for the perturbed prices factor the resulting deficit table through $`b`$ slacks by polyhedral duality. The [disjoint rectangle estimate checked directly in the singleton review](../tickets/cv-check-single/review.md) bounds disjoint entries covered by each factor by $`2^g`$, since no factor can cover a one-hit entry. This would give $`3^g\le b2^g`$, impossible. This use of the reviewed rectangle argument supplies no review of the changed block layout.

Thus $`G`$ determines the tags of at least $`h-l+1`$ chains per mode. The exception set itself is determined by $`G`$ from the equalities of readings. Counting the arrays mapping to a common face gives

```math
 \log_2 N\ge\binom{B_0}2 m(h-l+1)q\log_2 p .
```

Here $`B_0m=n(1-O_A(1/\ell))`$, $`hq=m(1-O(1/\ell))`$, and $`\log_2 p=\log_2 M-4\log_2\ell+O_A(1)`$. These estimates prove (5) including its lower endpoint.

### Limit of this use of prefix words

Suppose a fixed set of $`s\ge2`$ target words must contain all required prefix words, and use the very same chains and readings. In a chain record from that set one word for each prefix length that is a positive multiple of $`L=\lceil\log_2 s\rceil`$ strictly below $`p`$, with other chains empty. Record each item's position within its length-$`L`$ group of tags, costing at most $`\log_2 L`$ bits per item in the logarithmic count. The number of sampled thresholds before its first true value, including the case where it never becomes true in the sample, gives its group. Consequently the log number of choices per chain is at most

```math
        (p/L)\log_2 s+q\log_2 L\le q(1+\log_2 L)
```

since $`p\le q`$. There are at most $`D`$ item slots in total by the disjoint cross-pair indexing. For polynomial $`s`$ this particular count is $`O(D\log\log n)`$. For $`s=2^{O(n^\alpha)}`$ the upper coefficient is $`\alpha D\log_2 n`$ up to lower order, matching (5) on this scale. This ceiling is specific to recording all those prefix words. It does not rule out stronger conclusions by different tests on fewer vertices.

## A sharp control for the number of alternatives

Take $`C=Q`$ equal to the standard simplex on $`rh`$ coordinates in $`r`$ groups of $`h`$, and $`R=2Q`$. Use all $`rh`$ nonnegativities on each side and the sum equations. On the negative simplex add $`h`$ redundant inequalities for the sums of coordinates at each within-group position. Give the groups distinct incomparable subsets of $`d`$ code positions, for example equal-sized subsets of size $`\lfloor d/2\rfloor`$ with $`\binom d{\lfloor d/2\rfloor}\ge r`$. At each code position add nonnegativity of the sum of coordinates in groups missing that code position. Mark exactly the $`h+d`$ extra rows. Total cost $`2rh+h+d`$ includes the original constraints.

For each group use the code rows in its subset, and for each nonempty subset $`U`$ of that group's coordinates also use the within-group positions outside $`U`$. Tightness leaves precisely the simplex on $`U`$. Its coefficient in this group's formula is $`(-1)^{|U|-1}`$. Near a vertex in the group the test point has that coordinate positive. On the sum-one hyperplane take the neighborhood small enough that total negativity is less than one. Then membership in the corresponding $`T_I`$ is equivalent to having every negative coordinate in $`U`$. Indeed one can offset exactly those deficits with a probability vector on $`U`$ and put its unused mass anywhere there. Outside the hyperplane all indicators vanish.

If the negative set is empty the sum is one. Any negative coordinate outside the group prevents every term, and a nonempty negative set contained in the group is proper there, so the alternating sum over supersets vanishes. Thus (1) holds with the indicated choice at each vertex. With $`w=0`$ we have $`N+1=2^{rh}=\prod_i(1+t_i)`$, since $`t_i=2^h-1`$. For fixed $`r`$ and growing $`h`$, $`k=h+O_r(1)`$. This is a control for the abstract menu implication. A point negative factor removes the local difficulty entirely on this target.

## Verification

[LocalMenu.lean](LocalMenu.lean) verifies a finite weighted product expansion with a nontrivial term and the injection count omitting the neutral choice. To apply the former at a face take the alternating weights on its nonempty subfaces. A proper nonempty join contributes zero by the Euler relation on its upper face interval, and the empty choice has nonzero total. The triangular proof above avoids this additional interval identity. [Integer checks](local_formulas.py) test 11,510 faces and 64,416 coordinate sign patterns across 18 simplex controls plus 21,918 tag messages. The geometry, slot estimates and the application of the finite lemmas remain hand arguments. Neither priority nor independent verification of this combination is claimed.

```sh
d=programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/reports
python3 -B "$d/local_formulas.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/LocalMenu.lean")
```
