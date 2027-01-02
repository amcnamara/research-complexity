# Searching a plane of product factors from the pair readings

MARGINAL · [cover](../../../../../../OBLIGATIONS.md) · extends [the product proof](prefix.md) at `1d438a85de3bac4dca4797f5842d0858dc4775db`. The [disjoint contrast method](balance.md#escaping-by-disjoint-contrasts) at `d4a0be73ae515e278ae19b0f1b634202618b86ff` needs short identities among factors. Here that requirement can be dropped for two products.

**Claim.** A polynomially generated, polynomially priced branch on the registered binary grid accepts every sum of two **individually genuine** nonnegative products, with arbitrary real factors and weights. More generally allow any finite sum of such products whose factor vectors together span at most two dimensions. It excludes all negative entries and every strict cut violation. The decomposition, plane and diagonal are all hidden. The promise on the individual products is important. Genuineness of the sum alone need not yield even a decomposition into safe products in the same plane.

The main step is to list enough cut and conditional union tests for an entire affine line of possible factor vectors. A branch of the product proof may change many times along a line. Two pruning inequalities keep the number of relevant histories polynomial.

## A stronger skip rule

Use $`e=1/(r-1)`$, $`\gamma=1/2-e`$, $k=3r$. For $k\lt256$ check all cuts directly, a bounded cost. Otherwise $`e\le1/32`$. For the moment take any single product on positive factors $`x_i`$, dropping zero rows. Use unnormalized loss throughout. At a node of [the prefix test](prefix.md#observable-procedure), $H$ denotes the selected labels so far, $y$ the largest remaining factor, with ties broken by index. Put

```math
  q=e\sum_i x_i-\sum_{i\in H}x_i,\qquad
  R_H=F(H)-q^2/2
      =m-\tfrac12\left(e\sum_i x_i\right)^2-\gamma\sum_{i\in H}x_i^2 .          \qquad (1)
```

Here $m$ is the product's total mass as read from the pairs. Check $`F(H\cup U)\ge0`$ for at most seven remaining labels in $U$, and $`3F(H)\ge2D_H(T)-P(T)`$ for every prefix $T$ of the remainder, in the notation of [the conditional inequality](prefix.md#a-conditional-two-moment-inequality).

Suppose these checks pass and a negative global minimum continues this node. Use smallest size, preferring earlier labels on equal size. Write $U$ now for its remaining selections, $s$ for their factor sum and $w$ for their sum of squares. Then $`|U|\ge8`$. Strictly positive deletion costs imply $`s-q\lt\min_{i\in U}x_i\le s/8`$. Hence $q\gt0$ and

```math
            0\le F(H)\lt qs-s^2/2+\gamma w\le qs\le 8q^2/7 .
```

In particular $`|R_H|\le q^2`$. By [the first omission argument](prefix.md#why-a-violation-cannot-escape), the next label is taken if $y\lt q$ and skipped otherwise.

**A skip actually requires $`q\le4ey`$.** Suppose $`y\ge q\gt4ey`$. Testing the singleton gives $`F(H)\ge y(q-ey)\gt3yq/4`$. If $`y\ge2q`$ this contradicts the preceding bound. Otherwise all selected factors in $U$ are strictly smaller than $y$ by the tie order. The swap calculation still gives

```math
              q-s+(1-e)x_i\le ey,\qquad
              x_i\le\frac{(2e+1/7)q}{1-e}\lt q/4 .
```

Thus $`w\le qs/4`$, giving $`F(H)\lt q^2/2+qs/8\le9q^2/14`$, again impossible.

## Simultaneous tests for an interval

Let all $`x_i`$ be positive affine functions of one real parameter on a bounded interval, with fixed sorted order, and each maximum at most $`1+\varepsilon`$ times its minimum, using

```math
                \varepsilon=\frac1{10000 k^2},\qquad
                a=4e=\frac{12}{k-3},\qquad \delta=\frac1{100k}.
```

Use endpoint limits for open intervals. Identically zero rows may be suppressed. At a node generate the displayed checks on $H$ above. Carry the subset of the interval consistent with all ancestor edge conditions. Recurse only for nonempty child sets, intersecting the carried set with

```math
 \begin{aligned}
      q\gt0,\qquad |R_H|\le q^2,\qquad
           & q\gt y &&\text{for taking},\\[0pt]
           & q\le a y &&\text{for skipping},
 \end{aligned}                                                     \qquad (2)
```

where the first two conditions apply to **both** edges. Stop after all labels. Each node has one path, even when its carried set is disconnected. These are at most $O(k)$ comparisons of polynomials of degree at most two on any path.

At the end require **all** generated checks for the parameter under test, even those generated at nodes it would never reach. Genuine products satisfy them. A negative minimum on a passing product would follow a retained edge at every nonterminal node by the stronger skip rule. The small cut checks eventually exclude it. These implications use only the single product's own readings at this parameter.

### Why the tree is small

Call a node with two nonempty children a fork. Fix any fork with current set $H$ and let $Y$ be the minimum of its next factor $y$ on the original interval. Use units of $Y$ for factors and $q$, and $`Y^2`$ for remainders. Use $`t=q/Y`$ at **this** fork as the parameter. It is nonconstant because some $`t\le 2a`$ skip and some $`t\gt1`$ take. The interval in $t$ has length greater than $1/2$. All remaining scaled factors $`X_i=x_i/Y`$ lie between zero and two, with variation at most $`2\varepsilon`$, hence absolute derivative at most $`4\varepsilon`$. Write $`R(t)=R_H/Y^2`$. At any descendant with additional selected set $D$, the new residual and remainder in these units are

```math
         u(t)=t-\sum_{i\in D}X_i(t),\qquad
          R_D^*(t)=R(t)-\gamma\sum_{i\in D} X_i(t)^2 .                \qquad (3)
```

The slope of $u$ is between $`1-4k\varepsilon`$ and $`1+4k\varepsilon`$. The last sum with its coefficient has derivative bounded by $`8k\varepsilon\le\delta`$.

Consider a descendant fork reached after skipping at least five times **at forks** since the fixed fork, counting its own incoming path only. At that descendant, both child sets have $`0\lt u\le\delta`$. Indeed after the first such skip the residual is at most $2a$ and can only decrease at a fixed carried parameter. At the next skipped fork, some other carried parameter could take, so the next factor there is less than this residual bound. Its maximum over the interval is at most twice that bound. Skipping multiplies the bound by at most $2a$ again. Thus after five such steps use $`(2a)^5\le(26/k)^5\le\delta`$ for $k\ge256$.

Take a parameter $l$ from the skip child of the descendant and $r'$ from its take child. By the relative variation of its next factor, $`u(l)\le2a\,u(r')`$. Hence $`r'-l\ge u(r')/2`$. By (2), $`|R_D^*|\le u^2`$ at both points, so its secant has magnitude at most $`4\delta`$. By (3), the secant of $R$ there has magnitude at most $`5\delta`$.

There cannot be such a descendant fork on **each** side of the fixed fork. On its skip side $`t\le2a`$, $`|R(t)|\le4a^2\le1/64`$. On the take side at the two descendant parameters $`t\gt1`$ and $`t\le(1+\varepsilon)k+\delta\le2k`$ by (3). The taken factor at the fixed fork is at least one in these units. Hence at those two points $`R(t)\ge\gamma-\delta^2\ge1/4-1/64`$. For a quadratic the slope between two points is the derivative at their midpoint. The slope across the gap between two disjoint intervals lies between their own slopes. The increase across this gap would therefore be at most $`5\delta\cdot2k=1/10`$, less than $`1/4-2/64`$.

It follows that a full binary tree of depth seven cannot occur even with edges stretched into paths. Indeed on each side of its top fork one could follow five skip choices at the designated forks and still reach a fork. A binary tree of height at most $k$ excluding a stretched full tree of depth $b$ has at most $`\sum_{j=0}^{b-1}\binom{k}{j}`$ leaves. At a fork one child must exclude depth $b-1$ and both exclude depth $b$. Use induction and Pascal's identity, with one leaf for $b=1$. Unary steps do not increase this bound. Thus the number of nodes is $`O(k^7)`$, including unary paths. All tests, including the subsets of size at most seven, are polynomial in number.

## Using the pair observations

Start with the signed fields. Reject negative entries and include zero. Try the following two branches in parallel with a forced Boolean OR.

### When a diagonal value might be hidden

Try deleting at most two labels to leave a product on the others whose interactions with each deleted label are proportional to its factors. More explicitly try all exceptional sets $E$ of size at most two. If the entire incident support uses at most five labels, test all cuts there. Otherwise require that the nonisolated labels outside $E$ have positive mutual pairs and use [the rational triple formula](prefix.md#observable-procedure) to obtain $`Y_{ij}=\lambda x_i x_j`$ among them with $\lambda\gt0$. There are at least three such labels. Require $`Y_{ij}=\lambda x_i c_j`$ when $`j\in E`$ and $i$ is one of these outside labels. This does not constrain pairs within $E$.

Fix every possible cut assignment on $E$ in turn. Use the original mass, singletons and pairs, divided by $\lambda$, and include the chosen exceptions in $H$ at the outset. Then on a remaining label $i$ the residual $`d_i(H)=x_i(q-e x_i)`$ still holds, starting at

```math
              q=e\left(\sum_{i\notin E}x_i+\sum_{j\in E} c_j\right)
                         -\sum_{j\in H\cap E} c_j
```

with zero on isolated sites. Subtract each subsequently chosen $`x_i`$ as usual. Run the original prefix test on this remainder, requiring every assignment to pass. Its proof needs only this residual formula, the product pairs on remaining labels and genuine necessity of the checks. In particular every passing guess is safe on all cuts and one successful guess suffices.

To see the coverage, on the promise write the completed matrix as the Gram matrix of label vectors of dimension at most two, using the rows of the hidden factors. All their mutual inner products are nonnegative. If for some label $i$ no two disjoint pairs of remaining indices give an invertible two-by-two cross matrix, then outside $i$ there cannot be two disjoint bases of the plane. Either there are at most three nonzero vectors there, or all but at most one of them lie on a common line. Indeed if two line classes each have size at least two, pair across them twice. If just one does and has at least two outsiders, do the same with those. Four distinct directions also suffice. Collinear nonzero vectors point the same way by nonnegativity. Take $E$ to be $i$ and any one exceptional outsider. This gives the preceding branch, including the case of rank one.

### Recovering the plane

Otherwise, for every $i$ find the first disjoint two-element lists $I,J$ avoiding $i$ with invertible $`Y_{I,J}`$. Use

```math
                     M_{ii}=Y_{i,J}(Y_{I,J})^{-1}Y_{I,i}.
```

Put the original pairs off the diagonal. A rank-two completion must agree by elimination. Fail this branch for missing lists or unless $`M=RBR^\top`$ with $R$ rational of full column rank two and $B$ positive definite. Use two independent principal sites with positive definite submatrix, take $R$ to be the two full columns and $B$ the inverse of the principal submatrix. Verify the identity. On the promise of a sum of products spanning a plane, every factor lies in this observed column space. Indeed any vector in the kernel of $M$ is orthogonal to every factor by the sum of squares identity.

### Which directions to retain

Write the potential factor as $`Rw`$. Traverse the projective line once in positive order using $`w=(1,s)^\top`$ then $`w=(-s,1)^\top`$, both with $`-1\le s\le1`$. The first and last representatives are negatives. Keep directions where the entries of $`Rw`$ can be made nonnegative by a common sign. They are affine up to this sign. On each interval of fixed order and small relative variation, retain the parameter set satisfying all the simultaneous tests above. Treat individual breakpoints separately, using the original prefix checks directly. A direction giving zero pairs may always be retained.

Here is a finite prescription near zero factors. Take a common integer height bound $`H_*\ge2`$ for all rational affine comparisons and all quadratic polynomials in the tests, after positive clearing. Include every cut loss and every conditional test in this bound, regardless of the subsets. Only a bound is needed. For example, clear $R$ once to integer entries of magnitude at most $A$, taking $A\ge1$. Apply the tests to those scaled factors, invariant under common scaling. One can take $`H_*=10^6 k^{10} A^2`$. Each expression uses products of two affine factors, sums over at most $`k^2`$ pairs before accounting for the fixed singletons, and denominators dividing $`2r(r-1)^2`$. This also bounds the coefficients for (2) after clearing. All linear roots have rational denominators at most $`H_*`$.

Within distance $`\eta=1/(100H_*^4)`$ of a root of a nonconstant affine factor, on either open side, every such polynomial has constant sign. Indeed its value at the root, if nonzero, has magnitude at least $`H_*^{-2}`$, while its derivative has magnitude at most $`5H_*`$ in the portion of interest within $[-2,2]$. For a zero value, the derivative there is either zero or has magnitude at least $`1/H_*`$. Use the exact quadratic expansion, including identically zero polynomials. Thus one rational interior sample per such interval suffices. Passing there by the original prefix tests implies safety throughout by constancy of **every cut sign**. If any genuine direction is inside, the sample passes since every possible genuine check has constant sign.

Split also at all affine ordering or sign changes. Away from the tiny intervals, for each nonconstant factor split both sides of its root at distances $`2^j\eta`$ for $j\ge0$ until past the chart, subdividing each successive distance range into at least $`1/\varepsilon`$ equal parts, rounding this number up. Use the union of all breakpoints, including those from roots outside the chart where relevant. This gives the required relative variation simultaneously with polynomially many rational breakpoints of polynomial bit length. Constant factors need no splits.

The retained set is a polynomial union of intervals and points. Close it in the projective line. All retained directions still have nonnegative pairs and nonnegative loss on all cuts by continuity, including at endpoints. Every genuine product direction is retained. No common normalization of the individual products is required.

### A single test for the whole sum

Test whether $B$ is a nonnegative combination of $`ww^\top`$ on this closed set. Reject an empty set. In the cyclic order above, consider each open gap between successive retained arcs or points, using the **negative** of the first representative after wrapping around. For endpoints $`w,w'`$ in this order require

```math
                         w^\top B^{-1} w'\ge0 .                       \qquad (4)
```

When the entire line is retained no check is needed. A single point has the gap from its representative to its negative.

For the proof apply the positive definite map $`B^{-1/2}`$ to the vectors and normalize them to unit length. The question becomes whether half the two-dimensional identity is a convex combination of the corresponding trace-one projectors. Subtract half the identity and take twice the first row. At angle $\theta$ this gives $`(\cos 2\theta,\sin 2\theta)`$. The origin belongs to the convex hull of this compact set precisely when it is not contained in any open semicircle. Indeed a closest point of a missing compact convex hull gives a strictly separating linear functional, and the reverse implication is immediate. Equivalently every gap has length at most $\pi$ on this doubled circle. The positive determinant change preserves cyclic order and the undoubled gaps have lengths from zero to $\pi$. The exact condition for each is (4). Equality includes antipodal doubled points.

On the promise the hidden directions give the required combination because $R$ has full column rank. Conversely (4) gives some finite combination of products with safe pair readings, hence $Y$ itself is safe by linearity. This is one common decomposition for all cuts. Neither real angles, the square root of the matrix, nor the weights occur in the paid test.

## Exact generation and physical cost

All matrices in this argument come from constant-size determinants on the integer grid, rational row checks and at most a common clearing over polynomially many entries. Their bit lengths and $`\log H_*`$ are polynomial in $k,W$, where $W$ is the width of one unsigned input field. The tree for any interval uses (1) recomputed from its index set. A path set is tested for emptiness by sorting the roots of the linear and quadratic comparisons, checking the roots themselves and the open intervals between them. Multiplicities and leading signs suffice between roots. Use the same construction to intersect all generated tests and to order the resulting arc endpoints.

No exact real arithmetic device is necessary. Each root is rational plus a rational multiple of a square root of a nonnegative rational. To compare roots or check (4), after positive clearing the only expressions needed have the form $`a+b\sqrt d+(c+f\sqrt d)\sqrt e`$ with rational coefficients and nonnegative radicands. Compare the signs of the two terms first. For opposite signs compare their squares by a single-radical sign test, itself by signs and one squaring. This includes exact equality. No degree growth occurs from sorting or intersection, since endpoints are selected from the original roots. The angular calculations occur only in the proof.

Pad the polynomial loops and node lists to the bounds above, guarding divisions by nonzero flags and using exact integer comparisons. For $G$ two-input AND gates and free NOT equations, the physical cost is $`2N+4G`$ inequalities including the binary input's ambient cube. Force the Boolean accepting bit by equation. Generation, $G$ and all bit lengths are polynomial. The first step subtracts the two supplied fields exactly, including on duplicates and cancellations. Safe points outside the genuine cone may pass or fail. The proof neither restricts real redesign nor imposes a shift.

## Opposite orders with no short identities

Here and below $r\ge10$. Number the labels $`0,\ldots,k-1`$. The first $r$ are rare and the other $f=2r$ are fillers. Take $`C=2^{3k}`$. Use the sum of the products with factors

```math
            x_i=2^i+C\mathbf1_{i\ge r},\qquad
            y_i=2^{k-1-i}+C\mathbf1_{i\ge r}.
```

Within each part the orders are opposite. No nonzero vector in $`\{-1,0,1\}^k`$ annihilates either factor. First the coefficient of $C$ must vanish, then the highest signed power dominates. The rare diagonals $`4^i+4^{k-1-i}`$ occupy $r$ different bins, even up to common scaling. Disjoint pairs of rare labels suffice for every diagonal reconstruction since the ratios on these labels are distinct. Every completion of rank at most $h$ changes at most $h+2$ diagonal entries from this one, by the rank of a diagonal difference. At fixed $h$ the number of bins remains linear.

Both products are genuine. For either let $z$ denote the factors. Match each rare pair $i,j$ by its mass $`z_i z_j`$ on masks with exactly those rare sites, uniformly completed. For each rare $i$ the remaining required readings at fillers $l$ are

```math
           d_l=z_i\left(z_l-\frac{r-2}{f}\sum_{j\ne i,\ j\lt r}z_j\right).
```

Choose only this rare label with one required filler $l$ and uniform remaining fillers. Set $`a=(r-2)/(f-1)`$, $`s=\sum_l d_l/(r-1)`$. The mass for $l$ is $`(d_l-as)/(1-a)`$. These sum to $s$ and reproduce the readings. They are positive because each $`d_l/(Cz_i)`$ differs from one by at most $`(r+1)2^k/C`$ while $`1-af/(r-1)\ge1/(2r)`$.

The residual filler pairs divided by $`C^2`$ differ from one by at most $`\eta=1/(128 k^2)`$. Indeed the mass already used is bounded by $`r^2 2^{2k}+4rC 2^k`$, and the original filler pairs lie between $`C^2`$ and $`(C+2^k)^2`$. Use the [positive edge mixture](../cc-marginal-exchange/compare.md#genuine-by-a-short-list-of-two-cell-laws) at `63d018f987a269c5c91eaf36670ec80cd3d303cc` on just the $f$ fillers. For this size the coefficients in that formula satisfy $`a\le1/2`$, $`b\le1/4`$, $`1-2a+b\ge1/4`$. The errors in mass and singleton readings are bounded by $`5\eta,3\eta`$, so the auxiliary endpoint sums have error at most $`11\eta`$ and the edge weights at most $`54\eta\lt1/\binom r2`$. This supplies the remaining pairs with positive weights.

## A genuine sum outside the plane test

Keep $f=2r$ fillers. Use one marker $A$ and $r-1$ other rare labels numbered from zero. With $`d_0=1/(100C)`$ use rows of two nonnegative factors $x,y$ given by

| Label | Row |
|---|---|
| Marker | $`(10,d_0)`$ |
| Other rare label $i$ | $`(0,2^i)`$ |
| Filler | $`(1,C)`$ |

All distinct pairs are strictly positive in the sum. For every pair of nonfillers use its observed mass, the product of its two second entries, with uniformly drawn filler completions. Write $v$ for the second entries on all nonfillers and $`b_i`$ for the observed reading to a filler, equal to $`Cv_i+10\mathbf1_{i=A}`$. Use masks with nonfiller $i$ alone and uniform fillers at mass

```math
              \frac{f b_i-(r-2)v_i\sum_{j\ne i} v_j}{r-1}.
```

These are positive and match every remaining nonfiller edge. The mass used so far is at most $`2^{2r}+4(C2^r+10)\lt C^2`$, so the remaining constant filler pairs are positive and can be supplied by a uniform filler law. This proves genuineness. Multiplying by $`(100C)^2`$ suffices for integral pairs. Both constructions here fit the grid with common cancellation since their entries then have $O(k)$ bits. The other rare labels alone give $r-1$ different positive bins. Two disjoint bases outside any site are obtained by twice pairing an ordinary rare site with a filler. No deletion of two labels can leave a rank-one product on the others, by the same cross minor.

Suppose the observations were a sum of safe products in this plane, in original units. Such a sum must reproduce the whole rank-two matrix by uniqueness of every diagonal. Absorb square roots of weights in the factors, writing them as $`\alpha x+\beta y`$. Consequently

```math
                \sum\alpha^2=\sum\beta^2=1,\qquad
                \sum\alpha\beta=0 .
```

Each factor can be taken nonnegative. For a nonnegative product with marker entry $u$ and sum $s\gt0$ off the marker, the singleton cut at the marker requires $`(r-2)us\le s^2-\sum_{i\ne A}z_i^2`$, where $z$ is that product's factor. This follows by multiplying its loss by $r(r-1)$. Every nonzero direction here has $s\gt0$. Therefore

```math
     \beta\ge0,\qquad -d_0\beta/10\le\alpha,\qquad
      (r-2)(10\alpha+d_0\beta)\le f(\alpha+C\beta)+(2^{r-1}-1)\beta .
```

In particular $`\alpha\le C\beta`$ since $`(10(r-2)-f)C\gt fC+2^{r-1}`$. Summing $`(\alpha+d_0\beta/10)(C\beta-\alpha)\ge0`$ now gives $`Cd_0/10-1\ge0`$, impossible. So even allowing **every safe direction** in the observed plane fails. The uniform filler construction itself gives cheap orbit columns, enumerating candidate filler sets by transposition classes and nonfiller subsets of size at most two. Here the filler class is observed, since among distinct rows only fillers coincide and the other rows span the plane after removing any two. Thus this obstruction limits a particular decomposition, leaving the general rank-two decision open.

## Evidence and comparison

[pencil.py](pencil.py) checks 16,384 choices of a synthetic residual parameter on fourteen geometrically separated factors. All 16,384 different histories pass the skip and take comparisons alone. Across 32 choices of the starting quadratic, including quadratics interpolating prescribed paths, the maximum number of sampled leaves after remainder pruning is ten. These are local tests of the tree bound, with no assertion that each polynomial comes from a genuine product. The script also checks the weight estimates, diagonal recovery and exact endpoint comparisons at $`k=30,72,258,360`$, including equality and deviations of both signs after scaling by $`2^{257}`$. The first family uses 11, 25, 87 and 121 bins in those tests. The second has 9, 23, 85 and 119 bins on the ordinary rare sites alone.

[Pencil.lean](Pencil.lean) proves the omitted-factor and singleton comparison estimates, the small secant bound, two quadratic slope identities or implications and the final jump contradiction. Lean 4.19 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. The organization of the tree, geometric coverage, charts, precision, examples and price are hand proofs. No full circuit was instantiated.

The finite direction hull criterion is classical frame scalability. See [Kutyniok, Okoudjou and Philipp, Theorem 3.9, p. 8](https://arxiv.org/pdf/1310.8107#page=8), [publication](https://doi.org/10.1090/conm/626/12507), and the explicit planar condition in [Chen et al., before Example 3.2, p. 12](https://arxiv.org/pdf/1406.2137#page=12), [publication](https://doi.org/10.1109/TIT.2015.2441071). The proposed contribution is to generate sufficiently many certified directions at polynomial cost from the observed pairs, using (1)–(3). Priority and independent review are open.

```sh
D=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-marginal-diagonal
python3 -B "$D/pencil.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Pencil.lean")
```
