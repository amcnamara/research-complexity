# Which step from the logarithmic degree problem to full inspection is missing?

Use blank one-sided nondeterministic machines, accepting initially or on entry to an accepting state. Write $`B(P,t)`$ for existence of an accepting branch by step $t$, on a positive unary bound. As throughout, an input horizon of zero to an existential decision is rejected separately. Initial acceptance counts for every positive horizon. Fixing tape tracks or changing to a standard multitape model has at most polynomial overhead by sweeps. With an upper time simulation overhead, an affirmative query on the simulator may require filtering as below. The simulation must accept only for genuine source acceptance.

Consider three existence assertions. All require **one** deterministic algorithm on descriptions and bounds, with no effective choice of its performance constants.

| Assertion | Input and decision | Required running time |
| --- | --- | --- |
| $H$ | $`P,a,1^m`$ with $`a,m\ge1`$, decide acceptance by $`m^a-1`$ | $`2^{O_{P,a}(m+1)}`$ |
| $S$ | $`P,1^t`$, decide $`B(P,t)`$ | The same algorithm satisfies $`2^{O_{P,\varepsilon}((t+1)^\varepsilon)}`$ for every $`\varepsilon\gt0`$ |
| $X$ | $`P,1^t`$, decide $`B(P,t)`$ | $`(t+1)^{O_P(1)}`$ up to a description-dependent factor |

Only the $H$ test can have an internal deadline zero at a positive input. It then tests initial acceptance directly.

## The actual equivalence for logarithmic degree

An inspector for $`k=\lceil\log_2(n+1)\rceil`$ votes of each sign with degree at most $k$ gives $H$. On description $`P,a`$ build the [sentence](layout.md) and [onset](grid.md#ambient-size-and-cost) before reading $m$. Below the fixed onset decide the requested simulation by direct finite search. Otherwise ask once through unary

```math
 U=2^{m+2}.
```

An acceptance by $`m^a-1`$ gives a graph at $U$. Any graph at $`n\le U`$ certifies acceptance by $`b^a-1`$ for some $b$ satisfying $`2^{b+2}\le n`$. Thus $`b\le m`$, proving the converse. This is [the conditional endpoint lemma](Gate.lean). Writing $U$ marks, even with a counter taking $`O(m+1)`$ work per mark, and running the inspector polynomial in $U$ for the fixed expanded sentence fit $`2^{O_{P,a}(m+1)}`$. All syntax construction and writing are included. In the opposite direction [the binary certificate and scan](upper.md) give the requested inspector from $H$.

## Changing the time unit

**$S$ implies $H$.** Write the requested unary time $`t=m^a-1`$ when positive. Apply the $S$ algorithm using its guarantee at $`\varepsilon=1/a`$. Input preparation is polynomial in $m$ for each $a$.

**$H$ implies $S$.** For any positive integer $a$, compute the least $m$ with $`m^a\ge t+1`$ and run the $H$ algorithm. A negative reply rejects. A positive reply guarantees eventual acceptance by the original machine. Search the actual computation tree level by level through $t$, stopping at the first acceptance. The scan is bounded per fixed $P$ by a finite constant for an accepting machine, and it is never started on a machine without acceptance. Thus for each $a$ this is a correct decision algorithm with time at most $`2^{O_{P,a}((t+1)^{1/a})}`$ including all input handling.

Run these computations by a single deterministic schedule, returning the first completed result. For example at stage $`s=1,2,\ldots`$ start fresh simulations at all $`a\le s`$, each for at most $`2^s`$ steps. Initialization, input preparation and arithmetic inside those simulations count against their budgets. The schedule can simulate a step-limited computation with polynomial overhead in $`t+|P|+s+2^s`$. For any **fixed** $a$ with completion cost $`T_a`$, a stage at most $`a+\lceil\log_2(T_a+1)\rceil`$ suffices. The schedule costs a polynomial in $`t+|P|+2^a(T_a+1)`$, with fixed degree. Take a fixed $a$ with $`1/a\lt\varepsilon`$. This proves the stated bound for the same scheduled algorithm for every $\varepsilon$. No choice of $a$ depending on an unknown running time constant is made by the schedule.

## Full inspection

Chen and Flum's [A Parameterized Halting Problem, Theorem 7, p. 9](https://basics.sjtu.edu.cn/~chen/papers/3hal-fel.pdf#page=9) relates $`\mathrm{XP}_{\mathrm{uni}}`$ for their parameterized nonacceptance problem to polynomially optimal propositional proof systems. Their yes answer means **no** accepting run by the bound. Complementation gives $X$. Their [bounded logic paper, Definitions 5(b), 6, equation (4) and Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5) gives the same proof-system endpoint for full bounded order inspection. The disjunction of the two bounded-semantics model checks on the sentence and its negation on one empty-relation structure of the horizon size tests invariance. Conversely inspect invariance through the input size and then evaluate on one order. Charge writing that structure, translating the syntax and ordinary evaluation to the polynomial for the fixed description.

Thus full inspection is equivalent to $X$, which implies $S$ immediately. There is also a direct same-horizon implication **from full inspection to the graph problem**. Use [the ordered rank test](../logic-path-cap/transfer.md#from-full-bounded-inspection-to-the-graph-inspector) at `14d127f69bd5f817337595aed91909a56c2f8d0e`. Replace $`F(u)`$ by $`u=z`$ for a fresh variable $z$ to get the truth set $T$. Guard a nonempty simple undirected graph. On zero-based ranks form truncated addition by a positive least fixed point closing $`(x,0,x)`$ under simultaneous succession on the last two coordinates. Starting at zero close under doubling then taking the successor whenever both operations fit. The resulting marks are precisely the $k$ ranks $`2^i-1\lt n`$. Simultaneously match first elements and then successors of two ordered sets by positive least fixed point. Require every element on the left to be matched, so the empty left set succeeds. Match the marks into each of $T$ and its complement separately. **For each vertex match its neighbors into the marks.** This last comparison enforces degree at most $k$. All comparisons depend only on cardinalities. Conjoin truth at the first vertex. Two orders disagree precisely on a qualifying graph since either sign can be made first. The translation is fixed and fully charged.

**Missing implication.** Logarithmic degree gives exactly $S$. The remaining implication to full inspection is exactly $`S\Rightarrow X`$. The forward simulation at $`U=2^{m+2}`$ cannot simply use $`m=O(\log(t+1))`$ to get polynomial cost while still covering $t$ transitions. For every fixed $a$, $`m^a=o(t)`$ in that range. Increasing $a$ with the horizon would change the compiled description and forfeit the cost guarantee. A bound such as $`2^{(\log_2(t+2))^2}`$ fits every bound in $S$ but exceeds every polynomial. This numeric comparison alone says nothing about a **different** algorithm for the same problem.
