# A single family of mixtures forces rank across groups of factors

**Supervisor result · convolution-dec31 · 1 January 2027.** Even a numerical table on [one fixed order array](2027-01-01-mixed-faces.md#the-numerical-requirement) at `a15027aa` forces a rank cost on both sides. If the positive width is subexponential in $n$, both sides need order $D$ independent changes that cannot be assembled from changes inside the prescribed groups. This happens at one mixture, simultaneously for exponentially many prescribed groups. The rank is visible on the smaller subset tests.

For actual lifts a consequence is that **a sufficiently small negative size times branchwidth forces exponentially many positive inequalities**, with exponent linear in $n$. This uses only a region where the target support is linear. For numerical tables the same restriction applies to representations of the negative offsets alone, including the positive factors restricted to a single common winning word if that word was included. A high branchwidth is compatible with low cost. The [unrestricted question](../../../../../OBLIGATIONS.md) stays open.

## Tables and spaces

Write $`D=n(n+1)/2`$, $`r=\lfloor n/12\rfloor`$, $`k=3r`$, and let $`\lambda`$ range over probability vectors on the $r$-subsets $A$ of $`[k]`$. Pure prices are denoted by $`\delta_A`$. Put
```math
       G_\lambda(V)=\sum_A \lambda_A g(|A\cap V|),
       \qquad g(j)=(j-1)(j-2)/2,\qquad V\subseteq[k].
```
Use an arbitrary nonempty finite column set $Z$. Let $`T_\lambda(z)\ge0`$ with minimum zero on $Z$ for every $`\lambda`$. Require only that differences between any two columns are affine in $`\lambda`$, with pure values of degree at most two in the membership bits of $A$. Take a fixed nonnegative factorization of width $b$,
```math
       G_\lambda(V)+T_\lambda(z)= c_\lambda\cdot f(V,z).             \qquad (1)
```
Call this the positive table. Also consider any nonnegative factorization $`T_\lambda(z)=d_\lambda\cdot j(z)`$ of width $a$, the negative table. The row coefficients can vary arbitrarily with $`\lambda`$. Columns stay fixed. Only (1) is needed to test a proposed representation of $T$.

The physical case has $Z$ the vertices of $Q$ and $`T_\lambda(z)=h_Q(u)-u(z)`$ at $`u=\sum_A\lambda_A u_A`$ with the [prescribed ambient extensions](2027-01-01-paired-stars.md#padded-prices). Those extensions give the required degree on **all** directions. An exact pair $`R=C_n+Q`$ on all signed prices with all ties gives (1) and the negative table by supporting multipliers on the two real affine lifts. Use any fixed preimages. Charge both lifts, with free equations, unbounded fibers allowed, compact images and full redesign.

On either side let $L$ be a linear space on the factor coordinates containing all differences of its column vectors. For every $`v\in L`$ require that its reading $`\ell_v(\lambda)`$ by that side's row coefficients is affine in $`\lambda`$, quadratic or lower at the pure prices. One may always take the span of differences. In a lift one can instead take the full direction space of feasible slacks. The output factors through slacks because a displacement annihilated by all slack and equation rows gives a line and so has zero output. The support certificate on differences reads minus the price on the output displacement. This verifies both conditions even in the presence of redundant rows.

For a partition $`\mathcal B`$ of the $N$ coordinates, denote by $`L_J`$ the subspace supported on $J$. Use the [PAIR convention](../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-pair/partition.md#1-the-charge-and-the-finite-alternative) at `d5fa0be8`,
```math
             \kappa(L,\mathcal B)=\dim L-\sum_{J\in\mathcal B}\dim L_J.  \qquad (2)
```
It measures directions modulo moves confined to individual parts. The branchwidth $w(L)$ minimizes the largest two-part charge at an edge cut of a tree with these coordinates as leaves and all internal degrees three. Use zero for at most one leaf.

## Simultaneous statement

Use sufficiently large $k$. List any partitions on the two sides with at most $M$ parts in total, counted across the list. Require
```math
    |J|\le H=\lfloor k^2/8\rfloor,\qquad
    \log_2(2M)\le k/2^{52},\qquad t=\lfloor k/2^{52}\rfloor .
```
A side can be omitted. One may include multiple choices of factorization and admissible $L$ for these same tables, counting all listed parts. Fix $b$ from any one witness to (1). There is one mixture $`\lambda_0`$ and, for each listed representation, a set $I$ of coordinates positive somewhere among selected zero columns there. Let $`p_t=t(t+1)/2`$, $`s=1+\lfloor\log_{3/2}b\rfloor`$. For every listed partition,
```math
 \begin{aligned}
 \kappa(L,\mathcal B)&\ge\kappa(L_I,\mathcal B),\\[0pt]
 \kappa(L_I,\mathcal B)&\ge
 \begin{cases}
 p_t &\text{on the positive table},\\[0pt]
 p_t-t(3+2^{42}(s+1)) &\text{on the negative table}.
 \end{cases}                                                       \qquad (3)
 \end{aligned}
```
The same bounds hold for the ranks of particular readings on differences of the selected columns themselves. We exhibit the readings below. In the positive lift even one fixed negative point suffices for the positive rank. On either side the charge bounds persist on the full preimage of the winning face since the slack coordinates used here are available there.

**Consequences.** There are absolute $`c,\delta\gt0`$ such that, for all sufficiently large $n$,
```math
 \begin{aligned}
     b\lt 2^{\delta n}\quad\Longrightarrow\quad
       b\,w(L_+)\ge cD^2,\qquad a\,w(L_-)\ge cD^2.                   \qquad (4)
 \end{aligned}
```
The second bound applies to **any** representation of $T$ as above. In particular include the [common word](2027-01-01-witness-vertices.md#checking-the-condition-on-the-two-part-face) with mode one and all other free bits zero as an additional positive column family indexed by $z$. Its target deficit is identically zero, so restricting the positive factorization to it gives a representation of $T$ with $b$ slots. Thus $`b w(L_{\rm word})\ge cD^2`$ even on the span of differences at this fixed word. The word is additional to the $`x_2=1`$ columns in (1). No such extra column is required for the other conclusions.

## Proof

### Why the selected rows have no local reading

Fix a linear choice of coefficients representing the degree-two pure values of each $`\ell_v`$ as in [equation (1) of the mixture test](2027-01-01-mixed-faces.md#the-numerical-requirement). A basis of $L$ suffices. Apply the simultaneous choice in [equations (3)–(8)](2027-01-01-mixed-faces.md#one-restriction-with-the-order-of-choices-explicit) to the images of all $`L_J`$ in the pair coefficients. Their codimensions are at least $`\binom k2-H\ge k^2/32`$. We use its linear conclusion before imposing any edge condition. For the selected individual tight masks $`\mathcal A`$ and padded prices $`w_{D_B}`$ on the shattered $t$ positions,
```math
   v\in L_J,\quad \ell_v(\delta_A)=0\ (A\in\mathcal A)
       \quad\Longrightarrow\quad \ell_v(w_{D_B})=0\ (B\subseteq[t]).    \qquad (5)
```
Here and below use the weights defining each price as arguments. Indeed (5) follows from the filler exchanges and vanishing symmetric form in that proof, which use only the linear reading and membership in a listed space. This works for all directions in those parts, even when there are infinitely many.

Choose $`\lambda_0`$ with all weights on $`\mathcal A`$ positive and all other weights zero. Choose it generically inside that simplex so the minimizing list $`Z_0`$ of $T$ is constant in a relative neighborhood. This uses only finitely many affine differences. Let $`V_Y`$ be the chosen word for $`Y\subseteq[t]`$. All these words have zero loss on $`\mathcal A`$. Take the positive coordinates used by the columns $`f(V_Y,z)`$ for all $Y$ and $`z\in Z_0`$, or by $`j(z)`$ for $`z\in Z_0`$ on the negative side, to form $I$.

Every corresponding row coefficient on $I$ vanishes throughout this relative neighborhood, since the chosen columns remain zero entries and all factors are nonnegative. Hence for every $`v\in L_I`$, its affine reading vanishes at every $`\delta_A`$ in (5). The coefficients individually need not be affine. Nor need a chosen $z$ still minimize at $`\delta_A`$. For example the two costs $`\max(0,1-2x)`$ and $`\max(0,2x-1)`$ have affine difference. At $`x=1/2`$ both vanish but the difference does not vanish identically. The neighborhood condition matters.

Set $`\lambda'_B=(1-\epsilon)\lambda_0+\epsilon w_{D_B}`$ using one sufficiently small positive $`\epsilon`$. On the convex hull of these new weights every minimizer remains in $`Z_0`$, by strict gaps to the other columns. The positive target contribution at $`V_Y`$ is exactly $`\epsilon g(|B\cap Y|)`$. For any $v$ in either space form the reading
```math
            B\longmapsto\ell_v(\lambda'_B).
```
It is quadratic on the **whole** subset cube by the padding calculation. Denote its unique singles and distinct pair coefficients together by $`P(v)`$, dropping the constant. Equation (5) gives $`P(v)=0`$ on each $`L_I\cap L_J`$. Consequently
```math
          \dim P(L_I)\le\kappa(L_I,\mathcal B)\le\kappa(L,\mathcal B).  \qquad (6)
```
For the second inequality a sum of disjointly supported moves vanishing off $I$ already vanishes there part by part, giving an injection of the corresponding quotient spaces. More generally this proves monotonicity for nested coordinate restrictions. The physical slack direction space on a full exposed preimage is precisely the restriction retaining coordinates positive somewhere there. A small two-sided step from a relative interior slack vector proves the reverse inclusion, as in PAIR's proof.


### What survives on each side

On the positive side fix any $`z\in Z_0`$. Subtract the column for $`V_\varnothing`$ from the column for $`V_Y`$, keeping $z$ fixed. This difference belongs to $`L_I`$. Its reading is
```math
   \epsilon\big(g(|B\cap Y|)-1\big),\qquad g(j)=1-j+\binom j2.
```
Thus $P$ reads minus the singles and plus the pairs of the word $Y$, scaled by $`\epsilon`$. Singletons give every single coordinate. Doubletons then supply the pair coordinates. This proves rank $`p_t`$.

For the negative side fix $`z_0\in Z_0`$. Let $`r_0`$ be the rank of $P$ on the span of the differences $`j(z)-j(z_0)`$ for $`z\in Z_0`$. These are supported on $I$. Put $`u=3\lfloor t/3\rfloor`$. Use only subsets $B$ of size $u/3$ from the first $u$ positions, with $Y$ zero on the remaining positions. Keep the entire convex hull of these new prices. The case $u=0$ is immediate from $`p_t\le 3t`$.

For each $`z\in Z_0`$ take the coefficient vector, **including the constant**, of the quadratic function
```math
          B\longmapsto T_{\lambda'_B}(z)-T_{\lambda'_B}(z_0)
```
on all subsets of the first $u$ positions. Take the convex hull of these vectors. Give it the price minus evaluation at $B$. For arbitrary mixtures, maximizing on these vectors is exactly minimizing $T$ on the corresponding columns, ties included. This follows from affinity of the differences and exclusion of outside columns. Pair readings of all edge directions lie in a space of dimension at most $`r_0`$ by restriction of the coefficients. This step needs no affine description of the columns themselves as geometric points of a prescribed body.

If
```math
       \binom u2-r_0\ge4u\,2^{40}(s+1),
```
apply [the same restriction (3)](2027-01-01-mixed-faces.md#one-restriction-with-the-order-of-choices-explicit) a second time with input $u$, output $s$ and one space. Use minus evaluation alongside the weights $`\lambda'_B`$ in a direct sum, placing the coefficient polytope in the first summand. The target losses are still a common positive multiple of $g$ on the new masks. The restriction supplies a common maximizing face on all its new tests. Any generating vector there gives a **single** minimizing column $z$ for the entire new subset cube. At this column (1) covers all disjoint entries while avoiding every singleton hit. The [checked Kaibel–Weltge rectangle count](../tickets/cv-check-target/review.md) at `495474b1` gives $`b\ge(3/2)^s`$, impossible by the definition of $s$. Since $`p_t-\binom u2\le3t`$, this proves the negative bound in (3), including its assertion on the selected differences.

### Trees and budgets

Choose $`\delta`$ sufficiently small. Then $`b\lt 2^{\delta n}`$ makes the second lower bound in (3) at least $`p_t/2`$, of order $D$. We can list one partition with up to $`2^{\delta n}`$ parts. On the positive side $N=b$. On the negative side first suppose $`N=a\le2^{\delta n}`$.

Apply the [tree grouping argument](../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-pair/partition.md#5-from-physical-groups-to-a-width-product). Subdivide an edge of a minimizing tree to root it. While more than $H$ coordinates remain, remove a deepest subtree with more than $H/2$ remaining leaves. Its two children contain at most $H/2$ each. This takes at most $2N/H$ cuts. Each split increases (2) by the two-part charge of that split on the remaining coordinate restriction. By (6) this costs at most the original edge charge. Hence $`2Nw(L)/H\ge p_t/2`$, proving (4). A partition with no split would already contradict (3).

For larger $a$ any positive integer width suffices. If $`w(L_-)=0`$, every singleton cut splits the space as a direct sum. Thus $`L_-`$ is a coordinate space, also true for zero or one coordinate. Choose a minimizing column at the uniform mixture of all pure prices. On each coordinate in this space the row coefficient itself is a nonnegative affine function. If that column has positive entry there, the coefficient vanishes at the uniform mixture and hence everywhere. If the entry is zero, no column can do better on that coordinate. Outside the space the columns are identical. The chosen column therefore minimizes everywhere. Already the pure masks shatter $r$ positions by padding among the other $2r$, with word bits there zero. As above this forces $`b\ge(3/2)^r`$, again impossible. This finishes (4).

## Comparison and limits

* [PAIR](../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-pair/result.md) at `d5fa0be8` already gives the two width products at polynomial cost and a positive exponent of order $`n/\log^2 n`$ for small negative product and polynomial negative cost. [EXTRACT](../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/joint.md) at `2793c721` treats overlapping motions and near-full dimension. The stronger [GEOMETRY selection](../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-geometry/selection.md) at `fbddb384` also permits two successive linear-size restrictions with unrestricted prices. The distinction here is retaining a **single prescribed region of linear target support**, even just numerical factorizations, with a linear exponent and no cap on the negative budget.
* Dropping mixtures breaks the test. The [complete pure table](2027-01-01-complete-columns.md) at `4da9a12d` has counting-order cost even with all orders, using the stated Goemans and AKS inputs. For its product $`Z_0`$, keep the inequalities for each lifted polygon together on a tree. Each block has $`O(\log n)`$ rows. Cuts between blocks have zero charge and cuts inside one have at most its size. Thus $`a w_Q=o(D^2)`$ while that pure table still has $`b=O(D\log D)`$.
* [PAIR's interval control](../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-pair/intervals.md) at `a4ac09f9` uses the external odd-component premise for a different target with linear total cost and large products in every polynomial redesign. The products in (4) cannot be charged as additional inequalities without a further argument specific to this target.

## Verification

[Replay](mixed_cuts.py) with `python3 -B mixed_cuts.py --lean` uses [MixedCuts.lean](MixedCuts.lean) and four declarations from [Crossing.lean](../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-pair/Crossing.lean) pinned at `e3d4680005456b29e9ae5a303443d2be76fe344a`. Six new statements cover zero readings, the affine step, the restricted rank inequality, both coefficient contrasts and the final dimension loss. Lean 4.19.0 passed at trust zero with standard axioms. Finite tests covered 510 words, 3,586 single and 11,260 pair contrasts, 900 contact checks plus the isolated tie, 8,064 mask and cut combinations and 2,060 rounding cases. The restrictions, geometric application and asymptotic deductions are hand arguments. Independent verification is incomplete and priority is open.
