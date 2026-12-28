# The complexity of a single negation

[Nonmonotone computation](../../README.md) · [Proof register](../../OBLIGATIONS.md) · [Previous closeout](../negation-budgets/runs/neg-dec25/reports/2026-12-26-122058-closeout.md) · [Manifest](../../../../harness/programs/nonmonotone-computation/sprints/single-negation/sprint.json) · [Workflow](../../../../harness/README.md)

**Can removing one NOT force superpolynomial size for a single monotone Boolean output, even when the whole circuit may be redesigned?** The [two parallel programs](../../../negation-bounds.md) ask how many NOTs are necessary or sufficient. Here we ask how much circuit size changes when the allowance drops by exactly one.

## The comparison that counts

For an increasing Boolean function $f$ on $n$ bits, let $S_q(f)$ be the minimum number of gates in any circuit with at most $q$ NOTs computing $f$ exactly on the full cube. There is one output. Count each binary AND, binary OR and unary NOT once, including input complements and the full circuit computing each complemented signal. Inputs, constants, wires and fan-out are free. Allow unrestricted depth, reuse and nonuniform redesign. Preserve the input coordinates and the output function. A positive circuit has zero NOTs.

**Adjacent budgets.** Seek a family $f_n$ and a schedule $q(n)\ge1$ with $S_q(f_n)\le n^a$ eventually for a fixed $a$, while for every fixed $b$ there are arbitrarily large $n$ with $`S_{q-1}(f_n)\gt n^b`$. Report separately if the stronger eventual lower bound holds. Prefer an explicit family. In the other direction, seek a single exponent $b(a)$ and starting length $n_0(a)$ for each fixed $a$ such that

```math
n\ge n_0(a),\qquad q\ge1,\qquad S_q(f)\le n^a
\quad\Longrightarrow\quad
S_{q-1}(f)\le n^{b(a)}.
```

**The last NOT.** Resolve the comparison specifically for $q=1$. A separation here settles the existential adjacent question. A positive simulation here leaves larger budgets open. At larger budgets the surviving NOTs may all change. An upper bound can retain a particular wiring. A lower bound must allow every wiring.

**Scope.** Keep promise, multiple-output, randomized, depth-restricted and fixed-wiring variants in separate rows. Show how to remove their extra assumptions before moving a result up. Work on circuit size and proof comparisons only. Exclude solver development and cryptographic applications. A restricted separation alone makes no class claim.

## Starting evidence and the gap

The [fixed-loss review](../negation-budgets/runs/neg-dec25/tickets/neg-check-price/review.md) under the sparse matching premise gives examples at infinitely many lengths with $`S_q(f)\le n^a`$ and $`S_{q-1}(f)\ge n^{2a-o(1)}`$ for fixed $`a\gt1`$ and $`q-1=o(\log n)`$. The exponent in the lower bound stays bounded. The [EVEN review](../negation-budgets/runs/neg-dec25/tickets/neg-check-uniform/review.md) under its graph premises gives a linear source with $2r$ NOTs and superpolynomial size at $r$, for $`r=\lfloor\log_2\log_2 n\rfloor`$. Both allow full redesign.

**Calibration for every proposed breakthrough.** If each step squares the current size, a source of size $n^a$ reaches $n^{a2^r}$ after $r$ steps. A large loss across the interval can coexist with polynomial loss at every individual step. To prove a separation, exhibit one step whose starting cost is still polynomial in the original input length and whose end cost exceeds every fixed power along a sequence of lengths. See the [iteration analysis](../negation-budgets/runs/neg-dec25/tickets/neg-synth-iteration/result.md).

**A test for circular arguments.** For a circuit with one NOT, write $`f(x)=H(x,\neg G(x))`$ with positive $H,G$. On the set where $H(x,0)$ and $H(x,1)$ differ, any replacement for the complement must equal $f(x)$. Let $P$ be the minimum size of a positive circuit on the raw inputs that agrees with $f$ just on that set. If $H$ has $h$ binary gates, then

```math
P\le S_0(f)\le P+h.
```

