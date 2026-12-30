# Aligned dimension with a single sum of third products

## Statement

Let $m$ be a positive multiple of four and $s=9m/2$. A binary configuration consists of $m$ bits $`x_b`$, a partial matching on $s$ rows with pair indicators $`E_{ab}`$, and one exit label per unmatched row with indicators $`Y_{a\alpha}`$. Exit labels are in $[m]$ and can repeat. Give each label three designated rows $j(b,t)$, all $3m$ distinct. For $w=2$ keep the bits, pair indicators, exits, and products $`z_{bt}=x_bY_{j(b,t),b}`$ for $t\le2$. Keep just **one additional number** $`U=\sum_{b\in T}z_{b3}`$ for a fixed set of $k$ labels $T$. The same theorem holds with $w=1$, keeping only first products individually and taking $`U=\sum_{b\in T}(z_{b2}+z_{b3})`$. Let $P$ be the hull of these displayed vectors in dimension $D=(1+w)m+\binom s2+sm+1$.

Take arbitrary nonempty real polytopes in one fixed identity $P+Q=R$. Let $b$ count the inequalities of any real polyhedral lift of $R$. Equations are free, affine projections are allowed and the lift can be unbounded. Let $`F_K(u)`$ be the maximizing face at score $u$ and $`L_K(u)`$ its linear space of differences, taking the span. Use only scores from the finite set

```math
 \mathcal N=\{u\in\mathbb Z^D:\ \lVert u\rVert_\infty\le10,\ u_U=4\},
 \qquad W=\sum_{u\in\mathcal N}(L_P(u)\cap L_Q(u)).
```

For $n\ge3$ put $q=\binom{n+1}2$. Assume

```math
 k\ge 2(n+1)(n-1)+2q,\qquad b\lt (3/2)^n .
```

For every choice of $q$ disjoint pairs of rows and arbitrary fallback exit labels $\alpha,\beta$ at their ends, their contrasts

```math
 v_{ab\alpha\beta}=\mathbf e_{E_{ab}}-\mathbf e_{Y_{a\alpha}}-\mathbf e_{Y_{b\beta}}
```

are dependent modulo $W$. After removing at most $2(q-1)$ exceptional rows, all remaining contrasts together have rank at most $q-1$ modulo $W$. With $h=s-2(q-1)$ this implies

```math
 \dim Q\ \ge\ \dim W\ \ge\ \binom h2+h(m-1)-(q-1). \qquad (1)
```

The intersection is taken at the same score **before** summing. The proof uses a subset of $\mathcal N$ with $O(m)$ nonzeros per score. In particular at polynomial positive size, for a sufficiently large constant determined by its degree, $`k\ge C\log^2(2m)`$ suffices for $`D-\dim W=O(m\log^2(2m))`$. Choose $n$ a sufficiently large constant times $\log(2m)$. No bound on a lift of $Q$ is assumed.

