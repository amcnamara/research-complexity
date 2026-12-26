# Consequence for internal gate criteria

The same lower bound tests two proposals for combining partial separators on one shared source. Here a state supplies a bit, particular requirements on its two sides, and a method of computing the bit from children. The argument applies to the resulting circuit even if its designer uses off-domain values and invents arbitrary names for intermediate duties. The names themselves supply no additional wires.

* [BAND's weighted test](https://github.com/amcnamara/research-complexity/blob/c892f3993f596804e01648a8a6d8ca87c267baa8/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-internal/votes.md#the-distribution-test) gives a threshold with nonnegative weights on the child answers.
* [BAND's affine test](https://github.com/amcnamara/research-complexity/blob/44d0038fe216bc43c62bf817f8fe2105c3bb7853/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-internal/affine.md#several-checks-and-sharing) uses pairs of child answers, one per possible symbol. It accepts when a single string using the available symbols solves an affine system.

For any acyclic combination of these with ordinary positive gates let $`m_v`$ count the number of children at a gate or the number of symbol positions at an affine merge, counting repetitions. Let $`q_v`$ denote the rank of the system **actually tested** at an affine merge. Set $`L_v=\lceil\log_2(2+m_v)\rceil`$. Assign a number $`d_v`$ to each nonterminal,

```math
d_v=
\begin{cases}
L_v & \text{for AND or OR},\\[0pt]
L_v^2 & \text{for a nonnegative weighted threshold},\\[0pt]
(1+q_v)L_v & \text{for an affine merge}.
\end{cases}
```

For the sources in [the depth result](depth.md), [the stronger projection result](projections.md) or [the edit variant](edits.md) in its stated small-edit regime, every such separator satisfies

```math
\max_{\pi}\sum_{v\in\pi}d_v=\Omega(p\log N),
```

with paths $`\pi`$ from the output to terminals. Use the corresponding $p$ for each family. In particular at polynomial total references, even **mixing** the two rules with ranks at most logarithmic requires height $`\Omega(p/\log N)`$. With just single affine equations and ordinary gates the bound improves to $`\Omega(p)`$. It allows all child overlaps and sharing.

To see this, implement each state once with positive binary depth $`O(d_v)`$ above its inputs. The [weighted simulation](depth.md#why-the-bounds-transfer) handles arbitrary real nonnegative coefficients. For an affine system discard dependent equations, treating inconsistency by a constant. At each position mark each of the $`2^{q_v}`$ attainable contribution candidates by an OR of the symbols giving that contribution. This includes positions with zero column, which still need an available symbol. Merge two adjacent intervals by setting the bit for $z$ to

```math
\bigvee_{a\in\{0,1\}^{q_v}}
     \big(P_{\rm left}(a)\land P_{\rm right}(a+z)\big),
```

with addition modulo two. The marked sets describe all possible sums by induction, even with empty or double choices. Read the required bit at the root. Balancing the intervals and each inner OR costs depth $`O((1+q_v)L_v)`$ and at most $`O((1+m_v)4^{q_v})`$ binary gates. This is a parallel implementation of the same merge. For logarithmic rank it still costs polynomial size. The binary depth lower bound applies to the resulting DAG. Fixed pointwise advantage gives the same bound on worst supported depth by the amplification in [the depth result](depth.md#randomization).

## Scope relative to the other obstruction

[The simultaneous row and column parity test](https://github.com/amcnamara/research-complexity/blob/855034d76c4ca71a8b6e81c90c02093b6f554fa0/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-internal/parity.md) appeared while this ticket was under way. Both arguments put guard masks at the inputs of positive computations. My first interval construction was already [published](https://github.com/amcnamara/research-complexity/blob/46ef0b54e2c0cf2b16b4e1cefa9488bddd1cac0b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-separator/source.md#positive-implementation). Count this masking idea once. BAND gives an exponential number of states for a restricted domain language with weighted merges of **unrestricted height**, and an affine solution to its test. The present depth obstruction permits arbitrary intermediate domains and applies to systems that include affine tests. It leaves open polynomial-state systems whose paths are long enough.
