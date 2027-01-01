# One common set of columns reveals the two ranks arbitrarily close to a winning sum

**Supervisor result · convolution-dec31 · 1 January 2027.** Fix an arbitrary complete table of lifted vertex sums. At a boundary test, even a single physical inequality can pay on a selected set of columns. Move the target word any positive distance toward one fixed interior point. At that **one output** the two full-table ranks can now be read by comparing convex combinations of the original table entries. The same $`O(b+D)`$ columns suffice for the changing part everywhere, where $`b`$ is the positive inequality budget. The negative marginal can put arbitrarily little weight outside the winning face. In general requiring exactly zero such weight loses the conclusion.

This narrows the gap between the [checked rank test](../tickets/cv-check-target/review.md) on the full table and [one common payment](2027-01-01-common-payment.md) on selected lifts over winning translates. Here several preimages of a fixed output are tested. A single chosen preimage can still conceal the ranks. The result concerns [faces and slack](../../../../../OBLIGATIONS.md) and leaves unrestricted growth open.

## A finite statement for one supplied table

Use any full-dimensional real polytope $`C`$ in dimension $`D\ge1`$, with vertex set $`X`$. Keep one exact identity $`R=C+Q`$ for all signed objectives and ties. The lifts of $`R,Q`$ cost $`b,a`$ real inequalities, free equations and possibly unbounded fibers, with compact images. Apply the test afresh after every redesign. Fix one positive preimage $`z(x,v)`$ above each $`x+v`$ for $`x\in X`$ and $`v`$ in the vertex set $`V`$ of $`Q`$. Repeated sums may have different preimages. Write $`s`$ for the vector of the $`b`$ original positive slacks and $`M`$ for its linear part.

