# One column per vertex of the fixed comparison body

DUAL · [slack](../../../../../../OBLIGATIONS.md) · Author argument for the [direct fixed-winner simplex](../../../../MODEL.md). Evidence at `2173c2fce101ebd5ab06d2ebff9d8ccc6a3b61b5`. I use the physical [SWITCH body](../om-switch-local/local.md) with the [specified comparison lift](../om-switch-local/checks.md), including the extra comparisons and the reversed pair slots. Assume the external intermediate residual property below.

**Result.** All the missing words can be grouped into one column per vertex, with a single common dilation and additive width at most $`\mathrm{xc}(H)`$ in the reverse direction. Equivalently one particular subtraction of two inexpensive loss tables is necessary and sufficient. A signed test on the vertices alone then suffices. Even on boundary-only vertices, the part added to the original loss has exponential nonnegative rank in isolation for **every** nonnegative linear choice allowing this lift repair. Whether the combined payment has polynomial width is open.

## 1. Price and controls

Put $`r=\lfloor n/12\rfloor\ge3`$, $k=3r$, $`L=r(r-1)`$ and $`d=\binom k2`$. At a mask $A$ of size $r$, the word with bits $s,t$ and label indicators $v$ has loss

```math
t(1-s)+(s-t)j+\binom j2=g(s+1-t+j),\qquad
 j=\sum_{i\in A}v_i,\qquad g(l)=(l-1)(l-2)/2.
```

Thus all modes have nonnegative loss at integer hits, including all duplications on unpriced bits. The zero word wins. The mixture loss is $`G_\lambda(x)=a_x^\top w`$ for pair frequencies $w$, since their sum is $L/2$ and the incident sum at each label is $r-1$ times its frequency. Explicitly,

```math
 L a_{x,ij}=b_{x,ij}=2t(1-s)+r(s-t)(v_i+v_j)+L v_i v_j.
```

