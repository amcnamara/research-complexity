# The rank needed to change backward coefficients

**Signed circuit claim, author proof.** Fix a real signed affine and binary maximum graph for correlation support, with any depth, reuse, biases and input skips. Work with exact support on all real prices, or take the homogeneous recession graph first for a fixed global absolute error. Normalize to positive parts as below. An internal coefficient vector for a gradient difference is called a lift here if the raw input rows map it to that difference. A linear section chooses such lifts linearly once for all differences.

Take $m$ selectors, $m$ left labels and $q=m$ right labels. Suppose the graph has $`G=O(m^2\log m)`$ physical maxima. For **any fixed linear section**, on almost every test in each row below, the matrix of actual backward differences for the indicated pairs differs from its prescribed lifts by at least the indicated rank. This holds for **all choices** of realizing open patches and incident continuations, even if these are chosen after the section. Each column of the correction lies in the kernel of the **same full** raw gradient map.

| Distribution of order tests | Lower bound on correction rank |
|---|---|
| A uniform permutation matrix repeated at every right label | $`(1/2-o(1))m`$ |
| A uniform binary matrix repeated at every right label | $`(1-o(1))m`$ |
| Independent alternating orders of left and right labels at each selector | $`(1-o(1))m^2`$ |

The first statement holds simultaneously on exponentially many overlapping squares of comparable size. Below, all small exceptional fractions are quantitative. A separate argument treats *arbitrary* fixed lifts for individual matched addresses. Without linearity these may violate rectangle identities. We price both that violation and the rank of the change on the matching.

The bounds are necessary alternatives to higher gate cost. No small correction rank is assumed for the unrestricted model. Different columns or slices may use the same kernel directions and the same physical gates.

## 1. Fixed coefficients and varying executions

