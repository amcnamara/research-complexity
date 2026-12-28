# A shared flip lowers the cost of preparing for a late question

**Yes.** At the same error probability for each hint, sharing the error within known pairs lowers the leading read coefficient from $`4.1724557697\ldots`$ to **$`4.0996537743\ldots`$**. The latter is also the price with every true top parity available early. The observer needs just one exact XOR per pair to reach it. This is an author candidate for the prediction obligation.

## Experiment and coefficients

For even $n$ and $`0\lt\eta\le1/20`$, put $`B=\lceil1/\eta\rceil`$, $`m=2nB`$ and $`L=\log_3(1/\eta)`$. An arbitrary binary word occupies $n$ open two-row ladders of width $B$ in fixed known pairs. Each read of an adjacent parity or one ladder's upper left bit costs one and is independently correct with probability $`3/4`$, including repeats. Per public tape fix the first list and a menu of at most $`2^{\lfloor m\sqrt\eta\rfloor}`$ second lists including stops.

With the first replies get one top endpoint XOR per ladder, flipped with probability $`\epsilon=\eta^{1/10}/2`$. In the assigned model each pair shares a hidden flip, independent across pairs and of all paid noise and coins. The control uses independent flips at the same marginal probability. Select one second list before receiving its replies and the exact endpoint parities on both rows of each ladder. Side observations are free.

Only the observer sees those data. The reader sees public coins, a single fixed report of at most $`\lfloor m(1-H_2(1/3)+\eta)\rfloor`$ bits including control, and one late site. Require error at most $`1/3`$ for every word and site fixed before coins and noise. Descriptions and work are free. Price the minimum possible maximum total reads $T$ over paths, taking $`n\to\infty`$ through even sizes first.

For binary relative entropy to base three use $`F(k,v)=kD_3(1/2+v/(2k)\Vert3/4)`$. Let $`a(w)\gt2(3/2-w)`$ solve $`F(a(w),3/2-w)=1/2`$. The [unique split](scale.md#two-score-levels) $`0\lt y\lt1/4`$ solves $`F(a(y),y)=1`$, giving $`y\simeq0.149549613`$. Then

```math
\lim_{\eta\downarrow0}\lim_{n\to\infty}
\frac{T}{mL}
=
\begin{cases}
a(y)/2 & \text{shared flips},\\[0pt]
a(1/10)/2 & \text{independent flips}.
\end{cases}
```

The bounds match within $`O(\log L)`$ reads per site after the inner limit. [Rational arithmetic](experiments.md#prices) puts the difference strictly between $`0.0728019953`$ and $`0.0728019955`$.

## How one parity protects both ladders

**Before selection**, XORing the two hints cancels the common flip. Fit horizontal differences in blocks using measurements of the rungs only at block boundaries. A block's gap measures the extra disagreement cost to change its top XOR. On a failed parity check or a very small gap, read the whole pair again. Otherwise buy strong votes only on blocks at or below a second cutoff. The procedure discards all exact late parities.

If an error in a block's top XOR survives, the exact parity check could only have passed with a **second wrong top XOR in the original fits**. The second error could have been on the other ladder and repaired in the second list. [Equation (10)](construction.md#the-cost-of-hidden-simultaneous-mistakes) charges these events before selection, when distinct blocks have independent paid noise. With independent hints, a flip can hide a single wrong top XOR. This changes the second cutoff. [Hard caps and a covering code](construction.md#counts-menu-and-maximum-path) meet the menu, maximum path and report budgets.

**For the converse**, even granting all true top parities early leaves the stated shared cost necessary. One near-minimum-length report forces low majority error on long intervals. Too few reads leave two separated groups of uncertain crossings around such an interval on the same first record. The [information in the chosen list](converse.md#a-first-count-with-many-inexpensive-survivors) limits how often the observer can concentrate second reads on those crossings. Holding the actual list fixed, [equation (14)](converse.md#conditional-risk-with-the-actual-second-list) splits the final observations by the XOR of the two groups and bounds the error of deciding the first group's XOR. A third weak crossing supplies the outside uncertainty for perfect hints. With independent hints the flip probability itself gives the necessary lower bound.

## Prediction, limitations and review

The receiving supervisor reproduced $`4.17246`$ from my [independent-flip result](https://github.com/amcnamara/research-complexity/blob/d6d6c78e1423a5b60b4fc7868c0fd497917ae8a4/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-early-parity/return.md) and asked whether changing the coupling matters. The [forecast](prediction.md) at `9d25210d39e7aa30de351bf946f42d47dd6675c0` predicted a strict saving to $`[4.09965,4.09966]`$. **Both the direction and the numerical interval survived.** The same-marginal prediction of unchanged cost failed.

* [Score equations](scale.md) and [construction](construction.md) at `db6678df06919b8f66cdb2cedb44e3da3655ec87`. [Converse](converse.md) at `8f1eab79717908bbaf2430a0b87a7930d4b9aca3`. The two leading coefficients are derived here without assuming the earlier optimality claim.
* [Timing and equal-information controls](timing.md) and [Lean replay](verification.md) at `fe1defc28febbdcf89d0902f12793ac1f9c78ec4`. Even a fair common flip gives the full saving. If the hints are delayed beyond list selection the price rises to $`4.3184765087\ldots`$. If the site is known before the first list, either coupling costs asymptotically $`B\log_3 B`$ total reads. Four Lean declarations check cancellation, the partner implication, the finite repair bound and the weighted risk inequality. The probabilistic reductions, tail bounds, selection, compression and limits are hand proofs.
* [Finite controls](experiments.md) and [Python checks](control.py) at `9fec95b635474a7d6e0d38f86be687272b5ab645`. With one extra read, the two models tie on two short paths and separate on four. At $`n=10`$, $`B=20`$, $`\eta=1/20`$, a feasible protocol uses at most $20468$ reads, $13$ of $89$ menu bits and $52$ report bits with error at most $`0.332379616`$. This certifies feasibility only.
* [Imperfect sharing](coupling.md) and [conditional checks](coupling.py) at `15b4630b3f43ce363f7a0a2f74e4962d93e08242`. Keeping the marginals fixed, the exponent of the probability that the two flips differ sets the price, up to saturation at $y$. This deduction came after the forecast. The experiment checked $512$ first records and $4096$ constituent cells.
* [Primary comparisons](sources.md) identify prior channel, coding and graph recovery results. Independent review and priority remain open. The result does not establish a joint limit or an unrestricted complexity class consequence.

The supervisor's decision is pending. The most useful next check is the fixed-list normalization in (14) and (25) together with the simultaneous group count leading to (21). A different transfer would require new evidence if the observer did not know the pairing before selecting the second list.
