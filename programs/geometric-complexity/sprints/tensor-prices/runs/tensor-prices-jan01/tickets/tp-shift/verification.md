# Verification of the fixed-block ceiling

[Blocks.lean](Blocks.lean) proves the main finite bound in [the first argument](blocks.md) using a different expansion. This is a formal check by the author. It leaves independent review open.

## A recurrence with nonnegative costs

Use $`A_j=A^{\otimes j}`$, $`X_j=(A-\epsilon B)^{\otimes j}`$. Define $`F_j=X_j-(1-j\epsilon)A_j`$ and $`G_j=A_j-X_j`$. Both start at zero. Direct expansion gives

```math
\begin{aligned}
 F_{j+1}&= A\otimes F_j+\epsilon B\otimes G_j+\epsilon(A-B)\otimes A_j,\\[0pt]
 G_{j+1}&= A\otimes G_j+\epsilon B\otimes F_j+\epsilon(1-j\epsilon)B\otimes A_j.
\end{aligned}
```

For $`0\le b\epsilon\le1`$ and $`j\lt b`$ these are nonnegative decompositions by induction. Given label budgets $r,s,m$ for $`A,B,A-B`$ and $`s\le m`$, both residuals have width bounded by

```math
 c_0=0,\quad c_{j+1}=(r+s)c_j+mr^j,\quad c_b\le bm(r+s)^{b-1}\quad (b\ge1).
```

Add back $`(1-b\epsilon)A_b`$. This proves (1) under $`s\le m`$, which holds in the application. The subset argument in [blocks.md](blocks.md) also works without that inequality.

## Scope

* `ShiftBlock.Width` explicitly exhibits nonnegative functions of the whole row and whole column separately, with a finite shared label set of bounded cardinality. `ShiftBlock.block` proves (1) by the recurrence.
* `ShiftBlock.hammingBlock` uses ordinary bit distances on two disjoint lists, an injective finite row list, $`N\ge1`$ and $`0\le N\epsilon\le1`$. It uses the looser $`m=2^N`$ row count and proves width at most $`(2(2N+1))^N`$ for exactly $N$ copies. Include every accepting and rejecting word once to apply it to the question.
* `ShiftBlock.ceiling` proves $`c\le2(2N+1)`$ for any nonnegative $c$ whose positive integer powers are lower bounds on all corresponding widths at this fixed shift. To apply it to $`c=\rho(X_\epsilon)`$, the human argument uses submultiplicativity, equivalently the repeated-block argument of [blocks.md](blocks.md). Lean does not develop limits, the sharper unshifted comparison, the circuit comparison or prior art.
* [checks.py](checks.py) checks both expansions entrywise on 58,590 blocks with integer arithmetic. It takes every sequence of length one through six from five pairs of entries, including zeros, at the endpoint, an interior point and $`2^{-120}`$. It verifies the odd-subset partition, signs, recurrence and final equality. The empty parent's reserve is negative at $`b=3,\epsilon=34/100`$, just outside the guarantee. This is a limitation of the proof. The code also checks the tiny positive diagonal control in dimension two. These tests do not estimate any minimum rank.

## Replay

Run from the checkout root with Lean 4.19.0 and the sibling mathlib checkout at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The three `#print axioms` commands report only `propext`, `Classical.choice` and `Quot.sound`.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-shift
python3 -B "$d/checks.py"
export LEAN_PATH="$(find "$PWD/../math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
(cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true "../$d/Blocks.lean")
```
