# Independent adaptive procedures for the alternatives

**Candidate.** Give each graph in the outer maximum its own adaptive procedure. On the growing squares with polynomial vertex and list budgets, some procedure needs **linearly many observations in the number of active rows** on the chain and menu slices when the added projected width is polynomial. This uses Borel decision data, exact real answers and sufficiently small uniform absolute error. With arbitrarily large width there is still a growing lower bound, by stopping just before a question can concentrate a nearly singular observation.

These are bounds on the **maximum** number of independent observations on one path in one procedure. On the menus they measure fewer dimensions than the [joint argument](center.md), which also avoids measurability altogether. There is no multiplication by a count of answer histories in either proof.

## Inputs and statement

Use the same graph rules as in [the joint proof](center.md#observations-and-graphs), now with $L$ separate deterministic procedures producing one graph each. Decisions, directions, stopping, finite graph encodings, vertex slopes and edge bonuses are Borel functions of earlier answers. The maximum over the $L$ matching values approximates the target. Rank at most $h$ means the span of **all** questions on a path of any one procedure, after the restrictions below, has dimension at most $h$. Vertices per graph are bounded by $V$. The functions need no modulus of continuity. All errors are worst case, including ties.

Use $g$ active blocks of $`k\ge3`$ rows, $d=gk$ scalar variables $x$. Other blocks may be fixed. Work on $`[-4,4]^d`$ in these coordinates, or just the neighborhoods used below. For each block choose one of $M$ binary masks $`m_i`$ and a corresponding pin vector $`b_i`$.

* **Chains.** Here $k$ is the original odd block length. Use the [odd masks and pins](https://github.com/amcnamara/research-complexity/blob/bfeaf4c5b885cbd1e8a84aa80198a72831d23787/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/shared-ports/slices.md#which-tied-directions-can-be-requested). Each mask has an even number of zeros. Pin the ones at zero and the zeros equally at $2,-2$. Take $`M=2^{k-1}`$ and let $x$ be the original prices.
* **Menus.** On each row of the [menu test](https://github.com/amcnamara/research-complexity/blob/b809fff95df6a8096663837e8de0dbd3526853a3/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/signed-control/menus.md#the-larger-test), use price $`2-x_j/k`$ on the first alternative and $-1$ on all others. Multiply the full output and the error by $k$. Before this multiplication, subtracting the first branch from the second gives $`\sum_j(x_j)_+/k-1`$ in each block. Use masks of size $`s=\lfloor k/2\rfloor`$, with $`M=\binom ks`$. Pin the ones at $k/s$ and zeros at $-2$.

In both cases $`M\ge2^k/(k+1)`$. For $`\|v\|_\infty\lt1/2`$, the target at $x=b+v$ has the form

```math
T(b+v)=\mathrm{affine}(v)+\sum_{i=1}^g (\langle m_i,v\rangle)_+ + q(b+v). \qquad (1)
```

Masks are extended by zeros to all $d$ coordinates. The same price family and fixed data realize every such neighborhood. The term $q$ is convex, including any common support. After subtracting an affine function assume that $T$ is $H$-Lipschitz in one-norm, $`H\ge1`$. One plus the total added coordinate width on the original probes suffices since the menu input and output scalings cancel.

Define the following scales, with natural logarithm unless a base appears.

```math
\begin{aligned}\space
R&=16g(g+1),& J&=8dgR,& E&=(2V+1)^2,\\[0pt]
\rho&=1/4,& A&=(2^{18}R d^4 H)^{-1},&\space
\epsilon&=A/(2^{12}R d^2 H J).\space
\end{aligned}\qquad (2)
```

Require uniform error at most $`\epsilon/8`$ in the units of (1). Take $`t=g-\lceil\log_2(4L)\rceil\ge1`$, $`0\le h\le d`$ and $`C_d(h)=(64d/h)^h`$, with $`C_d(0)=1`$. Then

```math
M^t\le 2L\binom gt E^t 2^{h+t}\space
\left(\sum_{j=0}^t\binom{2kt}{j}\right)\space
(k/\epsilon)^g C_d(h).\space
\qquad (3)
```

There is a second necessary bound independent of $H$ on the right,

```math
M\le 2L(h+1)g E\,2^{h+1}(1+2k)\space
\big[2k(R+1)d\big]^g C_d(h). \qquad (4)
```

For (4) one may use just $`g=1+\lceil\log_2(4L)\rceil`$ active blocks, freezing all other prices. Use the scale for the active dimension in each test.

## Adaptive slicing

For each separate procedure, remove dependent questions by supplying their answers as linear combinations of previous answers. Orthogonalize and normalize the residual of each independent question. Pad after stopping to $h$ orthonormal questions by the first available residual coordinate vectors. These transformations are Borel by finite-dimensional arithmetic and countable case splits for finite stopping times. Recover the original answers sequentially, ignoring padding in the graph data. A procedure given only on the test domain can equivalently be specified by total Borel decision rules with a rank cutoff. In using unbounded finite stopping on a restricted domain, the set where a simulated search never reaches another independent question or stop is Borel as well, and one can return a default there.

For every $`s\le h`$ a normalized answer prefix $`y\in\mathbb R^s`$ specifies a matrix $`T_y`$ of orthonormal rows, with row $j$ determined by the first $j-1$ answers. Its fiber is precisely $`T_y x=y`$. For every Borel input set the volume equals the integral over $dy$ of its Euclidean section volumes in those fibers. To prove this, start with ordinary orthogonal coordinates and split off the first question. On each remaining affine space rotate the unused coordinates to split off the next question. These rotations can be chosen Borel by Gram–Schmidt on the coordinate axes. Each preserves section volume with the preceding answers fixed. Iterating Fubini proves the assertion, including for a subset specified by conditions on the prefix. This uses no differentiability of the measurement map. Compare the orthogonalization in [Price and Woodruff, Section 4 before Lemma 4.4](https://arxiv.org/pdf/1205.3518#page=10), for a different recovery problem.

## Thin neighborhoods and reflections on one fiber

Choose masks independently and uniformly. Conditional on them use uniform ordinary volume on $x=b+v$ for

```math
W=\{v:\|v\|_\infty\le\rho,\quad\space
\epsilon\le|\langle m_i,v\rangle|\le2\epsilon\ \text{for all }i\}.
```

Choose a pivot on each mask with unit vector $`e_i`$. Write $`W_u`$ for the enlargement of the box radius by $u$ keeping the same normal restrictions. The following bounds hold uniformly.

```math
|W|\ge (2\rho)^d(\epsilon/k)^g,\qquad\space
|W_u|\le (1+4du/\rho)|W|\quad(0\le u\le A). \qquad (5)
```

For the first bound the sum over one mask of independent uniform coordinates has a symmetric density decreasing away from zero. Convolution with each centered uniform preserves this property by the sliding interval integral. On support in $`[-k\rho,k\rho]`$ the central interval of radius $`\epsilon/2`$ has mass at least $`\epsilon/(2k\rho)`$. Impose this independently on all blocks, shrink the whole box by factor $`1-2\epsilon/\rho`$ and add $`3\epsilon/2`$ at every pivot. The resulting points lie in $W$, and the shrink costs at most a factor two in volume. For the second bound set $`\alpha=1-2u/\rho`$ and map

```math
v\longmapsto \alpha v+(1-\alpha)\sum_i e_i\langle m_i,v\rangle .
```

This preserves all mask sums and takes $`W_u`$ into $W$ since $`\rho+u-2\epsilon\ge\rho/2`$. Its determinant is $`\alpha^{d-g}`$ by splitting off the pivots. Bernoulli's inequality gives (5), using $`2dA/\rho\le1/2`$.

Let $B$ have the $n=d-g$ columns $`e_j-m_{ij}e_i`$ on the nonpivot coordinates $j$ of each block $i$, using $`e_j`$ here for a nonpivot axis. These columns annihilate every mask under pairing. Call $x$ good if

```math
\sum_{j=1}^n\Delta_{AB_j} T(x)\le A/(32Rd^2).\space
\qquad (6)
```

Here $`\Delta_w T(x)=T(x+w)+T(x-w)-2T(x)`$. The probability of failure is at most $1/128$. Indeed translation by $`AB_j`$ preserves normal coordinates and lies inside the enlarged box. By (5) the symmetric difference of the translated and original sets has relative volume at most $`8dA/\rho`$. The integral of the second difference is a difference of first-difference integrals over these sets with integrand bounded by $2HA$. Thus the average sum is at most $`64H d^2 A^2`$. Convexity, (2) and Markov give the claim.

Fix one final fiber, with measurement row space $U$ and the graph it selects. Let $`\mathcal B`$ comprise the at most $E$ sums of at most two signed vertex slopes, including zero. Block $i$ is hit if for some $`b'\in\mathcal B`$ and $`u\in U`$,

```math
|\langle e_i,b'+u\rangle|\gt R\|B^\top(b'+u)\|_1. \qquad (7)
```

This is Borel in the transcript, since rational linear combinations of a Borel basis suffice in a strict test. On a miss there is a vector $`z_i=e_i-Bw_i`$ in $`U^\perp`$ with $`\|w_i\|_\infty\le R`$. Indeed the miss for $b'=0$ is exactly the support inequality placing $`T_y e_i`$ in $`T_y B[-R,R]^n`$. Let $`\Pi`$ project orthogonally onto $`(B^\top U)^\perp`$ in the tangent coordinates, and $`p_j=B\Pi e_j/n`$ with the unit axes there. For every miss and every $`b'\in\mathcal B`$,

```math
|\langle b',z_i\rangle|\space
\le2R\|\Pi B^\top b'\|_1\space
=2Rn\sum_{j=1}^n|\langle b',p_j\rangle| .\space
\qquad (8)
```

Add $u$ making $`B^\top(b'+u)=\Pi B^\top b'`$ and use the miss inequality and the bound on $`w_i`$. This is the [published fixed-fiber calculation](https://github.com/amcnamara/research-complexity/blob/0cb3e73388d73ca16ca99a3b78548e4b4f991af6/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/shared-ports/fibers.md#which-blocks-can-be-read-on-a-fiber).

Write $`\xi_i=\langle m_i,x-b\rangle`$. For any subset $S$ of missed blocks reflect within this fiber by

```math
x\longmapsto x-2\sum_{i\in S}\xi_i z_i . \qquad (9)
```

The maps flip precisely the indicated normal coordinates. They commute, square to the identity and preserve section volume, since their linear parts on the fiber are involutions. All images of the tested set lie in $`b+W_A`$ since $`\|z_i\|_1\le1+2dR`$ and $`2J\epsilon\le A`$.

On a fixed fiber, call the graph successful at $x$ if its maximum is at least $`T(x)-\epsilon/8`$. Its upper bound everywhere is automatic from the outer maximum. At most one good input of $b+W$ on any reflection orbit can be successful. To verify this let $`c=x-\sum_{\rm misses}\xi_i z_i`$ be the common center. Each orbit point is within $`J\epsilon`$ in one-norm. The center, doubled steps, midpoints and neighbors $`c\pm A p_j`$ all remain in (1) since $`\|p_j\|_1\le2`$ and $`\rho+4J\epsilon+2A\lt1/2`$.

If two good successful inputs differ on a nonempty set of miss signs, the pair of matching slopes differs by a vector $v$ with $`|\langle v,z_i\rangle|\ge1/2`$ on some differing miss. Indeed the true sum minus twice the midpoint is at least the sum of $`|\xi_i|`$ over the differing signs by (1). Evaluating both affine winners at the midpoint loses at most $`4\epsilon/8`$, at most half that sum. Decompose $v$ into alternating endpoint sums $`b'_l`$ as in [the joint proof](center.md#winning-sign-patterns-must-separate). By (8),

```math
\sum_{j,l} |\langle b'_l,p_j\rangle|\ge 1/(4Rn).
```

But each winner has score at $c$ at least $`T(c)-4HJ\epsilon-3\epsilon/8`$ by extrapolation to its doubled step. Exchange alternating components to align the slopes with $`p_j`$ separately for each $j$. Both neighbors have identical answers. Their total score bound gives

```math
A\sum_l |\langle b'_l,p_j\rangle|\space
\le \Delta_{A p_j}T(c)+8HJ\epsilon+\epsilon\space
\le A/(32Rd^2)+13HJ\epsilon.
```

The second inequality uses (6) at the first input and the cost $`4HJ\epsilon`$ of moving a second difference. Each $`p_j`$ is a combination of the $`B_j`$ with sum of absolute coefficients at most one. The second difference is convex and even in its step and zero at zero. Summing this upper bound contradicts the lower bound by (2).

With $`q_*`$ hits on this fiber, the $`2^{g-q_*}`$ reflected images of the good successful subset are therefore disjoint. Within one input, distinct subsets flip different nonzero signs. On fibers with $`q_*\lt t`$, its section volume is at most $`2^{t-1-g}`$ times the enlarged section volume. The reflections need only be chosen on each fixed fiber separately. Both sets whose volumes are compared are Borel without choosing the corrections measurably. Integrate by adaptive slicing and use (5). Each procedure succeeds on good inputs with fewer than $t$ hits with probability at most $`2^{t-g}`$. Since some graph succeeds at every point and $`L2^{t-g}\le1/4`$, with probability at least $1/2$ some procedure has at least $t$ hits.

## How much volume can those hits cover?

For **fixed** answers, the fraction of mask tuples allowing at least $t$ hits is at most

```math
P_t=\binom gt E^t 2^{h+t}\space
\left(\sum_{j=0}^t\binom{2kt}{j}\right) M^{-t}. \qquad (10)
```

Here the masks are counted uniformly before conditioning on any answers. For completeness choose $t$ hit blocks and one endpoint sum per block. On the selected coordinates the witnesses in (7) lie in one fixed space of dimension at most $h+t$, spanned by the endpoint sums and the projected measurement space. Normalize each witness to pivot one on its own block. Its total one-norm error from the concatenation of its pivot multiples of the masks is at most $1/R$. Combine the witnesses with coefficients in $`\{1,\ldots,t+1\}`$ so that every resulting pivot has magnitude at least $1/2$. For a pivot at most one value of its own coefficient fails after fixing all others. A union bound works. Total error is at most $t(t+1)/R$.

Use maximum determinant coordinate rows in a basis of this fixed space. Every coordinate is a linear combination of those with coefficients of magnitude at most one, by the row replacement determinant formula. Record the ideal mask bits there. Reconstructing from ideal entries, each zero or a symbolic block pivot, incurs coordinate error from the ideal vector at most $`2t(t+1)/R\le1/8`$. Therefore thresholding absolute values at $1/4$ recovers the masks strictly. The $2kt$ affine threshold hyperplanes in $t$ variables have at most the region sum in (10), by adding one hyperplane at a time and counting new regions on it. The chosen blocks, endpoint list and recorded bits give the other factors. See the [one-norm version of the fixed measurement count](https://github.com/amcnamara/research-complexity/blob/4bc32cf8c0b5d810124551e1cc5fb8d918aaeed6/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/shared-ports/menus-error.md#recovering-symbols-and-transferring-the-two-counts).

One must allow the distribution of answers to depend on the masks. For any fixed prefix of $s$ answers the section of $b+W$ has volume at most

```math
(2\rho)^{d-s}\sqrt{\binom ds}.
```

By Cauchy–Binet some $s$-column minor of the orthonormal question matrix has magnitude at least $`1/\sqrt{\binom ds}`$. Solve for those variables and use all others as coordinates. The Jacobian for section volume is the reciprocal magnitude of that minor, since adjoining the other coordinate rows gives that determinant and the first $s$ rows are orthonormal. For $s=0$ use the whole box. Answers lie in the Euclidean ball of radius $`4\sqrt d`$, by orthonormality along each path. Its $s$-volume is at most $`(4\sqrt{2\pi e d/s})^s`$ for $`s\gt0`$, by integrating a centered Gaussian of variance $16d/s$ in each coordinate. Thus answer volume times $`\sqrt{\binom ds}(2\rho)^{-s}`$ is at most $`C_d(s)`$, using $`\binom ds\le(ed/s)^s`$.

Integrate the section bound at $s=h$, summing only over admissible masks at each answer and using the lower volume in (5) to normalize each mask separately. By (10) the probability of $t$ hits for one procedure is at most $`P_t (k/\epsilon)^g C_d(h)`$. The preceding lower probability for the union proves (3). No argument assigns masks uniformly **conditional** on the answers.

## Stopping before the first nearly singular question

Call a hit pure if (7) holds with $b'=0$. For an input with any final hit, if there is a first pure hit stop **one answer before it**, using the already determined next direction to test for the hit. If there is no pure hit, stop at the full answers and test for an ordinary hit. This covers all possibilities by a union over $`s=0,\ldots,h`$. At a fixed prefix the next direction is fixed. The fraction of masks passing the next test is at most $`P_1`$ by (10) using the enlarged span of dimension at most $h$, or the final graph at $s=h$. The prefix itself has no pure hit.

For any such mask, write $`T_y`$ for the prefix matrix. Every $u$ in its row space satisfies $`|\langle e_i,u\rangle|\le R\|B^\top u\|_1`$ for all pivots. Consequently each coordinate has magnitude at most $`(R+1)\|B^\top u\|_1`$ and

```math
\|u\|_2\le (R+1)d\|B^\top u\|_2 .
```

Hence all $s$ singular values of $`T_y B`$ are at least $1/((R+1)d)$ and $`s\le d-g`$. At most $g$ of them are below one. In fact $`BB^\top`$ is at least the identity on the span of the $d-g$ columns in the sense of quadratic forms, since $`B^\top B`$ is identity plus a positive semidefinite matrix. The row space intersects that span in dimension at least $s-g$. This proves the claim by the dimension formula applied to the small singular subspace.

Now write $`v=Bw+\sum_i e_i\xi_i`$, a change with determinant of magnitude one. Each coordinate of $w$ is an original nonpivot coordinate. By Cauchy–Binet, $`T_y B`$ has some $s$-column minor of magnitude at least $`[(R+1)d]^{-g}/\sqrt{\binom{d-g}s}`$. Solve for those $s$ entries of $w$, leaving all normal variables as free coordinates. As above, using the combined map to orthonormal answers, remaining tangent coordinates and all normal variables gives the section volume bound

```math
(2\rho)^{d-g-s}(2\epsilon)^g\space
[(R+1)d]^g\sqrt{\binom{d-g}s}.
```

The normal thickness now cancels the entire $`\epsilon^g`$ in (5). Integrating and counting as before gives probability at most

```math
P_1\,[2k(R+1)d]^g\, C_d(s)
```

for this stop and this procedure, using $`2\rho=1/2`$. The function $`C_d(s)`$ increases through $d$. Sum over the $h+1$ possibilities and all $L$ procedures. The event of at least one final hit has probability at least $1/2$. This proves (4).

## Consequences and limits

* For $g=k$ growing (odd for chains), polynomial $L,V$ and $`\log H=o(k)`$, (3) forces $`h=\Omega(d)`$. Indeed $`t=g-O(\log k)`$ and the logarithm of the left side is at least $`(\log 2-o(1))d`$. On the right, apart from $`h\log 2+h\log(64d/h)`$, all terms are $o(d)$ by (2) and the region bound $`(2ek)^t`$. The retained terms are $o(d)$ for $h=o(d)$. The constants can be chosen uniformly for fixed polynomial budgets and polynomial width. The same argument rules out $h=o(d)$ for $`\log L\le c g`$ with a sufficiently small constant $c$.
* With arbitrary finite projected width, freeze down to $`g=1+\lceil\log_2(4L)\rceil`$ blocks on the same squares with polynomial budgets. Then (4) gives $`h=\Omega(k/\log(2+g))`$. Indeed the logarithm of all factors except $`2^h C_d(h)`$ is $`O((\log k)^2)`$ for $`h\le gk`$. If $`h\le c k/\log(2+g)`$, monotonicity bounds the remaining logarithm by $`O(c(1+|\log c|)k)`$ uniformly in $g$. This contradicts $`\log M\ge k\log 2-\log(k+1)`$ for small enough $c$. Exact equality always satisfies the tolerance, while the required finite error still depends on $H$.
* The menu result here uses only one alternative per row. It leaves open the independent depth in the full menu dimension. The volume proof uses the real neighborhoods even when the procedures have rational coefficients. Its conclusion on independent trees has no automatic finite-grid version. The separate [one-grid statement](center.md#finite-precision-on-the-center-transcript) concerns joint rank. Without measurability, the sum of separate depths is still bounded below by the center argument, with no use of volume on the answer sets.

All estimates are author derivations. The stopping test accounts for arbitrary projection bias before the next row, including directions that are nearly dependent on the tangent coordinates. The proof does not bound the precision of internal real computation or the number of bits needed for a general Borel decision rule.