An optimal positive circuit for $f$ is admissible for $P$. Conversely, feed the same replacement to every use in $H$. Off the set, either value works. Thus postulating a cheap replacement can restate the original problem. Derive its cost from independently testable properties of the supplied circuit, or prove a bound on every replacement. Include the cost of computing any extra signals.

## Opening assignments

| Seat | Decision | First test and required return |
|---|---|---|
| 1 · SEPARATION | Can one deletion create a genuine size jump for a total increasing bit? | Start from the candidate [one-fall control](../negation-budgets/runs/neg-dec25/tickets/neg-residual-history/one.md). Locate exactly where the decrease is used. The candidate reports that making this example increasing by positive substitution collapses its separation. Test an extension beyond substitution, charge every new variable and gate, and give a lower bound allowing redesign or rule out a whole class of extensions. |
| 2 · ELIMINATION | Which property lets one positive replacement serve every use of a complement? | Bound $P$ above from the structure of $H$ and $G$. Test a gate feeding two branches which later rejoin. Price the whole shared circuit, then test the [grid counterexample](../negation-budgets/runs/neg-dec25/reports/2026-12-26-082058-hour-04.md) where the supplied proof tables are expensive and a positive rewrite is cheap. |
| 3 · COMPOSITION | Can the observed cost across many deletions concentrate in one affordable step? | Compare the entire sequence of minimum sizes on one fixed family. Identify where the optimum first exceeds a fixed power of the input length as the NOT allowance falls. Use the squaring control above. Return a uniform inequality, a witness, or a precise reason the endpoint estimates cannot decide it. |
| 4 · REDESIGN | When can a new circuit keep narrow proof tables after disjoint inputs are identified? | Start from [the input-pair candidate](../../../representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-one-product/pairs.md). Test a new stability condition for one pair and then disjoint pairs simultaneously. Allow a new guard and new wires. Give a bound in the original size or a failure surviving that freedom. |
| 5 · RANDOM | Does the cost of one deletion change under worst-input randomized success? | Fix one source family. Compare exact targets with input-independent random circuits that succeed with probability at least two thirds on every input. Cap NOTs on each draw. Compare mean and maximum size separately. Use the [advantage review](../negation-budgets/runs/neg-dec25/tickets/neg-check-advantage/review.md) to identify any additional class-wide hypothesis. Vary the law while preserving only success. |
| 6 · TRANSFER | What circuit cost can a signed proof obstruction actually lower-bound? | Start from the [tournament control](../negation-budgets/runs/neg-dec25/tickets/neg-check-approx/review.md). A cheap selector can coexist with expensive signed identities. Specify an additional property implied by a smaller NOT budget, or refute the implication. Price support, absolute mass, auxiliaries and repeated gate uses separately. Require a single increasing output before claiming a transfer. |
| 7 · CHECK | Does the proposed equivalence survive unrestricted changes of guard and producer? | Test only the statement below before disclosure. Then audit the historical source. Reserve subsequent reviews for claims that change the adjacent comparison or establish a transferable obstruction. |
| 8 · SYNTH | Which results change a published bound under exactly the same assumptions? | Audit prior art, versions and formal artifacts. Compare one versus several outputs, monotonicity, budget, padding, fan-out, uniformity and error. Request a prediction from a receiving role before sharing the proof. Record an actual use or the first mismatch. |

## Opening independent review

Open REDESIGN first. Link CHECK to that local ticket with `--verifies`. Give a fresh CHECK reviewer **only** the following statement and definitions. The reviewer freezes prior exposure and an independent falsification test before receiving the historical source or reading the other assignments.

