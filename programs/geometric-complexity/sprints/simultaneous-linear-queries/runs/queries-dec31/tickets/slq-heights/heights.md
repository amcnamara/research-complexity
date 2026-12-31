# One fixed bound on each address row

**TRANSFER · author result for the faces obligation.** One system of inequalities realizes the [address lists](../slq-transfer/addresses.md) as *exactly* the rows tight throughout each prescribed optimizer preimage. The bounds hold against **all** nonnegative combinations of the rows. This holds at subquadratic active cost, even with a second small lift, containment on the entire price space and agreement of values, affine hulls and normal cones at all tested prices. A two-label test separates the shapes of the exposed faces. The construction fails the required summand identity there for **every** possible negative term.

## Statement

Use the [transfer](../slq-transfer/transfer.md) with $`u=\lfloor n/5\rfloor`$, $`r=\lceil5\log_2u\rceil`$, $`n/2\le m\le n`$, for all sufficiently large sizes. Write $`C=C_m`$ for the hull of the singles and distinct unordered bit products of words on $m$ labels. For a polytope $B$, use $`h_B`$ for support, $`B_w`$ for the full maximizing face and $`N_B(B_w)`$ for the closed cone of prices maximizing on that entire face. Use disjoint banks $x,y$ of $u$ bits each and the unsigned $r$-bit register $U$. Test **every** reduced price

```math
 w=w_a(\tau,z)\quad\text{scoring}\quad\space
 -\tau(a^\top x-U)^2+(a^\top x-U)z^\top y,\qquad\space
 a\in\{0,\ldots,u^4-1\}^u,\quad \tau\ge\|z\|_1.                 \qquad (1)
```

Reduce squares to singles. The discrepancy is integral, so $`h_C(w)=0`$, attained by the zero word. Each retained word extends by $`U=a^\top x\lt 2^r`$, uniquely among optimizers if $`\tau\gt\|z\|_1`$. Thus $`C_w`$ projects to all of $`C_{m-r}`$ even on the boundary. Extra optimizing words on that boundary are included below.

There are fixed polytopes $R,Q$ with real polyhedral lifts of **combined** size $`o(u^{5/2})`$ inequalities. Equations and affine projections are free. Fibers may be unbounded. They have the following properties.

* $`C+Q\subseteq R`$ and at every (1), $`h_R(w)=h_Q(w)=h_{C+Q}(w)`$. The three maximizing faces have the **same affine hull and the same closed normal cone**. For every $`p\in C_w`$ and $`q\in Q_w`$, $`p+q\in R_w`$.
* On the positive lift, the whole-face active set is the original list with zero multipliers omitted. There is one $`q_*\in Q_w`$ such that for **every** $`p\in C_w`$, $`p+q_*`$ has a preimage simultaneously strict on every other row. The number tight throughout the preimage, even summed over the two lifts, is $`O(u^2\log\log u/\log u)`$.
* For every (1) the projection of $`R_w`$ to all retained singles and pairs fails to have $`C_{m-r}`$ as a summand. In particular $R$ cannot equal $`C+Q'`$ for any polytope $`Q'`$.

## The fixed rows

