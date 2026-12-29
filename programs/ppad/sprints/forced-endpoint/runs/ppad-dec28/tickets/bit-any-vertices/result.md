# How much can probes anywhere in the square save?

On the [fixed square](pairs.md#model-and-upper-bound) let $n$ cap the positive full faces and let $t$ signed full faces be supplied before any observations. Take the worst legal list. A deterministic reader gets at most $r$ adaptive vertex labels anywhere. Then it owes an exact real polynomial on the remaining **labelled** signed face indicators for the bit $`[R_+-R_-\gt0]`$. This requirement includes instances with cancellation. Let $d$ be the optimum worst-leaf degree. Write

```math
f=2n-1-t,\quad U=\max(0,H-1-r),\quad C=\lceil 2U/3\rceil,\quad B=\min(f,C).
```

Here $H$ is the side length in unit edges. The quantity $U$ measures the budget deficit relative to reading every interior seam vertex. A reader who spends probes elsewhere may leave more than $U$ such vertices unobserved. The [seam-only optimum](https://github.com/amcnamara/research-complexity/blob/9c794f62e87c224f76a579eaafe4f90e56bc46b4/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-seam-samples/proof.md) is $B$.

**Result.** For the arbitrary-vertex reader,

```math
\min\{\max(0,\lfloor f/2\rfloor-1),C\}\le d\le B.
```

In particular $`B\le2d+3`$ for all parameters. For $`f\ge4`$ the comparison $`B/5\le d\le B`$ holds uniformly, including bounded $U$. Increasing the freedom to choose probe locations preserves the asymptotic degree all the way through the transition to zero. The last drops and a linear initial interval are exact.

| Regime | Conclusion | Reason |
|---|---|---|
| $`r+n+2\le H/6`$ | $`d=f`$ for every list length in the worst-list model | [Relocate the compulsory face, then assign two votes per untouched band](route.md) |
| $`C\le\lfloor f/2\rfloor-1`$ | $`d=C`$, even if each read gives a whole horizontal row | [Maintain integer endpoints and pack two independent switches per triple](rows.md) |
| $`U=0`$ or $`f=0`$ | $`d=0`$ | [Boundary and list interpolation](pairs.md#model-and-upper-bound) |
| $`U\ge1`$, $`f\ge1`$, at most $q$ off-seam probes and $`25q+24\le H/2`$ | $`d\ge1`$, even with all but one full face fixed | [Turn a single mobile positive back from the right](turn.md) |

The shape of the transition is uniform as $f$ grows. For $`f\ge4`$ reaching zero requires exactly $`H-1`$ probes. For every $`f\ge1`$ the first improvement over degree $f$ and the query complexity of reaching zero are both $`\Theta(H)`$, since $`H\ge1152n`$. This last statement compares numbers of probes and does not decide which last few probes are necessary at small caps.

**What remains unresolved.** No strict saving in degree from arbitrary locations is shown. The constants between the two exact regimes remain open. In particular for $`1\le f\le3`$ with many reads both in total and off the seam, the unresolved distinction can be zero versus positive degree. The exact thresholds for those bounded cases do not follow from the asymptotic comparison. A sharp next test is $`n=1,t=0,r=H-2`$. Any successful degree-zero strategy there must spend a linear number of probes away from the seam on some branch. The [turn proof](turn.md) gives the quantitative bound. Replacing vertices by full horizontal rows would allow bisection for that test, so one needs an argument specific to individual vertices.

## What the probes reveal

An off-seam probe at a known slot of [the parent realization](https://github.com/amcnamara/research-complexity/blob/9c794f62e87c224f76a579eaafe4f90e56bc46b4/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-seam-samples/proof.md#putting-exactly-those-faces-in-place) tells its vote. For example, read column two at height $`7+3i`$ to test left placement. Merely retaining the parent's seam game would lose that vote. In the sparse construction the placement is determined after the replies. In the final regime the *reference row*, including every off-seam label, is determined on demand. Once a row is measured, no switch on that row remains free. In both arguments the list is fixed before any reading and all free votes share a transcript. A face indicator is constant or a literal of one vote, including when two free sites are adjacent. This last condition prevents a high-degree observable from being hidden at a single address.

The [smallest circuit construction](pairs.md) already gives the factor-five comparison with $`\lceil U/2\rceil`$ in place of $C$ on the lower side. Its response to a reader concentrating on one sign is to turn on the last available positive switch when it would be read. Otherwise an all-negative unseen set could never increase a right sum of zero. The [integer lift construction](rows.md) gets the full final width by reserving one unit of the positive range and using the same idea only when that unit would disappear.

## Size, promises and the two obligations

Set $`P=\lceil\log_2(H+1)\rceil`$. These are upper bounds on bounded fan-in label gates for the lower-bound instances.

| Family | Gate count |
|---|---|
| [Two-site switches](pairs.md#representation) | $`O(nP)`$ |
| [Full final transition](rows.md#threshold-and-size) | $`O((n+P)P)`$ |
| [Exact initial interval](route.md#cost) | $`O((n+r)P)`$, reducible to $`O(nP)`$ for odd $t$ |
| [One mobile face](turn.md#accounting) | $`O((n+q+1)P)`$ |

With $G$ gates, count $`O(G\log(G+1)+(t+1)P)`$ printed bits including constants, wires, dimensions and the list. Padding can hide size. At polynomial scale $`L=\Theta(n^2)`$ these bounds stay polynomial even with order $H$ probes. At succinct scale $`L=4\cdot2^k`$, $`n=\lfloor k/2\rfloor`$, the first two bounds are $`O(k^2)`$ for **all** budgets. Every fixed polynomial budget in $k$ leaves exact degree $f$ on instances of polynomial size by the third construction. Its size exponent may depend on that budget. The reader can compute freely from the replies but cannot inspect the printed label circuit. A label transcript alone takes $`O(rP)`$ bits if stored with all its addresses.

For **alternative**, arbitrary label access preserves the scale of the signed-threshold obstruction under the stated exact output requirement. This does not force every full triangle to give that answer. With opposite signs allowed in a half, a triangle's individual vote can disagree with the threshold. Under the extra promise excluding opposite signs in either half, all votes agree and one supplied face suffices. Without such a face $`R_+-L_-`$ is the answer on that promise by the [relative boundary argument](https://github.com/amcnamara/research-complexity/blob/e71d3d57dbaef663bfa9eed7e290b913542a1a67/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-relative-boundary/decision.md#when-every-answer-works). The single-positive lower bounds still apply for $`t=0`$. The first missing implication to the unrestricted problem is a resource-preserving conversion from arbitrary computation on a printed description with free mixed outputs to the specified observations and exact completion.

For **mass**, there is no improvement here to ordinary symmetric linear signed weights for the free mixed-output problem. The [earlier comparison](https://github.com/amcnamara/research-complexity/blob/82977308086033bade40cf4e9937a5fe95a21fd7/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-boolean-range/signed.md#one-linear-test-versus-the-quadratic-identity) gives order $`\sqrt n`$ for the ordinary test. The gain to order $n$ there uses a second moment before averaging. Here the prescribed threshold permits a linear alternating test on **one fixed transcript**, with nonzero coefficient in the full dimension of its vote cube. The improvement is robustness of that reference degree bound to arbitrary vertex probes. Neither absolute coefficient mass nor arbitrary circuit complexity is bounded below by this result.

[Verification, prior work and scope](checks.md) · [Combined replay](check.sh)
