# One factor per dimension pays every contact

ESCAPE · [cover](../../../../../../OBLIGATIONS.md) · author candidate for the [direct table](../../../../TRANSFER.md#1-the-actual-table). Starting main `4529bbda0f9b89ce95cd552baaf13095d3828b3b`. Structural size only. No comparison preprint premise.

**Result.** Put $`r=\lfloor n/12\rfloor\ge3`$, $`k=3r`$, $`d=\binom k2`$. Let $`e(Q)`$ be the fewest nonnegative rank-one terms whose sum equals the word loss $M$ on all contacts, with arbitrary finite nonnegative entries elsewhere. Keep one row vector per law and one column vector per word and vertex pair. For the fractional support and weighted numerical costs of [Section 5](../../../../TRANSFER.md#5-contact-reduction-after-arbitrary-dilation),

```math
 d\le f(Q)\le\eta(Q)\le e(Q)
 \quad\text{for every }Q,\qquad
 f(Q_*)=\eta(Q_*)=e(Q_*)=d,\quad
 a=\mathrm{xc}(Q_*)=n^{O(1)}.                                \qquad (1)
```

The same $`Q_*`$ works on the entire simplex, with all ties and arbitrarily small masses. Its $d$ row functions are continuous and work even for all affine nonnegative losses on the pair hull at once. Including losing columns gives an **integral** positive rectangle cover of size at most $`a+d`$ for $S$. Thus every tuple in [Section 6](../../../../TRANSFER.md#6-coordinated-recovery) for this body satisfies

```math
 t\ge m\log(3/2)/\log(a+d).
```

In particular the proposed $`t=o(m/\log n)`$ universal extraction fails. Section 5 below includes the actual losing values up to arbitrary relative error and also exactly at small **total weight**. The number of terms in the exact payment of losing values remains open.

## 1. A triangular contact family for every body

Let $w$ be the vector of pair frequencies on the $k$ labels. Its hull $X$ is the convex hull of the zero-one pair indicators of masks of size $r$. Its coordinate sum is $`\binom r2`$. The singleton frequencies are incident sums divided by $`r-1`$. Hence each word loss is a linear function $`g_x(w)`$ using the [direct formula](../../../../../objective-mixtures/MODEL.md). In mode $01$ it is the mean of $`(j-1)(j-2)/2`$ at hit count $j$. In mode $00$ a two-label word reads its pair frequency.

Order $d$ masks with a corresponding word for each, giving loss one there and zero on **every earlier mask**. Start with a core $A$ of size $r$ and order the outside labels $B$.

1. Use $A$ and the empty mode $01$ word.
2. For each $`j\in B`$ in order, use all $`A-i+j`$ for $`i\in A`$. Take the mode $01$ word on $i$ and all outside labels preceding $j$. It misses the indicated mask. It meets $A$ and each earlier mask in one or two places, even within the group for $j$.
3. Fix one outside pair $P$. Use $`(A\setminus I)\cup P`$ for each pair $`I\subset A`$ with mode $01$ word on $I$. Two distinct holes of size two each leave at least one of the other's labels. All earlier masks before this group lose at most one core label.
4. For each other outside pair use the same construction with fixed holes and take the mode $00$ word on the new outside pair.

The count is $`1+r|B|+\binom r2+\binom{|B|}2-1=d`$. In particular $X$ has dimension $`d-1`$ by triangular independence.

Given any nonempty polytope $Q$, choose a vertex maximizing the list of readings in this order lexicographically. It wins at every normalized prefix law with successive weights $`1,\delta,\delta^2,\ldots`$ for one sufficiently small $`\delta\gt0`$. Indeed the first differing coefficient decides each comparison and there are finitely many vertices and prefixes. On these rows with the indicated words paired to that same vertex, the diagonal entries are positive contacts and all entries above the diagonal are zero contacts. Every allowed rectangle contains at most one mark, giving the fractional lower bound. A dominated numerical atom yields an allowed rectangle on its positive entries, and exact terms are dominated on contacts.

This also applies if the tests are defined only on vertices of closed optimizer cells in the mixture simplex. Each prefix decomposes there in the chosen vertex's cell. Choose a constituent with positive diagonal loss. All the necessary zeros persist by nonnegativity and affinity.

## 2. A common row map from flags

Take the barycentric subdivision of $X$. For each nonempty face use the mean of its vertices, colored by the face dimension from $0$ to $`d-1`$. Every maximal simplex has one vertex of each color. Indeed coning the subdivided boundary of each face to its relative interior mean gives the subdivision inductively, compatibly on common faces. Its simplices correspond to chains of faces.

At $`w\in X`$ write $`\alpha_i(w)`$ for the barycentric coefficient of color $i$ in **any** containing maximal simplex. This defines the same list on overlaps because only the common face has nonzero coefficients. These are continuous piecewise affine functions, nonnegative and summing to one. Suppose the closed region $`K_q\subseteq X`$ where a vertex $q$ wins is contained in one such simplex. Fix its vertices $`z_{qi}`$ in color order. At empty regions choose any maximal simplex. Then the shared payment

```math
 H(w,x,q)=\sum_{i=0}^{d-1}\alpha_i(w) g_x(z_{qi})
                                                               \qquad (2)
```

is nonnegative on the whole table and equals $`g_x(w)`$ at every contact. This uses the **same** coefficients even when arbitrarily many different vertices tie at $w$. Convex interpolation in $q$ extends the payment to all points of the body if desired. The model counts terms and lift inequalities. The lists defining arbitrary row and column functions need not be short.

The simplex condition follows if every homogeneous integer form $`b^\top w`$ with

```math
 \|b\|_1\le H_0=d!\,2^{k(d-1)}
```

has a weakly constant sign on each region. Each simplex is described in the constant-sum plane by $d$ such halfspaces. Indeed replace each mean by the sum of its vertices before taking signed cofactors against the other $`d-1`$ columns. The sums have entries at most $`2^k`$, the means are linearly independent by affine independence and the fixed nonzero sum, and determinant expansion gives the bound. Take a simplex through a relative interior point of the region. A defining form strictly positive there stays nonnegative by weak sign consistency. A defining form zero there must vanish throughout by the same consistency and relative interior. This covers lower-dimensional regions too.

## 3. A polynomial lift refining all the required signs

Here is a direct proof of the comparison property. It also works for an arbitrary integer bound $`H_0\ge1`$ with cost polynomial in $d$ and $`\log(2H_0)`$. We use the classical rational simultaneous approximation theorem [Lenstra, Lenstra and Lovász, 1982, Proposition 1.39, p. 525](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1982f/art.pdf#page=11) (established). For rational $`y\in[-1,1]^d`$ and rational $`0\lt\epsilon\lt1`$ it gives in polynomial bit time integers $`q,v`$, with $v$ a vector, satisfying

```math
 1\le q\le 2^{d(d+1)/4}\epsilon^{-d},\qquad
 \|qy-v\|_\infty\le\epsilon .
```

Use $`\epsilon=1/(8H_0)`$, round the denominator bound up to a power of two $U$, and choose a power of two $`N\ge U/\epsilon`$ within a factor two. All bit lengths are polynomial. We build a fixed finite list of homogeneous graphs of linear operations and binary maxima, including minima by negation.

**A successful graph at one point.** Start at $`R=w`$. In a round set $`s=\|R\|_\infty`$. At $`s\gt0`$ round $`R/s`$ to within $`1/N`$ in each coordinate, obtaining a dyadic vector $y$ in the box. Use the theorem on $y$ and replace the residual by

```math
 R'=qR-sv,\qquad \|R'\|_\infty\le 2\epsilon s .                    \qquad (3)
```

A coordinate attaining $`\pm s`$ is eliminated by integrality, and zero coordinates stay zero. Thus at most $d$ rounds are needed. At zero scale the graph stays zero. Include the comparison $`[\|R'\|_\infty-2\epsilon s]_+`$ at each round.

**Continuous rounding.** Use $`K=4d^2`$, $`\rho=1/(2K)`$ and one offset $`\theta=j/K`$, $`0\le j\lt K`$, per round. For each coordinate start with $`u=N(R_i+s)+\theta s`$. In descending binary places starting at $`2N`$ and ending at one, form

```math
 e=\min(s,\max(0,s+(u-2^\ell s)/\rho)),\qquad u\gets u-2^\ell e .
```

When all digits are endpoints $`0,s`$ at positive scale, they represent $`\lfloor N(R_i/s+1)+\theta\rfloor`$. Divide that integer by $N$ and subtract one in the finite bit computation. The first nonendpoint digit requires the initial $`u/s`$ to have fractional part in $`(1-\rho,1)`$. At most one offset fails for each coordinate, including at exact integer boundaries.

A fixed polynomial-time bit computation on these bounded-length rationals has polynomial-size Boolean circuits by unrolling its time and tape cells. Use endpoints $`0,s`$ for bits, minima and maxima for conjunction and disjunction and subtraction from $s$ for negation. Compute $`sv`$ by signed place values. For a bit $e$ of $q$, the expression $`\min(e,[R_i]_+)-\min(e,[-R_i]_+)`$ selects $`R_i`$ or zero. Summing with place values implements (3). These formulas define the graph even on failed rounds, where no approximation guarantee is used.

**One list for all points.** Choose independent uniform offsets across rounds. Conditional on past success the next residual is fixed, so failure probability per input is at most $`d^2/K=1/4`$. Polynomially many complete offset sequences suffice simultaneously. To see this without any discretization of the input, consider all possible sequences, numbering $`K^d`$. For each graph fix all binary maximum choices in all possible ways. Each choice makes every signal linear. Collect all branch comparisons and endpoint equalities on those linear descriptions, including zero scales. The total number $L$ of forms is at most exponential in a polynomial in $d$ and $`\log(2H_0)`$. There are at most $`(2+L)^{O(d)}`$ sign patterns including ties. Choose at most $d$ independent zero forms defining the flat, then count regions on it by inserting one hyperplane at a time, counting new regions on the inserted hyperplane. Each pattern determines success of each graph, since one may consistently break exact ties. The probability that any realized pattern has no successful graph in $p$ independent trials is at most $`(2+L)^{O(d)}4^{-p}`$. Take $p$ polynomial making this less than one and fix such a list. This choice is nonuniform. Only the selected graphs enter the lift.

**Physical charge.** Use the [comparison lift](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-check-local/review.md#keeping-every-comparison-on-the-region) on the selected list. Express signals as differences of convex homogeneous functions, splitting signs at linear gates and using

```math
 \max(A-B,E-F)=\max(A+F,E+B)-(B+F).
```

After substitution, each new convex maximum has two lower bounds linear in $w$ and nondecreasing in previous maximum variables. The sum of these variables is minimized at exact evaluation by induction. For constraints $`Ay\ge Bw`$ on the free maximum variables $y$, duality makes this minimum the support of $`\{B^\top z:A^\top z=\mathbf1,\ z\ge0\}`$. It is a nonempty polytope since the support is finite in every direction. Use its negative in the label-pair slots and zero elsewhere, since prices there are $`-w`$. This is $`Q_*`$. Two inequalities per maximum suffice with all reuse. On each winning region the support is affine, so all convexity gaps of the summands vanish. Every retained signal is affine there.

**Why weak signs hold.** At a relative interior point of any nonempty region take a successful graph. Each digit or its difference from the scale has fixed weak sign and is affine. Whichever endpoint equality holds there persists throughout. Through the last positive round the same integers therefore give (3) everywhere on the region, including at vanished scales. The retained violation comparisons vanish throughout by the same argument and the terminal norm is identically zero. For any test $b$ use the first round with $`b^\top v\ne0`$. Earlier residual pairings were just positive multiples of $`b^\top w`$. Now

```math
 q b^\top R=s b^\top v+b^\top R',\qquad
 |b^\top R'|\le 2H_0\epsilon s=s/4 .
```

The first nonzero integer sets the weak sign, even where the scale collapses. With no such round termination forces zero. This completes the construction for (2).

## 4. Consequence for all support tests

The $d$ rectangles of (2) avoid all zero contacts. Outside contacts $T$ is positive. Choose a fixed preimage for each vertex in a lift with $a$ inequalities. Optimal dual multipliers against these slacks factor $T$ with width at most $a$ by LP duality, allowing free equations and unbounded fibers. These rectangles cover the rest of the positive entries. Pull back through each pair of separate maps and intersect over $t$ tests. The $`3^m`$ disjoint pairs must be covered by at most $`(a+d)^t`$ rectangles avoiding single hits. Each covers at most $`2^m`$ such pairs by [Kaibel and Weltge, corrected v6, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) (established). No restriction on multiple hits or optimizer changes was used.

## 5. Losing values and the price of equality

Both $H$ and $M$ are affine on each closed cell, since (2) uses one common row map affine on that cell **even for other columns**. Use all vertices of these cells in $X$. At this finite list there is $`C\ge1`$ with $`|M-H|\le CT`$ by agreement at contacts. Extend throughout by convexity on each cell. For the actual body $`LQ_*`$, $`L\gt C`$, use

```math
 S_L=M+LT=H+(L-C)T+E,\qquad 0\le E=M-H+CT\le2CT.
```

The first two terms have joint nonnegative width at most $`d+a`$, agree on contacts and lie between $`(1-2C/L)S_L`$ and $`S_L`$ everywhere. In particular taking $`L\ge4C`$ bounds the numerical cover by $`2(d+a)`$ even if every losing entry is retained. This precludes the small-leakage test under the size hypotheses of [inequality (4)](../../../../TRANSFER.md#8-small-positive-losses) too.

For the exact [Fawzi–Parrilo gauge, Section 2, equation (9)](https://arxiv.org/pdf/1404.3240#page=6), the first terms are individually dominated and have weight one. For each of the finitely many columns $j$ take the atom supported on $j$ with entries $`LE_{ij}/(2C)`$ there. It is dominated by $`LT`$ and weight $`2C/L`$ suffices. Thus with $J$ columns the exact total weight is at most $`d+a+2CJ/L`$. A single dilation depending on size makes the last cost at most one. This equality holds directly over the continuum. Counting every term regardless of weight would instead charge up to $J$ extra terms. This is the first missing step for exact joint rank. No bound of counting order on $a$, polynomial upper bound for $B(n)$ or upper bound on the full virtual price follows.

## Provenance and status

The [SWITCH local proof](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-switch-local/local.md) at `f3280aebbcf669d73a6d2855a89386d02aa496e0` and its [review](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-check-local/review.md) at `9f1847f9ed55d239d322a771bdcab9d1b8062e2c` already give nested supports under V4. Even without (2), on that premise one can group rows by the rank of the span of their zero word forms. Strict inclusion strictly increases rank because a newly zero form was positive on the old row. At a given optimizer the same rank therefore gives the same zeros. This gives at most $d$ rectangles since the input is nonzero. Their scale differences clipped at zero also serve as shared row functions with one block per comparison copy and a column activating its region's block. This immediate polynomial contact consequence should be credited to those arguments. The [shared regions comparison](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-shared-regions.md) at `675d4b589b8aa2aed5d5f0ae347bd8f114321a0a` prices shifted coefficients given a full starting witness.

Here Section 3 uses the residual idea from [V4](https://hexagonmath.org/pdf/2612.00451v1#page=10) and SWITCH, with the offset argument of [layers](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-layers.md) at `73eda8e451684e494278509b412b321342d633b1`. It invokes only the established rational theorem above for approximation. Section 2 uses the standard balanced subdivision by dimension, as in the [earlier flag comparison](../../../../../cost-of-convolution/runs/convolution-dec31/tickets/cv-fan-order/order.md) at `73f31f4dfa139370a07ddc454445ca644e714b5d`. The additional steps here are the short cofactor bounds for all its walls, the global sharing by color, the matching lower triangle and the losing-value estimates. Author derivation, independent review and priority open.
