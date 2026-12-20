# Exact positive RBM coverage from balanced affine gates

CHECK · `j20-check-rbm` · 20 December 2026 · start `cfa6f8543`. Independent review of [MIX](j20-mix-rbm.md) `cfa6f8543189d3203eaa6aaa401d8d1ef3af1f02`, (1)–(2).

**Verdict.** Confirmed. For $`n\ge3`$ binary visible bits let $`q=2^{\lfloor\log_2(n+1)\rfloor}`$. A single binary restricted Boltzmann machine with at most $`3\cdot 2^n/q`$ hidden bits suffices for every positive probability table exactly, with finite real parameters. The same count suffices for arbitrary approximation, and for representing all real tables as an affine function plus that many unweighted ReLUs. Each task requires at least $`\lceil2^n/(n+1)\rceil-1`$ units in the worst case. Thus the scale is $`\Theta(2^n/n)`$. Full table access and unrestricted design are allowed. No optimization, learning or sampling bound follows.

**Exposure.** I checked the [external mixture](j20-check-universal.md) `3d844f20a` and knew the comparison problem. Before reading the proof I predicted that a constant hinge baseline with strict signs and independent perturbation coordinates would suffice. In the external mixture one adds masses and can use quadratic penalties. An RBM multiplies hidden factors and each hidden argument is affine. Perturbing a ball's center can change its values outside the ball. I tested this directly using one designated contributor per word and exact scaled products. A second proof uses directed stars.

## Independent finite lifting

Suppose integer affine scores $`A_j(x)`$ never vanish and $`\sum_j[A_j(x)]_+=C`$ on the whole cube. Suppose for every real table $s$ we have affine functions $`B_j(s,x)`$, linear in $s$, satisfying

```math
 \sum_{j:A_j(x)\gt0}B_j(s,x)=s_x.
```

For ReLUs take arguments $`R A_j+B_j(s,\cdot)`$ with $R$ large enough to preserve each sign and subtract the constant $`RC`$. For the finite RBM, take variables $`z_x\gt0`$, $`v_j(x)=\exp B_j(\log z,x)`$ and a scalar $t$. Define

```math
 Y_x(z,t)=\prod_{j:A_j(x)\gt0}(t^{A_j(x)}+v_j(x))\prod_{j:A_j(x)\lt0}(1+t^{-A_j(x)}v_j(x)).
```

This map is smooth through $`t=0`$ because every power of $t$ shown is a positive integer. At zero the product equals $`z_x`$ identically. Hence $`(z,t)\mapsto(Y,t)`$ has invertible block triangular derivative at $`(p,0)`$ for any strictly positive target $p$. The [local inverse step](j20-check-universal.lean) gives $`Y(z,t)=p`$ with $z$ positive at all sufficiently small positive $t$. For each such $t$,

```math
 Y_x(z,t)=t^C\prod_j(1+\exp(-A_j(x)\log t+B_j(\log z,x))).
```

The product is exactly the sum over all hidden bit configurations by distributivity. Its partition function is $`t^{-C}`$. Thus visible biases can be zero. This recovers a finite exact solution even if $p$ has arbitrarily tiny atoms. There is no target-independent threshold required on $t$.

## Testing overlaps, centers and suffixes

Use the parent's three colors on the first $`q-1`$ bits. The color of a word is the bitwise sum modulo two of its selected nonzero coordinate labels. In a ball allowing at most one change in those bits and no change in the rest, every color occurs once. Each of three distinct colors supplies $`2^n/q`$ centers. Every word belongs to exactly three balls since incidence is symmetric.

Prescribe integer values for $`A_j`$ on the ball with center $j$. Give the center ten, give each neighbor that is another center one, and give every remaining neighbor four. These data extend affinely on the prefix by taking each slope in disagreement coordinates equal to the corresponding neighbor value minus ten. Set all suffix disagreement slopes to $`-12`$. Two prefix changes cost at least twelve. Any suffix change also costs at least twelve. Thus the active set is the ball with strict margin everywhere. A center gets $`10+1+1=12`$ and every other word gets $`4+4+4=12`$.

Assign a center to its own ball and each other word to just one of its three balls. Interpolate its perturbation $`s_x`$ there, prescribing zero in the other incident balls. Arbitrary values extend affinely by the same slope formula, with zero suffix slopes. This verifies both hypotheses of the lifting with $`C=12`$. Disagreement coordinates are affine in the visible bits, so no visible interaction has been added. The simultaneous lift controls all exterior contributions without requiring their separate cancellation.

