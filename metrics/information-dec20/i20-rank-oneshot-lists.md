# The dual can be succinct while every recursively feasible list is large

RANK · `i20-rank-oneshot` · 20 December 2026 · [flow decision](i20-rank-oneshot-flow.md) at `3bbce4d6a` · [classical rotation obstruction](i20-rank-classical.md) at `ba5551d68` · [independent displacement check](i20-check-classical.md)

## Scope

The grid in the flow reduction stores a list of vectors at each depth. A vector must satisfy the dual constraint using a convex combination from the preceding list for each letter. Here even **arbitrarily chosen** lists of that kind require superpolynomial size on a family of actual conditional Grams at logarithmic nonnegative rank. The obstruction is to this representation of the dual.

For infinitely many sizes $N$, rational data with $`r=O(\log N)`$, inverse-polynomial threshold and tolerance have the following properties.

* No primal (1) of [the decision](i20-rank-oneshot-flow.md#the-decision) meets its budget.
* The dual (2) has an explicit, polynomial-bit word evaluator satisfying the local equations exactly.
* To reach even the required threshold in the stated list representation some depth needs $`2^{\Omega((\log N)^2)}`$ entries. This includes a different list at each time, chosen jointly using the full instance, and arbitrary real weights at each node. It permits randomized selection among witnesses.

The law has an easy small quantum realization and the dual has a different short representation. No impossibility of learning from one sibling follows. The particular test dictionaries are supplied for the obstruction. There is no claim that every run of the adaptive discovery proof reaches these dictionaries.

## A finite rotation block

Take $n$ a sufficiently large power of four, $`T=2^{3n}`$ and $`b=4n`$. A block consists of $`L=n+1+nb/2`$ fair bits. Specify the rotations used **backwards**: as the bits of a block are read from the end, a vector undergoes the following orthogonal transformations.

1. Independent coordinate signs, one per bit.
2. The normalized Walsh matrix $H$, independent of the bit at that step. This is the Kronecker power of the normalized two-dimensional Hadamard matrix, with entries $`\pm 1/\sqrt n`$.
3. Independent planar rotations on the disjoint pairs of coordinates. Each uses $b$ bits. Bit $j$ selects identity or a rational approximation to rotation by $`2\pi/2^j`$.

Choose the last approximations **exactly orthogonal** within $`2^{-2b}`$ operator error by the rational unit-circle parametrization $`((1-t^2)/(1+t^2),2t/(1+t^2))`$, using the exact half-turn separately. For remaining angles the half-angle tangent is in $`[0,1]`$. Rounding that parameter to $`2^{-2b-3}`$ accuracy suffices by the bounded derivative. All entries have $`O(b)`$ bits. These approximants can also be computed by repeated half-angle formulas with rational bisection for square roots at extra precision. For example start from cosine zero and sine one, take the positive root for the next cosine and divide the previous sine by twice the new cosine. With all iterates clamped to $`[0,1]`$, denominators in the sine update are bounded below by one and the combined error grows by at most a constant factor per step. An additional $`O(b)`$ bits suffices.

For any fixed nonzero input $v$, a block has probability at least $`1/24`$ of spreading its squared norm over many pairs before step three. Indeed each coordinate $X$ after step two has second moment $`\|v\|^2/n`$ and fourth moment at most three times the squared second moment by expanding independent signs. By Cauchy–Schwarz the probability that $`X^2`$ exceeds half its mean is at least $`1/12`$. Thus the expected count is at least $`n/12`$. Since the count is at most $n$, with probability at least $`1/24`$ at least $`n/24`$ coordinates pass, in at least $`n/48`$ distinct planes.

Fix a constant $`a\gt0`$ and let $`\|v\|\ge a`$. On this spreading event the radius on every selected plane is at least $`a/\sqrt{2n}`$. For each plane couple the uniform grid angle with a uniform angle on the circle by adding an independent angle within one grid cell. The change in the point is at most $`(2\pi 2^{-b}+b2^{-2b})\|v\|`$. For $`\|v\|\le\sqrt n`$ this is at most $`2^{-n}`$. The continuous point on a selected plane hits any fixed disk of radius $`2^{1-n}`$ with probability at most $`2^{-n/2}`$ for large $n$. Indeed, relative to one point of the hit set every hit has chord distance at most $`2^{2-n}`$, which bounds the shorter angle by $`\pi/2`$ times that distance divided by the radius.

By independence conditional on the signs, any given ball of radius $`2^{-n}`$ in the full space has hit probability on that event at most $`2^{-n^2/96}`$. For any list of at most $`2^{n^2/192}`$ points and $`a\le\|v\|\le\sqrt n`$, a block sends $v$ outside the union of these balls with probability at least $`1/48`$ for large $n$. The list must be fixed before the block bits are drawn. The conclusion allows arbitrary dependence of a subsequent choice of list entry on the bits.


## Law and matrices

Use $`N=TL+2`$ letters. The first is a uniform signed basis vector $x$ in dimension $n$. Then emit $T$ independent blocks of rotation bits. In the forward direction each bit performs $`x\gets O_a x`$, where $`O_a`$ is the transpose of the corresponding backwards operation. The last output is $`(j,z)`$, a uniform coordinate $j$ and a sign $z$ with conditional probabilities

```math
P(j,z\mid x)=\frac{1+z x_j/\sqrt n}{2n}.
```

At every cut inside this experiment the future probabilities are paired with $`x/\sqrt n`$ by a constant plus a linear functional with unit direction. The scaled vector is a convex combination of signed basis vectors, since its absolute sum is at most one. Each signed basis vector gives nonnegative column evaluations. This proves nonnegative rank at most $`2n`$. Equivalently, for the small quantum realization, prepare $`(e_0+x)/\sqrt2`$, perform the rotations on the last $n$ coordinates and use the effects $`(I+z(e_0e_j^\top+e_je_0^\top)/\sqrt n)/(2n)`$ at the end. This pays $n+1$ dimensions with position-dependent instruments.

The covariance of $x$ remains $`I/n`$ with zero mean. Use orthonormal prefix coordinates $`1,\sqrt n\,x`$ at all internal cuts. Here $x$ is determined by the observed prefix. At the cut just after the first letter, take only the constant probe. At all later internal cuts take the constant and the coordinates of $`z U^\top e_j`$, where $U$ is the product of remaining forward rotations in the suffix. They are bounded by one, and their means at a prefix are $`x/(n\sqrt n)=\alpha\sqrt n\,x`$ with $`\alpha=1/n^2`$. Use only the constant at both endpoints.

Consequently exact factors for the local sibling Grams of [the reduction](i20-rank-oneshot-flow.md#what-matrices-a-sibling-can-supply) are as follows, in dimension $`r=n+1`$, padding any scalar endpoint in the first coordinate. Denote the first coordinate by $e_0$.

* $`R_0=R_1=e_0`$, and $`S_{0,x}=e_0/(2n)`$ for each possible first letter.
* At internal cuts from two onward, $`R_t=\mathrm{diag}(1,\alpha I)`$.
* For every bit transition from any internal cut, including cut one, $`S_{t,a}=\mathrm{diag}(1,\alpha O_a^\top)/2`$.
* $`S_{N-1,(j,z)}=(1/(2n),z\alpha e_j/2)^\top`$, understood as one column.

Set $`\rho=1/(100n)`$ and $`0\lt\lambda\le N^{-3}`$. One can take $`\lambda=N^{-4}`$ or the smaller inverse polynomial of the reduction with its specified test capacity. All matrices are rational.

An exact dual test has zero first coordinate everywhere and vector part $`v_t(w)=z U^\top e_j`$ on each internal suffix. Use zero at cut zero. In particular $`v_{t-1}(aw)=O_a^\top v_t(w)`$ at each backwards bit step. At cut one only the scalar coordinate is tested. All equalities in the dual constraints hold. Its objective is $`n\alpha=1/n`$. Since the dual has zero slack, pairing it with any proposed primal and summing cancels every internal coefficient, leaving this objective as a lower bound on the sum of absolute defects. Thus (1) fails. The dual rule itself uses matrix multiplication with bit lengths growing only polynomially along the word.

## What a recursively feasible list must do

At each depth store vectors in $`[-1,1]^{n+1}`$. Require each listed vector to admit a convex combination of preceding entries for each possible preceding letter as in [condition (5)](i20-rank-oneshot-flow.md#grid-solution-and-precise-complexity-loss), allowing error $`\lambda`$ in the original coordinates. At the last cut one may choose a mixture from the list separately for each final letter.

Suppose the objective reaches $`\rho`$. At cut zero each listed scalar coordinate has absolute value at most $`\lambda`$. The scalar constraint at every subsequent cut is that the current scalar agrees to $`\lambda`$ with an average of previous scalars. Thus every scalar is bounded in modulus by $`N\lambda`$. The scalar contribution to the objective is at most $`N\lambda`$, leaving at least $`1/(200n)`$ for the vector contributions. The sum of vector column norms is $`1/n`$, so some final entry obeys $`\|v_{\rm start}\|\ge1/200`$ below.

Starting at such an entry, draw preceding bits fairly and, conditional on the bit, choose the child entry according to a witnessing mixture. If $v$ is the current vector and $v'$ is the sampled child, then

```math
\|\mathbb E[O_a v'\mid v]-v\|
\le \sqrt n\,\lambda/\alpha =:\eta.
```

All estimates remain valid conditional on the entire past of this reverse experiment. After any number of steps the expected squared norm is at least $`1/200^2-2N\sqrt n\,\eta`$, by expanding the nonnegative squared distance to the previous vector. For one whole block let $U$ be its forward product and $v'$ now the last sampled vector. Telescoping the conditional mean errors after rotation into the initial frame gives $`\|\mathbb E[U v']-v\|\le L\eta`$ conditional on the initial entry. Thus

```math
\sum_{\text{blocks}}\mathbb E\|v'-U^\top v\|^2
\le n+2N\sqrt n\,\eta .
\qquad (1)
```

Only the rotated inner product with the starting vector is needed. This argument does not condition the bits on the final sampled entry.

At every block start the vector has norm at least $`a=1/400`$ with probability at least $`1/(10^5 n)`$ for large $n$, since its norm is at most $`\sqrt n`$ and $`N\sqrt n\,\eta=o(1)`$. If all lists have size at most $`2^{n^2/192}`$, the spreading estimate applied to the **next block endpoint list** implies that the left side of (1) is at least

```math
\frac{T\,2^{-2n}}{48\cdot 10^5 n}.
```

This grows faster than the upper bound in (1). Since $`\log N=\Theta(n)`$, the claimed list obstruction follows.

The obstruction concerns exact rational input matrices and arbitrary lists satisfying the local equations within the stated tolerance. A method that uses a short rule to evaluate a different vector at every word is outside the list requirement. The explicit inverse products illustrate the distinction. They do not give an algorithm to discover such a rule on a general instance.


## Verification

[Python](i20-rank-oneshot-lists.py) verifies 64 conditional vector means, four local Gram identities, 512 dual steps and a final value of one quarter on a small rational family. It also checks the spreading estimates by enumerating all 65,536 Walsh sign patterns for each of three inputs. [Lean](i20-rank-oneshot-lists.lean) verifies the scalar quartic identity, moment and probability implications, and block energy inequality at trust zero in `ListDecision`. The coupling to uniform angles, isometry and list arguments are by hand.
