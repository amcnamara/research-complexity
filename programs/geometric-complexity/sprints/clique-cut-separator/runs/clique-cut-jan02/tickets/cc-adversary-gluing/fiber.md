# A forced affine cube over every source word

ADVERSARY · [transfer](../../../../../../OBLIGATIONS.md) · author candidate. One low-cost lift must contain a **product of the entire source cube and a truncated cube of disjoint changes**, after a single selection of the section. Each change preserves every decoded entry. Both ends of a long extrapolation toward each forbidden corner are forced. The missing condition is a comparison of the physical slacks at the two ends.

Unlike the conditional tests in [the simultaneous comparison](shared.md) at `01af462d706a2cd1c5bfd2878d1ef47f34e1580b`, these copies require **no source price assumption**. Unlike [the original forced copies](../cc-adversary-canonical/fields.md) at `040aa28b0dd568ca367edad2baab4edc6623bdeb`, the tested section retains the **whole source price**, the directions are the same for all source words, and all nonempty sums of them are available at once.

## Statement

Use [the registered source](../../../../MODEL.md#the-registered-test) with $N$ raw bits, arbitrary signed fields, genuine list $X$, forbidden list $Y$ and distance $H$. Let $b\ge2$ and take
```math
             q\ge200(N+b+1),\qquad 1\le s\le2^{q/400}.
```
At mask size $`S=O(r^2\log r+bq^2)`$ there is a fixed family of positive canonical grids of words, indexed by tuples $\beta$ of $b$ subsets of $[q]$ of size $`\lfloor q/3\rfloor`$ each. For each tuple there is a literal embedding $`J_\beta`$ of the entire source cube. It preserves genuine words, forbidden words and the free gap exactly on binary inputs. On one physical section **all quadratic coefficients are fixed**. Write
```math
                c=16(4+7\nu(r)+\nu(r^2))
```
where $\nu$ counts binary ones. Each source bit occurs $c$ times, also counting complements.

There are auxiliary genuine comparison rows specified below, including one-bit neighbors of **every** $`J_\beta(u)`$ for every source word $u$. On each such neighbor all designated losses are strictly positive. Let a real lift projecting into the large bit cube contain these auxiliary rows, with at most $s$ inequalities, arbitrary equations, affine projection and possibly unbounded fibers. Fix any one preimage per required row. For all but a $`b\,2^{-q/20}`$ fraction of the tuples $\beta$, there are $b$ vectors $`v_j`$ in the large raw space, with nonzero mutually disjoint field supports and zero decoded arrays, such that its projection contains
```math
       J_\beta(u)+\sum_{j=1}^b t_j v_j,\qquad
       u\in[0,1]^N,\quad t\in[0,1]^b,\quad \sum_j t_j\ge1.             \qquad (14)
```
Each group has a marked digit zero throughout the embedding, changed to one by its direction. The directions do not use source digits. Their choice may depend on the lift. For binary $u$ and each nonempty subset of changes the preimage in (14) is explicitly a signed affine combination of the fixed auxiliary preimages. The construction also applies to an arbitrary list of nonnegative observations as coordinates on the rows, imposing nonnegativity of their sums and the cube bounds, with all these inequalities counted. The equations describing the affine hull of the row data may be included.

The following two facts locate the remaining difficulty.

* **Exact gluing.** Fix a good tuple and any $u$. Write $`z=J_\beta(u)`$, $`F=z+\sum_j v_j`$ and $`M=z+\sum_j v_j/b`$. Fix **any** feasible preimage $\widehat F$, for example the explicit one in (14). The word $z$ is admitted if and only if some preimage $\widehat M$ satisfies, on the vector of all physical slacks $p$,
```math
                         b\,p(\widehat M)\ge p(\widehat F).            \qquad (15)
```
* **Price of the comparison.** Take the rows $`J_\beta(X)`$ and all auxiliary rows against the columns $`J_\gamma(Y)`$, for **all** tuples $\beta,\gamma$ with all crossings. With physical distance $\widehat H$ and large bit length $N_S$, for every $`0\lt a\le1`$,
```math
 \begin{aligned}
       \rho&=\mathrm{rank}_+(H-(a/c)\mathbf1),\\[0pt]
       \rho&\le\mathrm{rank}_+(\widehat H-a\mathbf1)
                          \le\rho+4N_S+1 .                            \qquad (16)
 \end{aligned}
```
At optimized shift the price differs from the source by at most $4N_S+2$. Take $b,q$ polynomial in the source size for a polynomial overhead. The exponential bound on lift size then includes every polynomial budget for large sizes. Equation (16) is an image comparison. The forced inclusion and slack test apply even to lifts required to serve the **entire** larger signed grid.

## Which points must be glued

For (15) affine extrapolation gives the preimage
```math
                 \frac{b\widehat M-\widehat F}{b-1}.
```
All equations persist and the inequalities are exactly (15). Conversely average any preimage of $z$ with $\widehat F$ in proportions $b-1$ to one. Thus testing (15) needs no guessing of a special far preimage. The same argument works in a lift restricted to the affine hull of common genuine row observations, in which case the near preimage can itself be sought by signed coefficients.

Let $`\widehat M_*`$ be the average of the $b$ explicit singleton copies. Satisfying (15) at this particular preimage would suffice, combining the disjoint copies with the signed genuine expansion of $\widehat F$. The raw bits cancel **exactly**. Yet a cheap universal reading can spoil this particular choice. The reading **sum of marked bits minus one** on auxiliary rows is zero at each singleton and $b-1$ at the far point. Extend this reading by its positive part on the rest of the genuine grid, including the base embedding. This is one nonnegative observation. At the indicated preimages it violates (15). It does not control a different preimage of $M$.

More generally every genuine separating lift has a positive common minimum distance $e$ on the forbidden columns, by compactness of the projected polytope. Express each valid affine distance minus $e$ by Farkas as a nonnegative combination with weights $`w_y`$ of all slacks including one constant. For the column $`J_\beta(y)`$ and any preimages in (15) above binary $u$, one obtains
```math
       w_y^\top\big(b\,p(\widehat M)-p(\widehat F)\big)
                       =(b-1)(cH(u,y)-e).                             \qquad (17)
```
Indeed the distances add the same raw displacement divided by $b$ and at full scale, on bits outside the source. It cancels. At $u=y$ (17) is strictly negative at **every** positive decrease. Each of the two slices already contains all binary source inputs. On genuine $u$ one can meet (15) using the base preimage. A proof of (15) at any forbidden $u$ against every small lift would give a full lower bound. The identities alone do not prove it.

## The common section

Use the star construction of [the fixed quadratic table](../cc-adversary-canonical/carrier.md) at `71c0c84046bcb3d3c9fac66ca824af5485d147f9` with its inner power of two $R$ and its positive canonical array $`B_u`$. Its section polynomial in (18) is
```math
 P_u=P_{B_u}+R(R-1)\sum_{e=\{i,k\}\in\mathcal E}
      \big(B_{u,e}(w_e-x_ix_k)+2^{W_R+1}
                     (x_i x_k+3w_e-2x_i w_e-2x_k w_e)\big).
```
Here $`W_j`$ denotes the registered unsigned width at size $j$. The changing coefficients are slopes only. At consistency the old comparisons are present with a common positive multiplier. The cited proof gives a nonnegative sum of hit readings for genuine source words, and its inverse uses the nonnegativity of the unrestricted hit count even before setting the pair variables consistently.

Take $`p_0=q+\binom q2`$ and now let $S-1$ be the smallest power of two at least $`16(R+bp_0+1)`$. Add $b$ fresh blocks of $`p_0`$ axes to the star layout. Reserve $S+2$ neutral fillers, a separate common filler for the source star, and further distinct fillers $`a,a_1,\ldots,a_b`$ for the added groups. The at most $`2(4R+2+bp_0)`$ endpoints, two markers and these fillers fit within $3S$. All spare labels are fillers. Use all tight-mask completions of [the kernel proof](../../reports/2027-01-02-matching.md#the-tight-cuts-and-the-kernel) at `04b9610cfb05ceb03bec7b2130abf69ba5695325`, with sum $Z$. Use formula (20) of the star proof at this new $S$, writing $`A_u`$ for its perturbation of the center. The two star shifts $`(S-1)R^2`$ and $`(S-1)R`$ are still powers of two. The reference masks and each individual tight correction use neutral fillers, avoiding all new group edges. Thus $`A_u`$ reads $P_u$, with the same source literal multiplicities as before.

Write $`C=\binom S2`$, $`K=2^{\lfloor W_S/4\rfloor}`$ and
```math
                   d_j=2^{2W_R+S^2+j}.
```
Use [the group formula](../cc-adversary-canonical/fields.md#physical-positions) with $S$ replacing its mask size. The group consists of $`f_j=\{a,a_j\}`$ and the edges from $a$ to endpoint one of its axes. Its linear map $`R_j(D)`$ for $`D=d+\sum l_i t_i`$ is
```math
               Cd E_{f_j}+(S-1)\sum_i l_i(E_{f_j}-E_{e_i}),
```
with $`e_i`$ these endpoint edges. It gives reading $D$. Use the block polynomial $Q$ equal to the sum of the pair penalties in the cited proof, its integral mask realization $`F_j`$ with neutral fillers, and $`H_{\beta_j}`$ equal to Hamming distance from the selected data bits and their pair products. Set
```math
 J_\beta(u)=2^{\lfloor W_S/2\rfloor}Z+A_u+
          K\sum_j (F_j+R_j(H_{\beta_j})).                              \qquad (18)
```
The same notation denotes the physical canonical bits on binary inputs and their literal extension to the cube. No addition changes a source literal. The block stars touch neither the variable source star nor its fixed corrections. The marked position $`2W_R+S^2+j`$ on $`f_j`$ lies strictly below the first $K$ digit for large sizes.

The reading of (18) is $`P_u+K\sum_j(Q+H_{\beta_j})`$. These extra terms are nonnegative and vanish together at the selected consistent assignments. For the inverse on genuine arrays fix those added choices. The resulting hit counts have nonnegative integer constant contributions from the fixed selected labels and are nonnegative for every assignment of the still independent axes. This is precisely the hypothesis in the [reverse pair argument](../cc-adversary-canonical/carrier.md#genuineness-in-both-directions). The forward direction uses the mask representations of the added terms. Thus zero and every signed name of a genuine mixture are required, negative entries and all violated cuts remain detectable, and free words retain their status. At the selected choices the entire original loss table is preserved with one positive scaling. The mass is fixed since the constant of each $H_{\beta_j}$ depends only on the prescribed subset size. Ties, the shared winner and all strict losers persist.

## Forcing all nonempty sums

For any binary source $u$ and any nonempty $`I\subseteq[b]`$ form
```math
                   T_I=J_\beta(u)+\sum_{j\in I}d_j E_{f_j}.
```
This just flips the corresponding marked digits. For $j\in I$ allow $`X_{j,I}(D)`$ formed by replacing only $`H_{\beta_j}`$ in $T_I$ by $D$. Use all $T_I$ and allow zero, the functions $`G_A`$ of the earlier group proof, and all the corrections below in these replacements. The functions are
```math
       G_A=1-\sum_{i\in A}u_i+\sum_{i\lt k,\ i,k\in A}v_{ik}
```
in local data and pair variables. At the designated consistent assignment this is $`g(|A\cap\beta_j|)`$, where $`g(i)=(i-1)(i-2)/2`$. The earlier mask expansion realizes each $Q+G_A$. All corrections will be nonnegative sums of vanishing literals.

These auxiliary words are genuine even when $u$ is forbidden. The sum of absolute coefficients of $P_u$ is at most $`2^{W_R}`$ times a polynomial in $S$. Thus a single $`d_j/C`$ strictly exceeds that sum. To represent $`P_u+d_j/C`$, use the ordinary literal monomials of degree at most two for positive terms and their complements for negative terms, paying their absolute coefficients from the constant. For a product use $`1-st=(1-s)+s(1-t)`$ on distinct axes. All these are hit readings with neutral filler completions.

For completeness, $`W_S=\Theta(S^7)`$ with the same leading constant as at $R$ and $S\ge16R$. The source perturbations, $`d_j`$, all marked sums and source representations are smaller than $K$. Including the blocks and corrections below, total coefficients and perturbations are bounded by $`K\,2^{O(S)}`$. Thus every entry stays strictly positive and fits. Every cut off the designated section stays strictly positive by the center. When the specified reading has a positive mask representation, subtract it. The remainder after removing the center lies in the tight kernel. The independent integral minor bound of the kernel proof costs at most an extra factor $`\binom{3S}2!`$, still below the center. This proves the required physical claims. Constants, shifts and each specified comparison can be generated from the indicated masks and binomial counts with polynomial bit work given its coefficients. No polynomial enumeration of all comparisons or extraction of the lift-dependent directions is claimed.

Fix $j$ and the other subsets. For each inequality, every one of the $2^N$ binary source inputs and each of the $`2^{b-1}`$ choices of $I$ containing $j$, read the nonnegative slack on $`X_{j,I}(G_A)`$. These rows do **not** depend on $`\beta_j`$. This gives
```math
                   l=s\,2^{N+b-1}\le2^{q/100}
```
functions of $A$, padding with zero readings if needed. By [the ordered-bin proof](../cc-adversary-canonical/core.md#ordering-by-the-actual-product) at `edf6e69deee3b55a9dbfcca089e247574a18b299` and [the subset-size count](../cc-adversary-canonical/fields.md), the exceptional fraction is at most
```math
                 12l(q+1)2^{3q/2}/3^q\le2^{-q/20}.
```
Outside it some $A$ disjoint from $`\beta_j`$ has, for each function $i$, a one-hit $`A_i`$ with value at least that of $A$. In brief each function orders the rows. The invalid disjoint pairs per order number at most $`12\cdot2^{3q/2}`$ by splitting the order into square-root-length bins and using the rectangle bound on completed bins. Each subset of the chosen size has the same number of disjoint partners. Averaging over other blocks and taking the union over $j$ gives the claimed tuple bound.

Keep the **same entire list** of $l$ one-hit choices in every source and subset context for this group. Put
```math
       D_j=(l+1)H_{\beta_j}-1-\sum_i G_{A_i}+G_A .
```
It vanishes at the selected block assignment. Each coefficient in literals vanishing there is at least $`(l+1)-l-1=0`$ and at most $2(l+1)$. This also specifies a finite menu before the lift by allowing all indicated one-hit choices and the disjoint choice, with repetitions. Write hats for the preimages. For each nonempty $I$ and source input take
```math
 \begin{aligned}
 L_{j,I}&=\sum_i\widehat X_{j,I}(G_{A_i})-\widehat X_{j,I}(G_A)
                  +\widehat X_{j,I}(D_j)+\widehat X_{j,I}(0),\\[0pt]
 \widehat W_I&=\widehat T_I+
       \sum_{j\in I}\frac{d_j}{CK}\left(L_{j,I}-(l+1)\widehat T_I\right).
 \end{aligned}                                                        \qquad (19)
```
The coefficients sum to one. For each physical inequality the indicated tie for precisely that inequality and context covers its subtraction in the bracket. All others add nonnegative slacks. The remaining coefficient on the base preimage is positive because $`(l+1)\sum_j d_j\lt CK`$. Thus (19) is feasible.

In decoded arrays the parenthesis in (19) is exactly $`-CK E_{f_j}`$ by the correction formula. In raw bits the same parenthesis is a signed sum of differences from $T_I$, each supported within group $j$. **On that group the bit patterns of all those words are independent of $u$ and of the other members of $I$.** Adding back the marked digit gives a vector $`v_j`$ independent of the context. It has zero decoding and marked digit one. Its distance in maximum norm to the unit marker is at most $`(l+3)d_j/(CK)`$. This proves the claim on binary vertices. The polytope $`0\le t\le1,\sum t_j\ge1`$ has precisely the nonzero binary vertices. Two fractional coordinates would permit a transfer and one alone cannot make the sum tight. Take convex combinations separately in the two factors to prove (14).

## Price and checks

For (16) fix one tuple on both sides for the lower bound. On all base rows and columns the source literals contribute $cH$ exactly. Every other varying bit is paid by the ordinary two mismatch products. The same source factors serve every tuple. On the auxiliary rows the sum of marked digits is at least one, all zero on the columns. Pay this sum minus $a$ by one product and the other mismatches by their ordinary products. Extend row factors of each part by zero on the other part. The width in (16) follows. A forbidden source and its genuine marked neighbor give distance one. To transfer an optimized source decrease larger than $1/c$, take the smaller value $1/c$ and pay one additional constant.

[Fiber.lean](Fiber.lean) checks simultaneous slack coverage, positive base weighting, decoded cancellation, the two directions of the slack extrapolation calculation and the exact deficit and sign test. Strict checks use only `propext`, `Classical.choice` and `Quot.sound`. [fiber.py](fiber.py) checks 96 source and subset contexts, 56 nonempty sums on actual binary blocks and 192 exact deficits at three scales. These use reduced powers and test local arithmetic and coverage. The global lifting, physical argument and asymptotic counts are by hand. Use the [pinned commands](../cc-adversary-canonical/parity.md#provenance-and-checks) with these filenames.

The disjointness input is [Kaibel and Weltge, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3). I checked the valid-set argument, searched the program and cumulative indexes for affine slices, slacks and simultaneous comparisons, and checked citation and reference leads under `1307.3543` and the conference and journal DOIs. The [snapshot limitations](../cc-adversary-canonical/parity.md#provenance-and-checks) and incomplete reference lists apply. The forced product on a full-price comparison is the proposed contribution. No priority or independent review claim is made.
