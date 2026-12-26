# A strict improvement with bounded fair coins

**Decision for the mean-budget comparison.** The transition price left unresolved in [the first version](https://github.com/amcnamara/research-complexity/blob/8b2db1c8f72d03f480ba228a4de7264057abfb21/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-mean/uniform.md) is attainable. In fact a uniform fair-bit sampler beats it by an exponentially small amount. The construction gives a strict improvement on the universal error of [Fathi, Corollary 48](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=33) on the **feasible** promise. The improvement is too small to trigger [Theorem 71A(iii)](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=69), which requires an inverse-polynomial improvement in description length on all feasible descriptions.

## Statement

Fix $`j\ge1`$, $`R=2^j`$, $n=2R-1$, $b=n+1$ and $`t=b^{-(n+1)}`$. Given an ordinary Boolean circuit on $n$ inputs with one output $f$ and description length $`L\ge n`$, there is a randomized algorithm of worst-case polynomial time in $L$ which writes a circuit with at most $j$ NOTs on **every** draw. Its tape length is $`O(n\log n)`$. If $f$ is feasible at this budget with arbitrary size, the sampled circuit has error at most

```math
\frac{1-t}{n+1}
```

at each input. The sampler need not recognize feasibility. A second fair-bit switch gives pointwise success at least $2/3$ on the same promise, with mean charge strictly below

```math
\frac{j}{3}+\frac{j}{3(R-1)}.
```

This result uses ordinary polynomial-size binary AND, OR and unary NOT DAGs. All NOTs count. The coins generate the circuit before an evaluation input is seen.

## Moving an error off one vertex

Let $V$ consist of strings where $f$ is the even-weight predicate, so outside $V$ it equals weight parity. Direct the cube edges upwards by one bit. By [Fathi, Theorem 46](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=32), feasibility means there is no path in $V$ from the bottom to the top. The needed direction also follows by counting $R$ falls on any such path, beyond the $R-1$ available strict transcript increases.

Choose a layer $k$ in $`0,\ldots,n`$. The ordinary branch may err at every member of $V$ on layer $k$. For a shifted branch choose one $`x\in V`$ on that layer, with $`k\lt n`$. Exempt $x$ from error and allow errors at its immediate successors in $V$ instead. To see that this costs no extra NOT, assign scores to vertices $z$ of weight $w$ as follows.

| Condition | Score |
|---|---|
| $z$ outside $V$ | $w$ |
| $`z\in V`$ below layer $k$, or $z=x$ | $w+1$ |
| Other members of $V$ at layer $k$, and immediate successors of $x$ in $V$ | $w$ |
| Remaining members of $V$ above layer $k$ | $w-1$ |

For an ordinary branch ignore all references to $x$ and its successors. The score stays in $[0,n]$. A decrease on a cover would require going from the second row to the last. Every successor of an exempted point lies outside the last row, and a successor of a lower layer has weight at most $k$. Thus the score is monotone. Taking its parity makes exactly the stated errors.

Every score cut at integer $a$ varies only on weights $a-1,a$. The ordinary circuit for that cut uses the given description of $f$, weight tests, and comparison with the hardwired point and its successors. By [Kardeş, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) in the constructive form of [Fathi, Lemma 29](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=21), it has a polynomial-time constructible monotone implementation. Build the cuts and bisect the $R$ values of the score divided by two and rounded down. At each level gate the split tests by the active interval indicators, combine by OR, and complement once to route the two outcomes. After $j$ such levels, rank $i$ selects the score cut at $2i+1$. This is [Fathi's bisection](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=11). It uses only the monotonicity of the score, which holds even on infeasible descriptions.


## Choose a branch without counting paths

Give every layer probability $(1-t)/b$ and give layer zero an extra $t$. Within layer $`k\lt n`$, reserve probability $t$ for **each** ordered string of $k$ symbols from a $b$-symbol alphabet. Interpret $n$ of the symbols as coordinate names. The remaining symbol or a repeated name makes the string invalid. Otherwise the string describes a path of length $k$ from zero by adding one coordinate at each step. Use the shifted branch at its endpoint exactly when the path stays inside $V$, including both ends. This includes the empty path if the root belongs to $V$. Use the ordinary branch for everything else, including the top layer.

The reservation fits because $`b^k t\le b^{-2}\le(1-t)/b`$. All masses are multiples of $`1/b^{n+2}`$ and $b$ is a power of two. Draw a single uniform integer in that range. Partition it into layer intervals, then into consecutive slots of $b$ integers for each candidate path in that layer's reservation. Base-$b$ digits of the slot number give the symbols. The interval endpoints have $`O(n\log n)`$ bits. Evaluating $f$ along the one sampled path, then writing its branch, takes polynomial time. No list of all paths is generated.

For $`z\in V`$ let $A(z)$ count paths in $V$ from zero to $z$, with the empty path counted at zero. Write $`y\prec z`$ for an immediate predecessor. Then

```math
A(z)=\mathbf 1[z=0]+\sum_{y\in V,\ y\prec z} A(y).
```

At $z$ the initial error mass is $`(1-t)/b+t\mathbf 1[z=0]`$. Shifts at its predecessors add $t$ times the sum in this recurrence. Shifts at $z$ remove $tA(z)$ unless $z$ is the top. On the promise $`A(\mathbf1)=0`$ if the top is in $V$. Thus the mass is exactly $(1-t)/b$ at every member of $V$, and zero elsewhere. When a full path exists the uncanceled mass at the top is $`tA(\mathbf1)`$. This is why the argument cannot improve the unrestricted error bound.

## Dilution and the exact price

The pointwise advantage is at least $(R-1+t)/R$. Use this procedure with probability $u$, and a fair constant otherwise. Set

```math
u_t=\frac{R}{3(R-1+t)},\qquad
u_0=\frac{R}{3(R-1)},\qquad
H=\frac{8R}{t},\qquad u=\frac{\lceil H u_t\rceil}{H}.
```

Here $H$ is a power of two of polynomial bit length. Since

```math
u_0-u_t=\frac{Rt}{3(R-1)(R-1+t)}\ge\frac{t}{3R},
```

rounding upward costs less than $t/(8R)$ and leaves $`u_0-u\gt 5t/(24R)`$. The advantage is at least $1/3$ since $`u\ge u_t`$. The expected number of NOTs is at most $ju$, strictly below $`ju_0`$. It follows that the exact transition price in the [fair-bit table](uniform.md) is achievable with bounded time and a binary random tape. This proof gives no inverse-polynomial saving for descriptions of length polynomial in $n$.

## Checks

[Shift.lean](Shift.lean) checks monotonicity along a cover, score range, the precise parity error, and the identity for a list of shifted slots. The load lemma takes the layer allocation and path recurrence as explicit hypotheses. From `lean/` run `lean -DwarningAsError=true ../programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-mean/Shift.lean` with Lean 4.19.0. `#print axioms` reports `propext` and `Quot.sound` throughout, plus `Classical.choice` for `range` and `wrong`.

Run `python3 -B pathcheck.py` here. The [finite control](pathcheck.py) independently enumerates coordinate orders, accumulates errors at every vertex, and checks both the feasible and infeasible formulas and the dyadic rounding. All 256 three-bit functions were tested, 210 with no full path and 46 with one. The 16 seven-bit controls remove a layer or restore one point in that layer. Across these cases 1,607 distinct shifted branches counted within their respective cases were checked. The uniform construction, path accounting and asymptotic consequences are hand deductions pending independent review.
