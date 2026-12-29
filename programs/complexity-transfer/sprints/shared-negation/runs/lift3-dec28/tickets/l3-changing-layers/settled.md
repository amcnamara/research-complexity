# Recover room at literal saturation by sharing settled coefficients

**MERGE · candidate for reuse.** This addresses large layers even **inside** the retained computation of [the conversion](conversion.md). It works on every raw input for arbitrary interleaved fan-out and varying supports. It gives a separate sufficient condition for the literal $`P^8`$ cap, applicable even when $`s=P^8`$. The condition is on the actual residual network. It does not supply a residual.

Keep $b$ NOTs as in that construction. First consider $`b=k\gt 0`$, with no vetoes and ordinary [interval replay](https://github.com/amcnamara/research-complexity/blob/be92ba0c94c3661a3eb96aabe6df069bacb40972/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-residual-cost/interval.md) on $R$ and the full producer word. Directly taking $R$ avoids all additional counts and readouts in $W$. Write $`H=h=\max(k,k_0)`$, $`d=\lceil\log_2(H+1)\rceil`$. Denote the last NOT ancestor and first NOT descendant of a binary gate by $i$ and $f$, using zero and $H+1$ at missing endpoints. The number of its temporary copies in that layout is

```math
 n(i,f)=\#\{0\le j\lt H+3:\ \max(0,j-d-3)\lt i,\ f\le \min(H,j+d)\}\le 2d+2 .
```

Use actual ancestry in the original circuit. The [review](https://github.com/amcnamara/research-complexity/blob/370ca1ba12b282a265fe9eb1c84a5bdfb12cf9b1/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-residual/review.md) confirms the earlier layout, not the following replacement.

## What to compute once

Select disjoint binary subcircuits with one exit each, topologically ordered after contraction. The exit can have arbitrarily many consumers. Each selected gate leads to its exit inside the subcircuit and sends no other external signal. Exclude NOTs from the interiors. Call one of these regions $B'$. Let $i,f$ be the exit indices, with $`f\le b`$ and

```math
 e=\max(0,f-2d-3)\lt i .
```

An entering wire is settled for this region if its last NOT index is at most $e$. A NOT output counts its own index. Everything else entering the region can change. These changing inputs may include earlier shared binary gates, and their real and tentative values are unrestricted.

The first possible temporary use has round $`j_0=\max(0,f-d)`$. By that time the permanent stages through $e$ have finished. The permanent exit at stage $i$ is also later than stage $e$. Thus after stage $e$ we can build a shared positive table in the settled inputs, before it is ever needed. This argument uses permanence, not independence of the raw inputs. If an entrance comes from another contracted region, its exit is available at the same stage and in the same passes as before. More explicitly, any predecessor has last index at most $i$ and first use at most $f$, so in a temporary visit to this exit each predecessor is permanent or has its own current value. Within a stage follow the contracted topological order. A coefficient using only settled entrances needs no changing input, even when a predecessor also serves an unrelated later gate.

## Compile the table

Give each changing wire a distinct symbol $`y_j`$. At each internal point write a map from sets $S$ of symbols to coefficients $`c_S`$ in the settled inputs, with value

```math
 \bigvee_S \left(c_S\land\bigwedge_{j\in S}y_j\right).
```

A settled input uses the empty set and its own wire. A changing input uses its singleton and coefficient one. Compute these maps just once, with sharing.

* At OR collect both maps, joining coefficients for equal keys by OR.
* At AND take all pairs of keys, form the AND of their coefficients and bucket by union of the two keys. Join equal keys by OR.
* Use no gate for a product with coefficient one on either side, nor for a conjunction or disjunction of a single item. A bucket of $z$ terms can always use $z-1$ ORs. Any further simplification must be reflected in the actual ledger.

Distributivity and idempotence prove the value formula at every gate, also with repeated occurrences or inconsistent tentative NOT assignments. The sets are **compile-time wiring instructions**. No circuit checks equality or sorts the sets. The dual procedure interchanges AND and OR and exchanges the two constants. A separate choice of orientation is possible per region. This is a specialization of distributive expansion, with the cost of each operation charged at the stage where its inputs have settled.

Write $`s_B`$ for the old binary size of the region and $`c_B`$ for the new binary table price just described. If the exit map has $`t_B`$ distinct keys, charge the following for one read of the entire map.

```math
 r_B=t_B-1+\sum_{S}|S| .
```

Use a fresh AND from its coefficient for each key member, including a constant coefficient, followed by the OR. The dual price is identical. This charges one read for each actual visit to the exit regardless of its fan-out. Large tables are allowed only at their charged price. A region with an expensive table can always be left unselected.

## One inequality before and after sharing

With $`Q_0=\sum_z n(i(z),f(z))`$ over the unselected binary gates, put

```math
 \Delta=\sum_{B'}\big(c_B+(1+n(i,f))r_B-s_B\big).
```

Here $i,f$ refer to the corresponding exit in each summand. Write $B$ for the local binary price and $E$ for the [interval control overhead](https://github.com/amcnamara/research-complexity/blob/be92ba0c94c3661a3eb96aabe6df069bacb40972/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-residual-cost/price.md#flags-and-lookups) with $m$ ranks. The exponent test is

```math
 \begin{aligned}
 \text{ordinary replay}\quad &u+Q_0+\sum_{B'}\sum_{z\in B'} n(i(z),f(z))+B+E+2,\\[0pt]
 \text{settled tables}\quad &u+Q_0+\Delta+B+E+2\ \le\ P^8,\\[0pt]
 \text{equivalent slack}\quad &P^8-s\ \ge\ Q_0+\Delta+B+E+2-k .
 \end{aligned}
```

Both layouts use $H+3$ NOTs. Keeping every unselected visit even if simplification made it unnecessary is an upper bound. This also combines with the selective construction for $`0\lt b\lt k`$. Use $H$ and $E$ from [that construction](conversion.md#literal-cost), the retained indices and $`Q_0+\Delta`$ in place of $Q$ in its inequality. In this combined version restrict to retained regions whose internal gates need no other signed readout. Retain any separately charged dual wires in $D$. For $b=0$ no replay needs replacing.

## An unbounded family that fits even at the cap

An AND-only shared network followed by an OR tree on $r$ terms has one key per product wire. If $`\lambda`$ AND gates save their entire binary price on taking the settled projection, the coefficient charge is at most

```math
 c_B\le s_B-\lambda-(t_B-1).
```

Indeed only $`r-t_B`$ ORs combine the coefficients within buckets. Each AND with a factor consisting solely of changing entrances is saved, because that factor has coefficient one. The same holds dually. At most $2d+2$ recent NOT outputs can occur directly as changing variables, giving at most $`2^{2d+2}=O(H^2)`$ different keys if the changing inputs are all such outputs. Even this bound on changing variables is unnecessary.

For either $`\beta=1/2`$ or $1$ take $`k=\ell-\beta L+O(1)`$ with $`L=\log_2\ell`$. The following profile exhibits the scales and the gate margins.

1. Take $`\Theta(\ell)`$ consecutive interior layers of size $`\Theta(P^8/\ell)`$ each, respecting $`u+k\le P^8`$. In each layer use a single such region feeding the very next NOT. Allow arbitrary reuse of that exit downstream. Let a constant fraction of the total size be saved ANDs as above. Use at most $`O(P^7)`$ different keys per layer, each of size $`O(\ell)`$. The other between-NOT gates total $`o(P^8/L)`$.
2. Such wiring can use $`\Theta(P^7)`$ genuinely different incoming wires in **each** layer. For example form that many different products of eight raw bits gated by the latest NOT output. Use distinct eight-subsets of a linear bank. Change the choice or order of these subsets at each interface. Put one such product into each term of the expensive region, varying a constant-size raw product from a second bank. One may also multiply by a varying one of the earlier NOT outputs or by an additional shared input. Limit the resulting different keys as in step 1, for instance fixing the extra choice per incoming wire. Products of two additional raw bits already allow $`\Theta(P^2)`$ different terms per incoming wire. Use the required number of terms with distinct pairs. Count the $`\Theta(P^7)`$ incoming computations outside the region at each layer. An arbitrary expensive raw producer of size $`\Theta(P^8/\ell)`$ can be shared into terms in every layer. Positive inputs there cost only the actual gates using them. Each term has a final AND with a purely changing factor, so one saves a gate per term. There is no claim of semantic minimality or of a residual at this profile.
3. The sum of all read prices, including repeated visits, is $`O(P^7\ell^2 L)=o(P^8)`$. Thus $`\Delta\le-\Omega(P^8)`$ while $`Q_0+B+E+2=o(P^8)`$. Even zero initial slack works eventually. Ordinary replay spends $`\Omega(P^8 L)`$ when the layers occupy a linear interior range, since the mixed gates immediately before the next NOT each have $`\Omega(L)`$ temporary visits there.

This gives a precise exclusion for **either** target. A cap lower bound ruling out the corresponding NOT count by a diverging margin must also rule out *residual separators* with this profile, even at saturation. The midpoint upper would challenge an $`\ell-O(1)`$ lower bound. The stronger upper would challenge even $`\ell-L/2-O(1)`$. No lower argument can simply count the unbounded changing wires or their distinct uses and infer a large copying price for this class.

**Where it fails.** A product of $a$ sums of two distinct changing symbols, all $2a$ different, creates $`2^a`$ different keys at the exit. Even the dual implementation can be made large by combining this expression with its dual on separate symbols by AND. In ordinary expansion the first factor is already large, in dual expansion the other factor is. A block whose unrestricted entries are changing can also be cheaper to leave in the replay. The hypothesis that the aggregate table and read charge fits cannot be removed by invoking the number of raw ports alone. This is a failure of the displayed price for a chosen partition. A different partition or a signed answer using fewer slots is allowed.

## Replay and scope

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-changing-layers
python3 -B "$d/settled.py"
(
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  cd lean || exit 1
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Settled.lean"
)
```

[settled.py](settled.py) runs from the root with the same [pinned replay dependency](conversion.md#check-the-conversion). It checks nine layouts over 2,816 inputs, including 33 regions whose settled cutoff is positive. Through six NOTs it physically replays both layouts. The first pair of charges drops from 4,481 to 2,968, including the selector but excluding local gates and the two final gates. For 12 through 32 NOTs it compares the original and rewritten gate values and the symbolic prices without allocating exponential tables for the selector. The cutoff inequalities are tested through 89 NOTs, and 22,400 additional input evaluations cover arbitrary small maps in either orientation. [Settled.lean](Settled.lean) proves the round and recent-width estimates, two Boolean identities and the signed budget equivalence. The two identities use no axioms, the arithmetic steps use `propext` and `Quot.sound`, additionally `Classical.choice` for `room`. The graph schedule, expansion induction and scaling argument are by hand.
