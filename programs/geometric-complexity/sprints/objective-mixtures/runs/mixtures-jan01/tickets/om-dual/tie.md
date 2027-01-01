# All the zero-word columns of a large tie can be essential

**DUAL · [slack](../../../../../../OBLIGATIONS.md) · adverse example for a fixed dictionary.** In the [mixture family](../../../../MODEL.md), the signed vector can be forced to use almost as many columns as there are factors. The obstruction can also be confined to the relative interior of a face of dimension $`\Theta(D)`$ in the [centered test](center.md) at `334738212db92fc2dd9fa12fa0e2bcb40c974202`. It survives **every** further nonnegative factor depending on the translation alone. One extra word indicator restricted to the new block repairs the dictionary. These statements concern detection of a failure after the dictionary is fixed. They do not give a lower bound on the minimum over redesigns.

## Statement

Start with **any** successful mixture table for $`Q_0`$ of lift cost $a$ and common width $b$ on all words and vertices. No small starting solution is assumed. Let $`r=\lfloor n/12\rfloor\ge2`$, $`k=3r`$, $`d=\binom k2`$ and $`D=n(n+1)/2`$. There is another body $Q$ with $`\mathrm{xc}(Q)\le a+O(D)`$ and a nonnegative dictionary $F$ of width at most $`b+m+O(D)`$ on all its columns with the following properties. Choose either $`m=d`$ or $`m=2^j`$ for any $`1\le j\lt d`$.

* Every pure row factors. Deleting **any one** of $m$ specified columns $`(0,q_i)`$ permits a common factorization of **all mixtures** on all remaining columns using the corresponding restriction of this same $F$. Alternatively, appending a single indicator makes the full continuum work, with no deletions.
* Nevertheless one mixture admits a mass-one signed witness. Every signed witness against $F$, at any mixture, has strictly positive mass at **each** $`(0,q_i)`$. It also needs at least one negative column. The exhibited witness uses exactly $`m+1`$ columns and has a nonnegative translation marginal. Hence the failure persists after adding arbitrary nonnegative translation-only rows.
* For the simplex choice $`m=d`$, every mass-one witness with $`T_\lambda^\top z=0`$ has signed translation average in the relative interior of the full $`(d-1)`$-dimensional tied simplex. Its winning face is exactly that simplex. Restricting the signed average to a vertex, or to **any** proper subface of the actual winning face, misses the failure. All new vertex readings are distinct on the original simplex of masks.

