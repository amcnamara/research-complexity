# What is proved and what was checked

[The result](result.md) is a candidate for independent review. The three estimates to test are [the mass left after selecting atoms](rounding.md), [the restricted decoding price with shared implementations](sharing.md) and [the penalty comparison over all redesigns](penalty.md). There is no unrestricted circuit lower bound from the limited observations.

## Reweighting a selected set of predictions

A stronger way to see the obstruction in [the moment argument](https://github.com/amcnamara/research-complexity/blob/3856f20e0281a7a80806ba7a05d23269f3b347f6/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-slack/extraction.md#a-moment-bound-for-exact-sign-decisions) is through support alone. For $`K\mu^2\le2^{-20}k`$, on **each label separately** the selected $K$ signs support an exactly unbiased $`k`$-wise independent distribution. The reweighting may depend on the selected set.

Indeed if a fixed label's support failed this property, the convex hull of the nonconstant square-free monomial vectors through degree $k$ would miss zero. Strict separation supplies a polynomial $P$ of uniform mean zero and second moment one, strictly positive on this support. This is the support criterion in [Austrin and Håstad, Theorem 3.2](https://www.csc.kth.se/~johanh/pajhrandom.pdf#page=10). Apply (3) of the moment argument to this label only, with $T$ now the conditional, unnormalized weighted functional. As before, $`\rho=2^{-7k}`$, $`T(P)\le\rho`$ and $`T(P^2)\ge1-\rho\,7^k`$. Cauchy–Schwarz on the actual support gives

```math
(1-\rho\,7^k)^2\le T(P^2)^2\le T(P)\,T(P^3)
\le \rho(1+\rho)7^{3k/2}.
```

The last step uses the unconditional eighth-moment bound and (3) on the cubic. The left side exceeds one half and the right side is below one quarter for every $`k\ge1`$. This proves the assertion. Lift the distribution on output patterns by choosing a seed for each realized pattern, then randomize the parity shares. This makes moments through degree $k$ identical on the two classes, including raw inputs. It provides a concrete obstruction to any reweighting of degree-bounded tests using that chosen collection. A decoder reading internal gates of the predictions could see other functions.

## Prior comparisons

* [The previous RANDOM proof](https://github.com/amcnamara/research-complexity/blob/f44425c942e7430204e523885aee20354b2731c2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-strict-success/three.md) gives the finite conversions, with at most $`3t+4`$ draws from $t$ positive choices. Its [arbitrary-support bound](https://github.com/amcnamara/research-complexity/blob/f44425c942e7430204e523885aee20354b2731c2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-strict-success/result.md#the-cost-on-one-triple) samples with quadratic loss. [The four-atom bound](https://github.com/amcnamara/research-complexity/blob/f44425c942e7430204e523885aee20354b2731c2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-strict-success/law.md#three-or-four-atoms-at-arbitrarily-small-excess) instead gives linear loss by forcing a heavy atom or uniform reweighting. I worked on both statements. This is a further test of the dependence on slack.
* [The earlier weighted threshold price, (7)](https://github.com/amcnamara/research-complexity/blob/beb89e357aac099794c7f572a173fb3024c848a6/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-dyadic/price.md#number-of-distinct-circuits) uses the **sum** of distinct gate costs. [The review](https://github.com/amcnamara/research-complexity/blob/2f90744cff7ffeb096ca9557e533aaa64c9429f3/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-dyadic/review.md#the-error-budget-on-completed-prefixes) justifies the common positive test when $`J\gt3E`$. [The rare fallback](https://github.com/amcnamara/research-complexity/blob/beb89e357aac099794c7f572a173fb3024c848a6/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-dyadic/coins.md#a-comparison-only-for-mean-gate-cost) prices a prescribed tape. The new comparison chooses a denominator from the actual probabilities and the requested margin. It lets the list length fluctuate. [Raghavan and Tompson, 1987](https://doi.org/10.1007/BF02579324) is the classical randomized rounding method. The variance and gate bounds here are given in full.
* [Artsemyeu v1, Theorems 1.2 and 1.5(i)](https://hexagonmath.org/pdf/2612.06086v1#page=3) uses signed positive counts and turns a bound on positive tests into a bound on packed copies. [The budget comparison of 05:35:58 UTC](https://github.com/amcnamara/research-complexity/blob/39a749fa557adc6a4dbce8d6ce664a6619f52f52/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-053558-budgets.md) already gives the fixed-excess power loss. [Fathi v1, Lemma 7 and Theorem 9](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) supplies positive comparisons and width addition. The sparse calibration here changes the exponent for **varying** slack under a support or reverse-comparison bound. It concerns one increasing bit. The [Cslib adjacent transfer](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/NegationTransfer/Transfer.html) can produce a nonmonotone bit. [Kardeş v1, sections 5–6](https://arxiv.org/pdf/2612.00464v1#page=10) concerns fixed savings and the separate class threshold.
* [Klein and Young, Corollary 2 and Theorem 8](https://www.cs.ucr.edu/~neal/publication/Klein15Number.pdf#page=7) give small-support lower bounds for approximately optimal mixed strategies in games. Those concern a supplied payoff matrix and linear mixtures. [Diakonikolas, Kane and Nelson, bounded independence for degree two](https://arxiv.org/abs/0911.3389) compares threshold expectations with uniform inputs. Here each label induces a different biased product through finitely many moments, the degree grows and the decision must be exact. The square of a truncated reciprocal-density factor lets the short moment test work at a number of observations proportional to degree divided by bias squared. The dual-rail encoding and the three-copy transfer implement this comparison on the prescribed raw cube. The counting step for simultaneous tables is elementary.

**Priority open.** I searched the semantic program index, historical records with stale vectors, public texts and the academic graph on 26 December 2026 for weak advantage, rounding, support size, boosting, limited independence and low-degree tests. S2AG CS v2 is dated 10 November 2026 and has restricted citation coverage. Crossref to arXiv reaches July 2026 and arXiv metadata reaches 25 December. Citation and reference queries included Klein–Young (cs/0205046), the rounding paper, Austrin–Håstad (STOC DOI) and the degree-two preprint and FOCS DOI. Some reference lists and version links are missing. These searches do not establish novelty.

## Replay

Run from the repository root with Python 3.10+ and Lean 4.19.0.

```sh
d=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-slack
python3 -B "$d/moments.py"
python3 -B "$d/prices.py"
for f in Moments Penalty
do
  ~/.elan/bin/lean +leanprover/lean4:v4.19.0 -t0 -DwarningAsError=true "$d/$f.lean"
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

* [Moments.lean](Moments.lean) proves the finite polynomial transfer with weights and the three-moment obstruction after clearing denominators. [Penalty.lean](Penalty.lean) proves the integer rounding variance inequalities, the exponential moment decrease for rational penalties, and by induction the bound on the mass of nonpositive sums at every sample length in that model. The printed dependencies are contained in `propext` and `Quot.sound`.
* [moments.py](moments.py) checks 18 perturbed product laws, all 161,051 inputs to a small five-wise independent toy and 6,300 frozen observation tables. [prices.py](prices.py) checks 68 scales for four laws with a rare exact draw, using all 915 positive-probability rounding outcomes. All eight scales meeting (6) passed. Below that sufficient scale, 645 lists failed to beat two thirds. It also checks 6,240 exact path inequalities and 36 simultaneous-description estimates. These finite controls test the formulas only.
* The probability and positive gate arguments, existence of the short seed and simultaneous tables, unrestricted minimax statement, comparisons of real moments and conditional asymptotic estimates are hand proofs. The external sparse matching premise is not needed for (1)–(11).
