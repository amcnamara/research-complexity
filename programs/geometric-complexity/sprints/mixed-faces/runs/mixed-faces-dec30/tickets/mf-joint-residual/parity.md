# Using both parities in the slope

**PAYMENT · [Slack](../../../../../../OBLIGATIONS.md) · Author result.** On the active body $`M_k`$ use $`p=m`$ and $`d=m^2`$. Fix **any** ordinary nonnegative factorization of the whole facet slack matrix of size $b$. Suppose a sublist of its factors on **all vertices** generates every mask of both parities by nonnegative combinations. The list is common to the positions, masks and parities. Its members may be arbitrary. Write $`n=(4+\epsilon)pd`$ for its size. Then, uniformly in $k$,

```math
 \begin{aligned}
 n=4pd,\quad m\ge6 &\quad\Longrightarrow\quad c_1(M_k)\le b+4pm,\\[0pt]
 n\ge4pd &\quad\Longrightarrow\quad
 c_1(M_k)\le b+O\big(\sqrt{\epsilon}\,pd+pm\big).
 \end{aligned}                                                          \qquad (1)
```

The payment definition is [Cells, Section 1](../mf-payment/cells.md#1-experiment-and-conclusions) at `daeb33e9c9659cc222ef1cebf4632d3bac7391f1`. The previous [two-parity argument](../mf-excess/cycles.md#3-a-different-sufficient-condition-that-survives-this-control) at `057c6a326f90139cc025bcdd27fe6a1e07042d96` gave error $`O((\epsilon^{1/4}+m^{-1/2})pd+pm)`$. Here both parities carry slopes. The main cost per label is at most $`(2+\sqrt2)d/4`$. This leaves a constant allowance for corrections.

## 1. Rectangles completed on the atoms

Fix one nonnegative representation on the list for each mask. Its value at an atom $`(j,x,y)`$ for a pair $`(a,c)`$, parity $e$ and mask $`\nu`$ is the indicator of $`(x_a,y_c)=(\nu_j,\nu_j\oplus e)`$. Normalize every factor nonzero on atoms to maximum one there. Each of its mask coefficients is at most one. Give a factor credit for the sum of coefficient times factor value over all mask rows and atom columns, divided by $`D_0=2^p4^m/8`$. Total credit is $`4pd`$.

Consider a contributing factor. Let $l$ count labels of positive atom support and let $u,v$ count distinct left and right positions in rows using it. Each represented label has one forced assignment on those $`u+v`$ bits. Each used pair has only one parity and fixes all $l$ represented mask bits. Hence the credit is at most

```math
 \frac{8luv}{2^{l+u+v}}\le1 .                                            \qquad (2)
```

Call a factor good if its credit is at least $`255/256`$. The others, including unused rows, number at most $`256\epsilon pd`$. For a good factor we have $`l,u,v\in\{1,2\}`$ since $`2s/2^s\le3/4`$ for $`s\ge3`$. All $uv$ pairs must occur since omitting one would lose at least a quarter of capacity.

Complete the good rectangle by using **all** compatible masks on every pair and the **whole** forced subcube at every represented label. It has area $`D_0`$. These completed rectangles are pairwise disjoint. Indeed a common entry would force an intersection of at least $`2^{p-3}4^m/2^6=D_0/64`$ entries. The common pair has at most three represented mask bits across the two factors, since the rectangles share a label. At the shared label the two forced assignments fix at most six bits since they share the pair. The two actual contributions sum to at most one on the intersection, so their deficits together would be at least $`1/64`$, contradicting $`2/256`$. This also bounds the number of good factors touching any label by $`8d`$, since each such rectangle takes at least $`D_0/2`$ of that label's $`4dD_0`$ entries.

## 2. The norm saving

At a test and pair $`(a,c)`$, in each label select the **two** cells with its prescribed side mismatching. They give one diagonal mask $P$ and one opposite mask $O$. Write $`D_j`$ for the mismatch literal at this pair and $`q_j`$ for the prescribed bit there. On all vertices,

```math
 P+O=\sum_j D_j,\qquad
 A_{ac}=(P-O)/2+\sum_j(1/2-q_j)D_j .                                    \qquad (3)
```

This is the paired reading of [Radius, Section 2](../mf-red/radius.md#2-a-shared-affine-payment-on-every-feasible-point) at `a43f110fe3779b652994747a04c86a705a589c6f` averaged with its opposite-parity version. The opposite signs multiply distinct factors at any pair on atom support. Add the $`4pm`$ literal rows. Grouping the same literal over its $m$ partners costs $`m\sqrt{m}/(2\sqrt2)=d/(2\sqrt{2m})`$ per label, using its atom norm $`1/\sqrt2`$.

Fix label $j$ and suppose it prescribes the left bank. The case of a right prescription follows by swapping banks. For a good factor represented here let $h$ count pairs whose selected mask of the applicable parity belongs to the **completed** rectangle. The norm cost of the mask slopes for this factor at $j$ is at most

```math
 \frac{\sqrt h}{2}\,2^{-(u+v)/2}.
```

Indeed the actual coefficients are at most one and the support fraction is at most $`2^{-u-v}`$. For $`h\gt0`$ charge instead $`2^{(u+v)/2}/(2\sqrt h)`$ to each of the $h$ selected positions on each atom of its completed subcube at $j$, taking expectations under independent fair words. This gives exactly the bound. At one atom and pair there is at most one charge. A charge requires a mismatch at the fixed bit, and only the selected parity of the actual two bits is then positive. Apply disjointness from Section 1.

Each charge is at most two. It is at most $`\sqrt2`$ unless $`u=v=2`$ and $`h=1`$. In a $`2\times2`$ rectangle, if the second left bit also mismatches at $j$, then $`h\ge2`$ whenever a pair is charged. At this label all four pairs would be selected with their applicable parities. At most one other represented label can constrain them. Its prescription is on just one side. Keeping the charged position on that side and changing the opposite position therefore preserves compatibility, since the parity in the completed rectangle at the new pair agrees across the labels. This gives the second pair.

Now fix a position, condition on a mismatch there and on the **whole** right word. In the remaining uniform left bits the charging subcubes are disjoint. Each is the full remaining cube if $`u=1`$, or a half specified by one other bit if $`u=2`$. A full cube costs at most $`\sqrt2`$ throughout. A lone half costs at most one on average. Two disjoint halves must fix opposite values of the same other bit, so on one half that bit also mismatches, costing at most $`\sqrt2`$. Thus the conditional average is at most $`(2+\sqrt2)/2`$. The conditioning mismatch has probability one half. Summing over positions gives the main bound $`(2+\sqrt2)d/4`$.

At exact list size all factors are good. Pay the center using half the loss through literals and $`(P+O)/(2m)`$ per pair. These intercepts cover every used slope positively. Equations (3) and the norm bounds prove the first line of (1) since

```math
 (2+\sqrt2)/4+1/(2\sqrt{2m})\lt1\qquad (m\ge6).
```

For instance, paired label factors need not be individual cells. On two labels and two bits per bank one can use 32 factors indexed by a four-bit assignment and one flip bit. Each is its pattern indicator at the first label plus the pattern with that common flip at the second. Every mask is recovered by selecting the compatible factors, because a prescribed pair determines the flip uniquely given the first pattern and both mask bits.

## 3. Controlling the exceptions before the tests

Take $`m\ge32`$, $`0\lt\epsilon\le1`$ and put $`\rho=\sqrt{\epsilon}`$. The other ranges in the second line of (1) follow by adding $`4pd`$ genuine cells. Use the label selection of [Masks, Section 3](../mf-excess/masks.md#3-suppressing-exceptional-contributions-uniformly-over-tests) at `d260543454b116f929afda70eeb3f32659321733` with a fixed norm margin.

Independently mark labels with probability $\rho$ and at each marked label prescribe the left bank at a single fair bit repeated everywhere. At each position the required mask bits for **both** parities there are now the same mismatch bit. For an exceptional contributing factor and one of its used pairs, call that pair possible if any compatible mask for the factor agrees with the marked choices. The probability is at most $`(1-\rho/2)^l`$. Let $`B_j`$ sum the atom norms at $j$ of each such factor once per possible pair. The actual exceptional cost at an unmarked label is at most $`B_j/2`$ for every future test that respects these changes. By (2)'s support count,

```math
 \mathbb E\sum_j B_j
 \le\sum_{\mathrm{exceptional,\ contributing}}
 luv\,2^{-(u+v)/2}(1-\rho/2)^l
 \le 1024\epsilon pd/\rho .
```

Here $`s2^{-s/2}\le2`$ and $`l\exp(-\rho l/2)\le1/\rho`$. Also mark every label with $`B_j\gt d/8`$, assigning it a fixed left prescription. This can only remove possible pairs. The expected count gives a fixed set $J$ of size $`O(\rho p)`$. Unmarked labels pay at most $`d/16`$ for exceptions. Section 2 still applies to the changed test. Literal charges are at most $`d/16`$. The total is below $d$.

## 4. Making the identities exact on the entire lift

Keep the ordinary factorization unchanged. For payments copy any listed row nonzero on atoms of $J$, setting those entries to zero and keeping **every non-atom entry**. This costs at most $`8d|J|+256\epsilon pd`$ by Section 1. Add the four cell indicators at each pair for each marked label on its atoms only, zero elsewhere. Use the changed mask representations on the modified list, then add the true selected indicator at each marked label. The resulting $`P',O'`$ give the true values on atoms and the changed masks on all other vertices. On a marked label each pair costs at most $`1/2`$ for the two half-slopes. Literal charges always use the true prescription.

Take the provisional slopes from (3) with the primed masks, and the provisional center $`L'=L/2+\sum_{a,c}(P'+O')/(2m)`$. Across **all** tests every error in the slopes or the center vanishes on atoms. On the other vertices it is a linear combination of the label masses and label bit means for labels in $J$, since each parity keeps its mixed coefficient. Thus the error space has dimension at most $`(1+2m)|J|`$.

For completeness use [Caps, Section 2](../mf-excess/caps.md#2-proof-by-extension-of-vertex-slacks) at `44161ca3316874fa38517fa717ad3a02eb9cbac7`. Its $`4pm+2p`$ additional rows give $`L=R^T+\lambda/2`$ with $`R^T`$ a nonnegative combination and $\lambda$ a common row positive exactly on non-atoms. For a basis $`e_l`$ of the error space add $\lambda$ and $`\lambda\pm\alpha e_l`$, nonnegative for small common $`\alpha\gt0`$. In

```math
 L=\beta L'+(1-\beta)R^T+
 \left((1-\beta)\lambda/2+\beta(L-L')\right)
```

take $`0\lt\beta\lt1`$ small enough to pay the last parenthesis with strictly positive weights on all these error rows. Indeed first use weights $`\beta|c_l|/\alpha`$ on the appropriate signs if $`L-L'=\sum_l c_l e_l`$, then spread the remaining positive weight on $\lambda$ and equally within the opposite pairs. Correct the slopes by signed combinations on the same rows at zero atom cost. If there are no non-atoms this correction is unnecessary.

All slopes in both cases of (1) have positive center support. A common open box follows by finiteness, and the affine hull of the output and factor columns as in [Exchange](../mf-excess/exchange.md) at `e2c927a31959d4b717d06ee3bd118a69e2f1e19b` makes every payment identity hold on all feasible points. One section over atoms was fixed before testing. This proves (1). Neither estimate requires that the originally given lift itself admit the payments.

## Checks

[Parity.lean](Parity.lean) verifies the overlap arithmetic, second-position choice, numeric margins and paired identity. The choice uses no axioms, and only `propext`, `Classical.choice` and `Quot.sound` occur across the file. [parity.py](parity.py) checks 73,008 capacity cases, 2,048 compatible two-label incidences, 56 ordered pairs of disjoint halves, 1,024 mask entries in the fused example and 1,024 mixed cell identities. The completion argument, norm accounting, probabilistic selection, cap application and asymptotics are hand proofs.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-joint-residual
python3 -B "$d"/parity.py
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Parity.lean")
node graph/github_math.cjs "$d"/parity.md
```
