# What the moving negative losses can pay

**SYNTH · structural countertest for [slack](../../../../../../OBLIGATIONS.md).** The [calibrated pairing](../../reports/2026-12-31-101534-crossing.md) at `a6e611f9e54ef014a7421d09a2ccfb329e09bb63` uses the full numerical loss on a crossed negative column. Here that loss can be arbitrarily large on **every pair of distinct price rows**, simultaneously for every optimizer and every choice of the three banks. Even the two exact marked tables can admit a single nonnegative product paying every mark. No assertion is made that a full positive lift uses that particular product. The [unrestricted lower bound](../../../../SPRINT.md) is open.

## 1. Resource and observations

Write $`C=C_n`$ for the convex hull of singles and distinct unordered pair products of binary words in dimension $D=n(n+1)/2$. Begin with any nonempty real polytope $Q$ and $R=Q+C$ at costs $a,b$ in physical inequalities of real lifts. Keep free equations, affine outputs, unbounded fibers, sharing and arbitrary redesign. Either start there or use [ordinary padding](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) at `9a6915411e271543cc4797fdfd0969ec83aba1d9`. Denote the starting bodies for the test by $`Q_*,R_*`$ and their costs by $`a_*,b_*`$, with total at most $a+2b$ in the latter case.

Add a common polytope $Z$ specified below to both bodies. The total charge is at most

```math
 a_*+b_*+2c_Z\le a+2b+O(D\log D)                                      \qquad (1)
```

