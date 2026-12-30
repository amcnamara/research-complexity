# Finite value bounds without clearing denominators

ROBUST · Author argument for [scale](../../../../../../OBLIGATIONS.md) · [Exact host slice](host.md)

**Main result.** A bounded real affine decoding of the readings is enough for a polynomial integer price test. The proof counts nearby integer prices *together* with the intended prices. No rounded function is wired into a circuit. This distinction allows arbitrary graph behavior between the tested integer inputs, arbitrary real decoding coefficients and even small errors in the decoded hull. Exact tie transport needs its own test.

## Statement

Use the [host and slice](host.md) with $`n=t+m`$ even, $`n\ge4`$, $`t\ge1`$, $`m\ge2`$. Reset the margin to one. Put

```math
d=tm,\qquad K=16dm,\qquad J=2mK,\qquad P=m^2+1,\qquad R_0=2PK .
```

For $`z\in[0,J]^d`$, the fixed affine map $F$ into mark prices has maximum norm at most $`R_0`$ and $`h_X(F(z))=2h_{C_n}(w(z))`$. The following statement also applies directly to the correlation score by taking $`X=C_n`$ and $`F(z)=2w(z)`$, with $`R_0`$ replaced by $`2R_0`$ in the radius and decoder estimates.

Let $`Y\subset\mathbb R^p`$ be any nonempty compact convex display. Fix before testing prices

* a center $`y_0`$ with $`\sup_{y\in Y}\lVert y-y_0\rVert_1\le V`$,
* a real affine decoder $`D(y)=L(y-y_0)+c`$ with $`\lVert L^\top\rVert_{\infty\to\infty}\le A`$, and
* an error $`\delta\ge0`$ such that $`D(Y)`$ and $X$ are within Hausdorff distance $`\delta`$ in the sum norm. Each point of either set must have a partner in the other set within that distance. Only the resulting support error at $F(z)$ is needed.

Let $`N=d+p`$. Let $`f_N`$ bound the lattice width of every compact convex set missing the integer lattice, in every dimension from one to $N$. This is the minimum width in a nonzero integral direction. One may take $`32N^3`$ from the [prior elementary estimate](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/grid-faces/slices.md) at `9420f498f8b024c6585a40d89b5bf279a67fccf6`. The classical estimate $`f_N=C N^{3/2}`$ for a universal constant is discussed below. Choose an integer $s$ and a real $`\lambda`$ as follows.

```math
s>2J f_N,\qquad \lambda>0,\qquad
\epsilon+\frac{Vs}{2}+\lambda R_0\delta <\frac{\lambda}{2},\qquad
B=\left\lceil\lambda A R_0+s/2\right\rceil. \qquad (A)
```

Suppose a graph approximates $`h_Y(q)+a(q)`$ to uniform absolute error $`\epsilon\ge0`$ at every integral $q$ of maximum norm at most $B$. The addition $a$ is any one fixed finite convex function. Count $G$ physical binary maxima once each in a deterministic finite acyclic signed real affine and maximum graph, with biases, free fan-out, skip wires and arbitrary depth. Then

```math
(m!)^t\le 2^G \max_{0\le r\le N}\binom{G+2p}{r}. \qquad (B)
```

Separately, if $`h_U(q)-a(q)`$ approximates $`h_Y(q)`$ to the same accuracy on these prices, with $U$ a polytope having a real lift of $b$ inequalities, then

```math
(m!)^t\le 3^{b+p}. \qquad (C)
```

Here equations are free, the lift can have unbounded fibers and $a$ can in particular be a negative-side support (subtracted with coefficient one). Neither conclusion charges the cost of a supplied term to a graph returning only a difference. Both tests allow a new representation as long as it meets the same scalar guarantee.

For balanced rows and $`p=O(d)`$, (B) forces $`G\ge (1/4-o(1))n^2\log_2 n`$. Indeed if $`G\le n^2\log_2 n`$ the log of the binomial factor is $`O(d\log\log n)`$ by the usual binomial estimate or $`2^{G+2p}`$ when $`G+2p\le2N`$. Also $`t\log_2(m!)=(1/4+o(1))n^2\log_2 n`$. In (C) we obtain $`b\ge t\log_3(m!)-p`$.

