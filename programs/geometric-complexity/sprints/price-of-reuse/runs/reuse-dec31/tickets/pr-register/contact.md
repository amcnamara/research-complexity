# Confining every optimal multiplier on prescribed register paths

**REGISTER · [faces](../../../../../../OBLIGATIONS.md) · author result.** A small set of negative inequalities can contain **every possible payer** on all the sibling lists of a prescribed path, even after scaled padding. The two polytopes here give the exact support difference at **all real prices**. The cost of enforcing the omitted prices has not disappeared. We retain the starting widths in the accounting. The [unrestricted question](../../../../SPRINT.md) stays open.

## 1. Quantifiers

Take any nonempty real polytope $Q$, $`R=Q+C_n`$ and lifts of widths $a,b$ in the brief. Prescribe $`p\ge1`$ paths, each with its own ordinary bank layout and mask sequence. The sample for each path includes **every** prefix followed by any sibling mask, any payload order at each stage and any stopping substep including the current close. The end columns may continue anywhere. All choices of legal successive scales are allowed on the new bodies.

There is a common addition followed by the [DESIGN padding](../pr-design/pairs.md) $`\lambda=n^9`$ and a redesign of the lifts, costing in all
```math
                 5a+2b+O(pD),\qquad D=n(n+1)/2.
```
On **each** side a fixed set of at most $`a+O(pD)`$ physical positions contains the support of **every** optimal dual at **every** sampled price. This gives the same bound on the union of all raw payers for arbitrary common preimages, any choices of terminal optimizers, the enlarged averages in [adaptive.md](../pr-design/adaptive.md) at `42d91187e36af7a0418cebdeb1d03a87e68b59e1`, all positive witnesses, thresholds and splits. Equations are free. Affine projections, arbitrary real data and unbounded fibers are allowed. A version keeping the original positive witnesses is given in Section 5.

For fixed $p$ the replacement costs a universal multiple for each fixed bound on $p$, by full dimension of $R$. We do not preserve a sharp finite cap. In particular starting from any hypothetical $`o(n^3)`$ sequence gives such a sequence. With old $Q$ a point, the sample has only $`O(pD)`$ available positions on each side while the full prices require exponential width. For $`p=O(\log n)`$ and $`a=O(D\log D)`$, a cut using all sources and all available negative positions costs $`O(BD\log D)=o(tmk)`$ at $`k=\Theta(d/\log n)`$, $`B=o(n/\log^3 n)`$. This concerns prescribed paths. It places no restriction on what a tester choosing the path **after** the lift can obtain.

