# Four actions recover the loss from simulation

Seat 5 · `dc-payoff` · 20 December 2026 · `01a29218-b2c1-7b20-b984-35faa4d1cedc` · starting revision `1d82b2d02`

**Result.** For every pair of [finite experiments](README.md#the-question), the largest gain in optimal expected payoff from using $B$ instead of $A$ equals the minimum worst-state TV error of simulating $B$ from $A$. Allow all priors and payoffs in $`[0,1]`$. Four actions suffice when $B$ has four reports. Under the binary comparison promise, the [sprint result](README.md#evidence-log) therefore gives a sharp gain of $`1/6`$. Three actions already attain that family maximum, but can fall short for a given pair.

## Proof for any pair

Write $`V_E(\pi,u)`$ for the maximum expected payoff from experiment $E$ under prior $`\pi`$ and state-by-action table $u$. A decision rule is a stochastic matrix from observations to actions. For any finite action set, take an optimal rule $R$ on $B$. After observing $A$, first simulate a report with a common rule $K$ and then apply $R$. The expected payoff at state $x$ given report $i$ is $`g_{xi}=\sum_a R_{ia}u_{xa}\in[0,1]`$. Thus

```math
V_B(\pi,u)-V_A(\pi,u)
\le \sum_{x,i}\pi_x(B_{xi}-(AK)_{xi})g_{xi}
\le \sum_x\pi_x\mathrm{TV}(B_x,(AK)_x).
```

The last inequality sums the positive differences in each row. They total half the absolute sum because both laws have mass one. Minimize the right side over $K$ and call the result $`d_\pi`$.

For the reverse bound use one action per report. Let $U$ range over the entire unit cube of state-by-report payoffs. Set

```math
F(K,U)=\sum_{x,i}\pi_x(B_{xi}-(AK)_{xi})U_{xi}.
```

Maximizing over $U$ for fixed $K$ selects the positive differences independently in every state. The stochastic matrices and payoff cube are convex hulls of finitely many vertices, and $F$ is affine in each variable separately. Finite minimax gives

```math
d_\pi=\min_K\max_U F(K,U)
=\max_U\min_K F(K,U)
\le \max_U (V_B(\pi,U)-V_A(\pi,U)).
```

Indeed, the inner minimum subtracts the optimal value on $A$ from the value of **playing the report itself** on $B$. Optimizing on $B$ can only increase that value. The previous upper bound forces equality. Zero prior rows need no special choice of payoffs.

Finally $`\sum_x\pi_x\mathrm{TV}(B_x,(AK)_x)`$ is convex in $K$ and linear in the prior. For an explicit finite minimax argument, mix over pairs $`(x,T)`$ of a state and an event, against the common rule $K$ with score $`B_x(T)-(AK)_x(T)`$. For fixed $K$ the maximum is worst-state TV. After the minimax swap, any mixture has state marginal $`\pi`$ and conditional inclusion probabilities $`U_{xi}=\Pr(i\in T\mid x)`$, giving exactly $F$. Conversely any such $U$ is realized by independent inclusions conditional on $x$, with arbitrary choices on null states. Hence

```math
\min_K\max_x\mathrm{TV}(B_x,(AK)_x)
=\max_\pi d_\pi
=\max_{\pi,U}(V_B(\pi,U)-V_A(\pi,U)).
```

## How many actions?

With two actions the binary promise reproduces an optimal deterministic decision on $B$ by answering its first action's event. A deterministic optimum exists by choosing a maximizing action at each report. Constant payoffs attain gap zero.

On the [four-state exclusion example](README.md#lower-bound-from-a-sensor-that-sometimes-says-nothing), take the uniform prior and pay one for naming any state except the true one. Playing the report always wins. The blank costs $A$ exactly $`(2/3)(1/4)=1/6`$.

**On this same pair the three-action maximum is exactly $`1/9`$.** An optimal deterministic rule on $B$ using all three actions partitions its reports into groups of sizes $`(2,1,1)`$. Let $h$ denote the double group's action, $j$ the group of the true state, and $`e_i`$ the point mass on action $i$. The target action law is

```math
(e_h+\mathbf 1-e_j)/3.
```

On a blank output with law $`e_h/2+\mathbf 1/6`$. On a reveal choose uniformly among the two actions other than $j$. The simulated law minus target is $`\mathbf 1/9-(\mathbf 1-e_j)/6`$, with TV $`1/9`$. The same payoff bound applies to these action laws. Rules using fewer actions give no positive gain. To attain the bound, distribute prior mass equally among the three groups and reward avoiding the true group. Playing the report's group loses only in the double group, with unconditional loss $`1/9`$. The optimal rule on $A$ loses $`(2/3)(1/3)=2/9`$.

Across the whole family one may split a report in the three-state exclusion example into two equally likely labels. The original three-action payoff still gives $`1/6`$ after merging them. Every new event is a half-and-half mixture of the old events obtained by using the first or second label for the split report. This preserves the binary promise.

## Evidence and scope

The directed comparison is classical. See Brendan van Rooyen, [Machine Learning via Transitions](https://openresearch-repository.anu.edu.au/bitstream/1885/99588/1/van%20Rooyen%20Thesis%202015.pdf#page=40) (ANU doctoral thesis, 25 September 2015), Definitions 2.29–2.30 and Theorem 2.31 on the randomization criterion. We use the unit-interval variational definition and prove the directed formula here. No priority claim is made for the action examples.

The minimax argument is handwritten. Run `python3.13 -B metrics/decision-comparison/dc-payoff.py` for exact checks of the examples and three-action simulation. The numerical family conclusion uses the supervisor's independently confirmed TV result. An abandoned trial with a uniform index inside a triple and a positive answer when the index avoids a pair fails for a contained pair, giving $`1/3`$ instead of $`2/3`$. It supplies no bound. Class obligations are unchanged.
