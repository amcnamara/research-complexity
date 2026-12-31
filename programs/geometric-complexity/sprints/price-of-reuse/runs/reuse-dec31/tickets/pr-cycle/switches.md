# A growing cycle gap on genuine switches

**CYCLE · [slack](../../../../../../OBLIGATIONS.md) · author proof.** For every initial pair, a paid common addition can realize any positive table of order up to $`\binom{\lfloor d/2\rfloor}{2}`$ on actual first-stage switches. In particular [formula (5)](cycles.md#2-exact-dense-controls) gives $`\Theta(n^2)`$ in (3) with every pair interaction one. Even after the ordered segments below are added at dominant scale, changing only the terminal choices on one enlarged pair permits both a flat table and a growing cycle gap. Yet **every** legal selection of ordinary register switches on the latter pair has (3) at most $`4n(n-1)`$. The decision for unrestricted pairs remains open.

## 1. Setting and prices

Use the [sprint](../../../../SPRINT.md) at `abe7aa3861c296222cf8a3837ba67764172b8619`. Start with arbitrary real lifts of nonempty $Q$ and $`R=Q+C_n`$, costing $a,b$ physical inequalities. Use the same pair for all real objectives with free equations, affine projection, unbounded fibers and unrestricted sharing. An addition $Z$ always means $`Q+Z,R+Z`$, valid at all prices by support additivity. A product charges two copies of its lift. Charge a replacement at its actual cost. The experiments below do not require a switch-count theorem or the existence of cheap initial pairs. The [independent register review](../pr-check/review.md) at `7c46987a9e3a4f13022e5d64c667eac8a838d86f` confirms the historical source and payment claims under polynomial total width. In that regime section 3 covers even those forced families. The review gives no verdict on this argument.

In the ordinary experiment $`d=2\lfloor n/6\rfloor`$, $`m=\lfloor n/3\rfloor`$, $`r=\lceil\log_2(d+1)\rceil`$, $`t=\lfloor n/(3r)\rfloor`$. For a mask $X$ at stage $h$, write $`z=X\cdot x-u_h`$. Use the linearized readings

```math
                    F_j=z(z+1)/2-zy_j,\qquad G=z^2.
```

Use the stipulated cumulative prices implementing successive minimization on all three bodies. Each terminal output decomposes into summands separately winning every cumulative prefix, since minimizing a sum on a product minimizes each component. Conversely minimizers on the factors give an admissible sum. For a prescribed history we can choose the old terminal optimizer by successive minimization before the addition. Sufficiently large multiples retain those optimizing faces on all factors simultaneously by the finite vertex comparison. Our selected rows use the first $`F_1`$ itself. Every selected path uses empty masks at later stages.

## 2. Prescribing all the crosses

Let $`T\gt0`$ entrywise of order $k$ in the size range above. Take distinct two-element masks $`X_i`$ from half the data bits for starts and distinct two-element masks $`Y_j`$ from the other half for ends. Write $`w_i=F_1(X_i)`$ and choose old terminal points $`q_j`$ on the end histories. Let $`c_0`$ be the word image with first register one, payload $`e_1`$ and no other active bits. Let $`c_j`$ additionally activate one element of $`X_j`$. These are legal disjoint probes at the start and end respectively, with $`c_j`$ hitting $`X_j`$ once. The start gap of $`c_j`$ is zero.

Choose $L$ so large that every $`LT_{ij}-d^Q_{w_i}(q_j)\ge1`$. In the displayed pair coordinates set

```math
 v_j=\sum_i (LT_{ij}-d^Q_{w_i}(q_j)) E_{X_i},\qquad
 Z_0=[0,c_0]+\mathrm{conv}\{0,v_j,v_j+c_j-c_0:1\le j\le k\}.         \qquad (8)
```

Here $`E_{X_i}`$ is the coordinate of that unordered pair. A simplex on $`2k+1`$ labels plus one interval costs $`2k+3`$ per side.

* At each selected start, the coefficient of a data pair in $`F_j`$ is the indicator of its inclusion in the mask. In $G$ it is twice that indicator. Thus every $`v_j`$ scores at least one at every first-stage start reading. Subtracting $`c_0`$ costs at most one and adding $`c_j`$ cannot decrease the score.
* At each selected end $`v_j`$ has score zero and $`c_j,c_0`$ have equal scores. Later readings vanish on these points. Thus zero wins throughout and $`v_j`$ also wins throughout the corresponding end path.

Choose the zero contribution to negative starts and $`v_j`$ at end $j$, both with the interval at zero. Use one fixed lifted point per column across all rows. On the whole selected table,

```math
 A_{ij}=d^Q_{w_i}(q_j)+w_i\cdot v_j=LT_{ij}.                         \qquad (9)
```

**Actual positive witnesses.** At a start, lift the old negative point plus the zero word in $R$, use $`c_0`$ in the interval and zero in the hull. At end $j$ lift $`q_j+0`$ in $R$, use $`c_0`$ in the interval and $`v_j+c_j-c_0`$ in the hull. The output is exactly $`q_j+v_j+c_j`$. For every selected first price the interval coordinate $`s\in[0,1]`$ has coefficient one. Use the product dual, so the lower bound $`s\ge0`$ has multiplier one. This same physical inequality pays one on all selected own probes, above the retention threshold. At every end the hull component wins on its own first price. At the corresponding start the end probe still pays one on the interval, backed by (9). Choose ties placing the selected starts and ends in consecutive pairs. Even if other masks occur on the list, their first-step coefficient on this segment is one, and subsequent steps cannot pay on its lower bound at their disjoint unit probes because earlier optimality forces tightness. Thus the selected intervals can be disjoint. Preimages are chosen once. If outputs coincide, any of the prescribed preimages with $`s=1`$ keeps the payment on every selected row. Complete the other columns using arbitrary feasible preimages, respecting these choices.

No counted term was obtained by splitting a physical inequality into separately charged copies. The resulting positive witnesses concern the supplied product lift. A later arbitrary redesign need not preserve them. With the ordered table in (5) at $`\varepsilon=1/k`$, (9) proves the first stated gap. The growing-girth example in (6) also applies. These conclusions use one family of retained switches, without assuming that any particular pruning in the historical register argument would select it.

## 3. A simultaneous upper certificate after the common stress

From any pair, possibly the output of (8), add

```math
 Z=\sum_{l\ne i}[0,M g_{li}],\qquad
 g_{li}=E_l+\lambda E_{li},\qquad \lambda\in\{1,2\}.                 \qquad (10)
```

Choose one slope throughout. The first is our choice and the second is RED's parallel choice. Take $`M\ge1`$ at least the largest width of the old negative body in any single payload reading for any ordinary bank placement, order, stage and mask. This is a finite maximum. The two sides together cost $`4n(n-1)`$ extra inequalities. The old negative body here includes **all** earlier additions.

For any start and end at sibling masks $`X,Y`$, choose a differing data bit $i$ and let $l$ be the fresh register bit of weight two. Earlier stages vanish on this direction. With $`p=\mathbf1_{\{i\in X\}}`$, direct evaluation gives

```math
 F_j(g_{li})=1-2\lambda p,\qquad G(g_{li})=4-4\lambda p.              \qquad (11)
```

The payload signs are opposite for the two masks. At closure the present-bit score is zero for slope one and $-4$ for slope two. Both preserve the endpoint already forced by the first payload. On any start row $e$, let $`c_e`$ be the sum of coefficients of current payload readings in the cumulative price. The chosen segment pays at least $`Mc_e`$ at the opposite end. Comparing the old component of that end with a start optimizer cancels the common prefix. The old diagonal loss is therefore at most $`Mc_e`$. This works for arbitrary legal positive cumulative factors.

Fix each terminal decomposition once, including parameters $`s_{lf,i}\in[0,1]`$ of column $f$ on segment $`(l,i)`$. For $`b_{e,li}=w_e\cdot g_{li}`$ the contribution on **every cross** is

```math
 B_{ef}=M\sum_{l\ne i}\big((b_{e,li})_+s_{lf,i}
                      +(-b_{e,li})_+(1-s_{lf,i})\big).
```

Thus $`A=S_{\mathrm{old}}+B`$ with $`S_{\mathrm{old}}\ge0`$ and $`A_{ee}\le2B_{ee}`$. Each of the $`2n(n-1)`$ products in $B$ is dominated entrywise by $A$. Give each coefficient two in the [partial cover](cycles.md#1-feasible-shares-and-separation), proving $`P(A)\le4n(n-1)`$. This works across arbitrary prefixes, banks, substeps and leaf choices, and after redesign of the lifts on these bodies. It covers all allowed sibling losses even without asking for positive payers. In particular every selection retaining such payers is covered.

This argument prices the **diagonal test**. Doubling the products need not give a decomposition of the table. For the same columns on the joined sample the two blocks are $`S_{\mathrm{old}}+B`$ and $`S_{\mathrm{old}}+B+H`$ on the corresponding copies, where $H$ is the target gap. There is no inference here that their full nonnegative rank is small. See [JOINT on path samples](../pr-joint/path.md) at `60067bfc060b26f3dc9fa486c4ef8b1640997756` for a separate factorization with its own row hypotheses.

## 4. Long cycles still matter inside this ceiling

Even (10) permits a growing separation on actual switches. Use $k$ distinct singleton starts $`\alpha_i`$ and $k$ distinct singleton ends $`\beta_j`$ in disjoint data banks with $`2k\le d`$. Prepare a common payer before (10) by using (8) with **one** vector $`v=\sum_i E_{\alpha_i}`$ and one probe $`c_*`$ obtained from $`c_0`$ by setting every $`\alpha_i`$ bit. Use $`v,c_*`$ at all ends. The same evaluation proves the claims in section 2, since every start hits once and every end is disjoint. This preparation costs ten inequalities in total. The additional segment settings from (10) are used unchanged on the corresponding translated columns. They minimize at the corresponding path prices, so the same unit payer survives. Fix that product lift and the first prices.

**Claim.** By choosing terminal points only, the table $`A/M`$ can be **any** matrix with entries in $`[16,m-1]`$, for sufficiently large $n$. All entries are chosen simultaneously. This is a statement about the product lift just specified.

For each $i$ reserve the $`m-1`$ segments $`g_{\alpha_i,y_j}`$ with $`j\gt1`$. They vanish at every reading on every selected end path, including the closures. Their start values are one on row $i$ and zero on all other selected rows. Thus their normalized payments can be prescribed independently on $`[0,m-1]`$ in every cell by taking their common parameter in that column to be the desired increment divided by $`m-1`$.

For clarity the following computes the amount before those increments. At a column with singleton end $`\beta`$ choose each segment by the sign of its first nonzero elementary reading in the path, taking parameter one for negative. For segments that stay free, set the reserved ones to zero initially. Choose each other free segment to agree with its unique nonzero selected start sign if present. This is consistent by the calculation below.

* For start $`\alpha`$ and end $`\beta`$ the only ways their first readings differ on displayed coordinates are the two data singles and the pairs of either with register bits or $`y_1`$. If the first index of $g$ is $`\beta`$, its start score is zero. If it is $`\alpha`$, the end path never uses this data bit, and the segment is free with at most one nonzero start row. A segment with first index $`y_1`$ and second $`\alpha`$ is likewise free, and the one with second $`\beta`$ scores zero at this start. Segments with unchanged nonzero first readings already agree. Segments with unchanged zero first readings contribute zero.
* This leaves the register-first pairs with $`\alpha`$ or $`\beta`$. For bit weight $q$ at the first register put $`b=q(q-1)/2`$. With second index $`\alpha`$ the scores are $`b-\lambda q,b`$. At $`q=1`$ the end's first nonzero reading is the positive closure. With second index $`\beta`$ the scores are $`b,b-\lambda q`$. There is no equality $`b=\lambda q`$ for a binary weight and these slopes. For $`q\ge8`$ both scores are positive. The combined contribution at each of $`q=1,2,4`$ in units of $M$ is $`\lambda,2\lambda,\max(0,4\lambda-6)+6\mathbf1_{\{\lambda=2\}}`$, respectively.

Consequently each normalized segment baseline is three or fourteen. The old component adds a number between zero and one by the width choice. The reserved increments now prove the claim. None of the terminal coordinates depends on which row later inspects it. The chosen end parameters are allowed to be fractional, as required by the full optimizer convention. These give one legal selection per table on the same pair.

**Two consequences.** A constant table is available, giving $`P(A)=1`$. Also take $`k=\lfloor\sqrt{(m-1)/16}\rfloor`$ and use (5) times $`16k`$ with $`\varepsilon=1/k`$. This gives $`P(A)=k/(3-2/k)=\Theta(\sqrt n)`$ with $`K\equiv1`$. For a genuinely long-cycle example choose the largest $h$ with $`16\cdot2^{2h^3}\le m-1`$, and take $k$ and the digraph from [section 3 of the cycle test](cycles.md#3-when-even-long-initial-tests-miss-the-obstruction). Then $`2k\le d`$ eventually. Multiply that matrix by $`16 k^2`$. The smallest entry is sixteen and the largest is at most $`16k^{2h}\le m-1`$. Even though every cycle through length $h$ permits full shares, (3) tends to infinity. Use the very same $k$ rows and masks for a flat selection if desired.

## 5. Scope, comparisons and replay

The all-objective price is preserved exactly by every addition, including earlier [ordinary padding](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) at `9a6915411e271543cc4797fdfd0969ec83aba1d9` with total at most $`a+2b`$. Even the earlier [permutahedron stress](../../../../../simultaneous-failure/runs/failure-dec31/reports/2026-12-31-111534-switches.md) at `69afb667e6b4fefc6bf4c290a161ba72ef4e99d9` can be included in the initial pair, paying its stated $`O(D\log D)`$ extra cost and choosing the width afterward. Its selected histories differ from these registers. Our own additions cost $`O(n^2)`$ together, a constant-factor overhead since $R$ has dimension $D$ and hence requires at least $D$ inequalities by the slack rank bound. A strict $`a+b\le n^3`$ need not survive. A hypothetical $`O(D\log D)`$ sequence stays of that order and within the cap eventually.

This refutes the inference that **on the supplied bodies**, some selection of ordinary register switches must beat the benchmark by (3) just because many payments occur. If the implication is restricted to cheap initial pairs, applying the obstruction there is conditional on their existence. There is no exhibited cheap all-price pair. The columns in section 4 show why pure Hamming comparisons need a separate analysis. For a point $Q$ the original negative table vanishes, leaving the full cost on the positive lift. The [crossed-zero ceiling](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-dual/packing.md) at `cfa743b5c00cb39f33df80df8afdfb892c67c53c` concerns disjointness by zeros and logarithmic charges. All entries in (9) are positive. [Changing partners](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-partners/midpoints.md) at `5a8294a4310366f74885b3b86eb1f2d6d132784d` defeats preserving a physical partner across prices. A certificate by arbitrary products requires no such matching.

The simultaneous stress overlaps parallel contributions from [REGISTER](../pr-register/crosses.md) at `0118ce689ba69a5a81c6c5ac2207be2afb92bfd4`, ENERGY and RED, including [RED's addition rules](../pr-red/addition.md) at `8a27dd147ae6701d6a63ca69ad7410a59c439e9e`. Compare [the earlier ordered coordinate atoms](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-common/calibrated.md) at `74a5b3913114bea09d8010bd6587f53b22536986`. The issue tested here is how much longer cycles contribute inside or outside the diagonal ceiling. This leaves a route using a different choice of bodies at controlled cost, or prices outside these readings. No priority or independent verdict is claimed.

[Exact replay](switches.py) tests all 36 crosses on two-element masks with varying old losses, translated columns and winning faces. It checks both slopes on 8,010 ordered segments each, including every raw reading of each selected end, and the two simultaneous terminal settings. Run `python3 -B programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-cycle/switches.py`. [Lean coverage](cycles.md#attribution-and-checks) concerns only the cycle and cover steps. The geometry, rates and choices here are hand proofs.
