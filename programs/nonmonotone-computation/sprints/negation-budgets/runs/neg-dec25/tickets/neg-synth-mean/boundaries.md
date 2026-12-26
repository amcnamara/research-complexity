# Which hypotheses can be removed?

Use a single output on an arbitrary specified subset of the Boolean cube. Draw the entire Boolean circuit from a law independent of the eventual input. Require correctness probability at least $`(1+\gamma)/2`$ at every specified input, for $`0\lt\gamma\le1`$. All NOTs count, including those on inputs. Let $Q$ be that count, with $`\mathbb E Q\le\gamma j`$ at integer $`j\ge0`$. The law may have arbitrary real weights. The following deductions clarify the scope of the [mean comparison](https://github.com/amcnamara/research-complexity/blob/48f8e9b7a484c959a84af850a2afb65300bb1dd2/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-050558-mean.md).

## With no size constraint, every positive advantage works

Every chain of specified inputs has at most $`2^j-1`$ falls of the required answer. Indeed, suppose it has at least $`R=2^j`$ and retain $R$ such pairs. Each must be correct at both ends with probability at least $`\gamma`$. A draw handles at most $`\min(R,2^Q-1)`$ of them by the [transcript count](uniform.md#why-equality-forces-the-coin-mass). For $`j\ge1`$ the [price inequality](https://github.com/amcnamara/research-complexity/blob/48f8e9b7a484c959a84af850a2afb65300bb1dd2/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-050558-mean.md#why-the-integer-threshold-has-slack) gives the contradiction

```math
\gamma R\le\mathbb E\min(R,2^Q-1)
\le\frac{R-1}{j}\mathbb E Q\le\gamma(R-1).
```

When $j=0$, all positive-weight draws are monotone and cannot answer even one falling pair correctly at both ends.

For the converse construction with arbitrary size, give each specified $x$ the largest number $r(x)$ of falls along a chain of specified points ending at $x$. This rank and $2r(x)+f(x)$ are increasing in the weak sense. Every threshold of either is an up-set on the domain. Extend each threshold monotonically by ORing the positive conjunction for every specified point on which the threshold holds. Bisect the at most $`2^j`$ rank values, sharing one NOT per level by gating the split tests with the active prefixes. At rank $i$ use the score cut at $2i+1$. Only specified inputs require correctness. This is the finite-domain version of the [Markov criterion](https://doi.org/10.1145/320941.320945). The empty domain takes a constant. A deterministic exact circuit with $j$ or fewer NOTs yields the required law by drawing it with probability $`\gamma`$ and answering with a fair constant otherwise.

Thus finite feasibility agrees exactly at each length, including short lengths and arbitrary partial domains. The monotone extensions in this argument have no polynomial size guarantee.

## For polynomial size the inverse-polynomial assumption is sharp

Consider a sequence of advantages $`\gamma_n\gt0`$ such that $`1/\gamma_n`$ has no polynomial bound. There is a subsequence with

```math
m=\min\{n,\lfloor\log_2(1/\gamma_n)\rfloor-1\},\qquad
m/\log_2 n\longrightarrow\infty.
```

Choose any collection $`\mathcal A`$ of subsets of $[m]$ of size $`\lfloor m/2\rfloor`$. The target accepts exactly the inputs whose support contains a member of $`\mathcal A`$. Ignore the remaining $n-m$ inputs. Draw the conjunction on each $`U\in\mathcal A`$ with probability $`\gamma_n`$, output one with probability $`(1-\gamma_n)/2`$, and put the remaining probability on zero. This is possible since $`|\mathcal A|\gamma_n\le2^m\gamma_n\le1/2`$. Every accepted input satisfies at least one sampled conjunction in the support. Rejected inputs satisfy none. Every draw has linear size and zero NOTs.

There are $`2^{\binom{m}{\lfloor m/2\rfloor}}`$ distinct targets by restriction to the middle layer. The number of binary DAG descriptions on $m$ bits with at most $`s=\lfloor 2^{m/2}\rfloor`$ gates is at most $`2^{O((s+1)\log(m+s))}`$, even allowing unary NOTs. Encode each gate type and its at most two sources in topological order, then name the output. Since the middle binomial coefficient is at least $`2^m/(m+1)`$, some target requires more than $s$ gates for all sufficiently large $m$. Fix one at each selected length. Extra input wires cannot help since they can be set to zero. Use constant zero elsewhere. The lower bound along the subsequence exceeds every fixed power of $n$.

Consequently the universal polynomial-size equivalence at these normalized budgets holds for all families and all integer budgets exactly when the reciprocal advantage is polynomially bounded. Sufficiency uses the supervisor calculation. Necessity already holds for total monotone targets and $j=0$ with a **per-draw** size bound. The example uses unrestricted nonuniform circuit laws. The support need not admit a small sampler.

Pointwise success matters independently. Constant zero gets $3/4$ right on uniform inputs for the two-bit NOR, yet that function has a fall and cannot be computed with zero NOTs. Input independence also matters. A law that sees its input can always choose the correct constant.
