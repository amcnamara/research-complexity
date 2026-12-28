# A gap between two binary precisions

**Integer lemma for the fixed clock.** Write $x=i+1$ for the height of index $i$. With the original $`d\ge2`$ put $p=2d$ and $k=p-1$. Use the actual area

```math
F(x)=\big((x+1)^d+2(x+1)\big)^2.
```

Define $`f(x)=F(x)`$ for $`x>0`$ and $`f(0)=0`$ solely to omit one term in a list of three. This convention contributes no graph for that slot. Take

```math
C=(p+8)2^k,\qquad 2^B>4(C+p),\qquad G=pt+B,\qquad 2G\le L,
```

where $`B,t,L`$ are nonnegative integers. Set

```math
X=2^L,\qquad Q=2^{L-t},\qquad S_0=2^{L-G},\qquad Z=2^{G-t}.
```

Suppose $`0\lt H\le X`$ and $`Q\mid H`$. For each of three integers $`0\le x_i\lt H`$ suppose there is a multiple $`u_i\in[0,X]`$ of $Q$ satisfying these conditions.

1. $`u_i\ne H`$ and $`|u_i-x_i|\le S_0`$.
2. If $`u_i>0`$ then $`0\lt x_i\le u_i`$ and either $`x_i=u_i`$ or $`u_i-x_i\ge Z`$.

Then $`\sum_i f(x_i)\ne F(H)`$. The approximations are for the leading powers only. The lower terms of $F$ will decide one case.

## The grid forces equality of leading powers

For every integer $`0\le x\le X`$,

```math
0\le f(x)-x^p\le CX^k.
```

At zero this follows by definition. For positive $x$, expand $`F(x)`$ into $`(x+1)^p+4(x+1)^{d+1}+4(x+1)^2`$. The change in the first term from $`x^p`$ is at most $`p(2X)^k`$ by factoring the difference of powers. Both remaining exponents are at most $k$. Similarly $`|u_i^p-x_i^p|\le pS_0 X^k`$.

Suppose there were equality of areas. For $`W=(C+p)S_0X^k`$ the difference between $`H^p`$ and the sum of the rounded powers is at most $4W$. But

```math
4W\lt2^B S_0X^k=Q^p,\qquad 3CX^k\lt2^B X^k=Z Q^k.
```

These identities use $G=pt+B$. The difference is a multiple of $`Q^p`$, so

```math
u_1^p+u_2^p+u_3^p=H^p. \qquad (1)
```

## Count the nonzero rounded terms

Zero positive terms are impossible. One would equal $H$, excluded by hypothesis. Two contradict Fermat's Last Theorem for exponent $`p\ge4`$. For an odd prime divisor at least five, apply [Wiles, Theorem 0.5](https://metaphor.ethz.ch/x/2026/hs/401-3005-00L/texts/wiles_1995_paper.pdf#page=7) to the corresponding powers with the target negated, using the [Taylor–Wiles companion](https://annals.math.princeton.edu/1995/141-3/p02). The classical exponents [three](https://github.com/leanprover-community/mathlib4/blob/c44e0c8ee63ca166450922a373c7409c5d26b00b/Mathlib/NumberTheory/FLT/Three.lean#L743) and [four](https://github.com/leanprover-community/mathlib4/blob/c44e0c8ee63ca166450922a373c7409c5d26b00b/Mathlib/NumberTheory/FLT/Four.lean#L298) cover divisibility by three and powers of two. This use of Fermat's Last Theorem concerns **exactly two** positive terms.

Thus all three survive. If one proper rounding occurs, then for that term

```math
u_i^p-x_i^p\ge (u_i-x_i)u_i^k\ge ZQ^k>3CX^k.
```

The other two changes are nonnegative. Equation (1) then gives $`\sum_i f(x_i)\lt H^p\le F(H)`$, impossible.

In the last case every rounding is exact. The ratio

```math
\frac{F(x)}{x^p}=\left(\left(1+\frac1x\right)^d+\frac{2}{x^{d-1}}\left(1+\frac1x\right)\right)^2
```

decreases strictly for positive $x$. Hence $`F(x_i)H^p>F(H)x_i^p`$ at every term. Sum and use (1) to obtain $`\sum_i f(x_i)>F(H)`$, also impossible.

## Machine check

[Isolation.lean](Isolation.lean) proves `Deadline.isolate` for three slots from the point hypotheses, the two strict margins and the explicit hypothesis `FermatLastTheoremFor (k+1)`. The missing slot has $`x_i=u_i=0`$. The theorem `Deadline.margins` derives the margins from the parameters above. Lean does not prove general Fermat here, nor does this lemma by itself derive the point hypotheses from the bit strings.

Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reports only `propext`, `Classical.choice` and `Quot.sound` for both declarations. With built dependencies in the indicated location run from the repository root

```sh
d=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-sums
cd lean
export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
"$HOME/.elan/bin/lean" -j1 -t0 -DwarningAsError=true "../$d/Isolation.lean"
```
