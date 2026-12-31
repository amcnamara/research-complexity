# A fixed path can put all of the pair differences on the same rows

**DESIGN · [recourse](../../../../../../OBLIGATIONS.md) · candidate obstruction.** A small cut can leave nearly full rank for most sources on its *same physical recipient set*. There is a realization of this behavior. On one prescribed path, all of the quadratic readings in [the averaged-column test](pairs.md) can use just $`O(D)`$ positions in an actual lift. We keep the older payments, all losing columns and all real objectives. The location of the path in the quantifiers matters.

## 1. What a quadratic quota gives on the very same cut

Use [pairs.md](pairs.md) at `b6ba8464f6fe6d1266a40069f21c8302a1d55814` including the exact scaled padding, marked lists and $K$ disjoint blocks for each source, with $`s=\binom{\lfloor d/1024\rfloor}{2}`$. Fix all the multipliers, averages, prices and orders, and one good path. Use the [CUT graph](../pr-cut/cut.md) at `844ebd73eb356ae8a7cbff358c1feb0fdb336bdf` on those choices. Here $`N_i`$ consists of positions for which the maximum disjoint total of the raw payment clipped to the end demand is at least $`T=2^{d/512}`$. The graph admits every alternative in the blocks. No independent path selection by a second experiment is needed.

For a fixed source $i$, at most $`2a_*b_* T`$ blocks can offer any of the $s$ alternatives with a raw entry at least one outside $`N_i`$. Indeed choose one such alternative and position per offending block. The intervals are disjoint. Each chosen recipient could receive at least $`1/(2b_*)`$ there. Summing the clipped maxima outside $`N_i`$ proves the claim. This discards an exponentially small fraction of the $K$ blocks for polynomial widths.

In every remaining block zero just the entries outside $`N_i`$. All such entries are below one. The robust rank argument therefore gives rank $s$ on $`N_i`$ itself, also after the true positive column scalings to $`\pi^\top`$. No condition on the omitted terms in the other blocks is used.

Set the source quota $`L=s`$ and recipient cap $`B\ge1`$. Use a minimizing source set $X$, $`I=tm`$, and $`H=\{\ell:d_X(\ell)\ge B\}`$. Put $`e_i=|N_i\setminus H|`$ for $`i\in X`$. If the maximum flow is $`\Phi=\rho Is`$, the exact cut gives
```math
 s(I-|X|)+B|H|+\sum_{i\in X}e_i=\rho Is.
```
Let $`r_i`$ be the minimum rank on $H$ over the remaining blocks of $`i\in X`$. Dropping the exceptional rows costs at most $`e_i`$, so
```math
 r_i\ge s-e_i,\qquad s(I-|X|)+\sum_{i\in X}(s-r_i)\le \rho Is-B|H|.       \qquad (1)
```
**Whole-demand columns.** As the supervisor observed, one may sharpen this by zeroing only outside $`H\cup N_i`$ and also zeroing the $H$ part of a column whenever it has no raw entry at least one there. Every omitted entry is below one. The auxiliary matrix still has rank $s$ and uses at most $`e_i`$ rows outside $H$. Thus even the original $H$ vectors of the columns admitting a whole-demand payment in $H$ have rank at least $`s-e_i`$. Separately, truncating all entries below one gives an invertible $s$-minor. A nonzero determinant term matches the $s$ alternatives to distinct recipients of sufficient raw capacity. At most $`e_i`$ of these can be outside $H$. The alternatives in that block have a common end and only one can be selected.

In particular for $`0\lt \rho\lt 1`$ at least $`(1-\sqrt{\rho})I`$ sources in $X$ retain rank at least $`(1-\sqrt{\rho})s`$ on $H$. Each can choose that many independent columns in disjoint blocks, paying each demand entirely inside $H$, by the same greedy argument as in pairs.md. Equation (1) sums *deficits*, never lower bounds on shared dimensions. Even if $`\rho=o(1)`$, CUT (11) has an exceptional fraction of order $`\rho d`$ when $`L=s`$. Exact support inside $H$ does not follow. On a group $`G\subseteq X`$, enlarging $H$ by all of its exceptional neighbors costs at most $`\sum_{i\in G} e_i`$ positions, or at most $`|G|\sum_{i\in X}e_i/|X|`$ for the globally cheapest such group when $X$ is nonempty. This latter choice need not put three sources in any given stage. Any use of CUT's triple argument also needs its common marks and amplification.

