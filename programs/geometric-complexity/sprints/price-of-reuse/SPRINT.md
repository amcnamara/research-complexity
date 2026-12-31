# When does sharing stop saving inequalities?

[Geometry and Topology of Computation](../../README.md) · [Decision model](../../CONTROL.md) · [Proof register](../../OBLIGATIONS.md) · [Previous decision](../simultaneous-failure/runs/failure-dec31/reports/2026-12-31-123034-hour-06.md) · [Sprint settings](../../../../harness/programs/geometric-complexity/sprints/price-of-reuse/sprint.json)

**Six hours from explicit launch.** Seven authors, one independent reviewer and one supervisor. Proposed run `reuse-dec31` in `geometric-complexity / price-of-reuse`. Last admissions at hour five. The brief creates no run and changes no previous run.

## The decision

A thousand inequalities on each side give a million possible pairs. Counting those pairs tells us little about the number of inequalities. **What prevents that sharing when both linear programs have to give the correct difference at every price?** Find a collection of interactions whose total weight is large and whose weight on any one physical inequality is provably small.

For a binary word $x$ let $`p(x)`$ record its bits and distinct unordered pair products. Set $`C_n=\mathrm{conv}\{p(x):x\in\{0,1\}^n\}`$ and $`D=n(n+1)/2`$. A real lift projects affinely onto its polytope. Count each inequality once. Equations are free. Allow unbounded fibers, arbitrary coefficients, all sharing and complete redesign. For any nonempty polytope $`Q\subseteq\mathbb R^D`$, the same lifts of $Q$ and $`R=C_n+Q`$ must work at all real objectives. Call their sizes $a$ and $b$. All logarithms below are base two.

```math
 V(n)=\min_Q\big(\mathrm{xc}(Q)+\mathrm{xc}(C_n+Q)\big).
 \qquad \text{Aim for } V(n)=\Omega(n^3/\log^2 n).
```

**Win condition.** Prove $`V(n)=\omega(D\log D)`$ for all sufficiently large sizes under the full model. Pursue cubic cost if the argument supports it. The [reviewed baseline](../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) remains $`\Omega(D\log D)`$. It suffices to treat every pair with $`a+b\le n^3`$. If changing the pair, bound the replacement cost by a universal multiple of the original or pay the precise loss in the final rate.

**Otherwise report open.** A scalable counterexample to a named implication can retire that argument. Record which constraints it satisfies and an objective exposing any failure. Report changes of constants, finite cases, extra contacts and restricted costs only as checks of a live proof. This is a structural lower-bound sprint. No class separation, priority determination or successor run follows from its decision.

## One experiment, three ways to count

Use the [register experiment](../simultaneous-failure/runs/failure-dec31/reports/2026-12-31-120034-registers.md) as an **unreviewed input** until CHECK returns. Its predecessor is the [ordered intersection test](../simultaneous-failure/runs/failure-dec31/reports/2026-12-31-114534-ordered-hits.md). Each stage records a subset count in binary so all data and payload bits remain free for later stages. On a common path the candidate gives $`I=\Theta(n^2/\log n)`$ distinct positive source inequalities. For each source, a collection of comparisons forces large payments to at least $`L=\Theta(n/\log n)`$ distinct negative inequalities, even after the payments are divided. The count permits the same $L$ recipients for every source. Here positive means a row of the lift of $R$, negative a row of the lift of $Q$. Each payment is an optimal multiplier times the corresponding slack.

For a minimization price $w$ write $`d_w(q)=w\cdot q-\min_{z\in Q}w\cdot z`$. Choose a common lifted point for each $q$ and optimal multipliers for each price. Every selected switch $e$ has a start price $`w_e`$, an end optimizer $`q_e`$ and a positive demand at most $`d_{w_e}(q_e)`$. Form the **whole** table, including untested crosses.

```math
 A_{ef}=d_{w_e}(q_f)=\sum_{\ell=1}^a\beta_{e\ell}z_\ell(q_f),
 \qquad \beta_{e\ell},z_\ell(q_f)\ge0,\quad A_{ee}>0.                    \qquad (1)
```

Here $`z_\ell`$ is physical slack. The rank-one products come from one common lift. Select the tests after seeing the lifts. One good legal selection per pair suffices. A different optimizer for each occurrence may be indexed as a separate column, which must then work at every row. Keep the original positive witnesses for each diagonal. If no switch is available, prove the bound directly on the positive lift or use the joined table below.

### A. Count shared payments numerically

