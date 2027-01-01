# Small joint descriptions require wide negative projections on many lines

**Supervisor result · convolution-dec31 · 1 January 2027.** For most of a family of planar membership tests with one binary choice per line, a polynomial bound on negative widths in the separating directions forces $`\Omega(\sqrt{k/\log k})`$ total inequalities for $`k`$ lines. Near the earlier cube-root bound, more than an eighth of all lines must instead require relative width exponential in $`k^{1/3}`$. This remains true on an affine plane in an arbitrary ambient space. A separate description on each line still costs two inequalities.

The [earlier sign count](2027-01-01-common-rows.md) uses one noncentral test per bit at its lowest resolution and gives $`\Omega(k^{1/3})`$ without a width hypothesis. Here there are **two guards per bit**, the same four anchors for all lines and a width tradeoff. Width is needed only on the rejecting tests. Even a few independently chosen subsets of the negative body cannot evade the tradeoff. This is a varying-target result for [scale and slack](../../../../../OBLIGATIONS.md). The unrestricted correlation order stays open.

## One family, any redesign

Take $`k\ge2`$, $`s=1/(8k^2)`$, $`p_i=(i,i^2)`$, $`1\le i\le k`$. Include the four corners of $`[-1/4,1/4]^2`$. A binary vector $`v`$ prescribes both answers on line $`i`$ to be $`v_i`$ at
```math
             z_i^-=(1+s/3)p_i,\qquad z_i^+=(1+2s/3)p_i.
```
These are rational tests of logarithmic bit size. The hull of the anchors and $`(1+sv_i)p_i`$ realizes them. Indeed $`2ix-y`$ is maximized at the indicated point on line $`i`$, by the unit gap on the other parabola points and the bound $`s k^2=1/8`$. The origin is internal to the square. Thus each line separately has an interval answer with a point as negative term.

Allow any compact polytope $`P`$ in any finite dimension, any affine placement $`z\mapsto o+Az`$, and one real pair $`R=P+Q`$ exact at all signed objectives including ties. Only the samples of $`P`$ need match. Count $`a,b`$ inequalities of the two lifts of $`Q,R`$ respectively, including the common addition. Equations are free, fibers may be unbounded, and the entire choice is made after seeing $`v`$. In particular membership at $`z`$ means $`o+Az+Q\subseteq R`$ by support separation.

For a negative line, consider any price $`u`$ strictly separating the **inner** point from $`P`$. Normalize by the positive number
```math
               H=h_R(u)-h_Q(u)-u(o).
```
Indeed if $`H=0`$, the anchors force $`uA=0`$, contradicting separation. The relative width is
```math
                   \frac{h_Q(u)+h_Q(-u)}{H}.
```
No bound on the length of $`u`$ or on a diameter transverse to it enters.

**Tradeoff.** For all but a $`2^{-\Omega(k)}`$ fraction of vectors, simultaneously for every presentation and every $`L\ge0`$, if all but at most $`k/8`$ negative indices admit a separating price of relative width at most $`L`$, then with $`M=a+b+5`$,
```math
                        M^2\log_2(2kM(1+L))=\Omega(k).                 \qquad (1)
```
Here and below the permitted number of exceptions is measured against $`k`$. For any fixed polynomial width bound this gives the stated square-root rate. For $`a+b\le C k^{1/3}`$ and sufficiently large $`k`$, more than $`k/8`$ negative indices have **every** separating price above $`2^{c_C k^{1/3}}`$ for some $`c_C\gt0`$. In the original planar coordinates with the identity placement, $`H\ge\|u\|_1/4`$, so the same obstruction implies a large diameter there. No such coordinate claim is needed on an arbitrary embedding.

