# Exact inheritance and paid repairs at a minimum

Use the [joint criterion](pair.md) on a genuine prefix of $p$ gates in a homogeneous minimum parent $`M=G(m)`$. Write $`b_0=M-p`$ for its true suffix cost. Expose $F$ at a center $q$ with $`P(F)=C_n`$, $`n=m-k`$, and put $`T=P^\top`$. Strict gates pass the winning derivative and ties take one shared maximum on directions $`Tw`$. The same smaller graph works at every price, including directions with ties. The derivative of a finite maximum is the maximum of the derivatives of all its active slots. The derivative of a difference is the difference of the derivatives. In particular the target restricts to $`h_n`$. Compress the derivative prefix as in [the pair proof](pair.md) at cost $r$.

Consider a parent representation (1) using $u,v$ leaves over this prefix. Its excess and the number of inactive leaves are

```math
      e=u+v-2-b_0,\qquad Z=(u-u_q)+(v-v_q),                              \qquad (8)
```

where $`u_q,v_q`$ count maximizing leaves at $q$ on the respective sides. Here $`e\ge0`$ by parent minimality. Substituting both derivative lists gives a child of cost at most $`r+u_q+v_q-2`$. Hence the saving is at least $`p-r+Z-e`$. This direction holds for every permitted center and projection. In particular, high excess can consume all the apparent saving even if many negative slots disappear.

## Lifting *both* lists back

For generic ordinary bit fixings the best such accounting is exact. More precisely **every child pair over the derivative prefix** occurs as the active lists of a parent pair on the same prefix, in the sense of its restricted derivatives. Its negative list need not grow at all. New positive leaves may be numerous but are all inactive. This yields the identity

```math
 M-r-\min_{\rm child}(u'+v'-2)
        =p-r+\max_{\rm parent}(Z-e).                                   \qquad (9)
```

Both sides concern fresh trees. The minima range over all signed readings, allowing a different common scalar in each representation.

