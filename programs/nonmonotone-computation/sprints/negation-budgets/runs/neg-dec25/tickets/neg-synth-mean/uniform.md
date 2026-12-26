# When the coins must be generated

**Consequence for the supervisor's [one-output calculation](https://github.com/amcnamara/research-complexity/blob/48f8e9b7a484c959a84af850a2afb65300bb1dd2/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-050558-mean.md).** An arbitrary law over circuits and a polynomial-time sampler driven by fair bits give different conclusions at the exact mean budget. The following concerns conversion of a **description**. It uses the supervisor's finite comparison and [Fathi, Theorem 71A](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=69) as inputs. The deduction has no independent review yet.

## The same task at nearby prices

Put $`R=2^j`$, $n=2R-1$ and $`\Delta=j/(3(R-1))`$ for positive integers $j$. The input to the sampler is a description of an ordinary circuit on $n$ inputs with one Boolean output, including its input list, of length $`L\ge n`$. Promise that its function is feasible with $j$ NOTs at arbitrary size. The sampler is one randomized polynomial-time machine with a worst-case time bound on **all** descriptions. It prints one deterministic Boolean DAG independent of the eventual evaluation input. Its only random source is independent fair bits. On each feasible description require success at least $2/3$ on each input and a bound on the expected **syntactic** NOT count $Q$ of the printed circuit. Binary AND and OR, wires, constants, sharing and input NOTs have the conventions of the supervisor calculation. Output size is automatically polynomial in $L$.

For all sufficiently large $j$, the following statements concern a sampler working for every such description.

| Upper bound on $`\mathbb E Q`$ | Existence |
|---|---|
| $j/3$ | Impossible, even on a simple feasible parity family |
| $`j/3+\Delta/2`$ | Equivalent to $`\mathrm{RP}=\mathrm{NP}`$ |
| $`j/3+\Delta`$ | Unconditional by [shifting errors](paths.md) |
| $`j/3+3\Delta/2`$ | Unconditional by rounding the universal error guarantee |

The [path construction](paths.md) resolves the exact transition price left open in the first version. Its improvement below that price is exponentially small. The inverse-polynomial gap to the second row still matters. This is a statement about **selection from descriptions**. The nonuniform equivalence in the supervisor calculation continues to allow arbitrary probabilities.

## Why equality forces the coin mass