Use the [two-slot identity](../ordered-residuals/residuals.md#signed-pairing-and-triangular-coupling) at `5c656217e2a859aea5b65923c7c8701a2c3900ef`. Here are the details, including how the linear section enters. Use $t$ selectors $y$, $p$ left bits $x$, and $q$ right bits $z$. At selector $i$ take any total order of the two payload groups. The matrix $`A^j`$ has entry one at $i,a$ exactly when $a$ precedes right label $j$ there. With $`X\in(l,u)^{p\times q}`$, $`0\lt l\lt u`$ and $`P\gt pqu`$, put

```math
(M_A X)_{ij}=\sum_a A^j_{ia} X_{aj},\qquad b^A_{ia}=\sum_j(1-A^j_{ia})X_{aj}.
```

The price $`w_A(X)`$ scores a word by

```math
P(1-(\sum_i y_i-1)^2)+\sum_{aj} X_{aj} x_a z_j-\sum_i y_i\left(\sum_a b^A_{ia}x_a+\sum_j (M_A X)_{ij} z_j\right).
```

At one selector the loss from $P$ charges a cross pair when only its later endpoint is selected. Thus all prefixes win. Other selector counts lose. We keep every additional winner. Use the two vertices immediately before and through right bit $j$ at selector $i$. Their difference, through minus before, has a right singleton, the selector-right coordinate, the preceding left-right entries, and all preceding right-right entries incident on $j$. In the **repeated** test $`A^j=A`$, one may use $j$ first among the rights for its own pair. It suffices that both endpoints win. The other right bits are then all absent from that difference.

Let $`W_A`$ be the linear variation of the price in $X$. Collect all affine wires after rewriting each maximum by a positive part. For input $w$, fixed raw rows $L$, strictly lower triangular $N$, constants $b,c$ and affine output term, the gaps and positive parts obey

```math
s=Lw+b+Nh,\qquad h=[s]_+,\qquad f(w)=\mathrm{affine}(w)+c^\top h .
```

Here $L$ has one row per physical maximum. Any direction annihilated by $L$ gives zero support width by translation along that line. The correlation hull is full dimensional by evaluation at the empty, singleton and doubleton words. Thus $`L^\top`$ has a linear right inverse. Fix **any** such section $S$.

For each tuple use any nonempty open weight patch with a constant ternary record. Such patches exist by the finitely many branch hyperplanes. Let $H_A$ and $D_A$ be the variations in $X$ of $h$ and $s$. In the $a=2G$ positions put

```math
U_A=\begin{pmatrix}H_A\\[0pt]H_A-D_A\end{pmatrix},\qquad B=\begin{pmatrix}N^\top-I\\[0pt]I\end{pmatrix},\qquad B^\top U_A=-LW_A .
```

Indeed $`D_A=LW_A+NH_A`$. The active set $`I_A`$ takes the first position on a positive gap, the second on a negative gap and neither at a persistent tie. Rows of $`U_A`$ outside it vanish. One may even restrict $`I_A`$ to the nonzero rows of $`U_A`$.

A continuation with winning-slot word $`\sigma`$ has backward coefficients $`\delta=\mathrm{diag}(\sigma)(c+N^\top\delta)`$. Its gradient is the direct output row plus $`L^\top\delta`$. At each tested pair take actual ambient open continuations to the two endpoints, using a small generic perturbation exposing each vertex. They exist because the finite losing gaps and all strict comparisons persist for sufficiently small steps. This also works if the graph has an identically tied slot on the resulting open cell. Make a single consistent choice at each such label. Write $`Q_A`$ for the matrix whose columns are these differences of backward coefficients, and $`P_A`$ for the matrix of actual vertex differences. Then

```math
L^\top Q_A=P_A,\qquad (B Q_A)_{I_A}=0 .
```

Both continuations pass a strictly positive gap, so their difference of coefficients there equals the corresponding row of $`N^\top Q_A`$. Neither passes a strictly negative gap. No assumption on the backward signal at a tie is necessary.

In particular, the following rank depends on the active positions and fixed section alone. Call it $`d_A`$.

```math
d_A=\mathrm{rank}\,(B S P_A)_{I_A}\le\mathrm{rank}\,(Q_A-S P_A),\qquad L^\top(Q_A-S P_A)=0. \qquad (1)
```

## 2. One list of rows that must span many graphs

For $`D\in\mathbb R^{p\times q}`$, $`C\in\mathbb R^{t\times q}`$ and $`Z\in\mathbb R^{\binom q2}`$, let $`F(D,C,Z)`$ put these arrays in the left-right, selector-right and right-right coordinates respectively. Set the right singles to the column sums of $C$ and all remaining coordinates to zero. Then

```math
\langle F(D,C,Z), W_A X\rangle=\langle D,X\rangle-\langle C,M_A X\rangle .
```

Write each of the $a$ rows of $BSF$ as a linear functional

```math
(D,C,Z)\longmapsto-\langle D_r,D\rangle+\langle C_r,C\rangle+\langle Z_r,Z\rangle .
```

This is **one list**, irrespective of $A$. Denote the span of its triples on $`I_A`$ by $`\mathcal H_A`$. Since $`(BSF)^\top U_A=-F^\top W_A`$, this span contains

```math
\{(X,M_A X,0): X\in\mathbb R^{p\times q}\}. \qquad (2)
```

Each column of $P_A$ is $`F(M_A^\top e_{ij},e_{ij},Z^A_{ij})`$, with the actual right-right entries in $`Z^A_{ij}`$. Thus $d_A$ is the dimension of the image on $`\mathcal H_A`$ of the map

```math
(D_r,C_r,Z_r)\longmapsto C_r-M_A D_r+(\langle Z_r,Z^A_{ij}\rangle)_{ij}. \qquad (3)
```

Restrict the span to triples with last entry zero. It contains the graph (2) and has dimension at most $`pq+d_A`$, since the kernel of (3) on that restriction is exactly (2). This restriction is on the **span**, after the rows have been selected. Deleting unused coordinates from the actual gradient differences in (1) would need separate justification.

For repeated tests use $Z=0$ from the outset and just the first two blocks of each dictionary row. Then $`Z^A_{ij}=0`$, so the span of the active rows has dimension **exactly** $`pq+d_A`$. The excess is the dimension of its vertical subspace $`\{C:(0,C)\in\mathcal H_A\}`$, by subtracting (2).

## 3. Repeated matrices and the price of repair

Now $`M_A X=AX`$. We need a count for a fixed list of $a$ pairs $`(D_r,C_r)`$. For every matrix being counted some sublist spans the graph of this action in the sense of (2). Its residual rows $`C_r-A D_r`$ span dimension $d$. The sublist may be different for every matrix and is **never sent** to the decoder.

### Pivot information

Choose $d$ slots from the sublist whose residuals form a basis. Some at most $d$ output rows detect this entire residual space injectively, by taking $d$ pivot coordinates of its flattened basis and keeping their row indices. For $`d\le t`$ pad the set to $d$ rows. Supply their indices and the corresponding rows of $A$ along with the pivot slots. This is the header.

For each of the $a$ slots subtract the unique combination of pivot slots making its residual zero on the supplied rows, discarding a slot if impossible. The header suffices for this operation. On the selected sublist the resulting residuals vanish everywhere by injectivity. The repaired pairs of that sublist still span the graph. Indeed this operation is linear there and fixes the graph pointwise. Other repaired pairs may be wrong.

### Decoding despite extraneous rows

For a fixed header draw $p$ independent uniform slot indices with replacement. Maintain a list of independent payload columns, initially empty. Require the next index to come from the selected sublist with at least one repaired payload column outside the current span. If the span has dimension $h$, at least $`q(p-h)`$ indices qualify. Indeed the payload matrices span all $`p\times q`$ matrices. Those with columns in the old space lie in a subspace of dimension $hq$. The others must account for the full codimension.

Take **only the first column** of the chosen matrix outside the span, together with its paired output column. Now the dimension increases by exactly one, even if the slot could supply several independent columns. The receiver follows the same rule without knowing the sublist. There are at least $`q^p p!`$ successful ordered sequences and each determines $A$ uniquely by its values on the resulting basis. Two distinct targets cannot share a successful header and sequence.

For $`t=p=m`$ and $`0\le r\le m`$, writing $`(m)_d=m!/(m-d)!`$, the number admitting **some** patch with $`d_A\le r`$ is therefore bounded as follows.

```math
\begin{aligned}
\#\{\text{permutations}\}&\le\frac{a^m}{q^m m!}\sum_{d=0}^r\binom ad\binom md(m)_d,\\[0pt]
\#\{\text{binary matrices}\}&\le\frac{a^m}{q^m m!}\sum_{d=0}^r\binom ad\binom md 2^{md}.
\end{aligned} \qquad (4)
```

These are counting arguments on a fixed finite list. No algorithm for optimizing over correlation words is involved.

### Costs

For permutations and $r=0$ covering a fraction $`\alpha`$ requires $`a\ge q(m!)^{2/m}\alpha^{1/m}=\Omega(qm^2)\alpha^{1/m}`$. For all binary matrices the corresponding inequality is $`a\ge q(m!)^{1/m}2^m\alpha^{1/m}`$. More generally at fixed $`r\le(1-\epsilon)m`$ and constant positive binary coverage the latter cost is exponential. Indeed even using $`\binom ad\le a^d`$, (4) requires $`(m+r)\log_2 a\ge m(m-r)-O(m)`$.

At $`q=\Theta(m)`$ and $`a=O(m^2\log m)`$, the log of the prefactor in (4) is $`O(m\log\log m)`$. In the first sum, $`\log_2\binom ad\le d\log_2 m+O(m\log\log m)`$ uniformly for $`0\le d\le m`$, using $`d\log(m/d)=O(m)`$ for positive $d$. Thus for any fixed $`\epsilon\gt0`$, the first exceptional fraction at $`r\le(1/2-\epsilon)m`$ is $`2^{-\Omega_\epsilon(m\log m)}`$. The second at $`r\le(1-\epsilon)m`$ is $`2^{-\Omega_\epsilon(m^2)}`$. The table follows for these tests by taking $`\epsilon`$ slowly to zero, for example $`1/\sqrt{\log m}`$.

For any square inside a larger comparable array restrict payloads and outputs to that square, set the rest of the tuple to zero and apply the same proof. The smaller residual rank is bounded by the full rank in (1). The first exceptional probability permits a union bound over exponentially many overlapping squares by taking a uniform master permutation and conditioning on the image of each row set, as in [the path control](paths.md#the-same-gates-disagree-on-overlapping-slices). At fixed $`\epsilon`$ the estimates also allow preselected lists of $`2^{o(m\log m)}`$ sections on permutations or $`2^{o(m^2)}`$ on binary matrices. The order of quantifiers matters. After seeing one tuple its actual independent vertex differences can always be extended to a basis and lifted by a section tailored to it.

## 4. Arbitrary fixed lifts per matched address

There is a distinct way to try to avoid the linearity requirement. For every $i,a,j$ choose any preimage of the actual through-minus-before difference when selector $i$ has matched label $a$ and only right bit $j$ is added. Use $a$ here as a label within the address. Write $s=2G$ for the slot budget in this section. Apply $B$ to these fixed lifts, obtaining $s$ tables $`f_r(i,a,j)`$. They may in particular come from actual continuations on one chosen tuple per address.

Call a table a potential if $`f_r(i,a,j)=C_r(i,j)-D_r(a,j)`$. Equivalently all its rectangle differences vanish at every $j$. For any table subtract its row and column anchored at the first labels, adding back the common corner, to get its rectangle differences. Let $c$ be the rank of these arrays among the active slots. Let $d$ be the rank of the active tables restricted to $`(i,\pi(i),j)`$ at the tested permutation. This last rank is bounded by the rank of the change from these lifts to the true continuations there, by the same vanishing as in (1).

The active tables span all tables $`(\,(AX)_{ij}-X_{aj}\,)_{i,a,j}`$. Indeed the residual identity against $U_A$ holds separately for every fixed lift of every address. Supply $c$ pivot slots whose rectangle differences span the active rectangle differences. Subtract the uniquely determined combination making every rectangle vanish, discarding impossible rows. This fixes the required tables pointwise. Normalize the resulting potentials by $`D_r(1,j)=0`$. Their active span contains the graph of $A$ acting on payload matrices whose first row is zero. The rank of their matched residuals is at most $d$, since only active linear combinations were used. Apply Section 3 with $m-1$ input labels and $m$ outputs. The missing column of a permutation is fixed by the row sums.

Thus for $`c\le c_0`$ and $`d\le d_0\le m`$ the count is at most

```math
\frac{s^{m-1}}{q^{m-1}(m-1)!}\left(\sum_{c=0}^{c_0}\binom sc\right)\left(\sum_{e=0}^{d_0}\binom se\binom me(m)_e\right).
```

In particular, at the same cheap budget, **every fixed choice** satisfies $`c+2d\ge(1-o(1))m`$ on almost every permutation. Sum the bound over the polynomially many exceptional pairs. If the same physical lifts work at every matched context, $d=0$ and almost all rows must have rectangle rank near $m$ or larger. If they are also potentials, the zero-header bound forces $`s=\Omega(qm^2)`$. The test counts rank of defects on active positions, so repeating an identical defect at many slots cannot evade the rank requirement.

## 5. Almost full rank for interleaved orders

Return to one fixed linear section. Set $t=p=q=m$. At each selector independently choose one permutation of the left labels and one of the right labels. Interleave them starting on the left. The $`(m!)^{2m}`$ resulting maps $M_A$ are distinct. At each selector the sizes of the left sets before right labels recover their order and the successive set differences recover the left order.

If $`d_A\le r`$, Section 2 gives

```math
\dim\mathcal H_A\le K=m^2+r+\binom m2.
```

The last term covers **all** right-right entries. Choose a basis of this span from the $a$ slots. There are at most $`\sum_{h\le K}\binom ah`$ possibilities. For each fixed span let $V$ be the subspace of $C$ with $`(0,C,0)\in\mathcal H_A`$. Its dimension is at most $r$. For any two maps occurring with this span, their difference has image in $V$ by (2).

Choose at most $r$ output coordinates on which projection is injective on $V$, once per span. It suffices to specify the corresponding cells of the array, each a subset of left labels, to determine the map. At selector $i$ let $`k_i`$ cells be specified. They form a chain of left sets. Order them in at most $`k_i!`$ ways, then give the first membership position of each left label or record its absence. At most $`(k_i+1)^m`$ choices suffice for this. Hence

```math
\#\{A:d_A\le r\}\le\left(\sum_{h=0}^K\binom ah\right)(m+1)^{m^2}m^r . \qquad (5)
```

At $`a=O(m^2\log m)`$ the first factor has log $`O(m^2\log\log m)`$ by the binomial bound, enlarging the budget first if necessary. Taking $`r\le(1-\epsilon)m^2`$, the exceptional fraction is $`2^{-\Omega_\epsilon(m^2\log m)}`$ at fixed $`\epsilon\gt0`$. Again $`\epsilon=1/\sqrt{\log m}`$ gives the asymptotic table. Equivalently, a fixed section with rank at most $`(1-\epsilon)m^2`$ even on a constant fraction forces

```math
G\ge m^{2+\epsilon/(5/2-\epsilon)-o(1)} .
```

Indeed the first factor in (5) must contribute at least $`\epsilon m^2\log_2 m-O(m^2)`$ bits and is bounded by $`(\mathrm e\max(a,K)/K)^K`$. These statements allow arbitrary patch choices. No count of how often a gate is visited has been used.

## Verification and limits

[Sections.lean](Sections.lean) checks the one-step coding count, the factorial accumulation, the disjoint-message bound, and the vertical subspace identity. The factorial theorem uses `propext` and `Quot.sound`. The other three also use `Classical.choice`. These lemmas take the branching, uniqueness or graph-containment hypotheses as indicated. The residual transfer, repair construction, linear algebra of the decoder, enumeration of spans and asymptotics are hand proofs.

[sections.py](sections.py) tests the actual rejected incoming arcs of one data column in [the identified path control](paths.md#identifying-arc-prices) on 24 four-label permutations. For fixed address lifts its rectangle rank is five, and after removing those rectangle differences the remaining matched rank is zero or one. For the anchored linear choices the rectangle rank is zero and the matched rank is two or three. It also checks all 46,656 alternating orders with three selectors on three labels per side against coordinate vertical spaces.

The first missing implication is a bound on how much such internal corrections cost after arbitrary redesign. A circuit can have a large kernel and the same degrees of freedom can supply many corrections. The cubic cost conclusion on permutations is conditional on a prescribed agreement or rank bound.
