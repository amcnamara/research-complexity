# Two centers on one admissible matrix

Here is the realization for [the joint reply bound](cut.md). The variable array $A$ is encoded by **which columns are enabled**. Every column, every map and the wiring are fixed while the mask varies. We use binary vector spaces. Named coordinates in sums of columns stand for their unit vectors.

## Dimensions and code

Take the [specified middle problem](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md#the-sufficient-statement) with $M=16P$, $h=g$, $m=M+2g$, $n=2M$, $`16\le g\le\log_2 P`$ growing. Write
```math
 \begin{aligned}
 u&=\lceil\log_2(n+2)\rceil,\quad b=\lceil\sqrt u\rceil,\quad
 h_0=\lfloor\log_b((P/1000)^{1/3})\rfloor,\quad s=b^{h_0},\quad S=s^2,\\[0pt]
 a&=\lfloor S/4\rfloor,\quad p=(16b)^{h_0},\quad
 N=4S\left\lceil(n+20S)/(4S)\right\rceil .
 \end{aligned}
```
Thus $`s=n^{1/3+o(1)}`$, $`S=n^{2/3+o(1)}`$, $`p/s=2^{O(u/\log_2 u)}`$ and $`s^3\le P/1000`$. Use $p$ centers each with $p$ versions. For each group of length $S$ of $Z=CY$ use the [product code](https://github.com/amcnamara/research-complexity/blob/b2eabb6e61424f6eee2ce8777f3eda50d526f4cb/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-amplification/codes.md#a-positive-decoder-with-missing-flags) on $`2h_0`$ axes. The short code can be systematic. It has full column rank by distance, so a change of message basis and a permutation of positions give the identity on $b$ positions without affecting distance or the positive decoder. Index each message group by $s$ rows and $s$ columns in row-major order. Its encoding is $`G Z_{\rm group} G^{\mathsf T}`$ for the $p$ by $s$ tensor encoder $G$ with $s$ specified systematic rows. Fix a center by the second encoded index. The fine versions are the first encoded indices.

Use as sender the systematic center for the **first column** and as receiver the systematic center for the **second column**. Thus **all** fine versions of each see linear functions of only the corresponding column in each group. In particular a receiver gets none of the coefficients of the first message column through these characters.

## Positions and projections

Put $`L_*=M-g`$ and let the old rank and the top length be
```math
 \begin{aligned}
 r &=4S\left\lfloor\frac{L_*-20S}{4S}\right\rfloor+2S,\\[0pt]
 K &=r-4a(s+1)-2a-2 .
 \end{aligned}
```
Use the first $K$ coordinates for top units. In the remaining coordinates, the last old pivot $X$ is position $r$. Reserve $a$ units $`U_i`$ at the even positions from $r-2a$ through $r-2$. Put $`G_0`$ at $r+1$. Choose $a$ different $`V_i`$ at even offsets $j$ from $r$ with $`16s\lt j\le S`$ and $`j\not\equiv1\pmod s`$. There are enough since at most $O(s)$ offsets are excluded among the $S/2$ even ones. For $`1\le l\le s`$ put
```math
                 O_l\ \text{at position}\ r+8S+1+(l-1)s .
```
These form the first message column of the first group after $r+8S$. All these positions precede $`L_*`$ since $`18S\le L_*-r\lt 22S`$. The two centers therefore look at a group in the prescribed coarse refresh, aligned without needing a second group.

Use a base map $C$ that reads the physical coordinates in order, with a small change for the terminal mark specified below. Pad to $N$ rows. At the sender use $`D_c=I`$. At the receiver use $`D_c`$ swapping $`U_i,V_i`$ for all $i$, leaving other positions alone. This is a permissible first-stage mixing on the block of length $4S$ with midpoint $r$, with identity second stage. Use identity at the other centers. The fine $`P_{cj}`$ can be any lower triangular invertible mixers within the first-stage blocks of length $4s$, with identity second stage. They may be different. Their leading equations are equivalent to the unmixed leading equations. All these choices respect the [two-stage bandwidth bounds](https://github.com/amcnamara/research-complexity/blob/b2eabb6e61424f6eee2ce8777f3eda50d526f4cb/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-amplification/codes.md#nested-projections-that-move-only-a-short-boundary). They witness an admissible family of trials. Their occurrence with high probability is not required by a universal interface theorem.

## Fixed permissions

The bottom system below is the contraction by the first $K$ always enabled units. Later ordinary columns and the mark will have extra top bits. Use $g$ enabled bottom zeros immediately after the units.

For every pair $i,l$ allocate two consecutive **even** pivot positions $`B_{il},J_{il}`$ in the segment from $K+1$ through $r-2a-2$. Allocate also two such positions $`B_{0i},J_{0i}`$ for each $i$. The number of even positions there is $2a(s+1)$. Use the array chains one at a time, in **decreasing** $l$ order in each chain, and then the chain indexed by zero in decreasing $i$ order. These are physical slot positions in increasing order after that indexing. Every interleaved odd position is a separate enabled unit.

* At pivot $`B_{il}`$ with $`i\ne0`$ give both choices
```math
              B_{il}+B_{i,l+1}+\lambda(J_{il}+O_l),\qquad \lambda=0,1 .
```
Use just $`\lambda=A_{li}`$, then at the position of $`J_{il}`$ use its forced unit. Omit $`B_{i,s+1}`$.
* At pivot $`B_{0i}`$ give both choices
```math
              B_{0i}+B_{0,i+1}+\lambda(J_{0i}+V_i),\qquad \lambda=0,1 .
```
Use just $`\lambda=x_i`$, followed at its own position by the $`J_{0i}`$ unit. Omit $`B_{0,a+1}`$.
* At pivot $`U_i`$ use $`U_i+V_i+B_{i1}`$. At pivot $X$ use $`X+B_{01}`$. Use each intervening odd unit, including the one before $X$.

In each choice slot order the zero variant before the one variant. Immediately before the tested physical boundary provide one optional extra permission with bottom $`G_0+O_1`$. The low tests disable it, the high tests enable it. Add fewer than $S$ disabled bottom zeros just before that permission so the boundary index is divisible by $S$. After the boundary use a compulsory copy of $`G_0+O_1`$ and then ordinary units at successive positions $`r+2,\ldots,L_*-1`$.

The mark has bottom $T$, the unit at $`L_*`$. At the end of the active system enable either another column with bottom $T$ or one with bottom zero, disabling the other. No earlier column has this component. The two signs therefore occur with the same entrance data. The active bottom pivot count on the low tests through $`L_*-1`$ is $`L_*-1-K`$. The extra high column has the same bottom as its later copy. It adds one to count and no final rank. Thus full weight is $M$ or $M+1$ and nullity is $g$, $g+1$ or $g+2$. This lies in the required range. The pivot and terminal sign assertions hold after arbitrary top bits are included.

## Goodness at every prefix

Write $`t_{\rm mark}=T+u_{\rm top}`$ for the full mark, including its fixed top part. Use $`C(t_{\rm mark})`$ equal to the unit at $`L_*`$ plus ones at all odd positions below $`L_*`$ other than $`G_0`$ and any $`O_l`$. On every unit except $T$ the map $C$ reads the corresponding unit. Equivalently $`C(T)=C(t_{\rm mark})+u_{\rm top}`$ before padding, so even during the first $K$ steps the prescribed mark entries are visible. This is invertible through $m$ before padding. Call those selected odd positions spacers. They have their own unit pivots and are never targets of a chain term.

In the base or either center order, projected rank at any prefix and any row cut $v$ is exactly $`\min(v,\rho)`$ for true prefix rank $`\rho`$. Here is the pivot check.

* During the top units the statement is immediate. Afterwards erase all top tails by the units. The bottom zeros change nothing. The predecessor in each reverse chain is already a pivot. Subtracting earlier columns leaves the indicated pivot and only later components. In the swapped order even the earliest possible $V$ target is after all chain pivots. At a $`U_i`$ column the two positions $`U_i,V_i`$ have the same coefficient, so the swap leaves its pivot intact. Only output components can remain after clearing the chain.
* At $X$ there may be earlier entries from the request chain in the swapped order. They are at the old $U$ positions and clear against those pivots, which do not touch $X$. The $`G_0`$ pivot is next, with the later copy dependent if both are enabled. When the suffix units at $`V_i`$ arrive, in the swapped order they clear against the previous $`U_i`$ pivot and leave the required new pivot and possibly later $O$ components. By the time $O$ positions arrive all those $V$ positions are past. Every remaining unit has its own pivot. The terminal $T$ clears its spacer entries. Disabled final fillers leave the rank unchanged.

For the [common sequence condition](https://github.com/amcnamara/research-complexity/blob/b2eabb6e61424f6eee2ce8777f3eda50d526f4cb/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-amplification/codes.md#one-common-sequence-with-surplus-dimension), also check injectivity on the actual span enlarged by the mark and the **next column**, even a disabled one. The next independent pivot has the next leading position, except for a possible unselected mate immediately after the enabled zero variant. Subtract the latter and the mate gives the fresh $J$ pivot and an output or $V$ tail. That $J$ is just two positions ahead. This is why the temporary unit was included. Bottom zeros and duplicates already lie in the span after the top. During the final fillers $`\rho+s\ge m`$, so the entire map is visible. The mark is distinguished through $`\rho+s`$ whenever $`L_*`$ itself is visible, apart from the case of an actual copy where no additional direction is needed. Earlier, among positions $`\rho+3`$ through $`\rho+s`$ there is a fresh spacer, since only $`G_0`$ and the widely spaced $O$ positions are skipped among odd positions. No previous or next column touches that spacer. This proves injectivity at fine slack $s$, hence also at $S$, in the base and center orders. Surjectivity with the required slack follows from the exact ranks.

For example take $`f=2\lceil\sqrt{48u}\rceil`$, $d=f+6$, $q=g+d+f+6$ and $32u+1$ lists and maps per version. The lists may be **arbitrary and independently chosen**. The leading projection of $W$ at true rank is an isomorphism, so every list covers all names. At each row index $v$ let $`Z'=D_c Z`$ and take the label
```math
               \left(z,\ (Z'_{v+j}+\sigma_j Z'_v)_{1\le j\le g}\right)
```
with zero padding, using zero at position zero. Each map uses a fixed shear word $`\sigma`$ in its relative window. It is good at every eligible prefix, list and rank. A homogeneous difference with label zero has $z=0$, hence its first $v$ center entries are zero by (1) of [the interface](cut.md#operation-and-quantifiers). The label then clears another $g$ entries. This kills the difference by exact projected rank when $`\rho\le v+g-1`$. This applies even to nontrue indices. All witnesses use permissible linear maps.

## The records at the boundary

At low rank $r$, erase the common top and read the variables $X,U,V,O$ as coordinate values. If the chain and temporary pivots are set to zero, the old image satisfies
```math
                    V=U+xX,\qquad O=A U.                       \qquad (2)
```
Indeed the zero equations at the $B$ slots propagate each primary coefficient along its whole chain. Each $J$ unit cancels the associated choice bit. More generally, for arbitrary prescribed earlier pivot values the equations give
```math
             V=U+\psi_x,\qquad O=\Phi_A(U) .                    \qquad (3)
```
Here $`\psi_x`$ also uses the earlier prescribed values and $X$ but no array bit, and $`\Phi_A`$ also uses earlier prescribed values but no request bit. The $B$ coefficients are determined by the primary coefficients and the prescribed $B$ entries alone. The $J$ coefficients adjust independently without affecting these two displays. Earlier top values are prescribed directly because of the full top space.

Fix any base name including zero, any list and any $z$. All prescribed leading values are constants determined by those choices. All old feasible pairs are obtained this way because the leading map is invertible.

* At the **sender**, $U$ is prescribed. Only $V$ can vary with $x$. These positions are outside the literal window even with the allowed extra $s$, and outside the first message column seen by that systematic center. Every coded record of every version, including all its labels and the zero name, is independent of $x$.
* At the **receiver**, $V$ is prescribed. This determines $U$ using $x$ alone. Only $O$ can vary with $A$. These positions are outside the literal window and confined to a message column invisible to the second systematic center. Every receiving record is independent of $A$. The whole actual $Z$ through $r+8S$ is also independent of $A$.

These statements concern entire label-conditioned tables. In particular arbitrary local preprocessing cannot break them. Even if one supplies all additional individual raw image-coordinate signs at the sender, each such flag is pure. At a label, $z$ is fixed and feasibility is constant because the label ignores $V,O$ there. Each coordinate is then a constant, a function of $A$, or a function of $x$. Combining opposite kinds of raw flags is charged in that expanded model.

Use receiving name $`e_X`$ with $z=0$. The prescribed receiver values include $X=1,V=0$. Thus $U=x$, $O=Ax$. At this row all positions just after $r$ seen by the receiver label are zero, so the label is fixed. The sender must answer at auxiliary zero on **this very vector**. Its long request has the leading $X$ and $U=x$ terms. At any sending version the label of this vector contains its own shear word $`\sigma`$ since $`Z_r=1`$ and the next $g$ positions are zero. Take different words for at least two versions. One cannot substitute the receiving label. The $s$ systematic fine versions return the $s$ positions $`O_l`$ as claimed.

## False count and strict omission

Let the low count be $w=K+g+(r-K)=r+g$. At the high mask just after the optional extra, the same slot $(w,r)$ has actual count and rank $w+1,r+1$. It meets the rank and count bounds, and the suffix still completes the low count to $M$. The scalar query can still use the old genuine pair above. At this slot take, in one list, just the original low tables. This is a valid subrecord because the high span contains the old span. At the zero name with $z=0$ the label for $`G_0=1`$ is missing, although the column $`G_0+O_1`$ exists. In another list one can keep the whole table at that index. In particular the two $`G_0`$ values would give opposite first replies in the same fiber. The labels separate them. Both lists can cover every name and can be chosen independently, and no data need be dropped at the true pair. These choices test the inductive contract. An implementation may generate additional flags on a false count.

## Global matrix conditions

The number of bottom directions used is at most $`L_*-K`$, and $`m-K=L_*-K+3g\le P+3g`$ eventually by $`s^3\le P/1000`$ and $S=o(P)$. We have $`K\ge2M/3`$. The ordinary positions beyond the units before final disabled fillers number at most
```math
             g+(L_*-1-K)+a(s+1)+S+3 .
```
The extra $a(s+1)$ counts unselected mates. Thus if $`F_0`$ counts remaining fillers then $`m-K-F_0\le-M/2`$ eventually. Use independent uniform top bits for every ordinary non-unit slot and the mark. Use independent full columns at the $`F_0`$ disabled positions. [The simultaneous estimates](https://github.com/amcnamara/research-complexity/blob/cb93c1fc03eb26e267d7410b0ead264c0819664a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-nullity-guards/strips.md#one-matrix-both-signs) bound the probabilities of a short dependence, a short row or rank loss, and excessive subset loss respectively by
```math
            2^{M/3-K},\qquad 2^{M/3+m-K-F_0},\qquad
            4\cdot2^{2M+1-\lceil3\sqrt M\rceil^2}.
```
The estimates follow by counting supports through $M/32$, using independence on fillers for nonzero functionals and using the uniform top rectangle after eliminating selected units for each subset. Hence **one** fixing has full row rank on the augmented matrix, every nonzero row combination and nonzero dependence of weight above $M/32$, and rank at least $`\min(m,|J|)-P-3g-\lceil3\sqrt M\rceil`$ on every column subset $J$ including those with the mark. The fixed matrix, mark and trial choices therefore work simultaneously on every tested array and request.
