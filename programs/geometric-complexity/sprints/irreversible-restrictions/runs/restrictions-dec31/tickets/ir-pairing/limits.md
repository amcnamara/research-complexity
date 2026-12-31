# What survives arbitrary repairs of the retained factors?

[Equation (12)](pairing.md#where-direct-restoration-fails) charged the original ancestor paths. There is a separate necessary test even for a completely different reconstruction of the surviving **multiplier functions**. It covers reordering, matching different ends across the two sides, rescaling, sharing and synthesizing nonlinear repairs. If one also changes which functions the factorization uses, this particular lower test can cease to apply.

Take a child with $N$ independent hinges modulo raw, as in [the triangular test](rigidity.md#an-exact-test-for-the-kernel). For any admissible independent four-weight reweighting put a mark on an endpoint if its product survives on **either** side. Both endpoints initially have nonzero products on each side. Indeed both strict signs occur, so each multiplier is nonzero on a generating ray of some price cone. Each corresponding slack is positive in a marked column of the other sign.

Let $B$ be the indices with no mark, $P$ those with both marks, and $D$ the diagonal indicator of indices where **only the lower** multiplier is marked. Use the strictly upper triangular matrix $`A=(a_{ij})`$ of (1) and set

```math
              J=A^\top(I-D A^\top)^{-1}.
```

Any signed graph furnishing all the marked multipliers by free linear readings of its raw inputs and paid values has cost at least

```math
          N-|B|+\mathrm{rank}\,J_{P,B}.                         \qquad (14)
```

**Proof.** In functions modulo raw, let $r$ be the column of original hinges. Then $`z=A^\top r`$ and $`\xi=r-Dz`$ is an invertible triangular change of basis on their span. At each index outside $B$, one marked multiplier is $`\xi_i`$. For an index of $P$, the second multiplier adds exactly $`z_i`$ to the span, since the two differ by the gap. Eliminating the already available coordinates of $`z=J\xi`$ leaves precisely the displayed submatrix. Each physical maximum introduces at most one new function modulo raw, yielding (14). The same argument works for affine repairs by taking the homogeneous limit for all the specified readings at once.

The [width identity](rigidity.md#an-exact-test-for-the-kernel) forces

```math
 B\subseteq\{i: U_i^+(j)=U_i^-(j)\ \text{for every marked column }j\}.
```

Thus if every coordinate has nonzero propagated output coefficient somewhere, even many unilateral losses leave a cost of at least $N$ in this transfer. When every surviving index keeps both ends, the rank term is $`\mathrm{rank}\,A_{B,P}`$. If this equals $`|B|`$, all savings again disappear. In general the inverse is a finite sum, so a lower-only marked end passes its dependency forward in this calculation. The test permits exact cancellations and coincident projected columns.

At a strict record, a strategy keeping these factors and claiming a contradiction by [the costed rule](pairing.md#endpoints-and-the-record-test) must at least achieve

```math
 s+|B|-\mathrm{rank}\,J_{P,B}
             \ \ge\ M(1-f(n)/f(m)).
```

Here $`s=M-N`$. This is a **necessary** test for the claimed saving. It gives no way to realize the rank as a physical cost. An alternative factorization of the signed difference, even one leaving the two bodies unchanged, need not preserve those marked multipliers. For example, nothing requires retaining an identical contribution that cancels across sides. Equations (7)–(11) allow that alternative and still charge its complete circuit.

[checks.py](checks.py) compares the two ranks exactly on all 256 endpoint patterns of a four-coordinate triangular array with opposing paths. This tests the algebra of (14) without assuming all patterns arise as legal reweightings.