where $`c_Z`$ pays for one copy. This stays subcubic on the **same** hypothetical sequence $`a+b=o(D^{3/2})`$. By the [reviewed face benchmark](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79` it is also $O(a+b)$. The comparison does not assume that sequence exists or that the changed pair is minimal.

Choose **after** this addition any disjoint banks of $`p=t=m=\lfloor n/3\rfloor`$ bits for the selector $u$, controls $x$ and payload $y$. Expose the one-selector face with zero spare bits by any price exposing exactly that target face. Use the same price on the two changed bodies. On the resulting faces write $`Q^0=Q_*^0+Z^0`$, $`R^0=Q^0+C^0`$. For each $`r=(h,k,\sigma)`$ with binary $p$-mask $`\sigma`$, take the cost

```math
 B_r=x_h y_k+\sum_j\sigma_j(u_j-u_jx_h-u_jy_k).
```

Products are displayed coordinates. The cost at selector $j$ is $`(x_h-\sigma_j)(y_k-\sigma_j)`$ and its minimum on $`C^0`$ is zero. At a mark $`e=(a',b',j,\tau)`$ with $`\tau_j=0`$, let $`c_e`$ be the column at label $j$, $`x=e_{a'}`$, $`y=e_{b'}`$ and let $`r_e=(a',b',\tau)`$. Choose **any** minimizer $`q_e`$ of $`B_{r_e}`$ on $`Q^0`$, separately per mark. Fix the two columns $`q_e`$ and $`q_e+c_e`$ for every tested row. Every choice of lifted representatives gives the same slack entries

```math
 D_{re}=B_r(q_e)-\min_{Q^0} B_r,\qquad
 T_{re}=D_{re}+H_{re},\qquad H_{re}=B_r(c_e).
```

Here $`D_{re}`$ is indexed to distinguish it from the dimension. In particular $`D_{r_e e}=0`$ and $`T_{r_e e}=1`$.

**Conclusions.** For an arbitrarily large prescribed scale $K$, one choice of $Z$ gives all of the following at once.

1. Every two distinct rows $r,s$ satisfy $`d_r(q)+d_s(q)\ge K`$ at **every** $`q\in Q^0`$, with $`d_r(q)=B_r(q)-\min_{Q^0}B_r`$. Thus all distinct rows incur $`D_{re}\ge K`$ when $`r\ne r_e`$. This tests changes of optimizer as well as changes of preimage.
2. For $`K\ge1`$, the all-ones product is dominated by $T$. More strongly, on the entire marked subtable there is a nonnegative identity $`T=\mathbf1\mathbf1^\top+T'`$ of total width at most $`1+p+a_*+3c_Z`$, including the unit term. The negative table uses at most $`a_*+c_Z`$ terms. All columns are common across prices. The unit term pays every mark and all its crossed comparisons. This statement concerns the information retained by these two numerical tables. Additional observations of actual physical rows elsewhere may rule out this explanation.
3. On the same pair [SHARE's loss](../sf-load/boundary.md) at `1552015e1255257964382ed334058d3121de0278` satisfies $`L\ge(K/2)(3W/4-2^{-p})`$ for arbitrary history-dependent translations. Thus its necessary lower estimate is compatible with arbitrarily large losses on this input.

Section 5 allows changes to prices and subsets of marks. Section 6 gives the limitation when spare bits are used for additional constraints.

## 2. The simultaneous order test

Use coordinate vectors $`E_i`$ for singles and $`E_{ij}=E_{ji}`$ for pairs. Take a list of $N=2n(n-1)$ vectors, independent of the banks,

```math
 A_{ij}=2(E_i+E_{ij})\quad(i\ne j),\qquad
 P_{ik}=-E_{ik},\qquad \widehat P_{ik}=-E_{ik}/2\quad(i\lt k).
```

The last two are indexed by unordered pairs. With list entries $`v_l`$, put

```math
 Z=\left\{\lambda\sum_l z_l v_l:\ z\in\mathrm{Perm}(1,\ldots,N)\right\},
 \qquad \lambda\ge\max(K,4D,1).
```

Here $`\mathrm{Perm}`$ denotes the convex hull of all coordinate permutations. [Goemans, Theorem 3 and the consequence immediately following](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4) give $`c_Z=O(N\log N)`$ by affine projection. Only this published size bound is used.

On the permutahedron face selected by the root price, indices of equal root score form blocks. The largest ranks go to the smallest scores, with freedom inside each tie. This follows by exchanging two ranks that are in the wrong order. A second cost on this face orders the ranks within each block by the same rule. Every minimizer is a mixture of minimizing permutations. These facts also apply to any representation of an optimal point of the image, by linearity of the defining price.

Write $`A_{h,j}`$ for the vector with first index the actual control coordinate $`x_h`$ and second index the actual selector coordinate $`u_j`$, and use the analogous convention for $`A_{k,j}`$ with first index $`y_k`$. Write $`P_{h,k}`$ for the atom at the actual mixed pair. All these atoms and the half mixed atoms have **zero** root score. Indeed $`E_{x_h}+E_{x_h u_j}`$ is the change from zero controls and payload to a single changed control at selector $j$. The payload argument is identical. The alternating four words toggling $`x_h,y_k`$ at a fixed selector give the pure mixed coordinate. Every price constant on the target root annihilates those directions.

Within that common block, the scores $`s_l=B_r(v_l)`$ satisfy

```math
 \begin{aligned}
 s(A_{a',j})&=-2\sigma_j [h=a'], &s(A_{b',j})&=-2\sigma_j [k=b'],\\[0pt]
 s(P_{a',b'})&=-[h=a'][k=b'], &s(\widehat P_{a',b'})&=-[h=a'][k=b']/2 .
 \end{aligned}                                                          \qquad (2)
```

For two different positions the two full mixed atoms have their strict order reversed. At the same position two different masks reverse the order between the full mixed atom and a control atom at a differing label. Both score gaps in either comparison are at least one. At each root permutation at least one row can gain at least $`\lambda`$ by a swap. The sum of the two losses is at least $`\lambda`$ on the whole face by affinity. The other summand has nonnegative losses. This proves conclusion 1 even when the input prices are considered in the reverse order.

In particular a mask and its complement cannot have a common optimizer. For their sum $E$ the defect $`\min E-\min B_r-\min B_s`$ is at least $K$. Also any one $q$ has at most one row with $`d_r(q)\lt K/2`$. In the notation of SHARE, for any sampled column and any $`0\le w_r\le1`$, the exceptional contribution to the sum of mask-averaged weights is at most $`2^{-p}`$. Each row has target zero with probability $3/4$ over the columns. Dropping the one possible exception and averaging gives conclusion 3. No independence of the translation from its column is required.

## 3. One product on the actual numerical test

For each mark write $`q_e=q_e^*+\lambda\sum_l z_{el}v_l`$ with $`q_e^*\in Q_*^0`$ and $`z_e`$ in the selected permutahedron face. Each component is optimal at $`r_e`$ by additivity. Fix any such representations simultaneously. The same choice is used on every row, including rows at which neither component is optimal.

For a score vector $w$ on the permutation indices put $`\Delta(w,z)=\lambda(w\cdot z-\min_{z'}w\cdot z')`$, where the minimum is on that root face. All entries of $s$ in Section 2, including the indices in other blocks, are half-integers. Write

```math
 f_l=-\tfrac12[s_l\le-2],\qquad
 g_l=-\tfrac12[s_l\le-1],\qquad l'_l=s_l-f_l-g_l .
```

All three are nondecreasing functions of $`s_l`$ on the half-integer grid. They have a common optimum in each block by the order test above. If $`D^*_{re}`$ denotes the loss on the initial summand at $`q_e^*`$, then

```math
 D_{re}=D^*_{re}+\Delta(f,z_e)+\Delta(g,z_e)+\Delta(l',z_e).           \qquad (3)
```

**Change of the two test columns.** If an index $u$ has strictly smaller score at $`r_e`$ than the indices $i$ of a set $S$ in its root block, then $`z_{eu}-z_{ei}\ge1`$ for every $`i\in S`$. This holds at every optimal permutation and hence at every mixture. Transfer $`2/\lambda`$ from $u$ to each $i$. Indeed, give the transposition of $u,i$ applied to $`z_e`$ the weight

```math
 \frac{2}{\lambda(z_{eu}-z_{ei})}.
```

The remaining weight stays on $`z_e`$. The sum is at most $`2|S|/\lambda\le1`$ in each application. The resulting column is in the same root face. For every other price $w$ the change to its scaled slack is exactly $`2\sum_{i\in S}(w_i-w_u)`$.

* For $`z_e^f`$ transfer from $`P_{a',b'}`$ to the two atoms $`A_{a',j}, A_{b',j}`$. At the mark these have scores $-1,0,0$ because $`\tau_j=0`$.
* For $`z_e^g`$ transfer from $`\widehat P_{a',b'}`$ to the $tm-1$ full mixed atoms at the other positions. At the mark the scores are $-1/2$ and zero.

Write $`I=[h=a']`$, $`J=[k=b']`$ and $`s_0=\sigma_j`$. For **every** testing row the donor's own threshold score is zero in its corresponding test. Equation (2) gives

```math
 \begin{aligned}
 \Delta(f,z_e^f)-\Delta(f,z_e)&=-s_0 I-s_0 J,\\[0pt]
 \Delta(g,z_e^g)-\Delta(g,z_e)&=-(1-IJ).
 \end{aligned}
```

Since $`H_{re}=IJ+s_0(1-I-J)`$, the entire positive table reads

```math
 \boxed{T_{re}=1+s_0+D^*_{re}+\Delta(f,z_e^f)+\Delta(g,z_e^g)+\Delta(l',z_e).}   \qquad (4)
```

Each gap is nonnegative. The two adjusted columns and the unadjusted column are fixed as a tuple indexed by $e$ alone. They are auxiliary columns for **different** gap tests. They do not replace the true negative column in (3).

The first term is the unit product. The second uses $p$ products, one per label. Support duality on the initial negative face pays $`a_*`$ terms for the next table. Each gap test on the permutation face uses at most $`c_Z`$ terms by the same argument on the published permutahedron lift, with the face equality free. Take one preimage for each of its columns independent of the testing row. This proves conclusion 2, allowing the two sides completely separate lists of total width at most $`1+p+2a_*+4c_Z`$. At a mark the unit product pays the entire one, and at a target zero it is bounded by the full negative loss. At the same mark the negative loss is zero. Thus distinct negative factors must still pay the two nonzero crosses of each pair. Their repeated use need not cost a new factor per pair in these tables.

## 4. The failing inference and the role of the retained columns

[The mask count](../../../../../mixed-faces/runs/mixed-faces-dec30/tickets/mf-payment/cells.md) at `daeb33e9c9659cc222ef1cebf4632d3bac7391f1`, [RED's boundary check](../sf-mask-test/result.md) at `d1e7afc240221eb9d6e9792a8fb56ca1344c7cc1` and the supervisor's crossing proof distinguish a common optimizer from a separate optimizer for each mark. In the latter proof an actual positive factor paying at least $1/b$ on two marks with crossed target zeros forces a product of negative losses at least $`1/b^2`$. Here every two such marks have different price rows, since a row pays one on all its own marks. Hence they satisfy the product threshold even for $b=1$. By the orientation count of that proof any subset precluding such crosses has at most $`2^p-1`$ marks out of $`ptm\,2^{p-1}`$, for **every** choice of optimizers. This is a property of the bodies under arbitrary replacements of both lifts.

Equation (4) addresses the stronger inference using all of the numerical entries of the two marked tables. No charge for the full problem follows by insisting these two matrices alone require many distinct positive terms on the marks, or many negative terms on the paired crosses. This comparison uses the actual marginal values on the marked columns. It gives no conclusion that the unit product in (4) extends with the same coefficients and width to all prices and points of a full lift. The original lifts and any later replacements may use completely different payments. In particular the argument does not permit adding (4) as an assumption about their signed changes on other parent faces.

One way to keep this distinction in a test is to **retain the actual diagonal payments**. In a positive slack factorization with products $`U_i(r)V_i(e)`$ let $`I_e=\{i:U_i(r_e)V_i(e)\gt0\}`$. At a crossed target zero from $`r_e`$ to $`c_f`$ define

```math
 X(e,f)=\sum_{i\in I_e\cap I_f}U_i(r_e)V_i(f)\le d_{r_e}(q_f).
```

Use $X(e,f)X(f,e)$ in the pairing proof. The chosen term paying at both ends belongs to the intersection, so the same necessary bound holds. In the separate product presentations of the common addition every added term is zero on each marked diagonal by optimality. All of those terms disappear from $X$. This test uses the new physical list afresh if it is replaced. There is no estimate forcing $X$ small on a positive fraction of the marks, and (4) shows why the two marked matrices alone cannot force it. One would need to use the same positive columns with further prices or other constraints of actual lifts.

## 5. Re-pricing a selected subset and changing the parent

Here is a second adverse test for the **loss product alone**. Permit an arbitrary subset of the marks. Give each selected mark its own cost with target loss one on its column and zero on every other selected position with the same label. This is required even if only the original crossed zeros within that subset are kept, since at that label the mark's mask bit is zero. No common choice of price or optimizer among repetitions is needed. We can still pair all but $`o(ptm\,2^p)`$ selected marks under the two target zeros and the loss product in the crossing proof.

Partition the $n$ coordinates once, before choosing banks, into blocks of length at most $`L_0=\lfloor\sqrt{\log_2 n}\rfloor`$, with only the last possibly short. For two distinct indices $h,r$ in one block and $k,l$ in one block, all four distinct, take the common segment $[0,Kd]$ for

```math
 d=E_{hk}-E_{hl}-E_{rk}+E_{rl}.
```

There are at most $`n^2 L_0^2`$ ordered choices, with repeated directions harmless. Use the sum of all these segments. Together the two copies cost at most $`4n^2 L_0^2`$ additional inequalities. They may also be included with Section 2's test when only its loss conclusions are needed. The additional nonnegative gaps can be carried separately in (3)–(4) at their actual cost.

Fix any root and a label. For $h,r$ controls and $k,l$ payload indices, $d$ is the alternating sum of the four corresponding target columns, since the terms depending on just one index cancel. It belongs to the target face directions, so the segment survives on the corresponding summand faces. At the four corners of any fully selected rectangle, the costs read $+1,-1,-1,+1$ on $d$, respectively. This follows from the required target losses, since the constant minimum cancels too. Adjacent corners require opposite endpoints of this segment in every negative optimizer. Each crossed negative loss is therefore at least $K$, with no cancellation from other summands. This also works when the same earlier control prefix has been imposed for that label. Use only remaining controls, fixing other bits alike within the rectangle. The four columns lie in every earlier target face, so every preceding price annihilates $d$. The same segments work on all branches, with each pairing made within one parent.

Greedily pair two adjacent corners of a fully present rectangle of unmatched marks at this label, using one copy per corner of the pair. At termination, occupied positions of each block pair form a rectangle-free bipartite graph. With $M$ occupied positions and column degrees $`d_j`$ in a block pair,

```math
 \sum_j d_j(d_j-1)\le L_0(L_0-1),\qquad
 M^2\le L_0\sum_j d_j^2\le L_0M+L_0^3 .
```

The first inequality counts ordered row pairs which can occur in just one column. Thus $`M\le L_0+L_0^{3/2}`$. Each position per label carries at most $`2^{p-1}`$ marks. The total number left is at most

```math
 p\,2^{p-1}\lceil n/L_0\rceil^2 (L_0+L_0^{3/2})
        =o(ptm\,2^p).
```

The same absolute bound holds deeper down. A relative bound there needs linearly many remaining positions in both banks. No ranks or pair counts from different parents are added. This proves that the negative threshold by itself cannot be precluded on a fixed positive fraction by changing just the winners, prices on the indicated columns, bank choices or presentations of these bodies.

## 6. The limitation and checks

These tests begin with $`p=t=m=\lfloor n/3\rfloor`$, the stated marker columns and at most two spares. An additional encoding of the columns can change the conclusion. The supervisor pointed out the following distinction. On three one-hot banks of size $N'$ each, allocate another $N'$ bits per bank to record independently chosen subset sums of that bank. The target equations are exposed by the corresponding squares. All singles are now linear in the three one-hot vectors, and all pair entries follow linearly from their singles and pair coordinates. If a fixed nonzero direction belongs to the coded span, some anchor single or pair direction is nonzero. For a nonzero single use the $N'$ random copies in its bank. For a nonzero pair use those copies multiplied by its other anchor coordinate. Each of the $N'$ independent equalities fixes a nontrivial subset sum and has probability at most $1/2$, by revealing all but one bit. Hence a code can avoid any fixed set of fewer than $`2^{N'}`$ nonzero directions. With $`6N'\le n`$ and linear $N'$, this defeats the directions of both common additions here. The individual segments have polynomially many directions and the permutation order ties are tested by differences of list entries. Ignoring zero images, a generic price constant on the coded face breaks every such tie. The additions then project to points on the restriction. This retains one-hot columns. The full families of control and payload suffixes are absent. It also gives no bound on the set of directions of a general cheap lift.

**Attribution.** The [journal record for Goemans](https://doi.org/10.1007/s10107-014-0757-1) gives 14 February 2014 online and volume 153 (2015). The cost input in Section 2 is external published evidence. The [prior tied-rank comparison](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-103827-trace-directions.md) at `0e3aa4bcd6daa1762d52dabdaf95ee99537e7a60` treats prescribed directions. The changes of score and column in Section 3 here concern the entire numerical crossing test. The elementary [rectangle count](https://doi.org/10.4064/cm-3-1-50-57) also appears in [earlier window tests](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/vary-selector/windows.md) at `3f4cf0acfbd04c10782285618089db6f81e4c054`. I checked the program and cumulative indexes, focused semantic search, the published identifier above and the citing records around `arxiv:1011.3597`. The cumulative graph reported staleness. Coverage included the CS snapshot of 10 November 2026, arXiv 316 through 29 December, July 2026 Crossref matches and selected updates. Older references and outgoing links were incomplete. Priority is open.

[Calibrated.lean](Calibrated.lean) checks six local assertions, including threshold monotonicity, transfer weights, the simultaneous change at every score, the entry identity, rectangle cancellation and the two gap inequalities. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. [Exact checks](calibrated.py) exercise 6,144 marked-table entries, including 5,904 distinct-row gaps, using different banks, extreme points and mixtures within ties. They check the count on 18,521 rectangle-free four-by-four graphs. The geometric application to arbitrary lifts, counting proof and asymptotic implications are hand arguments. No independent verdict on this test.

```sh
t=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-common
python3 -B "$t/calibrated.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Calibrated.lean")
node graph/github_math.cjs "$t/calibrated.md"
```
