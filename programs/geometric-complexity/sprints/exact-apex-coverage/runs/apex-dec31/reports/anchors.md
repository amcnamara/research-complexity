# The full smaller comparison cost with prescribed labels kept tied

**Supervisor candidate for [signed reuse and faces](../../../../../OBLIGATIONS.md).** Take any nonempty set of binary words of affine dimension $r$ in the original bit coordinates. One can keep all those words tied to the apex, discard $r+1$ positions and retain the whole comparison problem on the rest. Even the local rank of wire values on the subspace preserving those ties must pay the smaller minimum. This holds arbitrarily near a single specified price. The count is exact. Moreover [one and the same set of physical comparisons](anchor-sharing.md) attains all the local minima for any prescribed finite list of such tests at distinct rays of the same remaining size.

The [earlier edge construction](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/merged-fan/edge.md#an-exposed-join-at-any-two-words) keeps two words tied. Here the set can contain exponentially many words and need not itself be a face. There is a sharp worst case for the number of positions lost with a coordinate subcube and no extra ties. Neither the sharpness nor the rank bound gives a superpolynomial growth step.

## Model and precise result

In the [exact model](../../../SPRINT.md) set $`D_j=1+j(j+1)/2`$. A price $w=(a,y)$ on $k$ bits has gap
$`h_x(w)=H_x w=a-p(x)^\top y`$ at word $x$, where $p$ lists the bits and distinct pair products. In particular every multilinear quadratic on the cube is a gap vector for a unique price. A high price has all gaps nonnegative. On a simple wall just one vanishes. At each simple price away from proper within-wire vertex equality cuts require some physical maximum with a nonpoint exposed face. The graph takes raw coordinates and zero, with binary addition and maximum, no output and arbitrary reuse. Each physical gate counts once including discarded wires. Write $L(k)$ for minimum total cost and $M(k)$ for minimum comparison count with sums accounted separately.

Fix the words $A$ of bit affine dimension $r$ and put

```math
 T=\mathrm{aff}(A)\cap\{0,1\}^k,\qquad
 W_T=\{w:h_x(w)=0\ \text{for every }x\in T\},\qquad n=k-r-1\ge2 .
```

There is an $n$-dimensional **coordinate** subcube $B$ disjoint from $T$ and a nonzero rational high price $c$ whose tight words are exactly $T\cup B$. On this set every quadratic gap reading on $B$ extends linearly in its coefficients to a quadratic gap reading zero on $T$. Equivalently the exposed correlation face is the join of the two displayed hulls. If $A$ itself is the exact tight set of some high price, one may instead take $T=A$. The statements below hold for **any** such join price and extension, including this option.

For a graph $G$ let $R(G,T,c)$ be the real dimension of the span of its wire values **modulo raw prices**, restricted to $`W_T`$ in a sufficiently small open neighborhood of $c$. This uses a single linear relation on the whole neighborhood in the subspace. The rank stabilizes on shrinking the neighborhood, since it is a bounded nonincreasing integer. Equivalently use the infimum. Points of $`W_T`$ here can be on either side of the high cone. For every exact cover,

```math
                         R(G,T,c)\ \ge\ M(n).                         \qquad (1)
```

The [simultaneous construction](anchor-sharing.md) proves equality after minimizing the left side. When every sample must be high, one may instead stack values and two one-sided slope readings at the specified multiple ties below and still get (1). High values alone obey a different bound.

## Exposing all the anchors and the free cube

Select $r$ bit coordinates $v$ giving affine coordinates on the affine hull of $A$. Such a minor exists by rank. Write the remaining bits as one bit $s$ and a payload $z$ of length $n$. On the affine hull,

```math
                         s=l(v),\qquad z=L(v)
```

for rational affine forms. Write $u=(v,s)$ and let $d(u)$ be a nonzero integer multiple of $s-l(v)$, integral on the selector cube. Choose its sign so some value is positive. Let $p$ be its least positive value and $`u_*=(v_*,s_*)`$ any mode attaining $p$. Take $B$ to be that mode with all payloads.

For $`0\lt \epsilon\lt p/(r+1)`$ rational, define the quadratic

```math
        Q(u)=d(u)\big(d(u)-p+\epsilon\,d_H(u,u_*)\big).
```

Here $`d_H`$ is Hamming distance from the fixed mode, an affine form on bits. Negative residuals have negative second factor. Positive residuals are at least $p$, with second factor strictly positive except at $`u_*`$. Thus $Q$ is nonnegative with zeros precisely where $d=0$ or $`u=u_*`$. In particular no sign assumption on the affine interpolation of the bits is necessary.

Put $`R(v,z)=\sum_i(z_i-L_i(v))^2`$ and use as the gap at $c$

```math
           C(u,z)=KQ(u)+R(v,z)-\frac{d(u)}p R(v_*,z).                \qquad (2)
```

In the last term first use $`z_i^2=z_i`$. This makes $`R(v_*,z)`$ affine in the payload, so the product is still quadratic. In the exceptional mode this cancels the entire cost. At $d=0$ it leaves the squared deviations, with zeros exactly $T$. Choose $K$ large enough on the finite remaining modes. For instance divide one plus the maximum absolute remainder by the smallest positive $Q$ if any. No large factor is needed when there are no other modes. There are nonzero gaps because in a mode from $A$ only one payload belongs to $T$.

For any smaller price $b$ write $`f_b(z)=h_z(b)`$ as its multilinear polynomial. Use the following price extension $E$ given by its gaps

```math
           h_{(u,z)}(Eb)=f_b(z)-f_b(L(v))+\frac{d(u)}p f_b(L(v_*)). \qquad (3)
```

Evaluate on the affine forms before reducing selector squares on binary selectors. This is rational linear in $b$, is zero on $T$ and gives precisely $`f_b`$ on $B$. Hence on homogeneous displayed columns the span for $B$ meets the span for $T$ only in zero. Indeed (3) can read every functional on the first while killing the second. This proves the join assertion. The gap $d^2+R$ alone exposes $T$.

If $A$ is exposed by a nonnegative quadratic $P$, restrict $P$ to mode $`u_*`$ and extend that restriction by (3). Write the extension as $P'$. Add $\eta(P-P')$ to (2) for sufficiently small $`\eta\gt 0`$. On $B$ this changes nothing, on $T$ it adds a positive multiple of $P$, and strict inequalities elsewhere persist. This proves the stated option without presuming that an arbitrary list is a face.

