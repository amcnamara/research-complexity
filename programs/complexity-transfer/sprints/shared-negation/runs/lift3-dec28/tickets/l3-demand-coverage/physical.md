# A physical lower bound from indispensable future terms

**STRESS · gadget · candidate.** There is a fixed matrix, fixed mark and fixed scan in [the exact middle problem](terminal.md) on which the following demand-specific implementation needs $`M^{4-o(1)}`$ physical gates. This counts **distinct Boolean wires forced by legal inputs**. It allows arbitrary sharing between projections, cuts, admissions and votes, and free choice of the covering reader after seeing the entire mask. At each cut just one common reader for the individually required terms of one expression suffices. There is no requirement that any one trial succeed through the scan.

The price is for **explicit coordinate answers** with a local fidelity requirement. An implementation that never exposes these answers, or suppresses them on otherwise identical projected images, is outside the result. The lower bound does not follow just from the number of trials. In particular the [pinned single-mark construction](pin.md) can compute corrections from unit tables only when requested, and can lose true-path coverage in a particular trial. A separate implication to the model below would be needed to price all such implementations.

## Model and bound

Write $`P=16v`$, $`M=16P`$, $`h=g`$, $`m=M+2g`$, $`16\le g\le\ell=\log_2 P`$. The growing dimension allowance $H$ can be any positive integer bounded by a fixed power of $`\ell`$, including constant choices. Set

```math
 d=\left\lfloor P/(128(H+1))\right\rfloor,\qquad
 b=H+1,\qquad N=\lfloor d/b\rfloor .
```

Use $N$ specified cuts. At each cut, before the mask, fix any polynomial number of readers, with no restriction on the fixed polynomial degree. A reader specifies **any** linear map $Q$ on the ambient vector space and any subset of the future names for which it reports answers. All may depend on the matrix, mark and cut. A common span of auxiliary directions can be included by quotienting the output of a map by their sum. For actual enabled prefix span $S$, the requested lifts of column $v$ are

```math
                 \{Y\in S:QY=Qv\}.                               \qquad (4)
```

Only the following conditions are used, on masks of weight $M$ and nullity $g$.

1. **Demand.** On each positive in the test family below, at each cut at least one reader has $`\dim(S\cap\ker Q)\le H-1`$, names the future operands used in some representation of the mark, and supplies a nonempty (4) for each. It suffices to require this for the compulsory columns identified below. The choice can change arbitrarily with the input and cut. No onto condition is imposed here.
2. **Fidelity.** A reader so used has a wire for the one-sign answer in each of $d$ specified ambient coordinates of each such named request. At that cut on any test word of the **same prefix count and rank** with the **same projected image** $`QS`$ as the use, if every lift in the nonempty (4) has the same bit in that coordinate, the wire must have that bit. Nothing is required if both values occur. Reporting one actual lift, reporting possible signs or materializing any coordinate-wise selection from the true possibilities satisfies this rule. It suffices that comparisons with the use be required on the explicit probes constructed below. There is no requirement on missing names, smaller images or dead states.

The positive circuit sees only the ordinary mask. No permission for a projection, basis, rank, sign, coverage or selector flag is furnished to it. Even counting arbitrary binary Boolean gates, free fan-out, inputs, constants and depth, these conditions force

```math
      \Omega\big(N(d/H^2)d^2\big)
              =\Omega\big(P^4/(H+1)^7\big)                       \qquad (5)
```

gates. In particular no fixed power improvement below four follows from reducing the requested name set within this model. The conclusion permits choices based on the future without billing for the choice. A universal admission guarantee on every reader and input is unnecessary. What matters is retaining each particular report when moving a used reader to a different realizable prefix with the **same** projected image. A history-dependent admission can break this premise.

## The scan and the true demands

Take $`K=15P`$ top units. Specify bottom parts of the other columns for now. In the remaining $`P+2g`$ coordinates take disjoint sets of units

* $`u_1,\ldots,u_d`$ spanning $U$,
* $`c_1,\ldots,c_d`$ for the cut positions,
* $`z_1,\ldots,z_d,z'_1,\ldots,z'_d`$ for future choices,
* $`f,f'`$ for the sign, and $`L_0=P-4d-1-g`$ spare units.

