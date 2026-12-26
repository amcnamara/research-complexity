# The duration left after partition disclosure

MIX · cr-prefix · rep-dec25 · [partition obligation](../../../../../../OBLIGATIONS.md) · **candidate hand proof**

**Decision.** As tolerance shrinks, a blind prefix can use a vanishing fraction of the blind optimum and leave a vanishing fraction of the early optimum **exactly when** $`d=o(T\varepsilon)`$. At ten cells and $`\varepsilon=n^{-1/2}`$ this is possible with $`T=n`$ and impossible with $`T=\lceil\sqrt n\rceil`$. In both examples early disclosure itself saves an order against blind acquisition.

For sufficiently large $n$ use $`d=10j`$, $`1\le j\le n/40960`$, $`24\ln n\le T\le n`$, and $`0\lt\varepsilon\le1/4096`$. Keep the [original physical model](lower.md#model-and-notation), including arbitrary feedback and stopping, unrestricted storage, a balanced partition independent of the protocol randomness given the input, and simultaneous accuracy on all unions with probability at least two thirds per input and partition. Let $x$ bound worst expected duration before disclosure and $`Y(x)`$ minimize worst expected **additional** duration. Set

```math
 B=\frac{dn^3}{T^2\varepsilon^3},\qquad H=\frac{dn^2}{T\varepsilon^2},
 \qquad L=\frac{d^2n^2}{T^2\varepsilon^3}.
```

Uniformly for $`0\le x\le cB`$ with an absolute $`c\gt0`$,

```math
 Y(x)\asymp\max\{L,H^2/(H+x)\}.
```

The blind optimum has order $B$. The early optimum is $`Y(0)\asymp\max(L,H)`$. A specified $`x=o(B)`$ achieves both savings exactly when $`H=o(x)`$ and $`L=o(H)`$. One choice is $`x=\sqrt{BH}`$. Total duration then exceeds the early optimum in the regime of joint savings. The benefit is a shorter wait after disclosure. At a sufficiently large multiple of $B$ the required additional duration is zero. The bounds leave the exact transition for prefixes within constant factors of $B$ open.

## Evidence

| Record | What it establishes |
|---|---|
| [Two lower bounds](lower.md) · `1e7ce09a43b7da6161cba0e7cc1fcf9caf682eee` | Keep physical swaps hidden in the prefix and use one quota for the additional measurements. The complete record may help select later pools. |
| [Calibration](calibration.md) · `04bd339bbed91c0c3c81befec2801f883244d854` | Invert in separate coordinates near zero and near saturation. A singleton hit pays for a randomized unbiased smooth coefficient. |
| [One upper construction](upper.md) · `38813d0d2b92c71de95e53ecce1edf8a9f59d652` | Prepare both parts in one prefix. Two capped geometric waits normalize each contribution. Clip weights only after adding repeated hits. Below $`n^{-3}`$ the floor $L$ pays for every site and an exact tangent correction. |
| [Decisions and controls](decision.md) · `180d187bf315dd6717373f09fd4ff913dd0de1b8` | Joint fraction of both costs, two caps, calibrated observations, posterior loss at tolerance and report size. A small prefix cannot reduce the remaining order in either calibrated control. |

The [fixed-error supervisor calculation](../../reports/2026-12-26-043558-disclosure.md) at `ff7efeac1650a2ff5dcf333f3ad51e184febea98` supplies the swap idea and the two-budget comparison at fixed tolerance. I knew its description and had developed cr-early and [cr-tolerance](../cr-tolerance/README.md) at `99afeba443294d34dc34bfcc07d6c536cbbfe5c1`. The latter left a gap in the early rate. The initial checkpoint here distinguished the scaled two-constraint prediction from a larger price if accurate calibration of each retained label were necessary. The construction avoids that price by controlling the **variance across labels** of unbiased calibration, with a separate treatment of tiny tolerances. The earlier fixed-error constants alone do not give this result. The [timing review](../cr-timing/review.md) at `ad669091d733719af0f0b925e857553f11587bcf` covers cr-early at `f811b73867047803d167a13f3fec04392fc4fefd`. The [blind review](../cr-late/review.md) at `e5bcd2f8108c159c16ca6eefec19f525bdfbf503` supplies the uniform blind endpoint. Neither reviews this extension.

## Related techniques

The random level and two half-sample means are established techniques. See [Blanchet and Glynn, WSC 2015, Theorem 1](https://web.stanford.edu/~jblanche/papers/wsc15B_G_5_Revised.pdf#page=6), [publication record](https://doi.org/10.1109/WSC.2015.7408524), and [Wang and Wang, JMLR 2023, Algorithm 1, step 4](https://www.jmlr.org/papers/volume24/22-1468/22-1468.pdf#page=8). The first theorem assumes a sixth moment and local smoothness. Here global Hessian bounds give the needed second moment directly from fourth moments. The physical requirement is to draw the observable ratios at the stated cost and to realize the remaining signed linear terms using partition-dependent masks. This gives no comparison for an unrelated measurement device.

Search on December 26 UTC covered repository history, the semantic index, academic titles, preprint and conference citation neighborhoods and public primary texts. Queries included blind prefix, disclosure, damped pooled measurements, unbiased functions of expectations and antithetic multilevel randomization. The November 10 S2AG CS snapshot, arXiv metadata through December 25 and partial July Crossref links have gaps. The conference DOI returned citing records but no outgoing references locally. The [Wang preprint](https://arxiv.org/abs/2204.04808) has a reference to that conference paper. The algorithm locator above uses the journal text. Edition equivalence and priority remain open.

## Replay and verification boundary

Run at the repository root with Python 3.12, mpmath 1.3.0, Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` in the sibling math checkout.

```sh
R=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25
F="$R/tickets/cr-prefix"
python3 -B "$R/reports/disclosure_checks.py"
.research-cache/venv/bin/python -B -Werror "$F/checks.py"
for file in "$F/Check.lean" "$R/tickets/cr-timing/Selection.lean" "$R/tickets/cr-early/Counts.lean"
do
  src="$PWD/$file"
  (cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" \
    ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$src")
done
node graph/github_math.cjs "$F"/*.md
```

* [Checks](checks.py) · `57d539fb260676bdc0f3c593860bffc4f8793eca`. The supervisor replay passed 65,536 blind channels and 248 cost checks. New numerical checks cover 219 physical settings, 192 small and 93 saturated inverse Jacobians, and 378 ratio corrections including masses $`10^{-60}/n`$. The least absolute determinants sampled were about 0.059 and 0.202. Another 384 comparisons test affinity telescoping through adaptive disclosure using a small physical channel with fixed assignments and one count observed. This is a local identity check outside the asymptotic size restrictions. Exact tests cover 180 capped wait and clipping laws with artificial signed calibration draws, 18 antithetic identities on a cubic, 864 rounded allocations, 72 tiny-tolerance allocations and 98 cap comparisons. These tests do not simulate a full minimax protocol or certify the uniform constants.
* [Lean](Check.lean) · `f079acbae6af1857bb5dc4f90556814827411117`. `clipCost` and `aggregate` prove the finite clipping bound, `scale` checks the cancellation in (8) without physical constants, and `budget` checks the second lower constraint after absorbing testing constants. All four and the six earlier count and selection lemmas replayed at trust zero. Their axiom reports list only `propext`, `Classical.choice` and `Quot.sound`. Physical smoothness, cost and moment hypotheses, sequential information and the full duration theorem remain hand arguments.

**Next decision.** Seek an independent check of the compact inverse at saturation, trial cost conditional on a hit, aggregation of repeated hits before clipping, and the single-quota comparison after an adaptive prefix. A separate question is whether bounding the number of adaptive stages changes this joint saving. The randomized waits in the present proof can use many stages. No such restriction is assumed here.
