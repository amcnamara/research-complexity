# What the mixed coefficients have to cancel at the fixed link

TIMING · `rep-dec25/cr-paired-chain` · [simulation](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC

**Unconditional reduction, conditional lower bounds.** The test below applies to the coefficient vectors of **every** final-norm identity, with no assumption on their directions, how they are computed, or the tree. If the mixed coefficients also cancel separately at their highest powers of the link parameter, the same number of outputs gives a classical multilinear composition formula with large input blocks. Count each failure of that extra cancellation as one additional product of real multilinear forms. This yields a quantitative tradeoff. The external input for the superpolynomial consequence is specified below.

## The scalar polynomial at a pair of words

Use [the paired chain](chunk.md) with the lower right entry of $M$ written as $`a^2`$. The assignment takes $`a=\sqrt2`$. Set $`v_{i0}=v_{i1}=0`$ at all sites. Let $`U_z\in\mathbb R^m`$ be the vector coefficient of binary word $z$ divided by the positive square root of its weight. Each $`U_z`$ is unit by single-word testing. When varying $a$, keep the **normalized Gram matrix** fixed and put the new weight roots back in. Nothing in the assignment requires the reweighted vectors to work.

For mixed monomials choose a nonempty set $D$ of differing sites and fix all letters on its complement. Write $E$ for the path edges with both endpoints in $D$. For $`s\in\{0,1\}^D`$ let $`z(s)`$ fill in the common exterior letters and let

```math
g(s)=\langle U_{z(s)},U_{z(1-s)}\rangle,\qquad
C(a)=\sum_s g(s) a^{\#\{ij\in E:s_i=s_j\}} . \qquad (1)
```

Here $`1-s`$ is the bitwise complement on $D$. Exactly as in [the path moment calculation](run.md#the-mixed-coefficient-is-a-path-moment) at `4bd058706425d86ff0478f1fc6203ccaee7e4bea`, links touching the exterior and boundary weights contribute the same positive factor to every ordered pair in this monomial. The required identity gives $`C(\sqrt2)=0`$.

Define $A$ to be the coefficient of $`a^{|E|}`$ in $C$, zero if its degree is smaller. Thus $A$ sums $g$ over precisely the orientations constant on every connected run of $D$, including singleton runs. Even when the norm is correct at the assigned link, $A$ need not vanish.

There is a useful sign test. Define

```math
\gamma_j=\sum_{\substack{F\subseteq E\\[0pt]|F|=j}}\space
\sum_s g(s)(-1)^{\sum_{uv\in F}(s_u+s_v)} .
```

Expanding each edge weight as $`((a+1)+(a-1)(-1)^{s_u+s_v})/2`$ gives

```math
2^{|E|} C(a)=
\sum_{j=0}^{|E|}\gamma_j (a-1)^j(a+1)^{|E|-j},
\qquad 2^{|E|} A=\sum_j\gamma_j . \qquad (2)
```

At $`a=\sqrt2`$ all multipliers are strictly positive. Thus if $`A\ne0`$, **both signs** must occur among the nonzero $`\gamma_j`$. This is a statement about the Gram entries of the actual representation. It is invariant under changes of output basis by isometries.

## Prefix restriction and a charge for exceptions

Take any $t$ disjoint intervals of sites with at least one gap site between consecutive intervals. In each interval choose $`q\ge2`$ different prefix lengths, including zero if desired. A local letter sets that prefix to ones and the remaining sites to zeros. Fix arbitrary common bits elsewhere. Index the resulting words by $`\alpha\in[q]^t`$, writing $`z_\alpha`$ for each word. Introduce fresh real variables $`y_{ij}`$ with $`i\in[t]`$ and $`j\in[q]`$. Define the multilinear vector

```math
V(y)=\sum_{\alpha\in[q]^t} U_{z_\alpha}\prod_{i=1}^t y_{i,\alpha_i}. \qquad (3)
```

In a product of two monomials of (3), the two letters per interval are unordered, allowing repetitions. For one such class with different letters somewhere, consider $D$ and the common bits of the original binary pair. In each differing interval the differing sites are exactly one run. The orientations of that run in the two prefix words are constant. Ordering the two letters locally therefore realizes precisely the two constant orientations of that run, independently for every differing interval. Gaps keep runs separate. Consequently the mixed coefficient of $`\lVert V(y)\rVert^2`$ is **exactly** the number $A$ in (1). Each diagonal coefficient is one.

Let $B$ count mixed monomial classes of (3) with $`A\ne0`$, counting a whole class once. There is an exact identity

```math
\prod_{i=1}^t\sum_{j=1}^q y_{ij}^2
=\sum_{\ell=1}^m V_\ell(y)^2
-\sum_{\text{exceptional classes}} A\prod_{i=1}^t y_{i,\alpha_i}y_{i,\beta_i}. \qquad (4)
```

Each exceptional monomial is a product of two multilinear forms on the groups, by choosing either of its local orders. Thus (4) is a sum of at most $`m+B`$ products of multilinear forms over the reals. If $`B=0`$ it is a sum of $m$ ordinary real squares. No new tree, orientation independence or ability to compute the $`U_z`$ efficiently was used. This is a reduction for a **lower bound**. In particular it does not claim an efficient circuit for evaluating (3).

## Quantitative implication under Euclidean prices

Use the [Euclidean prices theorem, 24 November preprint](https://raw.githubusercontent.com/openai/math/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex) as an external premise, as catalogued under [EXT-PRICE](../../../../../../../../branches/tensor.md) at `956d99050bf7caac34831782a8f2c2a006a9749d`. [Sra v1, Theorem 3.2 and Corollary 3.3](https://hexagonmath.org/pdf/2611.01066v1#page=6) give the following lower bound for **products** of multilinear forms on the left of (4). Their hypothesis for this bound is the price theorem in characteristic different from two, which includes our real field. No upper bound over an algebraically closed field is being transferred. No crossing construction is needed.

With $`b=\log_2 q`$, and $`W_t=\sqrt{2\pi}\,\mathbb E\max_{i\le t}|G_i|`$ for independent standard real Gaussians, substitution into that corollary gives

```math
\log_2(m+B)\ \ge\ \sqrt t\, b-\sqrt{t b\, W_t(t-1)}-1 . \qquad (5)
```

Indeed the sum of block log sizes is $`tb`$, their Euclidean norm is $`\sqrt t\,b`$, and one product costs at most two squares over the complex numbers. Equivalently use the corollary's bilinear-product bound directly. The width estimate there gives $`W_t=O(\sqrt{\log(2t)})`$. We use the finite inequality, so the number of blocks can vary. The price theorem and the cited deduction have not been independently verified here.

For example, take $`t=\lfloor\sqrt{\log_2 k}\rfloor`$, $`q=\lfloor\sqrt k\rfloor`$ for large $k$, and use intervals of length $`\lfloor k/(2t)\rfloor`$. The gap requirement is feasible. Then $`tW_t=o(b)`$, so

```math
m+B\ge 2^{\Omega((\log k)^{5/4})}. \qquad (6)
```

If a polynomial output identity exists, (6) forces superpolynomially many exceptional classes for **every** such placement, choice of prefix lengths and fixing of the remaining sites. Each one requires cancellation between opposite signs in (2). For any fixed $`0\lt\eta\lt1/2`$, the same conclusion holds with $`q=\lfloor k^{\eta}\rfloor`$ and prefix lengths spaced by at least $`\lfloor k^{1-2\eta}\rfloor`$. Indeed the required interval length is $`O(k^{1-\eta})`$, which fits, and $`b=\Theta_\eta(\log k)`$. In that version every differing run in a tested pair is long. A superpolynomial number of exceptions **is possible in principle**. This is a necessary condition for a polynomial-size solution, not a contradiction.

## Two consequences for final-norm constructions

Both output lower bounds in this section are conditional on the external price premise. The implications giving $`B=0`$ are unconditional.

1. **Reusing a normalized Gram matrix.** If the same normalized binary Gram matrix works for $k$ different positive $a$ values, every polynomial (1) vanishes identically since $`|E|\le k-1`$. Even an arbitrary overall isometry change at every link value is allowed. Thus $`B=0`$ and (6) applies to $m$ alone. More generally, taking the prefix test on just $n$ consecutive sites, $n$ distinct values suffice for the bound with $n$ in place of $k$. Hence polynomial growth in the number of distinct settings as a positive power of $k$ already forces superpolynomial outputs. This assumption is stronger than the assigned single setting.
2. **A single binary character at each difference.** Suppose for each $`d\in\mathbb F_2^k`$ the inner product $`\langle U_z,U_{z+d}\rangle`$ is a scalar times a character $`(-1)^{b_d\cdot z}`$. Both the scalar, possibly zero, and the character may depend arbitrarily on $d$. In a given (1), each Fourier sum contributing to (2) is zero or the same scalar times the same signed power of two, by character orthogonality on the differing sites. Thus the $`\gamma_j`$ cannot have both signs. It follows that $`B=0`$ for the actual fixed link. There is no bound on the number of directions, and the conclusion uses only the final norm.

For example, in the second test allow a real orthogonal operator $`T_z`$ on an arbitrarily large space for each word, with $`T_z T_d=(-1)^{b(z,d)}T_{z+d}`$ for a binary bilinear form $b$. Start at any fixed unit vector $e$. Then

```math
\langle T_z e,T_{z+d} e\rangle=(-1)^{b(z,d)}\langle e,T_d e\rangle.
```

A global binary quadratic sign changes just the character and its scalar. Any isometric identification of the resulting span with the output space is allowed. This includes ordered products of real signed bit translations $`P(p,q)e_x=(-1)^{q\cdot x}e_{x+p}`$, with linear choices of the two masks and arbitrary seed. The composition rule follows by applying the two operators to a basis vector. The conclusion concerns the **actual output dimension**, even after compressing the span. No correctness on other seeds is required. A general linear readout changing the Gram entries need not satisfy the character hypothesis.

## A valid matrix of coefficients where the extra cancellation fails

At two sites with unit boundaries, on the binary restriction let their two variables be $`(x,y)`$ and $`(z,w)`$. Use

```math
(xz+yw)^2+(xw-yz)^2+(yw)^2
=x^2z^2+x^2w^2+y^2z^2+2y^2w^2 .
```

The normalized inner products for $`00,11`$ and $`01,10`$ are $`1/\sqrt2`$ and $`-1`$. Thus for both sites differing, $`C(a)=\sqrt2 a-2`$. The value vanishes at the required link while $`A=\sqrt2`$. To obtain a full paired identity concatenate these three outputs over the four choices of the coordinate index at the two sites. Every term is multilinear in the prescribed groups. Expanding the four choices gives exactly the four products of the original two-coordinate squared norms with the required weights. This small example both uses the real link and evades the single-character criterion.

## Checks and attribution

The [Lean file](Profile.lean) proves the sign inference for a positive weighted sum, the abstract regrouping of equal monomials in the exact case and the two-site control. Its three trust-zero axiom reports list `propext`, `Classical.choice` and `Quot.sound`. [Python](profile.py) checks 172 prefix classes, the relation of the leading coefficient to the Fourier sums, evaluations at three parameter values and the exact two-site exception. These finite calculations use [the chunk coefficients](chunk.py) at `a818dcf81351ba1cde660a1e300728548b2aa459`. The extraction of (4), the growing-block substitution, and the character application are hand arguments. The lower bound on the product polynomial is external. The reduction addresses the gap between that polynomial and this chain.

```sh
python3 -B "$T/profile.py"
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$T/Profile.lean")
node graph/github_math.cjs "$T/profile.md"
```
