# How much can one attainable feedback trace hide?

**Candidate for the [merge obligation](../../../../../../OBLIGATIONS.md).** Work before the outside party's private decision. For each fixed compatible outside word the decision must agree on all local rows in the trace. With this interpretation, a cylinder prescribing at most $`h-3`$ outside bits makes each sparse local row unique, at **every** prefix weight. One bit of feedback can defeat recovery. For a trace that hides the zero row at outside zero, generating the replies can itself require linearly many gates.

Use $`N=2^n`$, exact paid De Morgan inner threshold $`s=n^2`$ and the same ordinary outer basis. Let $Y$ be the yes set, $`L=s\log_2 s`$, $`\Delta=s\log_2\log_2 s`$, and $`t=\lfloor n\log_2 n/8\rfloor`$. The block fixes $h$ prefix coordinates and contains $`B=2^{n-h}`$ positions, with $`h=\lfloor n/2\rfloor`$ or $`B=\Theta(n^4\log n)`$. Write $A$ for the number of local rows of weight at most $t$. A cylinder contains **all** outside words agreeing with its prescriptions.

## The attainable trace

[Proof and one-bit counterexample](feedback.md). Consider cylinders whose prescribed positions stay distinct and outside the projected block after erasing some three prefix coordinates. Among them, the least number of pins permitting $r$ sparse rows on one pre-answer trace is
```math
q=L-\log_2(A-r+1)+O(\Delta),\qquad 2\le r\le A.
```
The lower bound tests a single trace. The upper protocol supplies a qualifying cylinder in every nonempty outside cell. For two rows this is $`31L/32+O(\Delta)`$ at half depth and $`L+O(\Delta)`$ in the smaller block regime. The location test is automatic up to $`h-3`$ arbitrary pins and holds with high probability for $`O(L)`$ uniformly placed distinct pins, even with adversarial labels. For arbitrary locations beyond that guarantee the sharp threshold remains open.

The proof gives a stronger witness. For a sparse row $a$ there is an outside word in the prescribed cylinder accepting **only** $a$. Keep the prescribed data fixed while generating arbitrary labels on a spare slice by successive one-gate input substitutions. Minimum circuit size must hit $s$ exactly, with one more prefix bit still unused. Changing the row forces that bit to become essential. Fixing it on the unchanged half would save a gate on a function already of size $s$.

[Guarded permutations](guard.md) give an independent test. The simultaneous-copy argument can fail on $h$ unit prefixes that encode the target prefix itself. This is a failure of that construction. Actual collisions follow from a different test. Find an outside cylinder excluding the desired sparse rows, and let the outside send one bit for membership in that cylinder **or** equality to zero. All those rows can share a trace. The decision is positive at zero and negative throughout the excluding cylinder. At $`r=A`$ a completely unextendible partial assignment suffices.

## Physical cost

[Separate reply and message prices](prices.md). A cylinder in that cell **through zero** needs $`(1/32-o(1))N`$ pins for a collision involving the empty row. Thus $c$ physical replies including all control choices require at least $`(1/32-o(1))N-c`$ binary gates in their joint outside cones. For the explicit bit above every outside input is essential. It costs between $`N-B-1`$ and $`N-B+2q`$ binary gates. With raw local messages, the two-row and full-ball examples add $`N+o(N)`$ gates to any exact decider. With a projection index and one external oracle the entire decision uses $`O(N/s)`$ calls of arity $`O(s^2\log s)`$, depth $`O(n/\log s)`$ and $`O(Ns\log s)`$ pins. This calculation prices the outside test separately.

