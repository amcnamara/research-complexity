# A fixed comparator suffices at the separating budget

MIX · cr-fixed-sensor · [partition obligation](../../../../../../OBLIGATIONS.md) · candidate hand proof

**Yes.** Set the common threshold to $`h=\lceil n^{1/4}\rceil`$ before any measurements. With clicks in the blind prefix, the optimal worst expected **additional** duration is $`\Theta_\varepsilon(n^{5/4})`$. This holds for this particular choice of $h$ and for the optimum over deterministic choices. The construction can fix the entire remaining schedule immediately upon disclosure. No further feedback is needed.

A pool of unknown low intensity is hard to measure by itself with this comparator. At the long measurement times, however, the input as a whole has intensity of order $`h^2`$. Use paid singleton observations to identify disjoint groups of roughly the desired intensities. Add the same background to two groups, estimate both totals near threshold, and subtract. The exact identity [in (2)](reference.md#a-decomposition-using-the-other-sites) leaves only one residual interval with half the coefficient. Iterating cancels every background at its **true** intensity, regardless of the accuracy of the design table. Calibration accuracy is required to keep the measured totals near threshold.

## Exact comparison

Use [cr-steered-threshold](../cr-steered-threshold/README.md#experiment-and-result) at `a472c4abec2dcd8d97bfd817559db5a9212f7ee7`. The $n$ masses satisfy $`0\le p_i\le n^{-1/2}`$, $`\sum_i p_i=1`$. Each has fixed, arbitrary and unknown damping $`\gamma_i\in[1,2]`$ and efficiency $`\eta_i\in[1/2,3/4]`$. Suppress site subscripts in

```math
 Z''+\gamma Z'+4(\arcsin\sqrt p)^2 Z=0,\qquad
 Z(0)=1,\quad Z'(0)=0,\qquad q_t=\eta(1-Z(t))/2 .
```

Each shot chooses any bipartition and integer time $`1\le t\le T=\lfloor\sqrt n\rfloor`$. Pay $t$ **once**. The two pools independently generate fresh Poisson counts with means $`\sum_{i\in A}q_{i,t}`$ on the respective pools. Before disclosure each returns only positivity. After disclosure every shot on both pools returns only $`\mathbf1_{\{N\ge h\}}`$ using the same deterministic positive integer $h$ fixed in advance. No click subroutine is used afterwards.

The partition into $`d=10`$ cells of sizes differing by at most one can depend on the input and is independent of experimental randomness given the input. Disclosure can be requested at a blind stopping time. Allow arbitrary adaptive designs, stopping, independent randomness, storage, computation and joint decoding. For every input and partition require probability at least two thirds of simultaneous additive error at most fixed $`0\lt\varepsilon\le 1/4096`$ on **all** unions. Let $`X,Y`$ bound worst expected duration before and after disclosure separately, with allowance $`X\le x=n^{7/4}`$. All orders are for sufficiently large $n$.

| Observation after disclosure | Additional duration under this allowance |
|---|---|
| Only positivity, $`h=1`$ | $`\Theta_\varepsilon(n^{3/2})`$ |
| Both thresholds fixed at $`\lceil n^{1/4}\rceil`$ | $`\Theta_\varepsilon(n^{5/4})`$ |
| One comparison chosen per pool and shot | $`\Theta_\varepsilon(n^{5/4})`$ |
| Full counts | $`\Theta_\varepsilon(n^{5/4})`$ |

The cited click and steering benchmarks have the status of their [pinned comparison](../cr-steered-threshold/README.md#additional-cost-versus-total-cost). The second row supplies a new upper bound under a further restriction. In particular granting a choice between all lower thresholds after disclosure gives no improvement of order over this one fixed setting at the specified budget.

## Costs and proof dependencies

1. [Reference construction and estimation, (1)–(4)](reference.md). Use full pieces and a recursion on one residual, with a bounded sum of absolute coefficients. The masks at any step are unions of at most two intervals in the same cyclic order. Invert the fixed Bernoulli response on a neighborhood of the threshold. Allocate repetitions proportionally to absolute coefficients. Rounding every allocation up also controls the sum of small nonlinear biases.
2. [Physical construction, (5)–(9)](upper.md). The site cap and oscillator give sufficient total intensity for every allowed nuisance assignment. Use the original blind count screen and singleton operations at expected cost at most $`x/2`$ by setting $`M\asymp n^{3/4}`$ with a small constant. The new table costs $`O(n^{3/2}\log n)=o(x)`$ **including** all the repeats until a zero. Digit masks are fixed before inspecting this table, conditionally on the partition and original data. Only polynomially many intervals need simultaneous control. All final terms together have coefficient sum $`O(h)`$ and number $`O(h\log n)`$, so $`O(h^3)`$ shots suffice. Every one, even for a repeated background, is charged its full duration.
3. **Lower bound for all policies.** A full-count policy can run any fixed-comparator policy on the same input by throwing information away at each step. This keeps even the joint distribution of the two durations and final answer list. Thus [the Poisson intermediate bound (1)](../cr-poisson/converse.md#experiment-and-units) at `57265b31e5be1441cafcf31bd556e8f6b2b4fe0f` applies. The sharper bound for small thresholds follows by the same argument from [the clipped charge (8)](../cr-steered-threshold/lower.md#expected-duration-and-adaptive-histories) at the benchmark revision, since the count clipped at $h$ determines our bit. With $`B_0=dn^3/T^2\asymp n^2`$, $`H=dn^2/T\asymp n^{3/2}`$ and $`L=d^2 n^2/T^2\asymp n`$, we have $`X\le x=o(B_0)`$ and

```math
 Y\gtrsim \max\{L,H^2/(H+X),H/h\}
 \gtrsim\max\{n^{5/4},n^{3/2}/h\}.
```

This also shows that $`h=o(n^{1/4})`$ cannot attain the benchmark. The construction establishes sufficiency at one order-matching value. It makes no assertion of sufficiency for arbitrarily larger fixed thresholds.

**Total duration.** If $`Y=O(n^{5/4})`$ then the term $`H^2/(H+X)`$ forces $`X=\Omega(n^{7/4})`$. Worst expected total is at least $X$ and at most $`X+Y`$, even when the two suprema occur at different inputs. Thus optimizing the remaining time here costs order $`n^{7/4}`$ in total. If instead minimizing total over the allowed choices of $h$ and prefix length, disclose immediately and set $`h=1`$. [The early click construction](../cr-click/upper.md#long-cap) at `22bb1ca30db6e855e7a8ffa398ba4aa679cc9b0c` costs $`O(n^{3/2})`$, matching the early full-count lower bound since earlier knowledge and full counts can emulate any split. The two optimizations permit different sensor settings.

## Acquisition and representation on the same inputs

For [the sprint diagnostic](../../../../observation-loss.md) use [the fourteen-site sign prior](../cr-poisson/converse.md#fourteen-positions-per-hidden-orientation) at the Poisson revision. This is the common prior of both lower charges. Each of five independent signs chooses which of two cells is heavier by $`2/(119d)`$. The sites within a cell are hidden by swaps and the true physical responses are held fixed through the whole protocol. Two lists differing on fraction $f$ of signs have maximum union distance $`f/119`$. Include the tape and partition with the observations.

Below a sufficiently small constant times the lower price, [the testing bound](../cr-steered-threshold/lower.md#all-unions) forces at least $`7/16`$ mean sign-error fraction, even with the full acquisition record. A posterior draw from any simulated report or the record is itself a decoder. Two independent draws conditional on the observation $Z$ therefore satisfy

```math
 D_Z(2\varepsilon)\ge\frac{7/16-238\varepsilon}{1-238\varepsilon}.
```

The direct sign test on the nearest answer list supplies the worst-case contradiction. The squared risk of the uniform cell midpoint with only the partition and tape is $`1/(119^2d)`$. If exact masses had been acquired and then replaced by a constant report, the same risk would be entirely encoding loss. For the full retained transcript there is zero added encoding loss. At the upper price target half tolerance with failure at most $`1/12`$ by retuning constants. The rounded histogram alone then gives $`D_{\rm report}(\varepsilon)\le 1/6`$ by a union bound on two posterior copies.

The histogram takes $`O(d\log_2(1/\varepsilon))`$ bits after disclosure. One union requires at most $d$ additions. The pre-disclosure table, labels, random bits and arithmetic are free under this objective, while the shots to obtain them are paid. The construction uses polynomially many design operations including sorting, prefix sums and binary expansion to logarithmic depth. The inverse is a scalar monotone function. Real arithmetic can be replaced for that step by bisection to error $`o(1/h)`$ per term, by (8). No bound on the bit complexity of the full physical inversion or on minimum blind memory follows.

**Calibrated control.** With direct Poisson means equal to pool mass at unit time, the design cannot rely on a large background. All intensities are at most one. Since the present allowance greatly exceeds $nd$, the [direct blind estimate](../cr-poisson/control.md#calibrated-reference) already gives **zero** additional duration using clicks. Indeed $`O_\varepsilon(d)`$ simulated counts per singleton have bounded expected price each and the summed variance of cell means is $`O(1/d)`$ with arbitrarily small multiplier. For this comparison the change of the physical response changes which budget is separating.

## Stationary sensor, prediction and attribution

**External consequence.** [The stationary test (10)](stationary.md) uses independent temporal exposures of one Poisson jot under [Elgendy and Chan, (3)–(4)](https://arxiv.org/pdf/1704.03886v2#page=3). With unknown mean in $`[0,A]`$, error $`1/A`$ and fixed confidence, even the best single threshold needs $`\exp(A+o(A))`$ worst expected exposures. Permitting threshold adjustment gives polynomial cost by [the parent scalar comparison](../cr-steered-threshold/sensor.md). Exposure duration there is fixed. There are no other input sites to supply a background, no paid blind table and no hidden partition. The distinction turns on the interventions available before quantization. It gives no general rate equivalence between the experiments.

**Origin.** I worked on the click, full-count and steering arguments. Before testing this ticket I recorded the prediction that a reference drawn from the input could move the useful measurements into the window of one threshold. The competing concern was calibration error in subtracting an unknown reference. The reason the construction works is the repeated identity (2), valid for every true intensity assignment, combined with a uniform bound on only the candidate intervals. It uses neither an adjustable readout nor a free reference of known brightness.

[Elgendy and Chan, Propositions 3–5](https://arxiv.org/pdf/1704.03886v2#page=5) explain the favorable scalar comparison near a known brightness. [Dvir et al., (25)](https://arxiv.org/pdf/2601.07599#page=4) exhibit the exponential saturation of the fixed-bin binary model in a variance bound. Neither supplies the input-site combinations and their duration accounting. The [supervisor censoring report, (2)–(3)](../../reports/2026-12-26-085058-censoring.md) at `3adbd96552af9f60f833510b854afe77b10ba00f` gives a compatible necessary ceiling by the stopped arrival-time KL bound. Its construction uses the clipped integer. A single fixed bit cannot read that integer. The earlier [independent-mask estimate](../cr-photon-prior/clicks.md#charging-the-stopped-repetitions) at `6dfde4f664b55652568079dd60abc664bc1421e7` is useful at the early click endpoint. This argument instead selects entire intervals from the realized table. It makes no independence assumption on their inclusions.

**Priority open.** I searched local and public sources by Poisson thresholding, one-bit sensing, saturation, reference intensity, quanta image sensors, fixed-bin detection and pooled masks, including the earlier timing and click comparisons. Some local vector indexes were stale. The offline graph has S2AG computer science dated 2026-11-10, arXiv metadata through December 25 and partial Crossref links from July. Reference and citation lookups included 1704.03886, 2208.10350, 1106.0954, 2601.07599 and 2604.07796 with DOI counterparts. The last DOI is for a preprint. Several records had no outgoing links, and I have not matched every journal and preprint edition. The [external note](stationary.md#scope-of-the-comparison) distinguishes the finite-error test from the earlier signal-to-noise, variance and interval-query statements.

## Verification and next decision

[Independent review of cr-poisson](../cr-poisson-review/review.md) at `e51ca5131e128649253ea74845d721a81d120e00` verifies the two full-count endpoints. Its scope explicitly excludes intermediate disclosure. I checked for changes to the cited benchmark files. The fixed setting, the inherited intermediate bound as used here and the external test remain candidates. Ticket closure records evidence for the partition obligation and does not upgrade the earlier verdict.

* [Reference.lean](Reference.lean) uses ordered lists of sites. `build` and `account` verify existence and accounting for the arbitrary-depth residual recursion in (2). `assemble` and `decomposition` include the initial full pieces, prove the exact identity for every true assignment, and bound the number of full pieces, recursion depth and absolute coefficient allowance in (1). The cyclic rotation is represented by moving a cut prefix to the end. Empty blocks need no shot. All four `#print axioms` reports use only `propext`, `Classical.choice` and `Quot.sound`. Translation from the ordered lists to bipartitions, probability, inversion, the physical screen, lower bounds and joint performance are hand arguments.
* [checks.py](checks.py) verified the integer-scaled identity on 2,652 prefixes with 89,036 wrapped queries. Corrupt design values preserve the identity but can push true means far from threshold. Using fresh simulated Poisson pilot totals on capped and heterogeneous inputs with $`n=128^4`$ and zero sites represented implicitly, 450 digit prefixes gave 62,305 signed terms. Maximum observed distance from $h$ was about $`0.0842\sqrt h`$. These tests use prescribed legal weights for the suffix. They do not simulate the entire physical inverse. A separate 340-case check sums the binomial distribution of the clipped inverse. The scalar test checks two-pair gaps over four ranges. These diagnostics and the relevant checks from four pinned parent scripts passed. The replay below selects the physical, adaptive, schedule and pilot checks from cr-poisson.
* **Next decision.** For verification, challenge selection after observing the noisy table, cancellation of reused backgrounds, the summed bias in (4) and the inherited intermediate converse. Reopen the steering question under a different budget or response cap only after checking whether a paid table of this accuracy and sufficient usable background intensity still fit. This result is confined to the assigned regime and fixed tolerance.

Replay from the repository root using Python 3.12.13, NumPy 2.2.6, mpmath 1.3.0, Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -eo pipefail
base=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets
dir="$base/cr-fixed-sensor"
.research-cache/venv/bin/python -B -Werror "$dir/checks.py"
git diff --quiet 57265b31e5be1441cafcf31bd556e8f6b2b4fe0f -- "$base/cr-poisson/checks.py"
PYTHONPATH="$base/cr-poisson" .research-cache/venv/bin/python -B -Werror -c '
from checks import physical, adaptive, schedules, pilots
physical()
adaptive()
schedules()
pilots()'
for src in \
  "22bb1ca30db6e855e7a8ffa398ba4aa679cc9b0c:$base/cr-click/checks.py" \
  "a472c4abec2dcd8d97bfd817559db5a9212f7ee7:$base/cr-steered-threshold/checks.py" \
  "e51ca5131e128649253ea74845d721a81d120e00:$base/cr-poisson-review/check.py"
do
  git show "$src" | .research-cache/venv/bin/python -B -Werror -
done
src="$PWD/$dir/Reference.lean"
(
  cd lean
  LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$src"
)
node graph/github_math.cjs "$dir"/*.md
node --test graph/test_markdown_math.cjs
```
