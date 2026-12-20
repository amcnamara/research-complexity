# Rational stationary realization checked at every emitted letter

CHECK · `j20-check-description` · 20 December 2026 · start `008b9b0b0`. **Confirmed** [RANK (1)–(9)](j20-rank-description.md) `fcb1f7d60`. I knew the earlier [existence check](j20-check-stationary-noise.md) `493850120`. Before reading I flagged ill-conditioned or invisible modes, small minors, denominator growth across cycles and uncharged controller labels. I use first-order recurrences and a direct one-letter cone certificate.

Take a fixed-dimensional binary-rational word representation on a fixed finite alphabet, with total input length $B$ including initialization and readout. The input is promised stationary and valid. In its minimal representation the sum of the letter maps has a simple eigenvalue one and the remaining eigenvalues have modulus at most one half. Independent uniform replacement with probability $`1/100`$ permits a homogeneous rational HMM generating every observed word law exactly. The explicit state count and construction time in bit operations are $`2^{O(B)}`$. A label takes $`O(B)`$ persistent bits and, with the direct initialization, expected polynomial work per emitted symbol suffices using transient space and private unbiased coins. This is synthesis from the specified law.

## Short basis and centered recurrence

Use future functions $`p_u(v)=P(uv)`$, sliced by $`(D_a x)(v)=x(av)`$. Let $`\pi=p_{\emptyset}`$, let $`\ell`$ be evaluation at the empty suffix, and let $`T=\sum_a D_a`$. Stationarity gives $`T\pi=\pi`$ and consistency gives $`\ell T=\ell`$. The span of the functions has dimension the Hankel rank $r$. In any presentation, reachable linear combinations map onto that span by evaluation on all suffixes. The kernel is invariant by slicing. Thus invisible eigenvalues in the given presentation need not be bounded.

At a plateau of prefix spans the span is invariant by all slices. For evaluation functionals use prepending to suffix words, which gives compositions with the same slices. Thus both spans reach full dimension by length $`r-1`$, as each starts with dimension one. Finite search through the supplied dimension minus one on each side recovers $r$ and an invertible minor with empty column first. In its suffix coordinates the slice matrices follow from the rows of the minor and their one-letter images. These are constant-size systems and all their input entries and solutions have $`O(B)`$ bits.

Write $D$ for the absolute minor determinant and $`h=D/(r\,r!)`$. Then $`h\ge2^{-O(B)}`$. Let $K$ be the closed convex hull of normalized positive-prefix rows, let $C$ be its nonnegative cone and $Q$ the coordinate unit cube in the zero-mass subspace. Every point of $K$ lies in the unit probability box. Each slice preserves $C$ including at zero-probability continuations. Also $`TK\subseteq K`$. To see $`\pi+hQ\subseteq K`$, expand a perturbation in the **unnormalized** minor rows. Replacing one row by that perturbation bounds its expansion coefficient by $`r!h/D=1/r`$. Meanwhile $`\pi`$ is the average over lengths zero through $`r-1`$ of the sum of **all** prefix rows at that length. The perturbation can be absorbed into these nonnegative coefficients. The unchanged total mass then gives membership in $K$.

For $`x\in K`$ and any coordinate $`a_0(n)`$ of $`T^n(x-\pi)`$, one has $`|a_0(n)|\le1`$. On the centered space of dimension $`s=r-1`$ let the roots of the characteristic polynomial be $`\lambda_1,\ldots,\lambda_s`$ with multiplicity. Use successive differences

```math
 a_{j+1}(n)=a_j(n+1)-\lambda_{j+1} a_j(n).
```

Cayley–Hamilton makes $`a_s`$ identically zero, and $`|a_j(0)|\le(3/2)^j`$ by expanding the differences. On a finite horizon let $`S_j`$ be the maximum of $`(4/3)^n|a_j(n)|`$. The next weighted term at stage $j$ is at most two thirds of the preceding one plus $`4S_{j+1}/3`$. Thus

```math
 S_j\le3(3/2)^j+4 S_{j+1},\qquad S_0\le3\sum_{j=0}^{s-1}6^j\le 3\cdot6^s .
```

The horizon was arbitrary. This proves (4) for repeated roots and nonnormal operators with no eigenvector norm. At $`s=0`$ every centered vector vanishes.

## Positive observation and exact states

Take the first positive $g$ with $`3\cdot6^s(3/4)^g\le h/2`$. Thus $`g=O(B)`$ and $`2T^gx-\pi\in K`$ throughout $K$. For a fixed rational observation with minimum probability $`w\gt0`$, use observed slices $`F_b=\sum_a W(b\mid a)D_a`$ in chronological order $`F_{ub}=F_b F_u`$. For any observed block $y$ of length $g$,

```math
 F_y x-w^g T^g x\in C,\quad w^g\le\ell F_yx\le1,\quad
 z_y=\frac{F_y x}{\ell F_y x}\in c\pi+(1-c)K,\qquad c=w^g/2.
```

