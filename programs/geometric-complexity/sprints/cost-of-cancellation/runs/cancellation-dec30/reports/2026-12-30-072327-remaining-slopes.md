# Geometry · Quadratic total cut rank with a fixed number of separate readings

**Alignment at 07:23 UTC, 30 December 2026. Supervisor candidate for [signed work](../../../../../OBLIGATIONS.md).** Evidence at entry `045ae13d5bd828b1c537374acf54b7b4b91db15c`. [Previous argument](2026-12-30-070827-joint-rank.md) at `3e4c4bce9ecfd670c49607e09eaf8d9f6ba865f7`. Two changes matter. The price face can leave some unwanted slope directions alive. On the second test we account for their **joint** dimension only once. This removes the loss in $`n`$ for any fixed number of separate readings. Even inside the joint graph, labels with restricted slopes can be set aside.

## Statement

Use $`D=n(n+1)/2`$ and $`C_n`$ the hull of the singles and unordered pair products of binary words. Fix constants $`0\lt\lambda\le1`$, $`0\le\alpha\lt1`$. For each $`n`$, a finite scalar circuit of real affine maps and binary maxima has finite uniform absolute error for $`h_{C_n}`$ on all real prices. Signed coefficients, raw input skips, arbitrary depth and sharing are allowed. Take its homogeneous limit along rays. This preserves the labels and costs, drops biases and makes the answer exact.

Before choosing a price, prescribe $`r\le\exp(n^\alpha)`$ spaces $`V_i`$ of slopes, each of dimension at most $`(1-\lambda)D`$. The graph may have free separate input networks on these spaces, meaning that network $`i`$ receives a fixed linear map of the price with row space contained in $`V_i`$. These are finite real affine and binary maximum networks with any finite number of outputs and no size bound. The sole polynomial size restriction is on the number $`G`$ of **joint** binary maxima only. The joint graph may read the raw price and all separate outputs. Take $`r=0`$ for the ordinary model, or supply any allowed list even if there are no separate networks.

Normalize comparisons as $`s=Lx+Nh`$, $`h=[s]_+`$ with strictly lower triangular $`N`$ in any topological order. Here $`x`$ denotes all joint inputs, including the separate outputs as formal inputs. Let $`r_k`$ be the real rank of the submatrix of $`N`$ from the first $`k`$ hinge outputs to all later gaps. Write $`w=\max_k r_k`$, $`\tau`$ for the minimum over subcubic trees on the joint labels of the largest sum of the two crossing ranks on an edge cut, and $`b`$ for the treewidth of the undirected joint wiring with internal affine gates but with inputs and constants deleted.

**Claim.** There is a nonzero price $`u`$ and a set $`S`$ of distinct original joint labels, all tied at $`u`$. On each strict side of each label in $`S`$ there is an incident full-dimensional comparison cell whose slot-difference slope lies outside the union of all the $`V_i`$. For every order and orientation, writing $`k(l)`$ for the number of labels preceding $`l`$ in the order, we have

```math
 \sum_{l\in S} r_{k(l)}
     =\Omega_\lambda\left(\frac{D^2}{\ln^2(2+r)}\right),
 \qquad
 |S|\min\{w,\tau,b+1\}
     =\Omega_\lambda\left(\frac{D^2}{\ln^2(2+r)}\right).                 \qquad (1)
```

In particular for a fixed number of readings this is quadratic. At $`w`$, $`\tau`$ or $`b+1`$ of order at most $`n\log^a n`$ for fixed $`a\ge0`$, the gate bound is $`\Omega(D^{3/2}/\log^a n)`$ in that case. Width $`o(D/\log D)`$ suffices for a diverging gain above $`D\log D`$. With polynomially many readings of rank at most $`n^{2-\delta}`$ for fixed $`0\lt\delta\lt1`$, the full quadratic right side follows as well, by a different placement below.

