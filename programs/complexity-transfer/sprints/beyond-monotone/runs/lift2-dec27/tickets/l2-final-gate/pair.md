# One unrestricted NOT on a span window

**ESCAPE · circuit · hand deduction.** The last NOT can be eliminated for the **worst-case window question**, losing a factor two in width and increasing size by at most a linear factor after doubling the input length. The argument uses one more column than two copies. It does not promise a cheap monotone simulation of an arbitrary individual circuit on its original domain.

## Finite comparison

Let $`H_t(n,d)`$ be the worst, over binary matrices with $n$ columns, one target and one interval of at most $d$ consecutive input weights, of the least gate count of a circuit with at most $t$ unary NOTs deciding whether the enabled columns span the target over the binary field. There is **one bit per column**. Answers in the interval must be exact. Outside it all answers are allowed. Count physical binary AND, binary OR and unary NOT gates, including producers and input complements, once each. Inputs, constants, wires, depth and reuse are free. Circuits are nonuniform. Write $`H=H_0`$. For $`n,d\ge1`$,

```math
H(n,d)+1\le n\big(H_1(2n+1,2d)+1\big).
\qquad (1)
```

If the circuit on the larger instance has $b$ binary gates and at most one NOT, the smaller instance needs at most $`n(b+1)-1`$ monotone gates. Neither direction here needs a lower-bound premise. Conversely, for $`1\le d\le n+1`$,

```math
H_1(n,2d)\le H(n+d,d)+2n^2+1.
\qquad (2)
```

Thus a growing polynomially tractable width on every large input order is equivalent for zero and one NOT at **some** fixed exponents. Given a one-NOT exponent $a$ on all lengths take half the available width at $`2n+1`$, rounded down, obtaining $`O(n^{a+1})`$ in (1). If the hypothesis holds only on lengths $N$ in a subsequence take $`n=\lfloor(N-1)/2\rfloor`$ and add disabled zero columns. There is no claim on intervening lengths.

## The two copies and the one new column

Fix a span question $f$ with columns $`a_i`$, target $`\tau`$ and interval $`[u,u+d'-1]`$, $`1\le d'\le d`$. Let $`X,Y`$ be all true and false words in that interval. Empty sides cost zero. Assume both nonempty. Use columns $`(a_i,0)`$ and $`(0,a_i)`$ for two independent words $`x,y`$, target $`(\tau,\tau)`$, and **one** column $`(0,\tau)`$ enabled by $z$. Their span predicate is
```math
G(x,y,z)=f(x)\land(f(y)\lor z).
```
Projection to the two coordinate blocks proves this identity even for lists with repetitions. All substitutions below use the interval
```math
[2u,2u+2d'-1].
```
Both $x$ and $y$ are always in the original interval. The lower endpoint can be anywhere. There is no test at an unpromised zero word.

Cut the last NOT at its output. Write $g$ for its monotone producer and $`F_0\le F_1`$ for the monotone continuations with that output fixed to zero or one. Both use at most $b$ binary gates each, retaining arbitrary sharing inside a copy. The producer itself is included in the budget. For a circuit without a NOT take $`F_0=F_1`$. Consider the tests
```math
A_y(w)=F_0(w,y,1),\quad y\in Y,\qquad
B_x(w)=F_1(x,w,0),\quad x\in X.
```
Every $`A_y`$ rejects **all** of $Y$, since fixing the NOT output to zero can only decrease the result. Every $`B_x`$ accepts **all** of $X$ by the other direction. On every pair $`(x,y)\in X\times Y`$,
```math
A_y(x)=1\quad\text{or}\quad B_x(y)=0 .
\qquad (3)
```
Indeed the real answers at $`(x,y,0)`$ and $`(x,y,1)`$ are zero and one. Failure of both alternatives would force $`g(x,y,0)=1`$ and $`g(x,y,1)=0`$, impossible by monotonicity. The comparison uses the actual producer on true and false inputs. It permits variation within a weight layer.

## A deterministic cover paying for only one side

Keep two residual sets initially $`X,Y`$. While both are nonempty, count the pairs in (3). Some column test $`A_y`$ accepts at least half the remaining positives, or some row test $`B_x`$ rejects at least half the remaining negatives. In the first case record that $`A_y`$ and remove those positives. In the second record that $`B_x`$ and remove those negatives. This follows by summing the two indicator matrices. It continues to hold under arbitrary preceding removals.

