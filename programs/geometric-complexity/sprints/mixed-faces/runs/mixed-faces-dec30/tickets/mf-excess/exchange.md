# Exact cost of using payment rows in place of ordinary inequalities

**PAYMENT · [Slack](../../../../../../OBLIGATIONS.md) · Author characterization.** Fix either $`K=K_k`$ or its active face $`K=M_k`$ with the tests, norm and costs in [Cones, Section 1](cones.md) at `821d6d25cf082cae16f37b7feefabec583a4c968`. Write $`q=\mathrm{xc}(K)`$, $`d=m^2`$. The exact subtraction in Sections 1–2 uses the **same** $K$ on both sides.

## 1. An exact subtraction at the ordinary minimum

Take the facet slack matrix $S$ of $K$ relative to its affine hull, with **all** vertices $V$ as columns. The one-selector binary atoms are vertices, being distinct binary points in the unit cube. Let $`A^T`$ have as columns the $d$ corrected readings on these vertices at test $T$. The superscript here is a test index. Use a list $W$ of nonnegative real rows on $V$. It must pass two tests for each $T$.

* For the loss row $`L^T`$ on the vertices, call row $i$ usable if some nonnegative combination of the rows of $W$ equal to $`L^T`$ uses row $i$ with strictly positive coefficient. Require such a combination for the loss itself, allowing any support. Averaging finitely many representations gives one using every usable row positively.
* For the slope identity, use only usable rows. Assign those rows vectors $`v_i^T\in\mathbb R^d`$ common to all labels, setting the other vectors to zero. Require

```math
 \sum_i v_i^T W_i=A^T,\qquad
 \sum_i \|v_i^T\|_2 r_{ij}\le\gamma d\quad(1\le j\le p),\qquad
 r_{ij}=\left(4^{-m}\sum_{x,y}W_i(j,x,y)^2\right)^{1/2}.                 \qquad (1)
```

Call (1) with this usability requirement the payment test. It involves no facet coefficients or choice of radius. Independently define how many ordinary inequalities these rows can replace,

```math
 \sigma(W)=q-\min_{B\ge0,\ BW\le S}\mathrm{rank}_+(S-BW).
                                                                        \qquad (2)
```

Here $B$ has a column per row of $W$. The order is entrywise. Both zero savings and full savings can occur. The quantity lies between zero and $`|W|`$ since $`B=0`$ is feasible and concatenating the two factorizations gives one for $S$. The exact excess is

```math
 \boxed{\displaystyle
 c_\gamma(K)-q=\min_{W\ \mathrm{passing}\ (1)}
 \big(|W|-\sigma(W)\big).}                                             \qquad (3)
```

The number of rows may be restricted to the known stable upper bound. A particular signed recovery on atoms alone does not suffice. The savings in (2) allow **all** the other inequalities and all their preimages to change.

**Proof.** For any lift, fix one preimage per vertex using the designated atom preimages. The matrix $U$ of slack values there is nonnegative. LP duality gives $`S=DU`$ with $`D\ge0`$ since every facet is tight. Under actual payments keep in $W$ all rows used at the center of any test. Coefficient comparison gives (1). Every used slope needs positive intercept by the open box, so all rows needed for slopes are usable. The other rows factor the residual for their chosen facet coefficients, giving the lower bound in (3).

Conversely take any factorization $`S=DU`$ into nonnegative matrices where $U$ contains $W$ and all further rows needed for (2). Use the affine hull of the pairs $`(z,U_{\cdot z})`$ for $`z\in V`$ as equations in the output and slack coordinates. Impose just nonnegativity of the slack coordinates. Every vertex lifts, and by affine continuation the facet slacks equal $D$ times these coordinates. Thus the projection is exactly $K$, even if the equations admit extra lifted points. This is the ordinary slack factorization argument, with equations chosen to preserve **all** affine identities on the selected columns. In particular (1) gives the prescribed slopes everywhere.

For each test the averaged loss representation provides intercepts $`w_i^T`$ strictly positive on all used slopes. Choose a single radius below every $`w_i^T/\|v_i^T\|_1`$ with nonzero denominator. Finitely many tests and rows suffice. Both identities hold on the entire affine hull. Throughout this box the loss is a nonnegative slack combination, tight on the original winners since every center-supported slack vanishes on all their lifts. Shrinking the radius if needed keeps all center coefficients strictly positive on their original support, preserving exactly the minimizing face. This proves (3).

