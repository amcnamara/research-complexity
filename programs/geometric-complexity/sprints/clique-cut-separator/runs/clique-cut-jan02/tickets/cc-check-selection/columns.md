# Testing the same lifted columns before the free row is known

This checks the use of the earlier [tight faces](https://github.com/amcnamara/research-complexity/blob/40d790857fd93590e367000b2fee15cab73212bc/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-marginal-coupling/faces.md) and [coupling argument](https://github.com/amcnamara/research-complexity/blob/40d790857fd93590e367000b2fee15cab73212bc/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-marginal-coupling/coupling.md) in the selection claim. I give an alternative last step that actually constructs the common point's private lift. Its linear algebra is [checked in Lean](Lift.lean).

## The old arrays

Use size $l$ on $`3l`$ labels, $`m=l/4+O(1)\le l/4`$ disjoint groups of five, and $`B=2^{l^4}`$. Each group has a marker, two opposite literals of its row bit and two fillers. Other labels are fillers. The cut $`S_x`$ contains every marker and each true literal. The data mask $`D_y`$ takes the positive literal of each column bit equal to one and a prefix of fillers to size $l$. Order the group fillers first so every such mask contains them. It hits $`S_x`$ exactly $`|x\cap y|`$ times. Write $`\mathcal T_a`$ for masks hitting every completion of a partial row $a$ once or twice, and $`\mathcal T_*`$ for the empty specification. Use $Y$ for the old pair map.

For distinct labels the trade $`E(u,v;f,t)=e_{uv}+e_{ft}-e_{ut}-e_{vf}`$ has zero singleton and mass readings. With fillers $`f,t`$ its loss is the product of the cut indicators at $`u,v`$. Use $`E_{i,b}`$ on a marker and the literal of value $b$ in group $i$, $`E_{ij}`$ on positive literals of two groups, and $`\Delta`$ on two markers in different groups, always using fillers in the corresponding groups. A constant trade has a signed measure representative $`M_D`$ for any data mask $D$. Subtract both single swaps from the original plus the double swap, replacing the two fillers by the two markers. Pair terms involving any unchanged label cancel.

Here are the span and size checks behind the construction.

* After some bits are fixed treat true literals as markers and false ones as fillers. With $h$ remaining bits the span of $`\mathcal T_a`$ in pair coordinates has codimension $`1+h+\binom h2`$. Indeed the completion losses have exactly that rank by the trade evaluations. For the reverse bound consider any functional zero on the tight masks. Exchange two fillers against a common core of one marker and $`l-2`$ fillers. Differences of the two sets of incident coefficients must be constant on the other fillers, and the marker difference is minus $`l-2`$ times that constant. A two-marker core forces the constant to vanish. A marker and one literal force zero difference on each remaining literal. There are at least $`l+2`$ fillers and at least two markers.
* Thus a functional in the annihilator is a quadratic in the nonfiller indicators, including a constant $c$. Its coefficients recover the functional by first recovering the common filler pair, then the individual filler-to-nonfiller coefficients, and finally the other pairs. Testing one marker, two markers and one marker with one literal determines all marker terms. Opposite literals alone and with a marker have pair coefficient zero and linear coefficients summing to $`-c`$. Adding a third literal gives that the two new pair coefficients sum to minus its linear coefficient. Hence one linear choice per variable and one cross coefficient per pair suffice besides $c$. This gives the claimed codimension. A correction of maximum entry $W$ in this span takes coefficients of size at most $`d!W`$ by a nonsingular binary minor, for $`d=\binom{3l}2`$.
* Give each universally tight mask $`B^{14}`$ units, obtaining pair array $H$. For each partial row $a$ fixing $I$, the center $`V_a`$ can have pairs $`H+B^{11}\sum_{i\in I}E_{i,1-a_i}`$. Start with $`B^{10}`$ on every mask in $`\mathcal T_a`$ in addition to the base. Express the extra loss polynomial using disagreement bits on $I$. Each nonzero monomial involves a fixed index, since the polynomial vanishes when those disagreements are zero. A mixed term with fixed index $i$ can be removed by adding masks of one marker and two literals realizing $`y_i y_j`$ or $`y_i(1-y_j)`$, with $y$ the chosen bit coordinates. The remaining linear coefficients are nonnegative by testing unit vectors. Their total is $`O(B^{10}2^{3l}\mathrm{poly}(l))`$ by taking differences of the original evaluations. Top up to $`B^{11}`$ on fixed indices using two markers and one literal. All extra masks are tight for $a$. The residual pair correction now has zero loss on **all** rows, so it uses only $`\mathcal T_*`$. Since $`d!2^{3l}\mathrm{poly}(l)=o(B)`$, the universal weights remain within $`B^{13}`$ of their base and the other tight weights lie between $`B^{10}`$ and $`B^{12}`$. The target has the same mass and singletons for every $a$.

## Checking the comparisons

For each disjoint pair take the signed measure $`Q=V_x-M_{D_y}`$. Its only deficit is one unit at $`D_y`$, its loss on $`S_x`$ is $`-1`$, and its pair array is

```math
Y(Q)=H+B^{11}\sum_i E_{i,1-x_i}-\Delta .
```

Fix the outside bits $`x_I,y_I`$ of this block with disjoint supports. Write $J$ for the free groups, $`a=x_I`$ for the partial row and $`\Delta'`$ for a constant trade on two free groups. For every column $z$ extending $`y_I`$ put

```math
T_z=\Delta'-\sum_{i\in J}z_i E_{i,1}+\sum_{i\lt j,\ i,j\in J}z_i z_j E_{ij}.
```

This has the loss of $`D_z`$ on all completions, by $`g(j)=1-j+\binom j2`$. With $`t=B^6`$, start at $`V_a+4t\delta_{D_z}`$ and add the pair correction $`-\Delta+\Delta'+4t(T_z-v_{D_z})`$ on $`\mathcal T_a`$. Its completion losses vanish and $`O(d!tl^2)\lt B^7`$ fits the reserves. The resulting genuine column $`P_z`$ has

```math
Y(P_z)=Y(V_a)-\Delta+\Delta'+4tT_z.
```

It contains at least $`4t`$ units at $`D_z`$, outside the tight family since setting all free bits to zero misses this mask. Crucially $`P_z`$ is chosen independently of $`x_J`$.

Put $`c=B^{-6}`$, $`e=B^{-3}`$, $`\beta=e-c`$. For each column $z$ meeting $x$ once, use the two measures

```math
R_\nu=(1+\beta)Q+cP_y-eP_z+(\beta-\nu)M'_{D_y},
\qquad \nu\in\{0,1\},
```

where the primed swap represents $`\Delta'`$. At $`D_y`$ at least $`-(1+\beta)+4ct+\beta-\nu\ge2`$ units remain. Other negative terms affect only masks tight at $x$, since $`D_z`$ hits once and the swaps hit once or twice. Outside the universal tight set the subtraction costs at most $`2B^9+1`$, against at least $`B^{10}-1`$. On that set it costs at most $`2B^{11}+1`$, against at least $`B^{14}-B^{13}-1`$. Substitution gives

```math
Y(R_\nu)-Y(Q)=(B^8-B^5)\sum_{i\in J}E_{i,1-x_i}
-\nu\Delta'+4T_y-4B^3T_z.
```

This is integral even before the extension and changes only free groups. The column differences also change only free groups. Mass and singletons are unchanged. Using both repairs is useful because the averaged identity with weights $`1-\beta,\beta`$ needs no fractional raw input.

For later scaling, choose the correcting minors by permutation from one minor per number of fixed indices. Literal pairs, markers and filler counts in the restricted partition agree up to renaming. Their determinant product $D$ has $`\log_2 D=O(l^3\log l)`$. Center corrections at the universal family and column corrections at each partial family solve integral right sides. Thus $`DB^6`$ clears every atom denominator, including those in the two repairs.

## A direct witness instead of projection separation

Suppose, as checked in the reduction, that the block has feasible lifts for each common column and for both repairs, with **all** visible coordinates evaluated affinely in the old measures at the fixed pattern. The visible target at $Q$ includes the actual raw readings. Include a coordinate one so equations and slacks are linear. Fix the column lifts $`p_z`$ before varying the free row. Use $`n=s_j+1`$ inequalities, adding the constant one. The count only needs the case $`nc\le e`$.

Assume that no inequality ranks $y$ strictly above all one-hit competitors. For each inequality $i$ choose a competitor $`z_i`$ with slack at least that of $y$ for that inequality. When there are no competitors every order already ranks $y$ as required. Let $`r_i`$ be the convex average of the two feasible repair lifts for that competitor, with weights $`1-\beta,\beta`$. Its visible image under the projection $`\pi`$ is $`(1+\beta)Q+c\pi p_y-e\pi p_{z_i}`$, writing $Q$ here for the full visible target. Form

```math
w=\frac{\sum_{i=1}^n (r_i+e p_{z_i}-c p_y)}{n(1+\beta)} .
```

The projection is $Q$ and all equations hold. In inequality $i$ the single positive term $`e p_{z_i}`$ supplies at least $`nc`$ times the slack at $`p_y`$. Every remaining positive term has nonnegative slack. This yields an actual lift, irrespective of the dimension of the private variables. [SelectionLift.assemble](Lift.lean) proves that assertion with an arbitrary projection and arbitrary family of equations. It assumes the projected identities and the feasible individual lifts.

Consequently rejection gives a single physical score with the required strict ranking. This checks the conclusion also obtained by Farkas separation in the pinned argument. Using [the prefix count](one-edge.md#counting-the-rankings) inside the frozen pattern and summing over its $`3^{|I|}`$ choices, the rejected fraction of all disjoint pairs is at most

```math
3(s_j+1)\rho^{-|J|},\qquad \rho=3/2^{3/2}.
```

If lifts have only been established for patterns containing a good pair, the numerator counts only rejected good pairs. The denominator is still the total number of disjoint pairs.

## Cross-check of the pinned first claim

In [edge.md](https://github.com/amcnamara/research-complexity/blob/444d1c3faa4b2356e69dde18490cc2284ad648cb/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-marginal-selected/edge.md) take $`l=r`$, $`m=\lfloor r/4\rfloor`$ and $`B=2^{r^3}`$. The same reserve estimates hold. The single mass $`B^{14}|\mathcal T_*|\lt2^w`$ suffices, without clearing atom denominators. Any positive comparison with observed edge value $t$ is an average of forced two-mask laws. To obtain it, sample from the classes with and without the edge, giving the two masks weights $t$ and $`M-t`$ respectively at mass $M$. Omit a class of mass zero. These are integral arrays in range. Copy the observed fields exactly and use the positive fields elsewhere. Averaging restores the entire comparison measure, so the same affine common vector is feasible even if the actual input selected a different representation. A block without observations can use pure masks. Each block loses at most two groups. The fraction estimate therefore proves the first bound at the parent's choice of mass as well as the [separate proof](one-edge.md) at another mass.
