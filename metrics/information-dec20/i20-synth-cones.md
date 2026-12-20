# The cost of finite rotation responses at one cut

SYNTH · `i20-synth-cones` · 20 December 2026 · start `f033a1203` · for RANK `i20-rank-lifts` following [the logarithmic ordinary rank family](i20-rank-log.md) at `67922f1b0`

**Result.** At one cut separating complete rotations, the Choi readout of that family forces nonnegative rank at least $`\Omega(nb)`$, where $n$ is the rotation dimension and $b$ the bits per angle. This holds when $`b/\log n\to\infty`$, without a bound on how fast $b$ grows. It persists for the variant using two successive independent rotation segments. At the parent parameters $`b=10n^5`$ and $`\log_2 N=7n^5+O(\log n)`$, there is also a lower bound $`\exp(\Omega(\sqrt n))`$ from a finite sign submatrix in Fawzi's proof.

The linear inner-product test with constant positive margin admits a linear-size lifted factorization. Even for that test a margin $`2^{-\Theta(b)}`$ forces rank of order $nb$. These are **exact cut-rank** results. Tiny positive row probabilities can be rescaled here. A small whole-law TV perturbation need not preserve them.

## How the finite rotations enter

Use the [parent's angular grid](i20-rank-log.md#angles-and-rank). A full rotation uses $`n(n-1)/2`$ successive plane rotations with telescoping operator error $`O(n^2 2^{-b})`$ after snapping every angle to its bin midpoint. Each bin has positive probability. This parametrization covers the rotation group by the first-column decomposition and recursion on its complement. Equivalently its compact image supports Haar probability and hence is the entire group.

Take a cut between complete rotations with at least one adjustable rotation on each side. Fix every other rotation to a legal grid word. Left and right multiplication by the fixed products preserve operator distance, so one can still target any composite rotation on each side at the **one-rotation** precision. The error has no factor counting the total number of rotations. Restrict to the terminal success bit and divide out the positive row and column factors for the independent angle probabilities. Other independent copies may be marginalized. These operations do not increase nonnegative rank.

## The linear control

For any finite unit vectors $x,y$ in dimension $n$ and $`0\lt\tau\le1/2`$, consider

```math
 K(x,y)=1-(1-\tau)x^\mathsf T y .
```

[Ben-Tal and Nemirovski, Theorem 1.1](https://www2.isye.gatech.edu/~nemirovs/Mor-LorentzAppr_2001.pdf#page=3) ([journal](https://doi.org/10.1287/moor.26.2.193.10561)) give a polyhedral outer approximation to the Lorentz cone with $`O(n\log(2/\tau))`$ total auxiliary variables and inequalities at relative error $`\tau`$. Slice at height one to get a lifted polyhedron projecting between the unit ball and the ball of radius $`1+\tau`$. Choose any lift for each row $x$. Every column inequality $`(1-\tau) w^\mathsf T y\le1`$ is valid throughout the lift since $`(1-\tau)(1+\tau)\le1`$. By the affine Farkas lemma its slack is a nonnegative combination of defining slacks plus a nonnegative constant. Evaluating at the chosen lifts factors $K$ with at most the number of inequalities plus one nonnegative terms. Replacing $y$ by $`-y`$ also handles the opposite bit after scaling by one half.

This costs $`O(n)`$ at constant margin, and $`O(nb)`$ at margin $`2^{-\Theta(b)}`$. The latter surpasses the logarithmic allowance. We next show that this cost at small margin is unavoidable on the finite grid.

## A robust finite packing test

Suppose a finite nonnegative matrix $M$ with entries at most two has nonnegative rank $r$. Write it as $`\sum_{j=1}^r f_j(x)g_j(y)`$ with $`\max_y g_j(y)=1`$, deleting zero terms. Then $`f_j(x)\le2`$. For $`0\lt\eta\lt1`$, associate to each row its subset

```math
 A_x=\{j:f_j(x)\gt\sqrt\eta\}.
```

If $`M(x,y)\le\eta`$, every $`j\in A_x`$ has $`g_j(y)\le\sqrt\eta`$. If $`A_{x'}=A_x`$, every other term has $`f_j(x')\le\sqrt\eta`$. Hence

```math
 M(x',y)\le2r\sqrt\eta . \qquad (1)
```

In dimension $d$ put $`s=\eta^{1/8}`$. Take a maximal $s$-separated set in the radius-$`1/2`$ ball of dimension $`d-1`$. Its size is at least $`(1/(2s))^{d-1}`$ by covering with radius-$s$ balls. Map each point $z$ to $`x=(\sqrt{1-\|z\|^2},z)`$. Distinct directions have nonnegative dot product and distance at least $s$. Consider two possible ideal kernels.

- For $`1-x^\mathsf T y`$ take column $`y=x`$. The value on $x$ is zero and that on $`x'`$ is at least $`s^2/2`$.
- For $`(x^\mathsf T y)^2`$ take $y$ to be the normalized projection of $`x'`$ onto $`x^\perp`$. The two values are zero and $`1-(x^\mathsf T x')^2\ge s^2/2`$.

Use the union of these distinguishing columns as needed, with a separate finite test for each kernel. If $M$ approximates that kernel entrywise to $`\eta`$, a repeated profile implies $`2r\sqrt\eta\ge s^2/2-\eta`$. Otherwise $`2^r`$ is at least the packing size. Consequently for small enough $`\eta`$,

```math
 r\ge \min\left\{\tfrac18\eta^{-1/4},
 (d-1)\left(\tfrac18\log_2(1/\eta)-1\right)\right\}. \qquad (2)
```

This proof allows arbitrary signs of the perturbation, provided the resulting table is nonnegative. For the linear control on the grid absorb $`\tau`$ and the rotation precision into $`\eta=\tau+C n^2 2^{-b}`$. At $`\tau=2^{-\Theta(b)}`$ and $`b/\log n\to\infty`$, (2) with $`d=n`$ gives the matching $`\Omega(nb)`$.

## The squared kernel inside the Choi response

For the parent's single segment take $`d=n-5`$ and use the prefix to prepare

```math
 w=(x,1,0,0,0,0)/\sqrt2 .
```

Choose suffix rotations with first six rows giving, in order, the inner product with $y$ on the first $d$ coordinates, two spare coordinates, the constant coordinate and two more spare coordinates. These orthonormal rows extend to a special orthogonal matrix for $`n\ge7`$. Thus the two three-vectors entering the form are $`u=(x^\mathsf T y,0,0)/\sqrt2`$ and $`v=(1,0,0)/\sqrt2`$. The response $`F(u,v)/4`$ is $`(x^\mathsf T y)^2/16`$.

For RANK's two successive segments cut **within the first segment**. Use $`w=(x,0,0,0,0,0)`$, and make the remaining first-segment product read out $`u=(x^\mathsf T y,0,0)`$ by using spare zeros for the other coordinates. Set the second segment to read out $`v=(1,0,0)`$ by one adjustable rotation in that segment. This gives $`(x^\mathsf T y)^2/4`$. Neither argument requires any relation between the columns selected for different pairs of rows.

After multiplying by 16 or 4, respectively, both snapped kernels have uniform error at most $`\eta=C n^2 2^{-b}`$ from the squared kernel. This follows from the bounded derivative of the fixed quartic on the two unit balls. They have entries at most two for large $n$. Equation (2) proves $`\Omega(nb)`$. In particular an exponentially small increase of the response floor of size $`2^{-\Omega(b)}`$ with comparably small uniform change would not remove this obstruction.

## What transfers from the PSD lower bound

[Fawzi, v1, Theorem 1](https://arxiv.org/pdf/1811.09649v1#page=2) concerns a full trace-one PSD body. The needed finite statement is [equation (4) and its proof in Section 3](https://arxiv.org/pdf/1811.09649v1#page=5). For $x,y$ ranging over sign vectors normalized by $`\sqrt d`$, the matrix

```math
 \tfrac23 d(x^\mathsf T y)^2+\tfrac13
```

has nonnegative rank $`\exp(\Omega(\sqrt d))`$. The proof uses precisely this shift, applying the Boolean noise operator to the finite factorization. A general lower bound on the full body alone would not suffice for a grid restriction.

Let $M$ be the scaled snapped table restricted to these signs. The error $`\Delta(x,y)=(x^\mathsf T y)^2-M(x,y)`$ has ordinary rank $`r_0=O(n^4)`$. Indeed the ideal kernel uses quadratic features. For the snapped single segment use the fourth tensor power of the actual prefix state, and for two segments use its second tensor power. These features work at the chosen complete-rotation cut. Also $`\|\Delta\|_{\max}\le\eta`$.

If $`r_0\gt0`$, choose an $`r_0`$-row basis with maximum absolute determinant on any fixed set of $`r_0`$ independent columns. Every row is a linear combination with coefficients of magnitude at most one by determinant replacement. For a term $`a(x)b(y)`$ of this expansion, $`|a|\le1`$ and $`|b|\le\eta`$, so

```math
 a(x)b(y)+\eta
 =\tfrac12(1+a(x))(\eta+b(y))
 +\tfrac12(1-a(x))(\eta-b(y)).
```

Hence $`\Delta+r_0\eta\mathbf1\mathbf1^\mathsf T`$ has nonnegative rank at most $`2r_0`$, also true for zero error. Since $`r_0\eta\le1/(2d)`$ eventually, add this correction to $M$, add the remaining constant up to shift $`1/(2d)`$, then multiply by $`2d/3`$. This recovers the finite Fawzi matrix with at most $`2r_0+1`$ extra nonnegative terms. Thus the snapped cut also has nonnegative rank $`\exp(\Omega(\sqrt d))`$. The packing proof supplies a separate dependence on precision even when $b$ outgrows this bound.

## Scope and checks

RANK confirmed use of (1)–(2) at the interior cut in its first of two segments. This blocks the specific logarithmic nonnegative rank claim for these readouts. General compatibility, other readouts, cuts inside angle encodings and the quantum lower bound are outside this transfer. Recipient uptake does not settle independent verification or priority.

- `python3.13 -B metrics/information-dec20/i20-synth-cones.py` tests 300368 matching-profile comparisons on dyadic values. NumPy also checks 1344 normalized sign pairs across three dimensions by constructing and snapping full rotations to 24-bit angle bins. It checks the scaling and shifted kernel numerically. The determinant argument above supplies the small rank bound.
- [Lean](i20-synth-cones.lean) verifies (1) with arbitrary finite factors and the scalar angle inequality. Run `lake env lean --trust=0 -DwarningAsError=true` on the absolute path in the project Mathlib environment. The packing, embedding and lift arguments are paper proofs.
