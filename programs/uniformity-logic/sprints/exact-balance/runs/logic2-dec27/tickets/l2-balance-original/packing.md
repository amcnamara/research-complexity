# Squares from one progression suffice

Suppose a graph construction works for every side $a+Pt$ with $a,P$ fixed positive integers and $t$ any nonnegative integer. Let $c$ be its positive integral cost per cell in units of **half** the graph size, before corner corrections. For every integer

```math
N\ge 8c\big(a+P\max(a,17)\big)^2
```

there are eight such sides, with repetition allowed, whose total area $S$ satisfies

```math
N=cS+r,\qquad 0\le r\lt 2cP^2. \qquad (1)
```

**Proof.** Choose the largest integer $m$ with $A=a+Pm$ and $`8cA^2\le N`$. Then $`m\ge\max(a,17)`$. Divide the gap $`R=N-8cA^2`$ by $`2cP^2`$, with quotient $q$ and remainder $r$. Since $`R\lt8c((A+P)^2-A^2)`$ and $`a\le Pm`$,

```math
q\lt 8A/P+4\le16m+4\le m^2.
```

Write $`q=\sum_{i=1}^4 x_i^2`$ with nonnegative integral $x_i$. This uses Lagrange's four-square theorem, also immediate for positive $q$ from [Hirschhorn, 1982, p. 61, equation (1.1)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/16D26E2474EC41A84BD6B9986662A6D3/S144678870002440Xa.pdf/div-class-title-a-simple-proof-of-jacobi-s-four-square-theorem-div.pdf#page=1) since the divisor one contributes. At zero take four zeros. Each $`x_i\le m`$, so both $`a+P(m-x_i)`$ and $`a+P(m+x_i)`$ are available. Their squares sum to $`2A^2+2P^2x_i^2`$. The four pairs give $`S=8A^2+2P^2q`$, proving (1). This step uses no coprimality or distribution estimate.

**Vote accounting.** Take $n=2N$. If each square uses $`2cw^2-1`$ vertices and contributes $`c(w^2-1)`$ votes, the eight together use $`2cS-8`$. Add $8+2r$ nonvoting isolates. The resulting counts satisfy

```math
n=2N,\qquad b=cS-8c,\qquad N-b=8c+r\le 8c+2cP^2-1. \qquad (2)
```

**Formal scope.** [Packing.lean](Packing.lean) proves (1) including the choice of $m$ and the four squares via `Nat.sum_four_squares`. Its `ledger` proves (2) from the vertex and vote equations. The graph interpretation needs a separate local proof. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reports only `propext`, `Classical.choice` and `Quot.sound` for `Headless.pack` and `Headless.ledger`. From the checkout root, with built dependencies at the indicated location, run

```sh
d=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-original
cd lean
export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
"$HOME/.elan/bin/lean" -j1 -t0 -DwarningAsError=true "../$d/Packing.lean"
```