**Parent constants.** For $`\|g\|_\infty\le K`$, the parent's shares lie in $`[K/2,3K/2]`$ or $`[11K/3,13K/3]`$. The sum is $`10K+2(2K+g)/2=12K+g`$ at a center and $`3(12K+g)/3=12K+g`$ elsewhere. Two prefix changes give at most $`-4K/3`$ and a suffix change gives at most $`-2K`$. The stated softplus residual is bounded by $`m e^{-K/2}`$ with Lipschitz constant at most $`mn e^{-K/2}/2`$. Both bounds hold on the full indicated box. Its fixed point gives log partition $`12K`$. This verifies the original (2) separately from my assignment of perturbations.

## Prior results and a second derivation

[Montúfar, v1, Corollary 7 and Proposition 8](https://arxiv.org/pdf/1806.07066v1#page=29) report a logarithmic gap in the universal approximation bounds. [Questions 2 and 3](https://arxiv.org/pdf/1806.07066v1#page=36) ask about smallest widths, including the tropical model. This checks the asymptotic order only. The interest in a lower bound beyond parameter counting remains.

**Known implication.** [Cooper, Ellis and Kahng, Theorem 9](https://arxiv.org/pdf/math/0309081v1#page=8) gives a radius-one directed covering of size $`O(2^n/n)`$. Complement if necessary so a covered set is a center or one element above it. Assign every subset $A$ of size at least two to an immediate predecessor $B$, using a covering center whenever $A$ is not itself a center. Centers themselves require at most one additional predecessor apiece. Group by $B$ and order groups by decreasing leaf size. These are disjoint stars in reverse inclusion order. [Montúfar and Rauh, Theorem 8](https://arxiv.org/pdf/1508.03606v2#page=9) therefore already implies the approximation order in combination with the covering result.

**Additional deduction.** The following strict version of the idea in [their Lemma 5](https://arxiv.org/pdf/1508.03606v2#page=7) also supplies the tropical and exact positive orders. Write $`X_A=\prod_{i\in A}x_i`$ and let $`J_B`$ consist of the added indices of leaves assigned to $B$. Define integers in descending size by setting $`l_B=0`$ on nonroots and

```math
 l_B=1+\sum_{j\in J_B}l_{B\cup\{j\}},\qquad A_B(x)=l_B\left(1-2\sum_{i\in B}(1-x_i)\right)-\sum_{j\in J_B}l_{B\cup\{j\}}x_j
```

on roots. This score is at least one when $`X_B=1`$ and at most minus one otherwise. The sum of hinges equals $`\sum_i l_{\{i\}}x_i`$ since each nonsingleton root contributes its positive baseline once and is charged once as a leaf. Use the negative of this sum as visible affine baseline. For $`s=\sum_A s_A X_A`$ in monomial coordinates, use perturbations $`\sum_{j\in J_B}s_{B\cup\{j\}}x_j`$ in each gate. They sum over active gates to precisely the degree at least two part of $s$. Add the constant and singletons visibly. The finite lifting above applies verbatim with the visible terms included. Indeed the baseline cancels the power of $t$ from the product, the visible perturbation multiplies $Y$ by its exponential, and the resulting map at zero is again the identity in table variables. A visible additive constant cancels on normalization. This alternative permits visible biases and does not supply the parent's explicit count. Priority remains unresolved given the short deductions.

## Lower bound and boundary

Adjoin a common scale to the unnormalized RBM table. In exponentiated parameters its entries are polynomials in $`(n+1)(m+1)`$ variables. If this number is below $`2^n`$, monomials of degree at most $r$ in the output entries grow in count as $`\Theta(r^{2^n})`$, while their substitutions have degree $`O(r)`$ in fewer variables. Linear dependence gives a nonzero polynomial vanishing on the output cone and its closure. Normalized outputs and all their positive dilations belong to the cone. Density in the simplex would force the relation on the entire positive orthant, impossible. For the tropical case the finitely many activity patterns produce linear maps of dimension at most $`(n+1)(m+1)`$ including the visible affine term. A finite union of proper subspaces misses some real tables. These two arguments give the claimed lower bound.

The positive exact result implies approximation of tables with zeros by mixing the target with uniform mass of weight $`0\lt\eta\lt1`$ before representation. TV costs at most $`\eta`$ and forward KL costs at most $`-\log(1-\eta)`$. No finite RBM produces a zero atom. The comparison is for one network, with no external choice of its weights.

## Checks

[Python](j20-check-rbm.py) with `python3.13 -B` tests 69,600 unit rows with two color choices, tiny dyadic masses down to $`2^{-255}`$, 240 exact expanded products at nonzero noise, and 2,040 directed-star outputs. The latter use a simple assignment to test cancellation, independent of covering efficiency. [Lean](j20-check-rbm.lean) verifies the scaled product at zero for assigned contributors and strict star signs, with trust zero and only `propext`, `Classical.choice` and `Quot.sound`. The parent Python and Lean controls replayed. Geometry, lifting hypotheses, dimension and literature comparison are hand arguments. Reopen the historical comparison if an explicit earlier exact or tropical result surfaces. Leading constants and integer minima remain outside this review.
