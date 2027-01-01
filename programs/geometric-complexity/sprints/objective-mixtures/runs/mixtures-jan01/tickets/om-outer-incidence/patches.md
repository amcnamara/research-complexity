# All the ridge sections can coexist at linear cost

**OUTER · [faces](../../../../../../OBLIGATIONS.md) · author adverse.** The [simultaneous sections](sections.md) hold with $`O(d)`$ inequalities per body, including the genuine open winners needed to span **every** pure facet and **every** two-step ridge, if we keep only winners on a restricted open set. This is one projection over all anchors and second masks. There are also two stronger versions.

* At cost $`d\,2^{O(s^2)}`$ one pair works at every price of rank at most $s$ and along all such flags. At each exposed face, two nonparallel facets of that face lie entirely in the inner body and are exposed inside open sets of actual price contacts.
* At cost $`O(d)`$ one can prescribe a single [private prefix](ridges.md#1-a-tight-spanning-family) of length up to $r$. At its last face all $`\binom{3r-l}r`$ children avoiding its $l$ designated private labels can give **pairwise disjoint facets**, with open winners spanning each of them. The sections and all word translations hold. Even so, every strict blend between two children can fail support agreement there.

In the first version use $`k=3r\ge2^s+2`$, $`d=\binom k2`$. In particular $`s=2`$ suffices for the opening statement. As always, all direct words and losing columns are charged on the specified domain. The slope signs, shifts and indicator implications are those of [incidence](incidence.md#1-which-supports-are-charged).

## 1. Two nearby directions

Take any full-dimensional polytope $P$ with $`Q\subseteq P`$ and gap $`g=h_P-h_Q`$ whose zero set lies in $W$, the cone of mixtures. For this section suppose every contact $u$ under consideration has some pair $e$ with zero disagreement

```math
                d_e(u)=p_i(u)+p_j(u)-2u_{ij}=0\quad(e=\{i,j\}),
```

and **every** zero of $g$ has this property. The notation $`d_e`$ denotes a linear form or its coefficient vector. Work with the same [singleton readings](incidence.md#1-which-supports-are-charged). For any interior $v$ of $W$ set

```math
 t_v(w)=\min_e t_{v,e}(w),\qquad t_{v,e}=d_e/d_e(v).
```

Write $`X_v`$ for the image of $`X=P`$ or $Q$ consisting of

```math
                x-(v^\top x+C_X)q,\qquad
        x\in X,\quad q\in\mathrm{conv}\{t_{v,e}\} .
```

Use constants making every coefficient $`v^\top x+C_X`$ strictly positive. The lift uses the old lift plus $d$ weights summing to that coefficient. Its support is $`h_X(w-t_v(w)v)-C_X t_v(w)`$.

At any old contact $u$ write $`L_u`$ for the direction space of $`P^u`$. Each tied $`d_e`$ belongs to $`L_u`$. Indeed $`d_e`$ is nonnegative on all of $W$, so $`Q-\delta d_e\subseteq P`$ for some $`\delta\gt0`$ by checking the contact and noncontact facets of $P$. A point of $`Q^u`$ and its translate are in $`P^u`$ for a tied pair. This applies also at zero.

At $u$ the face $`P_v^u`$ consists of the displayed images of $`P^u`$ with $q$ using only the tied pairs. This follows from the strict coefficients. Its direction space is **exactly**

```math
                         L_u\cap v^\perp .                             \qquad (1)
```

Indeed all changes are in $`L_u`$ and every point has pairing $`-C_P`$ with $v$. Fixing one tied $q$ retains all changes in this intersection since $`x\mapsto x-(v^\top x+C_P)q`$ has identity linear part there. Moreover the **same entire face** is exposed at $`u+a v`$ for every $`a\gt0`$, by $`t_v(u+a v)=a`$ and the same ties.

## 2. Open sets and full affine span

Use the uniform mixture $`\mu`$. Set $`C_P-C_Q=\eta`$ with $`\eta\gt0`$ small enough as in [the open contact proof](tangents.md#5-open-sets-approaching-all-the-contacts). First take $`\mathrm{conv}(P_\mu\cup Q_\mu)`$ over $`Q_\mu`$. Its gap is

```math
          \max(0,g(w-t_\mu(w)\mu)-\eta t_\mu(w)).                       \qquad (2)
```

At contacts of (2) the argument in that proof puts $w$ in $W$, using the polyhedral distance estimate for the zero set of $g$. All old contacts remain. At an old contact the direction space of the new outer face lies in $`L_u`$. Indeed both branches use points of $`P^u`$ and add only multiples of tied forms in $`L_u`$, including when the two constants differ.

For any $v$ sufficiently close to $`\mu`$ and interior in $W$, there is strict dominance of the $`Q_\mu`$ branch at **every** $`u+a v`$ for old contacts $u$ and $`a\gt0`$ sufficiently small for each $u$. To see this, let $`c_v`$ be the minimum of $`t_{\mu,e}(v)`$ over pairs tied at $u$. For small $a$, the minimum at $`u+a v`$ equals $`a c_v`$. Uniformly over which pairs tie, $`c_v`$ is close to one. The finite piecewise linear $g$ is Lipschitz, say with constant $K$. Thus

```math
        g(u+a(v-c_v\mu))\le K a\|v-c_v\mu\|\lt \eta a c_v
```

for all these choices, after shrinking the neighborhood of $`\mu`$.

Suppose first that all $`L_u`$ have dimension at least two. Choose a single $`\nu`$ in this neighborhood so $`\mu,\nu`$ restrict to independent functionals on every $`L_u`$. There are only finitely many face spaces and $`\mu`$ is nonzero on each by the tied form. Add **both** $`P_\mu`$ and $`P_\nu`$ as common summands to the new pair. These additions do not change (2). At $u$ the new outer face now has direction space exactly $`L_u`$ by (1). At either $`u+a\mu`$ or $`u+a\nu`$ for sufficiently small $a$ it has a subface of codimension one within that face. Indeed the corresponding common summand retains its entire exposed face by section 1. The extra exposing functional is nonconstant, so this gives the exact dimension.

At each of these interior prices support agrees throughout a neighborhood. Every exposed vertex there wins strictly arbitrarily nearby in that neighborhood and belongs to the new inner body. The two subfaces are nonparallel by the choice of $`\nu`$. Thus these **actual open winners span the face at $u$**. Full dimension follows since contacts lie in the pointed cone $W$. One common dilation gives the word translations by the finite facet test. The total lift cost is $`O(\mathrm{xc}(P)+\mathrm{xc}(Q)+d)`$ by the displayed weight lifts and one homogenized two-branch hull.

## 3. Every short flag in one projection

Use the [exact pair](tangents.md#1-the-fixed-list-of-label-tests) for $`S_s`$ of cost $`d\,2^{O(s^2)}`$ before opening the contacts. At every old price the labels have at most $`2^s`$ distinct binary codes on an independent list of masks. Two labels of the same code give zero disagreement. With $`k\ge2^s+2`$ there are at least two distinct tied pairs. Their forms are independent since one pair can agree while the other disagrees at an actual mask, and conversely. This supplies the dimension hypothesis.

Apply sections 1 and 2. A flag of combined rank at most $s$ is represented by a sum with successively small positive coefficients in $`S_s`$. For $`s\ge2`$ all the pure facets and second-mask ridges have their exact codimensions by [the same tight words](ridges.md#1-a-tight-spanning-family). For that proof it suffices to have a contact point and the translations, without an unrestricted solution. The open winners just obtained span each of them. In particular the inner body intersects each ridge there in a facet of the corresponding inner anchor face. Therefore **all** [joint sections and zero traces](sections.md#3-joint-sections-with-no-lift-choices-fixed) hold on the same pair. We can also add [the common ridge summand](incidence.md#2-forcing-many-marked-ridges-with-one-zonotope) last. On the pure and two-step faces, the open subfaces above still supply their old directions by inclusion of summands, while the initial codimension bounds cannot decrease along those exposures.

The indicator test on **all vertices won anywhere on the open contact neighborhoods** passes at cost at most the lift size of the inner body plus four times the chosen outer lift size plus one. This follows by the [single-shift inequality](incidence.md#1-which-supports-are-charged). The joint claim uses every word and every vertex of the dilated inner body by supporting duality, including at boundary contact prices. The uniform law avoiding two fixed labels still has positive gap for $`s\lt k-2`$, as in [tangents, section 5](tangents.md#5-open-sets-approaching-all-the-contacts). The control therefore falls short of the full indicator problem.

## 4. A long prescribed prefix

Fix masks $`A_1,\ldots,A_l`$ with $`1\le l\le r`$, and distinct private labels $`u_i`$. Write $`U=\{u_1,\ldots,u_l\}`$. For each choose $`h_i\notin A_i`$. Set

```math
 f_i(w)=p_{u_i}(w)-\frac{k-1}{r-1}w_{u_i h_i},\qquad
     \pi w=w-\sum_i f_i(w)w_{A_i},\qquad H=\bigcap_i\ker f_i .
```

Then $`f_i(w_{A_j})=\mathbf1_{i=j}`$, $`\pi`$ is a projection onto $H$, and $H$ contains $`\mu`$ and all $`w_C`$ for child masks $`C\cap U=\varnothing`$. Use the [pure-contact zonotopes](translations.md#1-the-two-bodies) as the starting pair. Their outer face direction spaces at zero and at $`w_C`$ are the whole space and $`w_C^\perp`$, respectively, by full dimension and [the pure span](anchor.md#1-there-is-always-a-facet). For this application choose $`\nu`$ near $`\mu`$ **in $H$**, requiring independence of $`\mu,\nu`$ modulo each line $`\mathbb R w_C`$ and modulo zero. This avoids only finitely many proper subspaces of $H$.

On the opened pair with both common summands of section 2, apply $`\pi^\top`$ to both bodies, then add $`\sum_i[0,-f_i]`$ to the outer only. The gap is (2) at $`\pi w`$ plus $`\sum_i(-f_i(w))_+`$. Hence every contact is in $W$, by adding back the nonnegative combination of the prefix prices. This again gives a common dilation. The cost is $`O(d)`$.

At a strictly positive sum of the prefix prices, with optionally a positive multiple of **one** $`w_C`$ added, the extra segments have their zero endpoint. The projected normal is respectively zero or that multiple of $`w_C`$. At each of these prices the two interior perturbations still work, since $`\pi`$ fixes $`\mu,\nu`$. To check dimension after projection write $`L`$ for the old direction space, respectively the whole space or $`w_C^\perp`$. The added common faces give directions

```math
             \pi^\top(L\cap v^\perp)=(\pi^\top L)\cap v^\perp
                       \qquad (v=\mu,\nu) .
```

This identity follows from $`\pi v=v`$. The two hyperplanes in $`\pi^\top L`$ are distinct by the choice in $H$. The direction space is therefore $`\pi^\top L`$ and the two exposed subfaces span it as before. The kernel of $`\pi^\top`$ has dimension $l$ and is contained in each such $L$. The last prefix face and the child faces have codimensions $l$ and $`l+1`$, including along successive restrictions. Their open winners span them.

To separate the children, add to both bodies the image under $`\pi^\top`$ of the sum of the segments for $`w_e-m(w)/2`$ over all pairs. On a child all signs are strict and any two children differ on at least one. Their faces are disjoint since each decomposition of a common point would have to use the two different endpoints there. On the last prefix face the extra summand may have ties, but the two open subfaces retain their old directions and the bound on dimension is unchanged.

At a strict blend of two children the projected price is a strict blend of their pure rays, where $g$ is positive and $`t_\mu=0`$ because all private labels are absent if $`l\ge2`$, or simply because at most four membership codes occur. Thus (2) is positive. This is the first missing set of contacts for this example. There is no implied ability to vary the prefix at this cost. The [pinned scope](incidence.md#scope-and-comparison) is unchanged. These are hand arguments with no external comparison premise, independent verdict or priority claim.