As in the [two-subspace test](../tickets/cv-target-rows/rows.md#exact-model), let $`W`$ be the span of all four-corner differences of this table. Adjoin all affine dependencies of $`X`$ applied to the entries at a fixed negative vertex to get $`G`$. Both lie in the kernel of the output map's linear part. Write
```math
       w=\dim M(W),\qquad d=\dim M(G),\qquad 0\le w\le d\le b .
```

Fix any interior point $`c`$ of $`C`$ and any tolerance $`\delta\gt0`$. There is **one** set of at most $`D+1+d+2w`$ pairs and a list of $`d`$ signed changes on it. For every $`x\in X`$, $`q\in Q`$ and $`0\lt t\le1`$, the following properties hold together.

* There are $`d+1`$ probability distributions on the table. Their averaged positive preimages are all feasible over the identical output
```math
                    (1-t)x+tc+q .                                      \qquad (1)
```
  Only the specified set of pairs changes weight between distributions. At most $`3D+2`$ additional pairs suffice for their common part.
* They all have the same negative marginal and the same target mean. The first $`w`$ changes also preserve the **whole target marginal**. The negative marginal puts at most $`t\delta`$ outside **each** face containing $`q`$, simultaneously. Its mean may differ from $`q`$. The target mean compensates exactly.
* The positive slack changes from the first distribution span $`M(G)`$, and the first $`w`$ of them span $`M(W)`$. This statement still holds on restriction to **any** subset of rows, including the positive support of any certificate. The changes are fixed vectors times $`t`$, independent of $`x`$ and $`q`$. When $`q`$ is a vertex all the resulting preimages tend to the originally chosen $`z(x,q)`$ as $`t`$ tends to zero.

The claim is existential inside the convex hull of the given table. All the slacks are those of the supplied lift. There is no additional lift or assumption on a section of its projection.

## Proof

Choose an affine basis of $`D+1`$ target vertices including $`x_0`$ and fix $`v_0\in V`$. Put these basis columns at $`v_0`$ in the common set. The four-corner differences based at $`(x_0,v_0)`$ span $`W`$ by subtraction. Choose $`w`$ of them whose slack changes form a basis of $`M(W)`$. They use at most $`3w`$ additional pairs. The affine dependencies obtained by subtracting from each remaining vertex its affine coordinates on the basis span all affine dependencies. At $`v_0`$ choose $`d-w`$ of these to complete the slack basis. This uses at most $`d-w`$ more pairs.

Write $`\mu`$ for the uniform distribution on the resulting nonempty set and $`s_*`$ for the mean of $`x+v`$ there. Each signed change has total mass zero, zero change in the negative marginal and zero change in visible output. The corner changes also have zero target marginal change. Scale each by a positive constant small enough that adding it separately to $`\mu`$ leaves every weight positive. This gives $`d+1`$ probability distributions $`\mu_j`$, including $`\mu_0=\mu`$. All have output $`s_*`$. Their slack differences span the two desired spaces by the basis choice.

Choose $`0\lt e\lt\min(1,\delta)`$ so small that for **every** $`q\in Q`$
```math
              y_q=c+\frac e{1-e}(c+q-s_*)\in C .
```
A ball about $`c`$ in $`C`$ and compactness of $`Q`$ give one such choice. It may depend on the pair. Let $`F`$ be the smallest face of $`Q`$ containing $`q`$. Represent $`(x,q)`$ and $`(y_q,q)`$ by distributions $`\alpha,\beta`$ on vertex pairs of $`C\times F`$. The first needs at most $`D+1`$ pairs with target vertex $`x`$ and the second at most $`2D+1`$ pairs, by affine dependence elimination. Take
```math
              (1-t)\alpha+t(1-e)\beta+te\mu_j .                       \qquad (2)
```
Its output is (1) since $`(1-e)y_q=c+e(q-s_*)`$. Only the last term can leave $`F`$. The changes in slack equal $`te`$ times the fixed changes between the $`\mu_j`$. Convexity gives feasibility. All nonnegative slacks varying in these changes are already strictly positive at the base distribution, since $`\mu`$ uses every selected entry with positive weight. This proves the assertions.

### Consequence for actual payments

If $`u`$ exposes a facet, $`x\in C^u`$ and $`q\in Q^u`$, the total support deficit at (1) is
```math
                        t(h_C(u)-u(c))\gt0.
```
For **every** positive certificate $`\lambda`$, multiply the slack changes on its support by their respective positive multipliers. Their ranks are unchanged. Division by the total deficit removes $`t`$ exactly. Thus the changes in the fractions of the bill paid by the individual rows are independent of the distance parameter along this ray. Each varying row pays strictly positively at the same base distribution. The sum of the changes is zero, so rank $`r\gt0`$ requires at least $`r+1`$ paying rows. Conversely, using a common changing set of $`N`$ entries gives rank at most $`N-1`$ by conservation of total weight. No lower bound on the magnitude of the smallest nonzero payment uniform in the pair or $`\delta`$ is asserted.

On $`C_n`$ with $`D=n(n+1)/2`$, use [the two checked rank conclusions](../tickets/cv-check-target/review.md) at `495474b10c2286363154359abe58c33057adac47`. At each edge, use either endpoint for $`x`$. On the same $`2^{\Omega(D\log D)}`$ incident facets, with arbitrary winning $`q`$, the payment changes have rank $`\Omega_p(D)`$ and the marginal-preserving changes alone have rank $`\Omega_p(n/\log n)`$ at $`a+b\le n^p`$ for fixed $`p\gt2`$. At $`a+b\le K D\log D`$ the larger rank is $`\Omega_K(D\log D)`$. Thus in this last regime, if occupied, the common changing set has optimal order $`\Theta_K(D\log D)`$. The selection of facets can depend on the table. The changing set works across all edges, prices and choices of certificates. Neither the number of rows nor the number of changing entries can be added across these tests.

In fact the target point in (1) can always use a mixture of at most $`2(n+1)`$ binary words. Take $`c`$ to be the mean over all words. The empty, singleton and doubleton words affinely span the ambient space, so $`c`$ is interior. The same mean is attained by the joint values of $`n`$ distinct nonzero linear forms over the two-element field on a uniform binary vector of length $`\lceil\log_2(n+1)\rceil`$, since any two are independent. This uses at most $`2(n+1)-1`$ words before adding $`x`$. Conversely every interior point requires at least $`n+1`$ words. Its augmented moment matrix is positive definite, since a nonzero affine function on the words cannot have square zero in expectation there. Its square is a nonnegative affine test on the moment hull and is strictly positive somewhere. Each word contributes rank one. These counts describe the visible point and do not bound the support of the compensating distributions in (2).

## A binary control at the boundary

In dimension $`m+1`$ for $`m\ge2`$ take
```math
 C=[0,1]\times\mathrm{conv}(0,e_1,\ldots,e_m),\qquad
 Q=[0,(1,\mathbf1)],\qquad u(H,z)=-H .
```
Here $`(H,z)`$ denotes a visible point. The unique negative winner is zero. Membership in $`R=C+Q`$ is exactly
```math
 \max\left(0,H-1,\frac{\sum z_i-1}{m}\right)
            \le \min(1,H,z_1,\ldots,z_m).
```
Indeed the coordinate on the added segment must lie in this interval, and every value in the interval works. Use all $`3(m+2)`$ comparisons, including redundancies. Replace $`H\ge0`$ by the following $`2m+1`$ rows with auxiliary variables $`Y_i`$.
```math
         Y_i\ge0,\qquad H-\sum_iY_i\ge0,\qquad
         z_j-\sum_iY_i\ge0\quad(1\le i,j\le m).
```
The projection is unchanged by taking $`Y=0`$. Including the two segment bounds the total is $`5m+8`$. At $`H=0`$, all $`z_j\gt0`$, $`\sum z_j\lt1`$, only the first $`m+1`$ replacement rows are tight. This is a genuine visible facet. Every certificate for the deficit $`H`$ must use just those rows with multiplier one, by comparing coefficients of $`H,Y`$ on the affine space.

For every convex combination of fewer than $`m`$ target vertices with the winning translate, some $`z_j`$ vanishes. **Every** lift above it then has $`Y=0`$. Only the row with slack $`H`$ at those points can pay. This includes every vertex. In particular any fixed table using only the winning negative endpoint has zero variation in the split of a fixed bill, even when its entries are mixed.

For the full table set $`Y=e_i`$ at the target $`(0,e_i)`$ with the other negative endpoint, and zero at all other entries. This is feasible. Using $`(0,0)`$ as reference, the $`m`$ corner changes on the certificate have slack vectors $`(-1,e_i)`$ in the order with $`H-\sum Y_i`$ first. They have rank $`m`$. By (2) this rank can be seen at a single interior output with arbitrarily little mass on the losing endpoint. Exact exclusion of that endpoint removes it from the given table. At the same time the vertical line alone suffices for feasible motion of every winning translate to $`H=0`$, since the target is a product. Thus even maximum variation among these interior payments need not require many directions of feasible motion at the original test.

## Verification and scope

[LocalFibers.lean](LocalFibers.lean) checks the affine compensation, corner cancellation, positive perturbation, normalization and missing-coordinate implication. [The exact replay](local_fibers.py) tests both negative endpoints and 1,020 marginal-preserving comparisons in dimensions three through nineteen. It also checks 64 binary centers and 45 affine changes on cube tables with a point negative body. There the first coordinate is split into nonnegative slacks and the chosen table gives one full share to a separate auxiliary row at each word with the first bit and exactly one other bit set. The remaining share goes to the first row. The basis selection, projection, rank transfer and use of the reviewed result are hand deductions. The [earlier sparse price mixtures](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/paired-slack/mixtures.md) varied objective coefficients on a fixed split. Here the objective is unchanged and the mixtures are of pre-existing columns. Priority is open and independent verification of this implication is incomplete.

The first unresolved issue is to force a higher joint price in the presence of this reuse. The observation at a fixed output concerns the range of payments across several representations, with weights that can approach zero. It gives no growth above the counting floor.

```sh
d=programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/reports
python3 -B "$d/local_fibers.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/LocalFibers.lean")
```