As soon as a side is exhausted, take the OR of its recorded tests for the positive side, or the AND for the negative side. The tests on the other side are unnecessary. The one-sided guarantee is still on the **full** opposite set. With $M$ initial words on the exhausted side the number used is at most $`\lceil\log_2(M+1)\rceil`$ since each use leaves at most half, rounded down. Here $`M\le2^n-1`$ because the other side was nonempty. At most $n$ copied tests and $`n-1`$ binary combining gates suffice. The choices are hardwired. This proves (1).

The selector and (3) specialize the supervisor's [one-port argument](https://github.com/amcnamara/research-complexity/blob/4ef2d0662ca94ead7cea261742b9c05004a54c87/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/one-port.md#one-padding-choice-for-all-tests) at `4ef2d0662ca94ead7cea261742b9c05004a54c87`. The removal step uses [GLOBAL's one-sided covering idea](https://github.com/amcnamara/research-complexity/blob/72dc226a251f243d061c39d56b994baff7cd64f8/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-same-host/relative.md#uniform-one-sided-tests). Here the input is already a span question. The direct sum and single bypass column place the entire four-test comparison in a weight interval of exactly twice the width. Removing either side at each step avoids fixing distributions, and no total extension of the window is needed.

## Reverse comparison and the endpoint

For (2) take a length-$`2d`$ interval starting at $u$, truncating it if necessary. Compute the monotone threshold $`T=[|x|\ge u+d]`$ with the usual table for successive prefixes. At most $`2n^2`$ binary gates suffice, including all prefix thresholds. Add $d$ zero columns each enabled by **the same** $`\neg T`$. Both halves now have weight in $`[u+d,u+2d-1]`$ after padding, and the target condition is unchanged. Intersect with the attainable weights if needed. This proves (2) at the stated physical price.

For the forward test the two mixed assignments differ by just the bit $z$. At one endpoint of the test choose a true word of weight $u$, and at the other a false word of weight $`u+d'-1`$. The four substitutions for these and their same-sign tests include two true words at $`z=0`$ of combined weight $`2u`$, and two false words at $`z=1`$ of combined weight $`2u+2d'-1`$. Both endpoints can really occur, for instance for the predicate $`x_1`$ with $`u\ge1`$ and $`u+d'-1\le n-1`$. A width of $`2d'-1`$ cannot contain these tests for this substitution with any fixed extra padding. If the top weight is dropped, the all-false guarantee of $`A_y`$ is no longer supplied there. If the bottom is dropped, the all-true guarantee of $`B_x`$ can fail. Thus from width $W$ the guaranteed width by this exact construction is $`\lfloor W/2\rfloor`$. This prices a particular reduction. No cost lower bound for arbitrary window simulations is inferred.

Nor can one fix the NOT even on a single layer in every given circuit. For $`f(x)=x_1`$, let the producer be $`x_2`$ and the output be
```math
(x_1\land x_2)\lor((x_1\lor x_2)\land\neg x_2).
```
It computes $`x_1`$ everywhere, a span predicate with one nonzero column. On every interior layer one true word loses acceptance at cut zero and one false word loses rejection at cut one. Extra variables can be ignored. The predicate itself costs no gates monotonically.

## Checks

[Pair.lean](Pair.lean) checks (3) given monotonicity of the producer between the two inputs, the two-sided averaging step on finite sets, the halving estimate and the copied gate arithmetic. Use indicators for the two summands in the averaging step. The four declarations used only subsets of `propext`, `Classical.choice` and `Quot.sound` with Lean 4.19.0, trust level zero, warnings fatal and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The identification of the actual gate values, wiring of the selected tests, and span substitutions are hand proofs.

[The finite checks](pair.py) enumerate 128,000 paired words on three-column binary matrices with two rows, 14,592 reverse padding cases, five valid local cuts and all 19,683 covers on three true and three false indices. The script tests both fixed cuts on 36 interior layers. The 120 endpoint controls use the following actual modifications of the correct answer. OR the answer with the top weight threshold to spoil rejection at the top, or AND it with the threshold one above the bottom to spoil acceptance at the bottom. Each modifies only the removed endpoint within the interval. On the example the paired answer before modification is monotone.
