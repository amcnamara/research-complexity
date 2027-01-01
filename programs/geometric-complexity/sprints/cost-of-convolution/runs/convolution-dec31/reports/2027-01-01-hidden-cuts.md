# How much of a support certificate must cross a cut on hidden changes alone?

**Supervisor result · convolution-dec31 · 1 January 2027 · [faces and slack](../../../../../OBLIGATIONS.md).** The [preceding width test](2027-01-01-mixed-cuts.md) at `37eca07c921aacacf8b7458c253a48b0ae2c019b` counted changes of visible outputs among the changes in lift slacks. Even after removing the visible part, a large charge remains. The new test uses one target face and only rows active in **any one certificate** at its chosen price. It applies to the actual lifts for all objectives. We do not assert it for the preceding restricted numerical table.

There is a limit to this gain. A cyclic polytope of linear inequality cost forces an even stronger hidden charge under **every redesign**, unconditionally. The two arguments below give a sufficient condition for a higher order on the binary moment hull and a counterexample to deriving that condition from cheapness in general. The [reviewed unrestricted floor](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) remains unchanged. Independent verification is incomplete.

## 1. The spaces and the bound

Take $`C=C_n`$ in dimension $D=n(n+1)/2$, the hull of the singles and unordered pair products of binary words. Fix any real pair $R=C+Q$ at every signed price including ties. Count $a$ inequalities on a lift of the negative body $Q$, and $b$ on a lift of the positive body $R$. Equations are free. The images are compact polytopes. Fibers can be unbounded. The assertion applies after any redesign. The proof needs no bound on $a$.

