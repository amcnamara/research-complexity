# Probes crossing an arbitrary interior selector wall

The two prices being compared can also be chosen **after** the graph, with no minimum distance between them and no margin between the best two competitors. The following redesign applies to a supplied exact scalar graph on the [paired projection (4)](adaptive.md#1-chart-and-accounting). It is independent of the address quota in that construction.

## 1. Statements and quantifiers

A tuple is an endpoint or a mode with both lengths in every pair specified. At fixed lengths the private item optimization is already included in the length chart. Count gaps between **distinct tuples**, even when several item sets have the same optimum at a tuple. Write $w$ for the length chart, $`H_0`$ for the maximum absolute value of the private scores, mode offsets and endpoints, and $`H=\max(H_0,\|C\|_\infty)`$. Use probes with $`H_0\gt0`$. Fix any $`0\lt\eta\lt1`$ before redesign.

* **One isolated tuple.** A signed graph with $G$ physical maxima, exact on every real price, can be replaced at total cost $`3G+O_A(D\log D)`$, still exact everywhere. For all probes with gap to the second tuple at least $`\eta H`$, the rank of the switched coefficient differences on nonzero mixed baseline slopes is at most $`L+1`$ from every generic reference.
* **Two competitors.** At total cost $`8G+O_A(D\log D)`$ the rank is at most $`3L+O(1)`$ simultaneously for all probes where the tuples within **strictly less** than $`\eta H`$ of best are interior modes with positive lengths and number at most two. The same graph works even at ties of the first two. At strict probes these are ordinary derivatives. At a tie use a coherent limiting branch. The scalar equality always includes every tie.

In both claims take the maximum over references **last**, with no separation condition on the reference. The bounds hold for a common list of any length, and the list itself can be chosen last within the stated set. The constants in the counts do not depend on $`\eta`$. For any compact normalized family with a positive gap to the third tuple and the required interior condition one can choose a sufficiently small $`\eta`$. In particular a neighborhood of any fixed generic two-selector wall point is eligible. Given the graph, an adversary can move to either side of that wall arbitrarily close to it.

These are cost-preserving up to a constant factor and counting overhead. In particular a super-counting rank necessity on those domains cannot follow just from exactness, even for expensive supplied graphs. All copies used to generate the decisions **are paid**. There is no assumption that an inexpensive exact graph already exists.

## 2. A scalar code for the finite length chart

Suppress the zero private scores and the border of $C$. Then (4) is $`\max_{v\in\mathcal V} v\cdot w`$ with distinct zero-one tuple vectors of dimension

```math
 d=2+M+2MEp+L=O_A(D/\ell),\qquad
 c(v)=\sum_{j=0}^{d-1}4^j v_j,\qquad B=4^d .                          \qquad (13)
```

A tuple records its endpoint or mode, its private positive lengths in that mode, and one mixed cell per pair when both lengths are positive. These readings distinguish even border choices. The integer codes are distinct, lie in $`[0,B)`$ and differ by at least one. Set $`a_j=4^j`$. A shift $`w\mapsto w+tHa`$ adds $`tHc(v)`$ to the tuple score. Each call of the supplied graph can use actual raw inputs. Lift any changes in $w$ by first differences on private anchors, double differences on the mixed products, and direct changes to mode and endpoint prices. This leaves item prices unchanged and alters the zero-length offsets as prescribed. The initial chart is computed once by the private sorters. There is no derivative oracle. Exponentially large coefficients are permitted by the real affine model. Powers in (13) have $`O(d)`$ binary digits.

For $`s\gt0`$ use three evaluations to form

```math
 D_-=\frac{F(w)-F(w-sHa)}{s},\qquad
 D_+=\frac{F(w+sHa)-F(w)}{s}.
```

Every winning tuple satisfies $`D_-\le Hc(v)\le D_+`$ by comparing the same tuple at the two shifted prices. When $`D_+-D_-\lt H/32`$ the tuple is unique and their midpoint differs from its scaled code by less than $`H/64`$. If the second gap is at least $`\eta H`$, choosing $`s=\eta/(8B)`$ makes both secants exact.

## 3. A decoder with at most one private switch exposed at any reference

For any real input $y$, start at the highest digit of (13) and work down. At digit $j$ put $`A=a_jH`$, output the flag

```math
 b_j=\min(H,[4(y-A/2)/a_j]_+),
```

and replace $y$ by the following continuous piecewise-linear residual. Use $y$ itself up to $`3A/8`$, interpolate linearly to zero at $`2A/5`$, stay zero up to $`4A/5`$, interpolate linearly to $`-A/8`$ at $`7A/8`$, and use $`y-A`$ above that. Equivalently take

```math
 y-16[y-3A/8]_++15[y-2A/5]_+
       -\tfrac53[y-4A/5]_++\tfrac83[y-7A/8]_+ .                        \qquad (14)
```

For a word supplied to accuracy $`H/64`$, a zero digit has input at most $`A/3+H/64\lt3A/8`$ and a one digit has input at least $`A-H/64\gt7A/8`$. The same error bound passes to the next digit. This proves exact decoding to flags $`0,H`$. To certify a **candidate** on an arbitrary input, take the minimum over digits of

```math
                     \max(3A/8-y,\ y-7A/8).
```

If it is positive all digits are on strict plateaus. This certifies discreteness, without asserting the candidate wins.

For **every** reference with $`H\gt0`$, no matter what the supplied code there, at most one digit input is in $`[A/2,3A/4]`$. As soon as there is one, its residual vanishes on a neighborhood of that band, and all remaining digits are low. For each private coordinate including offsets and endpoints use the shortened flag $`b'_j=\min(b_j,H_0/2)`$. Outside the one transition the flag is locally either zero or $`H_0/2`$, both independent of the mixed input. The reset in (14) prevents a single ambiguous high digit from exposing all lower private positions. This argument does not require $H$ itself to have zero mixed slope.

To read a coordinate $x$ use the two-hinge expression

```math
 R(x,b,U)=[x+4(2b-U)]_+-[4(2b-U)]_+ .                              \qquad (15)
```

For mixed positions use $`b=b_j,U=H`$. For private positions use $`b=b'_j,U=H_0/2`$. At a correctly flagged probe $`U\gt0`$, $`|x|\le2U`$ and $`b\in\{0,U\}`$. Both slots are then strict and the two hinge bits are equal. The result is zero or $x$ as requested. In the reverse calculation the two signed coefficients **cancel exactly** on the control signal $`4(2b-U)`$. Thus no net adjoint enters the digit or secant calculations from this read. Summing (15) gives a candidate score. The digit calculations and reads cost $`O(d)`$ maxima.

## 4. Exact correction with silent auxiliary computations

Use a certificate $P$ such that $`P\gt0`$ implies that the candidate score $g$ equals the true answer. For an already exact input $z$, use $`D'=[P]_+`$ and

```math
 T(z,g,D')=z+D'+[z-g-D']_+-[z-g+D']_+.                                \qquad (16)
```

If $`D'=0`$ this is $z$ for all $g$. If $`D'\gt0`$ then $`z=g`$ and the two bits are strictly zero and one, again giving $z$. In the latter case the adjoints to $`(z,g,D')`$ are $`(0,1,0)`$ for a unit outgoing load. In the former case use identical slots in the two equal gaps, so the first two adjoints are $`(1,0)`$. The certificate hinge is inactive at $`P\le0`$, including the fixed zero slot at a persistent tie. Its own incoming adjoint can be nonzero and that hinge is counted. With generic probes all nonpersistent ties are avoided. These conventions also work by taking coherent one-sided limits.

For the isolated case take $`z=F(w)`$, $g$ from the midpoint decoder, and $`P=\min(H_0,H/32-(D_+-D_-))`$. Sections 2 and 3 prove the required implication and strict activation throughout the asserted isolated domain. This already proves all-price equality with three copies.

## 5. Two close competitors

Set $`\theta=\eta/(8B)`$. First apply Section 4 for isolation at margin $`\theta/2`$, with $`s=\theta/(16B)`$. Its output is exact everywhere. For a second correction decode two more candidate words from

```math
 \frac{F(w+2\theta Ha)-F(w+\theta Ha)}{\theta},
 \qquad
 \frac{F(w-\theta Ha)-F(w-2\theta Ha)}{\theta}.                        \qquad (17)
```

If the second gap is **below** $`\theta H/2`$ in the stated two-competitor domain, these secants give the codes times $H$ of the two contenders. The third cannot catch the best since $`2\theta B=\eta/4`$. Between the first two, the larger code wins strictly at both positive shifts and the smaller at both negative shifts.

If the two contenders use the same mode, they differ in only one pair. Otherwise one can replace only one of the differing pairs of the best by that of the second. Each change from the best is a nonnegative loss since the pairs are independent in that mode. This gives a third tuple at least as good as the second, contradicting the gap to the third. Ties between the first two cause no change to this argument.

**Certifying the candidates on every input.** Require strict digit certificates for both and check that the discrete flags describe distinct interior tuples. Check zero endpoint flags, one mode each, and, for each mode and pair, the sum on each private side equal to that mode's flag. For each table check row and column sums of the mixed flags equal the respective sums of the corresponding private flags over selectors of that payload. These equations force exactly the claimed cells. Require different modes or just one differing pair in the same mode. All these tests use $`O(d)`$ affine and comparison operations. For example equalities of scaled counts use a slack of $`H/2`$ less the absolute difference. For equal modes, count the pairs with any differing mixed flag by taking a maximum of absolute differences within each pair over all payloads and cells. Disjunctions and conjunctions use maximum and minimum of test slacks.

Let $g$ be the maximum of the two read scores. One more call verifies that no unlisted tuple can improve it. Define a shift $\pi$ in chart prices by the following rules, using unions of the two flagged sets (maxima of flags).

* Charge each listed mode $`-H`$ and every other mode and endpoint zero initially.
* In every mode and pair add $`2H`$ for taking a length outside the listed private lengths on its side, including zero. Implement this by adding $`2H`$ to the mode offset per side and subtracting twice the corresponding union flag on each positive length.
* Add $`2H`$ on each positive mixed cell outside the mixed union.

Both candidates get $`-H`$. Every other tuple gets at least zero. In distinct modes the private tests pin every positive index of each listed mode separately. In the same mode the mixed test at the only differing pair rejects any cross of the two choices outside the list. All shift scores are at most $`6EH`$. The formulas make sense as ordinary graph operations even when some flags are invalid.

For $`\tau=\eta/(16(E+1))`$, take the minimum of $`H_0`$, the digit and legality slacks, and

```math
                           g-F(w+\tau\pi) .                           \qquad (18)
```

Strict positivity certifies $`g=F(w)`$, since a winning unlisted tuple could not have decreased. In the close case under (17), this slack is strictly positive. Each candidate drops by $`\tau H`$ and the other tuples start at least $`\eta H`$ below best and gain at most $`6E\tau H`$. This proves that at least one of the two corrections is active throughout the claimed domain. Apply (16) to the first exact output with this second certificate and $g$. The total includes three original evaluations for the first stage, four for (17), and one for (18). The word scores in all calls use the **same** projected support.

## 6. What is actually charged

Use the [switch convention (9)](adaptive.md#5-maximum-rank-with-the-adversary-moving-last). For every tested execution at least one correction is active. The last active one kills the adjoint to its exact input, earlier corrections included. Any later inactive correction passes the load back to it and sends zero to its own candidate. All certificates have zero transmitted adjoints by (16). On the loaded candidate the cancellation in (15) is exact, including after any subsequent reconvergence. Hence every gate of the supplied copies, including the original evaluation and the call verifying the two competitors, has zero signed adjoint on all probes. The same holds for the decoders and verification logic upstream of the reads. This follows from the actual equations, not just the equality of the output values. The graph generating these adjoints has been charged in full.

For a single decoder, write $l$ for the net signed load on its score after the final comparisons. Both read hinges of coordinate $j$ have the same probe bit $`u_j`$ whenever $`l\ne0`$. Their signed adjoints are $`l,-l`$. With baseline slots fixed, their two columns of switched coefficients thus lie in the span of the functions $`lu_j`$ and $l$. Differencing probes preserves this bound, and $l$ is common to all coordinates of this decoder. At the reference, only the $L$ mixed positions and at most **one** private position can have nonzero mixed slopes in (15), by (14). The original private chart calculations have zero mixed slopes in every order. At a generic reference $`H\gt0`$ automatically. One may use a neighboring coherent branch for a reference on a wall. No control over the values of most hidden comparisons at the reference has been presumed.

For isolation alone, $`l=1`$ everywhere tested. The constant column disappears on differencing, and the correction and certificate hinges have constant switched coefficients on these probes. This gives $`L+1`$. With three decoders there are at most $`3(L+2)`$ dimensions from the reads and a constant number of final comparisons, including the certificate hinges. This proves the stated simultaneous bound. Taking switches from the reference directly instead of differencing two probes adds at most one common row direction. The product with baseline slopes still gives the actual mixed gradient differences by (9). At a true tie interpret these differences using the same neighboring branches for the whole graph.

**Limit.** The gap to the third tuple is measured on the actual prices. Taking $`\eta`$ arbitrarily small gives a family of finite real graphs. No fixed one of them has been shown to give the rank bound on all generic probes with arbitrarily small third gap. The scalar is exact there, but those probes may transmit the adjoints of the original calculation. A common high-rank test left open by this construction must address that quantifier or charge the cost of the otherwise silent copies without counting their transmissions repeatedly.
