# Exponential degree for a particular way to remove the multiplier

SYNTH · cr-cluster-prior · candidate obstruction for COINS · 26 December 2026 UTC

Take the **actual** $`Z,A,B`$ from [cr-fixed-contrast, (6)](../cr-fixed-contrast/power.md) at `c72031b957f1e9ae924bcd2bf02c2dac1724f527`. The proposed exact lists certify the four scalars

```math
 g_{1,\pm}=1\pm 2^K(zb^2-1),\qquad
 g_{2,\pm}=1\pm 2^K(ab-1),\qquad (z,a,b)=(Z,A,B).
```

Consider using the lists as units. Multiply them together, multiply by squares of arbitrary real polynomials of these three readouts, and add. Nonnegative scalar coefficients can be absorbed into the squares. Constant terms, arbitrary repetitions and arbitrary numbers of summands are allowed. The proposed output then has the form

```math
 z=\sum_\nu f_\nu(z,a,b)^2\,\prod_{g} g(z,a,b)^{m_{\nu g}},\qquad m_{\nu g}\in\mathbb N_0. \qquad (1)
```

Call its degree the maximum total degree of a nonzero summand **before summing**, with zero powers allowed. This includes plain polynomial square lists. Circuits and coefficients may depend on the entire source and target tree. Equality is required only on the visible words of that one source.

**Obstruction.** For every positive integer $q$, take $`n=6q`$ and $`K=\lceil\log_2(n+1)\rceil+1`$. There is a full binary source of internal contrast at most $`1+2^{-24}`$, even with constant bond or with bond $`r=n`$, for which (1) needs degree at least $`2^q`$. Its extracted $L$ is a positive constant. Yet the original $`P=LZ`$ has one elementary exact square of linear expanded size on **every** tree. Thus no unrestricted lower bound follows. The issue is the loss of local data in using the certificates only through their totals.

## A scalar identity would fail

Suppose (1) were an identity of real polynomials in three independent indeterminates. Make the substitution

```math
 z=t^2u,\quad a=tv,\quad b=1/t,\qquad t>0.
```

All four weights are independent of $t$ and strictly positive on an open rectangle around $`(u,v)=(1,1)`$. Fix a point there. Each substituted $`f_\nu`$ is a Laurent polynomial bounded by a constant times $t$ for every $`t>0`$, since its weighted square is bounded by $`t^2 u`$. Sending $t$ to infinity rules out powers greater than one and sending it to zero rules out powers below one. The vanished coefficients are polynomials in $`u,v`$ and therefore vanish identically.

Every surviving monomial $`z^i a^j b^\ell`$ has $`2i+j-\ell=1`$. This requires $`i+j\ge1`$. At $`t=1`$ all the substituted amplitudes therefore vanish at $`u=v=0`$. The right side is in the square of the ideal $`(u,v)`$, whereas the left side is $u$. This is impossible. We used positivity near one only to force homogeneity. The resulting polynomial identity would hold also at the origin, where the weights can be negative.

The same proof allows additional polynomial weights in $`zb^2,ab`$ nonnegative on that rectangle. Discard identically zero terms and shrink to a common open set avoiding the finitely many zero sets. In particular the already derived scalar $`ZB^2`$ cannot remedy the obstruction.

## Forcing the identity on one legal instance

Write $`\delta=2^{-24}`$ and

```math
 F_1(w)=1+w,\qquad
 F_2(w)=\sum_{j=0}^{K-1}\binom{1/2}{j}w^j,\qquad
 F_3(w)=\sum_{j=0}^{K-1}\binom{-1/2}{j}w^j .
```

Use $`3q`$ cherries as leaves of any full binary skeleton. Each cherry has two observed bits and one edge to its parent. All tables above the cherries, including the root, are identically one. Each cherry table ignores the parent and second child. On the first edge use dimension at least three. Let the first leaf select index one or two according to its bit $x$, and let the second leaf select a fixed index. At the cherry give the two selected slices values $`1+w(0),1+w(1)`$ and all remaining slices value one, so the minimum is one. Choose $`0\lt w(x)\lt\delta`$. All leaf sums equal one. All edges can have dimension three or $n$. The product of uniform edge dimensions is absorbed into constant $L$.

