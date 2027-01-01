# Two ranks paid inside one positive facet certificate

**Author candidate for [faces](../../../../../../OBLIGATIONS.md).** At each prescribed edge, a family of actual target facets forces large rank on the target-dependent hidden motion. At the **same** facets, a smaller rank survives even if only the four-corner mixed differences count. This uses the full simultaneous table specified below. Both assertions apply inside every supporting certificate, even after separating out terms that pay nothing on the target.

## Exact model

Let $`C=C_n`$ be the full binary moment hull in $`D=n(n+1)/2`$ dimensions, and $`R=C+Q`$ for any nonempty real polytope $Q$. Count $a$ inequalities in a negative lift of $Q$, and $b$ in a positive lift $Y$ with affine output $`Pz+p_0`$ equal in image to $R$. All equations are free. Fibers may be unbounded. Use one pair at all real prices, with both signs and every tie, no error or distributional guarantee. All statements hold afresh after any common addition or redesign. Only the positive budget is needed for the estimates, so they also apply under the same cap on $`a+b`$.

For each target vertex $x$ and negative vertex $q$ fix an arbitrary $`z(x,q)\in Y`$ over $`x+q`$. Even equal sums need not use the same preimage. Write $`s_i`$ for the original nonnegative affine slacks, $`M_i`$ for their linear parts. For a maximizing price $u$ use **any** nonnegative supporting multiplier $`\lambda`$ on these inequalities. Thus, modulo the equations,

```math
      \sum_i\lambda_i s_i(z(x,q))
       =h_C(u)-u(x)+h_Q(u)-u(q).                                  \qquad (3)
```

