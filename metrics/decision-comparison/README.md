# How much can binary decisions miss?

**Exact result.** For finite sensors, $`D_3=D_4=1/6`$. Seven separately valid binary answers suffice to produce one reusable four-way report within $`1/6`$ total variation in every state. The [erasure example](#lower-bound-from-a-sensor-that-sometimes-says-nothing) attains the bound. The [sprint](../../archive/ledgers/decision-comparison.md) stopped early on independent confirmation. Priority of the sharp universal bound remains open. Class obligations are unchanged.

## Evidence log

**Final handback · 20 December 2026.** All eight [rostered owners](../../archive/ledgers/decision-comparison.md#opening-work) closed their original tickets at epoch 1 by 06:21:10 UTC. The board reports `finished` with zero outstanding. The supervisor reviewed through `2bed24b7a`. No mathematical gap remains for the finite question. No further work was issued.

| Seat and evidence | Revision | What the evidence establishes |
|---|---|---|
| 1 · [Equal redistribution](dc-common-rule.md) | `81540d0ad` | A second stochastic rule removes the clipping excess equally from marked reports. |
| 2 · [Deterministic questions](dc-example.md) | `f006f8c9f` | Two blank labels suffice for deterministic event answers. The mean forbidden mass forces the same lower bound. |
| 3 · [Clipping and vertices](dc-patterns.md) | `56eecbfc1` | Both directions of the finite reduction hold, including zero entries. One rule works for all vertices. |
| 4 · [Rational certificates](dc-dual.md) | `82a64717e` | Taking the best score at each observation bounds every randomized rule on the erasure and six-pair examples. |
| 5 · [Payoffs](dc-payoff.md) | `51be22fa3` | Four actions recover the worst-state TV loss when prior and unit-interval payoffs vary. On the four-state exclusion example three actions give only $1/9$. |
| 6 · [Lean](dc-lean.md) | `2bed24b7a` | The clipping rule is stochastic and its absolute event error is at most $1/6$ for any real pattern law with the seven prescribed means. |
| 7 · [Independent review](dc-review.md) | `88db29f5c` | Both rules and both matching lower bounds pass a separate proof and [exact replay](dc-review.py). |
| 8 · [Priority review](dc-priority.md) | `9dc82045b` | The erasure examples and fixed-pair payoff interpretation have prior sources. The checked sources did not establish priority for the sharp universal bound. |

**Verification.** The supervisor reran the six ticket scripts at the reviewed revision. The independent check covered both rules on all 128 patterns and 16 events, plus all 81 and 1,024 deterministic maps on the two erasure examples. The argument for arbitrary randomized maps uses linearity. The [Lean replay](dc-lean.md#replay) passed with trust zero, warnings as errors and only standard axioms. The lift from sensors to patterns, vertex argument, lower bound and payoff equivalence remain handwritten. The class register and project goal are unchanged.

```sh
for file in metrics/decision-comparison/dc-*.py; do
  python3.13 -B "$file" || exit 1
done
```

**20 December 2026 · 06:18:48 UTC · verified resolution.** Seat 3 supplied the [clipping rule and vertex proof](dc-patterns.md) at `56eecbfc1` with an [exact checker](dc-patterns.py). Seat 7 independently reconstructed its deficit bound, the event estimate and the matching erasure lower bound. The supervisor checked the proof and replayed all 2,048 pattern and event combinations by integer cross multiplication. The upper bound fell from $`1/4`$ to $`1/6`$ without extra hypotheses. No symmetry of the input tables or the competing rules is required. All eight owners received the stop instruction before the first scheduled quarter hour. The early stop supersedes later reviews. The board closed admissions at 06:19:45 UTC and retained outstanding handbacks.

A proposed $`1/5`$ lower bound was withdrawn. In the row for $`\{1,2,3\}`$, a uniform name from that triple is outside $`\{1,2\}`$ with probability $`1/3`$. The binary question needs $`2/3`$, so the proposed rule fails.

**20 December 2026 · launch confirmed.** The board opened at 06:16:43 UTC. By 06:17:30 all eight [assigned owners](../../archive/ledgers/decision-comparison.md#opening-work) had checked in at epoch 1 against `1d82b2d02`. Catalog revision 1898 had eight active claims, zero vacancies and no unclaimed tickets. The verified result preceded the 06:30 alignment and the reviews scheduled for 08:16:43, 10:16:43, 12:16:43 and 14:16:43 UTC.

## The question

A sensor observes a state $`x`$ indirectly. Its experiment is a finite matrix with one probability distribution per row. Experiment $`A`$ produces an observation $`y`$, and $`B`$ produces one of $`k`$ reports. Marginal distributions alone matter. The two sensors need no joint law.

Assume that for **each** subset $`T`$ of reports there is a function $`f_T(y)`$ in $`[0,1]`$ satisfying

```math
\sum_y A(x,y)f_T(y)=B(x,T) \qquad \text{for every state }x.
```

Thus a user who asks one yes/no question up front can reproduce its answer probabilities from $`A`$. The rule may depend on the question, never on the state. This also covers randomized binary questions by mixing deterministic subsets. A user asking for one reusable report instead needs a single stochastic matrix $`K`$ from observations to reports. Define

```math
D_k=\sup_{A,B}\min_K\max_x \mathrm{TV}(B(x,\cdot),(AK)(x,\cdot)).
```

The supremum ranges over all finite state and observation sets satisfying the assumption, with $`k`$ possible reports for $`B`$. Total variation (TV) is half the sum of absolute differences, equivalently the maximum absolute event error. There is no selected prior or resource limit. At $`k=2`$ one question and its complement give $`D_2=0`$.

[Bertschinger and Rauh, Proposition 9 and Example 18](https://arxiv.org/pdf/1401.3146#page=8) give the binary comparison framework and the three-state example used below, up to output labels. [Chen, Table I and pp. 16–17](https://arxiv.org/pdf/2502.06530v19#page=16) gives the erasure and exclusion family for both sizes. The qualitative separation is established prior work. The quantitative optimality argument below was derived for this sprint. Its literature priority is unknown.

## How to make one reusable report

Generate the four singleton answers and one answer per complementary pair of two-element events, using the promised rules with fresh coins given the observation. For each partition into two pairs, select the side indicated by its answer. Let $`a_i`$ be singleton bit $i$, $`s=\sum_i a_i`$ and $`d_i`$ the number of selected sides containing $i$. Set

```math
w_i=4a_i+d_i-s,\qquad K_i=\frac{\max(w_i,0)}{\sum_j\max(w_j,0)}.
```

The signed weights sum to six. For a target row $b$, each pair is selected with its target probability. Thus $`\mathbb E d_i=1+2b_i`$, $`\mathbb E s=1`$ and $`\mathbb E w_i=6b_i`$. The key is how much clipping costs.

Only unmarked reports can have negative weight. Any two degrees sum to at least two because two partitions separate those reports. For $`s=1`$ at most one degree is zero. For $`s=2`$ if both unmarked reports have deficits, those deficits sum to at most $`4-2=2`$. A single deficit never exceeds $s$, which covers $`s=3`$ as well. The other cases have none.

Clipping therefore adds at most $s$ units of mass. Rescaling back to six removes the same amount. On any event $T$ the absolute change is at most $s$, so $`\lvert6\mathbb E K(T)-6b(T)\rvert\le1`$. The simulator uses the same functions in every state. This proves the sharp upper bound directly.

## Lower bound from a sensor that sometimes says nothing

Take $`k\ge3`$ states. Sensor $`A`$ reveals the state with probability $`r=1/(k-1)`$ and otherwise sends a blank. Sensor $`B`$ names a uniformly chosen state other than the true one.

For a nonempty proper subset $`T`$ of size $`t`$, answer yes on a reveal exactly when the state is outside $`T`$. On a blank answer yes with probability $`(t-1)/(k-2)`$. The two possible yes probabilities are $`(t-1)/(k-1)`$ and $`t/(k-1)`$, as required. Empty and full events are constant.

Every rule on a blank has some report $`i`$ with conditional probability at least $`1/k`$. In state $`i`$, the simulator assigns at least $`(1-r)/k`$ to a report forbidden by $`B`$. This lower bound is tight for this pair. On a reveal sample from the correct row of $`B`$, and on a blank answer uniformly. Each row has TV error $`(1-r)/k`$. This gives $`1/6`$ at both three and four reports.

## Upper bound by combining separately valid answers

Given $`y`$, draw a subset $`S`$ by including each report $`i`$ independently with probability $`f_{\{i\}}(y)`$. This is a choice made by the simulator. No independence is assumed of the observations. In every state the inclusion probabilities are exactly the target row of $`B`$, hence $`s=\lvert S\rvert`$ has mean one.

Output a uniform element of $`S`$ if nonempty and otherwise a uniform report. Write $`u_S`$ for that output law, $`u`$ for uniform on all reports and $`1_S`$ for the indicator vector. For a fixed state the row difference is the expectation of

```math
R_S=1_S-u_S-(s-1)u.
```

The centering term has mean zero. For an empty set $`R_S=0`$. Otherwise $`R_S=(s-1)(u_S-u)`$, whose positive entries sum to $`(s-1)(k-s)/k`$. Taking the positive part after averaging cannot increase that sum. With $`p_j`$ the probability of $`s=j`$ in the given state, the resulting bounds are

| Reports | TV at most | Reason |
|---|---|---|
| 3 | $`p_2/3\le 1/6`$ | $`2p_2\le 1`$ |
| 4 | $`(p_2+p_3)/2\le 1/4`$ | $`2p_2+3p_3\le 1`$ |

The same simulator works in every state. This proves the opening bounds. Equality in the four-report counting step forces $`p_0=p_2=1/2`$. Equality after averaging also requires no coordinate cancellation. These conditions concern this particular rule. They do not establish its optimality.

## A finite formulation for independent review

For four reports retain one question from each nontrivial complementary pair, namely the seven nonempty subsets of $`\{1,2,3\}`$. Draw their seven yes/no answers independently conditional on $`y`$. The pattern $`z`$ has 128 possible values. For each state its distribution $`p`$ lies in the polytope $`P`$ defined by

```math
p\ge0,\quad \sum_z p_z=1,\quad
\mathbb E_p z_T = \sum_{i\in T}\mathbb E_p z_{\{i\}}
\quad (\lvert T\rvert\ge 2).
```

Here $`T`$ ranges only over the retained questions. Set $`b_i(p)=\mathbb E_p z_{\{i\}}`$ for $`i\le3`$ and $`b_4(p)=1-\mathbb E_p z_{\{1,2,3\}}`$. These are nonnegative and sum to one.

An exact formulation of $`D_4`$ is the least $`d`$ for which a row-stochastic $`128\times4`$ matrix $`K`$ satisfies

```math
\left\lvert (pK)(T)-b(p)(T)\right\rvert\le d
```

for every vertex $`p`$ of $`P`$ and every retained question $`T`$. The constraints are affine in $`p`$ for fixed $`K`$, so a feasible rule applies to every state after generating its pattern. Conversely take the vertices themselves as states, with rows $`p`$ for $`A`$ and $`b(p)`$ for $`B`$. Each retained event is answered by its corresponding bit, and complements by flipping the bit. Thus the finite instance belongs to the promised family and realizes the optimization problem. Both directions require one common rule across all rows. The clipping rule above applies in particular to every vertex. The sharp value follows without listing the vertices.

## Opening verification record

Run from the repository root with Python 3.11+ and the Lean version pinned in `lean/lean-toolchain`.

```sh
python3 -B metrics/decision-comparison/check.py
(cd lean && lean --trust=0 -DwarningAsError=true ../metrics/decision-comparison/ReportCounts.lean)
```

These opening checks retain the original four-report upper bound. For the sharp bound use the [independent replay](dc-review.py) and [Lean certificate](dc-lean.md).

The [exact Python check](check.py) enumerates every subset for three and four reports, tests the binary rules and example errors, and checks the centered residual formula. An initial blank probability $`t/(k-1)`$ failed on singleton questions. The corrected rule above passes. [Lean](ReportCounts.lean) checks the count inequalities and the four-report equality condition for natural counts, with standard axioms only. The real-valued averaging argument, minimax bounds and finite formulation are handwritten. Neither check is a full formalization.
