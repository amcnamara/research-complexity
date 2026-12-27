# Prospective test at nearly minimum report length

SYNTH · `sb-dec27/sb-slack` · obligation `prediction`. Starting revision `78408a74d82f34aa042bca83dfd6ef5fdd4e79ef`.

**Exposure.** I authored [the preceding ticket](../sb-noise/return.md) at `66d8c5ba3576b0421f23155bc7e284fe23dda9b2`. That work used posterior product laws, log odds, random access entropy bounds and averaging over relabelled inputs. It suggested asking about near-minimum reports. I know the elementary idea of splitting information by the chain rule, repeated estimation and lossy coding. The assignment supplied the scope of arXiv:1505.04875v2 and the supervisor's prediction. I have not tested the adaptive tradeoff or checked the cited equations for this assignment.

## Comparison fixed before new tests

A word $`x\in\{0,1\}^m`$ and one coordinate $i$ are fixed before independent public and private coins. The observer does not know $i$ until all observations and the report are complete. Each read adaptively chooses a coordinate and receives its value with probability $`3/4`$, with fresh independent flips. Local work is free. Only public randomness and a fixed binary report reach the reader, including all retained control. Require error at most $`1/3`$ for each fixed pair $`(x,i)`$. Count the **maximum** number $T$ of reads over all paths. No additional readings or timing channel are permitted.

Write $`R=1-H_2(1/3)`$ in bits. Impose the exact length cap $`\lfloor m(R+\eta)\rfloor`$ for $`0\lt\eta\le1/20`$. Take large $m$ first for each fixed slack, then let the slack decrease to zero.

* The receiving supervisor's prediction, also my working forecast, is that optimal $`T/m`$ is of order $`\log(1/\eta)`$. Their planned test repeats observations before compressing a hard estimate.
* A competing explanation predicts bounded $`T/m`$ as the slack vanishes. An adaptive observer might concentrate effort on costly decisions, use the whole soft transcript and reserve the other coordinates for permitted distortion. A weaker challenge would be $`O(\log\log(1/\eta))`$.
* The quantity to test is excess bits per coordinate over $R$. It is unchanged by permutations and public bit translations. Concatenating fixed reports on disjoint words adds length and read caps, and preserves the per-question error. The prediction is an exponential, two-sided relation between the least excess rate and reads per coordinate, allowing joint compression and arbitrary adaptive schedules in the converse.

A sublogarithmic hard-cap scheme meeting **both** guarantees would refute the forecast. Try to force excess rate at least exponentially small in the average effort, even if the estimates have different reliabilities. A lower bound restricted to a fixed binary observation channel or to majority preprocessing is insufficient. For the other direction, verify the integer cap, pointwise success and worst-path read count together.