For a cover by physical local modules with an exact two-way schedule, each small row has **some** attainable reply string that forces its outgoing messages to isolate it. The replies may depend on earlier local messages. With the face estimate from [Zhang v1, Theorem 4.6](https://zenodo.org/records/25438060/files/paper_cc_journal_zenodo.pdf#page=12), [equations (11)–(13)](prices.md#price-per-physical-gate) give a bound on the probability of every fixed reply on a suitable face of isolating inputs. In particular, sublinear total outgoing width and mean reply count $`o(\log n)`$ at half depth or $`o(n^2/\log n)`$ for smaller blocks cost $`(3-o(1))N`$ ordinary gates under the stated physical hypotheses. The shared case uses the topology argument in the preprint's proof. Disjoint modules need only the printed theorem. Each physical gate is charged at most once. No unrestricted interface theorem follows.

[Comparison with one-way cuts, two trees and adaptive inspections](resources.md). A fixed sufficient vector across blocks can recover the sparse table. The [SYNTH inspection theorem](https://github.com/amcnamara/research-complexity/blob/9d63cdc7594f9af8198115edb47ba4642a24edcb/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth-adaptive/adaptive.md) alone supplies neither the price of selecting those bits nor a communication protocol across the cut. An accepted leaf is trivially a singleton. A mixed question need not preserve rectangles. In one explicit exact implementation, paths of at most $`\lceil\log_2|Y|\rceil+2`$ inspections coexist with a necessary union of at least $N$ different wires across paths. Its cheap implementation uses an oracle. The ordinary enumeration cost is explicit.

## Why the recorded answer changes the question

[Literal global condition](answer.md). If every trace also records the final answer, one accepting outside cell must be a singleton, forcing $`q=N-B`$. At that budget all protocols qualify. The condition gives no nonvacuous guarantee. [Individual monochromatic traces](profiles.md) have different thresholds. An accepting trace with $r$ sparse rows first becomes possible at $`N-B-L+\log_2 r+O(\Delta)`$ pins. A rejecting trace has the same leading threshold as the location-qualified pre-answer collision. The latter two counts apply to individual cells with no restriction on other traces.

## Evidence and remaining test

This extends the [earlier MERGE cut argument](https://github.com/amcnamara/research-complexity/blob/631e983a5990a58374c8b0e1a296ba6adedbbbf3/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge/cuts.md) and the [prefix orbit test](https://github.com/amcnamara/research-complexity/blob/a9cd91032731962ef6b95e59ead42905e0f9f3d1/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-035444-prefix.md). The [ORACLE comparison](https://github.com/amcnamara/research-complexity/blob/d977e7202cd80dcd9e6368906aab699fa7a29d84/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle-selector/ports.md) supplies the charge for shared gates with exterior ports. The new use of isolation and replay permits actual interaction. [Two affine exterior bits](https://github.com/amcnamara/research-complexity/blob/99bd581b7e04babdd915afc102d954994301ec46/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle-two/branches.md) give a separate guarantee at each attainable setting under their own hypothesis. Our single feedback bit is nonlinear. The [completed SYNTH comparison](https://github.com/amcnamara/research-complexity/blob/329f7b6c46732de6523a107f4344d905458e4bc1/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth-adaptive/redesign.md) supplies the related laminar mask and the long-path test.

The [CSLib Frontier hierarchy](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/Hierarchy.html) uses a walk by individual table changes with additive tolerance. Here input substitutions preserve a specified background with unit upward steps. [Storage comparisons](profiles.md#prior-comparison) cover sparse and partial synthesis. Searches included the program index, lexical and semantic paper metadata, and primary texts. The [local academic coverage](https://github.com/amcnamara/research-complexity/blob/11fba9bad1800d4c3825651c90aeaca160e35d01/graph/knowledge/README.md#coverage-and-attribution) includes the November 10, 2026 CS derivative, arXiv release 316 and July 2026 DOI citation data. Historical citations, recent deposits and edition matching remain incomplete. Priority and independent review remain open. The Zhang comparisons are conditional on the external preprint.

The main unresolved test is to force an isolating completion when **every** deletion of three coordinates conflicts with the specified data, or exhibit an actual nonisolating trace below the counting threshold. A second gap is whether low-cost arbitrary DAGs must expose the physical messages or feedback budget used in (13).

Replay from the root. The five Lean files isolate the finite deductions. The circuit translations and asymptotic arguments remain hand proofs. Each linked note records the axiom reports and finite coverage.

```sh
P=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-feedback
for test in profiles feedback controls prices
do
  python3 -B "$P/$test.py" || exit 1
done
for proof in Exact Saturate Guard Taps Replies
do
  (cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$P/$proof.lean") || exit 1
done
node graph/github_math.cjs "$P"/*.md
node --test graph/test_markdown_math.cjs
```