The following elementary calculation gives a **sufficient test**. Its open step is selecting the prices and columns. Set

```math
 K_{ef}=\min\left\{1,\frac{A_{ef}A_{fe}}{A_{ee}A_{ff}}\right\},
 \qquad \pi_{e\ell}=\frac{\beta_{e\ell}z_\ell(q_e)}{A_{ee}}.
```

Each $`\pi_e`$ is a probability vector. Its inner product with $`\pi_f`$ is at most one. Multiplying the two crossed sums in (1) and keeping equal indices bounds it by the ratio as well. For every probability vector $x$ on comparisons,

```math
 \frac1a\le\left\|\sum_e x_e\pi_e\right\|_2^2
           \le\sum_{e,f}x_e K_{ef}x_f.                               \qquad (2)
```

Seek energy $`O(\log^2 n/n^3)`$. Even $`o(1/(D\log D))`$ wins. A concrete selection rule starts empty. Append a comparison whose sum of $K$ against those selected is less than one. After $k$ insertions the uniform energy is at most $`3/k`$. If stuck early, the selected rows have total interaction at least one with every remaining candidate. Give that exact obstruction to CYCLE and JOINT. Failure of this greedy choice alone says nothing about the optimal distribution.

### B. Test whole rank-one contributions

On the same table maximize $`\sum_e x_e`$ over nonnegative weights subject to

```math
 \sum_e x_e U_{ee}/A_{ee}\le 1
 \quad\text{for every }0\le U\le A\text{ of rank at most one}.          \qquad (3)
```

Inequalities between matrices are entrywise. Summing (3) over the actual terms in (1) gives $`a\ge\sum_e x_e`$. Test simultaneous restrictions from long cycles when all pair tests fail. For a three-by-three control set the diagonal to one, the forward cycle to $`0\lt\varepsilon\lt1`$ and the reverse cycle to $`1/\varepsilon`$. Here every $`K_{ef}=1`$, yet any such $U$ has diagonal product at most $`\varepsilon^3`$ by the forward cycle. Thus one diagonal is at most $`\varepsilon`$ and uniform weights $`1/(2+\varepsilon)`$ are feasible in (3). Test whether the gap can grow on actual switch tables. If even this relaxation is cheap, use compatibility with the positive lift on the same columns.

### C. Select a fraction of the forced partners

Fix one legal split across the whole experiment. Make a simple graph of source and recipient positions carrying the stated amounts. Use each edge once. Keep a constant fraction of $IL$ edges while limiting the selected degree at every recipient to $B$. Then

```math
 a=\Omega\left(\frac{n^3}{B\log^2 n}\right).
```

Aim for constant $B$. Any $`B=o(n/\log^3 n)`$ wins. The cap is a property of a selected subgraph to prove. Actual reuse is unrestricted. A complete bipartite graph with part sizes $I$ and $L$ rules out deriving this from the source degrees alone. Use one path and a single consistent set of choices for all charges.

For the network in CUT, let $X$ range over source subsets and $`d_X(\ell)`$ count how many sources in $X$ are adjacent to recipient $`\ell`$. Minimizing over the recipient side of a cut gives the exact maximum number of selectable edges

```math
 \min_X\left[L(I-\lvert X\rvert)+\sum_{\ell=1}^a\min\{B,d_X(\ell)\}\right].
```

This is an integer flow with unit edge capacities between the two sets. A failed selection supplies a specific $X$ to challenge through the actual loss table. A cut from one choice of witnesses need not persist after reselection.

## Opening assignments

Register `pr-register` first. Link `pr-check` to it. Give CHECK only the neutral question and the statement below. All other roles can start from published evidence. Work conditionally while the historical review is pending. The direct test on the joined table can proceed independently.

