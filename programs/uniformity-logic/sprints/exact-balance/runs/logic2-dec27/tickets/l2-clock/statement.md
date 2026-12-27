# One fixed sentence for exact balance

Parent statement for CLOCK · [balance](../../../../../../OBLIGATIONS.md) · [exact balance](../../../../SPRINT.md)

At positive size $n$, take a simple undirected graph on $n$ vertices of maximum degree at most three. For an ordinary first-order sentence $`\theta(E,F)`$ with equality, adjacency, one unary predicate and two reusable variable names, count the vertices $v$ for which $`F=\{v\}`$ makes the sentence true. Write $`B_\theta(n)`$ if some **one graph** has count $b$ with $2b=n$. Reject zero. The binary spectrum contains exactly the canonical base-two numerals of accepted positive sizes. The unary spectrum contains the corresponding $`1^n`$. Neither input supplies a graph.

A blank machine has finite control, a fixed finite number of one-sided initially blank tapes, finite alphabets and all heads at cell zero. One transition selects one enabled joint instruction nondeterministically from the state and scanned tuple, writes, moves each head by $`-1,0`$ or $1$ and changes state. A left exit from zero is illegal. An allowed accepting stop costs no transition, including at the initial configuration. A forced halt has no continuation. If a stop is optional, continuing requires a legal instruction. A rejecting stop, a stuck configuration without acceptance and an infinite path contribute no time. Let $`A_M`$ collect the lengths of **all** finite paths ending with an allowed accepting stop.

**Premise.** An effective procedure maps every such machine $M$ to a positive integer $`c_M`$ and a single sentence of the specified form satisfying

```math
\{n\ge 1:B_{\theta_M}(n)\}=\{2c_M(t+1)^2:t\in A_M\}.
```

**Claim under this premise.** Use deterministic and nondeterministic time $`2^{O(m+1)}`$ on binary strings of length $m$ for $`\mathrm E`$ and $`\mathrm{NE}`$. There exists one fixed $`\theta_*`$ whose binary spectrum is $`\mathrm{NE}`$-complete under deterministic polynomial-time many-one reductions with output length $`O(m+1)`$. For this same sentence the following are equivalent.

1. Its unary spectrum is in $`\mathrm P`$.
2. $`\mathrm E=\mathrm{NE}`$.
3. One deterministic algorithm decides $`B_\theta(n)`$ on the explicit pair $`(\theta,1^n)`$, in polynomial time in $n+1$ for each fixed sentence. Its constants and degree may depend on the sentence. No bound or exponent is supplied to the algorithm or required to be computable from the sentence.

The size test is exact. No claim decides which of the equivalent statements holds.