## 2. An adverse construction for all the alternatives on one path

Fix an ordinary register layout and **one path $P$ before constructing the lift**. Use every prefix on it, every next mask $A$, every payload reading and the close. Keep all columns for every leaf, including those departing from $P$. The construction works with cumulative multipliers at least one, chosen sufficiently large, and permits different payload orders with a fixed order at each node. The exact bodies work on *every* real objective. Only the specified menu has the special dual certificates.

Start from any real pair $`Q,R=Q+C_n`$ as in the [brief](../../../../SPRINT.md), allowing free equations, arbitrary coefficients, affine projections and unbounded fibers. Use dimension $`D=n(n+1)/2`$. Denote the bit of register $g$ of weight two by $`b_g`$, that of weight one by $`l_g`$. Write $E$ for coordinate vectors and add to both bodies the fixed-layout box
```math
 Z=\sum_{g=1}^t\sum_{i=1}^d M[0,E_{b_g}/2+E_{i l_g}],
 \qquad U=2^r-1,\quad K_0=2d+2U+1,\quad J_0=(d+U+1)^2,
 \qquad M=4(d K_0+J_0).
```
We use REGISTER's directions and extend [JOINT's first-disagreement construction](../pr-joint/path.md) at `60067bfc060b26f3dc9fa486c4ef8b1640997756`. The additional requirement is a *named common physical position* for each stage and payload on both ordinary and deviating masks. The direct term will read the **actual** endpoint mask $`B_h`$ at the current stage. The choice of the first disagreement is used only to correct it.

Let $`z_B`$ denote the endpoint indexed by a binary mask $`B_g`$ at each stage. On a direction of stage $g$ the payload coefficient is $`1/2-A_i`$, the close coefficient is $`2-2A_i`$ and other stages vanish. The cumulative minimum therefore uses endpoint bit $`A_i`$ at every visited stage. For a menu price at stage $h$, write $`A_g=P_g`$ for $`g\lt h`$ and $`A_h=A`$. The cumulative weights of the payload readings and close at $g$ are $`\alpha_{gj},\mu_g`$. Set $`L_g=\sum_j\alpha_{gj}`$, $`c=L_h/2+\mu_h`$, $`z_*=\sum_j\alpha_{hj}(1/2-y_j)`$. Then $`L_g\ge L_h\ge\mu_h`$ for $`g\le h`$. The exact segment loss is
```math
 D_w(B)=\sum_{g\le h,i} W_{gi}[A_{gi}\ne B_{gi}],
 \qquad W_{gi}=M|w\cdot(E_{b_g}/2+E_{i l_g})|\ge M L_h/2.
```
Use $`F_j(T)=T(T+1)/2-T y_j`$ and $`G(T)=T^2`$. Both are between zero and $`J_0`$ at every word with $`T=A\cdot x-u_h`$. Write $`f_h(A)=c(A\cdot x-u_h)^2+z_*(A\cdot x-u_h)`$ for the current weighted sum. Put $`k=K_0c`$ and $`R_w=J_0(L_h+\mu_h)`$. Thus $`W_{gi}\ge dk+R_w`$.

### A nonnegative product list with one common payer

The following positions factor the exact loss on every $`z_B+p(v)`$ for $`Z+C_n`$, where $v$ is any binary word. We give row and column factors. Brackets denote indicators. Indices identify fixed physical positions across the whole menu.

