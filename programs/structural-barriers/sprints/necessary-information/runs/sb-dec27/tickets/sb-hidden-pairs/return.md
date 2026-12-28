# Hiding the matching until commitment removes the saving

**The coefficient is $`4.1724557697\ldots`$, the independent-hint value.** Revealing the matching with the first replies lowers it to $`4.0996537743\ldots`$ at the identical crossover. More strongly, at every fixed allowed slack the hidden and independent optimal reads per site have equal limits as the number of ladders grows. This is an author candidate for the prediction obligation.

## Experiment and answer

Let $n$ be even, $`0\lt\eta\le1/20`$, $`B=\lceil1/\eta\rceil`$, $`m=2Bn`$, $`L=\log_3(1/\eta)`$. Put arbitrary bits on $n$ disjoint open two-row ladders of width $B$. Each read of an adjacent parity or an upper left bit costs one and has fresh independent accuracy $`3/4`$, including repeats. Each public tape fixes the first list and a menu of at most $`2^{\lfloor m\sqrt\eta\rfloor}`$ second lists including stops.

With the first replies the observer gets one top endpoint XOR per ladder, flipped with probability $`p=\eta^{1/10}/2`$. An independent uniform perfect matching assigns one shared hidden flip to each pair, independently across pairs, words, coins and paid noise. Only after committing to the second list does the observer learn the matching, the exact endpoint parities of both rows on every ladder and the second replies. The reader sees public coins, one fixed report of at most $`\lfloor m(1-H_2(1/3)+\eta)\rfloor`$ bits including control, and a late site. For every word and site fixed before coins, matching and noise the error must be at most $`1/3`$. Side observations, work and descriptions are free.

Let $T$ minimize the maximum total reads over paths and $`D_3`$ be binary divergence in base three. With the unique root $`a\gt14/5`$ the answer is

```math
\lim_{\eta\downarrow0}
\lim_{\substack{n\to\infty\\[0pt]2\mid n}}\frac{T}{mL}
=\frac a2,\qquad
aD_3\!\left(\tfrac12+\tfrac{7}{10a}\,\middle\Vert\,\tfrac34\right)=\tfrac12 .
```

The [comparison at the assigned revision](https://github.com/amcnamara/research-complexity/blob/15b4630b3f43ce363f7a0a2f74e4962d93e08242/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-shared-flip/scale.md#two-score-levels) and [equations (7)–(12)](limits.md) place the increase from delayed disclosure strictly between $`0.0728019953`$ and $`0.0728019955`$. The exact late parities arrive at the same stage in all comparisons.

## How the law transfers

Under hidden pairing the flip count is always even. Independent flips give an odd count with probability approaching half. This prevents replacing the entire transcript by a close one in total variation. A fixed partition into blocks of ladders can also split hidden pairs.

1. [Bound the effect of coupling](transport.md). Sum over the unseen matching before pricing the selector. Divergence from independent flips is below $`3/2`$ nats for the entire vector. Couple all first records, then couple flips with the correct conditional marginals given both records. At most $`\sqrt{3n/2}`$ ladders change in expectation. Sampling flips first can leak information, as [the adverse test](verification.md#finite-experiment-in-both-directions) demonstrates.
2. [Run the original selector](simulation.md). A random mask gives independent uniform ladder words. Buy the entire list selected on the simulated first records. The late exact parities now identify the real flips. Retain actual observations on unchanged ladders. On changed ladders draw local words from the simulated posterior and regenerate the remaining data. If needed, sample a compatible matching only at this late stage. No extra control bit reaches the reader. Uniform relabelling makes the per-query error increase at most $`\sqrt{3/(2n)}`$ for every fixed word and site.
3. [Remove that error and prove the inner limit](limits.md#using-only-independent-blocks). Use a vanishing fraction of ladders with a strict error margin at the same bit rates. Combine blocks exclusively in the independent model. In one direction simulate before combining. In the other combine before simulating. The read budget holds on every path, including discarded replies.

**How much visibility matters.** Even disclosing the flip count before choice leaves the price unchanged. For an early label derived solely from the matching, [equations (13)–(17)](visibility.md) show that entropy $`o(n\ln n)`$ at each fixed slack cannot change the limiting price. The proof compares two posterior matchings by counting alternating components. Sending the full matching uses order $`n\ln n`$ and suffices. This is a deduction after the forecast. It gives no such bound for labels computed from the actual errors.

**Question first.** With the site known before the first list the leading cost is $`B\log_3 B`$ total reads. In the [early-site control](https://github.com/amcnamara/research-complexity/blob/15b4630b3f43ce363f7a0a2f74e4962d93e08242/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-shared-flip/timing.md#if-the-site-is-given-first) the upper path ignores all hints, using the late parity to approach from the nearer end. The lower input makes both endpoint parities constant on every ladder, so all flips and the matching together are independent of the target bits. The same [two-list parity test](https://github.com/amcnamara/research-complexity/blob/c5a1026cb78cc7ff5ece3a17f7dbf5fe66edfc28/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-grid-rounds/early.md) applies.

## Prediction, evidence and receiving decision

The supervisor asked whether visibility at selection is necessary and supplied both comparison prices without choosing between them. The [forecast](prediction.md) frozen at `ca93a087db6dbb33c7b72b65ee6a17337ec0d060` predicted loss of the saving and $`[4.17245,4.17246]`$. **Both survive.** The prior known-pair argument could cancel one flip per pair only because the selector could locate both endpoints. The shared error law alone does not deliver that saving.

* The proof of the two-way comparison and limits is at `7ededa19b8ee6c2bf5ed1c4259f97022885d9309`. The [checks](verification.md) and matching information bound are at `94ff4e6cc28e225a56535db4ae01c63472919c32`. The checks include $2916$ four-ladder cases in both directions, all $11025$ ordered pairs of matchings at eight ladders and five Lean lemmas for finite steps. The main probability and asymptotic arguments remain hand proofs.
* [Primary comparisons](sources.md) separate established coupling and cycle facts from the protocol comparison. Priority and independent review remain open. This is an iterated limit in a constrained experiment. There is no unrestricted complexity class consequence.

**Recommendation to the receiving supervisor.** Accept the direction provisionally and seek a check of conditional replay with masks in (6), worst paths in (9)–(10), and the matching posterior in (15)–(17). A distinct next decision would ask for the best price when the early description has a fixed positive fraction of full matching entropy. Is disclosing that fraction of the pairs optimal? The supervisor's decision is pending.
