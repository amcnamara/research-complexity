# Literal cost of the interval search

Use the [simulation and notation](interval.md). This is a price for one specified layout. The cap and the number of negations are separate tests. Let $B$ count the binary gates of PRODUCT after deleting its flag selector and **retaining** the positive table of thresholds of $R$, the local computation and the decoding from the final flags. Count constant-input gates too. Then $`B=O(P^{7/2})`$ by [the fixed-scale price](https://github.com/amcnamara/research-complexity/blob/812d6c58bf954295bbc902deddfc45780f44b82a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-projected-budget/budget.md#physical-circuit-cost). A known total gate count for the unmodified local layout may safely replace $B$ for a sufficient test.

## Gate dependencies

For a residual binary gate $g$, let $i(g)$ be the largest index of a NOT ancestor, zero if none, and $f(g)$ the smallest index of a NOT descendant, $h+1$ if none. Necessarily $`i(g)\lt f(g)`$. Count ancestors and descendants in the physical directed acyclic graph. The numbers include bypasses and do not depend on a particular path to the output. At the permanent stage $i(g)$ build the gate on the true wires, in original order within a stage. At stage zero use only constants and raw wires. Before reconstructing digit $i$ its producer is already available.

In a comparison make exactly one fresh copy if $`b_j\lt i(g)`$ and $`f(g)\le a_j`$. A binary predecessor has no larger last dependency and no later first use. Thus it is permanent already or has a fresh copy in this comparison. A NOT predecessor has its permanent or temporary substitute. This schedule counts even a gate used by all later NOTs only once in any pass. Define

```math
 n_g=\#\{0\le j\lt H:b_j\lt i(g),\ f(g)\le a_j\},\qquad Q=\sum_g n_g.
```

Only gates on paths between NOTs contribute. For a contribution, $`f(g)\le j+d\lt i(g)+2d+3`$, so

```math
 n_g\le\max(0,2d+3+i(g)-f(g))\le2d+2 .
```

In particular a long separation between the last dependency and the first use can eliminate all temporary copies.

## Flags and lookups

Retain every node of the tree of search paths, even the unreachable ones. At depth $j$ the $`2^j`$ flags select a single path and hence its pretabulated lower endpoint. Each split uses two ANDs per node and a single NOT on the common answer for the whole depth. Build flags for the permanent word and separately for the tentative word in each comparison by the two ANDs per prefix, using the current producer and the chosen substitute. Start each tree at constant one.

A lookup at path depth $j$ and word depth $t$ costs $`D(j,t)=3\cdot 2^{j+t}-1`$ binary gates. For every pair of flags take their conjunction AND the required unary threshold of $R$ from the positive table. OR all such terms. The threshold index is hardwired for this pair, including out-of-range constants. Only valid prefixes need the literal interpretation. At the final rank lookup replace that threshold by the constant equality $L=A(p)+r$ for each proposed rank $r$. There are $m$ such lookups. A permanent digit $i$ is produced at $`j_i=\min(H,i+d+3)`$, including the forced finish.

Thus the exact overhead in this layout, including the $H$ unary gates, is

```math
 \begin{aligned}
 E={}&2(2^H-1)+H+2(N-1)+mD(H,h)
       +\sum_{i=1}^h D(j_i,i-1)\\[0pt]
 &+\sum_{j=0}^{H-1}
 \left(2(2^{a_j}-1)+4a_j+\sum_{t=0}^{a_j}D(j,t)\right) .
 \end{aligned}
```

Here $D(j,t)$ is a cost function, distinct from the scalar $`D=2^d`$ in the score. The last sum includes the terminal comparison. Since $`N=O(P)`$, $`E=O(P^3)`$. The local gates and residual producer gates are outside $E$.

## Slack

The physical size is exactly $`B+u+Q+E+2`$. With $s=u+k$ the signed slack and the equivalent sufficient condition for the underlying decision are

```math
 P^8-s-(Q+B+E+2-k),\qquad
 P^8-s\ \ge\ Q+B+E+2-k .
```

This tests the literal cap including both combining gates, without any assumption on the leading constant of a polynomial estimate. A worst-case sufficient bound is $`(2d+3)(s-k)+B+E+2\le P^8`$. In particular $`s=o(P^8/\log\ell)`$ suffices, compared with $`o(P^8/\ell)`$ for the [former worst-case replay](https://github.com/amcnamara/research-complexity/blob/650a92ed60cd5d5a827a8dcf55d6049786919779/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-000129-remaining.md#uniform-price-of-the-reduction). At $`s=o(P^8)`$ the new layout fits if $`Q=o(P^8)`$. For instance this holds when all but $`o(P^8/d)`$ gates have bounded $`n_g`$.

The premise $`s=o(P^8)`$ **alone** does not ensure this layout fits. Consider a block of $`\lfloor P^8/\sqrt d\rfloor`$ binary gates with $i=1$ and $f=2$ throughout, feeding every later producer. For $k=h$ growing, $`d\ge2`$ and $h$ sufficiently large, it is copied in rounds zero through $d+3$ inclusive, giving $d+4$ fresh copies. The resulting charge exceeds the cap. This calculation persists if one pads an otherwise cheap residual with such a block between the first two NOTs, for example by chaining identity gates and reusing its output with a zero mask. It is **only** a failure of this size inference. Padding can be removed. A redesigned decision may discard all reports and the entire circuit. At $`h\ge\lceil\ell\rceil-20`$ the [reviewed whole-host construction](https://github.com/amcnamara/research-complexity/blob/1f42985a23d9f3b842688c7f2759ab1c7040c197/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-windows/review.md) already gives $`O(P^6)`$ at $h+3$ or fewer NOTs. The open range for constant overhead concerns a growing saving.

## Replay

Run from the repository root.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-residual-cost
python3 -B "$d/replay.py"
(
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  cd lean || exit 1
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Interval.lean"
)
```

[replay.py](replay.py) passed 11,221 packed gate cases and 38,344 scalar checks. It tests all independent words and ranks through width six, all subset coefficients for monotone dependencies through three cuts padded to four, and a 512-gate shared producer with all ranks and words still attainable by fixing its auxiliary bits to zero. The latter layout costs 862,970 gates including lookups, excluding $B$ and the final two gates. The comparison against ordinary evaluation checks every residual wire, every final rank flag and both physical gate totals. The scalar sweep includes every pair through width seven and dyadic boundaries through width 32. These are tests of the universal simulation with the rank thresholds given. They do not test the graph implementation.

[Interval.lean](Interval.lean) passed Lean 4.19 at trust zero. It proves the interval step, one step of scaled error accounting, recovery under the indicated jump inequality, the two forcing and two continuation cases assuming the prefix property, and the round bound on copying. The reports use `propext` and `Quot.sound`, additionally `Classical.choice` for `narrow`, `recover` and `copied`. The score estimates, induction on circuit order, layout, gate counts and application are hand arguments.