* Use $`t(m+1)`$ positions for elementary losses at $`P_g`$ with row weights for $`g\lt h`$. Use another $`t(m+1)`$ for elementary losses at $`B_h`$ with weights for the **current** stage only. Call the latter positions the common payers. They include the current close.
* Write $`\ell`$ for the first $g$ with $`B_g\ne P_g`$, or $`t+1`$ if none. Let $`C=B_\ell`$ if defined and zero otherwise. Call a row ordinary for $`A=P_h`$. On ordinary rows when $`B_h\ne P_h`$ add $`R_w+f_h(P_h)-f_h(B_h)`$. On deviating rows when $`\ell\ne h`$ add $`R_w+f_h(C)-f_h(B_h)`$. These are $`2t(m+1)`$ positions. For each elementary reading the row supplies its weight restricted to its type and stage. The column tests the indicated event and returns $`J_0`$ plus the difference of the two elementary losses. This is nonnegative. In the excluded cases the corresponding two masks agree.
* On deviating rows only let $`J=\{i:A_i\ne C_i\}`$, $`a_x=A\cdot x`$, $`b_x=C\cdot x`$, $`s_i=(A_i-C_i)x_i`$. Add the following for each $`i\in J`$.
```math
 c(d+s_i a_x)+c(d+s_i b_x)+2c(U-s_i u_h)+(c+s_i z_*).              \qquad (2)
```
Summing (2) gives $`f_h(A)-f_h(C)+k|J|`$. To separate the factors, index by $i$ and $`p=0,1`$. Gate on $`A_i=p`$ and $`C_i=1-p`$, so $`s_i=(2p-1)x_i`$ on the column. In the first term split by data coordinate $v$ and $`A_v=e`$ with row coefficient $c$ and column value $`1+s_i e x_v`$. Use one position for $`d+s_i b_x`$, then $t$ for the register term with row weights $`2c`$ and columns $`U-s_i u_h`$. Use $m$ columns $`1+s_i(1-2y_j)`$ weighted by $`\alpha_{hj}/2`$, and a unit column weighted by $`\mu_h`$. All are nonnegative. This costs $`2d(2d+t+m+2)`$ positions with **no stage index on the quadratic data terms**.

It remains to allocate the box loss less the extra amounts just added. The following are separate nonnegative products, in $`10td+t`$ positions at most.

1. For $`g\lt h`$ use two columns per $`(g,i)`$ for differences from $`P_g`$, separating the globally first differing bit in lexicographic order from all others. Pay $`W_{gi}`$ except on that first bit for deviating rows, where the coefficient is $`W_{gi}-(dk+R_w)`$. The row tests $`g\lt h`$. Thus on a deviation the subtraction occurs exactly for $`\ell\lt h`$.
2. At $h$ for ordinary rows use two positions per bit for the local first difference from $`P_h`$ and the remaining differences. The first coefficient is $`W_{hi}-R_w`$, the rest $`W_{hi}`$.
3. For deviating rows and $`\ell\le h`$, use positions indexed by $`h,i,A_i`$ and equality or strict inequality. Columns test the case and the opposite endpoint bit. Pay $`W_{hi}-k`$ in the equality case, $`W_{hi}`$ otherwise. When $`\ell=h`$ this subtracts exactly $`k|J|`$.
4. For deviating rows and $`\ell\gt h`$ use one position per stage with column test $`[\ell\gt h]`$. Since $`B_h=P_h`$, its row weight is $`\sum_{i:A_i\ne P_{hi}}W_{hi}-(dk+R_w)`$. There is at least one such bit.
5. For each deviating row with $`\ell\ne h`$ return $`k(d-|J|)`$ in $`2td`$ positions by gating on $`A_i=p`$ and the column conditions $`\ell\ne h,C_i=p`$.

Thus either strict case on deviating rows subtracts exactly $`R_w+k|J|`$ overall. The resulting list factors the full loss, with length at most
```math
 F=4t(m+1)+10td+t+2d(2d+t+m+2)=O(D).                               \qquad (3)
```
The same factors read mixtures by linearity. In particular they accept every product of a box point with a target point by choosing one convex decomposition, fixed across prices. There is no adaptive choice of a column based on the start mask.


### Exact lifts, physical costs and the old residual

Write $`A_w`$ for the nonnegative row of coefficients just constructed. Introduce a display $v$ and $F$ nonnegative positions $y$ with the equations
```math
 A_w y=w\cdot v-\min_{v'\in Z+C_n} w\cdot v'\qquad(w\text{ in the menu}).
```
Here the minimum is over $`v'\in Z+C_n`$. The menu can be finite, one price per node. For a larger menu keep a basis of the affine equations. This changes neither their consequences nor the multipliers on inequalities. Call the resulting outer lift $`\mathcal O`$. The column factors give feasible preimages of every point of $`Z+C_n`$. Its menu objectives attain the exact minima, with nonnegative multipliers $`A_w`$. No nonnegative factorization theorem is needed for this step.

Present $`R+Z`$ twice at a common output using equations.

* The exact block is the old positive lift of $R$ and the box cube, costing $`b+2td`$.
* The auxiliary block is the old negative lift of $Q$ and $`\mathcal O`$, costing $`a+F`$.

