# One row law before choosing a score

**PREFIX · circuit · candidate.** For a fixed circuit let $`K=2^k`$ be its number of available NOT words. One distribution suffices for **every** strictly descending label list reachable with an exponentially hard comparison still below the last positive. There is a single rule, specified before any run, for realizing the requested list. With $K=o(P)$ the total loss is at most $K+1=o(P)$ bits. Even at $K=O(P)$, a list of length $`\Theta(P/\log P)`$ costs at most $`O(\log\log P)`$ bits per step on average. This does not imply a cheap next step at every heavy restriction.

## Inputs and quantifiers

Use the [brief](../../../../SPRINT.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`. Keep the labelled Lift2 ordered split host, constants, request order, matching and first-core singleton charge. Accept every superset of a coherent binary edge-address assignment and reject every subset of a column of common two-entry tables satisfying the prescribed local parities. Other answers are free. Require exact deterministic nonuniform correctness. Count physical binary AND, OR and unary NOT gates once, including input complements and all sharing. Inputs, constants, wires, fan-out and depth are free. Fix size $`s\le P^8`$ on $P=16v$ tuple ports and a topological order of the $k$ NOTs. The integer $p(x)$ reads their **actual inputs** in this order, high bit first. It is nondecreasing by first difference with the earlier supplies fixed. Use $`K\le 2P`$ and $`\ell=\log_2 P`$.

Fix one installed piece $U$ on $`T=\Theta(P)`$ owners with $`n=16|U|=\Theta(T)`$ ports. Use local raw coherent rows $R$ supported on internal edges and full negative columns $D$ with internal slopes. We may take subclasses, including [opposing fixed labels](../l3-selected-runs/ties.md) at `a54615ddcad9b046c791bd4360e601ddef82b4e4`. We require initial monotone separation cost greater than $`H=2^{4a}`$ for $`a=\Theta(T)`$ an integer. This holds on the [raw piece](../l3-reused-piece/survival.md#fixed-setting) at `76ad33747adeacf1fd7170bf5d693929a1aee94f` with $a$ reduced by a fixed factor if necessary. All uses of this hardness retain the induced packing, fixed-alphabet Index lifting and connected rational Tseitin degree premises. Define $`B=2^{2a}`$.

At a physical top $z$ write $`R_z`$ for the rows below its internal part $`z_U`$, and $`D_z`$ for the columns intersected with $`z_U`$. Write $h(z)$ for their monotone separation cost on the internal ports. Exterior settings must contain a coherent exterior assignment with every crossing into $U$ zero. Exterior internal bits may use **any** common orientation, even with later changes subject to physical inclusion. Every surviving row extends and every clipped column is negative. Indeed the path offsets from the original charge to the local mark give unconstrained exterior lists. More generally any odd local right side works on a connected piece by adding paths joining pairs of discrepancies. All comparisons at a top use the same exterior on both sides.

Start with all local ports enabled at a fixed compatible exterior. Before considering scores, specify the admissible moves. For example from $z$ save a physical positive $`y\subseteq z`$ with compatible exterior and

```math
 p(y)\lt u(z)\le p(z),                                      \qquad (1)
```

where $u(z)$ is the maximum negative label in the cone below $z$, or just over $`D_z`$ in the current exterior. For simple strict descent use $u(z)=p(z)$. Fix the convention. Additional constraints on histories, including tie rules, can be imposed in advance. The rule below uses the circuit description and the finite admissible histories. It does not require an efficient procedure, an extra circuit observation or coins at evaluation time.

## A table of terminal sets

Call a nonempty set $`A\subseteq\{0,\ldots,K-1\}`$ feasible if its decreasing enumeration can be realized from the start with (1) and terminal $`h(z)\gt H`$. Use the enumeration as a request. For each request order **endpoints** by their physical bit strings. Select the first endpoint reachable with the required labels and price. This can be done by finite reachability over histories. For the subsequent run, at each prefix take the first admissible next top which can still reach this endpoint with the prescribed suffix. Break any further ties by the fixed physical order. Reachability gives continuation by induction. Thus an entire trajectory uses one compatible exterior sequence, including when a negative for a step is selected anew. The rule applies to any request before seeing its realized path.

For each selected endpoint $z$ there is a law $`\nu_z`$ supported on $`R_z`$ such that every binary monotone test of size at most $B$ rejecting $D$ accepts at most $`2^{-a}`$ of this law. Indeed if every nonempty subset of $`R_z`$ had such a test accepting a larger fraction, remove its successes and OR the tests. After $`(P+1)2^a`$ choices fewer than $`2^P e^{-(P+1)}\lt1`$ rows remain. The cost $`(P+1)2^a(B+1)\lt H`$ contradicts terminal hardness, since rejection of $D$ implies rejection of $`D_z`$. Take the uniform distribution on a failing subset, using fixed order again. This is the [one-sided cover argument](../l3-reused-piece/survival.md#one-law-for-every-future-top).

For each feasible $A$ of size $r$ give its chosen law weight at least

```math
 \frac12\left(2^{-K}+\frac{1}{K\binom Kr}\right).
```

These lower bounds sum to at most one, by counting all subsets and then by counting each length separately. Put the slack on the initial law, available from the singleton list. Call the resulting **one** law $`\mu`$. It satisfies the very same one-sided bound, simultaneously for all tests. For an arbitrary subsequent adaptive restriction write $`M(z)=\mu(R_z)`$. A separator for $`R_z,D_z`$ of cost at most $B$ could first set all missing inputs to zero and thereby reject $D$ and accept at least $M(z)$ of the law. Thus

```math
 M(z)\gt 2^{-a}\ \Longrightarrow\ h(z)\gt B.                 \qquad (2)
```

This holds even for paths outside the table. The usual [cut and backward guard](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-shallow/accounting.md) at the brief's pin costs at most $(s-k)+k=s$. Grouping by actual labels then leaves an inverted pair costing more than $`2^a`$ at such a top, since otherwise all pairs together cost at most $`K^2(2^a+1)+K\lt B`$. That pair need not be in the interval traversed at that step.

## Loss and exact score

Run the rule on a feasible request of size $r=m+1$. The selected endpoint's law survives at every top $`z_i`$. Also $`h(z_i)\ge h(z_m)`$ by clamping from a larger top to the terminal one. The total loss in bits satisfies

```math
 \sum_{i=1}^{m}\log_2\frac{M(z_{i-1})}{M(z_i)}
 =-\log_2 M(z_m)
 \le 1+\min\left\{K,\ \log_2 K+\log_2\binom Kr\right\}.        \qquad (3)
```

For $K=o(P)$ the bound is below $a/2$ eventually for **every** request. For $`r\ge cP/\ell`$ with fixed $`c\gt0`$, $`\binom Kr\le(eK/r)^r`$ gives $`O(1+\log_2(K/r))=O(\log\ell)`$ bits per step on average. At most the right side of (3) divided by $b$ steps can each lose at least $b$ bits. A single step may bear almost the whole cost. If only a maximum length is wanted, put everything on the first endpoint of a longest feasible list, before running the continuation rule. Its loss is exactly **zero**. This last choice need not work for other requests.

For any nonnegative word score $g$ of positive uniform mean $W$, including all [prefix scores](../../../../CONTROL.md), the table permits the effective count

```math
 \frac{\alpha(m+1)}{W}
 =\max_{A\ {\rm feasible}}\frac{\sum_{i\in A}g(i)}{W}\le K.  \qquad (4)
```

Choose a maximizing request by fixed order **before** the path and use its actual average for $`\alpha`$. Neither the law nor the continuation rule depends on the score. The equality concerns the specified terminal threshold. Conversely any one-sided law as above and path of loss strictly less than $a$ give a feasible request at threshold $B$ by (2). Hence for a growing saving, up to a constant in the hardness exponent, the mass question for any score is exactly the question of height with a hard endpoint. Arbitrary selection of observed complete words after a run adds no lower bound.

In particular a new universal gain with these quantifiers needs a better **attainable label set with a hard endpoint**. Large total loss for one preferred law cannot by itself rule that out. The table gives no guarantee for an adversarial tie that leaves the specified endpoint unreachable. If one asks for the same statements for each of $J$ separately specified initial orientations or move conventions on the same $R,D$, mix their laws equally. This adds at most $`\log_2 J`$ to (3). Exponentially many unrelated choices can exhaust the allowance.
