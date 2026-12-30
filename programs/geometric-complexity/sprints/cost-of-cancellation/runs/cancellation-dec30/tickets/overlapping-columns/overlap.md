# Comparing two restrictions with their full simultaneous product

This is a statement about the **best** witnesses under arbitrary redesign, separate from [the split example](split.md). Keep the entire fractional family there, with common weights, the same penalty and all objectives. For an index set $V$ of selectors let $\mathcal K_V$ be the full family on those selectors with the same payload. Equivalently these are the projected prices. When a large group is present by itself the omitted selectors may also be held at fixed half payments in the ambient space, as explained below.

Consider costs $(r,H,I,d)$ in [the adaptive estimate (19)](../common-certificates/weak.md) at `f0542890059f7167a35f5e8ed9f0a2192ce4b6e3`. Count one common factorization as in [equation (1)](split.md) with **every** translated column, including at losing translations. For the information experiment at all indicated selectors take independent symbols $A_i$, each a star with probability one half and otherwise a uniform ordinary left subset, as in [the parent test](../common-certificates/entropy.md). Use the same independent weights $X$ across them. The guard assignments can be fixed linear functions of the weights and $\lambda$ once the symbol is specified. For example use fixed small wrong amounts for stars, half splits on internal edges of end blocks and the specified whole payments elsewhere. Choose the small amounts below the minimum weights with the sum required in (8). This defines valid linear fillings on the **whole** box. It is the visible price that determines the reading.

Write $H=\mathcal H(\Gamma\mid A)$ in nats. Put $I=\sum_\ell\mathcal I(A;W_\ell\mid X)$ for the weak orders with ties of the maxima of the clipped entries over the right omissions. For bookkeeping include zero as a reference. Adding this reference to any order costs at most $\ln 2$ per row since only its bottom class could be zero. Thus $r+I$ changes by at most a constant factor. The residual $d$ averages the star shifts and nonstar clipped losses over the tested pairs and prices. Only finitely many labels are used. Assume measurable readings for continuous sampling.

## The two directions

Let $V_1=C_0\cup B_1$ and $V_2=C_0\cup B_2$ consist of a common core and disjoint wings. Write $V=V_1\cup V_2$. More generally use a finite cover by nonempty $V_a$. There is no limitation on the overlaps. Put $`t=|V|`$, $`t_a=|V_a|`$, and let $N$ be the total number of payload labels.

* Given any witnesses on the separate $`\mathcal K_{V_a}`$, one witness over **all** $\mathcal K_V$ satisfies
```math
 \begin{aligned}
 r&\le \sum_a r_a+2+\#\{\text{edges}\}+tN,\quad\space
 H\le\sum_a H_a,\quad I\le\sum_a I_a,\\[0pt]
 t d&\le\sum_a t_a d_a .
 \end{aligned}                                                       \qquad (8)
```
* Given one witness on $\mathcal K_V$, each $`\mathcal K_{V_a}`$ has a witness of width at most $r$. Its three other costs can be chosen simultaneously with
```math
           H_a\le 3H,\qquad I_a\le 3I,\qquad t_a d_a\le 3t d .          \qquad (9)
```
For **any nonnegative linear combination** of these three costs with the indicated selector weighting, the factor three can be replaced by one for that combination. In particular no factor is lost for a pure physical width comparison.

The tables are exact on the full domains, regardless of the distribution measuring the three statistics. The added lift in (8) costs at most the sum of the local added lifts if those are charged, and in (9) it costs at most the global added lift. There is no assumption they are small. As throughout the assignment, the upper constructions give tables or equivalent exact tested outer lifts. They are not constructions of a small positive sum on all ambient directions.

## One column per sum, including at intersections

Here is a detail for both directions. Let a proposed new addition be the linear image of a polytope of parameters $z$, evaluated only on the stated prices. We need particular presentations for finitely many designated parameters, with all associated word points. Change one **invisible** payload single coordinate of the image to a linear functional of $z$ separating the distinct designated parameters. Such functionals exist by avoiding finitely many proper hyperplanes. Scale to give range of length less than one on the polytope. Then two designated sums can coincide only if the invisible word bits agree and the parameters are identical. The words must then agree as well. This change preserves every objective value and has zero inequality cost, including for the image of a product of additions. It is part of the allowed redesign.

Specify the desired columns first at these sums, then choose any one presentation per other sum and keep that same column throughout. The scalar entry only depends on the sum. All parameter presentations, even undesignated ones, give a valid sum entry. For a positive lift, use the usual equations $w\cdot y+f(w)^\top u=P+h_Q(w)$ with $u\ge0$ and a finite basis of the affine equations. The stated column assignments give feasible preimages and the common row factors give optimal multipliers. This interpretation permits arbitrary ties and unbounded fibers. Finiteness of the labels is used for the designated parameters, without discretizing any price.

## Proof of (8)

Let $L_a$ restrict a price to the indicated selectors and common payload. Use the product of the local additions with image $\sum_a L_a^\top z_a$, making the invisible change just described. Its support is the sum of the local supports. Assign each selector $i$ once and for all to one covering set $a(i)$. An arbitrary fixed order resolves ties, for example either owner can pay the core. At a full price use **all** local row vectors on their restrictions.

