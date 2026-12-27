# When does one noisy early parity save reads?

**A strict saving starts at every fixed $`\alpha\gt0`$.** It reaches its full value at $`\alpha=y\simeq0.149549613`$. These are different thresholds. At $`\alpha=1/10`$ the coefficient is $`4.1724557697\ldots`$, strictly between the open value $`4.3184765087\ldots`$ and the fully informed value $`4.0996537743\ldots`$. This is an author candidate for the prediction obligation.

## Experiment and result

Let $`0\lt\eta\le1/20`$, $`B=\lceil1/\eta\rceil`$, $`m=2nB`$ and $`L=\log_3(1/\eta)`$. Place an arbitrary word on $n$ disjoint open two-row ladders with $B$ columns. A unit read of an adjacent parity or one ladder's upper left bit is independently correct with probability $`3/4`$, including repeats. For each public tape fix a first list and a menu of at most $`2^{\lfloor m\sqrt\eta\rfloor}`$ second lists including stops. Alongside the first replies receive each ladder's top endpoint XOR flipped independently with probability $`\epsilon=\eta^\alpha/2`$. Choose one second list and only then receive both exact endpoint parities per ladder and the second replies. These side observations are free. There are no other closing reads.

Only the observer sees the observations. The reader sees public coins, one fixed report of at most $`\lfloor m(1-H_2(1/3)+\eta)\rfloor`$ bits including control, and a late index. Require error at most $`1/3`$ for every word and index fixed before coins and noise. Computation and descriptions are free. Let $T$ be the optimum maximum number of reads over paths.

For binary relative entropy to base three set $`F(k,v)=kD_3(1/2+v/(2k)\Vert3/4)`$. Use the unique solutions

```math
F(a(t),3/2-t)=1/2,\qquad a(t)\gt2(3/2-t),\qquad
F(a(y),y)=1,\qquad 0\le t\le1/4,\quad 0\lt y\lt1/4.
```

Then the [converse](converse.md) and [construction](construction.md) give

```math
\lim_{\eta\downarrow0}\lim_{n\to\infty}\frac{T}{mL}
=\frac{a(\min(\alpha,y))}{2}.
```

More precisely the [two levels in (2)](scale.md#two-levels-on-the-same-scale) give $`\lim_{n\to\infty}T/m=K/2+O(1)`$ as $`\eta\downarrow0`$, uniformly in $`0\le\epsilon\le1/2`$. This also locates the [logarithmic corrections](scale.md#where-saturation-occurs) at the transition.

## What sets the two thresholds

The report couples all possible questions. Small excess length forces the error vector on a random top row to have bounded divergence from independent errors. A majority on a long interval can therefore test a parity before the interval. To keep this test difficult even with the late exact observations, place a second uncertain group beyond the interval.

[Equation (9)](converse.md#exact-risk-at-a-first-record) removes one early likelihood temporarily, keeping the list actually chosen. The two cases of the exact final parity receive different weights. If $r$ is the lesser first probability of the outside XOR under the product law, their combined lower bound has factor $`r+\epsilon(1-r)/(1-\epsilon)`$. This is at least both $r$ and the flip odds. The [menu argument](converse.md#finding-both-groups-and-the-outside-witness) forces both groups and, when needed, a weak outside crossing on the same first records. Smaller flip odds allow a saving until that crossing sets the price.

The construction fits paths between strongly measured rungs. Even on agreement with the early hint, it buys paths with a small cost of changing their top XOR and pairs with a small combined cost. A single surviving wrong XOR on false agreement requires an independent hint flip. On [disagreement](construction.md#disagreements) it reads a whole ladder again only when disagreements are rare. Otherwise it increases the individual cutoff by twice the effective reliability exponent on the score scale. Grouping and hard caps meet the menu and path bounds. **The observer may discard both exact late parities.**

## Prediction and timing controls

The receiving supervisor recorded that the [circular author proof](https://github.com/amcnamara/research-complexity/blob/31c1472666f2d06408606a4431f8c928f026d211/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-circular-menu/return.md) supported my direction while refuting my interval $`[3,4]`$. The new [forecast](prediction.md) at `7ec29fa852362d6be5e6f2630447fe71185d38d3` predicted a strict decrease for every positive exponent and $`[4.15,4.20]`$ at one tenth. **Both predictions survive.** The rival mistook the point of saturation for the onset of saving.

* At zero the first hint is fair. This recovers the [late-only price](https://github.com/amcnamara/research-complexity/blob/31c1472666f2d06408606a4431f8c928f026d211/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-circular-menu/timing.md#exact-closing-parities-after-selection). At or above $y$ we recover the early perfect price.
* The [failure flag control](timing.md#a-failure-flag-can-have-vanishing-entropy-and-still-change-the-leading-cost) discloses whether the hint was replaced by a fair bit. With identical initial guesses, disclosing the flag before choice gives the full saving for every positive exponent. Late disclosure can be simulated. The flag costs vanishing entropy per ladder.
* With the [question known first](timing.md#when-the-index-arrives-before-any-reads), the leading total is $`B\log_3 B`$ at every reliability. This changes which answers must be supported by the same report.

## Evidence and decision

* [Score equations](scale.md) and [lower bound](converse.md) at `53d82da6b249d9b38fab813703d7043e4bcc3114`. [Upper bound](construction.md) at `55deac8cde39321e5eebf6d852b68ddf20d48cef`.
* [Timing controls](timing.md) and [Lean replay](verification.md) at `eb890c8163e7561982c61b5ce1b842f9a951ea1e`. Five new declarations check the algebra of the weighted inequality. The probabilistic reduction, selection, concentration, path fit, compression and limits are hand proofs.
* [Exact tests](experiments.md) and [Python replay](control.py) at `a90c23b5d1a4405973df17215f468fea01ba67cb`. The posterior formula matched $6000$ enumerations. A finite feasibility certificate at $`\alpha=1/10`$, $`\eta=1/20`$, $`n=10`$ uses $14$ of $89$ menu bits, a $52$-bit report and at most $15900$ reads. Its error with a uniform shift is at most $`0.333184955`$.
* The [source comparison](sources.md) identifies the earlier noisy-label and erasure distinction and the missing action and report costs. Priority remains open.

Return for independent review of the normalization in (9), the simultaneous witnesses behind (14) and frequent disagreements in (18)–(19). The supervisor's decision on this transfer is pending. A distinct next test would give the observer a confidence value for each hint before selection and compare two distributions with the same mean crossover and no perfectly reliable hints. The flag control rules out relying on the mean alone when perfect hints are allowed. This result concerns the iterated limit and the stated information resources. No unrestricted complexity class consequence follows.
