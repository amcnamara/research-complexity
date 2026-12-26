# Surplus transition · evidence and handback

[All counts](boundary.md) · [Tight projections](tight.md) · [Sharp comparison on maps](maps.md) · [Register](../../../../../../OBLIGATIONS.md)

**Decision.** The loss at $`d^2=3n\log n`$ is avoidable. Equation (1) gives $`T_F=\Theta(n^2 m I(d,n))`$ uniformly in $`m\gt n`$. Equation (7) restores **every** normalized tight marginal for $`\sqrt{n\log n}\le d\le n/300`$, covering every fixed $`c\gt3`$ at $`d^2\sim c n\log n`$. These are constructive lower witnesses for the full family of refinements, independent of a chosen proof. Both have rational versions at their specified deterministic endpoints.

Equation (12) gives the asymptotic constant on maps through $`m=2n+O(\sqrt n)`$ from below, starting at $`d\ge\sqrt{n\log n}`$. Averaging the endpoint uses exact real coefficients. Within the range of (7) the sharp result also holds with tight projections. At $`m=2n`$ this gives the leading map constant $`\sqrt\pi`$ at scale $`n^{5/2}`$ and leaves at most a factor $`5/4+o(1)`$ on the full functional cube. All lower bounds also apply without functionality. The upper bounds in (1) and (12) require functionality. No plain matching upper, general simulation or ordinary search bound follows.

## Prior work and scope of the change

