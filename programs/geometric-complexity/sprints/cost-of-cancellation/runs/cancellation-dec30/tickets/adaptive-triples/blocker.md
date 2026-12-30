# A common addition that protects every direction after small losses

**Claim.** Fix $n\ge4$, a loss allowance $`0\le k\le n-4`$, an integer $a\ge1$ and a rational $`W\ge 1/s`$ with $`s=3p(1-p)^2`$, $`p=1/3072`$. There is one rational polytope $Z$ in the singles and pairs of $`C_n`$. Choose it **before** any of the following operations.

1. Take any chain of whole exposed faces and real affine maps sending $`C_n`$ exactly onto $`C_m`$, $`m\ge n-k`$. Use the same exposures and linear parts on $Z$ to obtain $Z'$. Translations can be put in the other term.
2. Add any nonempty terminal polytope $Y$. Allow any residual negative polytope $Q$ such that the signed correction $`h_{Z'}+h_Y-h_Q`$ has fewer than $`2^{a-1}`$ breakpoints on each affine price line. Zero correction is allowed. See the costs below.
3. Choose any distinct selector triples, one order tuple per triple and one point of $Q$ per word, shared across all rows.

The resulting singleton average cannot be $`\le 1/48`$ for **any two or more** rows. One row always works. Also $Q$ has width greater than $W$ in **every Euclidean unit direction** in the terminal binary chart, so it and the positive image have full dimension $`m(m+1)/2`$ when the exact pair holds.

The following sizes count inequalities for the **addition**, with the price of the remaining descriptions separate. The same $Z$ can be added to both terms of any exact pair. None of these controls provides a small lift of $`C_n+Z`$.

| Choice of the addition | Loss range | Lift size |
| --- | --- | --- |
| Deterministic | $`4^k\le c\log_2 n`$ for an absolute $c\gt0$ and sufficiently large $n$ | $`O(n^{18}(a+\log n))`$ |
| With nonuniform advice | all $k$ | $`O(2^{3k}n^3(a+\log n))`$ |
| All source triples | all $k$, hence every allowed terminal size | $`O(2^{3n}(a+\log n))`$ |

Polynomial $a$ and polynomial bit length of $W$ give polynomial encoding size in the first range and for $`k=O(\log n)`$ in the second range. The last bound is exponential even if $a$ is small. Cheap protection when much more than logarithmically many bits are lost is open here. In particular this does **not** rule out an adaptive choice keeping only $`\Omega(n/\log^3 n)`$ bits.

The [previous sampled construction](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/small-defect/triples.md) at `3fd99ebb189017c28d3c74b81a08be85f2eaead3` already gives the nonuniform integer-price obstruction to a common point. Its polygon and line argument are reused below. The changes are uniform protection for a growing loss range, quantitative real endpoints including **all** orthogonal pairs, and the sharp implication for the word-dependent singleton average. The proof is structural. It does not find a face or optimize over the correlation polytope.

## What the list of source triples must witness

Pull the chain back to the source. The surviving words $F$ are the equality set of an affine functional of their singles and pairs. Indeed pull each successive exposure back through the preceding maps and combine lexicographically, preserving earlier comparisons on this finite set. The resulting score is quadratic on bits. The composite affine map $A$ on the original dictionary sends the hull of the survivors onto $`C_m`$. Choose one representative in $F$ for each terminal word, possible by extremality. Other survivors can map to fractional points.

Use either two distinct normalized prefix centers $`t_A,t_{A'}`$ as in [restriction](restriction.md) or any two orthogonal unit prices. Write the two prices as $u,v$. They each have norm at most 13 and **every** combination $`\lambda_1 u+\lambda_2 v`$ with $`\|\lambda\|_2=1`$ has an entry of magnitude at least $1/(2n)$. For orthogonal prices use the number of coordinates. For distinct triples restrict to one single in each set difference. The two by two matrix has diagonal one and off-diagonal $1/P\le1/2$, so its least singular value is at least $1/2$.

Write $`r(x)=(u\cdot A(p(x)),v\cdot A(p(x)))`$ on $F$. Its entries are bounded by $`T=13n`$ since the image is in $`C_m`$. For every unit $`\lambda\in\mathbb R^2`$ and every scalar $z$, at least one quarter of the representatives satisfy