Here $`h_P`$ denotes support of a polytope under the indicated price, and $`P^u`$ its full maximizing face when $P$ names a polytope. Finite-dimensional linear programming duality supplies certificates because the optimum is attained and finite. Free equations and lineality cause no extra inequality cost. The exact nonnegative deficits in (3) give the product of the two maximizing sets as the whole contact, the [based identity from MICRO](../cv-micro/contact.md#what-survives-the-cost-model). No direct image upper estimate is being used to infer a lower bound.

For nonempty sublists $X$ of target vertices and $V$ of negative vertices let $`W(X,V)`$ span the four-corner differences

```math
      z(x,q)-z(x',q)-z(x,q')+z(x',q')
          \qquad (x,x'\in X,\ q,q'\in V).
```

Adjoin the vectors $`\sum_{x\in X} d_x z(x,q_0)`$ with $`\sum d_x=0`$ and $`\sum d_x x=0`$ at one fixed $`q_0\in V`$ to obtain $`G(X,V)`$. For the full lists call these $W,G$. Equivalently, if $L$ spans the differences $`z(x,q)-z(x',q)`$ on the indicated rectangle, then

```math
              G(X,V)=L\cap\ker P .
```

Indeed move every difference to $`q_0`$ modulo the mixed differences. The remaining combination has coefficient sum zero and its visible image gives the target dependency. This also proves independence of $`q_0`$ and monotonicity under enlarging either list. Both spaces discard any additive displacement depending only on $q$. Write $`r_U(J)`$ for the rank of the original rows $`(M_i|_U)_{i\in J}`$.

## A single face with two families of tests

Choose $`t,m,k=\Theta(n)`$ with $`m\ge3`$, $`3\mid k`$, $`k\ge3`$ and $`t+8m+k+4\le n`$. For instance take $`m=t=\lfloor n/16\rfloor`$ and $`k=3\lfloor n/12\rfloor`$ for all large $n$. Use the $`n-2`$ base bits at any prescribed edge $e$ from [the facet argument](facets.md#extension-at-the-prescribed-edge). Keep the $m$ payload bits $`x_i`$ of that argument, writing the target vertices as displayed words when referring to individual bits.

Add a bit $d$ and $k$ bits $`v_j`$. Use the same ordinary and auxiliary modes as in [the sparse layout](facets.md#where-the-extra-equalities-come-from), replacing only the mode equation by $`d+s+\sum_a y_a=1`$. Require also

```math
           (1-d)\sum_j v_j+d\sum_{i=3}^m x_i=0 .
```

This adds a nonnegative quadratic to the sum of squared residuals. The resulting face $F$ has two parts.

* With $`d=0`$ it is the earlier face, with $`v=0`$, all payload bits free, and one legal mode.
* With $`d=1`$ all previous mode coordinates vanish. Only $`x_1,x_2,v`$ are free. The display on these bits is a full binary moment hull of its own.

Let $X$ be the vertices of $F$ on the base. On the first part take the prefix slack $`H_\pi`$ from [equation (2)](facets.md#the-price-and-its-ties), with $`N=(m!)^t`$ possible arrays $`\pi`$. On the second part for each $`A\subseteq[k]`$ of size $`k/3`$ take

```math
         J_A=(T-1)(T-2),\qquad
         T=x_1+(1-x_2)+\sum_{j\in A}v_j .                           \qquad (4)
```

Both are nonnegative, and the coefficient of $`x_1 x_2`$ is $-2$ in both. They are the restrictions of a **single** affine slack on $F$. Use their common pair coefficient once. For the constant and the two shared singles use the first part's coefficients plus $d$ times their changes. Other monomials from each part vanish on the other by the fixed zero bits. In particular no cubic term is required.

The zero set of (4) is a facet on its part. Complement $`x_2`$ and use the resulting $`\lvert A\rvert+2\ge3`$ counted bits. If a quadratic vanishes on levels one and two for all choices of uncounted bits, its constant coefficient in the uncounted variables vanishes on those levels. Calling the overall constant $c$, the singleton evaluations give every counted single coefficient $-c$, and the doubletons give every counted pair coefficient $c$. Each coefficient of an uncounted single is affine in the counted bits and vanishes on both levels, hence is zero by the same two evaluations. Each uncounted pair coefficient is itself zero. This leaves precisely multiples of (4).

Any affine reading vanishing on the two tight sets restricts to a multiple of the respective slack on each part by this proof and [the six-order argument](facets.md#codimension-one-in-the-full-face). The two multiples agree. Indeed at fixed other bits the alternating difference on $`x_1,x_2`$ reads the one and same pair coefficient on each part. Both bits are freely variable there. Thus the joined zero set in $F$ has codimension one. The first part recovers $`\pi`$, and the second recovers $A$ by testing $`x_1=0,x_2=1`$ and singletons of $v$. In particular these are $`N\binom{k}{k/3}`$ distinct facets of $F$.

Join $F$ with the edge $e$ and extend its facets as proved [here](facets.md#extension-at-the-prescribed-edge). Every label $`(\pi,A)`$ can be tested on each of the following.

1. An actual facet of $`C_n`$ through $e$, also giving a facet of $R$.
2. A relative facet of the target joining face near its joining price, retaining $e$.
3. A relative facet of the positive joining face near that price, retaining the corresponding relative target facet.

In every case the target slack restricted to $X$ is a **positive** multiple of the single displayed slack. We allow all prices giving this restriction on $X$, with any behavior elsewhere. The arguments do not require identifying a preferred extension. Let $`X_2\subset X`$ denote just the second-part columns with $`x_1=0,x_2=1`$ and $`v=\mathbf1_B`$ for $`B\subseteq[k]`$. There (4) equals $`(\lvert A\cap B\rvert-1)(\lvert A\cap B\rvert-2)`$.

## The simultaneous assertion

Write $`V=\mathrm{vert}(Q)`$, $`G_*=G(X,V)`$, $`W_*=W(X_2,V)`$. These are subspaces of $G$ and $W$, respectively, with $`W_*\subseteq G_*`$. Suppose $`b\le n^p`$ for fixed $`p\gt2`$. After fixing the table there are exceptional sets of at most a $`2^{-\Omega_p(D\log D)}`$ fraction of the arrays $`\pi`$ and a $`2^{-\Omega_p(n)}`$ fraction of the sets $A$. For **every** remaining pair, every such price and every supporting certificate with positive index set $I$,

```math
       r_{G_*}(I)\ge K,\qquad r_{W_*}(I)\ge l,\qquad
       K=\Omega_p(D),\quad l=\Omega_p(n/\log n).                    \qquad (5)
```

Under $`b\le C_1D\log D`$ for a fixed $`C_1\gt0`$ we may take $`K=\Omega_{C_1}(D\log D)`$. There are no assumptions on the negative cost except where one uses a total budget. The exceptional labels may depend on the edge, table and bodies. They do not depend on how the certificates are chosen. One can use any common sublist $V$ in place of all vertices, restricting to the prices having a negative maximizer in that sublist.

There is also a nested assertion. A positive circuit on a subspace $U$ means a minimal nonempty dependence with positive coefficients among the restricted rows. Its rank is its size minus one. In **each** of the certificates in (5) there is a positive circuit on $`G_*`$ paying a nonzero target contribution. Every such circuit has rank at least $K$ and contains a positive circuit on $`W_*`$ of rank at least $l$ paying a disjoint entry. This excludes an explanation by extra active indices that can make no contribution to the specified slacks.

## Proof by two successive restrictions

For any subspace $U$ of hidden differences use the cone

```math
       \mathcal K_U=\{v\in\mathbb R^b_{\ge0}:\sum_i v_i M_i|_U=0\}.
```

Every nonzero member is a nonnegative sum of positive circuits on $U$, with supports inside its own. Indeed normalize by the sum of coordinates and use the vertices of the resulting compact section. At a vertex the only linear dependence on the support is the given one up to scale. Otherwise a nonzero supported kernel vector of coordinate sum zero would permit perturbing both ways. Conversely, a positive dependence with no proper positive subdependence has this uniqueness, by perturbing to the first vanished coordinate. Thus a support of rank $j$ of a circuit has exactly $`j+1`$ indices and determines one normalized vector. Write

```math
                B(b,r)=\sum_{j=0}^r\binom bj .
```

These are elementary instances of the [projection cone, Conforti, Cornuéjols and Zambelli, Theorem 2.1 and Section 4](https://personal.lse.ac.uk/Zambelli/papers/surveyextended%20formulations-Feb2010.pdf#page=3). The use of the mixed subspace is due to [the earlier joint-feature comparison](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/joint-feature/span.md#exact-comparison). Here we successively restrict the **same** active row sets.

### First restriction, giving a facet

By (3) the supporting multiplier belongs to $`\mathcal K_{G_*}`$. For any member $v$ of this cone write $`f_v(x,q)=\sum_i v_i s_i(z(x,q))`$. This is nonnegative and has zero mixed differences on $`X\times V`$. Thus it is a sum

```math
              f_v(x,q)=g_v(x)+h_v(q),\qquad
              g_v\ge0,\quad h_v\ge0,\quad \min_X g_v=0.
```

To see this, subtract the least entry of each slice at fixed $q$. The resulting functions of $x$ agree because the original slices differ by constants. Since $v$ kills the reference-slice dependencies, $`g_v`$ is an affine reading of $x$ on $F$. Indeed assign the values on an affine basis. Every remaining equality with that affine extension is an affine dependency.

Fix a tested price and any winning negative $`q_*\in V`$. Every row in $I$ vanishes at $`(x,q_*)`$ for all tight $`x\in X`$ by nonnegativity in (3). Therefore every positive circuit on $`G_*`$ supported in $I$ has $`h_v(q_*)=0`$ and $`g_v`$ zero on the displayed facet. It either has $`g_v=0`$ or gives a positive multiple of the displayed slack on **all** of $F$, by codimension one. Call the latter circuit paying. At least one is paying in every decomposition, by the strict deficit at a losing word. The same conclusion holds for every possible $`q_*`$ and does not require assigning one maximizing vertex permanently to the price.

A paying circuit fixes the target facet on $F$ from the table alone, hence fixes **both** indices $`(\pi,A)`$. In particular the number of arrays $`\pi`$ allowing even one $A$ and one certificate containing a paying circuit of rank less than $K$ is at most

```math
                              B(b,K).                              \qquad (6)
```

This also gives a general facet count. On any fixed target face with its full vertex list, at most $`B(b,K)`$ of its relative facets can ever be exposed there with active rank below $K$ on the corresponding $G$. Count the facets by the labels on the target, independently of the winning summand.

### Second restriction, retaining only mixed differences

Each paying circuit above belongs also to $`\mathcal K_{W_*}`$. Decompose it again, now on $`W_*`$. For every resulting circuit $v'$ the same nonnegative splitting on $`X_2\times V`$ gives a function $`g_{v'}(B)`$ with minimum zero, with no affine requirement. Because every row of its support lies in $I$, $`g_{v'}`$ vanishes on all one-hit and two-hit sets $B$ for the tested $A$, and the other term satisfies $`h_{v'}(q_*)=0`$. Each paying parent circuit has strictly positive target part at **every disjoint** $B$ by (4).

For each positive circuit $v'$ on $`W_*`$ use the rectangle of columns with $`g_{v'}(B)\gt0`$ and rows $A$ for which $`g_{v'}`$ vanishes on all one-hit and two-hit sets. This rectangle avoids singleton intersections. It depends only on the circuit and the common table, even if the ambient price, winning translate and parent circuit all vary. By [Kaibel and Weltge, corrected v6, valid-set estimate in the proof of Theorem 1, pp. 2–3](https://arxiv.org/pdf/1307.3543v6#page=2), such a rectangle covers at most $`2^k`$ disjoint pairs. Its disjoint entries form a valid set since the two crossed entries of any two members are still in the rectangle.

The union of rectangles from circuits of rank less than $l$ thus covers at most $`2^k B(b,l)`$ disjoint pairs. Each row of size $`k/3`$ has $`2^{2k/3}`$ disjoint columns. Except for at most

```math
                       2^{1+k/3} B(b,l)                             \qquad (7)
```

sets $A$, **more than half** its disjoint entries remain uncovered. For each such $A$, at every uncovered disjoint entry every paying parent has to use a positive circuit on $`W_*`$ of rank at least $l$ in **every** second decomposition. Indeed some term contributes positively there, and its rectangle contains the entry. This proves the nested assertion simultaneously over all arrays and all certificate choices for those $A$.

### Substitution and sampling convention

All logs are binary. The family contains $`N=2^{\Omega(D\log D)}`$ arrays. If $`b\le n^p`$ take $`K=\lfloor\alpha D\rfloor`$ for sufficiently small fixed $`\alpha`$ depending on the budget and the fixed layout proportions. Then $`B(b,K)\le(b+1)^K\le\sqrt N`$ for all large $n$. At $`b\le C_1D\log D`$ take $`K=\lfloor\alpha D\log D\rfloor`$ instead. Use the budget rounded up as $m'$ in $`B(m',K)\le(\mathrm e m'/K)^K`$ with $`1\le K\le m'`$. A sufficiently small positive $`\alpha`$ again gives $`\sqrt N`$ as an upper bound.

The denominator in (7) for the fraction of exceptional labels is $`\binom{k}{k/3}\ge 2^{k(\log 3-2/3)}/(k+1)`$ by taking the largest term of the binomial distribution with parameter one third. Hence the fraction is at most $`2(k+1)(2/3)^k B(b,l)`$. Taking $`l=\lfloor\beta k/\log n\rfloor`$ for sufficiently small fixed positive $`\beta`$ gives the stated exponential saving. The fractions concern the uniform counting measures on labels. They impose no randomness or error on the lifts. This proves (5).

## Consequences and limits

* For a bound $r$ on active $`G`$-rank at every one of the incident target facets, (6) gives $`N\le B(b,r+1)`$. Thus a uniform $`r=o(D)`$ excludes every polynomial and a uniform $`r=O(1)`$ forces $`b\ge 2^{\Omega(D\log D)}`$. This applies already when one may freely pick an exposing extension and **one** certificate per label giving that low rank. It is an extra rank assumption. The unrestricted model imposes no such cap.
* Write $`A(q)`$ for the span of the target dependency images at any one reference vertex on the full lists. Then $`G=W+A(q)`$ for **every** $q$. In particular $`r_W(I)+r_{A(q)}(I)\ge K`$ for the same certificate and all $q$ in (5). A small mixed rank would force large rank simultaneously on every reference slice. The [binary control](control.md) shows that retaining the reference-slice term can matter at full counting scale on another target.
* The counting argument for $G$ uses genuine facet uniqueness. On $W$ alone the target part of a generator can be an arbitrary nonnegative function of the target vertices. The second count uses only disjoint entries and gives a smaller bound. The [earlier sparse combination test](../../../../../simultaneous-failure/runs/failure-dec31/reports/2026-12-31-073034-variation.md) already treats active variation of two-level slacks and proves stronger statements on signed groups and matrix errors in its regime. Here the contribution is a nested pair of supports at one and the same incident facet, with an independent factorial choice of its tight prefixes. No new unrestricted order bound follows from (5).

These are author deductions. The corrected [extension preprint](https://arxiv.org/abs/1307.3543) is used for its rectangle estimate. Geometric hypotheses, verification coverage and priority are separate.
