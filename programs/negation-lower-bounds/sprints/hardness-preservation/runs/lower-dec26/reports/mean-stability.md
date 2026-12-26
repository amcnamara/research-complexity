# Which draws pay for pointwise advantage?

**Hour four · supervisor candidate for [compare](../../../../../OBLIGATIONS.md).** Under the same sparse matching premise as the native bound, a law near the least possible leading mean NOT cost must put approximately its advantage in high-budget draws. On one common distribution of inputs those draws are nearly always correct and use almost all of a specified number of distinct output falls. At pointwise success two thirds, a law of mean NOT cost at most $`(\log_2 n)/3+O(1)`$ has variance at least $`(2/9-o(1))\log_2^2 n`$.

The [earlier mean-cost conversion](https://github.com/amcnamara/research-complexity/blob/aed1225851a1d86fa5278984163efc98e3225712/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-050558-mean.md) already gives the integer equivalence for arbitrary targets at inverse polynomial pointwise advantage. Its truncated capacity is essential here. The extra conclusion is a constraint on the individual draws of a nearly optimal law, even for average success on one fixed test distribution. It does not improve the deterministic NOT exclusion.

## Statement

Use the [fixed family](https://github.com/amcnamara/research-complexity/blob/aed1225851a1d86fa5278984163efc98e3225712/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host/family.md) at every sufficiently large length $n$, or native HALF-CLIQUE at every large order $v$ with $`n=\binom v2`$. The threshold is $`\lceil v/2\rceil`$. For K3 use $`v=\lfloor\sqrt{n/8}\rfloor`$ and pin opposite trees and the ignored inputs to expose the graph. Its edge count is asymptotic to $`n/16`$. All logs are binary.

Assume the [positive matching premise](https://github.com/amcnamara/research-complexity/blob/aed1225851a1d86fa5278984163efc98e3225712/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-density/review.md) on one sequence of degree-at-most-three hosts, with exponential positive cost in shore size at every sufficiently large side. Fix $`A\ge1`$. There are a balanced distribution $`\mu_n`$ on full words and an integer

```math
H=\log n-\log\log n+O_A(1),\qquad B=2^H-1
```

chosen before the circuit law. A draw is a nonuniform one-output DAG with binary AND and OR and unary NOT including input negations, counting shared gates once with free constants, fan-out and wires, arbitrary depth and redesign. An input-independent finite law has mean size at most $`n^A`$, arbitrary per-draw size and random NOT count $q$. Let the success probability averaged over the law and independently over $`\mu_n`$ be at least $`(1+\gamma)/2`$, $`0\le\gamma\le1`$. Pointwise success suffices.

Fix any topological order for each draw. On the support of $`\mu_n`$, sort the distinct attained keys lexicographically, with NOT inputs in that order followed by the actual output. Let $d$ count adjacent one-to-zero output changes on this list. Write

```math
\begin{aligned}
\pi&=\Pr(q\ge H),&
e&=\Pr(q\ge H\text{ and the draw errs on the sampled word}),\\[0pt]
g&=\mathbb E[\mathbf{1}_{q\ge H}(1-d/B)_+],&
W&=\mathbb E q-H(\gamma-\eta),\qquad \eta=2n^{-3}.
\end{aligned}
```

Then

```math
\frac14\mathbb E[q\mathbf{1}_{q\lt H}]+\mathbb E[(q-H)_+]+H\max\{2e,g\}\le W ,
\qquad
-3W/H-\eta\le\pi-\gamma\le W/H . \qquad (1)
```

## One distribution for every draw

Use the [reviewed selector and panel projection](https://github.com/amcnamara/research-complexity/blob/aed1225851a1d86fa5278984163efc98e3225712/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-density/review.md). Take matching side $`h=\lceil C_A\log n\rceil`$ for a sufficiently large constant and prune irrelevant edges. The graph becomes the OR of $`B_0=\lfloor v/4\rfloor\lfloor v/(12h)\rfloor=\Theta_A(n/\log n)`$ disjoint copies of the same matching bit. Set $`H=\lfloor\log(B_0+1)\rfloor`$, keep $B$ copies and pin the others low.

Choose laws $Y,Z$ on matching yes and no words such that every positive test of size at most $`n^{A+3}`$ has expected value on $Y$ at most its expectation on $Z$ plus $`n^{-4}`$. Here is the price argument, also used for [the simulation team's fixed-weight pair](https://github.com/amcnamara/research-complexity/blob/aed1225851a1d86fa5278984163efc98e3225712/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-laws/native.md). If the laws did not exist, finite minimax on pairs of opposite words would give a mixture of those tests whose minimum yes mean exceeds its maximum no mean by at least $`n^{-4}`$. Sample $`O((h+1)n^8)`$ independent tests. The bounded-trial inequality and a union bound over at most $`2^{3h}`$ words preserve the common midpoint separation for a fixed sample. Thresholding the resulting votes by positive prefix counting costs quadratically many gates in sample length. Including the sampled circuits, this is below the exponential premise for $C_A$ large enough. The polynomial degree is independent of $C_A$.

At position $i$ take all earlier copies independently from $Z$, the current copy from $Y$ for $`P_i`$ or $Z$ for $`Q_i`$, and all later copies zero. Each forward link has the same gap against the same price by fixing the background. From $`Q_i`$ to $`P_{i+1}`$ one can keep the first $i$ copies and raise the next from zero, so there is no drop in any positive test. Use the uniform mixture of the $2B$ laws as $`\mu_n`$. The sequence uses shared intermediate marginals as in [the alternating construction](ballot-links.md).

## A signed bound on a single circuit

Let $f$ be the actual output and $R$ the number of falls through the current key. Both $R$ and $`R+f`$ are nondecreasing on the key list. Each threshold is an empty, full or nontrivial suffix. For a nontrivial suffix, [freeze at its first key](https://github.com/amcnamara/research-complexity/blob/aed1225851a1d86fa5278984163efc98e3225712/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/address.md). Replace each NOT by the complement of its address bit, and fold its saved input backward into the final comparison, using OR for address zero and AND for one. The initial comparison is the frozen output for final bit one and constant one otherwise. Before the first mismatch frozen inputs agree with actual ones, and the first mismatch decides the test. Each removed NOT funds one fold. No off-support correctness is needed.

For a draw of size at most $`n^{A+3}`$ define its signed accuracy by $`a=2\Pr_{\mu_n}[\mathrm{correct}]-1`$. Since the test distribution is balanced,

```math
 Ba=\sum_i(\mathbb E_{P_i} f-\mathbb E_{Q_i} f)
 \le B(d+1)n^{-4}+d .
```

Indeed the $`d+1`$ thresholds of $`R+f`$ each cost at most the forward gap per link. For $R$ with the opposite sign, $`\mathbb E_{Q_i}R\le\mathbb E_{P_{i+1}}R`$ cancels all but the endpoints, at cost at most $d$. This is the occupied-key calculation of [the earlier graph restriction](face-runs.md) used on one fixed distribution. When $`d\ge B`$ use $`a\le1`$ directly. Otherwise the additive error in $a$ is at most $`n^{-3}`$. Markov's inequality for larger draws costs at most another $`n^{-3}`$ in replacing their signed accuracy by the nonnegative bound $`\min(1,d/B)`$. The same total allowance $`\eta`$ works on any subset of draws without conditioning.

## Stability and a sharp leading coefficient

There is at most one fall between successive NOT addresses, so $`d\le2^q-1`$. For $`q\lt H`$ and $`H\ge3`$,

```math
\frac dB\le\frac{2^q-1}{2^H-1}\le\frac{3q}{4H}.
```

For positive $q$ use monotonicity of $`(2^q-1)/q`$ up to $`H-1`$ and $`1/(2(H-1))\le3/(4H)`$. Zero is immediate. Write $`l=\mathbb E[q\mathbf{1}_{q\lt H}]`$ and $`u=\mathbb E[(q-H)_+]`$. The high draws contribute exactly $`\pi-2e`$ to signed accuracy. The capacity estimate instead charges them $`\pi-g`$ before the common error allowance. Thus

```math
\gamma\le \pi-\max\{2e,g\}+\frac{3l}{4H}+\eta,\qquad
\mathbb E q=H\pi+l+u.
```

Subtract to obtain (1). In particular $`l\le4W`$ gives the lower estimate for $`\pi`$.

Fix $`0\lt\gamma\lt1`$ and suppose $`\mathbb E q\le\gamma\log n+O(1)`$. Then $`W=O_A(\log\log n)`$, with dependence also on the additive constant. So $`\pi=\gamma+O(\log\log n/\log n)`$. On the high draws, conditional average error on $`\mu_n`$ and conditional expected relative shortfall of $d$ from $B$ both have that same vanishing order. This does not imply pointwise correctness of a selected draw. Since $`\mathbb E q^2\ge H^2\pi`$,

```math
\mathrm{Var}(q)\ge \gamma(1-\gamma)(\log n)^2-O(\log n\log\log n).
```

Under the separate ordinary polynomial-size assumption and [fixed-saving upper bound](https://github.com/amcnamara/research-complexity/blob/aed1225851a1d86fa5278984163efc98e3225712/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-budget/budgets.md), mix an exact circuit with probability $`\gamma`$ and a fair constant otherwise. Use the lower bound for the exact circuit to see its count is $`(1+o(1))\log n`$. The mixture meets the pointwise requirement and matches the variance coefficient at a sufficiently large fixed size exponent. External randomness is free. This does not implement the choice using a bounded fair tape.

**Verification.** [Finite controls](mean_stability.py) test 121,536 lists of small score marginals satisfying the bridge inequalities, with 26 equalities and 124 separate failures when bridges are removed. They also check 3,237 integer comparisons and 32,257 abstract three-draw laws. [Lean with Std](MeanStability.lean) checks four arithmetic declarations at trust zero with warnings fatal. The distribution, positive circuits, approximation and asymptotic deductions are hand arguments. Independent review and priority remain open.
