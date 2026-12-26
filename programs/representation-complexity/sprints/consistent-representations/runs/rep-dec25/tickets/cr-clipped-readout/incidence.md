# A necessary point and line test over the reals

RANK · `cr-clipped-readout` · 26 December 2026 UTC · candidate hand proof

## Statement

A separator on the **prescribed** [rotation slots](cuts.md#the-prescribed-table) would give the following matrices. The reduction uses the product action on the real sphere. The [matrix walk control](walk.md) has no such action supplied by its conditioning.

Write $`[q]=\{0,\ldots,q-1\}`$. There is a power of two $q$ with $`\log q=\Theta(b)`$ and an integer $D$ with
$`q^{0.28}\le D\le q^{0.82}`$. A row is a point $`(a,j)\in[q]\times[4q]`$. A column is a slope and intercept $`(m,c)\in[q]^2`$. Write

```math
  Z=\lfloor q^{1/5}\rfloor,\qquad
  r(a,j,m,c)=j-c-\lfloor am/q\rfloor .
```

Use the two input laws $`\pi_0,\pi_D`$. For $`t=0,D`$ take $`a,m,c`$ independently uniform on $`[q]`$, $u$ independently uniform on $`[Z]`$, and set
$`j=c+\lfloor am/q\rfloor+t+u`$.
These are bands around two parallel lines with a guard interval. The entries have $`\Theta(b)`$ bits of precision.

**Single matrix.** There must be a real matrix $B$ of rank and full-table sup norm $`\exp(O(\ell))`$ satisfying

```math
 \mathbb E_{\pi_D} H(B)-\mathbb E_{\pi_0} H(B)\gt 0.007,\qquad
 \max_{\mu\in\{\pi_0,\pi_D,\pi_*\}}\mathbb E_\mu B^2\le10+o(1),
 \qquad (1)
```

where $`H(z)=\min(1,z^2)`$ and $`\pi_*`$ is independent uniform on the full rectangle. In terms of $q$ the permitted size above is $`q^{O(1/\sqrt{\log\log q})}`$. The moment bounds include both laws even if the matrices put large spikes in either band.

**Simultaneous version.** There must also exist a family $`B_i`$ of at most $`\exp(O(\ell))`$ real matrices with those rank and sup budgets, with average squared entry at most $`10+o(1)`$ at **every** position of the full rectangle. For two constants $`v_0,v_D\in[0,1]`$ with $`v_D-v_0\ge0.008`$, the average of $`H(B_i)`$ differs from $`v_t`$ by $`o(1)`$ at **every** position with $`r\in t+[Z]`$, for each $`t=0,D`$. The constants may depend on the horizon. This second condition tests a collision with an entire profile of nearby inputs. The two statements are necessary consequences. Neither implies the existence of a rotation separator here.

These are tests of bounded second moments and a nonlinear readout of small real matrices. They are different from computing exact incidence on integers. Compare [Göös, Harms, Richter and Sofronova, Theorem 1 and the shifted line comparison leading to Lemma 8](https://arxiv.org/pdf/2604.03805v1#page=2) and [Goh and Hatami, Theorem 1.1](https://arxiv.org/pdf/2606.25192v2#page=2). In particular the gap between the two bands here is much larger than the height rounding error. The elementary [linear estimate](incidence.md#linear-tests-on-the-grid) below uses the thickness of the bands.

## Regularity that the test actually grants

For the proposed train $A$ let

```math
                 F(v)=\mathbb E_v H(A),\qquad P(v)=\mathbb E_v A^2 .
```

By assumption $`F(y)-F(x)\gt0.30`$. Two distinct regularity scales matter.

* The clip has only the crude bound $`|F(v)-F(w)|\le C 2^b\mathrm{dist}(v,w)`$. To couple the two inputs, multiply the last rotation on the left by a minimal rotation carrying $v$ to $w$. The marginal of that slot is Haar under the original endpoint conditioning. Each of its 25 entries has bounded density. Its label can change only close to one of $`O(2^b)`$ grid boundaries in one of these entries. The probability bound uses a union, and the clip is bounded by one. We use the deterministic gate encoding, with no extra labels.
* The squared score satisfies $`|P(v)-P(w)|\le\exp(O(\ell))\mathrm{dist}(v,w)`$ by [the three-block estimate](cuts.md#conditioning-and-harmonic-estimate) applied to $`A^2`$. Indeed the two-boundary rank is at most the fourth power of the width, and the sup norm is at most the square of the full-table bound. In particular $`P\le10+o(1)`$ everywhere within any distance $`\exp(-\Omega(b))`$ of either tested endpoint.

The first estimate does not justify replacing the group product by its quadratic Taylor polynomial on the original scale. We first extract a scale where a cubic error is harmless.

## Finding the scale

For $`0\lt s\lt1`$ let $`\kappa_s`$ have density proportional to $`(1-\|U-I\|_{\rm F}/s)_+`$ against Haar measure on $`SO(5)`$, with Frobenius norm. Put $`F_s(v)=\mathbb E_{U\sim\kappa_s} F(Uv)`$. Translating the kernel on either side by $V$ changes its probability measure by at most $`C\|V-I\|_{\rm F}/s`$ in total variation. For displacement up to $s$ use the Lipschitz bound on the unnormalized density on the ball of radius $`2s`$ and lower bound its integral by half the mass at radius $`s/2`$. The mass ratio is bounded by an absolute constant. Indeed the larger ball is covered by constantly many translates of the smaller by Euclidean packing in dimension 25 with centers in the group. Larger displacements use the unit bound. It follows that $`F_s`$ is $`C/s`$-Lipschitz in spherical distance. Also averaging $`F_t(Uv)`$ over $`\kappa_s`$ differs from $`F_s(v)`$ by at most $`Ct/s`$ for $`0\lt t\lt s`$.

Use $`R_i=h^{(5/4)^i}`$ for $`0\le i\le16`$. Since $`(5/4)^{16}\gt 20`$ and $`\log_2(1/h)=b/20+O(1)`$, the first regularity bound gives $`F_{R_{16}}=F+o(1)`$ uniformly. Compare the two smoothed endpoints by telescoping from $`R_{16}`$ to $`R_1`$ at $x$, taking the step to $y$, and reversing the scales there. There are 31 steps. At least one has absolute gap exceeding $`0.009`$ for all sufficiently large $N$.

For the step between $x,y$ use $`R=R_0`$. For a change from $`R_i`$ to $`R_{i+1}`$ use $`R=R_i`$ and replace the larger average by the average of the smaller one as above, losing $`O(R^{1/4})`$. Some point in the larger ball therefore witnesses the change relative to its center. In all cases, orient two points $`p_0,p_1`$ so that with $`\sigma=R^{5/4}`$,

```math
  F_\sigma(p_1)-F_\sigma(p_0)\ge0.008,\qquad
  c_1 R^{5/4}\le\theta=\mathrm{dist}(p_0,p_1)\le C_1 R .
  \qquad (2)
```

The lower distance uses the Lipschitz bound on the smaller average. Both points remain within $`O(h)`$ of the original pair. Write $`v_0=F_\sigma(p_0)`$, $`v_D=F_\sigma(p_1)`$.

## Programming a line by six rotations

Set $`q=2^{\lfloor\log_2(R^{-1/2})\rfloor}`$, $`\lambda=R^{9/10}`$, and choose $D$ nearest to $`q\theta/\lambda`$. By (2) the unrounded value is between constant multiples of $`q^{0.30}`$ and $`q^{0.80}`$, proving the looser bounds stated above. Let $`J_{ij}`$ be the skew matrix taking $`e_j`$ to $`e_i`$, $`e_i`$ to $`-e_j`$ and killing the other basis vectors. Put $`X=J_{23}, Y=J_{31}, Z_0=J_{21}`$. Then $`XY-YX=Z_0`$. With $`s=\sqrt\lambda`$ set $`U=s(a/q)X`$, $`V=s(m/q)Y`$. Form

```math
  K=e^{\lambda(j/q)Z_0} e^{-\lambda(c/q)Z_0}
              e^V e^U e^{-V} e^{-U}.
  \qquad (3)
```

The rightmost rotation acts first. Each of the six slots is a function only of the row or only of the column. Multiplying the series through second order gives $`I+VU-UV`$ for the four rightmost factors up to $`O(s^3)`$, uniformly since all coefficients have bounded norm. Therefore

```math
 \left\|K-\exp\left(\lambda(j/q-c/q-am/q^2)Z_0\right)\right\|
                        = O(\lambda^{3/2}).
```

Fix a rotation $L$ carrying $e$ to $`p_0`$ and the positive second basis direction to the unit tangent towards $`p_1`$. Such an oriented frame exists by dimension five. For the two bands $`LK e`$ is within

```math
 O(\lambda^{3/2}+\lambda(Z+2)/q)
        =O(R^{1.35}+R^{1.30})=o(\sigma)
```

of $`p_0`$ or $`p_1`$ respectively, including the two integer roundings. Elsewhere in the rectangle $`LK e`$ is still within $`O(\lambda)`$ of $`p_0`$.

## Changing the internal frames

For one common random seed, use the six rotations in (3) with all other slots fixed to identity. Apply $L$ and then an independent $`U_*\sim\kappa_\sigma`$ on the left of the last slot. Write $`k_0,\ldots,k_T`$ for the resulting deterministic rotations given $`U_*`$ and the pair of inputs. Use independent Haar frames $`Q_0,\ldots,Q_{T-1}`$, $`Q_T=I`$, and independently $`Q_{-1}`$ uniform in the stabilizer of $e$. Substitute in slot $i$ the **original label at precision $b$** of

```math
                        g_i=Q_i k_i Q_{i-1}^{-1}.
```

This gives the exact desired disintegration at $`U_* LK e`$. The product telescopes. The first $T$ rotations are independent Haar and independent of $`Q_{-1}`$ by triangular changes of variables. Conditional on them, the remaining rotation is uniform subject to the endpoint by the stabilizer factor. This is why substituting deterministic rotations directly, omitting the random changes of frame, would be insufficient.

For any seed the train becomes a real matrix in point and line with rank at most $`W^5`$ if its width is $W$. Expand the five possible crossings between the six variable slots, absorbing the constant slots on the ends. The sup norm is at most the original full-table bound. For every cell the mean squared entry over seeds is at most $`10+o(1)`$ by the regularity of $P$ and $`\lambda=\exp(-\Omega(b))`$. In a band the mean clip differs from the corresponding $`v_t`$ by $`o(1)`$ by (2), (3) and the smoothed Lipschitz bound. This proves the asserted seed estimates uniformly on the entire grid.

## One fixed table and simultaneous control

Let $S$ be the sup bound enlarged to at least one. Use $`K=\lceil S^4(1+\log q)^4\rceil`$ independent seeds. The bounded independent mean estimate of Hoeffding at accuracy $`1/\sqrt{\log q}`$ has failure probability at most $`2\exp(-2K/(S^4\log q))`$ for each cell, for either the clip or the square. A union over $`4q^4`$ cells gives the simultaneous assertion by fixing the seeds. Here $`\log K=O(\ell)`$ since $`\log q=\Theta(b)`$. Equivalently, the bound follows by the exponential moment method on $`[0,S^2]`$, using the variance at most $`S^4/4`$ under every exponential tilt and integrating the second derivative of the log moment generating function twice.

For (1) use a separate draw and assign each value of $a$ to one of $K$ balanced classes. Use the corresponding seed for **all** rows with that abscissa, so the fixed matrix has rank at most $`K W^5`$ by row restrictions and addition. Each of the three laws gives a class mass at most $`1/K+1/q`$. In any of the five required expectations (three squares and two clips), the variance over the choice of the seeds is bounded by $`S^4(1/K+1/q)=o(1)`$ by independence over classes. Their means obey the required estimates, with clip gap at least $`0.008-o(1)`$. Some single realization meets all five up to $`o(1)`$. If needed multiply by a single $`1-o(1)`$ factor to bring all three second moments to at most ten. The clip changes by $`o(1)`$ uniformly because $`H(\alpha z)\ge\alpha^2 H(z)`$ when $`0\le\alpha\le1`$. This proves (1) without any remaining random label.

## Linear tests on the grid

For any full matrix $F$ with the weighted trace norm defined using $`\pi_*`$, one has

```math
 |(\mathbb E_{\pi_D}-\mathbb E_{\pi_0})F|
 \le C\left(\sqrt{\frac{D\log(2q)}{q}}+\frac1Z\right)\|F\|_{*,0}.
 \qquad (4)
```

In particular every fixed power of the matrix in (1) has difference $`o(1)`$ automatically. A bounded approximation to the clip of that same matrix, accurate to $`0.003`$ in mean absolute error under each law, must have rank $`\Omega(q^{0.18}/\log(2q))`$ for constant sup bound.

To prove (4) first take a product $`f(a,j)g(m,c)`$. Extend $f,g$ by zero in their second coordinates to the cyclic group of size $`L=8q`$. The equation defining $j$ can now be used on that group without wrap on the original support. Average over the full cyclic intercept, paying a factor eight since $g$ was zero extended. Use normalized Fourier coefficients in the second coordinates. Frequencies are represented with $`|k|\le L/2`$ and zero frequency cancels. At each positive absolute frequency $`l=|k|`$, the shift difference and the uniform average over the thickness give a multiplier bounded by

```math
 C\min(1,lD/q)\min(1,q/(lZ)).
```

The remaining kernel between $a,m$ has entries $`\exp(2\pi i k\lfloor am/q\rfloor/L)`$, acting with the uniform measure on $`[q]`$. Removing the floor costs operator norm $`O(l/q)`$ by the entrywise error, hence $`O(1/Z)`$ with the multiplier. The unfloored kernel has operator norm at most $`C\sqrt{\log(2q)/l}`$. Indeed its normalized row Gram entries are bounded by one on the diagonal and by

```math
               \min(1,Cq/(l|a-a'|))
```

off it by the geometric sum, since $`l|a-a'|/(qL)\le 1/2`$. The maximum normalized absolute row sum is at most $`C\log(2q)/l`$, using $`l\le4q`$. This proves the norm claim. Multiply by the shift bound and use $`\min(1,v)\le\sqrt v`$. Sum frequencies by Cauchy–Schwarz and Parseval on the two coordinate transforms, giving the right side of (4) times the two marginal $`L^2`$ norms in the rank-one case. The general estimate follows by singular value decomposition.

The thickness is significant. On a comparison with residuals restricted to just two integers, small moduli may retain the distinction. In a band, the average suppresses the high frequencies that could otherwise detect the rounding of the product. Neither (4) nor the rank-two computation at a chosen rotation cut prices the nonlinear score of every admissible matrix. A uniform obstruction to **either** (1) or the simultaneous version would suffice by the forward reduction.

## Checks

[Incidence.lean](Incidence.lean) verifies the quadratic commutator term in any ring after doubling, the two roundings in a band, extraction of a large step and the sum-of-squared-masses estimate. Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and `--trust=0 -DwarningAsError=true` prints only `propext`, `Classical.choice` and `Quot.sound` or subsets.

Run [incidence.py](incidence.py) with `python3.13 -B` and NumPy. On 2,000 samples across five scales the six factors, random frame products and their rounded labels pass the local error checks. The four small grids compare direct evaluation with the cyclic expansion and check the operator estimates by singular values. These finite checks do not verify the asymptotic reduction, which remains a hand proof.
