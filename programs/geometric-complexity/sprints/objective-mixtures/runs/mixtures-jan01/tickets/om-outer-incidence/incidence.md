# A single lift for the incidence test, and many marked neighbors at every pure face

**OUTER · [faces](../../../../../../OBLIGATIONS.md) · author argument.** On the [direct mixtures](../../../../MODEL.md) consider the indicator test below. There is one common summand with $`O(D)`$ segments that forces **every** pure price to expose a facet with $`2^{\Omega(D)}`$ marked neighbors. The neighboring normals can all be arbitrarily close to their pure price. Even at just one pure facet, covering the neighbors by permissible directions costs $`2^{\Omega(r)}`$ inequalities. Yet adding the summand to both bodies preserves any cheap input up to additive $`O(D)`$.

Unconditionally, one pair of lifts costing $`O_L(D\log D)`$ has this incidence pattern and covers a **full-dimensional open set approaching every two-mask order blend**. All vertices winning anywhere in that open set pass the indicator test simultaneously for every choice of lift supports, at cost $`O_L(D\log D+p)`$ for an outer lift with $p$ inequalities. The test on the winners of the **whole** simplex is open.

## 1. Which supports are charged

Write $`r=\lfloor n/12\rfloor`$, $`k=3r`$, $`d=\binom k2`$ and $`D=n(n+1)/2`$, with $r$ sufficiently large. The pure reading vector $`w_A`$ is the pair indicator of an $r$-mask. Write $w$ for its average under the mixture, $`c=\binom r2`$ and

```math
 m(w)=\sum_e w_e/c,\qquad p_i(w)=\sum_{j\ne i} w_{ij}/(r-1).
```