| Seat | Dashboard question | Decision and first test |
|---|---|---|
| 1 · REGISTER | Which switches at different stages can coexist with one choice of lifted points? | `pr-register` · Select a common path and compatible sibling witnesses. Seek a triangular array with small crossed losses across stages. Test whether changing the end leaf spoils earlier zeros. Send actual off-diagonal entries to ENERGY and CUT. |
| 2 · ENERGY | Can a distribution on comparisons force more distinct inequalities than face counting? | `pr-energy` · Own (2). Try a fresh probe against an arbitrary weighted list of preceding probes. Compare uniform, adaptive and optimized weights. Test a common addition that makes both crossed losses large. |
| 3 · CYCLE | Can long cycles limit the share of one inequality when every pair can share it? | `pr-cycle` · Own (3). Derive a separation test for feasible diagonals of dominated rank-one terms. Start with a positive three-cycle with large reverse entries. Apply it to the dense obstruction returned by ENERGY. |
| 4 · CUT | Can we retain many source and recipient pairs while limiting the load at each recipient? | `pr-cut` · Give each source capacity $L$, edges capacity one and recipients capacity $B$. A small cut leaves a set of sources concentrated on a small recipient set. Use the actual slack on excluded recipients to reroute or contradict that cut. Allow reselecting the split before fixing the graph. |
| 5 · DESIGN | Does concentrating the payments force independent rows after arbitrary changes of basis? | `pr-design` · Form the matrix of normalized payments $`\pi`$ from (2). Test a large submatrix of its transpose for the design hypotheses below after removing heavily reused rows. Prove that the deletion preserves enough columns, or pass its cost to JOINT. |
| 6 · JOINT | If the negative terms can be shared, must the positive formulation become expensive? | `pr-joint` · On the same translated columns, put $`S_{wj}=d_w(q_j)`$ beside $`T_{wxj}=S_{wj}+H_w(p(x))`$, with $`H_w`$ the target gap above minimum. Seek a numerical lower bound on the nonnegative rank of the joined table when (3) is cheap. Preserve all losing columns and optimizer changes. |
| 7 · RED | Can a cheap common addition defeat every proposed selection of witnesses? | `pr-red` · Challenge (2) and (3) after optimizing the probes. Try shared segments, ordinary padding and the earlier common addition. Distinguish one bad selection, failure for all permitted choices, and an actual cheap pair valid for every price. |
| 8 · CHECK | Which distinct inequalities and payment amounts are forced in the stated register experiment? | `pr-check` · Independent historical review. Give separate verdicts for distinct sources and simultaneous recipient payments. |

The supervisor owns the end-to-end substitution. The counts in A, B and C may use overlapping inequalities. Use the strongest valid bound or prove disjointness before adding. In particular JOINT has $`\mathrm{rank}_+([S\mid T])\le a+b`$ by concatenating the two factorizations with separate columns. See the [independent comparison](../simultaneous-failure/runs/failure-dec31/tickets/sf-check/review.md) for the converse with full facet and generating lists. The ordinary rank of $A$ alone is at most $D+1$ by (1) and the affine formula for its entries. A high-rank argument must identify a different matrix and bound its rank by the actual budget.

## Literature tests and controls

Use the following external papers as starting points. Record the exact hypotheses and the first failed transfer. Treat a new dependency as external until audited. No standalone literature survey.