Let a specified domain contain an increasing chain with $`D=2^j-1`$ falls of the required answer, and let $`j\ge1`$. Suppose success on each specified input is at least $`(1+\gamma)/2`$ and $`\mathbb E Q\le\gamma j`$. Each falling pair is correct at both ends with probability at least $`\gamma`$ by a union bound, evaluating the **same** drawn circuit at both ends. On any draw the word entering the NOTs never decreases lexicographically along a chain. With earlier NOT inputs fixed each next input is monotone, as is the output on a fixed word. Each correctly answered fall requires a strict increase, so the draw covers at most $`\min(D,2^Q-1)`$ falls. This is the counting step of [Morizumi, Theorem 2](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1799-13.pdf#page=3) with a variable budget.

```math
\gamma D\le\mathbb E\min(D,2^Q-1)
\le (D/j)\mathbb E Q\le\gamma D.
```

The middle inequality is strict on every draw with $Q$ outside $`\{0,j\}`$. For $`0\lt Q\lt j`$ this follows since $`(2^Q-1)/Q`$ is the strictly increasing mean of the first $Q$ powers of two starting at one. For $`Q\gt j`$ the numerator has stopped at $D$. All inequalities must be equalities. Thus

```math
\Pr[Q=j]=\gamma,\qquad \Pr[Q=0]=1-\gamma.
```

On that chain every positive-cost draw of positive probability must also cover all $D$ falls. This conclusion says nothing about exactness on other inputs.

For the first row take the ordinary odd-weight predicate on $2R-1$ bits. It has $R-1$ falls along a maximal chain. It is feasible with $j$ NOTs. Compute the thresholds on input weight monotonically, bisect the $R$ values of half the weight rounded down and select the corresponding odd threshold. Each bisection level uses one shared NOT. With $`\gamma=1/3`$ the required mass is impossible for any bounded number of independent fair bits. Padding each random tape to the maximum length makes all event probabilities dyadic. The same obstruction already occurs for complementation on a single input bit with $j=1$. An external draw with probability one third of the exact circuit and equal probabilities of the two constants attains equality. Unbounded fair-bit rejection sampling with finite expected time can also realize one third.

## Why the middle price has a complexity criterion

**Necessity.** In [the finite comparison](https://github.com/amcnamara/research-complexity/blob/48f8e9b7a484c959a84af850a2afb65300bb1dd2/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-050558-mean.md#a-finite-comparison) use $`R=2^j`$. The price inequality from that calculation gives

```math
\Lambda_R=\mathbb E\min(1,(2^Q-1)/R)
\le \frac{R-1}{jR}\mathbb E Q
\le \frac13-\frac1{6R}.
```

Here the printed circuits are already bounded by a polynomial in the description length. Use gap $`\eta=1/(6R)`$ and $`M=\lceil36(n+1)/\eta^2\rceil`$ independent runs of the proposed sampler. The proof of the finite comparison gives simultaneous success of the sampled construction except with probability at most $`2^n\exp(-M\eta^2/18)\lt1/3`$.

For this implication it matters that a list can be **compiled** efficiently even though recognizing a simultaneously good list might be hard. Discard outcomes with $`Q\gt j`$. Among the retained outcomes compute their number $K$, their total capacity $`T=\sum(2^Q-1)`$ and the width $`w=\lfloor T/R\rfloor+1`$. If $`K\lt w`$, output a constant. Otherwise the supervisor's cuts, thresholds and bisection depend only on this list and those counts. In particular the within-cell offset is $`\lfloor(K-w)/2\rfloor`$. Enumerating each retained word uses at most $R$ possibilities per circuit. All gate descriptions can be written in polynomial time in $L$, including on bad lists. No truth table or check of the promise enters the compiler. Good lists give one exact answer on every input with at most $j$ NOTs.

Take $p=j+1$ and $c=1$ in [Fathi, Theorem 71A(ii), pp. 69–71](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=69). Then $B=R-1$ is automatic for at most $j$ NOTs. The description promise, length, simultaneous success and running time match. Hence $`\mathrm{RP}=\mathrm{NP}`$.

**Sufficiency.** Under that equality the [construction in the proof of Theorem 71A](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=71) has guarded comparisons enforcing at most $j$ NOTs on every branch and simultaneous failure at most $`2^{-n}`$. The small failure bound is important. Simply diluting a two-thirds-success constructor by one third would miss the required advantage.

Round $1/3+1/(12(R-1))$ upwards to a multiple $u$ of $1/(16R)$. Use the constructor with probability $u$ and a fair constant otherwise. Since $`u\le1/3+1/(6(R-1))`$, the mean charge is at most the middle price. The pointwise advantage is at least $`u(1-2^{1-n})\ge1/3`$ eventually. This uses $j+4$ bits for the switch and one additional bit for the default.

## Why the higher price is unconditional

[Fathi, Theorem 47 and Corollary 48, p. 33](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=33) give at most $j$ NOTs per draw with error $1/(n+1)$ or less on **any** supplied circuit. The proof at these lengths uses a uniformly chosen layer or a cyclic start among $R$ positions and a fair bit. Its layer tests and bisection can be written in polynomial time from the description. Its advantage is at least $1-1/R$.

Set $`u_0=R/(3(R-1))`$ and round up to a multiple of $1/(16R)$ for the probability of using this procedure. Otherwise return a fair constant. Advantage is at least $`u_0(1-1/R)=1/3`$. Mean charge is at most $`ju_0+j/(16R)\le j/3+3\Delta/2`$. This proves the final row without any class premise. If one can draw the exact rational probability $`u_0`$, then $`ju_0=j/3+\Delta`$ suffices. On the **infeasible** even-weight predicate there are $R$ falls. The same counting and price inequalities force this last mean charge, which explains the scale but supplies no lower bound at that price on the feasible promise.

## Verification

From `lean/` run `lean -DwarningAsError=true ../programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-mean/Saturation.lean` with Lean 4.19.0. [Saturation.lean](Saturation.lean) proves strict price, exact active mass for equally weighted draws and rational advantage, and the fair-bit contradiction. `#print axioms` reports only `propext` and `Quot.sound` for `strictPrice`, `exact_mass` and `no_fair_third`. The expected hit lower bound is an explicit input. The compilation and complexity implications are hand deductions.

Run `python3 -B thresholds.py` here. [The checks](thresholds.py) use rational arithmetic through $j=128$, the smallest one-bit case and a three-bit comparison of signed margins. They test the two rounded probabilities, price gaps and strict ratios. They neither simulate the complexity premise nor certify a universal circuit construction.