**Attribution.** [CUT's strict witness](../pr-cut/box.md) at `db75feea2094370ff123a59523a974062a385861` motivated the construction. [CUT's criterion](../pr-cut/reserve.md#1-an-all-price-criterion) at `ad741bb0515dc70bffd16200c2a55e0a8d76ffed` identifies the needed rank on facets meeting a small inner polytope. We give the inner polytope and force its touching normals into a family on which [the earlier REGISTER factorization](alignment.md) at `f92e0f7715f0c446c1383f4251d825f003a8e82f` works. We include the sufficiency argument with a radial enlargement. [JOINT's related transfer](../pr-joint/transfer.md) at `ee30f34b4f48ea8266a663ccea319ed43674c795` handles branching with chosen multipliers. The supervisor's face comparison distinguishes support from a particular allocation. Here, after converting globally tight rows to equations, positions tight over the entire preimage of a sampled face lie in our designated set, without requiring any particular end face.

## 2. A polytope controlling the touching normals

Work first on one layout and path $P$. Throughout use minimization. Write $`F_{g,A,j}`$ for the payload reading $`z(z+1)/2-zy_j`$ and $`G_{g,A}`$ for $`z^2`$, where $`z=A\cdot x-u_g`$. All bit squares are reduced. The bits of register $g$ are $`u_{g,s}`$ with weights $`2^s`$ starting at $`s=0`$. For $`r\ge2`$ use
```math
             g_{gi}=E_{u_{g,1}}-2E_{u_{g,0}}+E_{u_{g,1},i}.
```
By [the segment calculation](alignment.md#2-the-altered-bodies-and-the-prices) its readings at stage $g$ are $`1-2A_i`$ and $`2-4A_i`$ respectively. Other stages see zero.

We construct $`E'\subseteq X`$, both of width $`O(D)`$, with two properties.

1. Every sampled successive minimum on $X$ is attained in $`E'`$.
2. Every price minimizing on $X$ at some point of $`E'`$ is a sum on **one** branch through stage $h$ of readings with masks $`P_g`$ before $h$ and arbitrary $A$ at $h$. The coefficients $`\alpha_{gj},\mu_g`$ on payloads and closes are nonnegative. Write
```math
       L_g=\sum_j\alpha_{gj},\qquad H_g=L_g+2\mu_g.
```
The sequence $`H_g`$ is nonincreasing, with absent stages zero. Here the price need not be a legal successive one.

Take $`E'`$ to be the hull of $`s(h,A)=\sum_{g,i}B_{gi}g_{gi}`$, using earlier masks $`P_g`$, current $A$ and later masks all one half. Its lift has $`e_0=t+2td`$ inequalities,
```math
 \theta_h\ge0,\quad \sum_h\theta_h=1,\quad 0\le z_{hi}\le\theta_h,\quad
 B_{gi}=P_{gi}\sum_{h\gt g}\theta_h+z_{gi}+\tfrac12\sum_{h\lt g}\theta_h.
```
At each chosen stage this just uses the unit cube. Define the affine functions
```math
\begin{aligned}
 p_{gi}&=1-2P_{gi},\qquad d_{gi}=P_{gi}\theta_g+p_{gi}z_{gi},
 \qquad \delta_i=\sum_g d_{gi},\\[0pt]
 a_i&=\sum_g z_{gi},\qquad b_i=\sum_g\theta_g P_{gi}.
\end{aligned}
```
All except the signs lie in the unit interval. At the pure lift of $`s(h,A)`$, $`d_{gi}`$ marks precisely the changed bits at $h$.

### Permitted displacements

We describe a fixed lift using linear functions of a **formal** price $w$. A linear functional $`f(w)`$ represents a primal direction by the dot product. A symmetric test $`f=0`$ with cap $b$ means adding that direction times a variable in $`[-b,b]`$ to the displacement. A one-sided test $`f\ge0`$ uses a variable in $`[0,1]`$. A minimum at zero displacement requires the indicated sign or, for a symmetric test with positive cap, equality. Use cap one unless stated. The output adds the sum of displacements multiplied by one small $`\varepsilon\gt0`$ to the base point. All constraints on the actual lift are linear and independent of $w$.

First impose membership of $w$ in the following linear span by symmetric tests on a basis of the annihilator. In this display $E$ also denotes the dual coordinate basis.
```math
\begin{aligned}
 w={}&\sum_{g,j}\alpha_{gj}F_{g,P_g,j}+\sum_g\mu_gG_{g,P_g}
     +\sum_i U_i E_i+\sum_{i\lt l}R_{il}E_{i,l}\\[0pt]
    &-\sum_{i,j}D_{ij}E_{i,y_j}
     -\sum_{g,i}T_{gi}\sum_s2^s E_{i,u_{g,s}} .
\end{aligned}
```
These coefficients are linear functions. Read $`\alpha_{gj}`$ from the low register bit paired with payload $j$, and $`\mu_g`$ from the low singleton. Subtract the reference readings and read the remaining disjoint coordinates, using the low bit for $`T_{gi}`$. This also defines extensions away from the span.

Use one-sided tests for nonnegative $`\alpha,\mu`$ and for $`H_g-H_{g+1}\ge0`$ at $`g\lt t`$. Impose $`\alpha_{gj}=\mu_g=0`$ by separate symmetric tests of cap $`\sum_{h\lt g}\theta_h`$.

For register and data pair corrections use the symmetric tests
```math
\begin{aligned}
 T_{gi}&=0 &&\text{with cap }1-d_{gi},\\[0pt]
 T_{gi}&=p_{gi}H_g &&\text{with cap }d_{gi},\\[0pt]
 R_{il}&=e T_i+f T_l
  &&\text{with cap }\min\{a_l^{(e)},b_i^{(f)}\},\quad i\lt l,\quad e,f\in\{0,1\}.
\end{aligned}
```
Here $`T_i=\sum_g T_{gi}`$ and $`a^{(1)}=a,\,a^{(0)}=1-a`$. Each minimum uses four inequalities. At a pure generator the last test with positive cap has $`e=A_l,f=P_{hi}`$. It gives $`(A_iA_l-P_{hi}P_{hl})H_h`$ by subtraction of products.

For each payload $j$ use one flow. Use one more flow for singletons. Denote their price coordinates by $`(D_i^*,\gamma_g)`$, respectively $`(D_{ij},\alpha_{gj})`$ and $`(U_i,L_g+\mu_g)`$. Impose $`D_i^*=0`$ with cap $`1-\delta_i`$. The flow has signed variables subject to
```math
 |v_{i\sigma}|\le\sum_{g:p_{gi}=\sigma}d_{gi},\quad
 |u_g^*|\le\sum_i d_{gi},\quad
 \sum_{i,\sigma}v_{i\sigma}=\sum_g u_g^*,\qquad \sigma\in\{-1,1\}.
```
Add the displacement whose value at $w$ is
```math
                \sum_{i,\sigma}v_{i\sigma}\sigma D_i^*
                         -\sum_g u_g^*\gamma_g.
```
At a pure generator each differing bit $i$ permits both signs of a unit flow between $`(i,p_{hi})`$ and $h$, all other variables zero. Thus $`D_i^*=(A_i-P_{hi})\gamma_h`$. In particular this handles the singleton difference on a closing square as well. The flows cost $`O((m+1)(d+t))`$, avoiding a separate payload test per stage and bit.

These identities prove property 2. A minimum in $`E'`$ is achieved at a pure generator, so all the tests there apply. In the displayed span they replace the reference mask by $A$ at stage $h$, with the correct singleton, pair, register and payload corrections. All later coefficients are zero.

### The sampled faces really meet the small hull

Use multiplier two throughout each sampled branch on this summand alone. Coefficients are nonnegative and $`H_g`$ strictly decreases from each visited stage to the next, including the transition to zero. On the base lift, minimizing through stage $k$ with current mask $Y$ requires exactly the prescribed binary masks through $k$. This follows by the strict individual bit signs and the existence of the generator $`s(k,Y)`$. If $`Y\ne P_k`$ the entire weight is at $k$ with $`z_k=Y`$. If $`Y=P_k`$ the lift is a mixture of the corresponding pure generator and later generators. In the latter case all changes through $k$ vanish.

On **every such base minimizer**, all symmetric tests with positive cap have zero value and every flow costs zero. In the deviating case all active signed coordinates agree with $`\gamma_k`$ and flow conservation applies. In the matching case the residuals vanish, and a flow can reach only future stages with zero coefficients. One-sided contributions are nonnegative. The joint domain of base variables and displacements is a bounded polytope fixed before scaling. At its finitely many vertices with nonoptimal base cost choose $`\varepsilon`$ small enough to preserve strict loss, simultaneously over the finite menus at multiplier two. Thus the optimizers are exactly the base minimizers with zero variable on each strictly positive one-sided test. This vertex argument extends by convexity, since every optimal point is a combination of optimal vertices.

These descriptions are nested. The earlier masks stay fixed and all strictly positive tests stay strictly positive, including the stage decreases. A cumulative minimizer inside the previous face minimizes the new reading there. This realizes the successive faces and proves property 1 at every legal scale, since the successive faces do not depend on a choice implementing them. For sums the successive faces add, by minimizing first on the whole sum and then on the resulting sum of faces. Hence a legal scale on the sum only needs to give the required projected face on that sum.

Finally adjoin one point by convex hull to obtain $X$. Use
```math
                  \sum_j E_{u_{1,0},y_j}-J E_{y_1}
```
for $J$ sufficiently large. Its sampled costs are strictly positive, while the base minima are nonpositive. It can only restrict the supporting prices at $`E'`$. Its purpose is the exposure in Section 5. Including this point costs two additional inequalities by the construction in Section 4. A width bound for $X$ is
```math
 x_0=e_0+2D+4t(m+1)+2(t-1)+4td+
           16\binom d2+(m+1)(6d+2t)+2.
```
The last group before the apex includes both the zero tests and the flows.

## 3. All incident facet gaps

Use a separate copy indexed by $j$ of $`E'_j,X_j`$ and of the box with flags $`Z_j`$ of [alignment, Section 2](alignment.md#2-the-altered-bodies-and-the-prices) for each prescribed path. The latter has $`N_Z=t(d+1)`$ segments. For $`\rho=1`$ or $`\rho=\lambda/(1+\lambda)`$ set
```math
\begin{aligned}
 B&=\sum_{j=1}^p(Z_j+X_j),\qquad K_\rho=Q+\rho C_n+B,\\[0pt]
 E&=Q+\sum_j Z_j+
       \mathrm{conv}\bigcup_j\left(E'_j+\sum_{i\ne j}X_i\right)\subseteq K_\rho.
\end{aligned}
```
The inclusion uses the target zero word. Every sampled successive face meets $E$. Use property 1 on the corresponding summand and take successive optima on all others. Conversely a facet normal of $`K_\rho`$ whose minimizing face meets $E$ has property 2 for some path. Indeed a minimizing point in the convex hull gives a minimizing term from the union. Equality in the sum of lower bounds forces the chosen $`E'_j`$ point to optimize on $`X_j`$.

We need a common nonnegative factorization of these incident facet gaps on **all points** of $`K_\rho`$. For each price assign one witnessing path $j$. Use the following common column choices. Decompose the point once into an old $Q$ point, a scaled convex mixture of words, and one point of every summand of $B$.

* Old $Q$ and every $`X_i`$ use ordinary slacks at fixed lifts, with their own optimal duals at the actual facet price. This includes the selected $`X_j`$. There is no requirement that basis prices on different paths have joint optimizers.
* Each $`Z_i`$ uses its segment slacks, at full weight except that $`Z_j`$ uses weight $`1-\rho`$. Choose a decomposition into segment endpoints for each, with these same mean parameters.
* Pay the remaining $`\rho`$ times the gap on $`C_n+Z_j`$ by the products of [alignment, Section 3](alignment.md#3-all-sampled-prices-on-all-columns), one list per path. For every list take the same word mixture times the endpoint mixture for its own box. The price uses only its assigned list.

Here are the precise changes needed for arbitrary incident normals. In the earlier formulas use $`c_g=H_g/2`$ and $`z_g=\sum_j\alpha_{gj}(1/2-y_j)`$. Thus $`|z_g|\le c_g`$ and earlier stages cover $`c=c_h`$. Zero coefficients are allowed. The only new case is a deviating close with $`\mu_h\gt0`$. Include one more column per stage for the closing square at the first flag's mask in the base reading. In (10) use weight $`L_h/2`$ on the empty-payload product, the same payload weights on the nonempty products, and add $`\mu_h`$ to the reserve weight. The sum still includes exactly $`c+s_i z_h`$ since the reserve has the same gate. All terms stay nonnegative, and (11), (12) and the flag debits use only the identities above. The target minimum is zero and each segment gap has the same sign formula. This proves a bound of
```math
 c_0=2N_Z+x_0,\quad
 r_0=t(2m+3d+5)+2d(2d+m+4),\quad
 H=a+p(c_0+r_0+t)
```
on the number of positions for all the incident facets together. Every column works also at all losing rows.

## 4. A strict lift at contact

The full body $`K_\rho`$ costs at most $`s_\rho=[\rho\lt1]a+b+pc_0`$ by $`Q+\rho C_n=(1-\rho)Q+\rho R`$. The small body $E$ costs at most $`e=a+p(c_0+e_0+2)`$. For the union part use weights $`0\le\eta_j\le1`$ summing to one and sum independently scaled copies
```math
                     \sum_j\big(\eta_j E'_j+(1-\eta_j)X_j\big).
```
Indeed in a convex combination indexed by $j$, the $i$-th component is in $`E'_i`$ in term $i$ and in $`X_i`$ otherwise. Conversely use the same $`X_i`$ point in every term where it is needed. This avoids a quadratic dependence on the number of paths.

Use the classical convex hull formulation of Balas as stated in [Conforti, Di Summa and Faenza, v1, Theorem 1](https://arxiv.org/pdf/1711.00891v1#page=1) for two nonempty polytopes. Here the projected sets are bounded but lifts may be unbounded. To scale a lift by a nonnegative variable homogenize all right sides, equations and affine constants with it. For positive weight division works. At weight zero every recession vector projects to zero by boundedness and zero itself is permitted. Thus two lifts plus two nonnegativity constraints on weights summing to one suffice for the hull of the union. The same argument applies to the separate scaled terms above.

Take $`q_\circ`$ interior to $`K_\rho`$, which has full dimension by the target singles and pairs. For sufficiently small $`\tau\gt0`$ use
```math
 J=\mathrm{conv}\big(K_\rho\ \cup\ (q_\circ+(1+\tau)(E-q_\circ))\big).
```
Every facet disjoint from $E$ still gives a valid inequality on $J$ by strict slack on compact $E$ and finiteness. Every point of $E$ lies in the interior of $J$, by interpolation with the interior point $`q_\circ`$. Take this lift of width $`s_\rho+e+2`$. Convert all inequalities tight everywhere in it to equations.

For the same output add $H$ fresh nonnegative variables. Equate each incident facet gap to the corresponding nonnegative linear combination of these variables from Section 3. The resulting projection contains $`K_\rho`$ because the common column values solve every equation. Conversely all facets now hold, so the projection is exact. The total width is at most
```math
                            s_\rho+e+2+H.
```
For any point in $E$ there is a preimage strict on every remaining inequality of the $J$ lift. Average one strict witness per inequality. Mix a small positive weight of this average with a lift of a point just beyond the desired output on the same line, possible by interiority. If no inequalities remain this step is vacuous. Independently attach the Section 3 variables for the desired point. At a sampled price take a winning point in $E$. Its zero gap excludes the entire $J$ block in **every** optimal multiplier vector by nonnegativity. This is the claimed uniform support restriction even if the actual columns used for the switches never use the strict preimage.

## 5. Witnesses, padding and price outside the menu

Let $W$ be the sum of [CYCLE's toggles](../pr-cycle/payers.md) as realized in [alignment, Section 2](alignment.md#2-the-altered-bodies-and-the-prices) for all the layouts. Write $`N_W=tm+td+r\binom t2`$ per layout. First add $`B+W/(1+\lambda)`$ to each starting body. Then pad at the stated scale. The final bodies are
```math
      Q^*=(1+\lambda)K_{\lambda/(1+\lambda)}+W,\qquad
      R^*=(1+\lambda)K_1+W=Q^*+C_n.
```
Use Section 4 for each core and product lifts for $W$. This adds $`4pN_W`$ inequalities to the sum of the two widths and $`2pN_W`$ to the possible positions on each side. For the block exclusion take the strict core witness with any winning toggle preimage. A separate option uses the actual product padding of $`Q+B`$ with the Section 4 lift of $`K_1`$, still keeping $W$ separate. This gives $`2a+O(pD)`$ available positions on the negative side and total cost $`5a+2b+O(pD)`$ or less by the displayed counts.

Fix one tree of legal prices. At leaf $L$ choose terminal points $`q_L,B_L,W_L`$ for the old negative body and additions. Use the matched words $`c_L(X,y)`$ of [DESIGN](../pr-design/adaptive.md#1-scope-and-costs) and negative outputs
```math
       (1+\lambda)(q_L+B_L)+\lambda c_L(X,y)+W_L.
```
These lift by Section 4. Take the averages with one set of preimages. At any price $w$ the gap of a component is exactly
```math
  (1+\lambda)(d^Q_w(q_L)+d^B_w(B_L))+
          \lambda d^{C_n}_w(c_L(X,y))+d^W_w(W_L).
```
This applies on both crossed directions with the appropriate row and leaf, including every suffix. It recovers the mixed differences of DESIGN since only the target component varies. Positive translates lift because the projection is exact. On one designated layout one may take the disjoint unit switches of [alignment, Section 5](alignment.md#5-one-set-of-columns-and-positive-witnesses). Take the prescribed $W$ endpoints there, leaving the other layouts' factors fixed. In the positive core use the mixture with weights $`\lambda/(1+\lambda),1/(1+\lambda)`$ of the matched average and the probe with current register zero, both added to $`q_L+B_L`$. The shifted toggle output restores the probe, and the core wins at the paying price. The ordinary toggle multipliers give the same sole positive unit payer. All losing columns retain their chosen preimages. This is one family of actual choices. The bound by $`H+2pN_W`$ requires none of them.

To preserve a pre-existing set of positive uses instead, keep the unmodified product of the old positive lift and the additions for $`K_1`$. This costs $`b+pc_0`$, leaves the negative assertion intact and gives up the positive support assertion. Use the unshifted probe in the last component of the same mixture. The old multipliers gain factor $`1+\lambda`$ and the probe weight cancels it. If scales must increase, use [the earlier dual adjustments](crosses.md#2-increasing-a-price-without-changing-the-payments-being-compared) on the old tree. Keep the resulting price scales in all crossed gaps. The threshold cannot increase with this product. These are alternative representations and choices.

**Full price check.** At a point before alteration all cost is positive. After alteration, pair off the bits arbitrarily and use the sum of the squared paired differences plus the leftover singleton if present. Choose the apex constants $J$ in Section 2 large enough to beat the rest of each $`X_j`$ strictly here. Every singleton coefficient of this price is one. For each box or toggle segment its direction lies outside the span of the duplicate words. The data and flag segments have unequal nonzero singleton entries in ratio $`-2`$ and the payload toggle has an unpaired changed singleton. A pure pair direction violates equality to a copied product, equality to its singleton, or zero on the fixed leftover. Perturb slightly in the annihilator of the duplicate words to break all these ties, preserving the strict apex and excluded-word inequalities. Both added bodies have unique exposed points. For old $Q$ a point the exposed negative face therefore projects, after translation and scaling, to $`C_{\lfloor n/2\rfloor}`$. The [earlier comparison](alignment.md#7-scope-and-verification) with [Kaibel and Weltge, v6, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) gives exponential full width. No cheap initial pair follows. With arbitrary $Q$ its old face remains.

**Verification.** [Exact arithmetic](contact.py) uses Boolean differences to check 1,728 prefixes, 23,040 generator costs, 44,208 pairs of optimal generators mixed equally and 294,912 full entries for the extended factors including ties, zero payload weights and deviating closes. It imports [alignment.py](alignment.py). [Lean](Contact.lean) checks isolation on a flow edge, the mixed pair identity, cancellation of the aggregate flow, interpolation, strictness, exclusion by a zero gap and imposition of a facet. All seven declarations report only `propext`, `Classical.choice` and `Quot.sound` at trust zero on Lean 4.19.0. The geometry, lift construction, coverage of all prices and counting are hand deductions without independent verdict. In addition to [the earlier searches](crosses.md#controls-comparisons-and-checks), I searched the stale semantic index for convex hulls and disjunctions, checked the primary Balas statement above and the academic graph under arXiv 1711.00891 and [the journal identifier](https://doi.org/10.1007/s10107-018-01358-9). The reference slice is empty, with some citations in the December 30 OpenAlex supplement. No priority determination.

```sh
d=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-register
python3 -B "$d/contact.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Contact.lean")
node graph/github_math.cjs "$d/contact.md"
```