All support losses of $H$ are $`T_z=h_H(w)-w^\top z`$ in pair coordinates, since each $z$ is embedded with the reversed sign. Duality at an attained finite support gives nonnegative multipliers on the inequality slacks at any fixed preimages, also for free equations and unbounded fibers. Applied to the larger lift on all sums this gives $`B(n)\le V(C_n)`$ with the same negative body. This direction imports no floor for $B$. For the [old comparison at one fixed order](../om-dual/prefix.md#checking-the-model), both reading spaces are the quadratics on the mask layer. The direct constant, singles and pairs occur in the $t$, $`t v_i`$ and $`v_i v_j`$ slots. The specified old extensions are quadratic, and their second-part word differences from the anchor reproduce the direct word readings, which span by the single and doubleton words. Linear right inverses on that space transfer the added body and its readings, taking vertex preimages of image vertices. The old first part uses the zero word plus one factor for its fixed losses. This gives $`B\le\widetilde B\le B+1`$ only at the specified order.

**First test.** In the [scaled box control](../../reports/2027-01-01-exposed-list.md#verification) with $r=2$, write $`H_0=[-1,0]^{15}+[0,e_1-e_2]`$. At $`z=-e_3`$ the gap is $`w_3+(w_1-w_2)_+`$, zero on part of the boundary. At $`z=-\mathbf1`$ it is at least one on the entire simplex. Both are vertices, using strict box signs and first coordinate less than second in the exposing normal. The third coordinate word leaves every dilation in the translation check at both vertices. Nevertheless write every vertex as $`z=-u+s'(e_1-e_2)`$ with binary $u,s'$. For the vector $g_x$ of pure losses, the row and column

```math
 (w,(w_2-w_1)_+,(w_1-w_2)_+),\qquad
 (g_x+3u,3s',3(1-s'))
```

pay $`G_\lambda(x)+3T_z`$ everywhere with width 17, even along arbitrarily small positive gaps. The [earlier nearby-exposure example](../om-dual/exposed.md) at `6585421e62899fa265d2d519c969d405b1e32c58` allows an exact refit with just one more joint factor. Neither failed containment nor failure of the separate word repair there is a free-width lower bound.

## 2. One orientation per word on each normal cone

Use the ordinary geometric dual cone

```math
 N_z=\{y:(z-j)^\top y\ge0\text{ for every }j\in H\}
```

at each vertex, including those that never win. These are cone tests, with no added price rows. The consequence of the supplied geometry used here is

```math
 \text{For each }x,z,\qquad
 a_x^\top y\ge0\ \text{throughout }N_z
 \quad\text{or}\quad a_x^\top y\le0\ \text{throughout }N_z.          \qquad (1)
```

Here is the precise external premise. Use the unsimplified **zero function** residuals of [Black, Hertrich, Kober, Loho and Stargalla, Hexagon v1, Lemma 4.3](https://hexagonmath.org/pdf/2612.00451v1#page=10), [equation (27)](https://hexagonmath.org/pdf/2612.00451v1#page=18), [Lemmas 8.1, 8.3 and Proposition 8.5](https://hexagonmath.org/pdf/2612.00451v1#page=19). We need the pointwise intermediate property on the domain of the homogeneous comparison lift, including its dual cones. A promise only on actual mixture points would leave (1) unproved at omitted vertices. See the [regional review](../om-check-local/review.md#exact-geometric-input-and-cost) at `9f1847f9ed55d239d322a771bdcab9d1b8062e2c`. Its verdict is regional. The [exposed-list argument](../../reports/2027-01-01-exposed-list.md) extends positivity to normal cones of full winners only.

Write $`H_*=2dU_0`$, $`C=2(8H_*+1)`$ for the bounds there, with the specified power of two $`U_0\ge(n+2)^2`$ of polynomial size. Here $`\|b_x\|_1\le H_*`$. The support is linear on $`N_z`$, so each retained convex maximum has zero convexity gap there and all homogeneous signals are linear there. Each vertex cone is full dimensional. Among the finitely many successful labels in the external property, one succeeds on a linearly spanning subset of the cone. Otherwise finitely many proper subspaces would cover an open set. With that copy and its fixed integers, the relations

```math
 R_0=y,\quad A_i=\|R_{i-1}\|_\infty,\quad
 R_i=q_iR_{i-1}-A_i v_i',\quad R_h=0,\quad C A_{i+1}\le A_i
```

hold on the entire cone. Indeed the equalities extend linearly, and the retained positive parts of $`C A_{i+1}-A_i`$ vanish on the spanning set. The length is $`h\le d`$, each $`q_i\ge1`$, and $`\|v_i'\|_\infty\le q_i`$ by strict contraction at a successful point and integrality.

With $`P_i=\prod_{j\le i}q_j`$, $`Z_0=0`$, $`Z_i=v_i'+Cq_iZ_{i-1}`$, telescoping gives

```math
             y=\sum_{i=1}^h\frac{A_i-CA_{i+1}}{P_i} Z_i .
```

Either all $`b_x^\top v_i'`$ vanish or the first nonzero one has absolute value at least one. Its sign persists in every subsequent $`b_x^\top Z_i`$, since each increment has magnitude at most $`H_*q_i`$ and $`C-H_*\ge1`$. Thus (1) follows for either orientation, including zero scales. The cost of the supplied lift is at most twice its polynomial number of binary maxima. It retains the intermediate signals even though the final function is zero.

## 3. A single column at each vertex

Write $`m=2^n`$ and define the following from the fixed geometry once, independently of the mixture or the proposed factors.

```math
 X_z=\{x:a_x^\top y\lt0\text{ for some }y\in N_z\},\qquad
 u_z=\sum_{x\in X_z}a_x,\qquad U_z(\lambda)=w^\top u_z .
```

All $`U_z`$ are nonnegative on the simplex. For $`y\in N_z`$ every summand is nonpositive by (1), and the omitted words are nonnegative there. Thus $`u_z^\top y\le a_x^\top y`$ for **every** word, including zero. In particular $`U_z=0`$ at every mixture where $z$ wins. For a full winner $`X_z`$ is empty. The polar cone of $`N_z`$ is generated by the differences $`j-z`$ over vertices $j$. Apply this to $`u_z-a_x`$ and take one $`M\ge1`$ at least all the coefficient sums for these finitely many representations. Consequently

```math
       p_z=z+u_z/M\in H,\qquad
       p_{zx}=z+(u_z-a_x)/M\in H.                                    \qquad (2)
```

**Equivalence.** Let $`b_*`$ be the minimum nonnegative rank of $`G_\lambda(x)+\gamma T_z`$ over real $`\gamma\ge1`$. Let $`b_1`$ be the minimum nonnegative rank over real $`\tau\ge1`$ of the matrix

```math
 A_\tau(\lambda,z)=\tau T_z+U_z=(\tau+M)T_z-M T_{p_z}.
 \qquad b_1\le b_*\le b_1+\mathrm{xc}(H).                             \qquad (3)
```

Indeed, given *any* joint factorization at $`\gamma`$, keep the rows and sum the columns over $`X_z`$, adding $`m-|X_z|`$ copies of the zero word at $z$. This gives $`A_{m\gamma}`$. Conversely repeat the column of $`A_\tau`$ across all words at $z$ and add fixed slacks of the points in (2) with the same support multipliers at each row. The added payment is

```math
        M T_{p_{zx}}=M T_z-U_z+G_\lambda(x).
```

The sum gives the required joint table at $`\gamma=\tau+M`$. This covers strict losers, vanishing gaps and ties simultaneously. There is no choice of a vertex to drop, no constraint on changes of row coefficients, and no claim about the size of the dilation. Existence of the columns is enough for this rank comparison.

This differs from the [old-point subtraction](../../reports/2027-01-01-residual.md) at `d18d2ad76ada49116deded4b2f97bf459647e19c`. We require $`p_z`$ to lie in $H$ and make no assumption of membership in the hull of full winners. In fact $`T_{p_z}\le T_z`$ and the two vanish together on actual rows when $M$ is taken strictly above the required sums. This follows from (2) since every $`p_z`$ retains positive weight at $z$. The special choice gives both inequalities in (3). Dominance alone gives no such necessity.

## 4. Centered variations on the vertices alone

For a nonnegative dictionary $F$ on vertices let $E$ be the winning face at a given mixture. Use the rows indexed by $`I(E)`$ vanishing at all its vertices. The adverse test now requires just a signed vector $v$ on vertices with

```math
  \sum_z v_z=0,\quad \sum_z v_z z=0,\quad
  (Fv)_{I(E)}\ge0,\quad \sum_z v_z U_z(\lambda)\lt0.                  \qquad (4)
```

Take the uniform probability on the vertices of $E$ and add a sufficiently small positive multiple of $v$. This passes all rows of $F$ since each row outside $`I(E)`$ has positive reserve. Its pairing with **every** $`A_\tau`$ is negative, as $`U_z`$ vanishes on winners and the affine translation loss pairs to zero. For a dictionary obtained by grouping joint columns, replace each vertex mass by its uniform distribution over the $m$ padded words used in (3). The resulting mass-one witness keeps the same translation centroid and has pairing with the actual joint row equal to the grouped pairing at $`\tau=m\gamma`$ divided by $m$. This tests every factor at once and allows every signed correction in the kernel.

Conversely, suppose (4) fails to exist for $F$ at all vertices of all closed mixture cells. At each such row restrict $`U(\lambda)`$ and the rows indexed by $`I(E)`$ to the kernel of the first two equations. Separation from the latter finitely generated cone would give (4). Hence some nonnegative combination equals $`U_z+d_\lambda(z)`$ with $`d_\lambda`$ affine on $H$, by the annihilator of that kernel. It vanishes as a correction on $E$. Choose a single $`\tau\ge1`$ with $`\tau T_z-d_\lambda(z)\ge0`$ over all these finitely many rows and vertices. At winners this is automatic. The residual is affine on $H$ and tight on $E$, so fixed lift slacks pay it with at most $`\mathrm{xc}(H)`$ additional factors. The **full** rows of $`A_\tau`$ interpolate on each closed cell. Thus absence of (4) costs at most the width of $F$ plus twice $`\mathrm{xc}(H)`$ for all original columns by (3). Compare the [earlier center test](../om-dual/center.md) at `334738212db92fc2dd9fa12fa0e2bcb40c974202`. Here neither the vector nor the dictionary in (4) needs a word index.

## 5. Why a separate payment costs exponentially much

The unshifted matrix $U$ has **exactly** the nonnegative rank of $G$. One direction follows by summing word columns. For the other, if $`y^\top u_z\ge0`$ for all $z$, take a cone $`N_z`$ containing $y$. The inward inequality in section 3 gives $`y^\top a_x\ge0`$ for every word. Hence every $`a_x`$ is a nonnegative combination of the $`u_z`$ by cone duality. Only the original mixtures are used to compare the matrices.

More sharply, even **boundary-only vertices** force an exponential payment. Allow any vectors $`u_z'`$ on these vertices, such that $`w^\top u_z'\ge0`$ for actual mixtures and $`z+(u_z'-a_x)/M_{zx}\in H`$ for every word and some positive real $`M_{zx}`$. The first property permits a standalone nonnegative payment. The second is the proposed repair inside the original lift, even allowing each test its own scale. Then

```math
 \mathrm{rank}_+\big[w^\top u_z'\big]_{\lambda,\ z\ \mathrm{boundary\ only}}
       \ \ge\ (3/2)^{r-2}.                                          \qquad (5)
```

**A tight hyperplane.** Fix a set $V$ of 2 through $r$ labels, and let $a$ denote its mode $01$ word slope. The pair vectors of all masks with one or two hits on $V$ span $`a^\perp`$. To see this, take any pair coefficients $`c_{ij}`$ summing to zero on those masks. For each label in $V$ and any $`r-1`$ outside labels, compare with a different inside label. The cross coefficients to each outside label $j$ are independent of the inside choice, say $`d_j`$, because differences summing to zero on every such set are zero by exchanges. On the outside pairs one must have

```math
         c_{jl}=-(d_j+d_l)/(r-2).
```

This assignment works on the one-hit sets, and the pair incidence vectors of the $`(r-1)`$-sets on the outside labels span. Indeed for sets of size $`s\ge2`$ on at least $s+2$ labels, a vanishing pair sum implies that exchanging labels $i,j$ gives $`\sum_{l\in B}(c_{il}-c_{jl})=0`$ on all remaining $`(s-1)`$-sets $B$. Exchanging within these sets makes every difference constant, then zero. All pair coefficients are equal and vanish. Here at least $2r$ outside labels are available.

For any two inside labels $i,j$ and $`r-2`$ outside labels $B$, the two-hit condition now reads

```math
           c_{ij}+\frac{r-1}{r-2}\sum_{l\in B}d_l=0.
```

Thus all $`d_l`$ coincide and determine the full array. The nonzero $a$ vanishes on every tight mask, proving the span assertion.

**A shared edge.** Take a generic strictly positive average $`w_V`$ of all tight masks. Every difference of vertices of $H$ vanishing there vanishes on every one of these masks, by avoiding the finitely many proper equality hyperplanes in the weight simplex. Thus all differences on the exposed face are parallel to $a$. The face is an edge. Indeed its incident normal cones cover a neighborhood of $`w_V`$ by finiteness. They must cover both sides of $`a^\perp`$, and (1) forbids a single cone from doing so. Write the endpoints as $y,z$ with $`y=z+c a`$, $`c\gt0`$. On $`N_z`$ the pairing with $a$ is nonpositive, and it is negative somewhere by full dimension. The endpoint $z$ wins only at boundary mixtures since the loss $`a^\top w`$ is nonnegative and sometimes strictly positive. The endpoint $y$ wins on a full region. In fact mixing $`w_V`$ a little toward any full-support mixture breaks the tie strictly in its favor and every other vertex still loses. Along that segment the gap at $z$ is exactly $`c\,a^\top w`$ for sufficiently small steps, tending to zero.

At $`w_V`$ the inward condition with the zero word forces $`w_V^\top u_z'=0`$. All tight mask evaluations of $`u_z'`$ therefore vanish by nonnegativity and positivity of the weights. Consequently $`u_z'=\alpha_V a`$. The inward condition with the word $V$ on a normal in $`N_z`$ with negative pairing forces $`\alpha_V\ge1`$. This also applies to the canonical choice of section 3.

Reserve two labels for the words only, vary the word on $`r-2`$ further labels and use those same variable positions for an arbitrary subset in the mask. Pad the mask to size $r$ off these labels. The forced columns, divided by their positive constants, give $`g(|I\cap J|)`$ for all subsets of $`r-2`$ positions. These columns are distinct since the singleton tests read membership. Each positive factor rectangle avoids one-hit pairs and covers at most $`2^{r-2}`$ disjoint pairs by the [Kaibel–Weltge count, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3), also [checked directly](../../../../../cost-of-convolution/runs/convolution-dec31/tickets/cv-check-target/review.md#what-the-positive-support-determines) at `495474b10c2286363154359abe58c33057adac47`. There are $`3^{r-2}`$ disjoint pairs. This proves (5).

The distinction matters even at a common tie. The columns $`T_z`$ and $`T_y`$ of the two endpoints are cheap simultaneously, while their differences $`c\,a^\top w`$ already recover the hard matrix after rescaling. Free factors for (3) need never pay these differences separately. No lower bound of (5)'s order follows for (3), the full joint table or $B$.

## 6. Verification

[Payment.lean](Payment.lean) checks the inward sign inequality, aggregation and padding, recovery, subtraction, forced tightness, the multiplier bound and the centered pairing. All seven axiom reports at trust zero use only `propext`, `Classical.choice` and `Quot.sound`. Cone geometry, the external residual premise, assembly of the factorizations, separation and the rank argument are outside this formal check.

[Exact checks](checks.py) cover 322,560 box entries with 204,288 ties and 118,272 strict gaps. On the actual layers $r=3,4,5$ the tight-mask ranks are 35, 65, 104 for each tested size from 2 through $r$, by modular lower bounds and explicit null vectors. A separate fixture uses three segments $`[-a_x,0]`$ and a segment with reading difference of two single frequencies. The common tie and segments toward pure masks, with denominators through $`10^{70}`$, give 21,504 entries including 9,056 ties. It checks the simultaneous column identities under the specified displacements. Neither fixture instantiates the external comparison graph.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual-losers
python3 -B "$d/checks.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Payment.lean")
node graph/github_math.cjs "$d/payment.md"
```

The [pair slack theorem of Braun, Fiorini, Pokutta and Steurer, v3, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7) concerns the price of an intermediate polyhedron. The reduction here uses the sign refinement of this particular body to compare two explicit tables. I checked program, historical and semantic matches on optimizer cells, projection, support and completion. The local history index reported staleness. Academic checks used the arXiv 316 supplement through 29 December 2026, S2AG CS through 10 November with citing years from 2020, Crossref links through July and partial December OpenAlex updates. I compared references and citations for arXiv 1204.0957 and 1307.3543 and DOIs 10.1287/moor.2014.0694 and 10.1007/s00454-014-9655-9. Some reference lists were empty. Hexagon v1 was checked directly with incomplete local coverage. The comparison lift and the regional result have the prior scope described above. Independent review and priority for the new claims remain open.