These give mass and singletons. The loss on a word with bits $`s,t,v_i`$ at a mask, for $`J=\sum_{i\in A}v_i`$, is $`t(1-s)+(s-t)J+\binom J2`$. This is the product of the consecutive integers $`J+s-t`$ and $`J+s-t-1`$ divided by two. It averages to $`w^\top a_x`$ with the constant, single and pair terms read as above. Zero wins, and the pair words give the coordinate vectors. Negating the physical pair slots realizes the positive reading convention in this space. Pure readings span by [two exchanges](../om-check-local/review.md#coordinates-and-the-two-small-layers).

For a full-dimensional polytope $P$, mark a facet $F$ with outward normal $y$ if $`y^\top a_x\lt0`$ for some word. Let $Z$ be a nonempty finite list inside $P$ avoiding all marked facets. The full question uses every vertex winning on a relatively open region of the mixture simplex. For each mark take any supporting certificate in one lift of $P$ with $p$ inequalities. For each listed point take any preimage. Let $`I_F,J_z`$ be the respective positive supports of multipliers and slacks. Write $A$ for the marked slack matrix on this list and $`M_{Fz}=|I_F\cap J_z|`$. Write $`s(H)`$ for the least nonnegative rank after subtracting one common strictly positive constant over the entire matrix, keeping a nonnegative result. Take zero for no rows.

Let $h$ be the minimum lift size of a polytope in $`[0,1]^p`$ containing every $`1_{J_z}`$ and avoiding all faces $`\sum_{i\in I_F}t_i=0`$. Then

```math
 s(M)-1\le h\le s(M)+2p,\qquad
 |s(M)-s(A)|\le 2p .                                            \qquad (1)
```

Compactness and finiteness give a **single** positive lower bound on the specified sums. At preimages of the indicators, dual certificates for these lower bounds plus one constant give the first inequality. Conversely impose the box and equations making the vector of sums minus the shift equal to the row factor matrix times a nonnegative vector. This gives the second inequality. For the last comparison use the [support replacement](../../reports/2027-01-01-facet-shrink.md#how-much-depends-on-the-supports-alone) in both directions. In a factorization of $A$ by the supporting multipliers and lift slacks there is no additive constant, by attainment. For corresponding nonnegative vectors $u,v$ and their indicators $i,j$, take one small $`t\gt0`$ so both $`u-ti,v-tj`$ are nonnegative for all entries. Then

```math
 u^\top v-t^2i^\top j=(u-ti)^\top v+t i^\top(v-tj).
```

Add the shifted indicator product at scale $`t^2`$. Interchanging the two factorizations gives the reverse estimate with another common scale. Thus the freedom of choosing supports, including at nonunique fibers, changes the price by only additive $`O(p)`$.

In particular if $`Z\subseteq Q\subseteq P`$ and $`Q-a_x\subseteq P`$ for every word, then $`h\le\mathrm{xc}(Q)+4p+1`$. Every mark has strictly positive minimum slack on $Q$ by its witnessing word. Use duality on $Q$ with one common shift and one constant. This holds for **all** the facets at once. Conversely, for the full list, its winners supply support everywhere by density and continuity. Equation (1) and [the facet test, (2)–(3)](../../reports/2027-01-01-facet-shrink.md#from-a-shifted-matrix-to-every-physical-column) give $`B\le h+4p+1`$ by paying unmarked slacks with the original lift. The translation uses one common dilation, however small the shift.

## 2. Forcing many marked ridges with one zonotope

Start with any polytope $P_0$ in pair space. We give a zonotope $H$ such that $`P=P_0+\lambda H`$ has the asserted facets for **any** $`\lambda\gt0`$. Fix a pure mask $A$ and use its complementary bank $B$ of $2r$ labels. Let $`u=\lfloor r/2\rfloor`$. For each $u$-set $V$ in $B$, take the [dominance vector](../../reports/2027-01-01-dominance.md#3-necessary-differences-at-actual-winning-columns)

```math
 y_V=(4w^1_V-w^0_V)/3 ,
```

where $`w^j_V`$ averages the bank masks hitting $V$ exactly $j$ times. Its mass is one. Within the bank its pair entries for two, one and zero endpoints in $V$ are respectively

```math
 0,\qquad l=\frac{4(r-1)}{3u(2r-u)},\qquad
 h_0=\frac{(r-1)(3r-8)}{3(2r-u)(2r-u-1)}.
```

The singletons in and out of $V$ are $`4/(3u)`$ and $`(r-4/3)/(2r-u)`$. These count formulas give $`0\lt l\lt h_0`$ for sufficiently large $r$.

**Independent changes.** Partition $B$ into $r$ pairs once per anchor. Between each two pairs put either sign of the two-by-two checkerboard with diagonal entries one and off-diagonal entries minus one. The array $C$ is zero within pairs and outside the bank. Every incident sum is zero. Let $`\bar w`$ be the mean on all bank masks. For one common small $`\tau\gt0`$, $`\bar w+\tau C`$ is an actual bank mixture for every choice. Indeed each checkerboard is the alternating sum of the four mask vectors selecting one endpoint in each pair and a common padding of $`r-2`$ other bank labels outside the four. Start with positive uniform weights and use finiteness. Set

```math
 \xi=1/(12r^2),\qquad b=y_V+\xi(\bar w+\tau C),\qquad
 y=w_A+\delta b.                                                   \qquad (2)
```

Choose $`\tau`$ also below half the uniform bank pair probability $`q=c/\binom{2r}2`$. The singletons of $b$ on $B$ have two distinct positive values, those above plus $`\xi/2`$. The bank pair entries belong to the fixed alphabet

```math
 \mathcal E=\{0,l,h_0\}+\xi(q+\{-\tau,0,\tau\}).
```

The largest possible value $`M_*=h_0+\xi(q+\tau)`$ always occurs. There are at least two entire pairs outside $V$, and between them some checkerboard entry is positive. Thus all $`\binom{2r}{u}2^c`$ vectors for the anchor are distinct, using the singletons first and the checkerboards second. Mode $01$ selecting $V$ and one pin of $A$ has zero loss at $`w_A`$, value $`-1/3`$ at $`y_V`$ and loss at most $`r^2`$ on every bank mask. Hence $y$ is marked as soon as it is a facet normal. These normals are geometric tests only.

**The same segments for every anchor.** A generator is specified by its pairing with a variable $w$. Let $`\mathcal R`$ consist of one and all ratios of a member of $`\mathcal E`$ to either bank singleton value of $b$. Include a segment from zero for each form

```math
 w_{ij},\qquad w_{ij}-a p_i(w)\ \ (a\in\mathcal R,\ i\ne j),\qquad
 w_{ij}-\frac{\delta M_*}{1+\delta(1+\xi)}m(w).                     \qquad (3)
```

Use both endpoint orders. There are $`O(d)`$ segments. For all sufficiently small $`\delta\gt0`$, each old maximizing face at $y$ is contained in that at $`w_A`$, by finite strict gaps on $`P_0`$. The first two families in (3) also preserve every strict sign at $`w_A`$. The last family is positive on anchor edges at both arguments. Elsewhere it is negative at $`w_A`$ and nonpositive at $y$, by the common maximum. Thus the two exposed faces have a common point, summand by summand.

The common tied generators of the first two families span the orthogonal complement of $`w_A,b`$. Indeed an annihilator $z$ of these generators vanishes on all cross edges by the first family. Within $A$ all entries are equal since $`z_{ij}=p_i(z)=p_j(z)`$. Within $B$ we have

```math
 \frac{z_{ij}}{b_{ij}}=\frac{p_i(z)}{p_i(b)}=\frac{p_j(z)}{p_j(b)}.
```

All denominators are positive. Thus this part is proportional to $b$, proving the dimension $`d-2`$. The last family supplies one additional tie at $y$ with nonzero pairing at $`w_A`$. A bank coordinate segment supplies an additional tie at $`w_A`$ with nonzero pairing at $y$. Both faces are therefore facets and the common face is a ridge. This proves the claim simultaneously at every pure mask. The normalized normals approach the pure rays as $`\delta`$ decreases.

**Directions still cost exponentially.** Fix one anchor and one checkerboard. Any direction with nonnegative pairing on all actual masks and negative pairing at (2) must pair negatively with $`y_V`$, since both other terms are actual mixtures with positive coefficients. Consequently every lifted polyhedron consisting of such permissible directions and covering the marks has exponential cost by [dominance, sections 4–5](../../reports/2027-01-01-dominance.md#4-why-the-difference-costs-exponentially-much). Briefly its chosen evaluation columns on the bank masks have means $`4m_1\lt m_0`$ on the one-hit and disjoint layers. Normalize by $`m_0`$. Each layer is a transitive orbit, so the orthogonal projector onto restricted pair readings has diagonal at most $d$ divided by the layer size. Cauchy–Schwarz and nonnegativity bound the normalized entries there by $d$. The [Braun et al. inequality, v3, Lemma 4 (5)](https://arxiv.org/pdf/1204.0957v3#page=10) at parameter one half gives at least $`2^{\Omega(r)}`$ products, using a core of $`4\lfloor r/4\rfloor-1`$ labels and private padding as in the linked proof. Duality and column scaling give width at most the lift cost plus one. The same argument gives the fraction covered times the exponential lower bound by zeroing other columns, then averaging over checkerboards. This concerns the [direction cover](../om-switch-outer/menu.md), a stronger requirement than (1).

## 3. A cheap joint input on an open set

Take the union $U$ of the [two-mask blends](../om-outer-blends/blend.md) at fixed stage count $L$, including the retained order hull, its anchor and the two arbitrary additions at all weights. Let $`\mu`$ be the uniform law on all masks, also denoting its pair frequency vector. For some inverse-polynomial $`\eta\gt0`$ we can take every mixture of the form

```math
 w=(1-t)v+t\rho,\qquad v\in U,\quad 0\le t\le1,\qquad
 \|\rho-\mu\|_\infty\le\eta                                         \qquad (4)
```

where $`\rho`$ is any actual mixture and the norm is on pairs. Use either laws or their linear images in (4). The interior $O$ of this union in the affine hull of the probability simplex approaches every member of $U$. Indeed for fixed $`t\gt0`$ one can vary $`\rho`$ around the strictly positive law $`\mu`$ in an open neighborhood.

**A flat reading at the uniform law.** Use the proof of [the two-mask bound](../om-outer-blends/blend.md#sufficient-conditions) with the following change. Choose three labels unused by the stages and anchor. They exist by the [label counts](../om-outer/blocks.md#1-a-large-family-of-orders). Replicate each list of linear readings for all $64$ possible restrictions of the two additions to these labels. For each choice fix a unit vector $z$ perpendicular to both restrictions and set $`f=\mathbb E(z^\top a_{\rm three})^2`$, where $a$ is mask incidence. At the matching choice $`f=0`$ on the whole blend. At $`\mu`$ the three-slot moment has diagonal $`1/3`$ and off-diagonal $`(r-1)/(3(3r-1))`$, so $`f(\mu)\ge2/9`$.

Replace every raw linear reading $R$ of each list by

```math
                    R-R(\mu) f/f(\mu) .
```

Success of the matching list is unchanged. Every list now vanishes at $`\mu`$, including all wrong trials. The homogeneous maxima and their terminal lift thus give a negative body $Q$ in pair space with $`\mu^\top q=0`$ on **all** points. The [same terminal argument](../om-outer-blends/blend.md#one-negative-polytope-all-joint-columns) supplies width $`O_L(D\log D)`$ on $U$ with $`\mathrm{xc}(Q)=O_L(D)`$. The coordinates of $Q$ are polynomially bounded here. The three-slot coefficients are bounded, the stage multipliers are at most the number of positions, and the raw coordinates converting singles and mass are bounded. The displayed maxima in that proof have bounded dependency depth, polynomially many alternatives and polynomially bounded linear coefficients. Hence the reverse bounds on lift totals and all projected coordinates are polynomial in $n$ for fixed $L$.

**Paying all losses in (4).** Let $`M\ge1`$ bound the absolute coordinates of $q$ and $`a_x-q`$ for all vertices and words. Take $`g=1/84`$. Every word with $`a_x\ne0`$ has $`\mu^\top a_x\ge g`$. In mode $01$ with at most two selected labels use the probability of avoiding both. Otherwise in that mode use the probability of hitting three specified labels, at least $`1/84`$ for $`r\ge3`$. In the other modes use a selected pair or a single for the positive linear term. Put $`\eta=g/(3dM)`$, $`e=\rho-\mu`$ and $`H=h_Q(w)-(1-t)h_Q(v)`$. Then $`H\ge-tdM\eta`$ by evaluating at an old winner.

For a column with $`a_x\ne0`$ use $`1-t`$ times its old joint factors at $v$. With $`b=a_x-q`$ the remainder is

```math
\begin{aligned}
 H+t\mu^\top a_x+t e^\top b
 &= (H+tdM\eta)+t(\mu^\top a_x-2dM\eta)\\[0pt]
 &\quad+\tfrac t2\sum_i\big((\eta+e_i)(M+b_i)+(\eta-e_i)(M-b_i)\big).
\end{aligned}
```

Every displayed product is nonnegative and separates row from column. At $`a_x=0`$ use only the actual negative deficit at $w$ via lift slacks of $Q$. These disjoint column classes take $`O_L(D)`$ additional slots. This handles arbitrarily small $t$, changes of winner, ties, coincident representations and every loser. The flat reading is important since the support change could otherwise overwhelm the new word loss.

## 4. Testing simultaneous contacts

Apply the [capped outer equations](../../reports/2027-01-01-facet-shrink.md#from-any-successful-table-to-a-shifted-matrix) just on (4). With joint row coefficients $`c_w`$ take

```math
 s\ge0,\qquad \mathbf1^\top s\le K,\qquad
 w^\top y+c_w^\top s=h_Q(w).
```

Use a basis with right sides and a cap retaining one witness per word and vertex. Pure masks occur in $U$ and span, so the image $`P_0`$ in $y$ is bounded. It contains $Q$ and all $`Q-a_x`$, is full dimensional by the unit words and has the same support as $Q$ on (4).

More generally, given **any** such pair on any prescribed subset of the direct mixtures, add $`\lambda H`$ from section 2 to both bodies. The new bodies $`P,Q'`$ have the same containment and support properties there. Each lift costs at most its old price plus $`O(D)`$. All joint columns are paid by the outer lift. Fix a preimage per translated sum and use dual supporting multipliers on the original rows. This gives exactly $`w^\top a_x+h_{Q'}(w)-w^\top q'`$ including every negative vertex $`q'`$. Equations are free and unbounded fibers do not affect attained support duality. This argument applies also to any hypothetical full input via its capped equations.

In (4), at any price in $O$ **the entire faces of the two bodies coincide**. The map from laws onto pair frequencies sends a small open ball at a positive law onto a relative neighborhood in the mass-one hyperplane. On such a neighborhood the two supports agree, hence agree locally in pair space by homogeneity. Their one-sided derivatives in all directions are the support functions of their exposed faces, proving equality.

Take all vertices of $P$ maximizing anywhere on this open subset. They lie in $`Q'`$ and are genuine open winners, by perturbing into the interior of the vertex normal cone. By closure they supply the support all the way to every blend, even at its boundary ties. Apply (1) to **this one list**. It costs $`O_L(D+p)`$ for any $p$-inequality lift of $P$. In particular each of the pure facets from section 2 contains listed points while all its marked ridges must be avoided. One lift suffices at counting order throughout these tests.

The uncovered case is vertices whose cells miss the open subset. A cell can approach a blended price from outside it. Even equality at every blended price would not by itself control these vertices. Only when starting with a full input does this argument retain **all** open winners of the full simplex. The [free-scale body change, (4)–(5)](../../reports/2027-01-01-contacts.md#3-why-the-free-scale-question-tests-the-original-price) likewise assumes such an input. No lower bound for the full indicator price follows by counting these ridges or separately realizing the feasible directions.

## Scope and comparison

Comparison at `3f3376a4f86bde944fa91a25a657cf7ba607685d`. The [successive flags](../om-outer/flags.md#5-limit-and-comparisons) count rank drops on a path and [blocks](../om-outer/blocks.md) retains the orders at counting cost. Here we additionally reach whole open regions and impose simultaneous facet incidences. The [direction test](../om-switch-outer/menu.md) on a supplied body has separate premises. The zonotope here uses only the direct pair space and the layer inequality cited above. The order cost uses [Goemans, Theorem 3 and the stated sorting bound](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4).

Equation (1) uses [the earlier rectangle comparison](../../reports/2027-01-01-residual.md#2-a-sufficient-condition-using-supports-alone) on the entire marked list. Compare [Hrubeš, Theorem 3.16](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=21) for monotone separation by a positive subtraction. [Hrubeš and Talebanfard, Theorem 1](https://arxiv.org/pdf/2105.11996v1#page=3) permits general Boolean cuts. Neither supplies a lower bound on these geometric support systems. For the full problem, restriction of a true sum lift by support duality gives $`B(n)\le V(C_n)`$, without an inherited floor for $B$. The [fixed-order comparison](../om-outer/outer.md#6-scope-attribution-and-checks) transports quadratic readings only for the specified old extension at one fixed order, with at most one extra factor for its mask-independent part. All comparisons allow arbitrary signed kernel corrections retaining nonnegativity. Priority and independent checking are open.
