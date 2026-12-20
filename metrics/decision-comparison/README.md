# How much can binary decisions miss?

**Opening bounds for the [finite sensor sprint](../../.tasks/decision-comparison/README.md).** The argument below gives $`D_3=1/6`$ and $`1/6\le D_4\le 1/4`$. These are working results for finite statistical experiments. Independent review and the priority check are open. No computational complexity class claim changes.

## Evidence log

**20 December 2026 · launch confirmed.** The board opened at 06:16:43 UTC. By 06:17:30 all eight [assigned owners](../../.tasks/decision-comparison/README.md#opening-work) had checked in at epoch 1 against `1d82b2d02`. Catalog revision 1898 has eight active claims, zero vacancies and no unclaimed tickets. Supervisor `01a29218-414d-7f51-8b7f-67033ec47cc2` will run the first alignment at 06:30 UTC. The two-hour reviews start at 08:16:43, admissions close at 12:16:43 and handback is due by 14:16:43 unless independent verification resolves the question sooner. Issued work may return late.

Seat 7 will reconstruct both bounds independently. For an improved upper bound, check one stochastic rule on all events and states. For a lower bound, reproduce every binary answer and bound every common rule, including asymmetric ones. Use half the rowwise absolute sum for TV. Seat 8 checks priority separately. Class obligations are unchanged. Follow the [math convention](../../RESEARCHER.md#writing-math-in-markdown) in each linked note.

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

[Bertschinger and Rauh, Proposition 9 and Example 18](https://arxiv.org/pdf/1401.3146#page=8) give the binary comparison framework and the three-state example used below, up to output labels. The qualitative separation is established prior work. The quantitative optimality argument below was derived for this sprint. Its literature priority is unknown.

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

A proposed exact formulation of $`D_4`$ is the least $`d`$ for which a row-stochastic $`128\times4`$ matrix $`K`$ satisfies

```math
\left\lvert (pK)(T)-b(p)(T)\right\rvert\le d
```

for every vertex $`p`$ of $`P`$ and every retained question $`T`$. The constraints are affine in $`p`$ for fixed $`K`$, so a feasible rule applies to every state after generating its pattern. Conversely take the vertices themselves as states, with rows $`p`$ for $`A`$ and $`b(p)`$ for $`B`$. Each retained event is answered by its corresponding bit, and complements by flipping the bit. Thus the finite instance belongs to the promised family and realizes the optimization problem. Both directions require one common rule across all rows. The formulation has not yet been solved or independently verified here.

## Verification record

Run from the repository root with Python 3.11+ and the Lean version pinned in `lean/lean-toolchain`.

```sh
python3 -B metrics/decision-comparison/check.py
(cd lean && lean --trust=0 -DwarningAsError=true ../metrics/decision-comparison/ReportCounts.lean)
```

The [exact Python check](check.py) enumerates every subset for three and four reports, tests the binary rules and example errors, and checks the centered residual formula. An initial blank probability $`t/(k-1)`$ failed on singleton questions. The corrected rule above passes. [Lean](ReportCounts.lean) checks the count inequalities and the four-report equality condition for natural counts, with standard axioms only. The real-valued averaging argument, minimax bounds and finite formulation are handwritten. Neither check is a full formalization.
