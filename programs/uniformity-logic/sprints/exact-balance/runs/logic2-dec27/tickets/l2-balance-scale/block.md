# A reset block longer than its compiled cell parameter

**Construction.** Start with a finite blank machine $M$ on $r$ one-sided tapes, with a forced accepting halt. Let $q$ count states, $m$ count indexed joint rows, and $A$ be the product of the tape alphabet sizes. Expand wildcards into concrete scans first, retaining the original index on each copy. The scan tuple at a legal step is determined, so this expansion preserves path indices. In particular two identical rows with distinct indices stay separate. The [fixed universal machine](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md) has the required format.

For every $`k\ge1`$ add **one** tape with symbols blank, one and marker. In a block it uses columns zero through $k+1$. The interior $k$ columns hold a little-endian binary number with blank representing zero. The fixed-width choice below makes the following exact block length larger than four times the cell parameter $c$ of the resulting one-isolate compilation.

```math
L=4\cdot2^k+2k+1 .
```

## The complete change to the instruction table

Each old state $p$ has a boundary state $B_p$ and $k+4$ interior states $`F_{p,k},\ldots,F_{p,0},R_p,C_p,E_p`$. Start in the old initial boundary state. Only the boundary copy of the old accepting halt accepts. There is **no** instruction for a stop.

On the first tick use an old indexed instruction $`p\to p'`$ out of $B_p$, requiring a blank under the new head. Execute its old scans, writes and moves simultaneously with writing a marker at the new head and moving it right. Go to $`F_{p',k}`$. All further ticks carry $p'$ and keep the old heads and contents fixed. Make one row for **each** old scan tuple for each entry below, copying that tuple and using stay moves on all old tapes. There are no other rows. Suppress $p'$ in the table.

| State | Read | Write | Move | Next |
|---|---|---|---|---|
| $`F_i`$ for $`1\le i\le k`$ | blank | blank | right | $`F_{i-1}`$ |
| $F_0$ | blank | marker | left | $R$ |
| $R$ | blank | blank | left | $R$ |
| $R$ | marker | marker | right | $C$ |
| $C$ | one | blank | right | $C$ |
| $C$ | blank | one | left | $R$ |
| $C$ | marker | blank | left | $E$ |
| $E$ | blank | blank | left | $E$ |
| $E$ | marker | blank | stay | $B$ |

There is no read of a one in the return state $R$. A return sweep crosses only the lower digits just cleared or the initial blank digits. The marker tested by $R$ and $E$ is the left marker. The marker tested by $C$ is the right marker.

## Exact first return

At entry the new tape is blank with head at zero. The old edge, $k$ forward skips, the right marker, $k$ left moves and the left marker transition take $2k+3$ ticks to reach $C$ on column one. Now let $f(i)$ count ticks to reach $C$ at column $i+1$ for the first time from $C$ at one, starting with $i$ lower digits blank. Leave the suffix starting at $i+1$ arbitrary. On arrival the lower digits are blank again, and the suffix is untouched.

This holds at $i=0$ with cost zero. For $i+1$ digits apply the claim on $i$ digits. Set the next blank digit to one, moving left. Return across $i$ blanks and turn at the left marker. Apply the claim on $i$ digits again, now with a one at the front of the suffix. Erase the one while carrying right, reaching the next column for the first time. This proves the invariant and gives

```math
f(0)=0,\qquad f(i+1)=2f(i)+i+3,\qquad f(i)+i+4=4\cdot 2^i .
```

With $i=k$ the suffix starts at the right marker. Erase it, move left across $k$ blanks and erase the left marker while staying at zero. These $k+2$ ticks include entry into the target boundary state. The duration is $`(2k+3)+f(k)+(k+2)=L`$. None of the intervening states admits a stop. This includes the entire last block when $p'$ is the accept state. The final configuration occupies the **next row**, and its accepting tag consumes zero ticks.