For example, take $`R_0\delta\le1/4`$, $`s=1+\lfloor 2J f_N\rfloor`$ and $`\lambda=1+4\epsilon+2Vs`$. For $`A=O(1)`$, $`V=O(d)`$, $`p=O(d)`$ and unit error, the classical estimate gives $`s=O(n^7)`$, $`\lambda=O(n^9)`$ and $`B=O(n^{14})`$. The elementary estimate gives $`B=O(n^{17})`$. Both use logarithmically many bits per integer input and neither contains a common denominator. For the original radius $`R=65536d^5m^3(m^2+1)`$, balanced rows give $`R=\Theta(n^{15})`$, so even the original box suffices for large $n$ in the first case. These are sufficient tests. They are not claims of optimal precision.

## Put the intended and tested prices in the same convex region

Use real coordinates $`(u,q)\in\mathbb R^d\times\mathbb R^p`$ and define $`z=u/s`$. Work in the closed bounded polytope

```math
0\le u_i\le Js,\qquad
\lVert q-\lambda L^\top F(u/s)\rVert_\infty\le s/2. \qquad (D)
```

Only $q$ is presented to the graph. Condition (A) places all integral pairs of (D) in the tested physical box. Define $`\Phi`$ to be the graph value (or $`h_U`$ for (C)). Subtract $`q\cdot y_0`$, add $`\lambda F(z)\cdot c`$, and divide by $`2\lambda`$. These are affine corrections on the enlarged domain. For every integral pair the corrected value approximates

```math
h_{C_n}(w(z))+\frac{a(q)}{2\lambda}
\quad\text{with error at most}\quad
\eta=\frac{\epsilon+Vs/2+\lambda R_0\delta}{2\lambda}<\frac14 .
```

Indeed changing the price of $`Y-y_0`$ within (D) changes every score by at most $Vs/2$. At the central price the corrected support before division is $`\lambda h_{D(Y)}(F(z))`$. Pairing the two hulls bounds the remaining error by $`\lambda R_0\delta`$. The convex addition stays at the actual input $q$ throughout. Its slopes can be unbounded across the family. Nothing is assumed about its variation over the price interval.

The variables $u$ organize the proof. They are never demanded of a competing representation. The same physical $q$ may occur with several $u$. The count below includes all such coincidences.

## Count even very thin intersections

This adapts the [finite grid proof](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/grid-faces/grid.md) at `8163734e150b85e3a620123b31adbd2aab445f31`. The change is a joint count in (D). A sampled block now has moving, possibly irrational faces.

For each independently chosen order in each selector row let $T$ be the array with entries $`K(2j-1)`$ at rank $j$ in that row. For each of the $`(m!)^t`$ arrays count integral pairs in

```math
z\in T+[1,2)^d,\qquad
q-\lambda L^\top F(z)\in[-s/2,s/2)^p . \qquad (E)
```

These are inside (D). The intervals for $u$ have integer length $s$, and so do those for $q$ once $u$ is fixed. Each array has exactly $`s^N`$ sampled pairs, independent of the centers.

**Key capacity bound.** A real affine flat of dimension $r$ meets one block (E) in at most $`s^r`$ integral pairs. If its projection to the $u$ coordinates has dimension $j$, select $j$ coordinates injective on this projection by row rank. This gives at most $`s^j`$ possible integral $u$. For each, the fiber in $q$ has dimension $`r-j`$. Repeat with $`r-j`$ coordinates in the now fixed intervals. Multiplying proves the bound. Treating a tilted block as an axis-parallel cube by rounding the center would not justify this count.

Consider any compact polytope inside (D) on which the corrected answer is affine. Slice it independently of the orders as in the [prior section argument](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/grid-faces/slices.md). Here are the details with these parameters.

