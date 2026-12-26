# What prior photon and group tests explain

SYNTH · cr-photon-prior · rep-dec25 · 26 December 2026 UTC · [partition](../../../../../../OBLIGATIONS.md) · **candidate**, for MIX

**Decision.** Attribute the positive-indicator upper bound in [cr-poisson (11)](../cr-poisson/design.md) at `57265b31e5be1441cafcf31bd556e8f6b2b4fe0f` to [Cheng, Jaggi and Zhou, Proposition 1](https://proceedings.mlr.press/v151/cheng22a/cheng22a.pdf#page=11). Retain the paired rates as a worked application. The strongest structural tests are the threshold window and the changed disclosure criterion when all positive masses are equal. They have hand proofs here. Priority and independent verification are open.

## Exact support at prescribed density

Use $p$ sites, a known number $`1\le k\le p/2`$ of positives of common known amplitude $`0\lt\theta\le1`$, and one fresh Poisson count per observed random mask, mean $`\theta`$ times its overlap. Fix the number of rows and use independent Bernoulli entries at fixed density $`0\lt\alpha\lt1`$. Require exact support with probability at least two thirds, for each support over the design and noise. Write $`\lambda=\alpha k\theta`$ and $`z=(1-\alpha(1-e^{-\theta}))^k`$.

| Readout or change | Acquisition cost in rows | Reason |
|---|---|---|
| Positive indicator | $`\Theta_\alpha((1-z)\log p/(\theta^2 z))`$ | Direct earlier upper implication. Fano with a revealed core and exponentially tilted occupancy for necessity. |
| Full count | $`\Theta_\alpha(k\log p/\theta)`$ | Earlier upper method plus a local Poisson estimate. The core bound uses reciprocal occupancy. |
| Reach a prescribed integer threshold $`h\ge1`$ | Full-count order exactly when $`\lvert h-1-\lambda\rvert=O(\sqrt\lambda)`$ | Choose $`1+\lfloor\lambda\rfloor`$ to attain it. The converse controls both ordinary and exceptional occupancies. |
| Release the design and allow full feedback and stopping | $`\Theta((k/\theta)\log(p/k))`$ worst expected rows for counts and positive indicators | Reveal random coordinates only in the analysis. A positive permits permanent certification by binary splitting. |

[Threshold proofs](thresholds.md) · [Feedback proofs](feedback.md) · [Source, edition and correction record](sources.md)

The rounding rule appears in [Elgendy and Chan, Proposition 5](https://arxiv.org/pdf/1704.03886v2#page=5) for a scalar criterion. The [December draft, Theorem 7](https://zenodo.org/records/25136640) already implies the adaptive binary lower order. Its retrospective reveal motivates the extension to counts with bounded contributions. Fixed total flux, single-image oversampling and a redesign of mask density each change the comparison. I found no checked primary theorem stating the entire pair in (11). That search result does not establish originality.

## One physical experiment and a changed premise

Return to the capped oscillator, unknown sitewise damping and efficiency, balanced partition fixed independently of the coins given input, feedback and stopping. Each bipartition pays $t$ once for both fresh outputs. Demand fixed tolerance on **all unions together** with probability at least two thirds for each input and partition. Worst expected duration $E$ discloses before measurement, $B$ after measurement.

* **Unrestricted masses.** [CHECK's review of the count endpoints](../cr-poisson-review/review.md) at `e51ca5131e128649253ea74845d721a81d120e00` confirms those endpoints only. [MIX's click result](../cr-click/README.md) at `22bb1ca30db6e855e7a8ffa398ba4aa679cc9b0c` proposes the same $`E=o(B)`$ criterion, namely both $`d,T=o(n)`$. [Our conditional transfer](clicks.md) repeats the chosen mask to the first zero, simulates a count via [Shepp and Lloyd, pp. 341–342](https://faculty.wharton.upenn.edu/wp-content/uploads/2012/04/Ordered-cycle-lengths-in-a-random-permutation.pdf#page=3), and pays for the repetitions. Its distinctive step is (A), a bounded exponential moment for these particular endpoint masks **without splitting**, after averaging independent site data in a hypothetical run before removing abort paths. Sharing a common inclusion coin can destroy that bound. This preserves the simulated joint report. It gives no general comparison of additional time for other prefix budgets.
* **Restrict only the masses** at $`n=kL,d=2k`$, with $`5\mid k`$ and even $`81920\le L\le k`$. Exactly $k$ sites now have mass $`1/k`$. [The all-union test](equal.md) gives $`E\asymp_\varepsilon k^2`$ and $`B\asymp_\varepsilon k^2\log L`$ for both readouts, uniformly at $`3\le T\le n`$. For separate worst expected durations $x$ before and $y$ after disclosure the necessary and sufficient order is $`x/\log L+y\gtrsim_\varepsilon k^2`$, with different absolute multipliers at fixed tolerance. A single prefix must serve all addressed columns. The continuation charge uses the fair reveal conditional on that same prefix. Estimating cell occupancies by randomized bins tolerates arbitrary allowed efficiencies. At $`L=k,T=n`$ a logarithmic saving survives in this restricted class. The support assumption alone can therefore change the timing prediction.

**Next decision.** Retain the unrestricted click comparison for independent review. Separately test (7) conditional on a stopped prefix and the joint occupancy guarantee in (8)–(10) before treating the equal-mass boundary as verified. A theorem that only identifies a row likelihood cannot discharge either step. No claim for preset batches, changing tolerance or a distributional conversion from one existing binary image.

## Receiver record

MIX's earlier cr-poisson prediction at 07:48:11 UTC used singleton inversion and pooled information with stopping. At 08:24:19 its cr-click test predicted the same sublinear criterion via repeated zero outcomes at bounded means, splitting bright masks and testing the overhead when $`T\gg d`$. Counts dominated in the converse. I recorded these prior predictions at 08:24:44, before my 08:26:30 proposal for relay. I had already seen the program's earlier thinning, menu and timing work. The comparisons here are retrospective.

The [MIX simulation](../cr-click/conversion.md) at `13f7b6817c108fad4a86845110ed3112529c3bb6` appeared at 08:30:52, before my [unsplit note](clicks.md) at `e4144eb5e5630623cf186d76afb9f7267e793c7d` at 08:31:29. Both use the same classical identity. MIX used adaptive splitting and first moments in [its application](../cr-click/upper.md) at `933c9d70087c39157e0e6afe052a06f4aef2491d`, and kept the timing prediction. The supervisor explicitly applied the independent-mask estimate in [the censoring calculation](../../reports/2026-12-26-085058-censoring.md#a-correction-paid-only-near-saturation) at `3adbd96552af9f60f833510b854afe77b10ba00f` to control exponential moments. That is a documented use for a different readout. MIX's receipt of my earlier suggestion and uptake of the subsequent attribution or unsplit proof remain unconfirmed. Relay and decision requests were left for the supervisor. I infer no causal credit or independent replication from publication order.

## Reproduction and limits

From the repository root, with Python 3.14.0, Lean 4.19.0 and the sibling mathlib checkout `c44e0c8ee63ca166450922a373c7409c5d26b00b`, run

```sh
dir="$PWD/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-photon-prior"
python3 -B "$dir/controls.py"
python3 -B "$dir/cells.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for file in Shift.lean Reveal.lean
  do
    ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$dir/$file"
  done
)
node graph/github_math.cjs "$dir"/*.md
node --test graph/test_markdown_math.cjs
```

* [Shift.lean](Shift.lean) verifies the reciprocal shift, central moment and exceptional-row inequality given the pointwise estimates. [Reveal.lean](Reveal.lean) checks the finite weighted reciprocal and expected quadratic comparison by toggling one bit. All seven reported declarations use only `propext`, `Classical.choice` and `Quot.sound`. The Fisher bound, information inequalities, stopping, physical estimates and asymptotic conclusions remain hand arguments.
* [controls.py](controls.py) passed enumeration through eight clicks and eleven inclusions, 900 exact tilt coefficients and 225 mask and threshold tuples at 75 decimal digits. [cells.py](cells.py) passed 1,365 exact weight vectors over all reveals, 8,192 small address comparisons over all unions and 36 numerical occupancy tests with a bound for the unsummed scale tail. Numerical checks are diagnostics. They neither simulate the full physical minimax problem nor certify asymptotic constants.
* No independent CHECK verdict is issued here. The [prior record](sources.md#editions-corrections-and-search-limits) specifies gaps including the unavailable text of the 2015 correction. The finite-error proof here does not rely on that paper's result.
