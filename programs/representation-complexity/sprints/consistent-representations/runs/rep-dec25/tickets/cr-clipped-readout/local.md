# Local variation at every internal rotation

RANK · `cr-clipped-readout` · 26 December 2026 UTC · candidate hand proof

## The local condition

Assume a separator $A$ on the [prescribed finite slots](cuts.md#the-prescribed-table) with $`\Delta(A)\gt0.30`$. Write $`L=\log(1/h)`$, $`\ell=\log\log N`$. Thus $`L/\ell\to\infty`$. Fix **any** two adjacent slots $`a=g_i`$ and $`b'=g_{i+1}`$. In this note $b'$ denotes a rotation and $b$ is the gate precision. For any rotation $Q$ make the following change before applying the same original label encoding.

```math
                         (a,b')\longmapsto (Qa,b'Q^{-1}).
                         \qquad (1)
```

This leaves the total product exactly unchanged, including the endpoint. Use any probability density $w$ on $`SO(5)`$ with Haar $`L^2`$ norm at most $`h^{-1/8}`$, fixed independently of the input tuple. In particular one can use **uniform measure on the ball of radius $`h^{1/200}`$ around identity** in Frobenius norm for large $N$. Its mass is at least a constant times $`h^{25/200}`$ by covering the compact group by $`O(h^{-25/200})`$ translates using Euclidean packing. In fact any measurable set of Haar measure at least $`h^{1/4}`$ works with its uniform measure.

Here are two necessary properties. They use no likelihood-tail assumptions.

* At the **center** endpoint $x$, after (1), averaging the squared score over $Q$ before clipping increases expected clip by at least $`0.30-o(1)`$. This holds separately at every pair, even when (1) is confined to the tiny ball.
* For constants $`c,c'\gt0`$ depending on the allowed width and sup exponents, put
```math
                  k=\left\lfloor cL/\ell\right\rfloor .
```
  On at least $`0.30-o(1)`$ of center tuples, the values of $`A^2`$ **above two** reached in (1) cannot be covered, up to conditional probability $`h^{1/8}`$, by $k$ intervals of radius $`h^{1/8}`$. In particular the conditional essential range above two has more than $k$ distinct values. The intervals can depend on the whole base tuple and on the selected pair. The assertion holds for each fixed choice of $w$ as above, uniformly in that choice. It need not use the same base tuples for all pairs.

For the [binary linear product proposal](walk.md#a-sufficient-test-on-the-actual-two-endpoints), to obtain its sufficient gap in (4), more than $`\lfloor c'L/\ell\rfloor`$ distinct projected deficiencies must occur under (1) on at least $`1/2-o(1)`$ of center tuples, with the same exceptional probability allowance. In particular, simply transporting an approximately product-preserving walk with few possible defects per adjacent refactorization cannot implement that proposal. This does not preclude an arbitrary assignment of binary maps, or a real train with many values.

## A translation estimate for the group

For square integrable scalar functions on $`G=SO(5)`$ put
$`(g*f)(z)=\int g(zu^{-1})f(u)\,du`$. For a single plane rotation $V$ of angle $`0\lt h\le1`$,

```math
  \|(g*f)(V\,\cdot)-(g*f)\|_2
          \le 2\sqrt h\,\|g\|_2\|f\|_2 .
  \qquad (2)
```

The right-translation estimate is the same. We include the argument, using the usual compact-group Fourier method, compare [Tao, Section 2.8](https://terrytao.wordpress.com/wp-content/uploads/2012/03/hilbert-book.pdf#page=278).

It suffices to use polynomials in the matrix entries by uniform polynomial approximation of continuous functions and density in $`L^2`$. The convolution is uniformly bounded by the product of the two $`L^2`$ norms, so approximation passes to (2). Polynomials are linear combinations of matrix coefficients of tensor powers of the defining representation. Split these orthogonally into complex unitary irreducibles. For one such representation $`\pi`$ of dimension $r$, the largest absolute frequency on a plane circle is at most $r$.

To check the frequency assertion rotate the plane to the first two coordinates. Use the infinitesimal operators $`X,Y,Z`$ of the three coordinate rotations on the first three coordinates with $`[X,Y]=Z,[Y,Z]=X,[Z,X]=Y`$. They are skew-Hermitian. The eigenvalues of $Z$ are $`im`$ with $m$ integral by periodicity. Their multiplicities are symmetric in $`m,-m`$ since a rotation conjugates $Z$ to $`-Z`$. For the Hermitian operator $`D=-iZ`$, the lowering operator $`B=X+iY`$ has $`[D,B]=-B`$ and $`B^*B-BB^*=2D`$. On an eigenvector of positive eigenvalue its squared norm of application therefore exceeds that of $`B^*`$. Iterating from the highest eigenvalue gives a nonzero vector at every integer down to zero, proving the dimension bound.

With Fourier coefficient $`\widehat f(\pi)=\int f(g)\pi(g)^*\,dg`$, Schur orthogonality gives $`\|f\|_2^2=\sum_\pi r\|\widehat f(\pi)\|_{\rm HS}^2`$ on these polynomials. Convolution multiplies matrices in reverse order. Translation inserts a factor differing from identity in operator norm by at most $`\min(2,rh)`$. In the squared norm of the difference the contribution is at most

```math
  \frac{\min(2,rh)^2}{r}
     (r\|\widehat f(\pi)\|_{\rm HS}^2)
     (r\|\widehat g(\pi)\|_{\rm HS}^2).
```

The first factor is at most $`2h`$. Summing proves (2).

## Transport after a local refactorization

Couple the two experiments by a plane rotation $U$ of angle $h$ sending $x$ to $y$. Write the total rotation as $`S b'a P`$, with prefix $P$ and suffix $S$ outside the chosen slots. Use center variables initially. Write $`Z=b'a`$.

* If the prefix is nonempty, multiply $b'$ on the left by $`V=S^{-1}US`$. The prefix supplies an omitted independent Haar slot, so $`a,b'`$ are jointly independent Haar also conditionally on $S$. In particular $Z$ is Haar independent of $`a,V`$.
* For the first pair the prefix is empty. Set $`J=S Z`$. Its conditional law is uniform among rotations with $`Je=x`$. The pair is independent Haar and independent of $J$ since there is a nonempty suffix. Set $`V=J^{-1}UJ`$ and multiply $a$ on the right by $V$. Then $Z$ is Haar independent of $`b',V`$.

In both cases this sends the total product to $U$ times the old product with the right disintegration. For the first case one may solve for $b'$ given the other slots and use invariance of its conditional law. For the second, fixing the suffix and $b'$ leaves the uniform fiber for $J$ and determines $a$, so replacing $J$ by $`UJ`$ has the required law. Each coupling commutes with (1) since $S,J$ are unchanged by (1).

Consider a real train $F$ on the labels of width $W$ and sup norm $B_0$. Let $`\mathcal L_w F`$ denote the value averaged over (1) with density $w$, **at each fixed tuple**. If $`\xi_x,\xi_y`$ are the coupled tuples above, then

```math
 \mathbb E\left|(\mathcal L_w F)(\xi_y)-(\mathcal L_w F)(\xi_x)\right|
      \le 2 W^{2T} B_0 \sqrt h\,\|w\|_2 .
      \qquad (3)
```

For the proof write $F$ as a sum of at most $`W^{2T}`$ products of bounded one-slot factors, each product of sup bounds at most $`B_0`$. Indeed the one-slot slices span dimension at most $`W^2`$ by the two adjacent bond indices, at most $W$ at an end. Here it is enough to expand just the first $T$ slots. In each slot choose a maximum-volume basis of actual slices, using unrestricted completions in all other coordinates. Every expansion coefficient has absolute value at most one by replacing one column in the determinant. Apply the interpolation in succession and use the final slot values at the representatives. The zero function is trivial. This avoids assumptions on the norms of individual cores.

For one product take the two slot factors $`f(a),g(b')`$ with sup bounds one after distributing the scalar factor outside. All other factors remain fixed with absolute value at most one. In the first coupling, substituting $`u=Qa`$ gives the integral
```math
                    \int g(Zu^{-1}) f(u) w(ua^{-1})\,du .
```

On the other side of the coupling replace $Z$ by $`VZ`$. Drop all exterior factors in the absolute bound, then apply (2) with $`a,V`$ fixed using the uniform $Z$. The weighted factor has norm at most $`\|w\|_2`$. In the second coupling substitute $`u=b'Q^{-1}`$, giving $`\int g(u) w(u^{-1}b') f(u^{-1} Z)\,du`$. Now use right translation by $V$ with $`b',V`$ fixed. This proves (3) by summation. The exterior factors may depend on the coupled variables, which is why their sup bounds were needed.

Let $`Y=A^2`$, $`J_1(t)=\min(1,t)`$ for $`t\ge0`$, and use $`\mathbb E_v`$ for the endpoint law. The local change preserves each endpoint law for any fixed $Q$ by Haar invariance on a product fiber. Thus

```math
 \mathbb E_x [J_1(\mathcal L_w Y)-\mathcal L_w J_1(Y)]
 \ge \Delta(A)-o(1).
 \qquad (4)
```

Indeed (3) for $Y$ allows transfer of $`J_1(\mathcal L_w Y)`$ by its unit Lipschitz constant, with error $`h^{3/8}\exp(O_T(\ell))=o(1)`$. Use concavity at $y$. This proves the first assertion and gives a local cost to any prediction of the squared magnitude that is insensitive to (1).

## A polynomial chosen separately on each fiber

Use $`D=\lfloor c_0 L/\ell\rfloor`$ with $`c_0\gt0`$ sufficiently small. Write $M$ for the full-table sup of $Y$. We can arrange both

```math
    (1+M)^D\le h^{-1/32},\qquad
    \sum_{j=0}^D \mathbb E\left|(\mathcal L_w Y^j)(\xi_y)-
                                    (\mathcal L_w Y^j)(\xi_x)\right|
                       \le h^{1/4}.
    \qquad (5)
```

Indeed $`Y^j`$ has a train of width at most $`W^{2j}`$ by tensoring and sup at most $`(1+M)^D`$. Equation (3) leaves an exponentially small bound in $L$ even after the factor $`W^{4DT}`$ for small enough $`c_0`$. The constant may depend on $T$ and the exponents. In particular, on **any** event of the coupled base tuples, compare the two local averages of **the same polynomial**, with degree at most $D$ and absolute coefficient sum $`\exp(O(D))`$. The mean absolute difference on this event, weighted by its probability, is $`o(1)`$. One may select the polynomial after seeing the two base tuples, before integrating over $Q$. Use the triangle inequality in (5), with $`D=o(L)`$. Also the polynomial and its derivative on $`[0,M]`$ are at most $`h^{-1/16}`$ in absolute value for large $N$ by the first bound.

Here is a one-sided interpolant that uses degree **linear** in the number of levels with no bound on their spacings. Take any $`n\le k`$ nodes $`a_i\gt 2`$, with $`k=\lfloor c L/\ell\rfloor`$, $c$ small relative to $`c_0`$. Put

```math
 U(t)=\prod_{i=1}^n(1-t/a_i),\qquad
 V(t)=\sum_{j=0}^{p}v_jt^j,\qquad
 \frac1{U(t)}=\sum_{j\ge0}v_jt^j,\qquad p=8k.
```

All coefficients $`v_j`$ are nonnegative. Thus $`0\le UV\le 1`$ on $`[0,2]`$. On $`[0,1]`$ the discrepancy from one is at most $`(2/3)^p4^k=o(1)`$, by evaluating the full series at $`3/2`$. The coefficient sums in absolute value are at most $`(3/2)^k`$ for $U$ and $`2^k`$ for $V$. This correction prevents the loss on the low interval from growing with the number of nodes.

Let $`d=\lfloor\sqrt k\rfloor`$ and take the degree-$`d`$ Bernstein polynomial $R$ on $`[0,2]`$ of the continuous ramp equal to one through $1$, then linear down to zero at $`1+d^{-1/4}`$, then zero. It takes values in $`[0,1]`$, has absolute coefficient sum at most $`2^d`$ by expanding the basis, and approximates the ramp with error at most $`d^{-1/4}`$ by the variance of twice a binomial proportion and the Lipschitz bound. Define

```math
                 P(t)=1+(t-1)(R(t)U(t)V(t))^2.
                 \qquad (6)
```

This majorizes $`J_1(t)`$ everywhere on the positive half line including zero, agrees exactly at the nodes, and has excess $`o(1)`$ uniformly on $`[0,2]`$. For the last claim use the bound near one on the transition interval, and the approximation estimate outside it. Degree at most $`1+2(d+9k)`$ and absolute coefficient sum $`\exp(O(k))`$ fit (5).

At a center tuple where the proposed cover succeeds, choose one node from the actual values above two in each occupied interval, retaining distance at most $`2h^{1/8}`$ to covered values. This can be done measurably since the label table is finite. For example use the first satisfactory subset of actual values with that enlarged tolerance. The derivative bound controls the error near a node, and the sup bound controls the loss on the exceptional conditional mass $`\le h^{1/8}`$. Thus at this center tuple the conditional excess of $P$ over $`J_1`$ is $`o(1)`$, uniformly. At the coupled displaced tuple only majorization is needed. Transfer by (5) on the event of a successful cover and bound the clip difference by one elsewhere. This gives

```math
           \Delta(A)\le
           \mathbb P_x\{\text{no such cover at the base tuple}\}+o(1).
```

For a varying sequence of densities the same estimates hold. This proves the second assertion. Unlike an unconditional support count, each test may select different exceptional sets and levels using the other slots and the original factorization of the pair.

## The binary rank criterion

For the binary maps in [the sufficient test](walk.md#a-sufficient-test-on-the-actual-two-endpoints) write $t$ for the deficiency and $`Z_0=2^t`$. This has a real train of width and full sup at most $`\exp(O(\ell))`$. Give a unit weight to every input in the selected subspace, propagate by the binary maps with weights added at collisions and sum at the output over vectors projecting to zero. This counts the kernel, whether or not the maps are invertible. Equation (5) and its polynomial consequence apply with $`Z_0`$ replacing $Y$ on adjusting $`c_0`$.

For $`n\le\lfloor c'L/\ell\rfloor`$ distinct nodes $`a_i\ge1`$, define

```math
 P_0(z)=\frac{1+(z-1)(1+\alpha z)\prod_{i=1}^n(1-z/a_i)^2}{z^2},
 \qquad \alpha=1+2\sum_{i=1}^n a_i^{-1}.
 \qquad (7)
```

The numerator has zero constant and linear terms. Thus $`P_0`$ is polynomial of degree at most $`2n`$ and absolute coefficient sum $`\exp(O(n+1))`$. It majorizes $`z^{-2}`$ on $`z\ge1`$, with equality at the nodes. Apply the preceding transfer on center tuples with at most $n$ distinct values of $`Z_0`$ after dropping conditional mass $`h^{1/8}`$. Take these values as nodes, using fewer if needed. This proves the claimed bound on local deficiency counts for gap above one half in $`4^{-t}`$.

For example, suppose for one adjacent pair the change in the binary composite of the two slots under (1) has rank at most $r$, outside the allowed conditional exception at every center tuple. Multiplying before and after by the exterior maps, input inclusion and output projection cannot increase the difference rank. The deficiency then lies in an interval of at most $`2r+1`$ integers. If $`r=o(L/\ell)`$ this rules out (4) of the binary proposal. In particular a bounded-rank error in a local multiplicative rule fails this route. The conclusion concerns that sufficient criterion only.

## Checks

[local.py](local.py) with `python3.13 -B` imports [incidence.py](incidence.py) for rotations. It tests both coupling conventions and the convolution substitutions on 1,200 pair cases in four slots, then uses rational arithmetic on 31 clip node sets and 64 binary node sets. [Local.lean](Local.lean) checks the scalar frequency estimate, adaptive sum bound, clip majorization, polynomial division identity and inverse-square majorization. Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, `--trust=0 -DwarningAsError=true`, reports only `propext`, `Classical.choice` and `Quot.sound`. Group representation, disintegration, interpolation rates, train and limiting arguments remain hand proofs.