For a word with one selector $i$, use the same word restricted to $`V_{a(i)}`$ in that local table. In every other table use a fixed single selector of that group with empty payload. That word has zero original loss. Each table uses its own $z_a$ and thus pays its entire added deficit. Exactly one table pays the full word loss. At every other selector count use the empty-payload winning words in every local table and pay the global word loss by the following separate products, masked to this case. With payload bits $x$ and selector bits $y$ they sum to
```math
  \left(P-\sum_{a,j} X_{aj}\right)+P((u-1)^2-1)\space
       +\sum_{a,j}X_{aj}(1-x_ax_j)+\sum_{i,v}b_{iv}y_i x_v .          \qquad (10)
```
Here $a,j$ index payload edges and $u$ counts active selectors. Each term has nonnegative factors on the specified words. This is [the word decomposition (10)](../sign-cell-control/proof.md) at `bd1bd4a02e622d70f1cfa200eddbc886edd15cab`. It costs precisely the extra allowance in (8). The formulas hold even when either or both local translations lose. Use this deterministic rule on the designated sums before fixing the rest.

Take the joint tuple of local labels. For a tested pair $i,j$ use the designated local translation and offsets of the paying group. In the other groups use one fixed translation each and the **full** empty-payload column as offset. These parameters form a finite list. Take zero offsets on (10). The same three quarters of the subsets work as in the paying group, including when the other group's admissible three quarters for its own tests would be different. At a star the other groups' deficits cancel against those offsets. At a nonstar their clipped columns vanish. Thus the residual equals the paying group's at every tested pair. Dropping unassigned nonnegative contributions gives the last inequality in (8).

Each physical row's weak order on the tested maxima now restricts its own local weak order to the assigned selectors and adds zero entries elsewhere. Both operations are deterministic given the original order with zero reference. Therefore its conditional information cannot increase. In detail its law given $X$ is obtained from the local symbols alone and it is deterministic given $X,A$. The extra rows are zero there. Conditional subadditivity gives the bound on $H$ since the local label depends only on $X$ and the local symbols. This proves (8) without assuming conditional independence of the groups, even on their intersection.

## Proof of (9)

Fix the symbols of the selectors outside $V_a$. Fill them by their corresponding linear payment rules at the given weights. This is a linear map $F$ on prices, reading $\lambda$ from the penalty. Its image lies in the full domain. Embed each smaller word by setting the omitted selector bits to zero. Its evaluation is exactly its smaller evaluation. Take the new addition as the image under $F^\top$ of the global addition with the invisible coordinate change. Use the designated global translations from all labels on the remaining pairs and their prescribed offsets. At those sums every chosen column comes from exactly the designated global column. The equations for all other sums follow by pulling back any presentation. The addition has the required support and every selected deficit is unchanged, also at ties. Restrict the weak orders to the retained selectors.

Now average over the fixed outside tuple under its independent law. For the label the average conditional entropy is exactly $H$ for the original label, and it can decrease by discarding data. For any row the new order entropy given the weights, averaged over fillings, is bounded by its global entropy given the weights and outside tuple, hence by its entropy given the weights. These entropies are the corresponding mutual informations, by determinism. The expected total residual on the retained selectors is at most $td$. Thus some filling meets any specified nonnegative weighted sum bound. For the simultaneous bounds use the sum of the three quantities each divided by its stated expectation bound. Zero expectations mean zero almost surely and need no division. One filling achieves sum at most three. Each filling is feasible on every price of the smaller full family. This proves (9).

If a restriction is instead given with absent selectors at fixed half payments in the original ambient coordinates, the same pullback works with that fixed rule. Conversely a local table extends to these rows by using (10) and the one-selector losses at the half-paid selectors. Those losses use one weight per edge with coefficient one half times the crossing indicator, at a cost of at most the number of edges. Use the local empty-payload column for the remaining deficit. This adds $O(D)$, and does not change the tested readings at the retained selectors.

## The resulting comparison of infima

For nonnegative weights $\alpha,\beta,\gamma$ use
```math
 \Phi_V=\inf\{r+\alpha H+\beta I+\gamma t d\}
```
over all the allowed tables, additions, multipliers, finite labels, translations and offsets with zero reference. All four costs are taken together. The same weights are used on every subset. Then
```math
 \max_a\Phi_{V_a}\ \le\ \Phi_V\ \le\space
    \sum_a\Phi_{V_a}+2+\#\{\text{edges}\}+tN .                        \qquad (11)
```
Indeed use the weighted assertion in (9) and use (8) on arbitrarily close feasible choices. Infima need not be attained. At any fixed number of large groups the physical widths alone on either side have the same order, since each balanced local group already needs $\Omega(D\log D)$ by [the alternating order count](../common-certificates/control.md). The same order conclusion holds for (11), including weights depending on the global size. For $H=O(h)$ and $I=O(r)$ at counting order, the feasibility of $d=o(n/\log^7 n)$ thus transfers **both ways** between the two large restrictions and the simultaneous product by (8)–(9). Here one may always pad the physical budget to counting order if feasible. This regime would contradict (19). There is no additional diverging cost of gluing these restrictions.

A related consequence is that a subfamily at counting width **cannot** exhibit full projections on both large selector groups at every matrix unless the whole box also has counting width, provided the projections are obtained by fixed linear fillings of the omitted totals. One needs such a section for the pullback. Arbitrarily changing a hidden outside total nonlinearly with the observed subset would change the permitted column evaluation and is not justified by mere set projection. Half-filled outside selectors give the section on the logarithmic projections in [the previous example](../common-certificates/marginals.md). Their number of groups needed for a cover grows with $n$.