A disabled scan or illegal left move is already disabled on the first tick. Every legal choice there has a unique continuation to the reset since the old scan remains fixed and the table has one applicable interior action. Conversely any run from a reset boundary reaching another boundary for the first time must take exactly such a block. Inductively this is a bijection of indexed paths of length $t$ with paths of length $Lt$ from the initial configuration. It preserves endpoints on the old tapes and preserves acceptance. An initial halt costs zero if present. Infinite paths still have no final stop. For the new machine $M_k$,

```math
A_{M_k}=\{Lt:t\in A_M\},\qquad H_{M_k}(Lt)=H_M(t).
```

Here $A_M$ denotes accepting times and $H_M(t)$ counts indexed accepting paths at time $t$. At times outside the multiples the new count is zero. This concerns machine histories. No equality between numbers of graphs and histories is assumed.

## Counting the entire alphabet

There are $`q(k+5)`$ states. The $m$ first-tick rows need only the extra blank read. The remaining entries number $`k+1+2+3+2=k+8`$ per target and old scan tuple. Thus the indexed tags, including one accepting stop, number

```math
J=m+1+qA(k+8).
```

Use the [product alphabet of the square rule](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md). The row tag is the pair of state and matching indexed instruction or allowed stop. Its state is determined by the index. Keep **all** combinations with the other fields, including symbols and head bits that would fail a local test. Each cell has two binary flags, a three-valued sign, six digits, two multiplier choices and two four-valued carries. The old per-tape symbols and head bits have $`2^rA`$ choices, and the extra tape adds six. The [one-isolate port count](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md) gives

```math
G=(4\cdot3\cdot6\cdot2\cdot4^2)\cdot 2^r A\cdot6,\qquad s=GJ,\qquad c=3+8(s+11)=91+8GJ .
```

This is the actual alphabet of $s$ letters used here. To cover even a Cartesian product charging a separate state field for every tag, also bound $`\bar c=91+8Gq(k+5)J`$. The expanded two-variable formula may be much larger. Its string length is never a field of a cell. A chain of $L$ separate ticks hardwired as distinct tags would already give $`c\ge8L`$ and fail this budget test.

Compute from the **old** data only, with $`\ell`$ denoting positive binary length,

```math
D=91+8Gq(m+1+qA),\qquad u=\max\{16,\ell(D)\},\qquad k=2u .
```

We have $`(2u+8)^2\le2^u`$ at 16 and thereafter by induction, since the left side grows by a factor below two. Using $`J\le(m+1+qA)(k+8)`$ yields

```math
q(k+5)\le c\le\bar c\le D(k+8)^2\lt 2^u2^u=2^k,\qquad 4c\lt L .
```

The first inequality uses $`A,G\ge1`$ and the interior rows alone. Thus a single choice of $k$ before compilation suffices. The old tape count can be large. It is fixed independently of $k$, and the number of new tapes is one. A counter with a separate control state for every value would invalidate this estimate.

## Machine checks

[Delay.lean](Delay.lean) verifies the tape recurrence, reset and unique exit time of a selected block. It represents the finite tape segment by two lists split at the head, with the current cell on the left for the two left sweeps and on the right otherwise. The first tick is conditional on a legal indexed choice on the old tapes. [Budget.lean](Budget.lean) verifies the inequalities from the stated field sizes and the two bounds on $u$. The old machine projection, path bijection and identification of the original compiler fields are by hand.

Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reported `propext` for `BlankDelay.traverse`, also `Quot.sound` for `BlankDelay.reset` and `BlankDelay.firstExit`, and those two plus `Classical.choice` for `CellBudget.margin`. Run from the root with dependencies built in the indicated location.

```sh
d=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-scale
cd lean
export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
"$HOME/.elan/bin/lean" -j1 -t0 -DwarningAsError=true -R "../$d" "../$d/Delay.lean"
"$HOME/.elan/bin/lean" -j1 -t0 -DwarningAsError=true -R "../$d" "../$d/Budget.lean"
```