## Why $r+1$ can be necessary

For $r\ge1$ take $`k\ge\max(2r,r+3)`$ and all anchors $`(v,v,0)`$ with $`v\in\{0,1\}^r`$, the zero block filling the spare bits. This is already the full binary part of its affine hull. Suppose a high price has exactly these anchors and a disjoint coordinate cube with at most $r$ positions fixed as its zeros. At least one duplicated pair has **neither** position fixed. Otherwise each pair has exactly one fixed and there is no other constraint, so some anchor belongs to the cube.

Since all words in the cube are tight, the mixed coefficient on the two free positions is zero. Keep all other bits zero. The gaps at $00$ and $11$ are zero by the anchors. The other two gaps sum to zero by the vanishing mixed coefficient and are nonnegative. These words are neither anchors nor in the cube, since they have the same fixed positions as the zero anchor. This contradicts exactness of the chosen tight set. At $r=0$ the whole cube cannot be disjoint. This is a worst case for this specific geometry. It gives no lower bound against extra ties, noncoordinate images or overcoverage by a graph.

## Local rank, including high samples

At a join price $c$, expose every wire and take the supports of those faces in directions $Eb$. Equivalently these are the one-sided derivatives at $c$. Addition persists, a strict maximum passes the attaining child, and a tie takes the maximum. The new input rows are rational. Realize them by signed pairs with the [usual cost convention](wall-rank.md#eliminating-dependent-columns). One physical maximum per remaining comparison suffices. Positions may be repeated and the map is fixed for all $b$.

The induced graph covers the $n$-bit walls. For any simple smaller $z$ price $b$ and sufficiently small $`\delta\gt 0`$, the full price $`c+\delta Eb`$ is high with zeros exactly $T$ and the one word $`(u_*,z)`$. Approach through generic simple prices of that word by a Hamming penalty against all others, then avoid proper cuts. Some fixed maximum has two attaining slopes with difference a nonzero multiple of $`H_{(u_*,z)}`$ along a subsequence by finiteness. The slopes still attain at the limit. Their difference pulls back to the same multiple of $`H_z`$, so it survives even though the anchor normals are killed. For small $\delta$ these are second exposures of the faces at $c$. Thus a wire of the induced graph has distinct height readings. A sum or a passed wire cannot be the first change. This proves actual coverage also for the physical signed realization. It is the [common cone transfer](../tickets/ac-charge-rank/transfer.md) with zero images for the anchors.

Any local linear relation modulo raw on $`W_T`$ persists on directional differentiation along $Eb$ for **all** $b$, since $Eb$ lies in $`W_T`$. The induced functions therefore have rank at most $R(G,T,c)$. For clarity, in topological order keep a comparison just when its value is independent of raw and earlier columns on all smaller prices. Substitute the fixed dependencies at the others. This preserves the signed functions globally. Their rational polyhedral linear pieces give rational dependencies by solving the finite slope equations. A nonzero height width on any old wire forces a bend in its expression on retained wires. If every physical maximum had point face, all such expressions would be locally linear, impossible. This realizes a cover with at most $R(G,T,c)$ comparisons and proves (1).

For a **high-only** version take the same prices $c+\delta Eb$ for dense simple smaller $b$ and arbitrarily small positive $\delta$ for each $b$. Stack value rows and the two extreme readings along $`Ee_0`$, the image of the smaller height direction. The readings are the right and left derivatives, both oriented in the increasing direction. Include the corresponding raw rows. The evaluations are at high prices, although the derivative on one side can use a direction leaving the cone. Any common relation passes to the induced value rows by differencing at $c$ and to the two readings by second exposure. The extreme readings select consistent physical slots through all ties. On the induced table real and rational dependencies have the same dimension. Value relations extend by continuity to rational linear pieces on the walls and the readings themselves are rational. There are only finitely many slope rows to impose. The [two-reading bound](wall-rank.md) gives $M(n)$ again. The rank on this test in any small neighborhood cannot exceed the local rank there since the direction stays in $`W_T`$.

With **values alone** on those high samples let the rank be $v$, and let $g$ be the original number of maxima. Differencing gives at least the value rank on the smaller walls. The [value estimate](value-rank.md) therefore gives, with logarithms to base two,

```math
        p_0=\log\frac{n}{1+\log(2g)}\ \to\infty
         \quad\Longrightarrow\quad v\ge(\tfrac12-o(1))n^2p_0.         \qquad (4)
```

Using $g$ rather than the possibly smaller residual count only weakens that estimate. These samples are limits, within $`W_T`$, of prices with precisely $T$ tight by moving a little towards an exposing price of $T$. In particular in **each individual simple wall**, taking $T$ to be its singleton, values of a graph with polynomially many maxima must have rank at least $`(\tfrac12-o(1))k^2\log k`$ even arbitrarily near the indicated join price. By contrast the raw comparisons $`\max(a,p(x)^\top y)`$ for all words have rank zero on the entire high cone. One cannot use (1) for high values without the readings or a bound on $g$.

## Transfer from published geometry

The comparison used the [prescribed edge](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/merged-fan/edge.md) and [actual facet count](../../../../cost-of-convolution/runs/convolution-dec31/tickets/cv-target-rows/facets.md) as published at `ae2c9246d6d60307655c69bc14a2c20aab6e7327`. The former uses two modes of Hamming penalties. Equation (2) replaces them by an affine interpolation with a signed residual. The rank proof is independent of the facet count.

**Separate conditional consequence.** Accepting the latter written candidate on $n$ bits, fix also any prescribed edge in $B$. For $m\ge3$, $t\ge1$ and $t+8m+3\le n$, there are at least $(m!)^t$ actual ambient correlation facets through **all anchors and that edge**. Indeed take each supplied facet of $B$ through the edge and join it to the anchor hull. This is a relative facet of the exposed join. Some ambient facet intersects the join in precisely that relative facet, since the latter is the intersection of all ambient facets containing it and is maximal proper in the join. Distinct traces require distinct facets. This transfers the order of the logarithm, $\Omega(n^2\log n)$, to prescribed anchor sets. It does not price the physical comparisons realizing these traces. The [mixed selector review](../../../../cost-of-convolution/runs/convolution-dec31/tickets/cv-check-rank/review.md) assumes two paid lifts of a Minkowski identity. Here the residual intersection in exact subtraction has no such cost bound.

The comparison with [rank near a middle-layer tie](slice-records.md) is about the sampling domain. There the labels varied through a large layer. Here every sample keeps the prescribed labels tight and even a single wall carries the leading estimate under its size hypothesis. The [next note](anchor-sharing.md) gives the matching minimum, simultaneous reuse, tests and verification scope.