1. Start with the whole ambient flat. Drop empty lattice sections. In an ambient flat of dimension $r$ use affine integral coordinates for its lattice. For the current section $C$ stop if $r=0$ or every translate of $`C/(2J)`$ in these coordinates contains a lattice point.
2. Otherwise a missed translate has width at most $`f_N`$ in a primitive integral direction. This also covers lower-dimensional compact sections, by slightly thickening the missed translate. Thus $C$ has width at most $`2J f_N\lt s`$ there. Taking its integral levels gives at most $s$ child flats of dimension $`r-1`$. A primitive row extends to integral unimodular coordinates, so each child still has affine integral coordinates. Only equations are added. Consequently the final flats $E$ cover every integral point with

```math
\sum_E s^{\dim E}\le s^N .
```

3. In a final section let $a_0$ be any integral point and $b_0$ any real point. The stop condition gives an integral point of $`a_0/2+(1-1/J)b_0/2+C/(2J)`$. Doubling and subtracting $`a_0`$ gives $`b_1=(1-1/J)b_0+y/J`$ for some $`y\in C`$. Thus $`b_1`$ and its midpoint with $`a_0`$ are integral in the same section, and $`\lVert z(b_1)-z(b_0)\rVert_\infty\le1`$. The identities are affine and so survive the coordinate change. In dimension zero take the only point.

### Why one vertex specifies the whole order array

Write $`z_i`$ for a selector row. Subtract $PK$ from the correlation support on our slice. The remaining excess is

```math
e(z)=\max_{i,\ S\subseteq[m]}\left(K|S|^2-\sum_{j\in S}z_{ij}\right)\ge0.
```

Indeed with $l$ active selectors, the selector score is $`PK-PK(l-1)^2`$, the payload score is at most $`m^2K`$ and all cross terms are nonpositive. Exactly one selector with empty payload attains $PK$. With one selector the displayed excess follows. On (E), each nonempty set has excess at most $-1$ since the smallest $k$ distinct positive odd integers sum to $`k^2`$.

Suppose a final section contains $`a_0`$ sampled for $T$. Apply step 3 to each real $`b_0`$ of this section. The same nonempty competitors have twice their midpoint score at most $`e(z(b_1))-1`$, and the empty competitor gives zero. The endpoint sum minus twice the midpoint for the target, including its convex addition, is thus at least $`\min(1,e(z(b_1)))`$. The corrected answer is affine and the three errors cost at most $`4\eta\lt1`$. Therefore $`e(z(b_1))\le4\eta\lt1`$.

Use the $d$ slacks of the nonempty prefixes of $T$, each the sum of the corresponding $z$ entries minus $K$ times the squared prefix length. Every slack is at least $-1$ at $`b_1`$, hence at least $`-1-m\ge-2m`$ at $`b_0`$. At $`a_0`$ each is at most $2m$. Take a vertex minimizing their sum on the section. Compactness ensures existence. Adding $2m$ to each slack gives nonnegative numbers of sum at most $4dm$ there. Every original slack has magnitude at most $4dm$. Subtract successive slacks starting at zero. Each entry of $z$ at this vertex differs from its prescribed odd multiple of $K$ by at most $`8dm=K/2`$. This uniquely identifies $T$ and lies strictly inside all logical box constraints. The vertex may lie on the price interval walls and need not be integral.

### What the two representations pay

For (B), choose a winning slot at each physical maximum, including on tied inputs. Topological substitution yields at most $`2^G`$ closed convex branch regions, each described by at most $G$ inequalities and affine output. Intersect each with (D) and slice it once. On a final flat of dimension $r$ a selected vertex needs $r$ independent tight rows, since otherwise a small segment in their common kernel stays feasible. This uses the ambient flat even if its section has smaller dimension. The $2d$ logical walls are slack. The $2p$ physical price walls are eligible along with the $G$ comparisons. So at most $`\binom{G+2p}{r}`$ arrays occur in this section.

