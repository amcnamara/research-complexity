# What the transfer measures

## One reliable joint bit can beat two more informative hints

The upper construction uses only (1). The matching converse gives the observer the entire vector of top parities. Hence the [same conclusion](scale.md#three-experiments-in-order) holds for **any** common flip probability in a pair, including one half. Under a fair common flip either hint alone is independent of the entire word. Together they amount to one exact pair XOR. Given that XOR, simulate both by drawing a fair first hint and XORing it with the supplied bit for the second. This is an exact simulation on every word.

A ranking by mutual information about the two top parities also fails. Use a uniform word only to measure information, keeping the pointwise task and the exact late observations. The two true parities are independent and fair. For the assigned crossover $`\epsilon=\eta^{1/10}/2`$, the shared vector carries $`2-H_2(\epsilon)`$ bits per pair and the independent vector $`2(1-H_2(\epsilon))`$. Their difference tends to zero. Yet the [leading costs](scale.md#two-score-levels) differ by a positive constant. More strongly, the single exact pair XOR alone carries **one bit** per pair. It is cheaper to use than the independent hints, which eventually carry more than one bit. These are information values of the early side channel alone, before conditioning on the paid measurements.

To compare at exactly one bit, choose a constant independent crossover $`p\in(0,1/2)`$ solving $`H_2(p)=1/2`$. This gives the open price $`a(0)/2=4.3184765087\ldots`$. Here are the necessary adjustments to the proof.

* In the [lower bound](converse.md) take $`x=3/2`$, $`w=0`$, $`a=a(0)\lt8.65`$. The constants in (16) still apply by $`1/(2a)\gt0.055`$ and $`2/a\gt0.213`$. The factor in (19) is now at least $p$, so no outside reserve is needed. The mean exponent in the second batch exceeds $`0.19L`$ since $`\Delta\le8.65L`$. Everything through (21) follows with this change.
* In the [upper bound](construction.md) ignore all side observations. Request every block with $`G_i\le(3/2)L`$ and never request a whole ladder. By (9) the probability of any wrong displacement remaining on a fixed ladder before abort is $`O(BL^{-8}\eta^{1/2+3/2})=o(\eta)`$. The individual cap and the rest of the error analysis are unchanged.

This proof also covers fair independent hints. Consequently if the entire shared hint vector arrives **after** selection, its leading cost is the open price. With the true parities already provided then, the observer can sample its exact conditional law using fresh coins. No early signal remains. Thus timing and the particular joint function available before choice both matter.

## If the site is given first

For a different control, reveal the site before making the first list. Keep the exact late observations and all other rules. Put $`s=\lfloor(B-1)/2\rfloor+2`$, $`L_s=\log_3 s`$. The optimal worst total reads, divided by $s$, in either the shared or independent model are

```math
2L_s+(2+o(1))\sqrt{(3/2)L_s\ln L_s}. \qquad (22)
```

This is a direct use of the [two-list parity argument](https://github.com/amcnamara/research-complexity/blob/c5a1026cb78cc7ff5ece3a17f7dbf5fe66edfc28/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-grid-rounds/early.md) at `c5a1026cb78cc7ff5ece3a17f7dbf5fe66edfc28`. For the upper bound estimate the XOR of the upper left bit, the top edges from the nearer end to the site column and a rung if needed. If the nearer end is the right end, correct the answer using the exact late top parity. No early hint is needed. The argument cited above uses at most $s$ quantities before repetitions and chooses a subset for fresh votes. Across all sites at most $`m2^s`$ such lists suffice, including abort. They fit the menu for large $n$ at fixed slack. One report bit fits too.

For the lower bound take the farthest bottom site from the two top endpoints. Give all vertices at level $`i+\min(j-1,B-j)`$ the same bit on this ladder, with rows numbered from zero and columns from one. Choose the level zero bit and successive level differences as $s$ independent fair bits. All other ladders have word zero. Exact endpoint data are constant. The early hints, including the companion's hint, contain only noise independent of these bits. Each useful read therefore measures one bit with independent accuracy $`3/4`$. The requested site is their XOR. The cited lower test already gives the estimator both transcripts and all tapes.

Thus the leading total with the question known first is $`B\log_3 B`$ for either coupling. The difference in the assigned experiment depends on having to prepare for **all** late sites with a single short report.