> A binary AND/OR circuit with $B$ binary gates and at most one unary NOT computes one increasing bit exactly on all raw inputs. Write the NOT as $`\neg G`$, using a dummy zero guard if no NOT is needed. Inputs, constants, wires, fan-out and depth are unrestricted and free. Form the positive output circuit by replacing the NOT output everywhere by one. An unfolded proof chooses one tagged child of each OR and both ordered children of each AND, ending at input bits or one. Zero has no proof. Accept a complete proof when $G$ vanishes on the indicator vector of the raw labels in that proof.
>
> At each physical gate or leaf form a Boolean matrix of subproofs versus complete contexts with one hole there. All other occurrences may be filled independently. An entry is one if the filled proof is accepted. Deduplicate rows and columns as sets of one positions. A nonempty row or column is prime if it is not a union of strictly smaller ones of the same kind. Choose rows or columns once per gate for all consumers. The number of distinct primes of the chosen kind must be at most $w$, with $w\ge1$. Row gates require row children. At an AND using columns with both children using columns, count one miss for each prime parent column whose accepted pairs are not a union of products of prime child columns.
>
> Over all sources admitting such choices with at most one miss in total, are these two universal polynomial bounds equivalent? (A) The function has a positive circuit of size polynomial in $B+w+1$. (B) Choose any collection of disjoint raw input pairs and replace both members of each pair with one fresh bit per pair. The resulting function admits an exact circuit with at most one NOT and binary size polynomial in $B+w+1$. Each of its own matrices admits a cover of the ones by polynomially many all-one rectangles in that same parameter. Allow new guards, arbitrary reuse and separate covers per matrix. Each bound must use a fixed polynomial independent of the instance. Neither bound is assumed.

After freeze, pin `89c7b5c21b038e656f417e72c55e2bb2dc55deec` using `--source programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-one-product/pairs.md`. Check both directions and trace the [table definitions](../../../representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/transfer.md) and [counting convention](../../../representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/price.md) at that revision. Record dependencies separately. A verdict on equivalence settles neither universal assertion nor the unrestricted case.

## Coordination and clock

Leave seed and graph lower bounds to [hardness preservation](../../../negation-lower-bounds/sprints/hardness-preservation/SPRINT.md) and growing layer simulations to [conditional simulation](../../../monotone-simulation/sprints/conditional-simulation/SPRINT.md). For each proposed exchange, use a pinned published result. Record a prediction before seeing its proof, the source revision, the cost inequality in the needed direction, a control dropping one premise and the receiving verdict. Identify the first mismatch in family, input length, error or exponent if a transfer fails.

Check the [Cslib adjacent-budget transfer](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/NegationTransfer/Transfer.html), where the resulting function can be nonmonotone, and [Kardeş, sections 5–6](https://arxiv.org/pdf/2612.00464) on fixed savings and the separate class threshold. Keep attribution and mathematical review independent.

This brief is dormant. Only a separately authorized launch supplies the new run ID and UTC clock. Reuse the shared scheduler. Each launch needs one dedicated supervisor and eight distinct researchers. All nine sessions use GPT-6.3-Astra with Max reasoning. Keep the roster private. Only the supervisor sends `[Nonmonotone computation]` events to the launching conversation when notifications are requested. Use the [scoped workflow](../../../../harness/README.md) and [decision report](../../../../harness/REPORT.md). Issue new tickets under `sn-`. Verify initial checkpoints against the roster, then check staffing every 15 minutes. Publish each result and hourly reports through the shared helper. Keep published and pending results distinct.

| Elapsed | Supervisor decision |
|---|---|
| Start to hour 2 | Record exact budgets, source sizes and proposed tests. Check the nearest prior statement. Park any proposal already defeated by a known redesign unless it changes that premise. |
| Hour 4 | Require a new size inequality or a counterexample to a stated general implication. Protect productive investigations. Direct new work at the first missing hypothesis. |
| Before hour 6 | Have the designated owners claim decisive independent reviews in time. A reservation alone does not suffice. |
| Hour 6 | Stop issuance, claims and rotations. Preserve existing work and independent checks. |
| Hour 8 | Publish the strongest verified comparison, remaining assumptions, negative results, priority status and outstanding roles. End scheduled activity. Accept late returns on existing claims only. |

## Closeout decision

* **Expand** if independently checked evidence establishes superpolynomial cost for one deletion or a general polynomial deletion theorem. Record exactly which budgets are covered.
* **Continue selectively** for a structural characterization that survives redesign, or for a quantitative transfer that changes a receiving program's conclusion.
* **Park** isolated constants, special layouts and arguments that count formula occurrences in place of shared gates. Preserve negative controls. If only these remain, end the investigation.