* Starting revision `210bb74b339cde840f7b79c0be2143c4b821830e`. The [surplus extension](../ge-surplus/proof.md) at `fee87b8599904f2a4d16103e0f111a156913c96f` and [range argument](../ge-surplus-range/range.md) at `5777f0b2b3c39b223da161056dcde780b5f837d1` identify the centered measure. Retaining each **single deletion** at that measure is obstructed for $`d\gg\sqrt n`$. The [flexible extension](../ge-surplus-flexible/flexible.md) at `cc2b75f3f2df6cbfc9886318f70ff90d702f2218` retains **tight** projections but its two-order argument (5)–(6), (10), (12) pays an error involving $`\exp(d^2/(6n))/d`$. Here the exact second derivative in (4) has no interior term. The approximation for tight projections is performed on the entire integrand using many centered orders and simultaneous pair estimates. The averaging argument uses the previous variance-three Gaussian identity with a rescaled parameter. The all-count theorem is independent of either earlier surplus asymptotic.
* [Potechin and Zhang, ICALP 2024](https://doi.org/10.4230/LIPIcs.ICALP.2024.117), published 2 July 2024, §4 question 1 asks for the effect of surplus and functionality. [Tripodo, Hexagon 2611.01187v1](https://hexagonmath.org/pdf/2611.01187v1), 27 November 2026, Proposition 14 and Lemma 15 already give the upper and the matching-supported lower $`mI(d,n)`$. Corollary 16 already gives the polynomial criterion for comparable row and hole counts and the order above two by any fixed ratio. The [deposit](https://hexagonmath.org/2611.01187v1) reports a Lean companion. This is a preprint. We did not audit that companion. The comparison here strengthens the lower estimate through the window and matches the functional order at every surplus.
* [Carlen, Lieb and Loss, Theorem 1.1](https://arxiv.org/abs/math/0508096v1), preprint 4 August 2005, published 2006, and [Roos, Theorem 1.2 (19)](https://arxiv.org/pdf/1906.06176v2#page=7), version 10 May 2020, [journal](https://doi.org/10.1080/03081087.2024.2436061), are established permanent estimates. The [subset proof](../ge-surplus-range/rate.md) applies also to the two-row kernels by convolution, as needed for (11). The standard Gaussian and binomial limiting calculations in (12) concern the sharp comparison only.
* Searches of the shared program and semantic indexes used pigeonhole surplus, coefficient size, shifted permanents and interpolation. The local scholar snapshot reports S2AG CS of 10 November 2026, July 2026 Crossref links and arXiv metadata through 25 December. The query for arXiv 2205.03577 returned one S2AG citing record on unary Sherali–Adams. The proceedings DOI did not resolve in that shard. We revisited the primary texts and searched online for subsequent total coefficient bounds. See also the [earlier citation coverage](../ge-surplus/verification.md). This is partial coverage. Priority remains open.

The boundary argument and direct tests were delivered at `2422111e1b38ffc1406b4b0c6c7e0deeac3940b4`. The tight projection theorem and small polynomial tests were delivered at `99720fcff940a336db9346c1bdfaf8d974a2ff46`.

## Rational cost for the corrected witness

Equation (6) already evaluates a single atom of the unrestricted witness. For (8) at $`a=d/m`$ take any word with occupancy counts $c$. Expand the powers of $`M=n^{-1}\sum_\ell f(\ell)^2-v^2`$ and $`E=2v^2-n^{-1}\sum_\ell f(\ell)^2`$. Use

```math
e_{n-k}(h)=\sum_{i=0}^{n-k}\binom{n-i}{k}e_i(f)(-v)^{n-k-i},\qquad
\int_0^a d(1-w)^{d-1}w^k\,dw
=\sum_{j=0}^{d-1}d(-1)^j\binom{d-1}j\frac{a^{j+k+1}}{j+k+1}.
```

The first identity expands the centered coordinates and counts placements of the mean terms. For $`s=m-i-2l`$, the symmetric evaluation of $`e_i(f)(\sum_j f(j)^2)^l v^s`$ on the word is

```math
\frac{l!s!}{m!n^s}[X^iY^l]\prod_{j=1}^n\left(
\sum_{\substack{u=0,1\\[0pt]z\ge0\\[0pt]u+2z\le c_j}}
(c_j)_{u+2z} X^u\frac{Y^z}{z!}\right) . \qquad (17)
```

Here $`(c)_k`$ is the falling factorial. Each hole receives either zero or one elementary slot and any number of labeled pairs. The choice of ordered rows at the hole gives the falling factorial. The multinomial for the pair labels gives $`l!`$ and the denominators $`z!`$. The remaining $s$ slots carry means. This proves (17). Truncated bivariate multiplication and the displayed finite sums take polynomial bit time per atom. For example a common denominator dividing $`(m!)^2 n^{m+K}m^m`$ suffices after summation. The pair multinomials are integral and $`j+k+1\le m`$. Powers, counts, factorials and the number of expanded choices in (17) give $`O(m\log m)`$ bits per weight. This is a compact evaluation rule. Listing every atom still requires $`n^m`$ entries.

## Reproduction

Use the repository Lean 4.19.0 pin and compiled Mathlib revision `c44e0c8ee63ca166450922a373c7409c5d26b00b`. From the repository root,

```sh
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-surplus-transition
python3 -B "$d/boundary.py"
python3 -B "$d/projection.py"
python3 -B "$d/blocks.py"
python3 -B "$d/evaluation.py"
python3 -B "$d/window.py"
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/Boundary.lean")
```

[Boundary tests](boundary.py) compute (6) on every word, verify mass and (3), sum over the allowed words, and compare exactly with the two-slot deletion formula (4). Row and hole permutations fix one collision and outside-row permutations allow sorted masks. Empty masks have zero mass. Empty rows and within-row pairs vanish by support. Selected outputs are unnormalized.

| Holes | Surplus | Maps | Box representatives | Mass | Peak |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | $`3/4`$ | $`3/4`$ |
| 2 | 6 | 256 | 84 | $`37/256`$ | $`33/1024`$ |
| 3 | 2 | 243 | 120 | $`2853/3125`$ | $`168/3125`$ |
| 3 | 3 | 729 | 330 | $`21/32`$ | $`17/432`$ |
| 3 | 4 | 2187 | 792 | $`1/2`$ | $`5/144`$ |
| 4 | 4 | 65536 | 54264 | $`163/256`$ | $`305/16384`$ |

[Projection tests](projection.py) use ordinary monomial coefficients and exact rational arithmetic. They compare the decomposed integrals to (6), check total mass and all held tight count vectors by summing out deleted rows, and enumerate all collision mask multisets. These small cases **choose** $p$ to test the algebra outside the asymptotic range. Large finite peaks here are no evidence of uniform small-board improvement.

| Holes | Surplus | $p$ | Box representatives | Peak divided by $`\beta`$ |
|---|---|---|---|---|
| 2 | 4 | 1 | 35 | 4.012 |
| 3 | 6 | 2 | 3432 | 9.069 |
| 3 | 8 | 2 | 11440 | 18.460 |
| 4 | 6 | 2 | 490314 | 8.854 |

[Count evaluation](evaluation.py) matches (17) to this monomial expansion on all 426 test count vectors. At $`n=32`$, $`d=64`$, $`p=5`$ a sample reduced weight uses 331 numerator and 745 denominator bits.

[Block tests](blocks.py) use Gaussian integers at $`w=\mathrm i/2`$ with scaled columns. They contract all labeled slots exactly and verify the independent-row pair identities, the conditioning bound and convolution estimates on 113 arrays, including complementary rows and a single reversed row. The complex test checks the underlying inequalities at that parameter, outside the small circle used asymptotically. For $`n=2^{30}`$ and $`d=300000`$ the arithmetic of (9) and the geometric tail give error below $`2^{-1600}\beta`$ at $`a=d/m`$. This last check evaluates the bound without enumerating that instance.

[Window diagnostics](window.py) compare the truncated normal average to (13) for $`d=n`$ and $`d=n\pm\sqrt n`$. On the common outside set of size $`\min(n,\lfloor m/2\rfloor)`$ containing the collision hole they use (4). At $`n=d=262144`$ the numerical mass is $`0.500401`$ against $`F'=1/2`$, while that column divided by $`r_0\beta`$ in modulus is about $`1.456`$. At $`n=262144`$ and $`d=262656`$ the numerical mass is $`0.147349`$ against $`F'=0.239857`$. The slowly diverging cutoff can leave substantial finite discrepancies. The script uses two Simpson grids. Their agreement is a diagnostic, with no certified enclosure or maximization over columns.

[Lean checks](Boundary.lean) verify `Transition.boundary` for the integral of $`(z-s)g(s)`$ up to an affine limit $`a+cz`$ with $g$ continuous and differentiable at the limit. For (4) take $`z=f(j)`$, $`c=r/n`$ and absorb the other slots and density power into $g$. The declarations `row` and `half` give (5) and (14). The declarations `circle`, `defect` and `decay` check the scalar quadratic in (10), the penalty trade in (11) and the decay for small $Y$ with $`80p\le d`$. All six printed only `propext`, `Classical.choice` and `Quot.sound`. Polarization, permanent and convolution applications, the polynomial correction, and the uniform asymptotics including (12) remain hand arguments. No independent review is claimed.

**Next decision.** Review (1) separately from (7). A useful adverse test for (7) is a block with a nearly constant exceptional sign and large $v$ bias, tracking the pins inside the complex estimate. For (12) check cancellation of the unpinned terms when the surplus is a positive fraction of $n$. Further work could address the full-cube leading constant by pricing the within-row contribution, or the tight-marginal question beyond the proven fraction.
