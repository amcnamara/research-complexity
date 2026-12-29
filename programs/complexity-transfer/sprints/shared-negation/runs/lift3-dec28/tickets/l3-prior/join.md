# Exact overlap cost on the original alternating cover

**PRIOR · candidate consequence of two published layouts.** On the original [MERGE cover](https://github.com/amcnamara/research-complexity/blob/27896986554cbc30c260a9548d2489eaf730a204/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-merge/cover.md#how-much-double-rejection-can-remove-a-not), let $B=2m+1$ count blocks. Allow at most $b$ double rejections among the first $B-1$ words of each live negative chain visiting one word per block, $`0\le b\le m`$. The minimum number of NOTs for both outputs together at **literal size** $P^8$, including their AND, is

```math
 \lceil\log_2(B-b)\rceil .
```

The same minimum holds if the overlap limit need only hold on one such chain. MERGE already gives the lower bound, the joining rule, and an upper price $`O(P^{10})`$ at width eight, hence a $`P^{11}`$ guarantee. It also meets the eighth power on a refined cover. Here [WINDOW](https://github.com/amcnamara/research-complexity/blob/eeb35dde75116c6810c5b5b0054146a5b5e6c319/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-window/proof.md) brings the **unrefined** cover down to $`O(P^7)`$. The change is in the physical circuit cost. No new lower bound for the single decision follows.

## Keep all assignments fixed

Use the [brief](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/shared-negation/SPRINT.md) at the same labelled four-regular graph of order $v$ with ordered split link trees, matching, and singleton charge at the first core vertex. The $P=16v$ ports are local tuple bits. Supersets of coherent edge-address assignments must pass. Subsets of a common two-entry table word satisfying the vertex parity equations must fail. Error is zero. Inputs, constants, wires, fan-out and depth are free. Count binary AND, OR and unary NOT once per physical gate, including input inversions. The circuit is nonuniform.

Take the **32-cycle** groups and $D$ crossing incidences of [the cover](https://github.com/amcnamara/research-complexity/blob/27896986554cbc30c260a9548d2489eaf730a204/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-merge/cover.md#one-comparison-throughout). Let $N$ indicate that all lists of internally extendible boundary strings are nonempty. Write $r$ for the sum of their affine dimensions, setting an empty list's contribution to zero. Let $F$ require $N$ and common crossing bits lying in all these affine hulls. A positive supplies a witness. On a negative, summing the local affine tests in a group cancels its internal edges, so every listed boundary point and its hull obey the remaining equation. A common solution cancels the crossings too, contradicting odd charge. When $N=1$ and $r\ge D-1$ at most one hull is proper, so $F=1$ by extending any point in it. Thus the live negatives all lie below $D-1$.

As in MERGE take $`m=\lfloor(D+2)/8\rfloor`$ and $`a_j=\lfloor j(D-1)/B\rfloor`$. The $B$ original blocks $`[a_j,a_{j+1})`$ are nonempty and have width at most four for large orders. A live negative in block $j$ must have output $`j\bmod 2`$ zero. All dead negatives need both zeros, all positives both ones.

MERGE's [one-column chain](https://github.com/amcnamara/research-complexity/blob/27896986554cbc30c260a9548d2489eaf730a204/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-merge/cover.md#a-single-column-forces-all-the-drops) fixes conflicting requirements on one crossing and frees all other incidences successively, giving every live negative rank through $D-2$ on a chain. Each source with a single rejection forces the other bit to fall at the next block. There are at least $B-1-b$ such steps. The word of inputs to $t$ NOT gates in topological order never decreases lexicographically on a chain. While unchanged it makes both outputs increasing. Thus $`2^t\ge B-b`$ at any size.

## Use irregular starts in a single window circuit

Mark $b$ of the first $B-1$ blocks for double rejection. Join each marked block to its successor, taking maximal resulting intervals. Require that each interval have total width at most eight. This includes **any** $b$ disjoint adjacent pairs, available for every stated $b$. There are $s=B-b$ intervals. The exact placement need not be given as an input.

1. Use rank thresholds once. Select the last interval start $L\le r$, using the last interval also for $r\ge D-1$. Pad to $`Q=2^{\lceil\log_2 s\rceil}`$ leaves, with zero comparisons in padding. At a depth with $h$ parents, AND flags with comparisons, OR, negate once and AND both signs into child flags. This is $4h$ gates, totaling $4(Q-1)$ with $`\log_2 Q`$ NOTs.
2. Use [the shared projections](https://github.com/amcnamara/research-complexity/blob/eeb35dde75116c6810c5b5b0054146a5b5e6c319/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-window/proof.md#price-including-selection) with $g=7$ once per offset $`0\le i\le7`$. The lower score $L+i$ enters only through the root thresholds $`[L+i\le t]`$ and the readout. Each threshold is a prefix OR of interval flags, even for unequal spacings. The same prefix table works for all offsets. For each start $l$ and offset, gate the root answer at $t=l+i$ by the flag for $l$ and $`[r\ge t]`$, omitting $t\ge D-1$. OR these terms with $`[r\ge D-1]`$ to get $Z$.
3. On live inputs below the bypass, $`L\le r\lt L+8`$. A feasible input passes at $i=r-L$. On an infeasible input every unmasked term has $`t\le r\lt t+8`$, so it fails. The bypass is exact at the top two ranks. Thus $N\land Z=F$ everywhere, regardless of off-window and dead-list answers.
4. For each selected interval ending in original block $j$, release only side $`1-(j\bmod 2)`$ and only when $`r\ge a_j`$. Form the two release bits $`R_0,R_1`$ by OR of flag and threshold products. Return $`N\land(Z\lor R_i)`$ on side $i$. The AND equals $F$ everywhere. On live negatives each interval releases one side precisely in its final block, so the two bits reject together exactly in the marked blocks. This gives $b$ on **every** test chain.

All rank thresholds cost $`O(P^2)`$. The eight projection computations cost $`O(P^7)`$ altogether since the groups have bounded size. Beyond these and the selector, allow at most $s$ prefix gates, $24s$ for the readout including the bypass OR, $2s$ for releases and five gates for both final bits and their AND. No further NOT is needed. The bound fits every fixed $`P^a`$ with $a\gt7$ eventually. In particular, for $`k=\lceil\log_2(m+1)\rceil`$ the least overlap allowing $k$ NOTs is $`B-2^k`$. This is at most $m$ and at least one. The unrestricted decision imposes no overlap limit.

## Evidence

[Join.lean](Join.lean) proves the selected-window implication given the two local guarantees, the conjunction, assigned rejection and overlap rule. Lean at trust zero reports `propext` and `Quot.sound` for `selected`, no axioms for `both` or `assigned`, and `propext` for `overlap`. [join.py](join.py) checks every admissible marking for even $D$ from 6 to 50, including padding, adversarial unused answers and the last two ranks. It passed 2,062 layouts and 90,062 rank cases. It also checks the rational constants for the cut and degree comparison. The projection lemma, graph, cost and chain construction are hand inputs. This composition is outside the [historical CHECK](https://github.com/amcnamara/research-complexity/blob/13f391f9ca15b997c4a9d09bb5996cf018e99afb/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-check/review.md).

Replay in the pinned checkout with the [same Lean and Mathlib versions](gap.md#checks).

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-prior
python3 -B "$d/join.py"
(
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  cd lean && "$HOME/.elan/bin/lean" --trust=0 -j 2 -DwarningAsError=true "../$d/Join.lean"
)
```
