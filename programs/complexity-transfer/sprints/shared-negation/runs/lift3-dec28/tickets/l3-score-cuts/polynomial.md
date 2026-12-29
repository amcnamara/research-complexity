# A low-conflict score receiver has a small sign polynomial

Use [the two counts and order condition](scores.md) with $`T\ge1`$. Set $`J=R+1`$, $`H=(T+1)/J`$ and $`h=\log_2(2H)`$. The number of disjoint conflicts $`R`$ is at most $`T`$, hence $`H,h\ge1`$. All constants in this note are absolute.

**Claim.** There is a real polynomial $`F`$ of the **normalized** counts $`a/T,b/T`$ with coefficient sum in absolute value at most one, degree at most $`C J h^2`$ and

```math
 F(a/T,b/T)\ge 2^{-C J h^3}\quad\text{on }X,\qquad
 F(a/T,b/T)\le-2^{-C J h^3}\quad\text{on }Y.                        \qquad (5)
```

This is a witness for analysis. It adds no gates to any implementation. The dependence on $`H`$ matters. A cost $`J\log^k T`$ with fixed $`k\gt0`$ would not exclude all $`J=o(P)`$ at $`T=O(P)`$. The sign argument alone will use the degree. A second argument for communicating producers needs both estimates.

## Two simultaneous unit staircases

