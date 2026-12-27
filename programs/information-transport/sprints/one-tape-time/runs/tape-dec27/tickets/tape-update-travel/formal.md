# Lean checks of the travel calculation

These are author checks for [the construction](travel.md) at `83fe75adaadc04108ea98028d338133211476ac5`. From this directory run

```sh
lean +leanprover/lean4:v4.19.0 -DwarningAsError=true Travel.lean
```

[Travel.lean](Travel.lean) imports only `Std`. Its results include the following.

## Signed indices and endpoint residues

`Bracket.span` derives the interval size bounds from two block numbers differing by two. `Bracket.exactCheck` takes the old certificate at block size $`BF`$, positive $`B,F`$, and **arbitrary** ordered inner endpoints. It shows that modular subtraction of their block numbers at scale $B$ modulo $`4F`$ gives the exact difference. `Bracket.safe` proves the new certificate and both bounds on interior size on passing the check. Use $`F=2^q`$. Signed integer division with positive divisor implements floor, including at the left sentinel.

## Charging counter and sampling trips

`Travel.trips` counts one full trip per request at a group plus a recursive charge for the higher groups after dividing the number of requests by the group radix. Starting from zero, each block of $`2^q`$ increments produces one carry out of a group. The list records distances in slots, ignoring a constant return factor and the polynomial cost per slot. The per-request bound starts at three times the old block length and is multiplied by $`2^q`$ per group. `Travel.counter` verifies the entire sum by induction. `Travel.roundBound` instantiates the sweep budget, obtaining at most

```math
3\cdot (\text{number of groups})\cdot 2^{D+5q}.
```

`Travel.readBound` uses $`u=gq`$ prefix bits complete at the last placement of scratch. It proves the bound on the product of the number of reads per field and the block size there, allowing $`h\le 2u+q`$ to include the first group. It gives $`2^{D+5q+12}`$ before constant and polynomial factors.

## Progress by summing all possible pivots

Here is a second derivation, strengthening the one-step factor $`63/64`$ in the [potential argument](travel.md#success-probability) to $`15/16`$. Give each slot $`D_0=2H`$ equiprobable outcomes with precisely one success. If the interior contains $N$ slots and a slot has $k$ predecessors and $t$ successors, its first-win count over all outcomes is

```math
(D_0-1)^k D_0^t,\qquad k+t=N-1 .
```

Unused outcomes after the winner are independent. The conditional probabilities given success are proportional to these counts, also after repeating empty sweeps. `Pivots.slot` proves that each count is between half and all of $`C=D_0^{N-1}`$ using $`2k\le D_0`$. The identifier `D` in this namespace denotes $`D_0`$.

Write $u$ and $v$ for the two excess lengths outside the target block of size $B$. Number possible pivot locations **within each side** by their saving $i$, the number of slots removed. On each side the savings run from one through the side length in some order. The middle block has zero saving. Give its slots their actual weights in any order. On a side of length $n$ with weights $`p_i`$, `Pivots.outer` proves

```math
\sum_i p_i\le nC,\qquad
4\sum_i i p_i\ge n^2 C.
```

When $`w=u+v\ge B`$, `Pivots.contraction` proves that $w$ times the total weight is at most 16 times the weighted saving summed over both sides. This uses $`w^2\le 2(u^2+v^2)`$. Dividing by total weight gives expected saving at least $`w/16`$. Replacing a resulting excess below $B$ by zero only increases the drop. The original proof uses the weaker bound, so its constants need no change.

## Scope

The printed axiom lists for `Bracket.span`, `Bracket.exactCheck` and `Bracket.safe` are `[propext, Classical.choice, Quot.sound]`. For `Travel.counter`, `Travel.roundBound`, `Travel.readBound`, `Pivots.slot`, `Pivots.outer` and `Pivots.contraction` they are `[propext, Quot.sound]`.

The physical implementation, interpretation of the trip recurrence, sampling and decoding laws, iteration of the success probability bound, directory reduction, final soundness and [lower bounds](cost.md) remain hand proofs. The machine as a whole has no Lean formalization or independent verdict.