Denote $`\sum_j z_j`$ by $`\sigma`$. Fix a set $W$ of $`2H+10`$ distinct $u$ units. They serve as possible shifts. Fix $`64d`$ vectors of $U$ containing a basis of each hyperplane and each codimension-two subspace of $U$. Independent fair vectors work. Each pair of independent equations together with a third independent functional has a witness with bits zero, zero, one except with probability $`(7/8)^{64d}`$. Union over at most $`2^{3d}`$ triples suffices. The analogous two-functional test covers hyperplanes.

Use this order, with one column per listed choice.

1. Take the $K$ units, the $`64d`$ vectors, and for each $j$ and $`w\in W`$ offer $`z_j+w`$ and $`c_j+w`$.
2. Now process $d$ positions in blocks of $b$, ignoring any incomplete last block for cuts. At position $j$ offer $`c_j`$, all $`c_j+c_h`$ for other indices in the same block, and $`\sigma+w`$ for $`w\in W`$. The cut with index $i$ is after position $`i=b,2b,\ldots,Nb`$.
3. For each $j$ offer both alternatives $`z_j+\beta_j u_j`$ and both alternatives $`z'_j+\beta_j u_j`$, $`\beta_j\in\{0,1\}`$. Also offer $`u_j,u_j+f,u_j+f'`$ and a further copy of $`c_j`$. Finally include the spares and $`2g-1`$ zero bottoms.

All nonunits here, including the mark, get independent fair **tops**. The bottom of the mark is

```math
                   t_0=f+\sum_j(c_j+z_j+z'_j).
```

