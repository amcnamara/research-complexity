# A common set of tests forces the profitable prices out of many subspaces

**MATRIX · Structural lower bound · Author candidate.** In a hypothetical subcubic joint factorization, the signed splits can be required to pass a fixed collection of extra linear tests. Even then, no polynomial list of half-dimensional price spaces covers their profitable directions. One list of tests works against all proposed covers. After a cover is named, one signed block pattern forces a positive total gap with **every contributing price** separated from every space in the cover.

This rules out localizing the obstruction to a short list of low-dimensional price spaces across the full family of challenges. It allows the same physical inequalities to be involved in every split. The cubic bound remains open.

## 1. Quantifiers and budget

Use the [fixed-body model and notation](https://github.com/amcnamara/research-complexity/blob/2e0e3bb79a2d9d2a30f2587aa1bfab475074c40a/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-matrix/proof.md) of (1)–(4). In particular $`U[s_j\mid t_{xj}]`$ factors all the joint slacks, with $r$ physical factor positions and arbitrary real data. The price set includes the required facets. Extra prices in this argument can be included before factoring. If absent, use nonnegative combinations of the $R$ facet rows as in Section 1 of the opening proof. The same combinations give the correct two support readings at every extra price.

Write $`u_w`$ for row $w$ of $U$ and $`L=\mathrm{span}\{u_w\}\subseteq\mathbb R^r`$. Define for $`v\in L`$ linear readings $`P(v)`$, $`a_C(v)`$, $`a_Q(v)`$ by sending $`u_w`$ to $`w,h_C(w),h_Q(w)`$, respectively. These are well-defined. A row dependence annihilates $`H(0)`$ and the differences $`H(0)-H(p(x))`$, which recover the price by spanning, and then annihilates the support of $Q$ by evaluating on any $`S_j`$. Put

```math
 \ell_y(v)=a_C(v)-P(v)\cdot y,\qquad
 \ell_{p(x)}(v)=v\cdot(t_{xj}-s_j).
```

The slacks $`\ell_y(u_w)`$ are nonnegative for $`y\in C=C_n`$. On $`L\cap\mathbb R_+^r`$ a negative $`\ell_y(v)`$ is possible. Call the ray of such a vector **defective** if this happens for any $`y\in C`$. By the complete translated block,

```math
 v\cdot s_j\ge -\ell_y(v)\quad\text{for every }j,\ y\in C.               \qquad (8)
```

Thus a defective vector meets every translation support. Its positive coordinates cannot be contained in those of any single $`u_w`$, since one maximizing $j$ has $`u_w\cdot s_j=0`$.

Use the parameters of [the signed block estimates](frames.md). In particular

```math
 k\ge2048\log_2 D,\quad n\ge C_0 k^9/\mu^2,\quad
 0\lt\mu\le1,\quad M=\lfloor2^{k/64}\rfloor,\quad
 p=k+1,\quad l=2\lfloor(n+1)/(2p)\rfloor,\quad d=\binom{pl}2.
```

Take $`C_0`$ sufficiently large. In this argument $M$ denotes the list budget, distinct from the joint matrix in the opening proof. The larger parameter $k$ here pays for the whole list of tests below. The opening panel test is unchanged. Use spins $`s_0,\ldots,s_n`$ and $`x_i=(1-s_0s_i)/2`$. The off-diagonal pair moments are affine coordinates on $C$, since $`s_i s_j=1-2x_i-2x_j+4x_ix_j`$ for nonzero distinct labels. Read a matrix on the first $`pl`$ labels as a moment matrix with omitted signs independently fair. Denote the resulting price on changes of these retained moments by $`P_0(v)\in E`$, in the Frobenius metric. Thus $`\ell_{S+Z}(v)=\ell_S(v)-\langle P_0(v),Z\rangle`$ for zero-diagonal $Z$. Here moment subscripts on $\ell$ mean the corresponding point in the original display.

**Claim.** For all sufficiently large sizes, fix the following in order.

1. Independently of the bodies, take the finite list of moment points in Section 2. For each impose the test $`\ell_y(v)\ge0`$ on signed row combinations. Use the same list on every factorization.
2. In **any** joint factorization form the cone $K$ inside $`L\cap\mathbb R_+^r`$ satisfying those tests. Allow any further finite list of linear inequalities $`g_j(v)\ge0`$ valid on the given rows, whose matrix $`(g_j(u_w))_{w,j}`$ has nonnegative rank at most $s$. Include them in $K$. Suppose $`r+s\le M`$.
3. Choose any list of at most $M$ subspaces of $E$ of dimension at most $`(1-\mu)d`$ each. They may depend on the entire cone.

Then for **one** frame in the fixed list let $`\bar u`$ be the uniform mean of its rows (7), indexed by the nonempty subsets of $`[k]`$. There is a decomposition into at most $`\dim L\le r`$ nonzero vectors on extreme rays of $K$ such that

```math
 \bar u=\sum_b v_b,\qquad
 \sum_b G(v_b)\gt\frac{1}{4l},\qquad
 G(v)=\max\{0,\max_{B\subseteq[k]}(-\ell_{S_B}(v))\}.                 \qquad (9)
```

Every summand with $`G(v_b)\gt0`$ has $`P_0(v_b)\ne0`$ and satisfies

```math
 \mathrm{dist}(P_0(v_b),P_j)\ \ge \tfrac14\sqrt\mu\,\|P_0(v_b)\|_F\quad\text{for every listed space }P_j.     \qquad (10)
```

The vectors in (9) are in the **original** $r$ coordinates. The word “extreme” applies to the cone **after** the tests. Intersecting with additional halfspaces can create new extreme rays.

For example $`\mu=1/2`$ and $`k=\lfloor c n^{1/9}\rfloor`$ for a sufficiently small absolute $c$ give $`M=2^{\Omega(n^{1/9})}`$. Taking $`\mu=n^{-1/4}`$ and $`k=\lfloor c n^{1/18}\rfloor`$ instead allows spaces of dimension $`D-o(D)`$. On the sequence at issue $`r\le a+b=o(D^{3/2})`$ is eventually within either budget, including after any replacement of subcubic cost. No use of a common tuple between replacements is made.

## 2. Paying for all the extra tests

Use the $`T=O(Md^2\log(2d/\mu))`$ frames in (5). In each, include the balanced point $`S_0`$. In the tangent space $`T_A`$ take a finite unit-vector net of Euclidean radius one. For each net point $z$ include $`S_*+R_* z`$. These are genuine moment matrices by (6), which also supplies the **double** radius. Their tests imply

```math
 \ell_{S_*}(v)\ge (R_*/2)\|\Pi_{T_A}P_0(v)\|_F\qquad(v\in K),         \qquad (11)
```

by taking a net point with inner product at least one half against the unit projection. When the projection vanishes any net point works.

The net can have exponentially many points. Its **entire slack matrix** on the true rows has nonnegative rank at most
$`2+d(2\lceil\sqrt d\rceil+1)`$ per frame. In orthonormal tangent coordinates set $`b_w=\ell_{S_*}(u_w)`$. By (6), $`b_w\ge2R_*\|\Pi_{T_A}P_0(u_w)\|`$. If $`b_w=0`$ the whole row vanishes. Otherwise divide by $`b_w`$. The entries become $`1-g_w\cdot z/2`$ with $`\|g_w\|\le1`$.

Round each coordinate of $`g_w`$ to the neighboring multiples of $`1/\lceil\sqrt d\rceil`$ in $`[-1,1]`$ with convex weights preserving its mean. Every resulting vector $h$ has norm at most two. Use

```math
 1-\tfrac12 h\cdot z=
 \frac{4-\|h\|^2}{8}+\frac{1-\|z\|^2}{2}
      +\sum_i \frac{(h_i-2z_i)^2}{8}.                                \qquad (12)
```

The first two terms use one product each. In each coordinate the last term has one nonnegative product per possible level of $`h_i`$, using its indicator and the corresponding square. Average with the row weights and restore the scale. The balanced point costs at most one further slot. Altogether the analytical tests cost at most

```math
 t=T(3+d(2\lceil\sqrt d\rceil+1))=O(MD^{7/2}\log D).
```

Here $`\log(2d/\mu)=O(\log D)`$ by the size assumption. This is a cost in a rank contradiction. The claim makes no assertion that $t$ is subcubic. If more prices are formed by the stipulated facet combinations, all these slack evaluations, and those of the further tests, transform by the same nonnegative row combinations. Thus both rank caps hold there too.

## 3. One decomposition carries a positive total gap

Fix any frame. Use one representative $e$ per extreme ray of the pointed polyhedral cone $K$. They generate $K$. Maximize $`\sum_e \lambda_e G(e)`$ over $`\sum_e \lambda_e e=\bar u`$, $`\lambda_e\ge0`$. This is feasible and compact since the rays have nonnegative coordinates and can be normalized to coordinate sum one. An optimal solution with independent positive-support rays exists by eliminating linear dependencies. The LP dual minimizes $`d'(\bar u)`$ over linear functionals on $L$ satisfying $`d'(e)\ge G(e)`$ on every ray. Equivalently

```math
 d'\ge0,\qquad d'+\ell_{S_B}\ge0\quad\text{on } K\text{ for every }B .
```

If the maximum were at most $`1/(4l)`$, take a dual optimum. By finite conic duality on $L$, each $`d'+\ell_{S_B}`$ is a nonnegative combination of the $r$ coordinate readings and all the test functionals. Evaluating on the frame rows gives a nonnegative factorization of the table with entries $`d'(u_w)+\ell_{S_B}(u_w)`$ of width at most $`r+s+t`$. This uses the rank bounds on **all** tests before combining them.

At least half of the nonempty rows have $`l d'(u_w)\le1/2`$ by the mean bound. These rows shatter $`h=\lfloor k/3\rfloor`$ labels, since

```math
 \sum_{i\lt h}\binom ki\le (3/2)^k2^{k/3}\lt(2^k-1)/2
```

eventually. Restrict to one row per nonempty trace and all columns on those labels. By (7), multiplying by $l$ gives the disjoint and single-hit levels with one common shift per row between zero and $`1/2+1/(2p)\le1`$. [The reviewed one-product completion](https://github.com/amcnamara/research-complexity/blob/b1bf8cbb3f80c021e0587c32aba64319b0f11f85/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-check/review.md#2-sufficient-extraction-confirmed) and [Braun–Pokutta, ECCC TR13-056 revision 5, Theorem 4.4](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=14) now force

```math
 r+s+t+1\ge 2^{h/16}\ge 2^{k/48-1}.
```

But $`r+s\le 2^{k/64}`$ and $`t=O(2^{k/64} D^{7/2}\log D)`$, with $`k\ge2048\log_2D`$. The ratio of the left side to $`2^{k/48-1}`$ tends to zero since $`2^{k/192}`$ dominates $`D^{7/2}\log D`$. This proves (9).

The connection to the signed dual is exact. Each $`v_b=U^\top f_b`$ for signed row weights. Their sum is the lift of the law, and adding the discrepancy to one $`f_b`$ restores the law exactly without changing any readings, as in (3). The balanced point has zero slack on all these rows and its reading is nonnegative on $K$. Thus $`\ell_{S_0}(v_b)=0`$ individually. Assign each contributing term to a maximizing column in (9), and the others to $`S_0`$. This gives the stated gap as a signed objective on the mixed points. In fact (8) with the selected points gives

```math
 a_Q(\bar u)-\sum_b h_Q(P(v_b))=\sum_b \min_j v_b\cdot s_j\ \ge\ \sum_b G(v_b)\gt 1/(4l).
```

Here $`a_Q(\bar u)`$ is the average support of $Q$ on the chosen rows. This inequality accounts for the affine constants in the new scores via $`\ell_{S_0}(v_b)=0`$. It requires no common maximizing word at the origin.

## 4. Why every contributing price escapes

Use (5) with the proposed list to choose the frame. Let $`v\in K`$ have $`G(v)\gt0`$ and write $`q=P_0(v)`$. For a witnessing $B$, (11) gives

```math
 (R_*/2)\|\Pi_{T_A} q\|\le \ell_{S_*}(v)
 \lt\langle q,S_B-S_*\rangle
 \le (2p/l)\|q\|.
```

In particular $`q\ne0`$. Since $`R_*=1/(8000 p^2\sqrt l)`$, increasing $`C_0`$ ensures $`2p/l\le R_*\sqrt\mu/32`$ by the size hypothesis. The tangent part therefore has norm below $`\sqrt\mu\,\|q\|/16`$. Apply (5) to the perpendicular part and subtract the tangent norm by the triangle inequality. This gives (10). The choice of frame precedes the ray decomposition.

## 5. Physical scope and verification

For any $M$ subsets of the original factor positions whose supported vectors in $L$ each have price image of dimension at most $`(1-\mu)d`$, use those images as the proposed spaces. One frame then forces **every contributing term** of (9) outside **every** one of the subsets. This also holds after any choice of further valid tests within the rank budget. In particular, after discarding directions in $`M-1`$ such spaces the remaining defective prices still span more than $`(1-\mu)d`$ dimensions. Otherwise append their span as the last space. Those directions all come from the same original $L$.

**First gap.** An entire bank of $`O(D)`$ physical positions can already have projected dimension $d$. Neither (8) nor (10) makes the supporting sets of different decompositions disjoint. A claim that subcubic width forces all such directions into a short list of small spaces would finish the lower bound. The missing implication concerns the geometry of the original factor positions, including after replacing the lifts. Counting the new rays would charge intersections created by the tests themselves.

The [localized selector obstruction](https://github.com/amcnamara/research-complexity/blob/e56f70aaa9361bd97f44c40083a4b5fa7a625ded/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-red/localization.md) concerns the original selector rows. Here the challenges use signed blocks and mixtures on the full display. The theorem makes no claim about sparse sublists or a common violation chosen before redesign. Separate factor blocks are allowed. The same argument applies after the padding $`(Q+R,2R)`$ at cost at most $`a+2b`$ with fresh witnesses. The rank contradiction uses only the linear readings and their true row values. The complete translated columns enter (8). The argument therefore cannot by itself price the extra compatibility in the full matrix.

### Exactly where the joint columns enter

As an adverse test, discard all right factors and retain only the given pairs $`(w,h_C(w))`$ on the finite price set, including the challenged rows. These data admit the nonnegative row array $`(w^+,w^-,h_C(w))`$ in $`2D+1`$ coordinates, since $`0\in C`$. The price and the supplied support are linear readings. The proofs of (9) and (10) in Sections 2–4 apply to this array, even with the quantified further tests. The split and separation conclusions by themselves are therefore consistent with linear dimension. This observation takes the support column as input and supplies neither block of the joint factorization.

The cost question returns exactly at **universal** translation compatibility. For a given row array with the linear readings and actual nonnegative $`s_j`$ for the first block, (8) on **all** of $`L\cap\mathbb R_+^r`$ is equivalent to the existence of the whole translated block with that same left factor. Indeed the restriction of $`v\mapsto v\cdot s_j+\ell_{p(x)}(v)`$ is then a nonnegative combination of the coordinate functionals on $L$ by Farkas' lemma. Evaluating on the given rows gives the required column. Conversely each such column implies (8) by mixing words. Testing just the selected summands of (9) leaves the rest of this cone unchecked.

[Checks, sources and formal scope](verification.md) are separate from the [reviewed opening calculation](proof.md).