The projected intersection is exactly $`R+Z`$ since the auxiliary block contains it. On the menu use zero multipliers on the exact block, and optimal multipliers of $Q$ together with $`A_w`$ on the auxiliary block. This gives a dual certificate on the full lifted intersection since the minima are additive and attained there. All other real prices retain exactness via the exact block. Call the resulting cost $`f=a+b+2td+F`$ (unused slots may be omitted).

Pad **after** adding $Z$, with $`\lambda=n^9`$. The negative presentation for $`(Q+Z)+\lambda(R+Z)`$ uses the original negative lift and box, then one copy of this intersection. The positive one for $`(1+\lambda)(R+Z)`$ rescales one copy. The total is at most
```math
 a+2td+2f=3a+2b+6td+2F=O(a+b+D).
```
This need not preserve a finite cap. When $`a+b\le n^3`$ it is at most $`4n^3`$ eventually, still satisfying $`s a_* N_0\lt \lambda`$ in pairs.md. All overheads count inequalities once. The construction exhibits specific lifts, not a requirement that these positions survive a redesign.

At each history $B$ take one terminal optimizer $`q_B`$ of the old $Q$ and a fixed preimage. Use the same lift and the same list of multipliers for $Q$ in both negative copies. Use $`z_B`$ in the box. For the average in pairs.md take, in the intersection, the points $`q_B+z_B+c_B(X)`$ using the factors above and any exact preimages. Average in both blocks. Write $`\bar c_B`$ for the average of these terminal words. The resulting negative point is
```math
 q_B^*=(1+\lambda)(q_B+z_B)+\lambda\bar c_B .
```
It wins even at the full terminal price off the menu, by exactness. For a target word image $`c'`$ above this negative point use in the rescaled positive intersection $`q_B`$ and the convex combination of column factors at
```math
 z_B+\frac{\lambda\bar c_B+c'}{1+\lambda}.
```
Use any supporting exact preimage at the same output. These are common columns across all prices, including every losing cross. Finitely many choices for the same output may be separately indexed as in the brief, each used at every price.

On a disjoint probe at $`(h,j)`$ the common payer reading $`F_j`$ at $`B_h`$ has value $`1/(1+\lambda)`$ on this mixture. All the matched words have value zero there. Its multiplier at that step is $`1+\lambda`$ for **every** mask. The entire gap is one, so all other contributions are zero. Thus the $`tm`$ sources are the same physical positions across the whole sibling menu, with genuinely tied orders, every disjoint cell marked and no restriction on the descendant leaf. The argument also works before padding with $`\lambda=0`$.

On any menu switch, the full negative raw payment vector has the form, up to a fixed permutation,
```math
 (v_e,\ \lambda v_e,\ h_e,\ 0),\qquad
 v_{e\ell}=\beta^{Q}_{e\ell}z^Q_\ell(q_{B(e)}),\qquad
 h_e\in\mathbb R_{\ge0}^{2td+F}.                                  \qquad (4)
```
The two old blocks are identical up to scale. The third contains the explicit box positions and the $`\lambda`$-scaled positions of $`\mathcal O`$. The last contains the inequalities of the exact intersection block with zero menu coefficients. This equality applies also at every crossed column by replacing the end index. The two old blocks have **constant slack across the component words** of a fixed leaf. Consequently every nonzero contribution in the second-difference identity of pairs.md comes from the same $`2td+F`$ physical positions, over all stages. This holds even if the old terms dominate the total and the normalized entries of the new positions are very small.

Deleting the third block leaves the full old vectors with the displayed duplication and positive normalization. Their rank is exactly the rank of the old raw columns. Zero old vectors remain zero. Those columns need not be switches for the old positive lift. For a point base they all vanish. For general $Q$ we place no upper bound on the old residual beyond its actual width. In particular a large row support here may come from those old terms. This is the distinction between (4) and a bound on a sampled nonnegative rank.

## 3. What this rules out

**Price of reuse on this menu.** Take a point base with the genuine positive simplex on the $`2^n`$ word images. This is an expensive all-price pair. Every selected disjoint cell pays one, independently of $`b_*`$. Despite the expensive completion, (4) has at most $`2td+F=O(D)`$ active positions on the menu. The block proof in pairs.md uses only the marked mass and ordered bound once the lists are fixed. They hold here with mass one. The error estimate may count just the active positions and the batch argument has unit demands. Thus all $I$ sources have the quadratic rank and simultaneous assigned loads on this very menu. After deleting those $`O(D)`$ positions no selectable column survives. The entire-source cut has value at most $`B(2td+F)`$ for cap $B$. For example $`B=1`$ gives vanishing relative flow for quota $s$ despite all those local ranks. No basis change increases the dimension of their union. The initial simplex still counts, so this is not a cheap pair.