Equation (2) in [the score calculation](scores.md#conflict-count-and-physical-conversion) reduces the sign to that of $`q(a)-p(b)-1/2`$. Each staircase has at most $`J`$ distinct integer jumps. A threshold at zero or $`T+1`$ is a constant. We approximate each remaining unit step with a rational function. We require **summable errors** across steps and an inverse margin after clearing denominators. The following construction combines dyadic factors for sign near the jump with one common polynomial scale for the long tails.

Fix one jump at $`s`$ in coordinate $`a`$ (the other coordinate is identical). Let

```math
 D=2(T+1),\qquad x=a-s+1/2,\qquad t=x/D,\qquad
 m=\lceil\log_2(128H)\rceil .
```

On the grid $`1/2\le |x|\le D`$. In the estimates $`\|\cdot\|_1`$ means coefficient sum in the normalized indeterminates. Then $`\|t\|_1\le1`$.

### Local approximation

Put $`j_*=\lceil\log_2(8H)\rceil`$ and define

```math
 U(t)=\prod_{j=0}^{j_*}(t+2^j/(2D))^{2m},\quad
 V(t)=U(t)+U(-t),\qquad L(t)=U(t)/V(t).
```

The denominator is strictly positive and the value belongs to $`[0,1]`$. For $`1/2\le |x|\le4H`$ some $`2^j/2`$ is between $`|x|/2`$ and $`|x|`$. For $`t\gt0`$ this factor makes $`U(-t)/U(t)\le3^{-2m}`$, since every other ratio is at most one. Reflect for $`t\lt0`$. Thus $`L`$ has error at most $`3^{-2m}`$ on that range. Also $`V(t)\ge |t|^{2m(j_*+1)}`$ everywhere.

### A polynomial for the tails

Choose the least odd $`n\ge16D/H`$, so $`n=O(J)`$. Define

```math
 K(t)=\frac{\sin(n\arcsin t)}{nt},\qquad
 Q(t)=\frac{\int_{-1}^t K(u)^{2m}\,du}
             {\int_{-1}^1 K(u)^{2m}\,du}.
```

Use the continuous value at zero. For odd $`n`$, expanding the imaginary part of $`(\sqrt{1-t^2}+it)^n`$ and dividing by $`nt`$ shows $`K`$ is a polynomial of degree at most $`n-1`$ and coefficient sum at most $`3^n`$ in $`t`$. Indeed the odd terms have even powers of the square root, and each resulting binomial contributes at most $`2^{(n-j)/2}`$ times its multiplicity for the term with $`t^j`$ before division. On $`|u|\le1/(2n)`$ one has $`K(u)\ge1/2`$ by $`|u|\le|\arcsin u|\le 2|u|`$ there and $`\sin w\ge w/2`$ on $`[0,1]`$. Hence the integral in the denominator is at least $`4^{-m}/n`$. Integration, evaluation at $`-1`$ and substitution of $`t`$ give $`\|Q\|_1\le 2n4^m3^{2mn}`$. The degree is at most $`2mn+1`$.

On $`[-1,1]`$ we have $`0\le Q\le1`$. For $`|x|\ge H`$ the error against the sign step is at most

```math
 n4^m\int_{|t|}^1(nu)^{-2m}\,du
 \ \le\ \frac{4^m}{2m-1}(n|t|)^{1-2m}
 \ \le\ 2^{-2m}(H/|x|)^2,
```

since $`n|t|\ge16|x|/H`$ and $`m\ge7`$. This gives a useful degree bound even when there is only one jump.

### Combining the scales

For $`z=2H/D`$ take the convex combination

```math
 R_s(t)=\frac{z^{2m}U(t)+t^{2m}V(t)Q(t)}
              {(z^{2m}+t^{2m})V(t)} .
```

For $`|x|\le H`$ the weight of $`Q`$ is at most $`2^{-2m}`$. Between $`H`$ and $`4H`$ both approximations are accurate. Beyond $`4H`$ the weight of $`L`$ is at most $`2^{-2m}(4H/|x|)^2`$. Thus the error is at most $`2^{1-2m}\min(1,(4H/|x|)^2)`$ on the whole grid. At most two jumps occur at each half-integer distance. Per side there are at most $`4H+1`$ distances up to $`4H`$ and the remaining sum of $`(4H/|x|)^2`$ is at most $`1+4H`$ by the integral bound. The total error per staircase is below $`1/8`$ by the choice of $`m`$. This estimate does not depend on the number of other jumps far away.

## Clearing denominators

Let $`D_s=(z^{2m}+t^{2m})V(t)`$ at this jump. It has degree $`d_0=2m(j_*+2)=O(h^2)`$, coefficient sum at most $`2^{O(h^2)}`$ and value at least $`(|x|/D)^{d_0}`$. The coefficient estimate follows from $`\|t\|_1\le1`$, $`z\le1`$ and $`2^{j_*}/(2D)\le4`$. The numerator has degree $`d_0+O(Jh)`$ at most and coefficient sum at most $`2^{O(h^2+Jh)}`$.

If one coordinate has $`k\le J`$ nonconstant jumps, the $`i`$th smallest distance is at least $`i/4`$. Consequently the product of its denominators is at least

```math
 \left(\frac{k!}{(4D)^k}\right)^{d_0}
       \ge 2^{-O(Jh^3)} .
```

For $`k=0`$ use one. Otherwise use $`k!\ge(k/e)^k`$ and the increase of $`k\log(4eD/k)`$ up to $`J`$. This spacing estimate prevents paying $`\log T`$ at every jump.

Subtract the two approximated staircases and $`1/2`$. Its signed margin is at least $`1/4`$. Multiply by the product of denominators of both coordinates. In each term only **one** numerator, hence at most one polynomial $`Q`$, occurs. The degree is $`O(Jh^2)`$ and coefficient sum at most $`2^{O(Jh^2)}`$ by the triangle and product inequalities over at most $`2J+3`$ terms. Divide by the larger of one and this coefficient sum. The denominator lower bound gives (5).

## Which producer costs now force levels

**Degree on a parity cube.** Use the [fixed residual path with switches](../l3-changing-layers/markers.md#a-product-of-switches-and-extra-ports-inside-the-residual), or fix a valid linear layout in [the earlier law](../l3-weak-cuts/host.md#exact-signs-and-fixed-responses), fix the controls to failure and success, and set the second string all one. The first string of length $`d=\Theta(P)`$ now has required sign equal to parity up to a global flip. Each raw port is constant or a literal in these coordinates. If every producer restricts there to real multilinear degree at most $`D_*`$, then necessarily

```math
                       D_* J h^2=\Omega(P).                           \qquad (6)
```

Indeed otherwise substitution into (5) gives a sign polynomial of degree below $`d`$. Multiplication by the parity sign has positive mean by correctness. Each monomial omits a coordinate and has zero such mean by pairing on that coordinate. This covers arbitrary wiring, sharing, unbounded communication in the count tables, and privately chosen input sets per producer. For instance a producer depending on at most $`D_*`$ of the varying labels qualifies even with arbitrary processing of all fixed raw ports.

**Norm on a product square.** On the same linear layout leave both label strings free. Suppose each producer restricted to this square has a real representation as a sum of products $`f(x)g(y)`$, each factor bounded in magnitude by one, with sum of absolute coefficients at most $`W\ge1`$. This covers arbitrary parity functions of raw labels, which can have linear degree, and deterministic two-party protocols with $`w`$ bits by their at most $`2^w`$ leaves, allowing a local final answer. Each normalized count has the same norm bound by averaging. A product of $`d'`$ such functions has bound $`W^{d'}`$ by distribution. The sign matrix $`(-1)^{x\cdot y}`$ has orthogonal rows of squared norm $`2^d`$, so any such bounded product has absolute correlation at most $`2^{-d/2}`$ by Cauchy. Apply (5) on this square, obtaining

```math
                   J h^2(h+\log_2 W)=\Omega(P).                      \qquad (7)
```

This uses one common orientation on that square. The next argument obtains a different placement allowance without imposing a common orientation for the whole bank.

## A physical cut test before counting

Use the [single marked permission per data socket](../l3-weak-cuts/balance.md) and its one pair of laws. Here is a sufficient restriction with many distinct allowed partitions. Write $`D_0=\lceil C J h^2\rceil`$ for the degree bound in (5), increasing the absolute constant as necessary. For **every** subset of at most $`D_0`$ distinct producers of either kind suppose one can do the following.

1. Choose a physical cut for each selected producer, separately, with two disjoint sets of marked ports, each containing at least a fixed positive fraction of all marks. Every cut places the first set on one side and the second on the other, allowing reversal. The sets can change with the subset. Unmarked positions and the remaining marks can be placed arbitrarily.
2. On positive samples, the tuple of actual records in both directions of **all selected cuts** takes at most $`2^W`$ values, outside probability $`\xi`$. The actual values include bypasses, all reuse and feedback, with just the [previous omissions](scores.md#information-on-hits). There can be arbitrary correlations across cuts. In particular a bound $`w`$ on each individual log range gives $`W=D_0 w`$ without exceptions. A joint count can be much smaller. No description of either count table is needed.

Then for a constant $`\beta\gt0`$ depending on the fractions and host, one has

```math
  2^{-C J h^3}
   \le 2^{-\Omega(P)}+\xi+O(2^{W+D_0-\beta P/2}).                    \qquad (8)
```

For the proof, fix the subset and the two sets of marks before any draw. In [the walk proof](../l3-weak-cuts/balance.md#a-useful-length-for-any-two-partitions) take these two sets as the two endpoint classes. The endpoint and blocking estimates require only their sizes and disjointness. Except with exponentially small probability they give at least $`\beta P`$ common split products. The filter argument allows a polynomial union of banks by decreasing its fixed exponent. Freeze the exterior as there. These products are now oriented consistently in each of the selected partitions, with possible reversal between tests. Extend the joint record by the output bits, at log cost at most $`D_0`$. Each record on the remaining square is a rectangle by the same gate induction as in [the two-test proof](../l3-weak-cuts/margin.md#proof), applied to all the selected gates. Every changing port on a side depends on just its side's string. All the omitted answers are fixed.

Let $`H_*`$ be the product of the selected answers. On the good exposures restrict first to the stated record list, even for negatives. For each rectangle of the list on $`d\ge\beta P`$ common products, the absolute sign sum is at most $`2^{3d/2}`$ by orthogonality. After dividing by $`2^{2d}`$ this gives $`2^{-d/2}`$. The sign-conditioning denominators in the [earlier integral](../l3-weak-cuts/margin.md#proof) are $`(1\pm 2^{-D})/2`$ with $`D\ge d`$ total products, so changing the densities to two costs only $`O(2^{-d})`$ on the square. For an upper bound on $`\mu H_*-\nu H_*`$ discard unlisted negatives and add unlisted positive mass at most $`\xi`$. For the reverse difference do the same with $`1-H_*`$. The recorded output bits make both events unions of rectangles. Averaging gives the right side of (8) as an absolute discrepancy bound. No single exposure must work for different subsets.

Finally expand each monomial of (5) in the normalized counts. It is an **average** of products of at most $`D_0`$ producers, sampling with replacement. Repeats collapse for Boolean outputs. The coefficient sum bound therefore controls the entire signed combination by the very same right side, whereas (5) gives difference at least twice the left side. This proves (8).

### Examples of the restriction

* Any two fixed balanced partitions on the marks suffice, with arbitrary differences on the whole unmarked circuit. Take opposite cells of their intersection, each of fraction at least half the balance fraction. One may independently choose the two reference partitions anew for each selected subset. If every chosen cut differs in at most $`u`$ marked positions from one of its two reference partitions, delete all deviations in the subset. This works whenever $`D_0 u`$ is at most a sufficiently small fixed fraction of $`P`$. Equivalently, either that inequality fails or (8) applies.
* More generally the joint side profile of a subset need only have two complementary cells of linear size. The cuts can differ on a linear number of other ports even with **no** two reference partitions approximating them. For example leave a pair of linear pools fixed across all cuts and distribute all remaining inputs independently in each computation.
* Another sufficient condition only asks that every subset admit two batches, each with an implementation of its conjunction having a small record range on a balanced cut. The two batches can have unrelated cuts. Use the previous two-test calculation on their answers. A batch containing a giant original circuit can be redesigned. The analytic test concerns the joint answer of these selected bits. It need not be an output of the original implementation.

Without the compatibility or batch condition, three arbitrary partitions can already have no complementary cells, for example the four even binary triples. The argument has no common rectangle in that case.

## Scaling the exclusion

At $`T=O(P)`$ and exponentially small $`\xi`$, (8) implies $`J h^3+W+D_0=\Omega(P)`$. In particular with the two reference partitions, individual log range $`w`$ and up to $`u`$ changes per producer, even including the possibility of the deviation bound failing, we obtain

```math
                J h^2(h+w+u)=\Omega(P).                              \qquad (9)
```

More directly, with the common pools for every selected subset, (9) holds with $`u=0`$. For (6), (7), (9) respectively set $`A=1+D_*`$, $`1+\log_2 W`$ using the norm of (7), or $`1+w+u`$. In every case

```math
 R+1=\Omega\left(\frac{P}{A\log_2^2(2A)}\right),\qquad
 k\ge \ell-\log_2 A-2\log_2\log_2(2A)-O(1).                           \qquad (10)
```

Indeed for $`F_0=P/J`$ we have $`h=O(\log(2+F_0))`$. In the resulting upper bound for $`F_0`$ absorb the term of order $`\log^3(2+F_0)`$ for large $`F_0`$. The inequality $`F_0\le C' A\log^2(2+F_0)`$ first gives $`F_0=O(A^2)`$ using $`\log^2(2+F_0)=O(\sqrt{F_0})`$, then gives the stated order on substitution. This works even for slowly growing $`F_0`$.

Thus constant $`A`$ forces linear conflicts, ruling out **every growing saving** in these classes. At $`A=O(\sqrt\ell/L^2)`$ we reach the lower midpoint. Little-oh here excludes the upper midpoint even with bounded slack, and $`A=o(\ell/L^2)`$ excludes the upper endpoint. For example $`A=O(L)`$ forces $`k\ge\ell-\log_2 L-2\log_2\log_2 L-O(1)`$. The results apply at literal $`P^8`$, at every other fixed degree and on each subsequence. They do not force any of these restrictions on the producers of an arbitrary cheap signed decision.
