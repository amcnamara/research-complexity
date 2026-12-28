# Which algebraic lower bounds survive Boolean evaluation?

[Program](../../README.md) · [Proof register](../../OBLIGATIONS.md) · [Research sources](../../LITERATURE.md) · [Roster template](../../../../harness/programs/algebraic-complexity/sprints/boolean-transfer/sprint.json) · [Workflow](../../../../harness/README.md)

**First priority** is an estimate in an actual Boolean circuit model. SHIFT and FACE start from the unrestricted shifted Hamming matrix. CONTEXT and GRID test whether Boolean evaluation preserves the formal obstruction with shared products. DEPTH and DECISION test the two alternative explanations, a restricted proof model or a change of output language. Verify the recent threshold and Booleanization deposits before investing in their stated regimes.

## Opening assignments

| Seat | Question | First test and return |
|---|---|---|
| 1 · CONTEXT | How many distinct assignments must be retained at a reused product gate? | Starting from the opening upper estimate, test whether different paths can share the same restricted output. Compare distinct contexts and the union of all ancestor overlaps. Give a bound or a separation with full cost. |
| 2 · GRID | Which restrictions of the grid family preserve a formal lower bound after Boolean evaluation? | Pin a specific state sum and field. Test a one-hot restriction and the full cube separately. Relate any degree cap to the overlap hypothesis. A bound that duplicates a recent conditional result goes to SYNTH. |
| 3 · DECISION | When can the value on the Boolean cube represent an NP decision bit? | Identify a specific family with an explicit nondeterministic verifier. Test two simultaneous witnesses and track any use of cancellation, promises or unique witnesses. Return a reduction or the first domain mismatch. |
| 4 · SHIFT | Which rank obstruction remains valid at arbitrarily small positive shifts? | Specify a Boolean function and its two input sets. Compare the nonnegative rank at a fixed shift and in the limit. Return a uniform certificate or a low-rank sequence defeating the proposed step. |
| 5 · FACE | What survives projection from an exact polytope to an arbitrary separator? | Start from a high-complexity hull with a cheap decision predicate. Determine which faces every valid separator has to retain. Compare ordinary and monotone separation explicitly. |
| 6 · DEPTH | Does a depth-limited rank certificate survive one more product layer? | Use the depth-three or mixed-product bound at its actual shift. Test one extra unbounded-fan-in layer, or exhibit a small circuit with many contributions to the proposed rank. Price sharing separately from depth. |
| 7 · CHECK | Does the stated bound hold with arbitrary reuse and overlapping scopes? | Freeze exposure and an adverse test. After source pinning, return the independent verdict for the stated gate model. |
| 8 · SYNTH | Which published lower bound matches the requested field, domain and gate model? | Reconcile preprints with formal statements and follow-ups. Mark the precise degree, border, shift or symmetry restriction. Give GRID and SHIFT an explicit comparison or a reason to park the route. |

## Independent review

Opening parent **CONTEXT**. Send the following statement alone with the model to CHECK.

Take a finite rooted arithmetic DAG over $\mathbb F_2$ with binary sum and product, variables and field constants. Let $V_v$ be the syntactic variable set below node $v$, and $O_v$ the intersection of the two child sets at a product, empty otherwise. Start $`D_{\rm root}=\{\emptyset\}`$. Propagate every $S\in D_v$ to each child $u$ as $(S\cup O_v)\cap V_u$, keeping distinct sets only. The unique multilinear polynomial agreeing with the output on the Boolean cube has an arithmetic circuit with disjoint variable sets at every product and at most $`4\sum_v\sum_{S\in D_v}2^{|S\cup O_v|}`$ binary gates. Input nodes, constants, and reuse are free.

## Supervisor instructions

Issue the parent first. Link CHECK using `--verifies`. Withhold reasoning, sources, status, other role assignments and test suggestions until exposure and an adverse test are frozen. Then pin only `programs/algebraic-complexity/BASELINE.md` at the full launch revision on origin/main. The independent verdict covers this statement alone. Later claims require their own statement and review.

## 8 hours from a separate launch

Use a fresh run ID, one supervisor and eight distinct researchers. Verify owners and first checkpoints, use the existing 15-minute staffing checks and publish hourly evidence through the shared workflow. Prefix supervisor events with **[Algebraic and Tensor Complexity]**. Keep assignments across reviews unless a result or failed premise changes the decision. Compare published evidence only after freezes. No peer launch is required.

| Elapsed | Decision |
|---|---|
| First hour | Pin the target and the comparison versions. Check the priority exclusions in the literature record. |
| Hour 2 | Record the exact formal statement and a Boolean countertest. Reject a transfer that depends on undeclared degree or promise conditions. |
| Hour 4 | Require a costed map or an explicit obstruction to one. Select the best survivor for a distinct pinned review and move duplicate work to attribution. |
| Hour 6 | Close new tickets and claims. Preserve existing owners. |
| Hour 8 | Report evidence by obligation, including failures, unresolved premises, review scope, attribution and any outstanding handbacks. End recurring work. |

Record whether the result is about a formal polynomial, a proof, a monotone separator or a general decision circuit. A new Boolean implication must specify where the target language lies and how the price behaves under redesign.
