# One factorization throughout the two array boxes

**DEGREE · candidate for the slack obligation.** On the actual [dense price slice](../dense-orders/boxes.md), the least all-column width over arbitrary negative terms is $\Theta(D\log D)$. The upper bound covers the old and new scalar tests **in one display**, even over the full intervening array-price box around all rank centers with the switch price held at each of its two values. It uses common lifted points for all columns. No lower bound of larger order follows from those numerical tables. The folded array has exact agreement of entire faces on a full-dimensional family of prices. We spell out the limit of this last assertion before folding.

Use [dense-orders](../dense-orders/result.md) at `824aad160a894fcc501fc83790ad6e950fbb2058`. All other earlier repository sources cited here are pinned at `fd18fb0ad494b1e28d647c5bd72ee58fbcee4774`. This is an author deduction, separate from independent verification of the parent.

## Which coordinates and which columns

Let $m$ be a multiple of four, $p\ge2$ the largest power of two with $1100p\le m$, and $`d=p^2`$. The parent uses partial matchings, bits and repeatable exits. Its compressed observation consists of $d$ array entries $M$, an affine measurement $A$ of old coordinates and one aggregate $`u=\sum_i x_i y_{i3}`$ of own third-port products. Work by an invertible shear of these **same** entries. Write

```math
\lambda_*=2L^3,\quad g=A+a\cdot M+\lambda_*u,\quad
X=(M,g,u),\quad w(z,\lambda)=(-z,1,\lambda-\lambda_*).
```

Here $a,L$ are the fixed parent coefficients. A constant in $A$ acts equally on all columns. Let $P$ be the hull of the observed $X$. Dropping $u$ after this shear gives the folded hull $`P_f`$. In either case the true dimension $D$ is between $d$ and $d+2$ since the array contains zero and every unit point. The original deletion before compression also has $d+O(m)$ coordinates. No number of unobserved completions enters this dimension.

For any polytope $Q$ in the displayed space define the table

```math
S_Q((w,t),(X,q))=(t-w\cdot X)+(h_Q(w)-w\cdot q),
\qquad X\in P,\quad q\in Q.
```

All pairs occur. Include exact $`t=h_P(w)`$ and optionally all $t$ above it. The common width is the least length of a sum of products of nonnegative row and column functions, allowing infinite index sets. Restricting to one fixed $`q_X`$ for each $X$ only deletes columns. The lift below works for the whole table simultaneously, even if those choices are made later.

## Separation of prepared and other columns

The parent register and wiring argument supplies just these premises on generating records.

* A prepared array is empty or any subset $S$ of **one** anti-diagonal $i+j=c$. Every such array occurs. Put $`k=|S|`$ and $H(k)=k(k+1)/2$. Its $g$ equals $H(k)$. Its actual $u$ is zero for the empty choice, and $4k\le u\le m$ otherwise. Indeed each of the $2k$ occupied endpoints is a distinct signal with at least two positive copies and all third flags bound. All the data, in particular $u$, are uniquely determined by the prepared array.
* Every remaining generator has $g\le-B$ for $`B=L-\|H\|_1\gt d(p+1)`$. The norm here is the coefficient sum in the parent, including the constant. In fact $`g=-L^3D_1-L^2G-LV+H`$. If the first nonzero level is $V$, then $V\ge1$. For a first violation at $G$ or $`D_1`$, each later integer penalty can be as low as $-(L-1)$ and the weighted penalty is still at least $L$. The definition of $L$ gives the strict inequality for $B$. Also $0\le u\le m$.

Choose $C\ge B$ bounding $`|g|`$ on all records, for example also dominating the absolute coefficient sum of its affine expression on the original readings. The box

```math
J=[0,1]^d\times[-C,-B]\times[0,m]
```

contains every unprepared generator. Throughout $`\|z\|_\infty\le p+1`$ and $`\lambda\le\lambda_*`$ its score is strictly negative. This step is needed even for a rank claim. A small description of the prepared face alone would omit columns.