The [BRIDGE cut theorem](../tickets/ordered-residuals/cuts.md) at `5c656217e2a859aea5b65923c7c8701a2c3900ef` gives the ordinary unrestricted sum over labels. Its ongoing independent check concerns that theorem alone. [TENSOR's comparison](../tickets/third-reading/transfer.md) distinguishes the list of readings from the rank of their concatenation. In particular two such lists may collectively read everything. We require finite networks. We do not extend the claims for arbitrary feature functions in that note.

## A face with a small total of residual dimensions

Fix $`\epsilon=10^{-6}`$. We construct a face with $`j=R^2`$ choices of a pair of flags, called modes. Each mode carries a copy of $`C_t`$. Write $`D_t=t(t+1)/2`$. For

```math
 \rho=\lambda/10^6,\qquad
 t=\left\lfloor c_\lambda n/\ln(2+r)\right\rfloor,\qquad R=\lfloor \rho n/t\rfloor ,
```

take $`c_\lambda\gt0`$ sufficiently small. Thus $`t/\ln n\to\infty`$, $`Rt=\Theta_\lambda(n)`$ and $`t\le\rho n/2`$. There is a price space $`E`$ and a surjective reading $`T:E\to(\mathbb R^{D_t})^j`$ such that, on the face, a word of mode $`a`$ scores exactly $`T(w)_a`$ applied to its displayed $`t`$-bit word at price $`w\in E`$. Our requirement on the kernels $`K_i=V_i^\perp`$ is

```math
 \sum_{i=1}^r \left(jD_t-\mathrm{rank}(T|_{E\cap K_i})\right)\le\epsilon j D_t .   \qquad (2)
```

Zero loss separately on every reading was used in the earlier proof. A small sum of losses permits a substantially larger $`t`$.

### Indicators and flag products

Use $`n-\lfloor\lambda n/16\rfloor`$ ordinary data labels. Write $`E_0`$ for prices on distinct ordinary pairs. For each $`K_i`$, work in the dual of $`E_0\cap K_i`$. Define $`B(e_v,e_w)`$ to be evaluation at that unordered pair, set the diagonal to zero, and extend symmetrically and bilinearly. The entries span at least $`\lambda n^2/3`$ dimensions for large $`n`$, by subtracting the codimension of $`E_0`$.

Take a split of the data into two pools, each carrying $`R`$ flags. For each flag choose $`t`$ disjoint groups on its side. Different flags may use the same data. A group is allowed to be empty. Denote the resulting list of $`k=2Rt`$ indicators by $`f_1,\ldots,f_k`$, with $`f_{ai}`$ denoting position $`i`$ at flag $`a`$.

As in the [product construction](2026-12-30-070827-joint-rank.md#one-product-bit-per-group), require one flag per side, take $`t`$ common bits $`y_i`$, put $`d_{ai}`$ equal to the product of flag $`a`$ with $`y_i`$, and set each data bit $`x_v=\sum_{a,i} f_{ai}(v)d_{ai}`$. The sum is binary by the disjointness requirements. Penalize the count and linear equalities by squared residuals and $`d=uv`$ by $`uv-2ud-2vd+3d`$. Pin spares. This uses $`2R+t+2Rt`$ extra labels within the reservation. Negating the total penalty and dropping the constant gives an exposure. Every flag pair and common word is realized.

Besides $`E_0`$, allow prices on $`d_{ai}d_{bh}`$ for each pair of opposite flags $`a,b`$ in left-right order and $`1\le i\le h\le t`$. These additional directions are private to their corresponding mode and position. The diagonal reads $`y_i^2=y_i`$. Thus $`T`$ on the enlarged $`E`$ is always onto, even when some groups are empty.

On ordinary pair prices the single and pair readings in this mode are $`\tfrac12 B(g_i,g_i)`$ and $`B(g_i,g_h)`$ for $`i\lt h`$, where $`g_i=f_{ai}+f_{bi}`$. As formal expressions in all $`B(f_l,f_s)`$, $`l\le s`$, these $`jD_t`$ expressions are independent. Each has its own mixed term from the two flags with coefficient one. Therefore the rank deficit in (2) for one kernel is at most the nullity of the list of $`k(k+1)/2`$ formal products evaluated in its dual on $`E_0\cap K_i`$. This follows by restricting a linear map to the subspace of formal combinations, then allowing the additional price coordinates. No assignment of private coordinates to the individual kernels is assumed.

### Lose few products in expectation

Use the [BRIDGE star argument](../tickets/scalar-records/simultaneous.md#two-probability-estimates) at `4912abeb9d7a7895ca7728534c7d49556113ffff`. For each dual take a basis among unordered pairs. A common split into two pools has at least $`\lambda n^2/32`$ basis edges of each of the three types (within each side and across) for every dual. Indeed an independent fair split has expectation at least $`\lambda n^2/12`$ per type. Changing a label costs at most $`n`$ edges. Bounded differences gives failure probability $`\exp(-\Omega_\lambda(n))`$, sufficient for the specified list. When there is no list, take any balanced split.

Draw whole flags in sequence, and the indicators within a flag in order. Sample bits with probability $`p=\rho/(4t)`$ independently on the side excluding positions used earlier **in that flag** and condition on size at most $`4pn`$. This conditioning costs a factor at most $`4/3`$ by Markov. At most $`\rho n`$ positions are excluded at a step. For an index $`l`$ quotient by the stars $`B(f_h,e_v)`$, all $`h\lt l`$ and all $`v`$. At most $`2\rho n^2`$ dimensions are lost. Even after excluding used positions the available entries on the current side squared, and from it to each whole side, have rank at least $`100\rho n^2`$.

Here and below a probability bound is for one dual conditional on the past. With probability of failure at most $`C\exp(-c p\rho n)`$ for absolute positive constants, the draw satisfies both conditions.

* Its diagonal $`B(f_l,f_l)`$ is nonzero in that quotient.
* The star $`B(f_l,\cdot)`$ there has rank at least $`16\rho n`$ on each whole side.

For the star, the vectors of smaller rank span a space of codimension at least $`84\rho n`$ by completing a basis and adding the resulting ranks. An independent draw belongs to a codimension-$`s`$ subspace with probability at most $`(1-p)^s`$ by conditioning off pivots. For the diagonal, split available labels again to separate at least half a basis of entries. Couple two independent copies on each side of this split before size conditioning. If zero has probability $`a`$, Cauchy–Schwarz twice gives probability at least $`a^4`$ for zeros at all four corners. Their alternating difference is twice the cross map on two independent differences of draws, each coordinate having largest atom at most $`1-p`$. Use the star estimate with rank threshold $`8\rho n`$ for this cross map, then the pivot bound for the second difference. This gives $`a^4\le2\exp(-8p\rho n)`$. Condition on size last.

Drop all products with first index $`l`$ if either condition failed. For a successful $`l`$ retain the diagonal, and at a later draw $`s\gt l`$ keep $`B(f_l,f_s)`$ if it increases rank among those retained at $`l`$ in **the quotient used at $`l`$**. The earlier star starts with rank at least $`16\rho n`$ on the side being sampled. Exclusions and retained products cost at most $`\rho n+2\rho n`$. Thus the probability of dropping the current product conditional on the past with successful $`l`$ is at most $`(4/3)\exp(-13p\rho n)`$. The retained products are independent by taking the largest first index in a dependence. This analysis allows a different dropped list per dual.

Expected nullity per dual is at most $`C'k^2\exp(-c'p\rho n)`$, since failure of a whole star drops at most $`k`$ products. Now $`k^2\le 8jD_t`$ and $`p\rho n\ge \rho^2\ln(2+r)/(4c_\lambda)`$. Taking $`c_\lambda`$ sufficiently small makes the **sum** of the expected nullities at most $`\epsilon jD_t`$. One choice gives (2). In particular there is no union bound over all the individual products.

## Keep the joint graph and account for the residual slopes

Let $`F`$ be this face, $`A=\mathrm{span}(F-F)`$ and $`I`$ any linear right inverse of $`T`$ into $`E`$. For $`v`$ in the mode price space, the derivative of the target at a price exposing exactly $`F`$, along $`Iv`$, is

```math
 f(v)=\max_{1\le a\le j} h_{C_t}(v_a).
```

Every vector in $`A`$ acts on $`E`$ by a functional of $`T`$ because each vertex does. Thus for each $`i`$, $`I^\top(A\cap V_i)`$ is in the annihilator of $`T(E\cap K_i)`$. Put

```math
 U=\sum_i I^\top(A\cap V_i),\qquad \dim U\le\epsilon j D_t.                 \qquad (3)
```

Select a nonzero exposing price $`u`$ generic in $`A^\perp`$ relative to all finitely many open-cell gap slopes of the homogeneous circuit, including the separate networks. This means avoiding all their proper zero hyperplanes there. Such a price exists by relative openness. Every gap slope of a cell incident to a tie at $`u`$ lies in $`A`$.

Keep precisely the joint labels tied at $`u`$ that have an incident slope outside the whole list on **each** strict side. This defines $`S`$ before choosing an order, tree or any of the following tests. At other tied labels orient the comparison so **every** incident open slope on the positive side is in the union of the list. If a side is absent, use that side. In a separate network the same condition holds automatically. At a strict label just substitute the winning slot in the derivative. At a tied label outside $`S`$, replace the derivative of its positive part by a new piecewise linear input function on $`v`$. All its slopes lie in $`U`$.

For this last assertion the positive part has derivative equal to the positive part of the derivative gap. Wherever it is positive, approach $`u`$ on the indicated ray from a sequence of incident positive cells, using closures if the ray is on their boundaries. Its value there is one of finitely many linear forms $`I^\top a`$ with $`a\in A\cap V_i`$ for some $`i`$. Elsewhere it is zero. On any open linear piece the slope must be one of these forms or zero, since finitely many proper hyperplanes cannot cover an open set. This argument applies to the actual intermediate functions including arbitrary reuse. An inserted input may originally have depended on earlier joint gates. Its value is kept exactly as a function of the price, with its slopes charged to (3).

Collecting linear operations leaves a derivative graph with $`g=|S|`$ comparison gaps of the form

```math
 s=L'v+H'\phi(v)+Mh,\qquad h=[s]_+,\qquad
 f(v)=c^\top v+e^\top\phi(v)+d^\top h.                                 \qquad (4)
```

Here $`\phi`$ lists the inserted functions, each with all open slopes in $`U`$. $`M`$ is strictly lower triangular. We will not discard their contributions to the true gradients.

## Locate modes that cannot hide imported rank

Use the local layout of [BRIDGE (9)–(12)](../tickets/ordered-residuals/cuts.md#a-repeated-array-with-extra-right-data) on $`t`$ bits per mode. Put

```math
 m=\lfloor t/3\rfloor,\qquad h_0=\lfloor m^2/8\rfloor,\qquad
 d_0=\lfloor m/64\rfloor^2 .
```

There is a block of $`m^2`$ cross-data price coordinates per mode. Let $`X`$ denote all such coordinates together and put $`U_X`$ equal to the coordinate projection of $`U`$ there. For a linear subspace $`W`$ of these block vectors use **leading blocks**

```math
 W[a]=\{w_a:w\in W,\ w_1=\dots=w_{a-1}=0\}.
```

Successive kernels give $`\sum_a\dim W[a]=\dim W`$. If $`W`$ is enlarged by $`h`$ dimensions, each leading dimension grows by at most $`h`$, since all are nondecreasing and the increases sum to $`h`$. Ordinary projections would not have this property.

Call mode $`a`$ good if $`\dim U_X[a]\le h_0`$. At least $`j/2`$ are good by (3) and $`D_t/h_0\le256`$ for large $`t`$. Take any polynomial list of subsets $`B`$ of the surviving labels, each of size at most $`h_0`$, including the empty set. Write $`R_B`$ for the span of rows of $`L'`$ indexed by $`B`$ on $`X`$ only. Then for every good mode,

```math
 \dim (U_X+R_B)[a]\le 2h_0\le\lfloor m^2/4\rfloor .
```

In each good mode choose the two binary data arrays of [the avoidance lemma](../tickets/ordered-residuals/cuts.md#avoid-the-raw-spans) simultaneously for this list of leading spaces. The polynomial list fits since $`t/\ln n\to\infty`$. The $`d_0`$ cross-product vectors of this mode are independent and span a space $`\mathcal P_a`$ meeting each listed leading space trivially. Put $`\mathcal P_a=0`$ for the other modes. Taking the first nonzero block in any supposed intersection gives

```math
 \mathcal P=\bigoplus_a\mathcal P_a,\qquad
 \mathcal P\cap(U_X+R_B)=0\quad\text{for every listed }B.                \qquad (5)
```

The choice of good modes does not charge the same invisible directions afresh on every window.

## One minor on all good modes

In each good mode use the [two-bank price (9)](../tickets/ordered-residuals/cuts.md#a-repeated-array-with-extra-right-data), with the same positive maximum $`P`$ throughout the product of their open weight boxes. In detail, for the chosen binary matrices $`A_a,C_a`$ with $`\lfloor m/64\rfloor`$ rows, the variable part of the score is

```math
 \xi^\top X_a\eta - y^\top A_a X_a C_a^\top z .
```

Here $`y`$ selects one row, $`z`$ at most one flag, and the fixed penalty of (9) forces $`\xi=A_a^\top y`$, $`\eta=C_a^\top z`$ and zero spares. The $`d_0`$ changes from no flag to a specified flag, keeping the selector, give precisely the cross-product vectors. Keep all the other modes strictly losing by varying **all** their prices independently near zero. All the good modes tie. At each selected endpoint there are ambient strict continuations exposing just that word in that mode. Increase its mode's positive scale and break its local tie generically in favor of the word.

Take an open subbox of these parameters on which the record is fixed. Avoid proper zeros on the parameter space of all gap forms after a choice of linear piece of $`\phi`$ and substitution of hinge bits. Finiteness suffices. Take a center there and full-dimensional ambient continuations at that center for all selected endpoints, with their actual masks and slopes of $`\phi`$. Such cells exist by refining the open winner perturbations. All the column gradients must be the indicated true vertices. No claim that all the continuations use the same slopes of $`\phi`$ is necessary.

Let $`\sigma`$ be the bits of one of these continuations, $`\Sigma=\mathrm{diag}(\sigma)`$, and let $`\Phi`$ be the open slope matrix of $`\phi`$ **on that continuation**. For any endpoint continuation with diagonal mask $`\Gamma`$, the hinge coefficients in the output gradient solve $`\delta=\Gamma(d+M^\top\delta)`$. Form the matrix $`Q`$ of differences of these vectors, flag present minus flag absent in each pair. The actual gradient on each continuation is

```math
 c+(L')^\top\delta+\Phi_{\rm own}^{\top}\big(e+(H')^\top\delta\big).
```

With a subscript $`X`$ restricting columns to cross-data coordinates, put

```math
 F_X=(1-M\Sigma)^{-1}(L'+H'\Phi)_X,\quad
 J=(1-\Sigma M^\top)Q,\quad
 F_X^\top J=(L'+H'\Phi)_X^\top Q.                                      \qquad (6)
```

Here $`1`$ in matrices denotes the identity. The last product agrees **modulo $`U_X`$ in every column** with the matrix of true cross-product changes, since all the terms using $`\Phi`$ or any $`\Phi_{\rm own}`$ have their slopes there. Hence it has rank at least $`\dim\mathcal P`$ by (5) with $`B`$ empty.

At strict gates the row of $`J`$ vanishes, because all continuations use the same bit. At a tied gate the row of $`F_X`$ lies in $`\mathcal P`$. Indeed the substituted gap from the chosen ambient cell vanishes at the center. By avoidance of proper zeros it vanishes identically as a form on the parameter space. Varying $`X_a`$ alone, the only compensation is on the selector-flag prices $`-A_a X_a C_a^\top`$ in that mode, whose adjoint has range $`\mathcal P_a`$. In each losing mode $`X_a`$ is completely free, giving slope zero. This also shows that (6) agrees with the true matrix exactly, by the trivial intersection with $`U_X`$.

Expanding a full column minor through the gate indices now gives a common set $`S_0\subseteq S`$ of $`\dim\mathcal P\ge jd_0/2`$ tied labels with independent rows in both $`F_X`$ and $`J`$. For a listed group $`B`$, the rows of $`F_X`$ inside it are in the sum of $`U_X+R_B`$ and the incoming row space of $`M_{B,B^c}\Sigma_{B^c}(F_X)_{B^c}`$ by triangular elimination. Condition (5) therefore gives

```math
 |B\cap S_0|\le\mathrm{rank}\,M_{B,B^c}.                                \qquad (7)
```

A single $`S_0`$ works for a whole list. It may change with the list. The earlier $`S`$ and the first price $`u`$ do not.

## Charge original cuts

List the length-$`h_0`$ windows of surviving labels starting just after each cut, truncating at the end. The first window has no incoming rank, hence contains no selected label of $`S_0`$. Every such label belongs to exactly $`h_0`$ windows, each receiving columns only from the earlier side of the corresponding cut. By (7), the sum of crossing ranks of $`M`$ is at least $`h_0jd_0/2`$. For any subcubic tree on surviving labels, take the partition into groups of at most $`h_0`$ leaves by deleting at most $`2g/h_0`$ edges as in [BRIDGE (14)](../tickets/ordered-residuals/cuts.md#arbitrary-groups-orientation-and-wiring). Use those groups as the list. The sum of their incoming ranks is at most the sum of the two directed ranks over the deleted edges, splitting each incoming matrix by the incident cuts. Thus $`g`$ times the largest tree cut weight is at least $`h_0 j d_0/4`$.

In the joint graph orienting slots as above preserves all static crossing ranks by the [slot change identity](../tickets/ordered-residuals/cuts.md#arbitrary-groups-orientation-and-wiring). Treat each inserted input as external. Only strict joint hinges taking the positive branch require substitution of their gap. For the diagonal indicator $`P_0`$ of those labels on the original joint graph, $`M`$ is the surviving submatrix of $`(1-NP_0)^{-1}N`$. For any partition the crossing rank of this full matrix equals the original one by multiplication on either side by invertible triangular factors as in [the substitution proof](2026-12-30-070827-joint-rank.md#return-to-the-original-paid-graph). Taking submatrices cannot increase the rank. Each local cut corresponds to the original cut immediately before the next surviving label. Restrict an original tree by pruning and suppressing degree-two vertices. Every remaining cut is inherited. Finally use the [wiring bound](../tickets/ordered-residuals/cuts.md#arbitrary-groups-orientation-and-wiring) $`\tau\le12(b+1)`$ on the joint graph. Since $`h_0jd_0=\Theta_\lambda(n^4/\ln^2(2+r))`$, this proves (1).

## Polynomial lists of smaller spaces

When $`r\le n^a`$ and every space has dimension at most $`n^{2-\delta}`$, use [UNIFORM's grouping lemma](../tickets/negative-path-packing/groups.md) at `0f51a12f91bbb4ba3c22aef166a9dc1c00cd642c` instead. Lift each space with zero apex coordinate in the pyramid on $`C_n`$. Take all base words marked. Intersect the resulting pyramidal face with its base. This is a face of $`C_n`$ isomorphic to $`C_t`$ for $`t=\Omega_{a,\delta}(n)`$, with tangent disjoint from every $`V_i`$. The conditional density estimate is unnecessary. Take $`E`$ all prices and $`T`$ the transpose of the linear part of the affine embedding. The translation adds only a common linear function to the directional answer, which can be subtracted freely. If necessary restrict to a proper subface fixing a bit. Here $`j=1`$ and $`U=0`$. The rest of the proof gives $`\Omega_{a,\delta}(D^2)`$ in both bounds of (1).

## Limits and attribution

[BRIDGE's binary example](../tickets/ordered-residuals/controls.md) realizes quadratic cut rank with linear gate cost for another support. Large rank at many cuts can be carried by the same gates. The present argument concerns a restriction on width and does not force an unrestricted gain over $`D\log D`$. The second price test uses open real variations. [BITS](../tickets/finite-cut-rank/matching.md) shows why reproducing a fixed two-bank family on finite integer prices alone can cost less rank. Neither the finite sublevel result nor the tree product for arbitrary lifts follows from this deduction.

The group count uses the two-sided flags of [BRIDGE](../tickets/scalar-records/pairs.md), the earlier direct group-product bits and a bound on the expected total deficit. It differs from the small-space argument in its hypotheses and in retaining a common error space. The extra rank step uses successive kernels across modes, then a single minor modulo all remaining feature slopes. These are structural hand arguments. Independent verification and priority for the combination remain open.

## Verification

[LeadingBlocks.lean](LeadingBlocks.lean) checks first-nonzero-block avoidance and the dimension increase under enlarging the space, intersecting with a fixed prefix kernel and projecting. These four lemmas pass Lean 4.19.0 at trust zero with only `propext`, `Classical.choice` and `Quot.sound`. The geometric inputs, expectation estimate, derivative reduction, and assembly through the common minor are hand proofs.

[Exact examples](remaining_slopes.py) test 1,953 pairs of generating vectors and their enlargements over the rationals. The diagonal line shows why separately projecting the error on every mode loses the bound. In 135 small flag tests, 15 with positive reading deficit, the deficit never exceeded formal product nullity and the private mixed controls restored full rank before imposing the kernel restrictions.

From the repository root, replay with

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30
python3 -B "$d/reports/remaining_slopes.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/reports/LeadingBlocks.lean")
```
