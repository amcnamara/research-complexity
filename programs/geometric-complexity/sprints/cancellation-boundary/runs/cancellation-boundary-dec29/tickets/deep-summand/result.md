# When a small lift still needs deep maxima

**Decision for BRIDGE.** A small rational lift does not imply shallow maximum depth for the specified summand. This remains false on a fixed matching dictionary with two cheap ordinary lifts, after a full squared-register step, and even after arbitrary surjective restrictions losing a logarithmic number of bits with a fixed terminal selector. On the other hand, a cheap summand inside a translated cone of binary correlations with the apex present can always be reduced to a point by one carefully chosen flag face. The size of the deleted block in that conclusion depends on the **inequality count**, which resolves the apparent conflict with the surviving examples.

The [checked FACE result](../../results/check-depth.json) concerns the negative term of a correlation pair with a small positive lift. My counterexamples price a possible depth conversion. They give no such cheap pair for correlation. The earlier [matching control](../signed-control/control.md) at ae677341eb9e092af2cb086af7c35bee166b5ec8 priced the matching network separately. The small matching here needs no primitive.

## Which quantifier is tested?

| Test on the same prices | Result | Limitation |
|---|---|---|
| [Matching segment](depth.md) | With $2p+O(1)$ inequalities per term, depth $`\Theta(p/\log p)`$ at polynomial comparison budget. The lower bound allows polynomially many final alternatives and unit error on signed integer prices of $O(p)$ bits. | Their difference has depth one. The depth charge on the two terms disappears if the common polygon is removed. |
| [Binary sums](register.md) | $`2p+O(\log K)`$ inequalities keep the deep shadow through every one of $`K^j`$ canonical normal choices on the given register. A polynomial sum handles unannounced registers. | A linear change of the discrepancy penalty can erase that shadow on the identical target face. |
| [Three lists](register.md#every-normal-at-a-counted-price) | $`2p+2+3\cdot2^\ell`$ inequalities suffice for all normals and chains with prescribed final selector and $\ell$ deleted bits. The pyramid below also makes the addition full dimensional and indecomposable. | Exponential in the total deletion count. |
| [Flag and copies](flag.md) | Under (3), $`b\lt(3/2)^d`$ forces a point by deleting $d+1$ bits. With just the quadratic tests one may use $d$ copies per terminal bit. | The second condition of (3) matters for the displayed flag tests, even on positive semidefinite outputs. |
| [Grid contacts](grid.md) | If $L$ quadratic sign tests identify a common winner per sign pattern on the specified grid, a first register of $O(\log(2n)+\log(L+1))$ bits reduces the addition to the quadratic tests. This includes polynomial contact lists on separate factors. | A value formula without any contact information is insufficient for this step. |
| [Shifted cuts](shifts.md) | A single polynomial lift survives all dominant internal penalties and the indicated perturbations, even through successive contractions. A different normal of magnitude at most three exposes a point on it. Both behaviors hold on open sets relative to the same cut-face cone. | The erasing normal uses the stated triangle, perimeter and witness conditions. The separate Fourier count prices sums of terms by their direction dimensions. |

All depth lower bounds use physical comparison counts and allow signed affine reuse. Unless otherwise specified, point and transfer claims concern exact faces. A network approximating only the difference is outside the individual-term lower bound. No method of optimizing unrestricted hard instances is used.

## Combining the two all-completions comparisons

[FACE](../face-transfer/survival.md) at 175b98aac0e0136faccf006a10fb3f48b27d72e6 and [the three lists](register.md) both use completions of three retained binary words. Count this step once. FACE supplies the pyramid and the proof of indecomposability, and uses one polygon per triple of completions. The following combines its pyramid with a single shared polygon and three lists.

Write $D$ for the ambient dimension, $a$ for the coordinate of the **retained product** $23$ and $B$ for the box $`X_a=0,\ |X_i|\le2`$ on every other coordinate. In correlation coordinates use $`S^*`$ from the three lists. In the mixed space use $`JS^*`$ under the fixed first path restriction and selector in [register.md](register.md#every-normal-at-a-counted-price), taking $a$ to be the reader for that same pair. Denote this addition by $V$. All three words have product $23$ zero, so $V$ lies in the box hyperplane, and $0\in V$. Take

```math
T=\mathrm{conv}\big((B+V)\cup\{e_a\}\big).
```

The bounded base formulation scales by a variable in $[0,1]$, with the remaining weight on the apex. The total inequality count is at most

```math
2(D-1)+(2p+2)+3\cdot2^\ell+2 .
```

The box, output equations and apex cost $O(D)$ nonzeros in addition to the sparse list and fold costs, with constant-bit entries and logarithmic indices in the total description. Its dimension is $D$. For indecomposability, decompose each vertex in a proposed Minkowski sum by a uniquely maximizing direction. That decomposition is unique since the two exposed faces sum to a point. Along an edge each factor's displacement is a nonnegative fraction of the edge because the two exposed faces sum to that segment. Around any triangle the fractions for one factor agree by vector closure. The triangles joining the apex to base edges, and connectedness of the base edge graph, propagate a common fraction to every edge. Each factor therefore is a translate of a nonnegative multiple of $T$. This argument is from FACE.

Pull successive normals back to the original coordinates in order. On the target, each terminal binary generator has a surviving binary preimage since it is extreme and the final selector is surjective. In the mixed case the first operation is the prescribed path exposure and projection. Take preimages over the all-zero word and the word supported on bits two and three. Every pulled normal $w$ ties these two preimages. They differ by one at $a$ and by at most one at each other coordinate. Hence if $w\ne0$ then

```math
w_a\le\sum_{i\ne a}|w_i|\lt 2\sum_{i\ne a}|w_i|=h_B(w).
```

The first nonzero score therefore removes the apex, with no earlier constraints on the base. Subsequent restrictions operate separately on the two base summands. The three-list argument preserves the deep projected polygon on prices $12,13$ with every tie. This reasoning also allows intervening linear projections with the prescribed composite selector. If every pulled score vanishes, the terminal price line from [register.md](register.md#the-retained-prices) has zero apex price and strictly positive box support. Either way the same strict second differences hold, also with further convex additions. The indecomposable pyramid is itself removable if added whole to both terms.

Run `python3 -B pyramid.py` here. Of all ternary scores on four bits, 67 project to the full specified three-bit target face, including zero. All 66 nonzero scores strictly removed the apex. The test includes 55 tied completion lists and 1242 generator checks. The test family matches FACE's small comparison and tests the different list implementation.

## Evidence and remaining decision

[Hertrich and Loho, v4 Theorem 4.1](https://arxiv.org/pdf/2411.03006v4#page=12) bound virtual extension complexity in terms of network size. [Black, Hertrich, Kober and Loho, v1 Theorem 1.3](https://arxiv.org/pdf/2610.15909v1#page=2) give the extremal virtual size for polygons. Neither statement bounds the required depth at a fixed comparison budget of the supplied ordinary terms. [Safran, Theorem 1.1](https://arxiv.org/pdf/2601.01417#page=2) studies the maximum itself. The dyadic lift, one-dimensional counting precedents, standard contraction and rectangle arguments and the distinct supervisor and FACE contributions are credited in the individual proofs. Offline citation checks also included arXiv 2411.03006, 2105.14835, 2601.01417 and 2610.15909, and DOIs 10.1137/22M1489332 and 10.1137/25M180130X. The last DOI did not resolve in the local graph although the [program reading](../../../../../../LITERATURE.md) lists the publication. The primary preprints and incomplete snapshots give no priority determination.

A later [varying-selector candidate](../vary-selector/windows.md) at 3f4cf0acfbd04c10782285618089db6f81e4c054 uses a library of direction planes and the same polygon test for arbitrary composite maps leaving the full smaller correlation polytope. Its all-map conclusion is separate. The three-list price here uses a prescribed selector. The converse in [flag.md](flag.md) makes its cone and deletion-size hypotheses explicit.

The six Python replays are finite author checks. The eight Lean results in [Curvature.lean](Curvature.lean) and [Flag.lean](Flag.lean) check the specific scalar, interval and quadratic steps listed in the notes. The geometric arguments and network induction remain human proofs. An independent verdict on another ticket does not extend here.

**Next structural test.** Test a version of the grid argument for near-maximizing points with a specified score deficit. The first gap is quantitative control of the copy-face slacks when opposite perturbations only bound the quadratic form from below up to error. The exact result neither supplies that robustness nor shows how to change a given pair to remove common additions.