```math
|\lambda\cdot r(x)-z|\ge \eta,\qquad \eta=1/(16n^2).               \qquad (1)
```

Indeed if the terminal scalar price has a pair coefficient of magnitude at least $`1/(4n^2)`$, use the alternating difference on every square for those two bits. Otherwise it has a single of magnitude at least $1/(2n)$ whose change on flipping that bit is at least $1/(4n)$ in magnitude, even accounting for all incident pair terms. Apply the one-bit difference instead.

Let $`H=1+2n+4\binom n2`$. Our fixed list needs, for each choice of $F,A,u,v$, one triple $`x,y,z\in F`$ satisfying

```math
|\det(r(y)-r(x),r(z)-r(x))|\ge \gamma,\qquad \gamma=(\eta/H)^2 .    \qquad (2)
```

With the entire list of source triples take any representative $x$. Apply (1) in the first coordinate relative to $x$ to choose $y$, then perpendicularly to $`r(y)-r(x)`$ relative to $x$ to choose $z$. This even gives $`\eta^2`$.

## Deterministic list

Put $`\rho=2^{-k}`$ so $F$ has density at least $`\rho`$. Apart from at most $`\rho 2^n/8`$ words, $F$ is covered by Boolean subcubes contained in $F$ having codimension at most $`C_0/\rho^2`$ for an absolute $`C_0`$.

