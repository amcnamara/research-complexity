# Verification and open checks

[Claim and proof](simultaneous.md) · [Controls](controls.md) · [Prior work](prior.md)

This is a candidate proof. The probabilities refer to finite data in the construction of the oracle. No source or inspector gets random bits, and the inspector must always be correct. No running-time estimate is needed for **computing the oracle**. Writing each query to that oracle is charged in full.

## Reproduction

From the repository root, with the Lean toolchain selected by the project and the normal graph dependencies available, run

```sh
d=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-simultaneous
python3 -B "$d/checks.py"
node graph/github_math.cjs "$d"/*.md
(
  cd lean || exit 1
  for f in Mix Refresh Windows
  do
    "$HOME/.elan/bin/lean" -DwarningAsError=true "../$d/$f.lean" || exit 1
  done
)
```

Tested with Python 3.14.0 and Lean 4.19.0, using only `Std.Tactic`. Lean accepted all three files with warnings fatal. The `#print axioms` output for `Mix.first` and `Mix.second` lists `propext` and `Quot.sound`. For `Mix.recipient`, `Refresh.denseBound`, `Windows.permanent`, `Windows.obstruct` and `Windows.simultaneous` it also lists `Classical.choice`.

## What the formal results mean

### One recipient for all draws

[Mix.lean](Mix.lean) uses finite lists with repetitions to represent a rational distribution. Scale all donor weights by one common integer $C$ that clears denominators. With $g$ donors and $n$ sample rows, the mass $z$ of a row is the sum of the scaled weights on that row. Its mean is $M=gC$. The file derives the first and second moment bounds from individual means and pairwise product bounds. For example, in [the component calculation](component.md#mixing-at-one-state) the pair penalty may be zero for disjoint new sets and at most $`n C^2/\beta^2`$ otherwise, rounding the common scale up by an integer factor as needed.

Write $`M=q+d`$ with $`d=M\delta`$ integral, increasing the scale if needed. These are local variables of this lemma. Let $V$ bound the excess of the summed second moment above $`nM^2`$. On each row let $A$ count the lost donor weight and $`U_x`$ the weight lost to collisions with recipient $x$. Suppose failure for $x$ forces $`z\le A+U_x`$. If the collision loss summed over rows and averaged over recipients is at most $R$, the file proves that **one fixed** recipient has failure count $F$ satisfying
```math
d^2 q F \le q V + d^2\left(\sum A+R\right).
```
Dividing by $`n d^2 q`$ gives the lower-tail term and the loss term of the prefix argument. The formalization takes the pair, donor and collision bounds as hypotheses. It does not derive them from the graph law.

### Refreshing after adaptive questions

[Refresh.lean](Refresh.lean) permits arbitrary Boolean functions of the preceding replies and graph. It proves that a different answer with the old prefix held fixed implies different actual histories, even if earlier answers also change. If histories differ, one orientation loses a yes on the old prefix. A list of rows represents the joint law of the original and refreshed graph data. Swapping coordinates must permute its list of pairs with multiplicities.

For each original row with a dense negative answer and enough available vertices, assume a frozen no becomes yes on at least half the row. The resulting dense-row frequency is at most the size-exception frequency plus four times the probability of losing some frozen yes. This is the factor giving $`8T^2(1/N+2a)`$ in the [history lemma](refresh.md). The law of the refresh, certificate estimates and proof of the half-row hypothesis are supplied on paper.

### One decision sequence before all policies

[Windows.lean](Windows.lean) takes a Boolean experiment at each ordered block, finite use of setting bits and invisibility of any single current or later bit at every setting. It derives independence from the whole remaining tail and a permanent sequence of decisions. In a fixed column, `Slice` asks for the meaning of a timely no under correctness, the on-block origin and deadline of every qualifying branch, and availability throughout a high-ratio window on an on block. The proof needs only strict spikes and half-open windows. Its $`L(t)=\lfloor\log_2(t+1)\rfloor+1`$ equals $`\lceil\log_2(t+2)\rceil`$ on natural numbers.

Under these hypotheses it rules out qualifying branches and derives arbitrarily late violations of every polynomial bound on this description for any unbounded-ratio function. It uses no computability hypothesis on that function. Derivation of the finite-use and invisibility hypotheses, computable choice of the graph data, and realization of the slice by charged machines are hand proofs.

## Finite experiments

[checks.py](checks.py) uses exact integer and rational arithmetic.

* Five vertices, two components and two colors give 3,125 equally likely initial assignments. Conditional refresh produced 318,977 distinct ordered pairs with a common-denominator total weight of 1,518,750. Reversing every pair preserves its weight. For three adaptive signed questions the first loss and gain each have probability $3584/28125$. The negative-only losses have probability $8294/151875$. Evaluating all questions at the old prefixes disagrees with the actual new vector with probability $1978/10125$. Four deletion cases destroyed a successful modified-graph witness. These tests exercise the need to account for spoiled paths.
* The color-injection test enumerates 768 rows with one common vertex. Gate probabilities are $1/3$ and $1/18$, invariant under the common color. Restricted injections are uniform. The variance of the mean weight is $65/16$. Covariances vanish on pairs with disjoint additional sets. This tiny sample has a weak tail bound. It checks the identities and choice of recipient, without extrapolating asymptotic success from those rows.
* All 1,024 triangular Boolean tables with two successive pairs of tied caps gave a single fixed point, reproduced in all four tie orders. Two [adverse controls](controls.md#a-policy-that-never-produces-another-spike) fail if the invisibility condition is weakened.
* A fair-bit example with events of probabilities $`8^{-j}`$ whose support extends beyond position $j$ gave 96 certified bits and avoided all 24 events with full support inside this prefix. This checks the conditional tail procedure with actual future dependence.
* Integer exponent comparisons cover 17,688 parameter pairs, along with 6,144 checks of logarithm rounding and 15 samples around sparse window endpoints. They do not enumerate the large graphs.

## Review targets and remaining range

Independent review should first test the move from a dense family of accepting prefixes to the prescribed component law, especially the averaging over the common injection. Then check deletion with a frozen question, and the two different conditioning orders for local switches and long direct probes. A failure at any of these steps would reopen simultaneous choice even if the [individual proof](https://github.com/amcnamara/research-complexity/blob/147c20fe4973ff7b9a3ca8c94540833011c55b2b/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-cubic/boundary.md#unbounded-ratios-including-rare-spikes) remains valid.

One further question concerns quantitative strength. Can a single policy-independent oracle also recover the [individual cubic lower bound](https://github.com/amcnamara/research-complexity/blob/147c20fe4973ff7b9a3ca8c94540833011c55b2b/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-cubic/cubic.md#model-and-quantitative-statement) at scale $`2^{\Omega(L(n)^{3/2})}`$? Here $`d\le b`$, so the guaranteed exponent $dm$ at $`n=2^{3m}`$ is at most $`m\log_2 m`$. Simply allowing $d$ of order $`\sqrt m`$ would break the estimate $`200kd\le m/4`$ used to cover the cost of extending color injections. This quantitative question is separate from ruling out every polynomial.