The only nontrivial internal sites are pairwise nonadjacent. At a cherry, the mark variable enters as $`1+y\,w(x)/\delta`$. The multivariate powers factor over cherries, and the pinned **component-degree** rule truncates each individual factor after degree $`K-1`$. Evaluating at $`y=\delta`$ thus gives $`Z,A,B`$ as the three products of $`F_1,F_2,F_3`$, respectively. This calculation uses the pinned definition regardless of how the certificates for (6) are compiled.

**Three independent directions.** The vectors

```math
 D(w)=\big(F_1'(w)/F_1(w),F_2'(w)/F_2(w),F_3'(w)/F_3(w)\big)^\top
```

span three dimensions as $w$ ranges over any sufficiently small positive interval. Otherwise a nontrivial real linear combination would vanish as a rational function. Only the first entry has a pole at $`-1`$, since $`F_i(-1)=(-1)^{K-1}\binom{p_i-1}{K-1}\ne0`$ for $`i=2,3`$, $`p_i=1/2,-1/2`$ respectively, by Pascal's identity. At zero the remaining entries are opposite nonzero numbers. Their coefficients must coincide. Equal nonzero coefficients would force $`F_2 F_3`$ constant by differentiation, contradicting its degree $`2K-2`$. Choose three rational base points $`w_1,w_2,w_3`$ in $`(0,\delta)`$ with independent directions and all factors positive, using continuity.

**A finite interpolation test.** Divide the cherries into three groups of $q$ and set

```math
 w_{ji}(x)=w_j+\epsilon 2^i x_{ji},\qquad
 1\le j\le3,\quad 0\le i\lt q,\qquad N=2^q.
```

Take $`\epsilon>0`$ small enough for the ceiling. Write $`V_\epsilon(x)=(Z,A,B)^\top`$, $`V_0`$ for its value at zero perturbation, and $`M=\mathop{\mathrm{diag}}(V_0)[D(w_1)\ D(w_2)\ D(w_3)]`$. The derivative of each product gives

```math
 M^{-1}(V_\epsilon(x)-V_0)/\epsilon
 \longrightarrow \left(\sum_i2^i x_{1i},\sum_i2^i x_{2i},\sum_i2^i x_{3i}\right)^\top .
```

Fix all unused bits. The right side ranges exactly over the grid $`\{0,\ldots,N-1\}^3`$. On that grid, the evaluation matrix for all monomials with each exponent below $N$ is a tensor product of invertible Vandermonde matrices. Its determinant stays nonzero on the transformed points for sufficiently small positive rational $`\epsilon`$. This is a finite test for each $q$. There is no need for a uniform lower bound on the determinant or on bit precision.

Every polynomial of total degree below $N$ vanishing on the actual triples would, by the invertible affine change of coordinates, give such a vanishing polynomial on the transformed points. The latter has every exponent below $N$ and so vanishes identically. Applying this to the difference of the two sides of (1) proves the claimed degree bound, **even for coefficients chosen after the perturbation**.

## What can still work

For this example, multiply the first-leaf functions $`\sqrt{1+w_{ji}(x)}`$, the constant one on other leaves, and $`\sqrt L`$. Squaring this product uses only a constant number of operations per tree node, since each unary table can be squared locally. This witnesses the cost lost by hiding the local factors. The degree calculation does not control arbitrary circuit size, since repeated squaring can make degree exponential. It leaves open combinations using individual amplitude coordinates, other local data or a new tree representation for a reciprocal.

For example, if the supplied $B$ were known to be a product of positive unary tables then multiplying each amplitude of the list for $`PB^2`$ by the product of their pointwise inverses would suffice. Unary reweighting can be folded into every input table exactly once along each parse of a smooth decomposable amplitude. This condition holds here. In general, strict positivity of $B$ gives no such product description.

## Small interpolation check

[grid.py](grid.py) tests the total-degree conclusion on rational instances with $`q=1,2,3`$, bases $`\delta/8,\delta/4,\delta/2`$ and $`\epsilon=\delta/(16N)`$. It computes the exact readings and reduces them modulo 1009, which divides no denominator. The matrices on the original triples for all monomials of total degree below $N$ have column ranks 4, 20 and 120 respectively. Full rank after reduction certifies a nonzero rational minor in each case. The limiting argument for arbitrary $q$ and the polynomial obstruction remain hand proofs.

```sh
python3 -B -Werror programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-cluster-prior/grid.py
```