Use [the star decomposition](../ir-cover/star.md#what-to-keep-at-the-center) at `b2c032de06fea20ad6014a94f9f84f2c680fc146`. On the full parent space take $`\dim F=D_n`$ and a relative interior $q$ avoiding the finitely many nontrivial resolved gap zeros on $`E=\mathrm{lin}(F-F)^\perp`$. These conditions allow all ordinary bit fixings with generic center. Decompose $`z=e'+Tw`$ with $`e'\in E`$. The derivative of every prefix signal on $z$ equals its derivative on $`Tw`$ plus a linear function of $`e'`$. Indeed a tied resolved row vanishes on $E$ by genericity, and strict choices just propagate linear shifts. For any fixed $`v_0\in F`$ the support derivative has shift $`v_0\cdot e'`$.

With a general center and projection use the same argument on $`U=\mathbb R q+\mathrm{im}\,T`$, with $`e'\in\mathbb R q`$. All tied rows vanish on this line. Both decompositions are direct since a price $`Tw`$ constant on $F$ must have $`w=0`$ by full dimensionality of the child. In the slice case (9) holds with parent representations required to agree only on $U$, with excess still defined by (8). This excess can be negative. Parent minimality applies only to representations on the full price space.

Given child leaves $`a'_i,b'_j`$, lift their coefficients to original readings $`a_i,b_j`$ and adjust raw linear terms using the decomposition. Choose shifts so that

```math
       D_q a_i(z)=a'_i(w)+v_0\cdot e',\qquad D_q b_j(z)=b'_j(w).
```

These derivative maxima differ by $`h_F(z)`$. At $q$ the original positive readings equal $`h_m(q)`$ and the negative readings equal zero, by homogeneity.

For each prefix comparison strict at $q$, write $`s_i`$ for its output minus its slot winning at $q$ and $`t_i`$ for its output minus the other slot, as functions of the **original** input. Both are nonnegative readings, $`s_i(q)=0`$, $`t_i(q)\gt0`$, and $`s_i\gt0`$ implies $`t_i=0`$. Let $`S=\sum_i s_i`$. For each lifted reading $f$,

```math
                      |f(z)-D_q f(z)|\le C_f S(z).
```

This is the signed error induction of [the earlier extension](../ir-cover/star.md#equality-of-compatibility-with-the-price-of-extending-a-reading). In summary, a tied hinge is 1-Lipschitz, a strict choice adds at most its own slack and linear combinations sum errors with absolute coefficients. Taking a maximum preserves the largest error bound. Therefore for $`C=\max_i C_{a_i}+\max_j C_{b_j}`$,

```math
 \max_i(a_i-CS)\le h_F+\max_j b_j\le h_m+\max_j b_j .                   \qquad (10)
```

The first inequality is equality wherever $`S=0`$. No corrected derivative changes since $S$ vanishes on a neighborhood of $q$.

Keep the negative leaves. Add these positive leaves, writing $`l_x`$ for the raw word scores.

* Include $`b_j+l_x`$ for every $j$ and every word outside $F$.
* Include $`b_j+l_x-t_i`$ for every $j$, every word in $F$ and every strict prefix comparison $i$.

All are dominated by the right side of (10) and strictly below it at $q$. When an outside word wins, the first list fills (10). Otherwise a face word wins and $`h_m=h_F`$. If $`S=0`$ the corrected readings suffice. If $`S\gt0`$, one $`t_i`$ is zero so the second list fills it. This proves exactness at all prices in the stated space, giving the converse and (9). The extra positive leaves have equal costs in $Z$ and $e$. They are a device for testing inheritance, with no claim that the resulting full parent is efficient.

**Reordering after restriction.** For a derivative order that does not come from a parent prefix use (1)–(3) of [the pair test](pair.md) directly on its actual retained signals. The derivative graph must still form a legal computation closed under the inputs it uses. An unavailable original slot cannot supply a free parent slack, and computing the entire ancestor closure could change the parent budget. We make no assertion of (9) for such an order. For an order induced by a genuine parent prefix, $`b_0`$ counts all later gates, even later strict gates. Do not add those strict losses a second time.

## Charge both lists at once, even when the common scalar can change

Assign maximizing leaves on closed full cells for both lists, using a common fan as in [the joint alternative (3)](pair.md#a-linear-alternative-for-proposed-contact-assignments). Choose $J$ disjoint pairs of blocks, each pair within a sign, and require one attaining leaf on the union in place of its two old leaves. Keep singleton blocks as they are. Propose one gate $`z_l`$ for each pair, the maximum of its old readings. Denote by $`\mathcal T`$ the entire family of tests (3) for these **merged assignments**, still on the old features. All new leaf coefficients are free. In particular we do not prescribe the old negative maximum as the new common scalar.

Make a matrix with $J$ columns. For each tuple of measures in $`\mathcal T`$ take one row per component $`\gamma`$ of that tuple on either side, with entries $`\gamma(z_l)`$. Write $D$ for its rank, zero for no rows. It suffices to use the ray table after refining by all prospective comparisons. For simultaneous decomposition of a point test, use **the same ray coefficients for all components at each point**, in the smallest cone containing that point. This cone belongs to every containing closed cell. All required sign conditions survive, the sum of the measures still cancels pointwise and all evaluations are preserved. Thus finer subdivisions preserving the assigned sets cannot artificially increase $D$.

Pay for just $D$ columns spanning these columns on the whole row set. If the required representation still failed, there would be a test tuple annihilating the augmented features and therefore every chosen column, in every component. By spanning it would annihilate *every* proposed column. This is impossible since computing all $J$ maxima realizes the merged assignments exactly using the old pair of functions. Hence a new simultaneous representation exists. For a specified sublist the exact test is that **no** tuple vanishes component by component on the whole sublist. Rank is a sufficient upper bound on the necessary charge. In particular high rank for one dictionary need not prevent low cost.

The old fixed-offset tests could forbid a change even if both trees together can realize it. The component test allows that change under the assigned contacts. Changing the contact regions themselves is allowed by testing new assignments, or by (2) of the pair proof.

## Comparison with the preceding rank loss

Apply this procedure at the parent, with rank $D$, and after projecting, with rank $`D_q`$. For this comparison pair only leaves on the same side whose assigned cells meet the center in their closures. Remove inactive leaves on the child. Use the same selected pairs there. An active leaf without a full contact can be counted as an unassigned singleton, paying for it conservatively, or separately deleted. Before restriction the cost is at most $`p+D+u+v-J-2`$. Thus $`J-D\le e`$ by minimality. Directly after restriction,

```math
 M-M'\ge (p-r)+Z-e+(J-D)+(D-D_q).                                      \qquad (11)
```

This is the analogue of [the previous (15)](../ir-cover/pressure.md#one-loss-on-one-child) with both signs paid. The two rank terms count a total of $`J-D_q`$, once. For a full-space exact-cost parent representation $`e=0`$ every such pairing starts at full rank. These statements require genuine prefixes for the parent calculation. The child calculation uses one projection for both signs.

### When the difference is a literal restriction of row spaces

Choose the full-space generic center as above, now avoiding nontrivial resolved zeros on $E$ for the **two lists of comparisons as well**. This is possible for each fixed finite representation. Assign contacts on open cells by a fixed tie order per list and take closures. The leaf shifts along $E$ are the same within each active list, since their pairwise differences vanish at the generic center. More explicitly one may include all pairwise leaf differences in the finite avoidance list. Thus an active pair maximum has the same linear shift as its two leaves. The incident assignment on directional cells is precisely the assignment on child directions, pulled back by $`e'+Tw\mapsto w`$. Use a fan recording the prefix signs, all maximizing cells and the target. Artificial splits that choose different labels at persistent ties are unnecessary.

In the parent test restrict **all signed masses** to actual incident cells, with positive masses on their assigned incident cells and zero component for every deleted inactive leaf. Keep the pointwise cancellation condition. The rows obtained are exactly the child rows. Indeed lift each point evaluation at $w$ to

```math
                \delta_{Rq+Tw}-\delta_{Rq}
```

with one sufficiently large $R$ for the finite tuple. Each difference evaluates the directional version by local linearization and homogeneity, and their total measure still cancels. A correction of either sign at the center is legal for each leaf with incident contacts. If an active leaf has no such contacts, its test component can have only nonpositive mass. Take the following convention to avoid a spurious sign at the center. **Discard all unassigned active leaves on the child**, zero their components on the restricted parent test and add their number to $Z$ for this calculation. They are unnecessary by continuity. Then each retained block has an incident cell. The same convention handles merged assignments. In (11) this only improves the original bound computed with the inactive count.

Conversely on all these incident cells, the prefix signals, proposed pair maxima and support agree with their homogeneous directional versions. Project the point measures to child directions. The linear shifts cancel separately in each component by raw balance. The value on the target stays normalized and the sign conditions on contacts are preserved. This proves the row claim, hence $`D_q\le D`$. For a general projection the same comparison works on the slice table, using shifts along $q$. On that table the full parent minimality inequality need not hold. The elementary saving calculation with the actual child rank does not require a row-space identification for nongeneric choices.

In particular one cannot convert absence of a few chosen parent tests into a rank saving unless all surviving rows have smaller span. Both the admissible assignments and the excess of the initial representation matter.