The displayed ordinary choices number at most $`16P+(103+7H)d+2g`$ for large orders. Fill the rest of the $`2M`$ positions, at least $`14P`$, with independent uniform full columns. They stay disabled in these tests. The [three simultaneous support and rank estimates](vote.md#paired-choices) give a legal fixed lift before any readers are specified. Repeated bottom parts need cause no short dependence after lifting. In span computations the enabled units absorb every top. For arbitrary $Q$ below the **whole** ambient space is still used.

For each nonzero functional $x$ on $U$ and each word $`\beta`$ of length $d$, enable the units, an early basis of $`\ker x`$, one $`c_j`$ at each of the $d$ positions and the two choices indexed by $`\beta_j`$ in the future for each $j$. Choose an index $l$ with $`x(u_l)=1`$ and enable $`u_l,u_l+f`$ from the future. Add all spares and $g$ zero bottoms. These masks have size

```math
                  K+(d-1)+d+2d+2+L_0+g=M .
```

Rank is $`M-g`$ by the private coordinates, the hyperplane escape and the free top. Every representation of the mark uses all enabled $c$ and both choices at every future pair by their private coordinates. Their $U$ shifts cancel. The $f$ coordinate forces $`u_l+f`$, and applying $x$ now forces $`u_l`$ as well. The sum on these columns has exactly the bottom of the mark, giving a positive. Replacing the second special column by $`u_l+f'`$ gives a negative of identical size and rank. Enabling an extra $`\Delta`$ zero bottoms gives both signs at every higher layer through $`\Delta=g-1`$, with nullity $`g+\Delta`$.

At cut $i$ put

```math
 V_i=\mathbb F_2^K\oplus U\oplus\mathop{\mathrm{span}}\nolimits(c_1,\ldots,c_i),
 \qquad S_i=V_i\cap\ker x,\qquad s_i=K+d-1+i ,
```

extending $x$ by zero. Count and rank both equal $`s_i`$. For any reader used here let $`D=\ker Q`$, $`A^*=D\cap V_i`$ and $`A=\mathrm{pr}_U A^*`$. The demand for $`u_l`$ implies

```math
   x(A)\ne0,\qquad QS_i=QV_i,\qquad 1\le\dim A\le\dim A^*\le H .   \qquad (6)
```

Indeed subtract its lift from $`u_l`$. This supplies a direction of $`A^*`$ outside the hyperplane, and its intersection with the hyperplane has dimension at most $`H-1`$. Moreover all $`Qz_j`$ and all later $`Qc_h`$ belong to $`QV_i`$ by the other compulsory terms. For any such column take a representative in $`V_i`$ and use its $U$ projection modulo $A$. Representatives of full lifted ordinary columns include their tops, which do not change those classes.

## One choice word and many different planes

Fix one $`\beta`$ working for all polynomially many readers as follows. Discard any incapable reader by the consequences above that do not involve $x$ or $`\beta`$. For the unprimed future columns the $U$ classes of representatives have form

```math
                 v_j=p_j+\beta_j u_j\pmod A .
```

Here $`p_j`$ represents the pure $`z_j`$. For a uniform word their rank is at least $`d/8`$ except with probability exponentially small in $d$. Indeed expose $`\lfloor d/3\rfloor`$ bits, at each step choosing any fresh index with $`u_j`$ outside the span of $A$ and the classes already exposed. There is one because the used units and previously exposed classes together with $A$ span dimension at most $`2d/3+H\lt d`$. At least one value of the bit raises rank. The lower tail is bounded by that for independent fair bits by coupling, giving the claim. Union over the actual menu and cuts fixes the word. The argument even allows $`\exp(o(d))`$ readers.

Hold this word fixed. By (6) the $A$ spaces of used readers at each cut span $U$, since otherwise some nonzero $x$ sees none. Greedily take $`\lfloor d/(64H)\rfloor`$ readers, each adding a direction to the previous span. Their total span $G$ has dimension at most $`d/64`$. Keep a largest group of equal dimensions $`\dim A`$. It has size $`\Omega(d/H^2)`$, and the spaces of different readers in it are incomparable. For each retained reader keep $`\lfloor d/16\rfloor`$ unprimed compulsory names whose representatives are independent modulo $G$. This is possible by the rank estimate. Denote a kept name's $U$ representative by $v$. In particular $`v\notin G`$, and two kept names in the same reader have independent representatives modulo $G$.

The wires to separate are indexed by cut, retained reader, kept name and one coordinate $`z_k`$, $`1\le k\le d`$. Their number gives the left side of (5) before subtracting the input and constant wires. We next construct, for **each pair** of indices, a legal mask forcing opposite bits.

## Probes within a cut

Write $`\pi=(X,Y):U\to\mathbb F_2^2`$ for two independent rows extended by zero to $`V_i`$. Choose an early basis of $`\ker\pi`$ in place of the hyperplane basis and add the early column $`z_k+w`$ for one $`w\in W`$. Through cut $i$ use all ordinary $c$ positions as before. The new span has count and rank $`s_i`$. In this paragraph let $p$ represent the pure $`z_k`$ in $U$ for the reader. The projected image is still $`QV_i`$ if $`\pi(A)`$ and $`\pi(p+w)`$ span the two-bit space. In fact the missing directions of the flat are exactly its two equations, corrected by $`A^*`$ and the extra column. The possible $`z_k`$ values of lifts are exactly those $`\lambda`$ for which

```math
                   \pi(v+\lambda(p+w))\in\pi(A).                  \qquad (7)
```

This follows by subtracting the representative of the extra column and then adding an element of $`A^*`$ to reach the flat. All other $z$ coordinates are zero. In particular if $Y$ kills $A$, $X$ sees $A$ and $`Y(p+w)=1`$, the image is full relative to $V_i$ and the forced answer is $`Y(v)`$.

**One reader.** Choose $Y$ killing $A$, taking one on the first representative, and taking zero on the second if the coordinates coincide. In the latter case the names are distinct. Choose $X$ seeing $A$. Choose the shift outside the span of $A$, the two representatives and $p$ so that its value under $Y$ may be set to make $`Y(p+w)=1`$. Here and below choose the shift before extending the partially specified rows to all of $U$. For unequal coordinates use the first index for $k$. This forces one and zero.

**Different readers.** Use the first coordinate for $k$. Write primes for the second reader. Choose $Y$ killing $A$, seeing $`A'`$, and taking one on $v$. Choose $X$ killing $`A'`$, seeing $A$, and taking zero on $`v'`$. Each choice is possible by incomparability and independence from $G$. Choose $w$ outside the span of $`A,A',p,p',v,v'`$, possible by the size of $W$. Prescribe $`Y(p+w)=X(p'+w)=1`$. The first reader now gives one, the second gives zero on that same coordinate by the exchanged row roles. If it asks for a different coordinate its answer is zero anyway. Both images are unchanged.

## Probes across cuts

Let $`i\lt j`$. Unprimed letters refer to the earlier reader. In the last block of $b$ positions through $j$, choose a nonzero row $r$ on the block killing the projection of $`(A')^*`$ to these positions, possible since $`b=H+1`$. Pick $h$ with $`r_h=1`$. Extend $r$ by zero elsewhere. At the **earlier** prefix take the codimension-two basis as before, with $`c_h+w`$ in place of the extra column, and all $`c_l`$ through $i$. This will force every early $z$ answer zero.

After $i$, take the ordinary $c$ positions up to the last block. In that block take $`c_l+r_l c_h`$ for each $`l\ne h`$ and $`\sigma+w'`$ at $h$. At the later cut the columns other than this last type span the flat in $`V_j`$ defined by

```math
           \pi\big(\mathrm{pr}_U y+r(y)w\big)=0 .                \qquad (8)
```

Indeed each satisfies it and the clock parts form a basis together with the earlier $`c_h+w`$. The small flat in $U$ supplies the remaining dimension. The extra vector has all $z$ bits one. Thus if its coefficient is forced one, **every** later queried $z$ bit is one.

Let $p$ be the earlier $U$ representative of $`c_h`$. For the later reader choose representatives of its kept name and of $`\sigma`$ in $`V_j`$ with $U$ parts $`v',p'`$ and $r$ values $`\nu,\mu`$. They exist by (6) and the compulsory terms. By the choice of $r$, the space $`A'`$ in (7) stays unchanged under (8), while the two representatives become $`v'+\nu w,p'+\mu w`$.

Choose nonzero $`a\in A`$, $`a'\in A'`$. Choose $w$ outside the span of $`A,A',p,p',v'`$ and $`w'`$ outside this enlarged span. Choose $Y$ killing $`A'`$ and satisfying

```math
          Y(v'+\nu w)=Y(p+w)=Y(p'+\mu w+w')=1 .
```

The first two vectors are nonzero modulo $`A'`$. Any two nonzero binary vectors admit a common functional taking one on both, including if equal. The fresh shift gives the third equation. Choose $X$ with

```math
                 X(a')=X\big(a+Y(a)(p+w)\big)=1 .
```

Again both vectors are nonzero. The rows are independent since they differ on $`a'`$ and $Y$ is nonzero. The earlier determinant on $`a,p+w`$ is exactly one. So the earlier projected image is full and every actual lift has zero $z$ coordinates. At the later cut $Y$ kills $`A'`$, the other row sees it and the last extra coefficient must be one by (7) applied to (8). Both counts and ranks are the required ones. This separates the cuts without charging a copy for time or assuming that a dead slot has a particular value.

## Finish the masks and count physical gates

For any probe close all intermediate choices as specified up to the last tested cut, then extend its independent columns to rank $`M-g`$ using only later positions. The available last group contains units of every displayed bottom summand in its span, including all $c$ positions and the $z$ positions with zero shift. Together with the top units it has sufficient rank. Select rank-increasing positions one by one, then add $g$ zero bottoms. This gives a promised mask of size $M$. All observations in a comparison therefore occur on one legal input. The fidelity condition allows either sign on the completed input.

A single Boolean wire cannot take opposite values on the same input. Consequently all the selected wires are distinct, regardless of how a circuit computes or combines them, including free reuse of any admission, selector, table or vote gate. Subtracting the $`2M`$ inputs and two constants leaves (5). Counting a free opposite polarity as well would only divide the wire bound by two.

The argument establishes a physical obstruction even if each cut chooses a fresh projection, auxiliary space and restricted name set from its menu. It fixes the scan order. It does not prescribe an order for computing the circuit gates. A scheme carrying only joint sums can skip the paired terms, which cancel in the mark expression. Even a single terminal check of the permission for a column with $f$ separates the restricted positive and negative families. The proof uses other compulsory **observations** on different masks, so it gives no lower bound on that one decision alone.