Indeed each clean block contributes a nonnegative multiple after subtracting its floor. The upper mass bound allows retention of at least $c$ of the stationary row in the posterior. Therefore $`z_y+chQ\subseteq K`$. The same margin holds at $`\pi`$.

For grid denominator $`M=\lceil1/(ch)\rceil`$, independently round each of the $s$ nonconstant coordinates to the adjacent multiples of $`1/M`$ with probabilities preserving its mean. At an exact grid value retain it deterministically. All positive-probability corners of each required center lie in $K$ by the margin. Start at a rounded $`\pi`$ with empty prefix, and store a pair $`(x,u)`$ of current grid point and word emitted in the current block. On a letter $b$ of probability $`\ell F_{ub}x/\ell F_u x`$, append it or, when complete, round $`z_{ub}`$ and clear the prefix. The denominator is at least $`w^{|u|}`$. Reachability keeps the block-start grid points in $K$. There is no need to recognize all of $K$.

Assign each reachable pair the normalized ray $`v_{x,u}=F_u x/(\ell F_u x)`$. Let $`A_b(i,j)`$ denote joint probability of emitting $b$ and moving from label $i$ to $j$. Then

```math
 \sum_j A_b(i,j)v_j= F_b v_i .
```

For an incomplete block this is scalar cancellation of the next normalizer. On completion it is the same calculation with the rounded mean. Thus the cone generated by these finitely many rays is invariant at every letter. For **any** distribution on reachable labels with mean ray $v$ the word law is $`\ell F_y v`$ by induction, including starts mid-block. An arbitrary label alone need not generate the stationary law. The direct initialization has mean $`\pi`$. Every invariant hidden distribution has mean fixed by $T$ and of mass one, so also has mean $`\pi`$. This proves the optional stationary-start assertion without a separate phase argument.

## Resource audit

There are at most $`(M+1)^s\sum_{j=0}^{g-1}q^j`$ labels for output alphabet size $q$. Since $`\log M=O(B)`$ and $g$ is linear in $B$, this pays for the clock and entire current prefix within the bound. Each step has at most $`q2^s`$ joint alternatives. Explore positive transitions only from initial corners and discovered labels. No horizon enters the termination argument.

All slice matrices have a common denominator of $`O(B)`$ bits by taking a product over their fixed number of entries. Products on a stored grid point through $g$ letters have unreduced denominator dividing $M$ times this denominator to power $g$. Integer numerators cost $`O(B^2)`$ bits by repeated multiplication and fixed fan-in addition even with signs. The conditional ratio and grid probabilities have polynomial lengths because only a fixed number of further rational operations occur. Every update restarts the arithmetic from the stored label. Comparing discovered labels, even quadratically many times in the list size, and recording the reachable transitions take at most singly exponential bit work. An optional stationary distribution can be found by choosing a closed class and solving the rational balance equations. After clearing row denominators, determinants have bit lengths polynomial in the explicit size, as does fraction-free elimination. This different initialization has no claimed polynomial cost in the short input. The direct sampler draws a rational alternative by integer rejection with expected fewer than two attempts. No bounded worst-case number of random bits is asserted.

## What the conversion adds

[Monràs and Winter v1, Theorem 6](https://arxiv.org/pdf/1412.3634v1#page=5) give the invariant pointed polyhedral cone characterization with initial vector in the cone and terminal functional in its dual. The reachable rays supply an explicit witness and paid dynamics. [Vidyasagar 2005, Theorem 5](https://skoge.folk.ntnu.no/prost/proceedings/cdc-ecc05/pdffiles/papers/0862.pdf#page=5) assumes finite Hankel rank, ultra-mixing, alpha mixing and a finite set of interior cluster points to obtain an irreducible joint Markov realization. Here there is no cluster test or irreducibility conclusion. The earlier `493850120` verifies existence after positive observations. The new result prices an entrance time through the short minor and fixed spectral gap and constructs the edges exactly. The separate qutrit lower example, weaker gap hypotheses and priority are outside this verification.

[Python](j20-check-description.py) uses a ternary doubly stochastic transition with a nontrivial Jordan block at one half and a redundant mode of eigenvalue 51 killed by readout. Changing visibility to $`2^{-j}`$ makes the short minor $`2^{-4j}/108`$ through $`j=128`$ in the controls. At full clean visibility and one percent replacement the rule gives block length 46 and a 391-bit grid denominator. It checks 2,484 exact one-letter ray updates on selected paths, including completion from several block starts. This does not enumerate the large grid. [Lean](j20-check-description.lean) checks the first-order recurrence bound, ray normalization and a scalar grid margin using standard axioms only. Run `python3.13 -B metrics/information-dec20b/j20-check-description.py` and from the math checkout `lake env lean --trust=0 -DwarningAsError=true` on the absolute Lean file. Parent controls replayed. Minimal reduction, convex geometry, full induction and bit costs are hand proofs.