We use the exact [parent construction at fd22a0d](https://github.com/amcnamara/research-complexity/blob/fd22a0dc285161cc5b7536322fb54bbb0212f3d4/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-transfer/addresses.md), adding only loose box rows in the native space. Here is the input needed from [CONSTRUCT at 3c37c60](https://github.com/amcnamara/research-complexity/blob/3c37c6027079c26f98b873eb820c34210e9ec46d/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-construct/rectangular.md). Credit [Lee v2, Lemmas 5.1–5.2 and Section 5.3](https://arxiv.org/pdf/2612.07975v2#page=7) for the weight restrictions, product pruning and binary extraction, and [TENSOR](../slq-tensor/proof.md) for the parallel digit observation.

Put $`t=\lceil 4\log_2u\rceil`$. A binary array $e$ of $u$ rows and $t$ digits encodes $`a_p(e)=\sum_j2^j e_{pj}`$ with positions starting at zero. There are $`s=O(u^2\log\log u/\log u)`$ groups with at most $`\sqrt u`$ distinct integer addresses each, matrices $`D_{ih}`$, linear forms $`r_i`$ on vectors and linear addresses $`A_i`$ on digits. For every binary array and every real vector $v$,

```math
 h_i=A_i(e),\qquad \sum_i r_i(v)D_{i,h_i}=a(e)v^\top.           \qquad (2)
```

This uses the parent's half-width packing, encoding bounded integer vectors by powers of one more than twice their entry bound. The address in each group is linear because the input digit maps and the routed linear combination are linear. The decoding identity uses arbitrary binary digit matrices, so it works also for unused codes up to $`2^t-1`$. Each address uses digits in just one tile of a common partition into $`(\log u)^{O(1)}`$-size row blocks. Indeed the input rows are batched in disjoint sets of $`gR_0`$ rows, with $g$ the packing width and $`R_0`$ the row dimension of a tensor tile, both polylogarithmic. We need locality only to make the second lift cheap on active rows.

Define the outward rows by specifying the linear combination of their normals for arbitrary multipliers. Each scalar multiplier below labels a separate inequality. The hidden components of the combination are precisely the left sides minus right sides of the displayed constraints. Definitions introduce no rows.

* Use $`\lambda_0,\lambda_{j,+},\lambda_{j,-}`$, with $`\tau=\lambda_0+\sum_{j,\pm}\lambda_{j,\pm}`$ and $`z_j=\lambda_{j,+}-\lambda_{j,-}`$.
* For each input digit use $`\gamma_{pj,0},\gamma_{pj,1}`$ summing to $`\tau`$. Put $`g_{pj}=\gamma_{pj,1}`$ and $`c_p=\sum_j 2^j g_{pj}`$. For each $p$ and $`l\lt j`$ use four $`\rho_{plj,ab}`$ with total $`\tau`$ and one-marginals $`g_{pl},g_{pj}`$ respectively. Write $`P_{plj}=\rho_{plj,11}`$.
* For each group $i$, each copy $`Z\in\{X,Y\}`$ and each address $h$ use $`\alpha^Z_{ih,+},\alpha^Z_{ih,-}`$. Write $`m^Z_{ih}`$ for their sum and $`b^Z_{ih}`$ for $`K_0`$ times their difference. Take $`K_0`$ strictly above all absolute $`r_i`$ values on encoded vectors and standard basis vectors. The constraints are

```math
 \sum_h m^Z_{ih}=\tau,\qquad \sum_h h m^Z_{ih}=A_i(g),\qquad\space
 \sum_h b^X_{ih}=r_i(c),\qquad \sum_h b^Y_{ih}=r_i(z).
```

The native part $W$ of the combination scores

```math
 -\tau U^2+2U c^\top x-Uz^\top y+\space
 \sum_{i,h}\big(b^Y_{ih}x^\top D_{ih}y-b^X_{ih}x^\top D_{ih}x\big).       \qquad (3)
```

For (1) choose $`\lambda_0=\tau-\|z\|_1`$ and the positive and negative parts of $`z_j`$. Put mass $`\tau`$ on the true digits and digit pairs and both copies of each true address. Split the last masses as $`(\tau\pm r_i(c)/K_0)/2`$ in $X$ and $`(\tau\pm r_i(z)/K_0)/2`$ in $Y$. All other multipliers are zero. The hidden part vanishes and $W=w$ by (2). Call the strictly positive support $S(w)$. This convention drops a zero output, drops the first row on the boundary, and gives the empty set at the origin.

## The bound for digits

First work at unit mass with **any** nonnegative multipliers with hidden part zero. Every nonzero such combination normalizes to this case since the mass equations force all multipliers to vanish at $`\tau=0`$. Pick any binary reference array $e$, independently of the multipliers. Let

```math
 d_{pj}=|g_{pj}-e_{pj}|,\qquad D=\sum_{p,j}d_{pj},\qquad\space
 E=\sum_{i,Z}\sum_{h\ne A_i(e)}m^Z_{ih}.
```

Choose a positive reserve $H$ later. Set $`T_j=\sum_{l\lt j}L_l`$, $`B_j=2\cdot 2^jT_j+H`$, $`L_j=2B_j`$, in increasing order. The digit and pair bounds put $`B_j`$ on a one digit and $`2^lL_j`$ on a pair of ones, zero on the other choices. Their total cost and the supporting slopes are

```math
 S(g,P)=\sum_{p,j}\left(B_j g_{pj}+L_j\sum_{l\lt j}2^lP_{plj}\right),\qquad\space
 f(e)=S(e,ee^\top),\qquad t_p(e)=\sum_j L_j e_{pj}.
```

Here $`ee^\top`$ denotes digit products with the two indicated indices after flattening the array. The key estimate is

```math
 S(g,P)-f(e)-t(e)^\top(c-a(e))\ \ge\space
 \sum_{p,j}(H+2^jT_j)d_{pj}.                                   \qquad (4)
```

Fix $p$ and insert positions in increasing order. Write $`k=2^j`$, $`b=g_{pj}`$, $`x_0=\sum_{l\lt j}2^l g_{pl}`$, $`y_0=\sum_{l\lt j}2^lP_{plj}`$ and $`t_0=\sum_{l\lt j} L_l e_{pl}`$. The marginal constraints give $`y_0\ge0`$ and $`x_0-y_0\le(k-1)(1-b)`$. When the reference bit is zero, the left side gains $`(B_j-kt_0)b+L_jy_0\ge(H+kT_j)b`$. When it is one, the increment is

```math
 (kt_0+kL_j-B_j)(1-b)+L_j(y_0-x_0)\space
 \ \ge\ (kt_0+L_j-B_j)(1-b)\ \ge\ (H+kT_j)(1-b).
```

This proves (4) with no joint distribution assumption. Simply charging the square of an encoded integer via pair products could fail here. Three half-mass digits with every pair anticorrelated give formal second moment $`21/2`$ at mean $`7/2`$, below the tangent $`6(7/2)-9=12`$ at integer three.

## Paying for every other address

Charge $`Mh^2`$ on **both** signs of address $h$ in both copies. Let $`J(e)=2M\sum_i A_i(e)^2`$ and $`F(e)=f(e)+J(e)`$. Set the remaining bounds to zero on $`\lambda_0`$ and one on every output sign. Let $A$ denote total address cost and $`\Lambda=\sum_{j,\pm}\lambda_{j,\pm}`$. By expanding each square at $`A_i(e)`$, using integer spacing and the address moment equation,

```math
 A-J(e)\ \ge\ M E + 4M\sum_i A_i(e)A_i(g-e)\ \ge\ M E-C_1D.       \qquad (5)
```

For instance take $`C_1=4M\sum_i\|A_i\|_1^2`$ on the digit coefficients. Next, for some finite $`C_2`$ depending only on the rows,

```math
     2\langle W,p\rangle\le C_2(D+E)\qquad(p\in C).              \qquad (6)
```

To see this, replace each $`D_{ih}`$ in (3) by $`D_{i,A_i(e)}`$. At any word the change costs at most $`2K_0\max_{i,h}\|D_{ih}\|_1 E`$ using entrywise norm, since $`|b^Z_{ih}|\le K_0m^Z_{ih}`$. By the signed totals and (2) the two sums now give $`(a(e)^\top x)(z^\top y-c^\top x)`$. Replace $c$ by $`a(e)`$ here and in the register term. The cost is at most $`(2(2^r-1)+u(2^t-1))2^{t-1}D`$. What remains is $`w_{a(e)}(1,z)`$, scoring at most zero by integrality and $`\|z\|_1\le1`$ even on unused codes. Double the sum of the two constants for (6). Convexity covers arbitrary $p$. In particular the proof allows cancellation between different addresses, which may send $W$ far outside (1).

## A reference point and one simultaneous slack test

Use a scalar $`0\le l\le 1`$ and a vector $v$ with $`|v_j|\le1+l`$. Define a native point $`q(e,l,v)`$ supported only on the low register bit, its pairs with $x$, and its pairs with $y$. Give these entries $`-F(e)+t(e)^\top a(e)+l`$, $`t(e)/2`$ and $-v$ respectively. Then $`\langle W,q\rangle=F(e)+t(e)^\top(c-a(e))-l+v^\top z`$. In particular

```math
 \Delta=\Lambda+l-v^\top z\space
 =l\lambda_0+\sum_{j,\pm}(1+l\mp v_j)\lambda_{j,\pm}\ge0.
```

Write $`B=S(g,P)+A+\Lambda`$ for the combined bound. From (4)–(6),

```math
 B-\langle W,q(e,l,v)+2p\rangle\ \ge\ \Delta+(M-C_2)E\space
   +\sum_{p',j}(H-C_1-C_2+2^jT_j)d_{p'j}.                       \qquad (7)
```

Fix $`M=C_2+1`$. Write $`C_3`$ for the sum of absolute off-diagonal coefficients in the multilinear reduction of $J$ on bits. Fix $`H=C_1+C_2+C_3+1`$. This order is noncircular. The normal vectors, $`C_2`$ and addresses were fixed before selecting the bounds. No bit length or conditioning limit is used.

For each native point $b$, feasibility in hidden variables requires and suffices that $`B\ge\langle W,b\rangle`$ for every nonnegative combination with hidden component zero. This is the inequality form of Farkas' lemma. Equivalently eliminate one hidden coordinate at a time by comparing every lower to every upper bound, retaining rows with zero coefficient. Any contradiction gives such a combination. Tighten some bounds by a common $`\epsilon\gt0`$ to obtain simultaneous strictness on those rows if the surplus dominates $`\epsilon`$ times their total mass. Unit mass suffices by homogeneity.

For a **tested** price use its own digits $e$, put $l=1$ when $`\tau=\|z\|_1`$, zero otherwise, and $`v_j=(1+l)\,\mathrm{sgn}(z_j)`$, with zero at zero. These choices are held fixed when testing (7) against *arbitrary other* multipliers. The coefficients in $`\Delta`$ on labels outside the selected lambda support are at least one. Outside digit mass equals $D$. Outside pair mass is at most $`(t-1)D`$ by the one-marginals. Outside address mass equals $E$ for a nonzero test. Thus (7) pays at least $`1/t`$ times total outside mass. At price zero, $l=1$, $v=0$ give $`\Delta\ge1`$ while total mass is $`1+ut+u\binom{t}{2}+2s`$, so all rows can be strict. This proves simultaneous strict feasibility off $S(w)$ above $`q_*+2p`$ for every $`p\in C`$, where $`q_*=q(e,l,v)`$. It also applies above $`q_*+p`$ since $`0\in C`$.

On the prescribed combination the bound is $`\tau F(e)+\|z\|_1`$, attained at $`q_*`$ and $`q_*+p`$ for every $`p\in C_w`$. Hence the rows in $S(w)$ are tight on every optimizer preimage, by positivity, and each row outside is simultaneously strict at the indicated witnesses. In particular **any** nonnegative representation of the same lifted price has at least this bound, strictly more if it uses an outside row. This comparison extends to sums with nonzero hidden part formed on $S(w)$ by evaluating any alternative at the same lifted witness.

## A small lift of reference points

Taking the convex hull of all reference points would already give the witnesses. We can afford a larger reference polytope $`Q_0`$ with an explicit small lift. In each row tile use singleton bit probabilities $`\beta_i`$ and four nonnegative entries of a joint table for every pair of distinct digits in that tile, summing to one with the specified marginals. Here $i$ indexes flattened digits. Let $`\mathcal L`$ replace every bit by its mean and each product of distinct bits by the corresponding joint one-one probability after bit-square reduction. Apply it to the coordinates of $`q(e,l,v)`$, keeping $l,v$ as above. All required pairs lie within tiles by (2), and their use is affine. This defines $`Q_0`$ by projection with $`u(\log u)^{O(1)}`$ inequalities. It contains every pure reference point.

We claim $`Q_0+2C`$ still satisfies the positive projection inequalities. Average (7) over independent reference bits of means $`\beta_i`$ at fixed $l,v$ and fixed arbitrary multipliers. This is only a proof device. Relative to that average, $`\mathcal L`$ changes the score only through the intercept $`F(e)-t(e)^\top a(e)`$. For two bits the absolute change in the product is at most $`\beta_i(1-\beta_i)`$ for **either** endpoint $i$, by conditioning the pair on that bit and subtracting the two conditional means. It vanishes at deterministic marginals. This is at most the mean of $`|g_i-e_i|`$ since $`g_i\in[0,1]`$. The $J$ contribution is thus at most $`C_3\mathbb E D`$. For $`f-t^\top a`$ the coefficient of a pair $`l'\lt j`$ within one row is **exactly** $`-2^j L_{l'}`$ because $`2^{l'}L_j`$ cancels. Charge each such change to digit $j$ in that row, at most $`2^jT_j\mathbb E d_{p'j}`$ in total there. The reserved margins in (7) cover both changes. The feasibility criterion proves the claim without assuming consistency of all pair tables.

Finally bound every native coordinate by a common symmetric box chosen strictly larger than $`Q_0+2C`$ in every coordinate. Such a finite bound exists by compactness. Leave all hidden variables free apart from the row inequalities. The projection $R$ is now a polytope, with $`Q_0+2C\subseteq R`$. Every designated strict witness survives. The same primal witnesses handle arbitrary mixtures including the new box rows.

## Matching normal cones, and where the equality stops

Put $`Q=(Q_0+R)/2`$ using a product lift. Then

```math
 Q_0\subseteq Q\subseteq C+Q=(Q_0+2C+R)/2\subseteq R .
```

Every tested value is attained already by $`q_*\in Q_0`$. The chain restricts to the faces maximizing $w$. In particular $`Q_w`$ contains $`(q_*+R_w)/2`$, so the last three faces have the same affine hull. If another price maximizes on all of $`R_w`$, it maximizes on each smaller face in its corresponding polytope by inclusion. Conversely a price maximizing on $`Q_w`$ in $Q$ or on $`(C+Q)_w`$ in $`C+Q`$ maximizes on all of $`R_w`$ in $R$ by the summand $`R/2`$ in both. This proves normal cone equality. For any $`p\in C_w`$, $`q\in Q_w`$ the sum lies in $`R_w`$ by equality of supports. All optimizer directions along the prescribed winning translations survive.

More explicitly, $`N_R(R_w)`$ consists of the native prices from nonnegative combinations on $S(w)$ with hidden part zero. Indeed the strict witness permits any short step satisfying those active inequalities. Polarity of this finite system gives the assertion, or apply Farkas to the steps. For $`w\ne0`$ the total, marginal and difference equations on those labels force exactly (1) at the same $a$ with output signs restricted to those used, zero at omitted outputs and equality $`\tau=\|z\|_1`$ if the first row is omitted. The converse follows by the selected multipliers. At zero the normal cone is zero. The parallel space of the face is the projection of the common kernel of the active rows by the strict witness and tightness everywhere. Its annihilator consists of native prices whose pullbacks are in the active row span. Adding a large multiple of the chosen strictly positive representation to any such signed representation makes it nonnegative with hidden part still zero. Thus the annihilator equals the span of the stated cone. The normal description therefore includes the changes of direction space at ties. No nonzero retained-only price lies in its span, by the low register single and its pairs with $y$.

The positive lift prints at most

```math
 1+2u+2ut+4u\binom{t}{2}+4s\sqrt u+2\binom{m+1}{2}\space
      =o(u^{5/2})
```

inequalities and activates at most $`k=1+u+ut+u\binom{t}{2}+4s`$ throughout a tested face preimage. The product lift of $Q$ uses one copy of this system and the reference lift. Maximizing in the product maximizes separately in each factor. Thus even counting all reference rows as active proves both claimed rates. The two systems together fit $`u^3`$ for large $u$.

**Failure inside every tested face.** Choose two spare retained bits $i,j$ outside both banks, available since $`m-2u-r\ge u/2-r`$. Their single $i$ and pair $ij$ coordinates occur only in the box. Thus the projection of $`R_w`$ there is the full rectangle. The projection of $`C_w`$ is the triangle with vertices $`(0,0),(1,0),(1,1)`$. For prices $`v=(-1,0)`$ and $`v'=(0,1)`$ the rectangle support has zero subadditivity gap $`h(v)+h(v')-h(v+v')`$. The triangle has gap one. Gaps add under Minkowski sum and are nonnegative on every nonempty polytope. This disproves the projected summand claim even if the negative term can be redesigned separately on each face. It also rules out the global identity by exposure and projection. The common bounds and the complete normal cones at the specified faces have missed a constraint on **secondary** prices within them.
