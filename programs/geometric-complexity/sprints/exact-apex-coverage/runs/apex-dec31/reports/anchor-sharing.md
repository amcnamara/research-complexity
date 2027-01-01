# One set of comparisons can attain all the local rank minima

**Supervisor candidate.** Use the [anchor joins and exact model](anchors.md) with $`D=D_k`$, $`d=D_n`$. Take $t\ge1$ instances $`(T_i,B_i,c_i)`$ on $k$ bits with a common free size $n$ and pairwise distinct price rays. Their anchor flats are $`W_i=W_{T_i}`$. Take the rational data there. Let $G$ be **any** supplied full cover with $g$ maxima and $H$ any $n$-bit cover with $h$ maxima. There exists one full graph with at most

```math
                       g+h+t(4D+2d+7)                                \qquad (1)
```

maxima in which all physical maximum values **except the same $h$ columns** are linear on $`W_i`$ near $`c_i`$, separately for every $i$. The exceptional columns are one copy of the comparisons of $H$. Each column can use a different linear form in each neighborhood.

In particular take $h=M(n)$. For each $i$ the rank in [the lower bound](anchors.md#local-rank-including-high-samples) is then exactly $M(n)$. Even stacking all the samples, with separate raw linear columns on the different neighborhoods, the rank is exactly $M(n)$. The same holds for the high samples with the two slope readings. This is an obstruction to adding those local costs. It does not assert that a size minimum has this much overlap.

## Linear preliminaries

Represent all quadratic gaps as linear functions $`h_x(w)`$ of the price $w$. Let $`F_iw`$ give the unique smaller price whose gaps are the gaps on the free mode $`B_i`$ in payload coordinates. It is rational linear by restriction of polynomials. Let $`P_i`$ be a rational projection onto $`W_i`$. Choose coordinates in a fixed basis of $`W_i`$, padding by zeros to length $D$, and let $`J_i`$ send such coordinates back into $`W_i`$. Use $`p_i(w)`$ for the coordinates of $`P_iw`$, so $`J_ip_i(w)=P_iw`$. Choose $`q_i`$ high exposing just $`T_i`$ by the [squared deviations](anchors.md#exposing-all-the-anchors-and-the-free-cube) or by the given face price.

Normalize the rays by a common linear form $\lambda$ with $`\lambda(c_i)=1`$ after rescaling each representative. One can use the sum of all gaps. Each nonzero high price has strictly positive sum since its multilinear quadratic cannot vanish on the entire cube.

For each $i$ choose $D$ rational linear forms $`\phi_{ij}`$ spanning the annihilator of $`c_i`$, each nonzero on every other representative $`c_l`$. Require also pairwise distinct absolute values there for fixed $i,l$. This avoids finitely many proper hyperplanes when successively choosing and scaling forms. Requiring a basis for the first $D-1$ just avoids the span of the previous choices. For $t=1$ the conditions at other rays are empty.

## Two nested neighborhoods

Use positive rational $`N_i`$ sufficiently large. Form the nonnegative quantities

```math
 E_i=\left[\min\big(\lambda,\ 2\lambda\pm N_i\phi_{ij}\ (1\le j\le D)\big)\right]_+,
 \qquad D_i=\left[E_i-\tfrac12[\lambda]_+\right]_+.
```

Start the running minimum at $\lambda$ and take the $2D$ remaining terms one at a time. Both signs are included. Minimum uses one maximum on negatives. The positive part is one maximum against zero. Thus these require at most $2D+3$ comparisons for each $i$.

* Where $`E_i\gt 0`$, $`\lambda\gt 0`$ and $`|N_i\phi_{ij}|\lt 2\lambda`$ for every $j$. In the section $\lambda=1$ these sets shrink to $`c_i`$ since the forms span its annihilator. Take their closures **in that section** pairwise disjoint. Also require $`h_x\gt 0`$ there for all $x$ outside $`T_i\cup B_i`$, possible by strictness at the center. Only these two sets of words can give simple contacts in the region.
* At the center all partial minima agree with $\lambda$ strictly against every next term. On a neighborhood $`E_i=\lambda`$ and $`D_i=\lambda/2`$. At every other center take $`N_i`$ also large enough that $`|N_i\phi_{ij}|\gt 4`$ for every $j$. Distinct magnitudes make every update strict there, and the final minimum is negative. Thus $`E_i=D_i=0`$ on a neighborhood of every other center. Every comparison value used so far is locally linear around each center, including the discarded intermediate values.

Use the signed expression

```math
 C_a(x)=\min(a,\max(-a,x)),\qquad
 U_a(x)=C_a(x+\gamma\lambda)-C_a(\gamma\lambda),\qquad a\ge0 .
```

One clipped value costs two maxima. The offset is shared within a vector. We have $`U_0(x)=0`$, $`|U_a(x)|\le2a`$, and $`U_a(x)=x`$ when both arguments are strictly between $-a$ and $a$. Choose $`\gamma\gt 0`$ large enough that all shifted arguments for the finitely many coordinates of $`p_i(w)`$ and $`F_iw`$ are positive at every center. This matters even in the **inactive** neighborhoods. When $a=0$ identically, the output is zero, but the intermediate $\max(0,x)$ without the offset could contribute independent values there. With the offset the intermediate and final values are locally linear.

Choose a rational $`A_i\gt 0`$ so that the clips of $`p_i`$ with radius $`A_iD_i`$ return the coordinates on a neighborhood of $`c_i`$. Also require the clips of $`F_i`$ with radius $`A_iE_i`$ to return the coordinates wherever $`D_i\gt 0`$. Indeed there $`E_i\gt \lambda/2`$ and the set of normalized prices has compact closure. These requirements include the offset clip. The two vectors with offsets need at most $2D+2d+4$ maxima per center.

## A single graph

Supply the following prices to $G$ and $H$, with vector notation for the coordinatewise changes.

```math
 \begin{aligned}
 w' &= w+\sum_i\left(K_i D_i q_i-J_i U_{A_iD_i}(p_i(w))\right),\\[0pt]
 b' &= \sum_i U_{A_iE_i}(F_iw).
 \end{aligned}                                                        \qquad (2)
```

For each $i$ take $`K_i\gt 0`$ so large that for every $`x\notin T_i`$,

```math
                K_i h_x(q_i)>2A_i\|H_x J_i\|_1 .
```

The left factor multiplying $`K_i`$ is strictly positive. The $`J_i`$ in (2) is important. Clipping arbitrary ambient coordinates of $`P_iw`$ individually need not preserve the equations of $`W_i`$.

**Coverage.** If all $`D_i`$ vanish then $w'=w$. Otherwise just one $`D_i`$ is positive. At a high price every gap outside $`T_i`$ becomes strictly positive in $w'$ by the bound above, and the gaps of $`T_i`$ are unchanged identically within the region. For a simple contact of a word in $`T_i`$, $G$ at $w'$ therefore supplies that contact. For a simple contact of a word in $`B_i`$, $`b'=F_iw`$ because all other outer regions are inactive. It has the required simple smaller contact. These cases exhaust the region.

Here and in the zero case one can first work on dense open parts of each simple wall where the component expressions are linear along the wall. If an earlier physical comparison already has a nonpoint face, the price is covered. Otherwise every preceding wire is linear on an ambient neighborhood. For the case where all $`D_i`$ vanish, each zero $`D_i`$ is then locally zero by nonnegativity. In a positive region the stated gap equalities for the chosen normal hold on an ambient neighborhood. Even if the transformed price lies in an exceptional cut of its supplied graph, a pair of attaining slopes differing by a nonzero multiple of the corresponding normal persists by approaching within that simple wall. The pullback of the normal is the full designated normal, so some physical maximum bends. More explicitly, if all physical faces were points, every signed value would be locally linear, whereas the pulled-back support with those two attaining slopes is not. The finite closedness of [positive height width](one-bit.md) extends the dense test. No common lower bound on the original margins is needed.

**Local rank.** Near $`c_i`$ on $`W_i`$, all other summands vanish and $`P_iw=w`$. Hence $`w'=K_i(\lambda/2)q_i`$ is on one fixed ray, and $`b'=F_iw`$. The comparisons of the first graph are linear on that ray by positive homogeneity. All auxiliary comparison values are locally linear on the flat by the strictness and offset checks. In a signed implementation the physical maximum differs from a positive multiple of its signed value by a sum of earlier columns and raw linear terms. Induction through the auxiliary graph and $G$ proves the asserted linearity for the physical columns. Only the $h$ maxima of $H$ remain, even if several comparisons tie at a price. This proves the simultaneous upper bound.

**Additions.** All choices above may be rational. A signed scalar is stored as a difference of two slots. Negation swaps slots. A maximum on equal positive scales compares the two cross sums and carries the sum of the negative slots. Use the [common denominator convention](wall-rank.md#eliminating-dependent-columns). For example, expand dense linear readings with one coefficient per reference and use a separate step for each intervening signed sum. If there are $P$ references and steps and all coefficients use at most $u$ bits, the product of denominators has $O(P(u+1))$ bits. Successive powers give at most $O(P^2(u+1))$ bits per integer multiplier. Doublings and additions thus use $O(P^3(u+1))$ gates in total, taking $P$ to include the supplied graphs. The linear maps and clips above use polynomially many references in $t,k$ and the supplied physical sizes. This is deliberately a loose sum estimate. Formula (1) counts comparisons only.

One may keep the coefficients of polynomial bit length for the joins in the first note. A full rank bit minor of size at most $k+1$ gives polynomial length by determinants. Positive separations in (2) of [the first note](anchors.md#exposing-all-the-anchors-and-the-free-cube) are bounded below by reciprocals of common denominators. A rational exposing price specified separately may instead be charged at its given length. For the forms $`\phi_{ij}`$ one can take combinations of a rational basis avoiding finitely many proper subspaces. In a box of side length greater than their count, each proper subspace or affine hyperplane misses all but at most one grid point on every line in some coordinate direction. For $`N_i`$ use the inverse of the first $D-1$ forms together with $\lambda$ to bound normalized deviations. Determinants again give polynomial bit bounds for this inverse, and hence for the sizes needed to separate centers and preserve the finitely many positive gaps. Bounds for $`\gamma,A_i,K_i`$ follow from the same normalized coordinate estimates and positive rational gaps. No polynomial bit length in $k$ alone is assumed for a graph minimizing comparison count.

## What would have to fail at a minimum

Suppose hypothetically that $M(k)$ is polynomially bounded. Fix $a$ above a bounding degree and take the arbitrarily large record lows of $M(k)/k^a$. On any minimum of size $g=M(k)$ in comparisons, for **each** anchor test with $n=k-r-1\ge2$ the dimension lost among its $g$ columns modulo local linear functions is at most

```math
                  g-M(n)\le \big(1-(n/k)^a\big)g
                          \le a(r+1)g/k                              \qquad (3)
```

for $a\ge1$. For instance a comparison whose input difference has just one weak sign locally on the flat adds no dimension in topological order. So at each test all but at most this many comparisons must take both strict signs arbitrarily close to the center on that very flat. This is a statement for each test, with no fixed exceptional set assumed across tests. Taking the average also bounds the mean number of failures per comparison in any finite distribution of tests of the same size.

A uniform rank loss growing faster than $(r+1)g/k$ at one such test on a true minimum for each sufficiently large $k$ would suffice to exclude every polynomial. The simultaneous upper construction warns against summing the local ranks outright. It does not give the missing loss estimate or an example of a minimum evading it. Even polynomially many prescribed tests allow a single shared set of $h$ columns, at the extra cost in (1). Both that cost and the possibility of changing the graph matter.

## A converse control close to a minimum

Here is a different graph. For any supplied $G$ there is an exact cover with

```math
              g+O\left(tD+\sum_i |T_i|\right)                          \qquad (4)
```

maxima such that the same $g$ comparison values are independent modulo raw and all auxiliary values on **each high sample test** of the first note. This needs only one extra label of $`B_i`$ tied in each test, and no readings. Starting at a comparison minimum, any fixed number of tests with $`|T_i|=O(k^2)`$ therefore allows a common independent fraction $1-O(1/\log k)$ by the [strict lower estimate](strict.md). This includes any fixed number of prescribed single labels or edges. This statement does not force independence at the actual minimum.

Use $\lambda$ and the normalized representatives above. In fixed price coordinates let

```math
       v_i=w-\lambda(w)c_i,\quad
       a_i=[\lambda(w)-N_i\|v_i\|_\infty]_+,\quad
       w^*=w-\sum_i a_i c_i .
```

Take $`N_i`$ large so the positive cones are disjoint and for each $x$ outside $`T_i\cup B_i`$ one has $`N_i h_x(c_i)\gt \|H_x\|_1`$. If $`a_i\gt 0`$, then $`w^*=v_i+N_i\|v_i\|_\infty c_i`$. At any simple high contact in this cone $`v_i\ne0`$. All nonincident gaps remain strictly positive and all incident gaps are unchanged, even as linear readings wherever the components are linear. At $`a_i=0`$ a physical bend of an auxiliary wire already suffices, and otherwise the nonnegative zero signal vanishes locally.

Write $`u_j,u_{jl}`$ for the singleton and pair **gap** coefficients of $`F_iw`$. Include one raw comparison against zero for each gap of $`T_i`$ and the gap of the all-zero payload word in $`B_i`$. Use

```math
  S_i=\min\left(a_i,\left[\min_j u_j-\sum_{j\lt l}|u_{jl}|\right]_+\right),
  \quad X_i=\min(S_i,[u_2-2u_1]_+),\quad S=\sum_i S_i,\quad X=\sum_i X_i .
```

When $`S_i\gt 0`$ only the raw comparisons just included can be needed. The only possible zero gap within $`B_i`$ at a simple high price is the empty payload because every other gap exceeds that one. When $S=0$ and the auxiliary wires have point faces, $S,X$ are locally zero. Apply the [one-copy shift](common-columns.md#one-copy-with-a-separate-change-for-each-comparison) to $G$ on $`w^*`$, numbering all its physical gates starting at one. Keep sums and at position $j$ use

```math
                      \max(L+A\,256^j QX,\ R+A\,512^j S) .
```

Here $L,R$ are the copied inputs. Coverage follows in the zero case by the same local gap argument as for (2). All extra signals require only $O(tD)$ maxima in addition to the raw comparisons. Their sums, constant multipliers and signed slots cost polynomially many additions in the supplied sizes, the bound (4) and the coefficient lengths as above.

At each center use $`w=c_i+\delta E b(z)`$ with the corresponding extension (3) in [the first note](anchors.md#exposing-all-the-anchors-and-the-free-cube). Use smaller gap $`x_1+(2+z)x_2+3\sum_{j\ge3}x_j`$ with $`0\lt z\lt 1`$. For small positive $\delta$ these are high samples with anchors and exactly the empty payload tied. We have $S=\delta$, $X=\delta z$. The copied price and both signals vanish at $`c_i`$. On some common interval $`0\lt z\lt \eta`$ all auxiliary right derivatives in the indicated directions are affine in $z$, by finiteness of the linear pieces. For bounded directions this is also valid for small uniform $\delta$ by finite exposure. One can choose $A$ bounding the absolute derivatives of all entries of $`w^*`$ there, and $Q$ large enough that for every original maximum position $p$ the three probes

```math
                 z=\frac{2^p}{Q}\left(\tfrac34,1,\tfrac54\right)
```

lie in that interval. Powers of two suffice. The bit lengths are polynomial in the supplied sizes and rational input lengths. Indeed the auxiliary physical slopes have magnitude at most two to the auxiliary size, and the direction coefficients have common denominators of polynomial bit length. Nonzero differences of intercepts are bounded below by the reciprocal of such a denominator, while the linear coefficients are bounded above by two to a polynomial. This gives an interval of at least reciprocal exponential length. The two sequences of multipliers use shared doublings.

Divide derivatives at position $j\le p$ by $A2^p256^j$. Every incoming magnitude is at most $3/256$ in these units, by induction from the raw bound. Each addition sums two such quantities. At a comparison the left shifts are $3/4,1,5/4$ and the right one is $2^{j-p}$, so each outgoing magnitude is below three. Before $p$ the left arm wins throughout, and its derivative is affine across the three probes. At $p$ the normalized second difference is at least $`1/4-12/256\gt 0`$, since without the small inputs the three maxima are $1,1,5/4$. This triangular test proves independence modulo the earlier columns, including all auxiliary comparisons. Actual physical columns differ by triangular changes with nonzero diagonal. Value relations on dense samples extend to the probes by continuity and pass to the derivatives at $`c_i`$ by taking differences. Hence (4) holds even on the high data alone. This construction tests the local rank inference. Its added changes need not occur on the [demands](demand.md) of later witnesses.

## Verification and scope

[Anchors.lean](Anchors.lean) checks thirteen local statements including the two signs of the selector, the mode cancellations, the duplicated square, the offset clips, the inactive inner maximum and the strict gap estimate. Lean 4.19 reports at most `propext`, `Classical.choice` and `Quot.sound`. The geometric join, rank bounds, simultaneous gluing and bit accounting are written arguments. [Exact fixtures](anchors.py) check 120 center gaps and 480 basis extensions across four configurations, including fractional interpolation and both signs. In the duplicated examples for $r=1$ through $5$ the numbers of disjoint coordinate cubes tested and blocked are $2,13,54,560,5250$.

The three-bit test uses two centers with gaps $`(1-s)(z_1+z_2)`$ and $`s(2-z_1-z_2)`$, anchoring $000$ and $111$ respectively. Each remaining two-bit graph uses the same four signed raw gap comparisons. Four are necessary because the four independent normals must belong to the span of the direct raw terms of the comparison gaps after expressing earlier comparisons as separate variables. Resolving earlier slots only adds combinations of earlier direct terms, by induction. The 24 symmetric second differences through the two centers, at three scales down to $2^{-200}$, give an identity on those last four columns and zero on the preceding 94 at both centers. The replay tests 120 more prices on both sides of, and at, the inner transition. The fixture uses the four gap readings as coordinates for the smaller price. An offset of 32 saturated the outer clip at a tested point **outside** the inner region, where agreement was optional. Reducing it to 16 gives agreement on the full tested band. The general proof requires agreement only in the inner region. A separate replay of the shifted comparisons in (4) tests eight raw comparisons at each of the same two centers. All 16 diagonal differences meet the lower bound, with zero differences at the earlier comparisons.

```sh
D=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/reports
python3 -B "$D/anchors.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Anchors.lean")
```

The [zero lift](../tickets/ac-glue-layer/layer.md) and [common columns](common-columns.md) are prior controls on switches and independent changes. Here the same columns must realize the exact minimum locally on each of several different subspaces, preserving the equations even across the transitions of the large graph. The [earlier rank test](demand.md) concerns patches used by particular witnesses, a different restriction. No priority or independent verdict is claimed. The gap of the [precision family](../tickets/ac-build/patches.md) still rules out approximate replacement. The exact summand comparison still leaves the residual unpaid. Repeated suppliers, multiple simultaneous contacts, discarded wires and extraneous breaks are allowed. No unrestricted rate, algorithmic inference or class implication follows.