**Exact support before padding.** Keep the point base and $`\lambda=0`$. Here the true negative lift is simply the box, costing $`2td`$ (drop the zero-scaled copy). At each stage reserve $`u=\lceil\log_2 d\rceil`$ tag bits of the mask and assign distinct tags to the other $`d-u`$ bits. For each such bit use all pairs of masks with its tag that differ just by deleting that bit. Put each pair consecutively with deletion last in the common tie order. Endpoints do not repeat. For every payload at that stage use the deleted singleton as end data and empty start data. Only the mismatched bit pays, by the actual negative cube coefficients. Every split must send it the full unit. The earlier stage endpoints agree because these are siblings.

There are $`2^{d-u-1}`$ repetitions per bit and source. Across all stages omit unused rows. The normalized columns are coordinate vectors with $`t(d-u)`$ represented coordinates, each repeated $`m2^{d-u-1}`$ times. Thus the exact design parameters are $`(m2^{d-u-1},1,1)`$ and the rank is $`t(d-u)`$. Deleting the reused positions kills all selected columns. Reselecting other switches in this unpadded box still leaves at most $`2td`$ physical recipients. This is consistent with the different terminal premise of the padded result.

**Cheap sampled lists and an exposing objective.** For a separate control let the point base use $`\mathcal O`$ alone for $`Z+C_n`$, dropping the exact intersection block. Add coordinate bounds $`[-L,L]`$ with $L$ large enough to contain $`Z+C_n`$ in every coordinate. Use upper bound two instead on the coordinate $`y_1y_2`$. Call the projected polytope $O$. It contains $`Z+C_n`$, has the same menu minima and costs at most $`F+2D`$. Its upper value two is attained because no menu price sees that coordinate. Starting at any feasible true column we may increase just that coordinate to two. The negative and positive lists $`Z+\lambda O,(1+\lambda)O`$ then have total size $`O(D)`$, meet all the menu readings and admit the same displayed columns. They need not give the stipulated terminal winners on untested continuations. Minimizing $`-E_{y_1 y_2}`$ gives a difference of minima $`-2`$, whereas the target minimum is $`-1`$. Thus these cheaper descriptions fail exactly where the missing all-price condition matters.

**Scope.** The construction leaves three freedoms open. One can choose a path after the lift is fixed, change the multipliers or require one auxiliary block to handle every branching menu. The marker positions are shared on the prescribed menu. We make no claim about every representation of those same bodies. A proof using old residuals, several incompatible paths on one lift, or additional price requirements must price those changes explicitly.

## 4. Checks and attribution

The first-disagreement mask and gated quadratic correction are from JOINT's [single-path factorization](../pr-joint/path.md) at `60067bfc060b26f3dc9fa486c4ef8b1640997756`. Our additional current factor and repair use the actual endpoint on both types of rows. The exact intersection preserves these physical positions and the old losses at the cost above. [CYCLE's full-tree toggle](../pr-cycle/payers.md) at `3bc026cf48c6c5f91a76b0115b8f59da670267d6` also gives common unit payers and one-bit switches, on another addition with a favorable routing. The tag argument here is a direct ordering of such switches. [REGISTER's independent construction](../pr-register/alignment.md) at `f92e0f7715f0c446c1383f4251d825f003a8e82f` obtains the same diagonal minor at every stage using additional segments and tags. Here a single fixed box suffices for the location bound on every sibling switch, without a claim of identical minors. CUT reported all-history sampled tests. These relayed comparisons are not inputs. The supervisor independently obtained the rank observation and supplied the stronger truncation and matching argument in section 1. None of these comparisons establishes priority.

[Shared.lean](Shared.lean) checks the summed correction identity, marked cost, strict-case balance, unit conversion and cancellation of constant old terms. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. [Exact replay](shared.py) independently constructs the row and column factors in doubled units. It compares 98,304 crossed entries on two stages, checks 100 padded marked comparisons and 640 tagged single-bit switches. The extension to all sizes, assignment of true dual witnesses, exposed counterprice and rate statements are hand proofs, without independent review.

```sh
d=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-design
python3 -B "$d/shared.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Shared.lean")
node graph/github_math.cjs "$d/shared.md"
```
