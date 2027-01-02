# Arbitrary revealed labels on a surviving window

DESIGN · [pin](../../../../../../OBLIGATIONS.md) · author candidate · [Lean](Probe.lean) · [checks](probes.py)

The [first-position result](aligned.md) concerns the aligned cuts of the independent copy and recovers the conditional equations. Here let every edge choose **any physical label**. A sufficiently rich surviving window still forces the weighted reinserted pairs to agree with the entire parent. It need not force any particular label to be used. The distinction matters when choosing the screen.

## Statement

Use $s$ slots and $k=3s$ labels, partitioned into $s$ groups. At least three are large, all of size $`n\ge8`$ divisible by four. For now the rest are singletons. Use an ideal normalized parent with one hit per group in the moment sense of [the aligned setting](aligned.md#setting-and-conclusion). In particular any group has total singleton mass one, no internal pairs and the full cross identity $`z(x,G)=h_x`$ for every outside $x$.

An edge $e$ has weight $`w_e\ge0`$, an arbitrary label $`i_e`$ in group $`J_e`$, and a normalized child on these labels with $s-1$ slots, nonnegative entries and **safe on all cuts**. As usual its means sum to $s-1$ and its row sums are $(s-2)$ times the means. It need not be genuine. No conditional identities, prescribed reveal weights, or even a zero at the revealed label are required. Write $`W=\sum w_e`$. On the surviving probes assume only

```math
       \sum_{e:\ i_e\notin S} w_e F_e(S) \le F(S)+\eta,             \qquad (1)
```

where $F$ is the ideal parent loss. This includes a one-sided test on any observed parent within $`\eta\ge0`$ from above on these readings. The same family is used for all survivors. Allow missing fraction at most $1/8192$ separately in each space below.

* For every group $G$ and distinct large group $H$ take $`S=G\cup T`$ with $T$ uniform in $H$ at each of the three sizes $n/2,n/2+1,n/2+2$.
* For every two distinct large groups take $S$ consisting of three quarters of each, independently uniform at those sizes.

For $`\eta=0`$ and $`W\ge1`$, we have $W=1$. For each positive edge, the child has no mass left in $`J_e`$ and has exactly one full hit in each other group in the moment sense. **Reinserting $`i_e`$ and averaging recovers every parent singleton and pair.** This is a conclusion from missed losses alone. The following proof gives a polynomial error estimate as well.

## Full groups from surviving zeros

The first family consists of ideal ties. Fix $G,H$ and aggregate $`w_e F_e(G\cup T)`$ only over edges whose revealed group is neither one. This gives a nonnegative multilinear quadratic on $H$, at most $`\eta`$ at surviving points. For any two labels $x,y$ of $H$, take uniform $T$ of size $n/2$ avoiding both and add either, neither or both. Each marginal is uniform on the corresponding layer conditioned on that two-bit pattern. All four conditioning probabilities exceed $1/8$ for $`n\ge8`$ by sampling without replacement. A union bound supplies a completely surviving square.

Second differences therefore give pair coefficients of absolute value at most $`2\eta`$. A surviving first difference gives linear coefficients of absolute value at most $`(1+2n)\eta`$. Using one surviving value bounds the constant by $`K\eta`$ with $`K=8n^2`$. For each $G$ use two different large partners excluding $G$. Every edge missing the entire group $G$ is included at least once. All child losses at $G$ are nonnegative, giving

```math
 \begin{aligned}
     L_e&=\sum_{G\ne J_e} F_e(G)
         =h^e(J_e)+\sum_{G\ne J_e}z^e(E(G)),\\[0pt]
     \sum_e w_e L_e&\le B,\qquad B=2sK\eta .
 \end{aligned}                                                     \qquad (2)
```

The equality is just the singleton total. Thus at zero error the revealed group empties. Every other group has zero internal pairs and loss zero, hence singleton total one. To see the cross identity, add any outside label to that group. Safety implies its row into the group is at least its mean. Summing over all outside labels gives equality by the degree equations.

## Rectangle accounting, including nonzero errors

Give the child a new compulsory symbol in $`J_e`$ paired with all old labels by their child means. Call this reinserted state $(h',z')$. Select the symbol exactly when $`i_e`$ is selected in a probe. This convention covers an occupied reveal row without a diagonal pair. Every cut of the enlarged state is safe, since cuts containing the symbol have loss equal to the nonnegative child internal pair sum. When $`L_e=0`$ the symbol can simply be identified with $`i_e`$.

For any group $G$, including the new symbol if appropriate, (2) gives

```math
       |h'(G)-1|\le L_e,\qquad
       z'(E(G))\le sL_e,\qquad F'(G)\le sL_e.
```

For $`G\ne J_e`$ use the difference between internal mass and loss. For $`J_e`$ use that pairs touching its residual labels total at most $`(s-2)h^e(J_e)`$ in the child. Each outside discrepancy $`z'(x,G)-h'_x`$ is at least $`-sL_e`$ by adding $x$ to $G$. Their sum is $s(h'(G)-1)-2z'(E(G))$. Hence on any outside subset $U$,

```math
             |z'(U,G)-h'(U)|\le A L_e,\qquad A=(k+4)s .            \qquad (3)
```

This follows by using the lower bound on the complement for the upper estimate.

Take selected portions $U,V$ of groups $G,H$, with complements $X,Y$ in the respective groups. Collapse the compulsory symbol to its label when indexing cross pairs. The difference of the reinserted loss at $`U\cup V`$ and $z'(X,Y)$ is

```math
  1-z'(G,H)+z'(U,H)-h'(U)+z'(G,V)-h'(V)+z'(E(U))+z'(E(V)).
```

Its magnitude is at most $`(3A+1+2s)L_e`$ by (3). If this edge hits the cut, its entire reinserted loss is at most $`sL_e`$, since child pairs touching the residual revealed group and internal pairs of the other group suffice. Thus dropping those edges costs at most $sB$ in total. In the ideal state the analogous loss equals its omitted rectangle exactly.

Put $`\tau=\eta+6AB`$ and let $D$ on $`G\times H`$ be the ideal cross pairs minus the weighted reinserted cross pairs. Then

```math
       D(X,Y)\ge-\tau\quad\text{on survivors},\qquad
       |D(G,H)-(1-W)|\le\tau.                                    \qquad (4)
```

The words in (4) omit one quarter of each large group. A random equipartition into four parts on each side gives sixteen such cells, all surviving except with probability at most $1/512$. They sum to $D(G,H)$. Thus $`W\le1+17\tau`$ and each cell in a successful partition is at most $`1-W+16\tau`$ by the other fifteen lower bounds. See `rectangles` in [Probe.lean](Probe.lean). The [fixed-size swap argument](aligned.md#synchronized-tests-recover-the-second-moments) gives

```math
                  |D_{xy}|\le 9\big((1-W)_+ +16\tau\big).          \qquad (5)
```

A mean on a large group follows by summing along a different large group, at additional error at most $AB$ by (3). A singleton group's total differs from $W$ by at most $B$ in the reinserted average. Pairs with any such group follow from (3), at additional cost $AB$. All weighted internal pairs in one group cost at most $sB$, including any coincident symbol and label. This proves the exact claim and a stable bound for arbitrary total weight. The estimate is for unconditioned weighted entries. Dividing by a tiny individual edge weight could destroy precision.

There need be no reveal coverage in this version. If there is a compulsory pad, reveal just that pad and take the original law with it removed. The lower bound is an equality on misses and drops a nonnegative term on hits. The weighted reinserted array is still exact.
## A single exact mass

There is another exact version. Give each large group equal means within the group and replace the singleton pads by groups of two equally likely options. Take **all** pairs of distinct groups $G,H$ and use $G$ plus exactly half of $H$. Retain the second family between large groups as before. All these tests have mean **exactly** $3/2$. Here the first family requires all its tests including the short padding ones. Then with $`\eta=0,W\ge1`$ every positive child again empties its reveal group and has full remaining groups. The exact conclusion of (5) holds for all pairs of large groups, hence also all large-option means. There is no assertion about individual pad-option correlations in this version.

Indeed for a fixed positive edge let the missed groups be all except its reveal group. For two distinct missed groups the first tests force zero child loss by nonnegativity. Put $`f_G=F_e(G)`$ and $`u_G=z^e(E(G))`$. With $`m=|H|`$ the mean on these half probes and the inequality on the full union give

```math
 \begin{aligned}
     f_G+\tfrac12(z^e(G,H)-h^e(H))+\frac{m-2}{4(m-1)}u_H &=0,\\[0pt]
     f_G+z^e(G,H)-h^e(H)+u_H &\ge0 .
 \end{aligned}
```

Consequently $`f_G\le m u_H/(2(m-1))`$. This factor is at most one and strictly less on large groups. Sum over ordered distinct missed groups and cancel their common multiplicity. By (2) the sum of the $`f_G`$ is already at least the sum of the $`u_G`$. Thus the large missed groups have zero internal pairs. Every missed group has a different large missed partner, forcing all its losses to zero. Equation (2) gives the rest. Use the rectangle proof at zero error on the large groups. The [Lean file](Probe.lean) checks the half inequality and this entire finite summation in `halfProbe` and `exactRecovery`. The [integer replay](probes.py) checks 282 hypergeometric identities. No assumption that tiny test sets automatically survive an additional cardinality screen is made.

## Actual grid families, costs and bypasses

For the window result take **any** old genuine array of $`r\ge3`$ slots, including a guarded array itself. Use the [four-copy ordering](aligned.md#embedding-and-what-a-screen-can-avoid) with $r$ large groups of size $n=12r$, and append $p=(rn-3r)/2$ singleton compulsory pads. Then $s=r+p$ and $rn+p=3s$. This step needs just the old pair fields. The common multiplier $16H$, with $H$ twice the old edge sum, clears pairs, means and pad products. It uses $`w+O(\log r)`$ bits for old field width $w$. It preserves the old losses by selecting every copy of each selected old label without pads. In particular this applies to the guarded tie and strict cut at the unchanged readings in [the replay](guarded.md#adverse-controls). A forbidden input uses the entry and zero handling of that mapping and carries its strict cut when the mapping proceeds. The exact recovery theorem is a statement on the ideal rows. It does not rely on the strict input being genuine.

Each of the first-family means equals one plus a fixed-size sample of mass near one half. Since the largest large-option mean is at most $1/(4r)$, the [same variance estimate](aligned.md#embedding-and-what-a-screen-can-avoid) puts all but a vanishing fraction of each family in $(7/5,8/5)$. Each probe uses at least $n/2$ labels. Thus keeping only the covariance window, or even this narrower window while dropping shorter sets, retains enough probes at large sizes. Convexly mix in $`\epsilon=2^{-s}`$ of the uniform size $s$ mask law. All entries and all losses become strictly positive. Every cut admits either a disjoint or a contained mask. Probe losses change by at most $`\eta=s^2\epsilon`$ and means by at most $`s\epsilon`$, preserving the window claim. Multiplication by $`2^s\binom{3s}s`$ in addition to the old clearing suffices. The conclusion now concerns approximate recovery relative to the ideal. It does not force exact entries on these positive rows.

For the exact single-mass example one can use the entire source family with fixed positive rational means in the [proper report](../../reports/2027-01-02-proper.md) at `608eaafd4d17b252226883710401d01e0c3711fc`. Let its slot count be $r=2m$. Its label means $`a_j`$ are $1/(m+1),1/(2m),(r-2)/(3m-1)$. Put $D=2m(m+1)(3m-1)$ and $n=4rD$. In each of $r$ positions use $`t_j=na_j/r`$ options of label $j$. These are positive integers summing to $n$. Order and split uniformly as above. Each option has mean $1/n$, and for distinct positions and distinct labels the pair value is the old normalized pair divided by $`r(r-1)t_i t_j`$. All other data pairs vanish. Append $p=rn-3r$ independent fair two-option pads so $rn+2p=3(r+p)$. Taking every copy again preserves the old cut readings. This is an application of the cited source means. The single-mass statement itself needs no transfer premise.

For either embedding a product of the old twice-edge-sum, $`4r^2(r-1)`$, and all $`t_j^2`$ suffices to clear the variable-copy version, adding $`O(r\log n)`$ bits to the old width. The enlarged registered width $`w_s=\Theta(s^7)`$ fits all stated clearings for large sizes. Generate copies, products, binomials and every output entry by integer arithmetic. For example $`O(s^4(w_s+\log s)^2)`$ bounded fan-in gates suffice by schoolbook arithmetic including exact divisions of common multiples, table construction, comparisons and output padding. The lists and connections are generated in polynomial bit time. Use the same zero, negative, and cancellation conventions as in [the signed test](../../../../MODEL.md#the-registered-test). These estimates pay for the maps into the test families. The general separator price remains open.

Finally, every probe here is contained in at most two groups. The full cross identities and zero internal pairs give a direct certificate on every cut supported on at most two groups by the omitted-rectangle formula. These identities are paid by checking group totals, internal zeros and cross sums in $`O(k^3)`$ exact operations on a specified layout. Even the uniform perturbation has the same bypass if the displayed mixture is checked by subtraction and the uniform component accounted for separately. Earlier screens can therefore legitimately remove these probes. The obstruction is to one-sided comparison **when enough of these families survive**, with an explicit quantitative threshold. It is independent of a global fraction of all subsets.