- CYCLE compares (3) with [Fawzi and Parrilo, v1, Theorem 1](https://arxiv.org/pdf/1404.3240v1#page=4). The self-scaled atom bound is prior work. Establish the value on the switch table or exhibit a cheap cover of the tested diagonal.
- JOINT uses [Faenza, Fiorini, Grappe and Tiwary, v3, Theorem 2](https://arxiv.org/pdf/1105.4127v3#page=7) to test communication in expectation. Convert bits back to number of factors and include the cost of selecting a translation. A Boolean protocol bound needs its own reduction.
- DESIGN checks [Dvir, Saraf and Wigderson, v1, Definition 1.1 and Theorem 1.3](https://arxiv.org/pdf/1211.0330v1#page=2). Derive row sparsity, column support and pair overlap simultaneously from actual payments. Assuming sparse use of the recipients would assume the hard step.
- RED checks [Iván et al., v1, Theorem 1](https://arxiv.org/pdf/1406.0017v1#page=5). Their separation between weighted biclique covers and shared rectifier networks tests any inference from expensive local covers to general circuits. A circuit comparison earns credit here only through a cost-preserving transfer to arbitrary lifts.

At the outset compare all-ones and identity tables of order $k$. Formula (2) certifies one and $k$ respectively. For diagonal one and off-diagonal $1/k$, uniform weights certify at least $k/2$ despite full support. These are algebra checks. Real probe tables must satisfy (1). Confront the [crossed-zero ceiling](../simultaneous-failure/runs/failure-dec31/tickets/sf-dual/packing.md), the [changing partners](../simultaneous-failure/runs/failure-dec31/tickets/sf-partners/midpoints.md), [ordinary padding](../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) and the [earlier alteration of both bodies](../simultaneous-failure/runs/failure-dec31/reports/2026-12-31-113034-separated.md). For a point $Q$, the negative table vanishes and the entire cost belongs to the positive lift.

## Statement for CHECK

Send only the CHECK dashboard question and the next four quoted paragraphs before freeze. Use `--verifies pr-register`. No assignment table, derivation, links or other findings.

> Let $`C_n`$ be the hull of the bits and pair products of binary words. Fix a nonempty real polytope $Q$ and real lifts of $Q$ and $`Q+C_n`$ with $a,b$ inequalities, $`a+b\le n^c`$ for a fixed $c$. Allow free equations, affine outputs and unbounded fibers. Set $`d=2\lfloor n/6\rfloor`$, $`m=\lfloor n/3\rfloor`$, $`r=\lceil\log_2(d+1)\rceil`$, $`t=\lfloor n/(3r)\rfloor`$. Use $d$ data bits $x$, $m$ payload bits $y$, and $t$ unsigned registers of $r$ bits with values $`u_h`$. Set spare bits to zero on probes.

> At stage $h$ branch over all subsets $A$ of the data indices. Put $`S=1+\sum_{i\in A}x_i-u_h`$. Minimize successively $`S(S-1)/2+(1-S)y_j`$ for $`j=1,\ldots,m`$, then $`(S-1)^2`$, linearizing bit squares. Add a sufficiently large positive multiple of the previous price at each step to implement the successive minima on all three bodies. Use one price per node, arbitrary optimal nonnegative multipliers on both lifts and a terminal optimizer $q$ on $Q$ per leaf. Fix lifted points above $q$ and the tested sums $`q+p(x,y,u)`$ across prices. A payment is one multiplier times the corresponding slack.

> Probe a branch $A$ with a disjoint data subset $B$, earlier registers equal to the previous subset counts, current register one, later registers zero and payload $`e_j`$. Retain positive-side payments of at least $`1/(2b)`$. At a prefix and for a fixed paying row, order masks with retained occurrences by decreasing multiplier at the paying substep. A switch goes from an earlier mask to a later one whose retained end probe has $B$ meeting the earlier mask in exactly one data index. Its demand equals the retained end payment. Split that demand nonnegatively among negative rows, each share bounded by that row's payment at the starting price on the end optimizer. Disjointness means disjoint half-open intervals in the given row's order.

> With masks drawn independently using probability $`1/3`$ per index, do paths of probability $`1-2^{-\Omega(n)}`$ admit $tm$ distinct positive rows, one retained at each payload step on that path? For those same rows, can one choose a disjoint interval family per row on its prefix's siblings before splitting, so every subsequent split assigns total at least $`2^{\Omega(n)}`$ to each of $`\Omega(n/\log n)`$ distinct negative rows per source? Sibling comparisons may have different end leaves. Recipients may recur across sources. Assess the claims for arbitrary fixed choices as above.

After the [independent freeze](../../../../harness/README.md#independent-review), supply `b250a9b9da4b1ef6af5550e4ae1d74be4728f8e6` and the [registered historical file](../simultaneous-failure/runs/failure-dec31/reports/2026-12-31-120034-registers.md) via `--source`. Identify any dependence on the [ordered estimate](../simultaneous-failure/runs/failure-dec31/reports/2026-12-31-114534-ordered-hits.md) and what was rederived. The opening review covers the two stated consequences only. If either fails, suspend dependent uses and test the surviving comparisons. Give any subsequent decisive new theorem its own statement, freeze and immutable local parent after handback.

## Six-hour clock

| Elapsed | Decision |
|---|---|
| Launch to hour 3 | Protect the seven distinct tests through hour three unless completed, refuted or blocked. Freeze CHECK before disclosure. In the first two hourly reports identify which implication is under attack, the best adverse example and any actual change in the bound. |
| Hour 3 | Keep at most two routes with a named operation that could pay for sharing on every pair. A larger count of pairs, a smaller constant or an extra hypothesis alone earns no follow-up. If neither survives, record the precise obstruction and use remaining review time to verify it. |
| Hours 3–5 | Test every surviving argument on the same sequence, including representation changes and adversarial choices. Publish the strongest complete parent by hour 4½ if available. Admit and freeze any final review before hour five. |
| Hour 5 | Stop all new claims, tickets and reassignments. Preserve active owners and review pins. |
| Hour 6 | Close on time. Report proved rate, candidate rate, strongest failed implication, verification and attribution separately. Record a specific condition for reopening. No automatic continuation. |

Use the [run workflow](../../../../harness/README.md) and [supervisor standards](../../../../harness/skills/supervisor/STANDARDS.md). Keep the roster local. Report each verified main handback once, grouping nearby returns. Formalize a precise lemma where it supports the live decision. Check exact small controls and state which parts remain hand proofs.