**Several subsets.** Choose any $`h\ge1`$ nonempty polytopes $`B_j\subseteq Q`$, each with a lift of at most $`\alpha`$ inequalities. An index can use any one of them. For this index replace $`Q`$ throughout the width test by $`B_j`$, including in $`H`$, and require $`u(Az_i^-)\gt H`$. Equivalently, the failure must already be witnessed using that subset. The same typical vectors satisfy
```math
         h M_*^2\log_2(2kM_*(1+L))=\Omega(k),\qquad M_*=\alpha+b+5.   \qquad (2)
```
The inequality is conditional on the same exception allowance. In particular, for point subsets one needs $`\Omega(k/((b+5)^2\log(2k(b+5))))`$ distinct points. The underlying pair still costs $`a+b`$. The subset test even allows the extra observations for free and measures their individual complexity. Setting $`h=1`$, $`B_1=Q`$ gives (1). An exposed face of $`Q`$ is eligible at $`\alpha=a`$ by a free equality.

## Comparison argument for one subset

Assign to it any list of negative indices it handles, with one witness price for each. Use $`B`$ for this subset, $`M=\alpha+b+5`$, $`U=16(k^2+1+L)`$. Normalize prices to $`H=1`$. For each price put $`p(z)=1-u(Az)`$. The two slope coefficients have absolute values at most four by the anchors. Since $`u(Az_i^-)\gt1`$,
```math
                         p(z_i^+)\lt-s/4=-1/(32k^2).                  \qquad (3)
```
The second guard removes any need for a prescribed margin on the first.

### Control the negative coordinates

Pass to the space of the $`\alpha`$ slacks of the subset lift. The output factors affinely through these slacks, since any direction preserving them and all equations gives lines of feasible points with bounded image, hence has zero output. The image of the equation space in slack coordinates is affine. Feasibility there is exactly nonnegativity. Intersect with one upper bound on the sum of the slacks large enough to retain a preimage of every vertex of $`B`$. This is a bounded representative, of dimension $`r\le\alpha`$ with at most $`\alpha+1`$ inequalities. The extra inequality is only for comparison.

On this representative use barycentric coordinates $`w`$ relative to a maximum-volume simplex in its affine hull, with $`N=r+1`$. For a point take $`N=1`$. Every coordinate has magnitude at most one by replacing the corresponding vertex in the determinant. On $`\sum w_j=1`$ each inequality has form $`c\cdot w\ge0`$. Scale each nonzero row so that $`\max_j c_j=1`$, possible because the simplex is feasible and spans the hull. Thus $`c\in[0,1]^N`$. Drop identities and pad by all-ones rows to $`\alpha+1`$. The centroid satisfies every inequality with slack at least $`1/N`$.

Two such arrays of the same dimension within $`\eta`$ entrywise have this directed comparison. At a point $`w`$ of the first, the second rows are at least $`-N\eta`$. Replace $`w`$ by
```math
                w'=\frac{w+N^2\eta\,\mathbf1/N}{1+N^2\eta}.
```
It is feasible in the second array and $`\|w-w'\|_\infty\le2N^2\eta`$. This is why arbitrarily thin or unbounded original lift fibers do not cost bits in the comparison.

### Control the positive rows at the same time

Let $`q(w)`$ be the affine image in $`B`$. The deficit $`h_B(u)-u(q(w))=d\cdot w`$ has $`0\le d_j\le L`$ by evaluating at the simplex vertices. For every included sample $`z`$ and every $`w`$, choose a positive preimage of $`o+Az+q(w)`$. For each assigned price, polyhedral duality at its attained maximum gives nonnegative multipliers on positive slacks. Hence there is one vector $`y(z,w)\ge0`$ of $`b`$ slack values common to all assigned prices, with
```math
                p(z)+d\cdot w=\lambda\cdot y(z,w).                   \qquad (4)
```
Rescale each used coordinate so that the largest multiplier among these finitely many prices is one. Ignore unused coordinates by setting both sides of that coordinate to zero. Now $`0\le\lambda_\ell\le1`$ and $`0\le y_\ell(z,w)\le U`$. Indeed a price attaining multiplier one bounds the coordinate by its total deficit, at most $`1+8k^2+L`$. The argument works separately on each subset. There is no regularity assumption on the choice of preimages.

