# When earlier disclosure saves time with Poisson counts

MIX · rep-dec25 · cr-poisson · [partition](../../../../../../OBLIGATIONS.md) · candidate hand proof

**Yes.** Learning the partition before acquisition saves an order of worst expected duration exactly when both the number of cells $d$ and the duration cap $T$ are sublinear in $n$. This survives replacing both sums of Bernoulli bits by independent Poisson counts with the same means. It can fail under a different count law with those very means and variances within a factor two of the Poisson variances.

## Decision and comparison

Use [the full experiment](converse.md#experiment-and-units). Each bipartition costs its integer duration once. Keep the oscillator and all unknown site nuisances, unit total mass, site cap $`n^{-1/2}`$, fresh draws, free independent coins, unrestricted storage, feedback, stopping and joint decoding. For each input and each balanced partition independent of experimental randomness given that input, require probability at least two thirds that **every union** is answered within the same fixed $`0\lt\varepsilon\le1/4096`$. Take $`d=10j`$, $`1\le j\le n/40960`$, $`3\le T\le n`$ and sufficiently large $n$. Write $E$ for the early optimum and $B$ for the optimum when disclosure immediately follows the last shot. Put

```math
 B_0=d n^3/T^2,\qquad H=d n^2/T,\qquad L=d^2 n^2/T^2 .
```

| Quantity | Reviewed Bernoulli sums | Poisson counts here |
|---|---|---|
| $B$ | $`\Theta_\varepsilon(B_0)`$ | $`\Theta_\varepsilon(B_0)`$ |
| Lower bound for $E$ | $`\Omega_\varepsilon(\max\{H,L\})`$ | $`\Omega_\varepsilon(\max\{H,L\})`$ |
| $`E/B`$ for $`T\ge24\ln n`$ | $`\Theta_\varepsilon(\max\{d,T\}/n)`$ | $`\Theta_\varepsilon(\max\{d,T\}/n)`$ |
| $`E/B`$ for $`T\lt24\ln n`$ | $`O_\varepsilon(d/n+T/\sqrt n)`$ | $`O_\varepsilon(d/n+\sqrt{T/n})`$ |

The left column is the [timing review](../cr-timing/review.md#claim-checked) at `c876a5e045a36312e5b3babd6e7d37ccbe11e6e7` of [cr-early](../cr-early/) at `f811b73867047803d167a13f3fec04392fc4fefd`. The new upper bounds work in both columns. Since $`H/B_0=T/n`$ and $`L/B_0=d/n`$, the lower bound forces both conditions for $`E=o(B)`$. The upper bounds suffice even along sequences crossing the cutoff infinitely often. In the short range the bounds also match when $`d\gtrsim\sqrt{nT}`$. A sharp order for $E$ when $`d=o(\sqrt{nT})`$ in that range remains open.

I had worked on the earlier timing and prefix problems and knew the reviewed comparison. The prediction for the new channel was recorded before testing. The criterion and long-duration orders survive. Equality of sharp early rates across the whole short range remains unproved. The new results await independent review.

## Where the law enters

* [Converse (1)–(4)](converse.md). Use one prior throughout, with hidden orientations on pairs of seven-site blocks. Before disclosure even a well-chosen shot reveals little information in total about the individual physical orientations. After disclosure the algorithm can group orientations by cell. Its gains from learning how to split blocks are limited by the information it acquired about the selected positions. Charge that information at the full record and bound the first subtrees exceeding each comparison's spending allowance. This allows rare counts, stopping and arbitrary concentration of duration. The Poisson KL bound makes a whole unchanged mean completely invisible. The bit proof had to control a residual difference of count laws at matched means.
* [Screen and blind estimator (5)–(6)](screen.md). For fresh nonnegative integer counts, the means and a uniform variance-to-mean bound suffice. Weight a retained site by its **count**, calibrate only observed labels and cap the number of pilots. This avoids knowing the probability of a nonzero count. Median pilots and clipping also control the effect of large multiplicities on future masks. The blind construction costs $`O_\varepsilon(B_0)`$ with zero additional duration.
* [Early estimator (7)–(8)](early.md). Before disclosure use $M$ unit trials per site and calibrate retained sites. After disclosure draw signed masks inside each cell. For long durations the difference of three responses removes the linear part. For short durations the inverse derivative removes first-order error in damping. The weights, masks and errors all refer to the same physical sites.

Here $X$ is duration before disclosure and $Y$ is **additional** duration after it. The following are hard upper orders, allowing constants depending on tolerance and integer ceilings. An early policy can also perform the entire construction after disclosure and pay $`X+Y`$.

| Cap | $M$ up to constant factors | $X$ | $Y$ | Total $`X+Y`$ |
|---|---|---|---|---|
| Long | $`dn/T`$ | $`O(nM)`$ | $`O(dT+L(1+n/M))`$ | $`O(H+L)`$ |
| Short | $`d\sqrt{n/T}`$ | $`O(Mn^2/T)`$ | $`O(dT+L(1+n/M))`$ | $`O(B_0(d/n+\sqrt{T/n}))`$ |

For a prescribed worst expected blind budget $`0\le x\le c B_0`$ with sufficiently small constant $c$, the additional duration must be at least of order $`\max\{L,H^2/(H+x)\}`$. The long construction attains this order, waiting for disclosure at small budgets and tuning $M$ to the budget otherwise. The resulting total is at most $x$ plus the additional bound. See also [cr-prefix](../cr-prefix/) at `2d92bf5c04abe4c683dd634ecc43c1cff679d7fe` and [the disclosure report](../../reports/2026-12-26-043558-disclosure.md) at `ff7efeac1650a2ff5dcf333f3ad51e184febea98` for the earlier bit experiment.

## What fails and what transfers

**Remove the law comparison.** In [the compound count test](control.md), allow jumps by one and two. The mean stays fixed but parity measures the true pool mass directly. All physical nuisances are still unknown. The same prior gives matching $`E=\Theta_\varepsilon(d^2)`$ and $`B=\Theta_\varepsilon(nd)`$, as for direct calibrated observations. At fixed $d$ and $`T=n`$ early access saves an order here. This falsifies any inference of the timing criterion from the means and variance bounds alone.

**Keep the law and change the task.** The [two-list count menu](menu.md) uses exact recovery of a $k$-subset of $`2k`$ sites at fixed intensity per positive. Formula (9) transfers the entire row versus feedback tradeoff of [cr-count-menu](../cr-count-menu/result.md) at `ec5d93b9b542986256c01693700a60d6320afe0f`, even with a complementary count free in every row. Restoration has an exact second moment. The constructive transfer needs only positivity. In the oscillator experiment, (10) instead gives a necessary $`b+1=\Omega(dn/T)`$ for two preset lists linked by $b$ bits to cost $`O(H)`$ at $`d\le T=o(n)`$. The assigned policies have unrestricted feedback.

**Hold the random design fixed.** In the [external sensing experiment (11)](design.md), full Poisson counts and indicators of positivity take the same order of rows for exact support under independent fixed-density masks exactly when total signal intensity stays bounded. The loss grows exponentially in diverging total intensity. The freedom to use sparse rows in the menu comparison matters. These are distinct acquisition questions. Neither changes the all-union decoding guarantee above.

## Acquisition, encoding and computation

Apply [the sprint diagnostic](../../../../observation-loss.md) on the same hidden block prior. Include the partition and shared coins in each observation $Z$. Draw two conditionally independent copies of the truth given $Z$. If a fraction $f$ of signs disagree, maximum disagreement over all unions is $`f/119`$. At the small durations excluded by the testing argument, average neighbor TV is at most $`1/8`$ even for the full record. An independent posterior sample is one possible sign decoder. Therefore $`\mathbb E f\ge7/16`$, even if $Z$ only retains a report simulated from that record. Since $`0\le f\le1`$,

```math
 D_Z(2\varepsilon)=\Pr(f\gt238\varepsilon)
 \ge\frac{7/16-238\varepsilon}{1-238\varepsilon}.
```

This disagreement bound alone need not give failure above one third. The [nearest-list argument](converse.md#from-records-to-joint-answers) gives the required strict contradiction. At the upper durations, run the constructions at half tolerance. Their failure probability is at most $`1/12`$, so by applying the same report to both draws, $`D_{\rm report}(\varepsilon)\le1/6`$.

The constant cell estimate $`1/d`$ has squared risk $`1/(119^2d)`$ with just the partition, even when a union error stays substantial. In the squared-risk decomposition, passing the full record intact adds zero encoding loss. Starting with exact masses and retaining only a constant report loses that entire risk on this prior. With the actual upper policies a single rounded histogram of $`O(d\log_2(1/\varepsilon))`$ bits suffices **after disclosure**. One union uses at most $d$ additions, whereas enumerating the answers requires $`2^d`$ outputs. Storage during acquisition and real computation are free here. There is no claim about a blind message limit, finite-bit coding of unbounded counts or a computational lower bound.

## Sources, transfer and priority

* The physical inverse and response bounds are from [cr-late](../cr-late/construction.md) at `e5bcd2f8108c159c16ca6eefec19f525bdfbf503` and the pinned [timing calculation](../cr-timing/upper.md). The hidden test, posterior selection and quota method adapt the pinned [lower proof](../cr-timing/lower.md). For the general connection between sub-Gaussian selection and information see [Russo and Zou, Propositions 2 and 9](https://arxiv.org/pdf/1511.05219v3#page=14) and [the journal record](https://doi.org/10.1109/TIT.2019.2945779). The physical information charge and the stopped comparison are additional steps. For direct calibration see [cr-tolerance](../cr-tolerance/calibrated.md) at `99afeba443294d34dc34bfcc07d6c536cbbfe5c1`.
* The [independent miss model and correlation score of Li et al., (3)–(5)](https://arxiv.org/pdf/2601.11797v2#page=5) and [conference record](https://doi.org/10.1109/ISIT62367.2026.11653730) concern a different count likelihood. For [weighted LASSO, (1.1)](https://arxiv.org/pdf/1509.08892v2#page=2) and [Section 4](https://arxiv.org/pdf/1509.08892v2#page=9) we use precisely the Poisson linear observation and Bernoulli design. The support class, decoder and loss in (11) are our specialization. The proof also uses the [revealed-core method of Atia and Saligrama, (28)](https://arxiv.org/pdf/0907.1061#page=15). See [the design comparison](design.md#what-distinguishes-this-control) for the dilution, photon threshold and flux restrictions.
* I searched local research and scholarly records by terms and semantic similarity, checked references and citations by preprint and publication identifiers where available, and checked primary texts and recent web results. Coverage includes the November 10, 2026 S2AG computer science snapshot, arXiv through December 25 and partial July Crossref data. The local graph returned no references for several older preprints including the weighted LASSO paper despite citing papers. Its [journal DOI](https://doi.org/10.1109/TIT.2018.2869578) and the Arpino et al. conference edition had incomplete local linkage. The Li et al. citation coverage also differs between S2AG and OpenAlex. I used the linked preprint statements and did not establish identity across editions. **Priority remains open** on the timing transfer and the control results.

## Replay and limits

Run from the repository root. I used Python 3.12.13 with mpmath 1.3.0 and NumPy 2.2.6, Lean 4.19.0 and the sibling checkout of mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -e
base=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets
dir="$base/cr-poisson"
for file in "$dir/checks.py" "$base/cr-timing/check.py" "$base/cr-late/check.py" "$base/cr-count-menu/checks.py"
do
  .research-cache/venv/bin/python -B -Werror "$file"
done
for file in "$dir/Check.lean" "$base/cr-timing/Selection.lean" "$base/cr-late/Hidden.lean" "$base/cr-count-menu/Menu.lean"
do
  src="$PWD/$file"
  (
    cd lean
    LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$src"
  )
done
node graph/github_math.cjs "$dir"/*.md
```

All four Python checks passed. [The new tests](checks.py) include 9,576 nonempty masked compositions, 98 schedules, 108 prefix allocations, 72 sensing designs, 20 finite restoration sums and 40 clipping checks. The adaptive experiment bins both counts including their upper tails, with 35 layouts per sign and 553 leaves. The branch exceeding its allowance had probability about $`4.31\cdot10^{-5}`$. Mean squared Hellinger distance was about $`0.000181`$ against an upper bound of $`0.000267`$.

The pilot grid accepted 792 cases in each range. It exposed a missing factor of two in the initial numerical coefficient multiplying $`q_2/2`$. The corrected expression is explicit in [the short proof](early.md#short-cap) and checked in Lean. For the illustrative $`\rho=0.001`$ and pilot ceiling $`2/\sqrt n`$, at $`n=2^{32}`$ the long step can be just 32, below $`6\ln n`$. The test retains this adverse case. The proof requires sufficiently large $n$ depending on the chosen constants. These checks exercise components, without simulating an entire minimax policy.

[The new Lean file](Check.lean) checks the scalar divergence inequality, Poisson generating function and parity, restoration likelihood and its infinite second moment, the clipping inequality and the short coefficients. All seven declarations and five earlier declarations replayed with `#print axioms` listing only `propext`, `Classical.choice` and `Quot.sound`. The physical analysis, sequential conditioning, joint decoding, asymptotic estimates and control theorems remain hand arguments.

**Next decision.** Independently check (1), especially the change from blind physical orientations to disclosed logical signs, and the random weights and clipping in (7)–(8). A distinct follow-up would keep adaptive pool design and the oscillator but disclose only whether each count is positive. The saturation in (11) suggests testing whether sparse masks can recover the same criterion against unknown nuisances.