**Charging just the responsive rows.** There is a version in which $W$ needs only the rows with nonzero slopes. Keep the slope identities and budgets, omitting usability for now. Append all $`L^T`$ to $S$ to obtain $`\widehat S`$. In (2) use $`\widehat S`$ in both places and impose

```math
 B_{L^T,i}\gt0\quad\text{whenever }v_i^T\ne0.
```

Exclude infeasible choices. The same minimum formula holds with these savings depending on the chosen slopes too. The residual factorization now supplies the remaining center payments as well as the remaining facet contributions. Its rank without reservation is still $q$ since each loss is a nonnegative combination of facet slacks by tightness. This proves the variant in both directions. The positive coefficient requirement cannot simply be replaced by vanishing on winning columns for a supplied factorization, as the [bounded example](centers.md) shows.

The ordinary part is the slack factorization theorem of Yannakakis in [Fiorini, Kaibel, Pashkovich and Theis, Theorems 2.5–2.6](https://arxiv.org/pdf/1111.0444#page=7). Here the affine hull, positive support condition and joint norms carry the extra requirements on the same finite rows.

## 2. What this forces in any replacement

Take **any** ordinary minimum and **any** section over the vertices. Write $U$ for its $q$ rows. For each sublist $W$ of $U$, $`\sigma(W)=|W|`$ by retaining the ordinary coefficients, since the complement has just $`q-|W|`$ rows. For a lift of size $`q+t`$ the same argument gives, for **every** sublist and **every** ordinary facet certificate matrix $D$,

```math
 |W|-t\le \sigma(W)\le |W|,\qquad
 \mathrm{rank}_+(D_W W)\ge |W|-t .                                      \qquad (4)
```

Here $`D_W`$ denotes the columns on the given sublist. For the second bound refactor the partial product in the ordinary identity for $S$ and retain the complement. This uses ordinary complexity alone. Thus in a stable lift with $`t=o(pd)`$ the broad responsive rows from [the cone comparison](cones.md#2-why-the-lost-set-is-large) would have to replace all but $`o(pd)`$ of their own number of ordinary inequalities. Their contributions must retain that much nonnegative rank even in isolation and for every choice of dual certificates.

There is a second, quantitative comparison which uses just a given minimum's rows. At each test $T$ retain any row zero at all winning columns, allowing a superset of the usable ones. At label $j$ further require support probability $`\gt\tau^2`$, with $`\tau`$ from [Cones, Section 1](cones.md#1-the-same-ordinary-subproblem-for-both-minima). Take the rank $`a_{Tj}(U)`$ of the vectors $`\mathbb E[U_i(j,x,y) Z]`$ for the retained rows, where $Z$ here denotes the sign-product vector. Set

```math
 E(U)=\mathbb E_T\sum_j (d/2-a_{Tj}(U))_+ .
```

If a stable replacement of size $`q+t`$ replaces $s$ old rows, in the sense that the remaining $`q-s`$ are present on the chosen vertex sections up to positive scaling, then

```math
 s+t\ \ge\ \mathrm e\,\tau E(U).                                          \qquad (5)
```

Indeed in the support proof project on the **input** side off the span of the retained mixed moments in the new lift. All remaining terms with nonzero slopes have support at most $`\tau^2`$, so the same trace bound forces at least $`d/2`$ dimensions. The old rows present can contribute at most $`a_{Tj}(U)`$. Each of the $`s+t`$ new rows counts for at most $`1/(\mathrm e\tau)`$ labels in expectation by the hit argument. Applied with a minimum having $`E(U)=\Omega(pd)`$, this forces a cubic change of rows or a cubic addition. No premise about the size of the radius enters. The conclusion holds for every such minimum, even if different minima have different ranks.

## 3. An upper test for any given minimum

Here use $`K=M_k`$, or restrict any minimum of the guard body to $`H=0`$ first and take the active vertex section. Suppose $`m\ge2`$. For a mixed position $`(a,b)`$ and binary mask $`\nu`$ on labels define the visible slack

```math
 P_{ab,\nu}=Z_{ab}+\sum_{j:\nu_j=1}(s_j-X_{ja}-Y_{jb}).
```

This selects the $11$ or $00$ cell at each label. Call the position good if for **every** mask, its slack row on all active vertices can be written $`\sum_i c_i U_i`$ with $`c_i\ge0`$ and

```math
 \sum_i c_i r_{ij}\le\gamma-1/\sqrt{2m}\quad\text{for all }j .
```

Nonnegative representations always exist by tightness. The extra condition controls fragmentation. If $`b_0`$ positions fail, stability on the full guarded body costs at most

```math
 \mathrm{xc}(K_k)+2p b_0+O((p+m)^2).                                     \qquad (6)
```

For each failed position append the $11$ and $00$ cell rows per label, taking any one feasible table witness per vertex. At atom columns they are deterministic, with norm $`1/2`$ at the given label and zero elsewhere. By summation they give every required mask on that position within the budget since $`\gamma-1/\sqrt{2m}\ge1/2`$. Also append the two literal slacks for every bit in both banks at each label, costing $`4pm`$ inequalities. Use the affine hull construction in Section 1 on the enlarged list.

At a test take $`\nu_j`$ to be the prescribed bit on the chosen side at this pair. Let $`D_j`$ be its mismatch mass, one of the literal slacks. The identities are

```math
 A_{ab}=P_{ab,\nu}-\sum_{j:\nu_j=1}D_j,\qquad
 \sum_{a,b} P_{ab,\nu} + \sum_{a,b} P_{ab,\nu}^{\mathrm{opp}} = mL .
```

In the second identity the opposite term selects the other cell with a mismatched prescribed bit. Its sum over labels at each pair is a visible parity-one mask, since the mixed coefficient is always minus one. It has a nonnegative representation by the old rows by tightness. The identities follow on each table and extend affinely. Thus one can devote half of $L$ to the second identity divided by $m$, and half to the ordinary literal sum. This pays every slope with positive intercept, including when several positions use the same row. Per label the positive mask contribution costs at most $`d(\gamma-1/\sqrt{2m})`$ by the triangle inequality. At most $m$ prescribed-one literal slacks each have a slope of length $`\sqrt m`$ and norm $`1/\sqrt2`$. The total fits (1). Join the guard by scaling as in [Cells, Section 3](../mf-payment/cells.md#3-a-simultaneous-stable-replacement) at `daeb33e9c9659cc222ef1cebf4632d3bac7391f1`. Its bounds pay the guard part on a common smaller box and vanish on the active atoms. This proves (6).

The mask identity is the mechanism of [the paired construction](../mf-red/radius.md#2-a-shared-affine-payment-on-every-feasible-point) at `a43f110fe3779b652994747a04c86a705a589c6f`. Here it gives an explicit comparison with any minimum of the same fixed body. In particular $`b_0=o(d)`$ on one such minimum would suffice. Setting $`b_0=d`$ always gives the unconditional upper bound $`2pd+O(d)`$ at balance, also available by joining the entire paired formulation by containment. For the standard one-bit lift all positions are good. For an individual table presentation at growing $k$ the positive mask representation can instead cost exponentially much. Equations (3)–(6) allow the values on true minimum extensions to differ from that presentation.

For example on the ordinary full table at $`k=m`$, at each label the coefficients on its pattern rows for the positive mask are forced to be one on exactly $`4^{k-1}`$ atoms and zero on all others. The total cost at that label is $`2^{k-2}`$. This calculation uses just the table nonnegativities with no separate redundant rows.

## 4. Checks

[Exchange.lean](Exchange.lean) proves a common radius for finitely many center and slope pairs, continuation of linear identities, forced zero payment at a positive winner slack, the cell-cap identity in [the example](centers.md), and the comparison on replacing a sublist. Lean 4.19 reported `propext`, `Classical.choice` and `Quot.sound`. [exchange.py](exchange.py) checks 500 mask identities and six fragment sizes, 2,294 cap samples, 80 section evaluations and 3,072 independent character coordinates in each of two block layouts. The general geometric continuation, residual rank characterization, support estimates and asymptotic deductions are hand proofs. No independent verdict.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-excess
python3 -B "$d"/exchange.py
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Exchange.lean")
node graph/github_math.cjs "$d"/exchange.md "$d"/centers.md
```