## A single outer polytope

For each nonempty anti-diagonal take the hull of the following records supported there. Use both ends of each indicated interval and all binary subsets, including the empty one.

```math
M=\mathbf1_S,\qquad g=H(k),\qquad
u\in I_k,\qquad I_0=\{0\},\quad I_k=[4k,m]\quad(k\ge1).
```

Take $T$ to be the hull of these pieces and $J$. Then $P\subseteq T$. Here is a short lift that does not enumerate the subsets.

For a piece of length $j$, use a descending fixed sorting network. Its output wires, height and aggregate are a convex combination of the $j+1$ sorted binary strings with their heights and the indicated endpoint choices. At each comparator impose conservation of sum and the two inequalities bounding the inputs above by its high output. Backwards, the input pair is a convex combination of the ordered output pair and its swap. At each step the whole wire vector with both extra coordinates stays in the permutation-invariant piece, even when the two outputs agree. Conversely every prescribed generator passes by sorting it exactly. This is [Goemans, Theorem 3](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4) with the [startup report's row construction](../../reports/2026-12-30-045327-startup.md) and a second cardinality-dependent interval. Sorting is a control on an established cardinality family.

For the union use nonnegative masses summing to one. The combination weights in each row sum to its mass. Scale the box bounds by its mass and sum the outputs of all components. A zero row mass forces zero outputs and then zero inputs throughout by the comparator constraints. A positive mass normalizes to the preceding proof. Array positions of different rows are disjoint, so no replication of a full $d$-dimensional box per row is needed.

An AKS network uses $O(j\log(2j))$ comparators. The row lengths sum to $d$. There are $O(d\log p)$ inequalities, auxiliary coordinates and nonzero coefficient occurrences, with $O(\log m)$ bits per coefficient and index. The counts concern real lifts with equations free. No uniformity of an answering representation is assumed.

## Which neighborhoods agree

For **every** $z$ with $`\|z\|_\infty\le p+1`$ the following two conclusions hold.

1. At $\lambda=0$, a nonempty record of the enlarged prepared piece scores at most $`H(k)+(p+1)k-4k\lambda_*\lt0`$. The empty record is uniquely optimal in both $P$ and $T$. There is an open neighborhood of agreement even in the switch coordinate. More generally if $z$ is in the convex hull of all rank arrays plus $`[-1,1]^d`$, then $H(k)-z\cdot M\le k$ by the prefix bound. Every $`\lambda\le\lambda_*-1`$ still leaves just the empty record.
2. At $`\lambda=\lambda_*`$ the value is exactly
   $`E(z)=\max_{c,\,S\subseteq\{(i,j):i+j=c\}}(H(|S|)-\sum_{e\in S}z_e)`$.
   All tied arrays and their heights are exactly right. Within each diagonal of length $j$, consider all sizes from zero through $j$. For a given size the cheapest positions win with **every** choice among equal prices at the cutoff. Take all tied sizes and all tied diagonals. All original tied records remain feasible. Thus the agreement covers every nearby array entry varying simultaneously, including the closed quarter boxes and their boundaries, integer tests after positive rescaling, arbitrary crossings of order walls and the entire region between centers.

On $`P_f`$ use the image $`T_f`$ of this same lift. For the full-dimensional set of folded prices $(-z,\gamma)$ with $\gamma\gt0$ and $`\|z\|_\infty\le(p+1)\gamma`$, **the exposed faces agree as sets**. This follows by scaling the preceding description. In particular it holds on an open neighborhood of every rank price. At fixed switch price, on the larger parent display before compression the numerical tables pull back by the same projection, sending each original column to its corresponding lifted point. This costs no inequalities. It makes no assertion for other prices on the discarded readings.

There is an exact signed scalar control here too. Use one binary maximum for the high output of each price comparator and obtain the low output by subtracting the high from the sum. Prefix sums use only affine wires. Use at most $d$ additional physical maxima to compare the $d$ nonempty prefix scores with zero across all rows. This gives $O(d\log p)$ maxima and wires at the folded prices. The sorted prefix formula is a value calculation, with the tie interpretation above. It is not a solver for unrestricted mixed prices.

**Failure before folding.** With $u$ independently visible, $T$ permits extra values of $u$ above a nonempty winning subset. In particular the rank face contains the singleton prefix with both $u=4$ and $u=m$. The true prepared record can have only one value, since binary array coordinates fix that subset in any convex combination on the face. Thus this particular $T$ cannot match the entire face in three groups of coordinates. Agreement on all prices in an ambient open ball would force equal exposed faces by directional derivatives. An argument using only the slice must keep these two statements distinct.

## Numerical factors, arbitrary negative terms and the scale test

For any $Q$ use $T+Q$, with the product lift and affine addition. This contains $P+Q$, matches its scalar value throughout the tested prices and gives the correct sum faces wherever the original faces agree. Select one feasible preimage per column in each lift, independent of price. For each row take optimal dual multipliers for the two support objectives. Evaluation on the fixed lift slacks, with equations contributing zero, gives **exactly** both numerical terms in $`S_Q`$. The optional nonnegative difference $`t-h_P(w)`$ costs one constant column. For any prescribed $Q$ this costs at most

```math
O(d\log p)+\mathrm{xc}(Q)+1 .
```

This statement applies also to the folded case. Nothing requires that a low-cost negative lift exist for an adversarially chosen $Q$. To test a lower bound valid under arbitrary redesign it suffices that a cheap choice is available, including a single point.

In [the scaled-cone criterion](../paired-slack/cone.md), take the two support epigraphs for $T$ and any prescribed $`H_0`$ as constraints on $t$ and $v$. These have homogeneous lifts by LP duality, allowing one nonnegative excess in each. At $`v=h_{H_0}(w)`$ the target upper bound holds since $T$ contains $P$. In fact it holds even off equality, so the scale $`M_0`$ in $`Q=M_0H_0`$ can be **any** positive number. This checks the common-column requirement at ties and under a new common addition. The small polytope is an outer set. Its cost does not bound the cost of an exact identity on all objectives.

For the reverse order bound, any nonnegative factorization of width $r$ has at most $`2^r`$ zero sets across rows, by the support of the row factors. With **all** $q$ present, projection of an exact row's zero set onto $X$ recovers precisely its optimizing face, for every $Q$. For each rank array the optimal subsets are exactly all prefixes in every diagonal. Consecutive differences recover each order. Therefore

```math
r\ge \log_2\left(p!\prod_{j=1}^{p-1}(j!)^2\right)
=d\log_2 p-O(d).
```

The same argument bounds the inequalities in any common outer lift matching the exact tests. It concerns nonempty faces, not the number of their completions. Together these comparisons give the sharp order for the cheapest all-column factorization and the cheapest positive outer lift on the prescribed scalar tests.

For just one selected $`q_X`$ per $X$ a universal rank lower bound of this order is false. Take $Q$ to be a box containing $-P$ and use $`q_X=-X`$. Every column then equals the same nonnegative row function $`t+h_Q(w)`$, so one factor suffices. The points can all use the same preimage of zero. This collapse says nothing about all columns or the lift cost of the sum.

## Evidence boundary

The array and switch premises are the parent candidate. The previous [startup calculation](../../reports/2026-12-30-045327-startup.md) gives the sorted height hull on a prepared row image. [Braun, Fiorini, Pokutta and Steurer, Theorem 1](https://arxiv.org/pdf/1204.0957#page=7) supplies the general sandwich comparison up to one factor. Neither alone controls all wrong records of this array or distinguishes the two switch prices on one displayed table. The proofs here are by hand. Literature priority is unresolved.