In the simplex case the added total cost is $`O(D)`$. Taking a minimizing input gives an adverse dictionary of cost at most $`B(n)+O(D)`$, hence at most $`(1+o(1))B(n)`$ by [the direct count](prefix.md). This is an existence statement at every sufficiently large size. For the cube, take an input point body with one target factor per pure row, $`b=\binom kr\le 2^k`$. With $`j=2k`$ for sufficiently large $k$, the resulting width $`b'`$ lies between $m$ and $`m+o(m)`$. The upper bound $`b'+1`$ on signed support in [the basis argument](center.md#two-structural-consequences) is thus asymptotically sharp, even with a negative lift of order $D$. That large example alone says nothing about a polynomial budget. If the starting cost is small one may take $m$ the next power of two at least $`a+b+D`$ whenever its exponent is below $d$, forcing proportional support at constant-factor overhead.

## One region with a cheap residual

Let $y$ list all pair inclusion probabilities, indexed by unordered pairs. The single probabilities are the incident sums divided by $`r-1`$. Thus every price reading is affine in $y$, and each affine function of $y$ has an ambient representative using the constant and pair slots. Project the old body to these readings, choosing a fixed linear section. The support stays unchanged. Choose an original vertex over each projected vertex and reuse its columns. As in [the model comparison](prefix.md#checking-the-model), this costs no more inequalities or factors.

Choose a mixture with every mask weight positive whose pair vector $`y^*`$ avoids every equality of distinct old vertex readings. These equalities are proper affine hyperplanes on the affine hull of the mixture image. Translate the old body by its winning vertex, keeping the name $`Q_0`$. Its support $`h_0`$ is now zero on a neighborhood of $`y^*`$ and nonnegative everywhere. The old deficits are unchanged.

Let $`x_*`$ have $`(s,t)=(0,1)`$ and all other bits zero. Its loss is identically one. Put $`p(x)=1_{x=x_*}`$ and $`R_y(x)=G_y(x)-p(x)`$. This is nonnegative everywhere. If it vanishes at $`y^*`$ it vanishes identically since every mask has positive weight there. In particular it vanishes on both $0$ and $`x_*`$. Write $`v=y-y^*`$ and

```math
 R_y(x)=R_*(x)+\sum_{\ell=1}^d v_\ell L_\ell(x).
```

Choose all coefficients zero for identically zero columns. For one sufficiently small $`\rho\gt0`$, the band $`\|v\|_\infty\le\rho`$ contains no pure reading, lies in the stated old region within the feasible image, and $`R_*\ge\rho\sum_\ell |L_\ell|`$ on all words. In this band the residual uses the nonnegative word functions

```math
        R_*-\rho\sum_\ell |L_\ell|,\qquad L_\ell^+,\quad L_\ell^- ,
        \qquad L=L^+-L^- .                                           \qquad (1)
```

Use row coefficients one and $`\rho\pm v_\ell`$ respectively. Every function in (1) vanishes at $0$ and $`x_*`$. The same expansion, with its own functions and the same sufficiently small radius, works for the old translation losses $`h_0-u_y(q_0)`$ on this band. Each is affine there and either positive at the center or identically zero there.

Choose $`K\ge2`$ so $`R_*+K-1\ge\sum_\ell|L_\ell|`$ everywhere. One additional word function

```math
           R_*+K-\frac{1_{x=0}}m-\sum_\ell|L_\ell|                    \qquad (2)
```

together with $`L_\ell^\pm`$ and coefficients $`1\pm v_\ell`$ supplies $`R_y+K-1_{x=0}/m`$ throughout the feasible region. It has values $`K-1/m`$ at zero and $K$ at $`x_*`$.

## The whole negative body

Take $P$ with the following vertex readings at mixture $y$.

* For the simplex use $`-v_i`$ for $`1\le i\le d`$.
* For the cube use $`\sum_{\ell=1}^j \sigma_\ell v_\ell`$ for $`\sigma\in\{-1,1\}^j`$.

These are affine images of the ordinary simplex and cube. For clarity, the only linear combinations of pair frequencies constant on the layer have all coefficients equal. Indeed exchanging labels $i$ and $j$ gives sum zero of $`c_{ia}-c_{ja}`$ over every $`(r-1)`$-subset of the other labels. Exchanging a member of that subset shows these differences are all equal, hence zero. This uses $`2\le r\le k-2`$. Consequently the simplex has the claimed dimension, the cube has dimension $j$, and all its vertices remain distinct. The origin is relatively interior in the set of possible $v$, by strict positivity of the center weights. The simplex ties completely exactly at $`v=0`$ since $`\sum_i v_i=0`$.

Use a guard polytope $W$ given by $`2d`$ points with readings $`\pm M v_\ell-2`$, and set

```math
      Q=\mathrm{conv}\big((Q_0+W)\cup P\big),\qquad
      H=\max\{h_0+M\|v\|_\infty-2,\ h_P\}.                             \qquad (3)
```

All readings use the original direct prices. Take $`M\rho\ge K+d+3`$. At the center the first branch is strictly below the whole of $P$, so every new vertex $`q_i`$ is a vertex of $Q$. Outside the band, $`H-h_P\ge K`$, since $`h_P\le d`$. The two sets of vertex readings do not coincide identically at a new vertex, because of the strict gap at the center. Charge the product lift of $`Q_0+W`$ with a simplex for $W$, the stated lift of $P$, and two nonnegative mixing weights summing to one for the hull. Homogenize both presentations by these weights, including their affine output constants. At zero weight recession directions have zero output since the images are bounded. This gives the claimed cost with free equations and arbitrary unbounded fibers. The two steps are the usual product and union formulations.

## The fixed dictionary

Use disjoint blocks for old and new vertices. All functions in one block are extended by zero on the other. Keep all word columns including every loser.

**Old block.** For each remaining old vertex fix a decomposition $`q=q_0+w`$ using an old vertex and a guard point. Such a choice exists because these sums generate the first branch and extreme points are among the generators. Use the starting width $b$ for $`G_y+h_0-u_y(q_0)`$. Add guard-point indicators to pay $`h_W-u_y(w)`$, and the constant one on this block for $`H-h_0-h_W`$. This pays the exact old rows throughout. Include the old translation-only functions from (1) as well, making just the old portion of $T$ payable separately in the band. Finally include $`C\pm q_\ell`$ in each ambient coordinate with $C$ large enough for nonnegativity. This adds $`O(D)`$ rows, so signed mass zero on the old block under these inequalities forces signed old translation moment zero.

**New block.** Include (1), (2), the constant and the fixed slacks from the simplex or cube lift of $P$. Those slacks supply $`h_P-u_y(q_i)`$ at every row, and the constant covers $`H-h_P`$. Include the following $m$ extra functions, one for each new vertex,

```math
          f_i(x,q)=p(x)+1_{x=0,\ q=q_i}.                             \qquad (4)
```

For the simplex include the additional $`m=d`$ functions $`p(x)+1_{q=q_i}`$. The width increases by $`m+O(D)`$.

Outside the band, the mean of the functions in (4) supplies $`p(x)+1_{x=0}/m`$. Use (2) with its signed-part functions and pay $`H-u_y(q_i)-K`$ from the slacks of $P$ and the remaining constant $`H-h_P-K\ge0`$. This gives **exactly** $`G_y+H-u_y(q_i)`$ on the new block. In particular all pure rows use the dictionary.

In the band, (1) and the translation terms give everything except $p$. If any column $`(0,q_i)`$ is removed, the corresponding function (4) supplies $p$ on everything left. Appending $p$ on this block alone works without removing a column. The indicator is extended by zero on the old block.

## Necessary support and an actual witness

For any failure $z$ with $`Fz\ge0`$, the mixture must lie in the band. All old terms have nonnegative pairing taken together. So do the new residual and new translation terms separately. Thus $`p^\top z\lt0`$ on the new block. Every function in (4) now forces $`z_{0,q_i}\gt0`$. In the simplex case the other $m$ functions force strictly positive total signed mass at **each** new vertex.

At the center take the uniform mean of the $m$ zero-word columns on $P$. Add $`e=1/(2m)`$ times the column vector of masses $`\delta_{(0,q_1)}-\delta_{(x_*,q_1)}`$. This is a unit-mass signed vector with exactly $`m+1`$ nonzero entries. It pairs to $`-e`$ with the true row. Old factors see zero. Every translation-only function sees the uniform mean. The functions from (1) see zero, (2) sees $`K-(1+e)/m\ge0`$, and all functions in (4) and all additional simplex tests see at least $`1/m-e\gt0`$. Hence the very same vector survives arbitrary translation-only augmentation, without any condition on kernels or choice of pure coefficients.

Finally suppose the simplex case has $`T_\lambda^\top z=0`$ and mass one. The old translation portion has nonnegative pairing in the band. All new vertex totals are strictly positive, so each new translation loss must vanish. This forces $`v=0`$ and the winning face is $P$. On the old branch the constant $`H-h_0-h_W=2`$ has positive coefficient and all other translation terms have nonnegative pairing, so the old signed mass is zero. The coordinate bounds give zero old moment. The signed translation average is thus a strict convex combination of all vertices of $P$, proving the interior claim. This applies whenever the average lies in the affine hull of the winning face, in particular to every centered test on a smaller face.

## Attribution and verification

The [supervisor's completion argument](../../reports/2027-01-01-completion.md) at `32b999167d52346b7a447e7ddc1fa3ed65c632b4` supplied the local band and guarded branch idea. It enforces hidden inequalities by fixing functions of the mixture and varying the physical completion. Here the body is explicit and we fix functions of the **columns**. The [segment comparison](../om-kernel/segment.md) at `207564cc1b72f6a2336cb5f73efc090df149aecf` distinguishes correction dimensions under two dictionaries. Our test forces every witness to have many positive columns, then repairs the failure with one row. The exact existence of inexpensive **successful** designs beyond the supplied starting budget remains unresolved. No priority or independent verdict is claimed.

[Tie.lean](Tie.lean) checks the band identity, external payment, forced positive masses, gate and reserve inequalities, full tie implication and zero moment calculation. Lean 4.19.0 at trust zero reported only `propext`, `Classical.choice` and `Quot.sound`. [tie.py](tie.py) uses $`r=2`$, an old point, 46 exact mixtures per layout and all 256 relevant word patterns. For the 15-vertex simplex and 8-vertex cube it checked 353,280 old payments each, respectively 61,440 and 32,768 new payments inside the band and 115,200 and 61,440 outside. The witness losses were $`-1/30`$ and $`-1/16`$. Geometry, band selection, the general placement and the asymptotic statements remain hand arguments.

```sh
t=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual
python3 -B "$t/tie.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Tie.lean")
node graph/github_math.cjs "$t/tie.md"
```
