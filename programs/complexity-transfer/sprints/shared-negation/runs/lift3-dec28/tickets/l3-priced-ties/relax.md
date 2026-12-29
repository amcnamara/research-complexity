# Full input access on a shorter interval

**GUARD · reuse · candidate.** The [restricted-query comparison](queries.md) also tests shortening the interval inside a tie. A completion may use narrow-interval queries which inspect **every** input and perform arbitrary work on that interval. These need not omit a block. We describe the limits of using the completed bits, with a quantitative allowance for untreated raw positions. Use the same two laws on the same matrix.

## Two substitutions under a fixed exterior

Fix an exterior pattern $z$ as in (9), with at most $`cM`$ positions exposed, and write $n$ for the remaining length and $`k=M-|z|`$ for the lower remaining weight. The upper remaining weight is $`k+d`$, where $`d=g-1`$. The two prescribed layers have **the very same exterior pattern**. This also applies with no exterior. The following description is required on the two ordinary slices in the remaining variables $x$.

Use an acyclic calculation with ordinary increasing operations on the remaining raw inputs and previous outputs, and the additional queries below. The number and positioning of the queries may be completely different on different exterior patterns. A query has a fixed set $J$ of omitted positions among the remaining ones, a threshold $i$ and a width $w$. Its score is

```math
        S=|x|-|x\cap J|+H(x,\text{earlier answers}),
```

where $H$ is increasing in all its arguments. This permits positively controlled changes of the cutoff. The query is zero below $i$, one at or above $`i+w`$ and arbitrary in between. It can use the actual full span bit there. In particular this relaxes the price of the hardest step of a shorter interval simulation. All downstream uses of the query as a bit are through increasing operations or further such queries. The score and omission must be specified, with every alternative access to raw bits represented in the calculation.

Make two new calculations in the same order. Replace each query by

```math
 \begin{aligned}
     Q_+(x)&=[\,k-|x\cap J|+H(x,\text{earlier replacements on }+)\ge i\,],\\[0pt]
     Q_-(x)&=[\,k+d-|x\cap J|+H(x,\text{earlier replacements on }-)\ge i+w\,].
 \end{aligned}                                                       \qquad (14)
```

Write $`F_+,F_-`$ for the respective resulting output functions on this fixed pattern. On the lower layer the output can only increase, and on the upper it can only decrease. Indeed a true bit below forces the actual score to reach the left edge, and a false bit above forces it below the right edge. Positive dependence of the score on earlier answers preserves these implications inductively. No monotonicity inside a query's interval is needed.

Let $`X\subseteq Y`$ have the two **uniform** remaining slice laws, and suppose simultaneously for every query

```math
                       |(Y\setminus X)\cap J|\le d-w .             \qquad (15)
```

Then $`F_+(X)\le F_-(Y)`$. Induct in the same order. At a replaced query the growth in the first two terms is at least $w$, and the increase in $H$ is nonnegative by the induction. Ordinary gates preserve order. The two separate expressions need not be increasing individually. Using only one optimistic expression on both signs would lose the displacement.

Suppose the probability of failure of (15) is at most $\xi$ for some coupling of the uniform remaining slices. Let $`\gamma_+,\gamma_-`$ be the absolute changes of expectation from those uniform slices to the true conditional laws of $`F_+,F_-`$ respectively. It follows by the two substitutions that the original conditional advantage at $z$ is at most

```math
                          \xi+\gamma_++\gamma_- .                  \qquad (16)
```

Exposing $z$ itself costs at most $`2^{-M/70}`$ in the comparison of each sign to its own uniform law. For a *global* conclusion one must also compare the different pattern probabilities of the bottom and top slices. A conditional bound alone would not license ignoring this term.

## Handling different exterior probabilities

First consider a single clipped exterior with the same tie cutoff $i$ on both sides. On any pattern with count $i$ the two uniform pattern probabilities differ by a factor independent of the pattern. Conditional on the count the uniform patterns have the same law. The sign pattern probabilities obey (7). Write $`p_+,p_-`$ for the two uniform upper tail probabilities **strictly** above $i$, and $`a_+,a_-`$ for the two masses at $i$. If (16) is at most $\xi'$ on every tied pattern, the two true tie averages are bounded by numbers $`x,y\in[0,1]`$ in the following comparison. Take the averages of the actual conditional acceptance probabilities over the common uniform pattern distribution. Then $`x\le y+\xi'`$, and

```math
 \begin{aligned}
     \delta
        &\le p_+-p_- + a_+ x-a_- y+2^{-M/70}\\[0pt]
        &\le \max(p_+-p_-,\,p_++a_+-p_--a_-)
                      +a_+\xi'+2^{-M/70}\\[0pt]
        &\le a_+\xi'+2^{-M/70}.
 \end{aligned}                                                       \qquad (17)
