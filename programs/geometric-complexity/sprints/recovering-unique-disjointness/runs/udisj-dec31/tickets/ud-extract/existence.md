# Extracting a table when many prices see little motion

**EXTRACT · Author candidate for [slack](../../../../../../OBLIGATIONS.md).** Suppose the positive lift has polynomial size. Then the affine codimension of the addition, even after restricting to **any** common face and projection giving a correlation hull, is at most

```math
 O\big((\log n)^8(\log\log n)^2\big)
```

in that hull's own coordinates, where $n$ indexes the original size bound. The argument extracts the full table with one translation. It also applies to full-dimensional bodies with the quantitative bound below. A cost bound on two arbitrary lifts does **not yet** give the required control of motion.

[Selection lemma](selection.md) · [Conditional transfer and controls](transfer.md) · [Assignment](../../../../SPRINT.md)

## 1. Finite statement

Use $`R=C_n+Q`$ with any nonempty real polytope $Q$ and any real lift of $R$ with $b$ inequalities. Equations are free, the output is affine and fibers may be unbounded. Put $`N=n+1`$, $`D=\binom N2`$, $`m=k(k+1)/2`$ for an integer $`k\ge1`$. Use **signed edge coordinates** on labels zero through $n$. At a binary word these are $`y_{ij}=\eta_i\eta_j`$ with $`\eta_0=1`$ and $`\eta_i=1-2x_i`$. Thus $`y_{0i}=1-2x_i`$ and $`y_{ij}=1-2x_i-2x_j+4x_{ij}`$ for positive $`i\lt j`$. This affine change is invertible. Apply its translation to the target and sum only, and its linear part to the addition. One may negate all signs at once.

**Small projected diameter.** Suppose $Z$ has $`r\ge1`$ orthonormal rows in signed edge coordinates with

```math
 \sqrt r\ge 2^{13}m^2 J,\qquad
 J=\left\lceil\log_2(512 N/\sqrt r)\right\rceil,\qquad
 \sup_{q,q'\in Q}\|Z(q'-q)\|_2 \le \frac{1}{4\sqrt m}\sqrt{\frac r{64N}}.      \qquad (8)
```

**Exact alternative.** It suffices instead that $`r=D-\dim Q\ge1`$ and

```math
 \sqrt r\ge 2^{13}m^2\left\lceil\log_2\big(512(2r+1)/\sqrt r\big)\right\rceil . \qquad (9)
```

Under either condition there is one common exposed face, one translation $q$ there, and a lift of the **whole positive face** costing at most

```math
 b_* = b-D+m+3\binom m2 \ \le b.                                              \qquad (10)
```