Regard each price as a row of at most $`M`$ entries consisting of the three coefficients of $`p`$, the $`N`$ entries of $`d`$ and the $`b`$ entries of $`-\lambda`$. Choose a maximum-volume basis of the row span from this finite list. Every row is a combination of the basis with each coefficient of magnitude at most one, again by a determinant replacement. Record the dimensions, the subset inequality array, and the ordered basis to interval length
```math
                         \eta=(1024 k^2 U M^4)^{-1}.
```
An empty price list needs only a flag. This partitions systems by at most $`2^{O(M^2\log(2kM(1+L)))}`$ records. It records no indices of negative lines, no placement coordinates and no choices of their winners.

Suppose one system assigns a negative line $`i`$ to this subset while another with the same record includes $`z=z_i^+`$. In the first choose $`w`$ maximizing at its assigned price for $`i`$, so that $`d\cdot w=0`$ there. Use the matched $`w'`$ of the second and its nonnegative vector $`y'=y(z,w')`$. In each first basis row the residual of (4) at $`(z,w,y')`$ has magnitude at most
```math
       \eta \left(1+4k^2+N+2L N^3+bU\right).
```
Indeed the matched second basis row has zero residual. Compare the affine coefficients on the outer probe, the defect coefficients at $`w`$, the coordinate change with coefficients at most $`L`$, then the multipliers at $`y'`$. The row for $`i`$ has at most $`M`$ times this residual bound, strictly below $`1/(32k^2)`$ by the displayed choices. But at this row the residual is $`p(z)-\lambda\cdot y'\le p(z)`$, contradicting (3). The two sets of prices need not agree and $`w'`$ need not be a winner.

## Counting and adverse examples

Record all $`h`$ lists in order. For one joint record take the union of the positive indices among systems with that record. The comparison shows that no assigned negative index of any system can belong to this union. Thus each vector omits at most $`\lfloor k/8\rfloor`$ indices of the union. Their choices number at most
```math
        \sum_{j\le k/8}\binom{k}{j}
          \le 8^{k/8}(1+1/8)^k \lt 2^{5k/8}.
```
For a sufficiently small absolute constant on the right of (2), a violation therefore accounts for an exponentially small fraction of the vectors. Uniformity costs only a polynomial factor. In any violation $`h,\alpha,b\le k`$ for large $`k`$. Rounding $`1+L`$ up to a power of two adds at most one to the log, and only $`O(k)`$ exponents can violate the weakened bound. Absorb the rounding by decreasing the constant. This proves (2).

* A square has arbitrarily many concurrent interval readings with four positive inequalities and a point negative term. Even an added segment of arbitrary length parallel to one side has width zero in the normal direction of that side.
* On any of these planar hulls one can add a square of radius $`T`$ on both sides to a direct description. The negative lift costs four and a product on the positive side costs four extra. Every nonzero price then has negative width $`2T\|u\|_1`$, with unchanged answers. Large width alone is never a row charge. The necessity above quantifies over **every** inexpensive redesign of the typical vectors.

## Comparison and verification

The maximum-volume choice and multiplier scaling follow the method of [Rothvoß v1, Lemma 2 and Theorem 3](https://arxiv.org/pdf/1105.0036v1#page=5) and [Fiorini, Rothvoß and Tiwary v2, Lemmas 4–5 and Theorem 8](https://arxiv.org/pdf/1107.0371v2#page=6) for ordinary lifts. The extra step here transports a winning point of a separately paid negative lift between systems of close descriptions. Only the tested directional widths enter. [Finite diameter](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/finite-diameter/result.md) studies a different possible gap between finite and continuous price sets at a fixed size. [The offset comparison](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/join-strict/lift.md) concerns a positive lift without a negative budget.

[PlaneWidth.lean](PlaneWidth.lean) checks (3), the centroid inequality, its movement bound and residual summation under the coefficient bound. [The rational checks](plane_width.py) test the guard gap, the correction of violated rows, mask counts and transfer budgets. Geometry, choice of bases and counting are hand arguments. No independent verification or priority claim. The [fixed-hull limitation](2027-01-01-fixed-hull.md) remains relevant. Nothing here forces these independent choices from a single correlation hull, nor controls its least possible relative widths.

```sh
d=programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/reports
python3 -B "$d/plane_width.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/PlaneWidth.lean")
```
