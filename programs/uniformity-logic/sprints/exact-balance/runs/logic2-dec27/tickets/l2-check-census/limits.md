# From separate limits to uniform error

This is an independent check of the last limit in the [pinned reverse implication](https://github.com/amcnamara/research-complexity/blob/89f9e1de27be716996a0f8f5e3fec8776de91c21/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-census/uniform.md#from-single-deadlines-to-mixed-counts). The possible failure is a sequence of ever longer tables on which convergence starts arbitrarily late. The proof below gives a single bound that still applies on such a sequence.

## A bound for each error

Write $k$ for the bit length of a valid table $e$, $L$ for the mixed length, and $`S(L)=2^{L/2}/\sqrt L`$ for $`L\ge 1`$. For every pair $`2j+c=L-2k-2`$ with $j,c$ nonnegative let $`H=2^c`$. Take the contributions with $`(k+1)H\le L`$ exactly as in the parent. Clip the other estimates to $`[0,2^j]`$. There is no test for whether an error guarantee has started.

If any pairs remain after removing the exact ones, let $m$ be their largest word length and $h$ its deadline. The full bin has a last word length with deadline either one or two, so that length is exact since $`2(k+1)\le L`$. The deadline at $`m+1`$ is $`h/4`$. Consequently

```math
L\lt(k+1)h\le4L,\qquad 2m=L-2k-2-\log_2 h.
```

At offset $`i\in\{0,\ldots,m\}`$ let $`x(L,e,i)`$ be the **signed** error of the clipped estimate at word length $`j=m-i`$ and deadline $`4^i h`$, divided by $`S(L)`$. Extend by zero for all absent offsets, empty bins and $`L=0`$. The signed sum over the offsets is exactly the normalized mixed error for positive $L$.

Write $`w=2^m/S(L)`$. The full range of possible errors after clipping gives

```math
\lvert x(L,e,i)\rvert\le w\,2^{-i},\qquad
4\cdot4^k w^2=L/h\lt k+1.
```

In particular $`w\le(3/4)^k`$. For instance, $`k+1\le 4(9/4)^k`$ follows by induction, and clearing the positive factor $`4\cdot4^k`$ gives the squared inequality. Thus the bound

```math
\lvert x(L,e,i)\rvert\le(3/4)^k(1/2)^i
```

holds at **every** size. It requires no accuracy on an individual term. The argument also covers signed numerical outputs far outside the population range before clipping.

## The order of the limits

Fix $e$ and $i$. As $L$ tends to infinity the length-zero pair eventually has $`(k+1)2^{L-2k-2}\gt L`$. Thus $m$ exists and $`\log_2 h=\log_2 L+O_e(1)`$. It follows that $`j=m-i`$ tends to infinity and $`(j+1)/L`$ tends to one half. Eventually

```math
\frac{2\cdot4^i}{k+1}\le\frac{4^i h}{j+1}
\le\frac{16\cdot4^i}{k+1}.
```

This single compact interval contains all the relevant ratios for that offset, even when the parity of $L$ alternates. By assertion (iii) the absolute error divided by $`2^j`$ tends to zero there. Clipping cannot increase that error. The multiplier $`2^j/S(L)=w\,2^{-i}`$ is bounded. Hence $`x(L,e,i)`$ tends to zero. No interchange of the quantifier over descriptions with that assertion has been made.

For fixed $e$, apply dominated convergence for series to the signed terms. The bound sums to $`2(3/4)^k`$ over offsets. The result tends to zero for this $e$ and its absolute value never exceeds this same bound. Given any positive tolerance, choose $K$ with $`2(3/4)^K`$ below it. The bound covers every table of length at least $K$. There are only finitely many shorter binary tables, so the individual limits have a common eventual threshold on those. This proves uniform convergence, including sequences of tables whose lengths grow as slowly as desired. The proof takes a supremum over descriptions. Summing the bound over all binary descriptions would lose the argument. Neither $K$ nor the threshold is used by the procedure.

## Formal scope and replay

[Uniform.lean](Uniform.lean) is independent of the parent's files.

* `CensusCheck.weight` proves the bound on $w$ from the cleared inequality.
* `CensusCheck.oneCode` applies Mathlib's `tendsto_tsum_of_dominated_convergence` to signed rows.
* `CensusCheck.allCodes` proves the uniform quantified conclusion for any index type with finite sets of short codes, given the displayed envelope and convergence at each fixed code and offset. It quantifies the eventual threshold before the code. In particular the code can vary with $L$.

The interpretation of the rows, the bound from clipping and the application of (iii) to the displayed compact interval are hand deductions. There is no assumption that convergence rates are computable. These declarations do not implement or assert existence of an estimator.

```sh
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-census
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 --stdin < "../$here/Uniform.lean"
)
```

Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The three axiom reports each list `propext`, `Classical.choice` and `Quot.sound`.
