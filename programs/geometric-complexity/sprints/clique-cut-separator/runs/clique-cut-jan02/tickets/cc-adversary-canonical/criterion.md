# A bounded signed test for the unrestricted table

ADVERSARY · [transfer](../../../../../../OBLIGATIONS.md) · author candidate. After allowing arbitrary product redesign, how much cancellation must one study to reach an actual forbidden word? A single set of at most three times the row dimension suffices. The signed coefficients can have Euclidean norm at most one. The test below is equivalent to the unrestricted price up to constant factors and linear bit cost. It also works **at each fixed decrease**, using the corresponding open neighborhood of the forbidden word. A local error condition on the same rows gives an exact payment.

This supplies a converse to [the cost of sparse extrapolation](spread.md) at `ed0bd388bee39fe28d9021306710b0b7e8ab0cf8`. The signed weight budget now grows with the number of observed quantities. It does not decide the price on the clique grid.

## Exact criterion

Take any two disjoint nonempty lists of distinct binary words $`X,Y\subseteq\{0,1\}^n`$ and let $H$ be the distance table. In particular use the [full signed grid](../../../../MODEL.md#the-registered-test) with $n=N$, or the canonical nonnegative table after [the linear-cost folding](../cc-adversary-sharing/common.md). For a cube point $v$ write $`H(v,y)=\|v-y\|_1`$, affine for fixed binary $y$.

Choose one of the following targets.

* At a fixed admissible decrease $`a\gt0`$, put $`\sigma_a=\mathrm{rank}_+(H-a\mathbf1)`$. A failure is a point $v$ with $`H(v,y)\lt a`$ for some $`y\in Y`$.
* For the price $\sigma$ minimized over all admissible positive decreases, a failure means $`v=y`$ for some $`y\in Y`$.

Write $\tau$ for the chosen price. Give every required word $x$ **one** arbitrary nonnegative vector $`f(x)\in\mathbb R^s`$. Set
```math
    b_x=(1,x,f(x)),\qquad t=\dim\mathrm{span}\{b_x:x\in X\}.
```
Choose any positive integer $k$, with $k=1$ sufficient for the comparison. Put $`m=\min(|X|,(1+2k^2)t)`$. On one designated set $`D\subseteq X`$ of $m$ distinct rows, test all signed coefficients satisfying
```math
 \begin{aligned}
      \sum_{x\in D}\lambda_x&=1,\qquad
             \|\lambda\|_2\le 1/k,\\[0pt]
      v=\sum_{x\in D}\lambda_x x&\in[0,1]^n,\qquad
                  \sum_{x\in D}\lambda_x f(x)\ge0 .
 \end{aligned}                                                       \qquad (32)
```
Only the last inequality is vector-valued in the $s$ new readings. The set $D$ is chosen from the rows **before testing any column**. Use any $D$ satisfying
```math
    b_z=\sum_{x\in D}\mu_x b_x,\qquad
        \|\mu\|_2\le\frac{1}{\sqrt{2}k}
               \quad\text{for every }z\in X\setminus D,              \qquad (33)
```
allowing different coefficients for each $z$. Such a set always exists, and one choice is given below. In particular testing **all** sets of at most $m$ rows needs no selection convention.

1. If $`\tau\le s`$, some $f$ prevents every failure in (32), even on all rows and without the norm bound.
2. If some $f$ prevents every failure just on one $D$ satisfying (33), then
```math
                  \tau\ \le\ s+2n+13m+3 .                            \qquad (34)
```
Consequently if the price exceeds the right side with $`m=(1+2k^2)(n+s+1)`$, **for every $f$** a failure must occur on **every** designated set satisfying (33). It uses at most $m$ actual words, with $`\sum|\lambda_x|\le\sqrt m/k`$. The normalized test may use only coefficients of absolute value at most $1/k$ even as $k$ grows. The size cost in (34) grows quadratically with $k$.

At $k=1$ the least $s$ admitting a successful test is at most $\tau$, and (34) is at most $`40s+41n+42`$. The quantifiers include row vectors chosen after seeing the entire promise, unlimited precision and a different choice of column witness at each violation. No decomposition into a predetermined bit cost and a correction is imposed.

## One set of actual rows

If $D=X$ the covering condition is empty. Otherwise take coordinates in the $t$-dimensional span and choose $m$ distinct rows maximizing
$`\det G`$ for $`G=\sum_{x\in D}b_x b_x^\top`$.
The determinant can be positive since a basis fits. This is an existence proof, with no search or uniform generation assumed. The following argument specializes the [volumetric spanner bound of Bhaskara, Mahabadi and Vakilian, Theorem 3.6](https://arxiv.org/pdf/2310.00175#page=7). We only ask for the small coefficient norm on **outside** rows.

Write $`u_x=G^{-1/2}b_x`$ and take $`i\in D`$ with $`d_i=\|u_i\|^2\le t/m`$ by tracing $`\sum_{x\in D}u_x u_x^\top=I`$. For $`z\notin D`$ put $`d_z=\|u_z\|^2`$. The determinant ratio replacing $i$ by $z$ is
```math
           (1-d_i)(1+d_z)+(u_i^\top u_z)^2\le1 .
```
Indeed factor out $G$ and expand the two-by-two determinant for the two rank-one changes. Thus $`d_z\le d_i/(1-d_i)\le1/(2k^2)`$. Use $`\mu_x=u_x^\top u_z`$. The identity sum proves the required representation and $`\sum \mu_x^2=d_z`$.

## A linear inequality count for the coefficient ball

We need a lifted polyhedron on coefficients that contains the ball of (33) and is contained in that of (32). Here are constants for the [Ben-Tal and Nemirovski construction, Theorem 1.1 and Section 2](https://www2.isye.gatech.edu/~nemirovs/Mor-LorentzAppr_2001.pdf#page=3) using a direct planar approximation at each level.

Pay two inequalities per coefficient for a nonnegative leaf value at least its absolute value. Pad by fixed zeros to the next power of two, at most $2m$. In a balanced binary tree, at level $`j\ge1`$ from the leaves, require each parent to dominate
```math
              u\cos\theta+v\sin\theta,\qquad
              \theta=\frac{i\pi}{4j},\quad 0\le i\le2j
```
for the two child values $u,v$. Bound the root above by $`3/(4k)`$. Exact Euclidean norms of subtrees work throughout for the smaller ball. Conversely one direction is within $`\pi/(8j)`$ of the pair, so every parent is at least $`1-\pi^2/(128j^2)`$ times the Euclidean norm of its two children. Induction bounds the root below by the product of these factors times the leaf norm. The product is at least one minus the sum of deficits, greater than $5/6$ by $`\pi^2\lt10`$ and $`\sum_{j\ge1}j^{-2}\le2`$. Thus $`\|\lambda\|_2\le9/(10k)`$. The cost is at most
```math
              2m+1+2m\sum_{j\ge1}\frac{2j+1}{2^j}=12m+1 .
```
No rounding of a boundary sign or of the original observations occurs. The model permits the real constants displayed here.

## Proof of the price comparison

For the first implication take left factors of the exact table for the specified or an attaining positive decrease $a$, padding with zeros. Each column is a nonnegative combination with some vector $`w_y`$. At any signed combination in (32) the affine reading is
```math
                H(v,y)-a=w_y^\top\sum_x\lambda_x f(x)\ge0 .
```
In particular the same combination cannot reach $y$.

For the second implication impose (32) using the lifted coefficient polyhedron in place of its norm bound. This costs $`s+2n+12m+1`$ inequalities. By (33) its projection contains all outside rows. Indeed each has the stated coefficients, with sum one, correct raw bits and nonnegative $f$ vector. Every projected point satisfies the norm bound of (32) and hence passes the tested cuts.

Add the $m$ designated rows by a convex hull. To see the cost, give the previous system scale $t'\ge0$ by multiplying all right sides by it. Use $m$ further nonnegative coefficients summing with $t'$ to one on the designated words. Add their contributions to the scaled projection. At zero scale the projection of the old part is zero by the homogenized cube bounds. At positive scale divide by it to recover the old system. If all rows are designated, a simplex alone works. This pays at most $m+1$ additional inequalities and puts every required row back. For each $y$, its affine reading $H(v,y)$ stays at least $a$ in the fixed case. In the optimized case each designated point has positive distance to every forbidden word, and the earlier projection contains none of those words. Its compactness and finiteness of the lists give one common positive minimum on the combined projection. It need not have any prescribed numerical lower bound.

Finally any nonempty lift satisfying these distances with $b$ inequalities gives at most $b+1$ products for the exact shift. Take one preimage per required word. Express each valid affine $`H(v,y)-a`$ as a nonnegative combination of slacks plus a nonnegative constant by affine Farkas, ignoring equations on the lift. The same slack vector serves every column. This proves (34) with a common witness. For optimized price the argument uses the same single shift throughout this conversion. It does not require a lower bound on the precision of a hypothetical exact payment.

In fact for a *given* small lift one may take any fixed preimages and use their slacks as $f$. An affine combination with all these slacks nonnegative is feasible because all equations persist and every inequality holds. Thus the same test applies directly to the common-column obstruction, even without an explicit factorization.

## A sufficient error test on the chosen rows

Fix $f$ on all required words and a $D$ satisfying (33). For each column choose **any** nonnegative multipliers $w_y$. On $D$ let
```math
      e_y(x)= f(x)^\top w_y-H(x,y)+\gamma_y .
```
One may include an additional nonnegative combination of the $2n$ cube slacks and a nonnegative constant in the first term at no additional cost. For a fixed target $a$ in its admissible range, suppose
```math
           \gamma_y\ge a,\qquad
           \|e_y\|_2\le k(\gamma_y-a)
                         \qquad\text{for every }y .                  \qquad (35)
```
Then (34) holds **at that same target**. The signed combination of the first terms is nonnegative by (32), while the signed error is at most $`\gamma_y-a`$ by Cauchy. This gives $`H(v,y)\ge a`$. If the shifts are chosen separately and the error bound is strict with target zero, compactness likewise gives an exact positive shift. No error information on $`X\setminus D`$ is needed beyond the common left vectors and (33).

For example for a proposed common decrease $\gamma$ at most the minimum distance, pointwise error $`k\gamma/(2\sqrt m)`$ on the chosen rows suffices at $`a=\gamma/2`$. The summed-square form allows larger individual errors on a few rows. The conditioning requirement is material. With six bits take all nonzero rows, target zero word and three additional observations $`x_1x_2,x_2x_3,x_3x_4`$. Here $t=10$. There is a choice of 30 rows expressing every observation vector, even that of the omitted zero, with squared coefficient norm at most $5/11$ by the exact check below. At $k=1$ this permits the binary failure. On the other hand take the 20 rows of weight three and the first ten of weight four in lexicographic order. These have the same rank. To reach the zero word the coefficients on the two weights must sum to four and minus three respectively, forcing squared norm at least $`16/20+9/10=17/10`$. Testing that arbitrary full-rank subset would miss the failure.

## Scope and provenance

[The supervisor's local Gram test](../../reports/2027-01-02-local-gram.md) at `ff2e74ce65c228a99d5a7e01a13c140662e4ee05` tests a two-sided factorization norm for errors on small rectangles of folded squared distances. Here one common set of required rows depends on the observed bits and candidate left vectors, with a signed feasibility test for any column in the actual Hamming geometry. Equation (35) is an optional sufficient test. The equivalence uses (32) and (33). Neither equivalence gives an unconditional rate.

[Criterion.lean](Criterion.lean) checks the determinant-ratio inequality, accumulated loss in the binary tree, the radii, nonnegative evaluation under signed combinations, and the scalar restoration step. [criterion.py](criterion.py) checks all 64 observation vectors in the example, 136 determinant ratios, the adverse full-rank selection and the tree bounds for 128 sizes. The spanning determinant identity, support-angle estimate, lift, Farkas argument and quantifiers are by hand. Use [the pinned commands](parity.md#provenance-and-checks) with `Criterion.lean` and `criterion.py`.

I checked [Hazan and Karnin, Theorem 1.1](https://arxiv.org/pdf/1312.6214#page=3), the sharper [no-repetition result](https://arxiv.org/pdf/2310.00175#page=7) and the [cone approximation theorem](https://www2.isye.gatech.edu/~nemirovs/Mor-LorentzAppr_2001.pdf#page=3). The row selection and norm approximation are established methods. I searched the program and cumulative history for volumetric spanners, determinant normalization and signed representations and checked the offline paper graph and citation links for both preprints and the [cone approximation DOI](https://doi.org/10.1287/moor.26.2.193.10561). Some reference lists were empty. The [coverage limitations](parity.md#provenance-and-checks) apply. The proposed contribution is their use with the simultaneous nonnegative readings to obtain (32)–(35), in particular the fixed-decrease comparison on a single small set. Priority and independent review are open.