```

The last step uses stochastic ordering at both cuts. At an infeasible cutoff the clipped bit is constant. Thus this argument works even when the two conditional calculations after fixing the exterior are unrelated across tied patterns.

For **multiple** clipped levels with arbitrary positive processing there is also a sufficient common version. Suppose the same acyclic calculation and fixed omissions work before fixing the exterior, scores counting all positions except $J$ as above with $`k=M`$, and $H$ increasing in all actual raw and earlier bits. Allow extra ordinary increasing processing including exterior thresholds. Use (14)–(16) globally. To bound the two changes $\gamma$ one can then expose any $`cM`$ raw positions separately by (7) and apply (11) on each pattern to each substituted function. Neither substituted function has to be increasing for this approximation. This version permits any common choice of levels. Alternatively when the actual test itself has the small representations on every pattern use (9) directly. In all versions only the trial inputs provided by the actual raw mask are available to the circuit.

## Paying for exceptional increments

Here are three concrete regimes for (15).

1. If $`w+|J|\le d`$ for every query, (15) always holds. This includes all full-length intervals narrower than the required $g$ layers, even of width $`g-1`$. Any number of full-count clips with $`H=0`$ in this case become constants on each side.
2. Under the random ordering coupling the $d$ added positions form a uniform subset of the $n$ positions. For $`w\le d`$ an upper bound on $\xi$ is

```math
             \sum_{\rm queries} \binom{d}{d-w+1}
                    (|J|/n)^{d-w+1}.                              \qquad (18)
```

   Indeed sum over choices of the required added positions and use the falling factorial ratio. Repeated scores need only one charge for a common $`J,w`$. For all polynomial banks with $`w\le(1-\eta)d`$ and $`|J|\le M^{1-\beta}`$ at fixed $`\eta,\beta\gt0`$, the error is $`M^{-\Omega_{\eta,\beta}(d)}`$. The conditions on $J$ and $w$ may depend on the fixed pattern. This handles arbitrary overlap.
3. Even linear omissions are possible. Suppose the counted sets are unions of cells of one partition of the remaining positions, each cell having length at least $`C_\eta n/d`$, and $`w\le(1-\eta)d(n-|J|)/n`$. Use the [balanced quantile tree](../l3-counted-exteriors/linear.md#proof-of-38) at `63b00d385075cd58aa711ce6c6d967675db74e4c` on just the two uniform slices. More explicitly, split into halves by number of cells. With a current total difference $e$ on $l$ positions, couple counts on a child of length $r$ by common quantiles. Its increment lies within two of $`er/l`$ except with probability $`\exp(-\Omega(M^{1/9}))`$ by the [quantile estimate](../l3-counted-exteriors/joint.md#coupling-counts-on-uniform-slices). The same bound on deviation holds for the other child. The usual uniform tail estimate on all unions at tree nodes keeps densities in $`[0.4,0.6]`$ with negligible error. The total density change down any path is at most eight divided by the smallest cell length, by the reciprocal sum for the balanced tree. Taking $`C_\eta\ge16/\eta`$ keeps all differences positive and at most $`2d`$ until the first exception. On successful paths take a common random ordering inside each cell for the two prescribed counts. This gives nested patterns and the necessary increments on **all** indicated unions. For a full coupling including exceptions, when the bounds first fail retain the common-quantile draws already made and use ordinary nested completions whenever possible. Both child differences are always nonnegative, since a quantile increment is between zero and $e$ by the ordinary nested coupling. Hence a nested completion always exists. The total exceptional probability is $`M^{-\omega(1)}`$ by the union bound.

## Explicit class and sharp failure test

After the substitutions, apply (11)–(13) separately on the two sides, counting **every untouched raw dependence**. For example choose $q$ disjoint blocks among the remaining positions as in (5) with $`q=\lfloor\epsilon\log_2 M/12\rfloor`$ and $`b=\lfloor cM/(2q\log_2(2q))\rfloor`$ for $`0\lt\epsilon\lt1`$. Allow arbitrary networks of the narrow queries and ordinary gates in branches, with the following restriction. In each branch the ordinary raw inputs, omissions $J$ and dependencies of every score addition $H$ together avoid one common designated block. The original count and the answers *inside* a narrow interval may read that very block and all other inputs. The designation can change across branches. After (14) each entire branch output becomes a factor omitting its designated block, even if there were many narrow queries in the branch.

Now use those outputs and **all raw inputs separately** in global votes as in (12) or (13). The restricted branches can share computations. They can also follow previous global votes when those are fixed along a transcript. In this latter description the actual calculation must still satisfy the positive dependence used in (14)–(16). Under any regime above with negligible $\xi$, no such completion achieves $`s/\delta^2\le M^3g^2`$ for a single clipped test. Indeed the two $\gamma$ terms are less than any prescribed inverse polynomial by the preceding estimates. Combining (17) with (10) gives the contradiction. This is an exclusion for a class using actual full-access interval operations and actual raw bypasses.

The width condition cannot simply admit $`w=g`$ even with no omissions. Center an interval of that width at the true lower endpoint and use the whole reviewed positive bit there. After fixing the same exterior pattern, both extreme weights remain in its free interval, and (15) asks for a negative upper bound on an empty intersection. The comparison then gives no obstruction. This diagnoses the role of a genuinely full-width interaction, independently of its price.

[Compare.lean](Compare.lean) verifies the increment implication, the width failure, two-sign error accounting, the reattachment of a single common tie and complex norm summation. [compare.py](compare.py) tests 24,720 tie comparisons. In 7,332 cases dropping the open-tail term would violate the same error bound. It also checks 158,764 displacements, including 965 full-width failures without omissions, and 1,375 exact rational Chebyshev controls.
