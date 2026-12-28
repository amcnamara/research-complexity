# Can one graph size distinguish E from NE?

[Program](../../README.md) · [Register](../../OBLIGATIONS.md) · [Evidence and controls](CONTROL.md) · [Literature](LITERATURE.md) · [Search record](SEARCH.md) · [Team](../../../../harness/programs/uniformity-logic/sprints/exact-balance/sprint.json) · [Workflow](../../../../harness/README.md)

**Decision for this sprint.** Determine whether the number of successful markings can be tested without reconstructing a computation. Start with one fixed sentence on graphs of maximum degree three. Give priority to an algorithm for existence at one size, or to a necessary condition that applies to every deterministic size algorithm. Another hard encoding alone earns no extension.

At positive size $n$, use a single simple undirected graph on $n$ vertices. Let $b$ count vertices for which the ordinary first-order sentence $`\theta(E,F)`$ holds with the singleton predicate $F$ naming that vertex. Only equality, adjacency and two reusable names are available. Write $`B_\theta(n)`$ for existence of such a graph with $2b=n$. Reject zero. Input is $1^n$ and contains no graph. When measuring exponential time, encode the size in binary with no leading zeros. The classes E and NE use time $`2^{O(m+1)}`$ on inputs of bit length $m$.

**What would count.** A polynomial unary algorithm for the proposed complete sentence implies E = NE once the reduction passes review. A proof that even one fixed sentence has no polynomial unary decision algorithm implies E ≠ NE, hence P ≠ NP by padding. A different sentence for each excluded exponent does not suffice. Equality of E and NE would leave P versus NP unresolved. An inclusive bound, input graph, proof system or witness generator changes the question. Track these distinctions separately.

## Opening assignments

| Seat | Question | First test and return |
|---|---|---|
| 1 · CLOCK | Does a single fixed sentence give the claimed completeness? | Publish a parent statement with the exact machine convention. Separate the historical premise from the universal test. Audit zeros, timing, invalid codes and output length. |
| 2 · LOCAL | Which finite statistics determine the number of successful markings? | Derive a fixed-radius rule conditional on a capped global type vector. Separate computation of the count from existence of a graph realizing those types. |
| 3 · REALIZE | Which locally consistent type counts can occur together? | Compare integral incidence constraints with genuine overlap on cycles. Give a constructive sufficiency theorem in a fragment or a certificate of failure for an infinite family. |
| 4 · BALANCE | Can a near-balanced witness be repaired at the identical size? | Test one pair of excess successes, then larger tolerances. Preserve the original graph restrictions and global types. Compare prior inclusive slack and sublinear minority results first. |
| 5 · COUNT | Can exact model counting recover the within-graph distribution? | Derive the coefficient needed from a generating function. Bound the cost of simultaneous roots, formula growth, arithmetic and interpolation. Exhibit lost correlations if it fails. |
| 6 · WIDTH | What is the least width required at accepted sizes? | Audit the tree automaton argument. Seek an explicit growth bound for all witnesses, then apply it to the easy square control. Stop if it only prices witness construction. |
| 7 · DECIDE | What constraint on arbitrary unary deciders survives a change of representation? | Write the implication with machine quantifiers first. Try arithmetic recognition of sparse yes sizes and direct simulation of an easy source before claiming a necessary cost. |
| 8 · SYNTH | Can a cheap joint computation evade every individual cost identified here? | Record one prediction from a different program before comparison. Build a same-resource control and identify a missing premise or a valid translation. |
| 9 · PRIOR | Which proposed advances follow from existing work? | Match exact theorems and versions against both directions of each claim. Search other names and forward citations. Record priority separately from correctness. |
| 10 · CHECK | Does the opening statement hold under its exact clock convention? | Freeze an independent adverse test and prior exposure first. After pinning, report a verdict per implication, dependencies and verification limits. |

## Opening statement for independent review

Give CHECK only this statement and the mandatory review instructions. Include the definition of $`B_\theta`$ and the E and NE conventions above.

> Assume an effective transformation of any fixed one-sided multitape nondeterministic blank machine into a positive integer $c$ and a sentence whose exact balanced sizes are precisely $`2c(t+1)^2`$ for its legal accepting transition counts $t$, including zero when legal. Then there is one fixed sentence whose binary balanced spectrum is NE-complete under deterministic polynomial-time many-one reductions of linear output length. Its unary spectrum is in P if and only if E = NE. This is also equivalent to one uniform deterministic inspector given the formula and unary size running in polynomial time for each fixed formula, with no supplied exponent.

Issue a local CLOCK parent first. Link CHECK via `--verifies`. Defer all sources, the rest of this brief, team information, search, controls and earlier verdicts until the freeze. Then pin the historical `--source` listed in [sprint.json](../../../../harness/programs/uniformity-logic/sprints/exact-balance/sprint.json) at `96da699cad6b69a26b11155aaf0a87ba2b5b401c`. It covers the proposed universal reduction. The [previous verdict](../bounded-invariance/runs/logic-dec27/tickets/logic-check-squares/review.md) excluded this particular completeness claim. Use fresh linked reviews for changed arguments, the controls and every proposed advance. Never count an owner or PRIOR as the independent reviewer of their own work.

## Decisions over 12 hours

Prepare a fresh run only after the preceding handback is reconciled and a new launch is authorized. Use one supervisor and ten distinct researchers. Preserve the existing 15-minute staffing and hourly reporting cadence. Prefix supervisor updates with **[Uniformity, Logic and Computational Self-Reference]** and include the run ID. Use only the designated destination. Reuse no old run IDs, leases or timers.

| Elapsed | Evidence required and allocation |
|---|---|
| Hour 1 | Reconcile the preceding closeout, freeze the parent review and record one falsifiable prediction per lane. Check prior tickets and primary sources before new work. |
| Hour 2 | Require a costed reduction, a concrete counterexample or a precise missing lemma. If completeness fails, keep the independently reviewed sentence-by-language reduction and isolate the failure. |
| Hour 4 | LOCAL and REALIZE must agree on a common realization problem. COUNT must exhibit an exact coefficient with bounded resources or identify the first unsupported operation. Move effort away from failed premises. |
| Hour 6 | Spend remaining new work on at most two arguments with a path to decision. Require a proof that the proposed obstruction survives arithmetic recognition of easy square spectra. Preserve independent checks. |
| Hour 10 | Close admissions. Keep existing owners through handback. |
| Hour 12 | Publish per-claim verdicts, actual costs, failed approaches, source comparisons, machine checks and residual gaps. End the window. |

**Renewal test.** Continue only for an independently supported new decision algorithm, a necessary condition applying to unrestricted deciders with a demonstrated consequence, or a realization theorem that removes a named obstacle on the complete instance. A restricted result can be valuable while failing this test. Preserve proof records and executable checks. Defer papers under the project rule.