To prove this, change bits to independent signs. By [Kwan and Sauermann, Theorem 1.1, v1](https://arxiv.org/pdf/2312.13826v1#page=3), a real quadratic with an atom of mass at least $`\rho`$ can be made constant by fixing $`O(\rho^{-2})`$ coordinates. Take the contrapositive with an integer strictly larger than the squared ratio of their constant to $`\rho`$, or fix all coordinates if fewer exist. The attained constant could differ from the target value. The key fact is that no quadratic interaction can have **both** endpoints outside this fixed set, by uniqueness of multilinear expansion. Thus for **every** assignment on that set the remainder is affine. On slices with more than $`C_1/\rho^2`$ nonzero remaining coefficients, the same theorem applied to the affine function bounds the target atom by $`\rho/8`$ for sufficiently large $`C_1`$. A nonzero affine coefficient must be fixed to make the function constant. Discard those slices' surviving words. On every remaining slice fixing just the active affine coordinates partitions all its survivors into the asserted subcubes. In particular more than three quarters of the chosen representatives are covered.

Here is a fixed list of $`O(n^6)`$ words. Put $`l=\lceil\log_2 n\rceil`$. Start with a set hitting every subcube of codimension at most $l$. For completeness use [Alon, Goldreich, Håstad and Peralta, Construction 3 and Proposition 3](https://johanhastad.se/almostindep.pdf#page=10). In a field with $q$ elements, the least power of two exceeding $`n2^l`$, take all $`q^2`$ pairs $b,c$ and words of binary inner products of the coordinate vector of $b$ with those of $`1,c,\ldots,c^{n-1}`$. Any nonempty parity has bias at most $`(n-1)/q`$ by the polynomial root bound and averaging $b$. Expanding an indicator of any assignment on at most $l$ coordinates gives probability at least $`2^{-l}-(n-1)/q\gt0`$. The field has logarithmic binary degree, so even enumeration and trial division for an irreducible modulus take polynomial time in $n$, addressing the field representation issue in the [authors' addendum](https://www.csc.kth.se/~johanh/almostindepadd.pdf). Include all changes of at most two bits of these starting words. Finally list all ordered triples from this enlarged set.

For $`4^k\le c\log_2 n`$ with $c$ sufficiently small, every covering subcube contains a starting word. At any point in such a subcube a quadratic reading is its value at that starting word plus the sum of its one-bit differences and mixed two-bit differences on the changed coordinates. This is exact even for flips from one to zero, by using flip indicators as the variables. Thus each covered reading is an affine combination of listed **surviving** readings with coefficient sum one and absolute coefficient sum at most $H$. The same identity holds after subtracting a scalar.

By (1) at least one covered representative exceeds or attains its stated distance from any given line. Hence some surviving listed word has distance at least $`\eta/H`$ from that line. Starting at any such listed survivor, apply this first to a vertical line through it, then to the line through the resulting two readings. This gives (2). The selected readings themselves need not be integral.

## Nonuniform list for larger losses

The following replacement for an exact-integer table keeps the earlier order of list size. There are at most $`(1+2^n)^{D+1}`$ possible sets $F$ because a basis of the augmented vectors $`(1,p(x))`$ of the survivors determines membership among source words by span. On each such set the affine readings lie in a space of dimension at most $D+1$. Restrict to the ball of radius $T$ in its **evaluation sup norm**. A net of radius $`\epsilon=\eta^2/(1000T)`$ has size at most $`(1+2T/\epsilon)^{D+1}`$ by disjoint half-radius balls around a maximal separated family. This makes no assumption on the coefficients off the surviving set.

For every occupied pair of net cells choose one realized chain and endpoints. A uniform ordered source triple succeeds for that realization with determinant at least $`\eta^2`$ with probability at least $`\rho^3/16`$. All three land on representatives with probability at least $`\rho^3`$, then apply (1) twice as above. In the same cells each reading differs by at most $`2\epsilon`$ per coordinate, so the determinant changes by at most $`32 T\epsilon`$ by subtracting the two products of differences. Thus the very same triple works throughout those cells for (2). There are $`\exp(O(n^3))`$ choices to cover. The union bound on independent samples gives one fixed list of $`O(2^{3k} n^3)`$ ordered triples. Choosing it uses advice. Its validity for all maps has no efficient verification claim.

## From real readings to paid removal

Here are the scales for applying the [two-endpoint polygon calculation](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/small-defect/protection.md) from the same historical pin to **real** readings. Let $`L_0=4T/\gamma`$, take $B$ the least power of two at least $`2TL_0`$, and put

```math
M=2^a,\qquad G=8MB^3,\qquad N_*=2BG,\qquad
E=L_0 W,\qquad K=2(\lceil E\rceil+1) .
```

For every listed triple use $`U=p(y)-p(x), V=p(z)-p(x)`$. In every ordering and signing of its two directions install the polygon

```math
\mathrm{conv}\{K(2GiV-i^2U): i\in\mathbb Z,\ -N_*\le i\le N_*\} .   \qquad (3)
```

Take their Minkowski sum as $Z$. One may include a unit coordinate box on all singles and pairs to ensure variation on each original coordinate even without using the width conclusion. This costs $2D$ more inequalities and has the same effect as a further summand $Y$. All coefficients have polynomial bit length in $a,\log n$ and the encoding of $W$.

Every triple from (2) survived the entire chain. At each exposure all three source words still tie, so the pulled price annihilates both directions. The whole corresponding polygon survives in the exposed sum, by additivity of nonnegative support deficits. This remains true after each linear map. Use $U,V$ now for the terminal directions. If some $q_0\in Q$ has deficits at most $W$ at both $u,v$, its deficits at $`u'=L_0u,v'=L_0v`$ are at most $E$. Choose order and signs so the reading matrix is

```math
\begin{pmatrix} u'\cdot U & u'\cdot V\\[0pt] v'\cdot U & v'\cdot V\end{pmatrix}
=\begin{pmatrix} b & c\\[0pt] d & e\end{pmatrix},
\quad b\ge1,\quad |\Delta|=|be-cd|\ge1 .
```

Indeed before scaling the entries are at most $2T$ in magnitude. At least one first-row entry has magnitude at least $`\gamma/(4T)`$ by (2), and the determinant scales by $`L_0^2`$. The scaled entries have magnitudes at most $B$.

For $`w(t)=(1-t)u'+tv'`$ on $`0\le t\le 1/(4B)`$, the first reading $`b(t)`$ stays at least $1/2$. The second divided by the first stays in $[-2B,2B]$. Its endpoint difference in absolute value is $`|\Delta|/(4B b\,b(1/(4B)))\ge1/(4B^3)`$. Hence the interval contains $i/G$ for at least $M+1$ consecutive integers in $`[-N_*,N_*]`$. For each such index use the affine line of prices

```math
P_i=\mathrm{sign}(\Delta)\big((eG-di)u'+(bi-cG)v'\big).
```

The readings are $`|\Delta|(G,i)`$. The coefficients of $u',v'$ are nonnegative with sum at most $`2G|\Delta|`$ because these readings are also obtained by $`G|\Delta|w(t)/b(t)`$ at ratio $i/G$, and the matrix is invertible. Thus the nonnegative sublinear function $`f(P)=h_Q(P)-P\cdot q_0`$ satisfies $`f(P_i)\le2EG|\Delta|`$.

At those prices the polygon support is $`KG|\Delta|i^2`$ by completing the square in (3). The other summands in $`h_{Z'}+h_Y-P\cdot q_0`$ contribute a convex function along the line. Among the $M/2$ disjoint open intervals between alternate samples at least one contains no breakpoint of the correction. The correction is continuous and piecewise affine there, including up to the two endpoints by continuity. On these three consecutive samples the second difference of $f$ is at least $`2KG|\Delta|\gt4EG|\Delta|`$, impossible by the endpoint bounds and nonnegativity at the center. This uses exact real line prices. It gives no finite integer box result for the real maps.

We have excluded a common point on distinct normalized centers at tolerance $`W\ge1/s`$, so [the paired count (2)](controls.md) applies. If some unit price has width at most $W$, its deficit at **every** point is at most $W$. Choose an exact optimizer at a perpendicular unit price to contradict the same argument. This proves the full-dimensional assertion even after the specified paid corrections.

## Budgets and scope

* Each polygon costs at most $`2\log_2(2N_*)+2`$ inequalities by the [dyadic fold](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/deep-summand/depth.md) at the same pin, a case of [Bogomolov, Fiorini, Maksimenko and Pashkovich, Lemma 1](https://arxiv.org/pdf/1401.8138v2#page=3). Briefly, start with $`0\le x=y\le1`$. In each step use $`0\le u\le1-x`$ and replace the pair by $`(x/2+u,y/4+u)`$. On a normalized grid vertex $`(t,t^2)`$ the two endpoints give the squared graph at $`t/2,1-t/2`$. The endpoint maps are affine and intermediate outputs interpolate, proving exactness on the next dyadic grid by convexity. Scale and shift the index after $`\log_2(2N_*)`$ steps and use the affine output for (3). There are at most eight polygons per source triple. Per polygon $`O(D+a+\log n)`$ nonzeros suffice with indexed affine outputs.
* In particular allow actual removal $`Z'+Y=Q+S`$. A real lift of $S$ with $r\le a-1$ inequalities suffices for the line budget, regardless of reuse or unbounded fibers. Every maximizing vertex of $S$ can be exposed and pulls back to a distinct nonempty face of the lift. There are at most $`2^r`$ faces by tight inequality sets. The support is a maximum of that many affine functions on any line. Thus it has at most $`2^r-1`$ breakpoints. A lift of the entire removed sum is enough. If lifts are supplied separately, take their product and count their total inequalities. Projections to several factors of a single polyhedron need not give their Minkowski sum.
* For a signed circuit for the **total** correction, group physical maxima by height $i$, let $`B_i`$ sum $`\binom f2`$ over its gates of arity $f$. Each linear interval from the previous heights is split by at most $`B_i`$ further pairwise crossings. Coincident slots introduce no new knots. Thus $`\prod_i(1+B_i)-1\lt 2^{a-1}`$ suffices. Each physical maximum is charged once, including all uses across outputs computing that correction. In particular total comparison cost at most $a-1$ works. Polynomial cost with depth $`o(n/\log n)`$ works for $a=n$. A correction paid before the chain can be passed through each exposure by the same all-tie derivative as in [controls](controls.md), or by adding optimum equations on a lift of a removed summand. The price projections are linear substitutions in the derivatives.
* Choosing $a$ larger than a prescribed polynomial removal budget is allowed and increases the printed cost. This does not protect against removal at the cost of the entire displayed addition. For example with $Y$ a point one can delete all of $Z'$ and leave a point, paying for a lift of $Z'$ and separately for the remaining positive body. Arbitrary redesign with no bound on the correction can do the same. In fact the many exposed pieces already charge the added term itself. No conclusion about the difference alone follows.