For (C), take the region where a given vertex $v$ of $U$ wins, allowing all ties. Intersect with (D) and slice once per $v$. At a selected section vertex record the full winning face $Z$ of $U$, containing $v$, and the tight price walls (lower, upper or neither in each coordinate). On this flat these records determine the selected vertex. Indeed $Z$ specifies all tight comparisons of $v$ with vertices of $U$, the logical walls are slack and the tight rows must span as above. There are at most $`3^p`$ wall records. Across all $v$, at most $`3^b`$ incident pairs $`(v,Z)`$ occur by the [prior incidence argument](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/grid-faces/calls.md) at `2051c77f6f7277d7c20c4052f120c6f5c7f22209`. Namely their full preimages in the lift are nested nonempty faces. Each inequality is tight on both, on the smaller face only, or on neither. Tight rows distinguish faces by taking a relative interior point and extending any segment through it a little inside the lift. The pair is recovered by projection. This argument needs no bounds on the number of vertices in a fiber.

In either case multiply the array count on the flat by $`s^r`$ using the capacity bound. Sum over the flats at cost at most $`s^N`$ per branch or per fixed $v$, retaining for (C) only faces incident to that $v$. Sum over the branches or vertices. Cancel $`s^N`$ from the total sample count $`(m!)^t s^N`$ to obtain (B) and (C).

## What this transfers

The argument is a counting proof, with no cost assigned to listing a test set or choosing a maximizing cover. There is no common denominator in (A). A rational decoder of large printed size may still cost that much to specify. Real decoder existence here gives a nonuniform implication only. The proof uses no output of a price-dependent gate to choose the decoder. In particular, it does not infer a single decoder from a collection of price-specific witnesses.

The width input $`O(N^{3/2})`$ is the established result of [Banaszczyk, Litvak, Pajor and Szarek, Proposition 2.3 and Theorem 2.4](https://case.edu/artsci/math/szarek/TeX/flatness.pdf#page=9), also stated by [Averkov, Hofscheier and Nill, v1, page 2](https://arxiv.org/pdf/1911.03511v1#page=2). The explicit coarse option uses only the cited project estimate. Width, the prefix scores, the slicing rule and the lift incidences are prior inputs. The extension here counts both sets of coordinates, allows real offsets and Hausdorff error, and pays for walls in the extra coordinates. It neither exceeds the face-count order nor turns a bound for one supplied term into a bound for its difference.

## Redundant displays

There is a dimension tradeoff when $`p\gg d`$. Suppose $`Y=T X+c_0`$ with $T$ an injective $`p\times M`$ matrix, $`LT=I`$, $`\lVert L^\top\rVert_{\infty\to\infty}\le A`$ and center bound $V$ as above. One can always replace $p$ in (A)–(C) by $M$ at the cost of replacing $A$ by $pA$, keeping $V$ and taking $`\delta=0`$.

Indeed take an $`M\times M`$ row submatrix $U_0$ of maximal absolute determinant. Its determinant is nonzero. Each entry of $`TU_0^{-1}`$ has magnitude at most one by replacing one selected row and expanding the determinant. Thus $`U_0^{-1}=L(TU_0^{-1})`$ has absolute column sums at most $pA$. Restrict prices to the selected coordinates, with zeros elsewhere. This takes the support of the coordinate projection of $Y$, where the decoder now uses $`U_0^{-1}`$. Projection cannot increase the sum-norm center bound. The restriction preserves integrality, the comparison count, the convex addition and any positive lift budget. No extra charged call occurs. This is an existence argument. There is no assumption that such a submatrix was printed or selected efficiently. For literal copies the common-price restriction in the subdivision test can do better.

## Checks

[Intervals.lean](Intervals.lean) proves that moving the second set of integer intervals independently over each projected input still gives the product cardinality bound, assuming the two injective projections and the integer interval bounds. It also verifies the local absolute error budget. The rank choices, flatness, geometric section proof, support identities, counting of faces and their circuit implications remain hand arguments. Lean 4.19.0 at trust zero reports `propext` and `Quot.sound` for `slot_unique` and additionally `Classical.choice` for `block_capacity` and `midpoint_budget`. Replay with the [same environment](host.md#adverse-test-and-coverage), replacing `Price.lean` by `Intervals.lean`.

Run `python3 -B intervals.py` here. The [exact checks](intervals.py) test 11,020 sampled pairs and 15,936 nonempty sections in four dimensions with integral, fractional and tiny signed offsets. They check interval endpoints and section capacities only. No independent verdict is claimed.