Simultaneously tightening this lift on all $`2^k`$ columns gives residuals in $`[0,1]`$ with scales one on every nonempty row. Thus $`b_*+1\ge 2^{k/16}`$ by [the grouped implication](transfer.md#1-the-grouped-implication). Both hypotheses imply $`D\ge r\ge 2^{26}m^4`$, enough for the label and inequality budgets. Only the geometry of $Q$ enters the proof. A redesign changing $Q$ requires a fresh check of (8) or (9).

## 2. Reducing exact codimension to a small ground set

Under (8) skip this reduction. Under (9) write $`W=\mathrm{span}(Q-Q)`$ in signed coordinates. Choose $r$ independent edge columns of any matrix whose rows are a basis of $`W^\perp`$. Retain all their endpoints. If there is any unused label, retain one such label as an anchor, choosing zero if it is unused. The retained set includes zero and has size $`N'\le2r+1`$. Require every omitted label to have sign equal to the anchor's. If none is omitted there are no requirements.

Rewarding each required equality with its edge coordinate exposes a face. Its affine embedding from the smaller signed edge space copies edges to the anchor for omitted endpoints and uses constants on identified pairs. Write $L$ for the linear part. The restricted price rows through $L$ still have rank $r$. When there is an anchor none of the chosen independent columns touches it, so none receives a copied term.

Pick the price generically among prices exposing this face. Then every difference in the exposed negative face lies in the image of $L$. In general, if a target face has direction space $S$, its exposing prices contain a relatively open set in $`S^\perp`$ by strictness on the finitely many other vertices. Avoid the finitely many proper hyperplanes of negative vertex ties whose differences are outside $S$. This proves the inclusion even for a lower-dimensional addition. Here the target spans the full smaller edge space before embedding, as is clear in binary coordinates from the empty word, singletons and pairs.

Project the exposed bodies onto retained edges. The smaller negative differences are annihilated by the restricted rows since lifting them back by $L$ recovers the original differences. Orthonormalize the restricted row space in the smaller coordinates. The projected negative diameter is zero, so (8) holds at $`N'`$ by (9). The projection on the exposed sum is injective on its affine hull. Its direction space lies in the image of $L$. Subsequent faces lift back to faces of the original sum of the same dimension. Prices used successively on faces can be combined into one by sufficiently small positive perturbations on all three finite hulls. The cost accounting below uses the original value of $D$.

## 3. Choose the outside fixing and encode all products

Use (8) on the current ground set. Its $J$ equals that in [the selection lemma](selection.md#1-statement). Take the word $`\sigma`$, contraction $K$ and selected nonzero labels $I$ there. Reserve the anchor in Section 2 if it is present and nonzero, so even the omitted original labels will be fixed. Fix the other signs to $`\sigma`$ up to global reversal. Let $`X_i`$ for $`i\in I`$ indicate a flip from the word, using zero as reference. These bits and their pair products are affine readings on the signed edge space,

```math
 X_i=(1-\sigma_0\sigma_i y_{0i})/2,\qquad
 X_{ij}=(1-\sigma_0\sigma_i y_{0i}-\sigma_0\sigma_j y_{0j}
                +\sigma_i\sigma_j y_{ij})/4.
```

Distinguish $k$ selected labels as primary bits. In this section $`x_1,\ldots,x_k`$ denote their flip indicators. Give each of the $`\binom k2`$ remaining labels the value $`z_{ab}=x_a x_b`$ for its designated pair $`a\lt b`$. This can be exposed while retaining **all** binary primary words. Minimize the sum of the outside mismatch indicators and the penalties

```math
 x_ax_b-2x_a z_{ab}-2x_b z_{ab}+3z_{ab}.
```

Each is an affine reading including its constant. For $`z_{ab}=0`$ it equals $`x_ax_b`$. For $`z_{ab}=1`$ it is $3,1,0$ according as the two inputs sum to $0,1,2$. Thus only intended assignments attain zero. Let $F$ be the resulting target face with vertices $`c_B`$ indexed by the primary subsets $B$. Select a generic price exposing $F$ as in Section 2, so the negative face $H$ has direction space contained in $`S=\mathrm{span}(F-F)`$. The positive face is $`F+H`$. The directions of $F$ are described by the $m$ readings $`X_i`$ and their $`\binom m2`$ product readings since all other labels are fixed.

For row $A$ take the linear part $`w_A`$ of the sum of primary readings in $A$ minus twice the sum of the **stored bit** readings for pairs within $A$. On the entire face, the affine score is at most one. On $`c_B`$ it equals $`2t-t^2`$ for $`t=|A\cap B|`$, attaining one for $`t=1`$. The support slacks on $F$ are exactly $`(1-t)^2`$. The coefficient vector on the $m$ selected readings has Euclidean norm at most $`2\sqrt m`$. The face is taken first on all terms. No support outside that face is being asserted for the bare row prices.

## 4. Pay for the new rows before tightening

Pull back the final positive face to the original lift. Its image has dimension $`d=\dim F\le m+\binom m2`$ by the direction containment, and the original positive body has dimension $D$ because it contains a translate of $`C_n`$. The pullback has codimension at least $`D-d`$ in the affine hull of the lift, by passing to the surjection of direction spaces modulo the two face direction spaces. At least that many inequalities are tight throughout the pullback. Indeed at a relative interior point, motions in the common kernel of those rows inside the original affine hull are feasible in both signs for sufficiently small steps. They must stay in the maximizing face. Replace all those rows by free equations on this face. No vertex or boundedness of the fiber was used.

Write $`\ell_{ij}`$ for the linear part of $`X_{ij}`$. Add upper and lower bounds on each $`\ell_{ij}`$ valid on the whole positive face, for instance its extrema there. These are $`2\binom m2`$ redundant inequalities. The resulting presentation still gives exactly the positive face and costs at most (10). This step depends on the permission to replace the presentation within budget.

Fix any $`q\in H`$ and any one preimage per $`c_B+q`$. Tighten **every** right side to the maximum over these preimages. Call the projected body $T$. For any point $`z\in T`$, write $`z=c+q'`$ with $`c\in F`$, $`q'\in H`$ using containment in the old image. The two tightened bounds imply

```math
 0\le X_{ij}(z-q)\le1,\qquad
 f_{ij}=\ell_{ij}(q'-q)=X_{ij}(z-q)-X_{ij}(c)\in[-1,1].
```

This holds simultaneously for every selected pair. The point $`z-q`$ need not be a true correlation vector.

## 5. Bound the loss for every row

Write $d$ in this section for the vector of changes in the $`X_i`$ on $`q'-q`$, with affine constants dropped. Set $`X_i=0`$ for fixed labels and $`X_{ij}=0`$ for pairs touching a fixed label. On the target face each signed edge coordinate equals $`\sigma_i\sigma_j(1-2X_i-2X_j+4X_{ij})`$. By linearity the same difference identity holds on the entire direction space $S$, in particular on $`q'-q`$. In the notation of [the selection lemma](selection.md),

```math
 KZ(q'-q)=-2Vd+4Uf.
```

The contraction, (8) and the tightened bounds give (3). The shift in the row score is therefore at most $`2\sqrt m\,\|d\|_2\le1`$. For all $`z\in T`$,

```math
 w_A\cdot z\le h_F(w_A)+w_A\cdot q+1 .
```

Taking the support gives the desired upper bound on $`\delta_A`$. A retained singleton-intersection column gives the lower bound zero. This uses the **same** lift, columns, translation, and tightened body for all rows. The residual can change with the row but is independent of the column after reoptimization.

## 6. Consequence for cheap pairs

Take $`k=\lceil24\log_2 D\rceil`$ in the original problem. Whenever (8) or (9) holds, $`b+1\ge D^{3/2}`$ follows. More generally, choose $`k=\lfloor16\log_2(b+1)\rfloor+1`$ so the transfer would contradict the given positive budget. At every correlation face image, (9) must then fail or the negative body must have codimension zero. For $`r\ge1`$ its logarithmic factor is $`O(\log(2r))`$. Thus $`\sqrt r=O(m^2\log(2r))`$ implies $`r=O(m^4\log^2(2m))`$. For example first use $`\log(2r)=O(r^{1/4})`$ to get $`r=O(m^8)`$ and substitute back. This proves the stated codimension consequence for polynomial $b$. Every application starts from the cost of the given lift or a free face image. Costs from different applications cannot be added by this proof.
