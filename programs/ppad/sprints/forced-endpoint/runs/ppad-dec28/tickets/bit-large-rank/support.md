# Charging ordinary answers only where a test is reached

The [reader and law](path.md) are unchanged. Here is a necessary condition on **every** successful reader, even when costs vary by history and size is an arbitrary polynomial. It also gives another sufficient condition for the requested reply bound.

## Restricted representations of answers

For each ordinary node $v$ let $`D_v`$ be its actual support, the set of inputs reaching it. Given its answer $a$ let $`\lambda_{v,a}`$ be the minimum sum of absolute coefficients of a real combination of characters that equals the answer indicator **on** $`D_v`$. Values outside that support are unrestricted. These minima exist by finite-dimensional compactness after bounding the norm by the cost of a full-cube representation. Use only possible answers, so $`\lambda_{v,a}\ge1`$.

At each ordinary node choose any positive probabilities $`p_{v,a}`$ on the possible answers summing to one. Define the following random cost on the actual path, with independent coins fixed before taking supports.

```math
C=\sum_{(v,a)\ \mathrm{ordinary}}\log_2(\lambda_{v,a}/p_{v,a}).
```

No condition on the formulas is needed for

```math
|1-2e|\le\Pr[C\gt n-k-t]+2^{-t}\quad(t\ge0),\qquad\space
\mathbb E C\ge |1-2e|(n-k)-1/\ln 2\quad(k\le n).\qquad (8)
```

In particular using true conditional answer probabilities, the expected part of $C$ for the probabilities is the sum over reached ordinary nodes of their conditional binary entropies in expectation, at most the expected number of ordinary replies.

**Proof.** Assign auxiliary mass one to the root. Use the chosen probabilities at ordinary splits, divide equally at affine splits with two possible answers and pass everything to the child at forced splits. The auxiliary masses $`q_\pi`$ of possible leaves sum to one. A nonforced affine question is independent of the previous affine rows on that path. Otherwise its answer is already determined by their answers. Thus at most $k$ affine splits halve the auxiliary mass on any path.

The product of the selected ordinary representations and the exact affine reply indicators on a path $`\pi`$ equals its leaf indicator everywhere. Indeed the first deviation puts a zero into the product, and up to that point the input belongs to the required supports. Each affine reply indicator has coefficient norm at most one, and products multiply the norm bounds. By the character calculation in [the reduction](path.md) the absolute signed mass at that leaf is at most

```math
2^{-n}\prod_{(v,a)\ \mathrm{ordinary}}\lambda_{v,a}\le\space
2^{k-n+C(\pi)}q_\pi .
```

Sum over leaves of cost at most $`n-k-t`$, and on the others use actual probability as the bound. This proves the first inequality, also after averaging over independent coins. Integrating the probability lower bound from cost zero to $`n-k`$ gives the second.

## A consequence for overlapping patterns

At $v$, as in [the count bound](path.md), one answer can be written as the event that a required affine system holds and no forbidden pattern holds. On $`D_v`$ intersected with that required system let $`J_v`$ be the set of **distinct positive counts** of forbidden patterns holding. If the node has at most $S$ forbidden patterns, put

```math
B_v=\sum_{j\in J_v}\log_2(1+S/j).
```

The required-system indicator times

```math
\prod_{j\in J_v}(1-Y/j)
```

is an exact extension for this answer, where $Y$ is the count. The count is a sum of at most $S$ affine indicators and has coefficient norm at most $S$. Thus the extension costs at most $`2^{B_v}`$. Subtracting it from one costs at most $`2^{1+B_v}`$. With equal probabilities on possible answers, (8) implies

```math
\mathbb E\sum_{v\ \mathrm{ordinary\ reached}}(2+B_v)\ge\space
|1-2e|(n-k)-1/\ln 2.\qquad (9)
```

This applies also to the more general affine forbidden systems of the count bound. In particular, for polynomial $S$, $`k=\lfloor n/2\rfloor`$ and error at most $`1/3`$, one needs

```math
\mathbb E\sum_{v\ \mathrm{ordinary\ reached}}(1+|J_v|)=\Omega(n/\log n).
```

Hence the desired bound on replies holds if this expectation is at most a constant times the expected number of ordinary replies, even with arbitrarily many matching terms on some inputs. For example the same positive multiplicity on every matching input at a reached node gives only one positive count however large its value. Equalities need only hold on the feasible prefix. The result also holds when all but a bounded number of positive values lie near $S$ and the remaining sum of the logarithms is $`O(\log n)`$ at each reached node.

The cost depends on the range of counts over possible continuations at a reached node. Substituting the single count realized on the sampled input into (9) is unjustified. Large raw overlap alone need not force a large minimum representation cost. One needs to bound **some** valid representations of the same tests. The [example with indispensable terms](limits.md) has many different counts yet depends on few coordinates.

## A balanced test with high cost for both answers

The minimum norms in (8) can be large even on a feasible prefix with both replies common. Take $`t=2^w`$, $`n=tw`$ and first fix any $`\lfloor n/2\rfloor`$ of the $x$ bits by affine questions. On each such history use the OR of $t$ disjoint ANDs of width $w$ on the $y$ bits. The zero probability is $`(1-1/t)^t`$, tending to $`\exp(-1)`$. On a single block the indicator that the AND is false has constant Fourier coefficient $`1-1/t`$ and $`t-1`$ nonconstant coefficients of magnitude $`1/t`$. Norms multiply on disjoint variables, so the zero indicator has norm $`(2-2/t)^t`$.

Any extension from this prefix can be restricted further by fixing the remaining $x$ bits. This leaves the indicated function of $y$ and cannot increase Fourier coefficient norm, since each character restricts to a signed character. Hence the minimum extension cost for zero is exactly this norm. For one it is at least this norm minus one. Both logarithms have order $`n/\log n`$ at a **single** ordinary reply. This rules out bounding each cost in (8) by $`O(\log n)`$ merely from polynomial size and balance. The test only reads $y$ and is not a successful predictor.