Let $`L\subseteq\mathbb R^b`$ be the direction space of the positive feasible slacks. The output on changes is a surjection $`P:L\to\mathbb R^D`$. Indeed a change in the lift with zero slack change gives a line and hence zero output, and the target has full dimension. Write $`H=\ker P`$. Fix a slack vector $s(x,q)$ over each sum of a target vertex $x$ and a negative vertex $q$. Coincident sums need not use the same vector. Define
```math
  L_X=\mathop{\mathrm{span}}\nolimits\{s(x,q)-s(x',q):x,x',q\},\qquad
  G=L_X\cap H,\qquad G\subseteq K\subseteq H .                         \qquad (1)
```
Here $K$ is any intermediate linear space, including either endpoint. The space $G$ is the slack image of [MICRO's target dependencies and mixed differences](../tickets/cv-target-rows/rows.md#exact-model) at `ff430f959d0ae12418dff0878c044d5e1e95c549`. Moving all target differences to one reference vertex of $Q$ leaves four-corner differences. A combination with zero output then gives an affine dependence at that reference. The claim here needs those affine dependencies.

For a cut $`J,\bar J`$ of the physical coordinates put
```math
  \kappa_J(K)=\dim K-\dim(K\cap\mathbb R^J)-\dim(K\cap\mathbb R^{\bar J}).
```
Take the largest such dimension over edges of a tree with one leaf per inequality and internal degree three, then minimize over trees, to define $w(K)$. For absolute $`c,\delta\gt0`$ and all sufficiently large $n$,
```math
  b\le2^{\delta n}\quad\Longrightarrow\quad
     b\, w(K)\ \ge\ \frac{cD^2}{\log_2^2(2+b/D)} .                    \qquad (2)
```
For instance $`b=O(D\log D)`$ forces hidden width at least of order $`D/(\log^2 D\,(\log\log D)^2)`$. Even $`w(K)=O(\sqrt D)`$ forces $`b=\Omega(D^{3/2}/\log^2 D)`$ by considering $`b\le D^2`$ and taking larger costs directly. This is a conditional improvement. A small hidden width has no known justification after optimization.

**Order of choices.** Fix the tree and one linear right inverse $B$ of $P$ into $`L_X`$. It suffices to fix preimages of $D+1$ affinely independent target vertices at one reference negative vertex to specify $B$ by interpolation. There is one face $F$ of $C$ and one price exposing it such that the following holds.

* Use any negative winning vertex $q$, and choose any slacks above $x+q$ for all vertices $x$ of $F$. Fix one such vertex $`x_0`$ and form the hidden corrections
```math
   h_x=s(x,q)-s(x_0,q)-B(x-x_0),\qquad K_*=\mathop{\mathrm{span}}\nolimits\{h_x:x\in F\}.          \qquad (3)
```
  Only vertices enter (3). These choices may even follow the exposure. For the conclusion about $G$, keep the table in (1) throughout, so (3) belongs to $`L_X`$ and has zero output. If the winning columns are chosen afresh, the assertion about (3) still applies and (3) lies in $H$. In this version any fixed right inverse into $L$ suffices.

* Take **any** positive supporting certificate at this price and let $I$ be its positive support. In (2) one can use this tree's maximum cut dimension on $`K_*`$ **after keeping only coordinates in $I$**. One can also use the corresponding restriction of every $K$ containing $`K_*`$ and contained in $H$. Delete other leaves or equivalently keep them with identically zero coordinates. The tree is fixed before the price.

The stronger estimate actually concerns ranks of partial sums of supporting certificates. This explains why the claim for larger spaces follows. The cut dimension need not be monotone under arbitrary enlargement of a space.

## 2. A target face test for partial sums

We give the general step for any full-dimensional target in $`\mathbb R^D`$. Partition its positive lift rows into parts $J$. Fix a linear map $`\pi`$ on visible price vectors, with values in a finite-dimensional space. Before selecting a face form
```math
            U_J=\pi B^\top\mathbb R^J,\qquad \dim U_J\le |J|.
```
For a target face $F$ write $`W=\mathop{\mathrm{span}}\nolimits(F-F)`$ and $`S=\pi(W^\perp)`$. The objective is to make $S$ large but its intersections with the fixed $`U_J`$ small in total.

The normal cone of $F$ has relative interior open in $`W^\perp`$. This follows by preserving the finitely many strict gaps to vertices outside $F$. Choose a price in that open set generically, as follows.

1. Avoid all proper tie hyperplanes of negative vertices restricted to $`W^\perp`$. Work inside a relative open ball on which the entire negative maximizing list is constant.
2. For each support $I$ in the positive lift, prices admitting a supporting multiplier positive exactly on $I$ form a convex set. Indeed the multipliers represent $`h_R(u)-u\cdot y`$ by nonnegative sums of slacks over every output $y$. Interpolating two such certificates with that support is exact, since a preimage maximizing either has every slack in $I$ zero, hence also maximizes the other. At each price at least one certificate exists by ordinary linear programming duality. Intersect these sets with the open region from step 1. Avoid the affine hulls of lower-dimensional intersections and the relative boundaries of full-dimensional ones. This removes only a finite union of sets nowhere dense in the region.

Consequently for every support present at the chosen price we can take nearby prices $`u_l`$ spanning $`W^\perp`$ with that same support and the original list of winners. Choose any corresponding multipliers $`\lambda_l`$, including the original one if desired. The spanning list can be chosen separately for each support. Every row in $I$ is tight at every chosen preimage above $F+q$ in (3). Since $`\lambda_l^\top`$ on $L$ reads $`-u_l^\top P`$, each multiplier vanishes on $H$.

For a group $J$ let $`\lambda_{l,J}`$ be its partial multiplier extended by zero. On coefficient vectors $`\alpha`$ form two maps
```math
  T_J\alpha=\pi B^\top\sum_l\alpha_l\lambda_{l,J},\qquad
  A_J\alpha=\left.\left(\sum_l\alpha_l\lambda_{l,J}\right)^\top\right|_{K_*},
        \qquad \rho_J=\mathrm{rank}\,A_J.
```
The sum of the $`T_J`$ has image $S$ by the certificate identities. If $`A_J\alpha=0`$, the partial multiplier combination is zero on (3). It is also zero on the actual slack differences there by tightness. Hence its reading on $B$ annihilates $W$. This puts $`T_J\alpha`$ in $`S\cap U_J`$. Rank-nullity gives
```math
             \dim S \ \le\ \sum_J\mathrm{rank}\,T_J
                 \ \le\ \sum_J\rho_J+\sum_J\dim(S\cap U_J).            \qquad (4)
```
This step uses the **same** negative vertex and columns for the whole spanning list. A change of preimages between prices is unnecessary even for coincident outputs.

At an edge cut use the same definition for either side in place of a part. The two partial maps $`A_J`$ are negatives of one another. Each kills all directions confined to either side alone, using the whole multiplier on one side and disjoint support on the other. This remains true on projecting $`K_*`$ to $I$ since every multiplier used is supported there. The partial rank thus costs at most the corresponding cut dimension. The argument also holds for every larger $`K\subseteq H`$ since the full multiplier still vanishes and the rank of its partial readings can only grow. Deleting coordinates can only decrease a cut dimension of a given space. Indeed that dimension equals the dimension of intersection of the two spans of coordinate functionals on it, by rank-nullity.

Chop a fixed tree into components of at most $h$ leaves each by $`l\le 2b/h`$ edge cuts, with $`h\ge2`$. Root at a subdivided edge. While more than $h$ leaves remain, detach a deepest subtree with more than $h/2$ leaves remaining. Its two children have at most $h/2$ each. The components give the partition used to select $F$. For each component the partial map is minus the sum of the maps on the exterior sides of its boundary edges, since their leaves and the component's leaves partition the whole tree. Each cut is charged twice. If $`w_*`$ is the maximum partial rank on this tree,
```math
                 \sum_J\rho_J\le2l w_*\le4b w_*/h .                   \qquad (5)
```
The new issue is therefore control of **normal spaces** in (4). Avoiding prescribed spaces by the directions of the face would control a different intersection.

## 3. Small intersection with signed block products

Let $N=mp$, with $m$ odd. Use a uniform partition of $N$ positions into $p$ labeled groups of $m$ each. Give every position an independent uniform sign. Let $X$ be the $N$ by $p$ matrix whose row at a position in group $i$ is the signed $i$th unit row. Take an independent copy $Y$. Put
```math
   S_{X,Y}=\{ X C Y^\top:C\in\mathbb R^{p\times p}\},\qquad
   \eta=2^{-m}+2^{-(m+1)/2}.
```
This space has dimension $`p^2`$. For every fixed linear subspace $U$ of $N$ by $N$ matrices with $`\dim U\le N^2/256`$,
```math
       \mathbb E\dim(S_{X,Y}\cap U)\ \le\ (m+1)\eta p^2.              \qquad (6)
```

### One bank of signs

Designate a fixed set $A$ of at most $N/16$ positions. First consider a subspace $V$ of $N$ by $q$ matrices for which the rows on $A$ determine the entire matrix. The prediction of all other rows from these rows is linear on the image and extends linearly to arbitrary values. We claim
```math
      \mathbb E\dim\{C\in\mathbb R^{p\times q}:XC\in V\}
                      \le\eta p q .                                  \qquad (7)
```
A group containing more than half its positions in $A$ is bad. For each group the chance is at most $`2^m(1/16)^{m/2}=2^{-m}`$ by sampling without replacement and a union bound. Fix the partition. Set the corresponding rows of $C$ zero, losing at most $q$ dimensions per bad group. Reveal the signs on $A$.

In each of $(m+1)/2$ successive rounds use one fresh position outside $A$ per good group. Compare its signed row of $C$ with the linear prediction. Pair the sign vector of the round with its negative. The two surviving subspaces of the current candidate space intersect just at zero. Subtracting the predicted equations determines every good row to be zero, and the bad rows are already zero. Their dimensions therefore sum to at most the current dimension. Conditional expectation halves the dimension at each round. This proves (7). If the observation on $A$ has kernel dimension $d$ in $V$, add $d$ to (7) by taking a linear complement of the kernel in $V$ and using injectivity of $`C\mapsto XC`$.

### Two banks

Filter $U$ by requiring each successive initial row to vanish. Let $`V_i`$ be the possible row $i$ when earlier rows vanish. By rank-nullity the sum of the dimensions is $`\dim U`$. Put $i$ in $A$ if $`\dim V_i\gt N/16`$, so $`|A|\le N/16`$.

Condition on $Y$ and apply the preceding result to
```math
             V=\{Z\in\mathbb R^{N\times p}: Z Y^\top\in U\}.
```
The dimension $d$ of its kernel on $A$ is at most the sum over $`i\notin A`$ of the dimensions of $`V_i\cap\mathrm{im}\,Y`$, identifying rows with column vectors. Filter that kernel by initial rows again and use injectivity of $Y$ on each row. For each such $i$ a fixed set of at most $N/16$ coordinates determines vectors of $`V_i`$ by ordinary pivots. Thus (7) for $Y$ with $q=1$ gives $`\mathbb E d\le N\eta p`$. Applying (7) for the independent $X$ with $q=p$ gives (6). Indeed $`X C Y^\top\in U`$ is equivalent to $`X C\in V`$. The same $Y$ is used in every row. No independence between the row intersections is required.

## 4. Realizing the normal spaces on the given binary hull

Reserve $6mp$ bits, split into two banks. In each use $N$ pairs of main bits plus $N$ auxiliary bits. Write $`d_s`$ for the difference of the two unit vectors in main pair $s$ of the first bank and $`e_t`$ for the corresponding difference in the second. For a price let $M$ be its matrix of cross-bank product coefficients on main bits. The fixed projection $`\pi`$ takes the entries $`d_s^\top M e_t`$. In particular it is fixed **before** either partition, and ignores every auxiliary slot.

Use the partitions and signs of $X,Y$ from Section 3. In each group of $m$ main pairs impose
```math
    \sum_{s\ {\rm in\ group}}(x_s+x'_s)=2\sum_{j=1}^m u_j
```
using its own $m$ auxiliary bits $`u_j`$. Use the corresponding variables in the second bank. Pin all unused bits to zero. The sum of squares of these linear equations, linearized on binary vertices, exposes the zero set as a face by minimization. Its words form a product of two banks with every group of even weight available.

For group $i$ in the first bank take a reference word with exactly one bit set in each main pair. Put it first when the sign $`\sigma_s`$ is positive and second otherwise. The distance in main bits to this reference minus one is
```math
       f_i=m-1-\sum_{s\ {\rm in\ group}\ i}\sigma_s(x_s-x'_s).
```
It is nonnegative because the reference has odd weight. Define $`g_j`$ in the second bank with signs $`\tau_t`$. On the base face minimize $`\sum_{i,j} f_i g_j`$. This is affine in moment coordinates. Its zero set $F$ is the union on words of the two cases where all $`f_i`$ vanish or all $`g_j`$ vanish. Each case leaves the opposite bank entirely free within its parity conditions. A sufficiently large positive multiple of the base penalty added to this objective exposes the same face in the original hull, by finiteness. Negate for the maximizing convention.

**Exact projection.** For $W$ as in Section 2,
```math
                          \pi(W^\perp)=S_{X,Y}.                       \qquad (8)
```
Indeed each individual product $`f_i g_j`$ vanishes on $F$ and projects to four times the outer product of column $i$ of $X$ and column $j$ of $Y$. This proves inclusion of the right side.

For the reverse, take any price constant on $F$. In a free bank, the span of differences of bit words contains every individual pair contrast with zero auxiliary change. Swap the two bits of a pair at even total weight, keeping one other bit set elsewhere in that group. In the first bank with all $`f_i=0`$, the span contains
```math
         \sigma_s d_s-\sigma_{s'}d_{s'}\qquad(s,s'\text{ in the same group}).
```
To see this, compare the neighbors obtained by flipping the set bit of the reference at $s$ or at $s'$ down. Use the same auxiliaries for both, since the main weight is $m-1$. Separately flip the unset bit of the reference at either position up with common auxiliaries at weight $m+1$. **Adding** the two differences gives the displayed contrast up to an overall sign. Fix one tight neighbor in each other group. This only needs $`m\ge3`$.

Taking four-corner differences of the constant price on these words against free words of the opposite bank removes all terms except the cross-bank products. By bilinearity the resulting form vanishes also on the indicated spans. Thus within each first-bank group the signed rows of the projected matrix agree. The other case of the zero set gives the corresponding assertion on signed columns. Together these are exactly the matrices $`X C Y^\top`$. This proves (8) even for prices using every auxiliary bit. Requiring even $m$ would break the distance argument.

## 5. Quantitative consequence

Take
```math
 \begin{aligned}
 h&=\lfloor n^2/(144\cdot256)\rfloor,\qquad g=1+\lfloor 2b/h\rfloor,\\[0pt]
 m&=16\lceil\log_2(2g)\rceil+1,\qquad
 p=\lfloor n/(6m)\rfloor,\qquad N=mp .
 \end{aligned}
```
Use $`n\ge12m`$ and $`h\ge2`$, valid for large $n$ under the cap in (2) with sufficiently small absolute $`\delta`$. Then $`N\ge n/12`$. There are at most $g$ groups after the tree cuts, each giving a space $`U_J`$ of dimension at most $`h\le N^2/256`$. The projection on pair contrasts was fixed before these spaces were used. By (6) the expected sum of their intersections with $`S_{X,Y}`$ is at most $`g(m+1)\eta p^2\le p^2/2`$. For the last inequality use $`m+1\le 2^{1+m/4}`$ for $`m\ge17`$ and $`\eta\le2^{1-m/2}`$. Fix a choice achieving this bound.

Equations (4), (5) and (8) now give
```math
                       8 b w_*\ \ge\ h p^2 .                          \qquad (9)
```
The right side is at least a constant times $`D^2/\log_2^2(2+b/D)`$. This proves (2) by applying (9) to a minimizing tree. In particular, the large rank is present on one cut among the actual partial readings at the chosen face. Even an arbitrary redesign that makes the full slack space large via visible coordinates must still meet this separate hidden requirement.

## 6. A linear-cost control even after redesign

For the comparison use the convex hull $C$ of the $10D$ points $`(t,t^2,\ldots,t^D)`$ for distinct real $t$. It is full dimensional by Vandermonde independence. A simplex on these points costs $10D$ positive inequalities and a point on the negative side costs none. This is an exact pair for all signed prices and ties. Even so, on **every** real pair and choices of preimages as in (1) with polynomial $b$,
```math
                        b\,w(K)\ge c' D^2                              \qquad (10)
```
for an absolute $`c'\gt0`$ at large sizes, with the same active and partial versions.

Use $`\pi`$ the identity and $`h=\lfloor D/16\rfloor`$. Choose $`t_0=\lfloor D/2\rfloor`$ points uniformly without replacement. Their hull is a face $F$. Indeed the product of the squared differences from their parameters is a nonnegative polynomial of degree at most $D$ with just those zeros on the list. Its negative is an exposing affine functional in the ambient coordinates. Thus $`\dim S=D+1-t_0`$.

For any one $`U_J`$, reveal first one point, then successive differences from it. Until the restrictions of those differences to $`U_J`$ have full rank, choose any nonzero vector there annihilating the differences so far. Failure of the next difference to raise the rank requires the next point to be on the corresponding proper affine hyperplane. At most $D$ of the original points can be there by the root bound. The conditional chance is at most $`D/(10D-t_0)\lt1/8`$. Stop counting failures on attaining full rank. If $`S\cap U_J`$ is nonzero at the end there were at least $`t_0-h`$ failures. Summing over possible positions gives probability at most $`2^{t_0}8^{-(t_0-h)}`$, exponentially small. The zero space needs no test. Hence all the polynomially many spaces are avoided on one face. Applying (4) and (5) gives (10).

This control needs no external lower bound. In particular the hidden kernel can have essentially maximal branchwidth when the total minimum is linear, even if one may first replace both bodies and both lifts at linear cost. It does not exhibit a binary moment hull with such a price. For a complementary check, a box with its own inequalities and point negative has $H=0$. The normal spaces of its faces are spanned by coordinate axes, so the avoidance argument can fail completely.

## 7. Comparison and verification

* [PAIR's partition proof](../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-pair/partition.md) `d5fa0be8` and [the earlier mixture proof](2027-01-01-mixed-cuts.md) charge the full slack space on both sides. The present test gives up the negative-side assertion and uses actual target normal cones. The [interval obstruction](../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-pair/intervals.md) `a4ac09f9` uses an external premise for its two-sided result. Section 6 instead tests hidden positive width alone. [The earlier cyclic example](../tickets/cv-one-vertex/star.md) `344a12a4` concerns marked sublists and uses a different target.
* [GEOMETRY](../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-geometry/selection.md) `fbddb384` avoids given spaces by the direction space of a face. Here we need its annihilator after a fixed projection. The two banks of parity conditions, opposite-bank comparisons and sign rounds give this directly. [The checked active-rank claim](../tickets/cv-check-target/review.md) `495474b1` concerns rank at a facet and does not prove a cut lower bound. Here one price lies in a cone of higher dimension.
* [INTERSECT's partial readings (21)](../../../../mixed-faces/runs/mixed-faces-dec30/tickets/mf-common-kernel/cuts.md) `49c543c4` use a common decoder under a mixed relation hypothesis. We use the same cancellation across a cut with actual positive supporting multipliers. The [earlier hidden losses](../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-dual/charge.md) `930a334c` concern differences of kernel dimensions along chains. No addition along chains is assumed here. No transfer to the four-corner space alone, or to a price for every large width, has been established. Priority is open.

**Checks.** [HiddenCuts.lean](HiddenCuts.lean) verifies eight supporting statements. They include the partial-rank inequality, the complementary-round dimension comparison, the cost of a vertical kernel, vanishing on the two supported subspaces of a cut, the contrast identities and the arithmetic of (9). Lean 4.19.0 at trust zero reported only standard axioms. [Exact fixtures](hidden_cuts.py) test 262,144 face entries at block size three, 25,600 pairs of signed layouts with intersection dimensions zero, one, two and four, 6,152 pairs of sign rounds, a cyclic example with a list of certificates of rank five and residual span of dimension three, 1,140 triples and 4,096 group budgets. Fixing the layout can leave a whole coordinate block exposed to every signing. Interpolating the section through the tested simplex vertices **after** exposure can erase their residuals. The order in Section 1 is essential. The geometry, support selection, probability estimates and asymptotic conclusions are hand arguments. Neither the author reviews nor these replays independently certify (2) or (10).

```sh
d=programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/reports
python3 -B "$d/hidden_cuts.py"
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/HiddenCuts.lean"
)
```

**Decision.** A small hidden width alone would suffice for a substantial improvement in the indicated regimes. Large width, even confined to actual payments at one face, cannot be billed independently of the target. A new price argument would have to distinguish the target from Section 6 or use more than this one-face condition. Keep the unrestricted decision open.
