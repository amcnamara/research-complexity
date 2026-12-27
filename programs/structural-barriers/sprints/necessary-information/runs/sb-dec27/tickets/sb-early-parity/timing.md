# Reliability, disclosure and the early question

These controls isolate which information the [assigned experiment](prediction.md) actually uses. The parameters and error criterion stay fixed except for the timing or observation specified in each test.

## A failure flag can have vanishing entropy and still change the leading cost

Generate the assigned noisy bit as follows. Independently on each ladder let a flag $F$ have probability $`\delta=\eta^\alpha`$ of one. When zero give the true top endpoint parity. When one substitute an independent fair bit. With the flag hidden this is exactly the assigned crossover $`\epsilon=\delta/2`$, for **every** word. Consider disclosing this flag to the observer either with the first replies or after selection along with the exact endpoint parities.

**Late flag.** The law before list selection is unchanged. After selection the true top parity is known. Conditional on that parity and the initial bit the flag is independent of the remaining word and measurements. Disagreement implies a flag. On agreement the conditional flag probability is $`\delta/(2-\delta)`$. The observer can sample this conditional law with independent coins after receiving the exact parity, also for a list chosen from the entire first record. This reproduces the joint distribution at every fixed word. Any extra public randomness used for the simulation can be ignored by the reader. Thus late disclosure does not improve the optimum.

**Early flag.** For every fixed $`\alpha\gt0`$ the full coefficient $`a(y)/2`$ is attained, even down to $`K_*/2+O(1)`$ reads per site. For the lower bound supply the exact first parity and simulate the flag and substitute bit, using independent coins. The [perfect endpoint](converse.md) already has that lower bound. For the upper bound use the [perfect version of the construction](construction.md) on unflagged ladders. Always request the whole ladder for a flag. The additional probability $`\delta=o(1/L)`$ fits the existing whole-request cap with slack. No menu entry is added. On a flagged ladder with no abort and correct strong votes every horizontal is recovered. The error and report calculations therefore persist. At $`\alpha=0`$ the flag is constant and the bit is fair, giving the open price.

For $`0\lt\alpha\lt y`$ the early and late versions have **the same distribution of initial parity guesses**, the same error probability for those guesses and the same final observations available in principle. Yet the leading costs differ by

```math
\frac{a(\alpha)-a(y)}2 \gt 0 . \qquad (21)
```

The extra early flag has entropy $`H_2(\delta)=o(1)`$ bits per ladder. Giving the selector an erasure indicator as a convenience would lose this distinction. This is a change to the side-information model. No such flag is used in the main result.

## When the index arrives before any reads

Move only the identity of the requested site to before the observer's first list. Keep the noisy first and exact late endpoint data as assigned. Set $`s=\lfloor(B-1)/2\rfloor+2`$, $`L_s=\log_3 s`$. For every reliability the optimal maximum total reads over sites and paths **divided by** $s$ are

```math
2L_s+(2+o(1))\sqrt{(3/2)L_s\ln L_s}. \qquad (22)
```

We use the [two-list parity proof](https://github.com/amcnamara/research-complexity/blob/c5a1026cb78cc7ff5ece3a17f7dbf5fe66edfc28/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-grid-rounds/early.md) at `c5a1026cb78cc7ff5ece3a17f7dbf5fe66edfc28`. For the upper bound, start with the anchor and use the nearer end of the top row, followed by the intervening top edges and a possible rung. This needs at most $s$ noisy quantities before repetitions. If the right end is nearer, XOR in the exact top endpoint difference after list choice. The extra bit changes only the sign of the final answer, so the cited margin test and cap do not need it during selection. The possible second subsets, including an empty list for abort, number at most $`m2^s`$ even across all sites. They fit the menu for fixed slack and sufficiently large $n$. Send one bit.

For the lower test take a bottom site farthest from the two top endpoints. Number columns from one and rows from zero. Make the bit at row $i$ and column $j$ depend only on

```math
i+\min(j-1,B-j).
```

Choose the level-zero bit and all successive level differences independently and fairly. There are $s$ independent bits. Both exact endpoint differences are zero and the early bit is independent noise. Other ladders can be fixed at zero. Adjacent levels differ by at most one, so every informative read is a noisy copy of one independent bit and the target is the XOR of them all. The cited lower estimate already grants all observations to the final estimator. This proves (22), whose leading total is $`B\log_3 B`$. The early-index price is insensitive to the reliability transition of the late-index problem.
