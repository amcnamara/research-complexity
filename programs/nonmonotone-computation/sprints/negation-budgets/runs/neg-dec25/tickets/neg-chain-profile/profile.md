# Majority with a prescribed acceptance profile

Use $`N\ge64`$ raw bits and let $`H_j(x)`$ be one just when $`|x|\ge j`$. Set

```math
m=\lceil N/2\rceil,\qquad k=m-3,\qquad f=H_m,\qquad
0\lt\gamma\le1/3,\qquad d=(1-\gamma)/2.
```

For the requested regime one may take $`\gamma=\lceil\log_2 N\rceil/N`$, or any fixed positive multiple of $`\log_2 N/N`$ eventually. The example also works at constant advantage. Majority is total, increasing and depends on every input.

A law draws one circuit independently of its input from a finite distribution. Each circuit is an arbitrary DAG of binary AND and OR gates, constants, wires and at most one unary NOT. For a draw write $y$ for its answer and $g$ for the bit entering its NOT, or zero if absent. Write $`P=\mathbb E y`$ for acceptance and $`G=\mathbb E g`$ for the mean guard. A guarantee of signed advantage $`\gamma`$ means success at least $`(1+\gamma)/2`$ on every word. With $f$ fixed, preserving pointwise success is equivalent to preserving $P$.

## Three draws

| Probability | Answer | Guard |
|---|---|---|
| $d$ | $`f\lor\neg H_k`$ | $`H_k`$ |
| $`\gamma`$ | $`f\lor(H_{k+1}\land\neg H_{k+2})`$ | $`H_{k+2}`$ |
| $d$ | $`f\land\neg H_{k+4}`$ | $`H_{k+4}`$ |

Charge even the positive computation of the guards. Compute all thresholds on the first $i$ bits from those on the first $`i-1`$ bits by OR of the old answer and the product of bit $i$ with the next lower old threshold. Use constants for impossible and automatic thresholds. At most $`N(N+1)`$ binary gates suffice per draw, followed by one NOT and at most two further binary gates. The same bound applies to mean cost. Sorting the bits by a comparator network is another option.

Call the acceptance profile $`P_*`$ and the resulting guard mean $`G_*`$. Direct evaluation gives

| Weight $w$ | $`w\lt k`$ | $k$ | $`k+1`$ | $`k+2`$ | $`k+3=m`$ | $`w\ge k+4`$ |
|---|---|---|---|---|---|---|
| $`P_*`$ | $d$ | $0$ | $`\gamma`$ | $0$ | $1$ | $`1-d`$ |
| $`G_*`$ | $0$ | $d$ | $d$ | $`d+\gamma`$ | $`d+\gamma`$ | $1$ |

Here $`\gamma\le d`$, so the worst signed advantage is exactly $`\gamma`$.

## What every redesign must preserve

Consider any other law in the same model, with no limit on its support size or gate costs. Both $G$ and $`G+P`$ are increasing, as in [SYNTH's comparison](https://github.com/amcnamara/research-complexity/blob/2d76217fa92bb7381bb31c04595dfe1c016e2f4c/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-advantage/middle.md#when-one-comparison-covers-logarithmically-many-middle-layers). Indeed each guard is positive and if the answer falls along an ordered pair, the guard must rise. Otherwise the NOT output is fixed and every remaining gate is positive. Average over the **same** draw at both words.

On a maximal chain write $`\Delta`$ for consecutive differences. Thus

```math
\Delta G\ge(-\Delta P)_+,\qquad
\sum_{\text{chain}}(-\Delta P)_+\le G(\mathbf1)-G(\mathbf0)\le1. \qquad (1)
```

Whenever a chain attains one, $G$ starts at zero, ends at one and its increment on each step equals the drop there. For $`P=P_*`$ every maximal chain attains one because $`2d+\gamma=1`$. Every word lies on such a chain. This proves **pointwise uniqueness**

```math
G=G_*=d H_k+\gamma H_{k+2}+d H_{k+4}. \qquad (2)
```

The order of quantifiers allows redesigning the entire distribution, including each guard, after seeing the profile. In fact, every positive-probability draw must have a nonconstant guard. On every chain its unique rise must be at one of the three indicated steps and accompanied by a fall of its own answer. This follows from equality in the nonnegative per-draw slacks in (1). The rise location can still depend on the chain.

## Relaxing the observations

Write $`\bar F_j`$ for the uniform mean of $F$ on weight $j$ and $`\Delta\bar F_j=\bar F_{j+1}-\bar F_j`$. A uniformly random permutation chain visits each level uniformly. Hence $`\Delta\bar G_j\ge0`$ and $`\Delta\bar G_j\ge-\Delta\bar P_j`$ even for asymmetric circuits and laws.

It suffices for the [mass lower bound](mass.md) to observe only the six numbers $`\bar P_j`$ for $`m-4\le j\le m+1`$. Suppose each is within $`\epsilon`$ of the displayed profile. Define $`J=\{m-4,m-2,m\}`$. Then

```math
\begin{aligned}
\Delta\bar G_{m-4}&\ge d-2\epsilon, &
\Delta\bar G_{m-2}&\ge\gamma-2\epsilon, &
\Delta\bar G_m&\ge d-2\epsilon,\\[0pt]
\sum_{j\notin J}\Delta\bar G_j&\le 6\epsilon .
\end{aligned}\qquad (3)
```

The second line uses the total increase of at most one. This deduction needs neither pointwise success of the alternative law nor any information about its probabilities on the other levels.

## Dropping profile preservation

The one positive circuit for $f$ has zero guard and success one. To keep even the exact worst margin, draw $f$ with probability $`\gamma`$ and each of the two constants with probability $d$. Then $`P=d+\gamma f`$ and $`G=0`$. Every word has signed advantage exactly $`\gamma`$. This positive law has the same target, the same minimum advantage and at most the original mean gate budget. The obstruction is to replacing a prescribed profile.
