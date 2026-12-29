# Why a known column shortens the test

This is a control on the [two-direction lower bound](overlap.md) and [moving strip](tilt.md). On **each of those families alone** there is a measurement certificate using at most $`H-3`$ adaptive colours in the worst case. It relies on a public normalization of the lift on the right. This prevents deriving the exact unrestricted lower bound by retaining those specific families, even with a different analysis of their transcripts.

Use the [collar notation](collar.md) with $`H=4a=2W`$, $`F=3a`$, $`I=[a+1,F]`$ and $`J=[1,a]\cup[F+1,H-1]`$. All allowed paths and returns of the two constructions obey the following three observations.

1. The word on the seam in the middle interval $I$ agrees modulo three with either $B$ or $`P_i`$. The latter case is distinguished by the single different entry at $i$. If no such entry occurs the first stop is on the left.
2. In the latter case column $`W+1`$ has lift either $B$ for the first stop on the right or $`C_{ij}`$ for a return. The two lifts give different **colours** at $i$. On a return the seam differs from $B$ at a site of $J$ exactly when the positive is on the left, and then just at $j$.
3. The region from $`W+1`$ rightwards has a unit-step lift with known values at $`X=F-2`$. In the two-direction construction this is the last background column $`B_M`$. In the strip construction the last background column is at or before $X$, and the announced taper fixes the values at $X$. This uses the specific family parameters.

Measure the $W$ sites of $I$ on the seam. If $i$ occurs, measure row $i$ from $`W+1`$ through $`X-1`$. Starting with the known integer at $X$, sum the unique signed steps in $`\{-1,0,1\}`$ consistent with successive colours. This gives the actual integer at $`(W+1,i)`$. The colour there distinguishes the first stop from a return. On a return, its lift is
```math
C_{ij}(i)=P_i(i)+3\mathbf 1_{\{j\le a\}}.
```
Thus just one band of $J$ needs to be measured on the seam, at most $a$ further colours. The cost bound is
```math
W+(X-W-1)+a=H-3.
```
The same argument works for any extension satisfying observations 1–3. It does not apply to arbitrary inputs with the prescribed exterior. In particular the colour at a distant vertex alone fails to provide the integer from which to start summing.

## How much of the row can be made uninformative?

Retain observations 1 and 2. Fix any $`i\in I`$ and a compatible left path. For each $`j\in J`$ one can realize the **two** return stops while keeping the following entire rectangle identical in colour over all $j$ and both stops:
```math
W+1\le x\le H-2,\qquad y\in I.
```
This includes the known-column test's horizontal segment and even the colour at $X$. Only its public **integer** starting value has been removed. The seam restricted to $I$ is also common.

To prove this, retain the required word $`C_{ij}`$ at $`W+1`$. On the rectangle put $`m=H-x`$, $`c=3\mathbf 1_{\{j\le a\}}`$ and use lift
```math
Q(x,y)=\min(m-3,\max(-m,P_i(y)))+c.
```
The clamp interval is nonempty. At $`W+1`$ this is the required word on $I$. The summands inside the minimum and maximum have edge changes at most one. The resulting values lie within $`\pm m`$ for either choice of $c$. They also obey the distance limits to the top and bottom, since before clamping these were satisfied by $`C_{ij}`$, and the clamp either moves a value towards zero or takes it at most one unit past zero. All the colours on this rectangle agree because the choice of $c$ makes a difference of exactly three.

Check compatibility with an arbitrary prescribed value $z$ elsewhere in column $`W+1`$. Before clamping, the difference is bounded by the vertical separation and hence by the graph distance. If the clamp lowers the value, its new value is at least $`m-3`$, so the excess of $z$ over it is at most $`a+2-m+3\le x-(W+1)`$. The case of raising the value is symmetric. [Anchor.lean](Anchor.lean) verifies these scalar bounds and the telescope and price above. Complete by the [unit-step extension](gap.md#six-horizontal-steps), imposing zero on the right, top and bottom. This introduces no full face. Applying the [return calculation](collar.md#all-the-returns) proves the claim, including uniqueness.

The rectangle is sharp for the **simultaneous** equality over these two groups given the specified starting words. Along any row of $I$, equality of colours forces equality of signed steps. The lifts would still differ by three at $`H-1`$, where each is in $`[-1,1]`$ by the exterior, a contradiction. This does not establish that a colour probe there identifies the group on an arbitrary extension.

The rectangle formula costs $`O(P)`$ gates for $`P=\lceil\log_2(H+1)\rceil`$. In the extension outside the rectangle, taking the maximum of prescribed values minus distances requires considering only the perimeter of the rectangle and the prescribed boundary of the right region. A path from the interior must pass through the perimeter, where the unit-step bounds already apply. Thus $`O(HP)`$ gates and $`O(HP\log(HP+1))`$ printed bits suffice for each full grid, including the left path. This only defeats the particular test on the original families. It leaves arbitrary queries outside the rectangle available to a reader.

[Anchor replay](anchor.py) compares the two constructions on 95 height pairs on a small control square of side 40. The known word for that comparison uses the [common continuation](gap.md) at $X$. Both stops in both constructions were scanned, 380 grids covering 1,216,000 triangle positions with multiplicity. The check compares the whole common rectangle across all 19 return heights for each of five $i$ values. The extension and the conditional measurement argument are hand proofs.