The [supervisor's row comparison](../../reports/2026-12-30-015116-rows.md) at `852994d9c6557baa4041336cc4929bfba6617723` supplies the switches, contrast criterion and exceptional-row counting for individually available products. This version combines the [compressed construction](paired.md) at `0cda6127463327a1ecf0581ec1c46d9a6f812175` with a new placement and local charging argument to **bound every coefficient by a constant**. The proof below is self-contained. An adverse addition at the end exploits precisely this coefficient bound.

## Proof of the switched copies

Index the prescribed external pairs by $e=ij$, $0\le i\lt j\le n$. Call their rows $`A_e,B_e`$ and the fallbacks $`\alpha_e,\beta_e`$. Put $`X_0=1`$ and let $`X_1,\ldots,X_n`$ range freely over bits. The convex hull of $`p_e=X_i X_j`$ is the correlation polytope $`C_n`$. It is full dimensional in $`\mathbb R^q`$ by the empty, singleton and two-element input supports.

Discard from the active pool any label with a port on an external row, at most $2q$ labels. For each $i=0,\ldots,n$ make a disjoint path of $2n-2$ copies from the remaining $T$. Join consecutive copies by a link from port three to port two. A link permits the pair between its rows or their individual exits to their own labels. Both flags on a path link are bound, meaning they must equal the corresponding copy bits.

Group the free ports in the following order into $n$ pairs per path. At each end use its first port and its remaining free port. Between the ends the $2n-4$ internal first ports form successive pairs on neighboring copies. Give one such pair of free ports to each incidence. In that pair use a first port for a reader or source, and the other port for a gate. When the two ports belong to different copies, the intervening path link is reserved for this incidence in the charging proof. No link is reserved twice.

For $i\lt j$, join the reader at $i$ to the source at $j$ by a link with only the source bound. Denote the reader product by $`Z_e`$, individually available even at $w=1$. Bind the two gate ports. Each gate may pair with the external row at its end or exit to its own label. Each external row may pair with its gate, take its prescribed fallback or pair with its mate. All remaining rows have one fixed exit. No other choices are allowed.

For the score $`u_0`$ do the following.

* Pay two per allowed pair and one per allowed exit. Add the first root copy bit.
* On every bound port subtract its bit and own flag, and add twice its product if individually visible. Add $2U$ once.
* For inactive labels in $T$ subtract $(2(3-w)+1)$ per selected bit. Subtract one on each other selected inactive bit.

The deficit $`s+1-u_0`$ on any generator is the sum of a unit for each row with a forbidden choice, the root pin loss, the disagreements on bound ports, and nonnegative inactive losses of at least their bits. Indeed every hidden product on an active label is bound and $x+y-2xy$ counts disagreement. Each inactive grouped product is at most its bit. This covers even a proposed fallback to a port's own inactive label and accounts for every hidden product.

For $`\epsilon\in\{0,1\}^q`$, writing $`t_e=E_{A_eB_e}`$ as a coordinate functional, use

```math
 u=2u_0+\sum_{\epsilon_e=1}(t_e-Z_e)-\sum_{\epsilon_e=0}t_e.
```

**Local charge.** Write $`\delta=s+1-u_0`$. A strictly positive switch contribution is one, with $`t_e=1`$ and $`Z_e=0`$. Inspect its two gates, reader and source, and the endpoints of the at most two reserved links. If all their row choices were allowed and their bindings held, both gates would exit to their own labels since their external rows are paired. Both gate bits would be one. Within each incidence the gate bit agrees with the reader or source bit by identity or the intervening bound link. The source must therefore exit, forcing the reader to exit also. Then $`Z_e=1`$, a contradiction. Each positive contribution thus consumes a forbidden row or a failed binding from this inspection. These row lists are disjoint across edges, even for forbidden pairs running between lists since both offending endpoints are counted. Therefore the entire secondary reward is at most $\delta$.

The total score is at most $2(s+1)-\delta$. On the primary face all copies agree within each path and $`Z_e=p_e`$. Both external rows are free exactly when both endpoint bits are one. The secondary reward attains zero precisely with $`t_e=\epsilon_e p_e`$. Thus all input assignments give one completion each, tied at $2(s+1)$, with unit gap off the face. This statement includes zero products and simultaneous zeros. A multiplier of one can fail. Start at all ones with one switch enabled. Replace the reader and source exits there by their link pair, leaving all external choices untouched. The one failed source binding costs one, exactly offset by the saved product.

The displayed normal lies in $\mathcal N$. Before doubling, at most three bindings use any bit, root bonus included separately, and the largest inactive price has magnitude five. The only extra coefficients after doubling are on individual reader products and external pairs, so the bound ten holds. Its sparse description including placements takes $O(m\log(2m))$ bits and the dense score takes $O(D)$ bits. This concerns each exposing score, with no efficient listing hypothesis for the family.

On winners the path pairs and exits are $`1-X_i,X_i,X_i`$. Reader links use $`1-X_j,X_j,X_j`$. Each gate pair reads $`1-X_i`$ or $`1-X_j`$, with its own exit complementary. External exits read $`X_i-t_e,X_j-t_e`$. Every remaining row choice is fixed. Bound products equal their bits and inactive products vanish, so $`U=(3-w)(2n-2)\sum_i X_i`$. The reader products select the $`p_e`$. Every entry is therefore affine in $p$ and the selector is an inverse. Exactly three coordinates change at the switch of $e$. The linear columns of the embedding are $`c_e+\epsilon_e v_e`$, with $`c_e`$ independent of the switches. The [full score and fallback accounting](paired.md#inverse-and-price-accounting) applies with the new maximum. The input selector has unit entries, so an integer secondary score of absolute coefficient sum $M$ uses $(M+1)u$ plus the transposed selector score. All ties are preserved at the shifted threshold.

## From independent columns to a prohibited lift

Here is a general form of the supervisor's argument. Let $K$ be any full-dimensional polytope of dimension $r$ with ordinary extension complexity greater than $b$. Suppose every prescribed list of $r$ disjoint contrasts admits the switched affine copies just described, with $r$ independent binary switches, columns $`c_i+\epsilon_i v_i`$, and normals in the set defining $W$. Then the statement above holds with $q$ replaced by $r$, provided at least two rows remain.

Indeed suppose the $`v_i`$ are independent modulo $W$. Start with these columns. Replace each in turn by $`c_i`$ or $`c_i+v_i`$, preserving independence modulo $W$. Both options cannot belong to the sum of $W$ and the span of the other current columns, since their difference is $`v_i`$. This proves the necessary switch choice directly, equivalently to the supervisor's determinant argument. The resulting face at some $u$ has $`L_P(u)\cap W=0`$, hence $`L_P(u)\cap L_Q(u)=0`$.

In $`F_R(u)=F_P(u)+F_Q(u)`$ choose a vertex of $`F_Q(u)`$ and a linear functional on its direction space exposing that vertex. Extend the functional to vanish on $`L_P(u)`$ by direct sum, then to the ambient space. Its face inside $`F_R(u)`$ is a translate of $`F_P(u)`$. In a lift of $R$ impose the two successive maximizing equations on its output. All maxima are attained since the projected polytope is bounded and closed. Apply translation and the affine inverse on $`F_P(u)`$, extending it arbitrarily off its affine hull. This gives $K$ with at most $b$ inequalities even if the original lift was unbounded. Contradiction. The auxiliary extension here is existential over the reals. Its coefficients need no assumed bound.

Take a largest list of disjoint contrasts independent modulo $W$. Its size is at most $r-1$. Delete its endpoints. Every remaining contrast belongs to the span of that list modulo $W$, or the list could grow. On $h=s-2(r-1)$ remaining rows, take every pair contrast using one reference exit per row. They are independent by their pair entries. Changing one exit and subtracting gives every difference from the reference exit in that row, using a second row. These $h(m-1)$ differences are independent and have no pair entries. The image of this entire span in the quotient by $W$ has dimension at most $r-1$. Thus at least $\binom h2+h(m-1)-(r-1)$ dimensions lie in $W$, as required.

## The ordinary correlation price

For clarity, here is the [Kaibel–Weltge Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) argument in these coordinates. For every nonempty subset $A$ of inputs take a supporting inequality with slack $`(1-\sum_{i\in A}X_i)^2`$ at each binary point. This is affine in the correlation coordinates, using $`X_i^2=X_i`$. Choose one lift point per binary support $B$. Each lift inequality gives a rectangle of rows where it binds throughout the lifted zero face and columns where the chosen point is slack. Add the empty row to every rectangle. These rectangles avoid $`|A\cap B|=1`$ and cover all $`3^n`$ disjoint pairs. In fact a lifted face is cut out by the constraints tight at a relative interior point. Otherwise one could step from that interior point away from a worse point satisfying the same equalities and improve the objective. For the empty row, a lift point tight on every constraint would generate a feasible ray through any other lift point, contradicting boundedness of a nonconstant image.

A rectangle avoiding singleton intersections contains at most $`2^n`$ disjoint pairs. For its disjoint pairs remove the last symbol, keeping three sets according as it occurred on neither side, on the left or on the right. Call them $`A_0,A_L,A_R`$. The latter two cannot overlap because a cross intersection would then be exactly the last symbol. Both $`A_0\cup A_L`$ and $`A_0\cup A_R`$ still avoid all cross intersections of size one. Their combined cardinality is at least the sum of the three original cardinalities. Induct from one empty pair at dimension zero. This proves the required lower bound $`(3/2)^n`$. The same proof applies to any rectangle cover of the positive support slacks, taking the empty row in all rectangles.

## Stronger positive resources and a removable term

The general proof only used a lower bound on the positive side for an affine image of a face. For example, allow $P+Q+S=R$ and assume $`h_S`$ is computed exactly on all real inputs by arbitrary signed affine combinations, constants, reuse and maxima of total physical slot-pair budget $B\ge1$ and maximum depth $d$. At the transverse score apply a linear map agreeing with the linear inverse on $`L_P(u)`$ and zero on $`L_Q(u)`$. After translation the result is $`C_n+S'=R'`$ with $S'$ the mapped exposed face of $S$ and $R'$ a translated image of a face of $R$. Taking the one-sided derivative of the network along the transpose computes $`h_{S'}`$ with no increase in either budget. All base winners are kept at each maximum. By the [reviewed projected depth bound](../check-depth/review.md) at `8cc0adacd0a635709d6830de6c9320275e05a665` the same conclusions hold for $W$ computed from $Q$ alone if

```math
 j=n-d\lceil\log_2(2nB+1)\rceil\ge1,\qquad b\lt(3/2)^j.
```

The [restriction proof](../face-transfer/consequences.md#a-positive-side-with-a-matching-representation) at `7f4606352866d56b144770002cdf978e05b5e86b` actually produces a face projecting onto a translate of $`C_j`$. Thus one may also substitute a bound on the rectangle cover of the positive side, with this additional input. Every gate is charged once, and height is measured by longest paths to handle skip wires. This variant needs exact real scores. It is separate from (1).

## Verification

[Span.lean](Span.lean) checks the exchange step and the dimension inequality from a chart with a left inverse and a charge to the selected columns modulo $W$. The two declarations report `propext`, `Classical.choice` and `Quot.sound` using the [same command](paired.md#adverse-tests) with `Span.lean`. [The supervisor's Lean lemma](../../reports/RowSwitch.lean) checks the determinant version. The construction, pricing and global transfers here are hand proofs.

Run `python3 -B programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/aggregate-ports/span.py`. The [test](span.py) checks $32$ local states including five one-unit failures, $4512$ complete assignments in packed placements, reconstruction of all scaled direction columns from tied two-coordinate generators, and $96$ small rational quotient examples.

## A linear-size adverse addition

For each coordinate $i$ other than the aggregate and each integer $-10\le c\le10$ take the segment

```math
 [0,\ 4\mathbf e_i-c\mathbf e_U].
```

Their sum $`T_0`$ is a fixed box image with $21(D-1)$ intervals, twice as many inequalities, $O(D\log(2D))$ sparse indexed bits and one parallel layer of binary maxima. At **every** $u\in\mathcal N$, choose $`c=u_i`$. The corresponding segments tie and span the whole kernel of $u$, by reading off the nonaggregate coordinates. Thus $`L_{T_0}(u)=u^\perp`$. Adding this one $`T_0`$ to both sides makes $`L_P(u)\cap L_{Q+T_0}(u)=L_P(u)`$ at every tested normal simultaneously. Support differences and target ties are unchanged. This covers the actual individual intersections, strengthening the [supervisor's contrast control](../../reports/2026-12-30-015116-rows.md#a-cheap-addition-supplies-every-contrast) for the specified normals. That earlier control also treats other normals exposing the same faces. The kernel construction here specifically uses the finite coefficient set. It does not imply cheap positive size. It is removable under the preceding depth-one comparison, which is why that comparison is a distinct obstruction.
