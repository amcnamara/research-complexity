# Recovering Unique Disjointness

[Program](../../README.md) · [Exact objective](../../CONTROL.md) · [Proof register](../../OBLIGATIONS.md) · [Mixed Faces closeout](../mixed-faces/runs/mixed-faces-dec30/reports/2026-12-30-233651-closeout.md) · [Defaults](../../../../harness/programs/geometric-complexity/sprints/recovering-unique-disjointness/sprint.json)

**Two-hour spike · six authors, one independent reviewer and one supervisor.** Proposed run `udisj-dec31`. Launch only on explicit authorization with fresh sessions. Keep `cancellation-dec30` paused and `mixed-faces-dec30` closed. No follow-ups or automatic renewal.

**Can an arbitrary cheap pair of formulations hide every logarithmic copy of unique disjointness?** Choose the copy after seeing the pair. Aim to force order $D^{3/2}$ combined inequalities. Count a lower-bound win only for a diverging improvement over $D\log D$ with unrestricted cancellation and redesign. A counterexample can retire a proposed method if it defeats the full range of choices that method allows.

## One target

Let $C_n$ be the convex hull of $p(x)$, the singles and distinct unordered products of $n$ binary bits. Put $D=n(n+1)/2$ and use base-two logarithms. Write $h_K(w)$ for the maximum of $w\cdot x$ on $K$. The target is

```math
\mathrm{vxc}(C_n)=
\min_{Q\ne\varnothing}\big[\mathrm{xc}(Q)+\mathrm{xc}(C_n+Q)\big]
=\omega(D\log D).
```

The designer chooses any real polytope $Q$ and both lifts before seeing an objective. Charge $a$ inequalities for $Q$ and $b$ for $R=C_n+Q$. Allow free equations, affine outputs, unbounded fibers and complete redesign. The same pair must work at every price. A bound on $b$ alone is stronger. By the [reviewed triangular construction](../cost-of-cancellation/runs/cancellation-dec30/tickets/check-triangular/review.md), $G$ physical binary maxima with arbitrary signed affine sharing give a pair costing at most $4(G+1)$. Report that implication separately. These polynomial lower bounds would leave P versus NP open.

[Hertrich and Loho, Theorem 4.1](https://arxiv.org/pdf/2411.03006#page=12) supply the virtual formulation comparison. [Black et al., Theorem 1.1](https://arxiv.org/pdf/2610.15909#page=2) exhibit a large ordinary-to-virtual gap. The [counting review](../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) supplies the benchmark. The [corner verdict](../mixed-faces/runs/mixed-faces-dec30/tickets/mf-check-corners/review.md) requires a numerical radius and gives no general transfer across additions. Do not spend this window improving its constants or logarithms.

## The certificate to extract

Choose $1\le k\le n$. Rows are nonempty subsets $A$ of $[k]$ and columns are **all** subsets $B$ of $[k]$. For the ordinary embedding take $c_B=p(1_B)$ padded with zeros, and prices $w_A$ equal to one on singles in $A$, minus two on internal pairs and zero elsewhere. The score is $2t-t^2$ for $`t=|A\cap B|`$. Its maximum on all of $C_n$ is one.

Allow other points $c_B\in C_n$, prices and positive normalizations $\lambda_A$ satisfying

```math
 h_{C_n}(w_A)-w_A\cdot c_B=\lambda_A(1-t)^2
 \quad\text{when }t\in\{0,1\}.
```

Every other entry must stay nonnegative. Verify support on the whole body, including assignments outside the embedding. An exposed face may be taken first on all three terms at the same price, followed by the same linear projection. These operations preserve addition and cost no inequalities. In that case use the resulting bodies throughout.

**Proposed test.** Take a lift $`E=\{y:Fy\le g,\ Hy=d\}`$ of $R$ with affine output $\pi$. Choose one $q\in Q$ and one preimage $y_B$ of each $c_B+q$, shared across all rows. Tighten the right sides simultaneously and reoptimize each objective on the resulting body.

```math
 g'_i=\max_B(Fy_B)_i,\qquad
 T=\pi\{y:Fy\le g',\ Hy=d\},\qquad
 \delta_A=\frac{h_T(w_A)-w_A\cdot q-h_{C_n}(w_A)}{\lambda_A}.
```

This retains every selected point and uses at most $b$ inequalities. A column with $t=1$ gives $\delta_A\ge0$. The challenge is to force $\delta_A\le1$ simultaneously. The tightened body is a witness for these rows only. It need not represent the original sum at other prices.

**Why the target is large.** The normalized slacks of $T$ on those columns have nonnegative rank at most $b$ by LP duality at the attained supports. On the required entries they equal $(1-t)^2+\delta_A$. Add the nonnegative row constant $1-\delta_A$ and supply the empty row as all twos in that same extra factor, extending the original row factors by zero. The resulting matrix has entries two on disjoint pairs and one on pairs meeting once. [Braun and Pokutta, Theorem 4.4, revision 5](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/) gives

```math
 b+1\ge 2^{k/16}.
```

Thus $k=\lceil24\log D\rceil$ would give $b+1\ge D^{3/2}$ for sufficiently large $n$. **The open step is existence.** Assume a designer achieves $a+b+1\lt D^{3/2}$. Use the structure of those two lifts to find one certificate, or prove directly that avoiding every certificate costs too much. A lift replacement must stay within the stated budget. Assuming a small lift of the desired slack table is circular.

**Allowed loss.** If rows split into $L$ groups, allow different translations, columns and tightenings per group. Keep every column index in each group. With residuals at most $\rho-1$ for $\rho\ge1$, extend each group's factors by zero on other rows and pad once to levels $\rho,\rho-1$. This gives $Lb+1\ge 2^{k/(8\rho)}$. For example, $L\le D$, $\rho=2$ and $k=\lceil40\log D\rceil$ still yield $b+1\ge D^{3/2}$. Charge every additional factor. Cell-dependent errors, omitted rows and inconsistent columns need their own theorem.

## Opening decisions

Register `ud-extract` first and link `ud-check` to it. Issue all seven tickets at startup and keep each assignment through its tests. These are alternative attacks on one implication.

| Seat | Dashboard question | Assignment and first falsification test |
|---|---|---|
| 1 · EXTRACT | Can every cheap pair be restricted to a logarithmic unique-disjointness table with at most unit residual? | `ud-extract` · Own the full implication. Choose coordinates and an outside fixing after seeing both lifts. Test all singleton rows on the moving cube below. Publish the transfer and the precise reach of the existence argument separately in one local parent. |
| 2 · DUAL | Does reoptimizing after simultaneous tightening control every row loss? | `ud-dual` · Optimize the common preimages and compare fresh dual solutions with subtracting coordinatewise minima from old slacks. Test coupled and product lifts of the same projected sum. Bound the minimized worst normalized residual or give a robust obstruction. |
| 3 · ENTROPY | Can a limited number of exceptional rows or translations be paid for without losing the rank gain? | `ud-entropy` · Price a cover by row groups or an actual information bound for variable shifts. Test concentration of all errors on singleton intersections. Account for conditioning and every duplicated factor. |
| 4 · GEOMETRY | Can alternative embeddings avoid the motions that defeat coordinate restrictions? | `ud-geometry` · Use pinned auxiliary bits, repetitions or complemented variables and prices invisible on the selected face. Verify true supports and test motion on both singles and pairs. Give a quantitative selection rule. |
| 5 · PAIR | Does failure on every embedding force a large combined inequality count? | `ud-pair` · Charge unavoidable losses to the lift of $Q$ using the same physical inequalities across embeddings. Defeat a product of segments before using optimizer counts. Track the exact tradeoff with $b$. |
| 6 · RED | Can cheap shared additions defeat every allowed extraction after redesign? | `ud-red` · Attack the best proposed rule with a scalable example. Allow new preimages, dual choices, row groups and lift replacement. Price both sides. A bad supplied lift or a cheap $Q$ with unknown positive cost only refutes the corresponding intermediate assertion. |
| 7 · CHECK | What combined cost follows from the proposed restriction, and is the restriction guaranteed? | `ud-check` · Independent review of `ud-extract`. Use only the statement below before freeze. |

**Supervisor.** Reconcile the quantifiers. Test whether the same embedding, translations, slack columns and inequality budget satisfy all claimed intermediate steps together. The supervisor's separate mathematical task is to optimize the tradeoff between block count, residual and available dimension on that common witness. Avoid adding costs across restrictions without a proof of distinct use.

### Controls every proposed transfer must survive

* For $`Q=\{0\}`$ recover the ordinary test. For a box use the high ends on singles and low ends on pairs.
* For the [moving cube](../../CONTROL.md#why-this-cannot-settle-the-problem), $Q=\sum_i[0,(n+1)e_i-\sum_j e_j]$ uses just $2n$ inequalities but gives distinct optimizers on all canonical nonempty rows. Reproduce the pinned-bit repair. Check that adding a separate product factor to both sides can be removed by tightening its own inequalities, even after arbitrary scaling.
* The [coupled-lift counterexample](../cost-of-cancellation/runs/cancellation-dec30/tickets/common-remainder/result.md) warns against fixing the presentation. The [repair review](../cost-of-cancellation/runs/cancellation-dec30/tickets/check-repair/review.md) distinguishes variable gaps from uniform shifts. Require a single nonnegative column choice across all relevant prices. Exponential switch counts alone carry no inequality charge.

## Independent review

Use `--verifies ud-extract` and the [independent workflow](../../../../harness/README.md#independent-review). Give CHECK the short dashboard question and only this mathematical statement. Withhold this brief, internal sources, hints, status and other assignments until the first test and exposure are frozen.

> Let $C_n$ be the convex hull of all binary singles and pair products, $D=n(n+1)/2$, and $R=C_n+Q$ for an arbitrary nonempty polytope $Q$, with real lifts of sizes $b$ for $R$ and $a$ for $Q$. Count inequalities only. For each of $L$ groups partitioning the nonempty subsets $A$ of $[k]$, suppose a polytope with a lift of size at most $b$ has one point per subset $B$ of $[k]$, common across the group. For each row its support slack on those points divided by a positive row scale equals $`(1-|A\cap B|)^2+\delta_A`$ whenever $`|A\cap B|\le1`$, with $0\le\delta_A\le\rho-1$ and $\rho\ge1$. Is $Lb+1\ge2^{k/(8\rho)}$ necessary? Separately assess the claim that every such pair $C_n+Q=R$ has $a+b+1\ge D^{3/2}$ for all sufficiently large $n$, without assuming the existence of the grouped representation.

After freeze supply one full published local parent revision once its strongest argument is ready. Pin the entire local parent. If no unrestricted argument is supplied, mark that part unresolved. Never infer the existence statement from the conditional verdict. Later additions and independent author claims outside the pin receive no review credit.

## Two-hour clock

| Elapsed | Decision |
|---|---|
| 0–15 min | Confirm all first checkpoints, freeze CHECK and settle the shared normalization. Start the adversarial controls immediately. |
| 15–60 min | Run the six distinct attacks. At minute 45 identify the strongest surviving implication and its most serious failure case. No incremental assignments. |
| 60–90 min | Admissions close at minute 60. Existing owners only. Combine compatible evidence and get the strongest local parent onto main in time for the frozen review. |
| 90–120 min | Challenge the pinned claim, reconcile actual handbacks and publish the decision. At minute 120 end scheduled work. Record missing coverage and any outstanding returns. No restart. |

Follow the [supervisor standards](../../../../harness/skills/supervisor/STANDARDS.md) for short exploratory probes. Use **[Geometry · Unique disjointness]** for supervisor updates. Report each verified handback once when notifications are enabled. Preserve exact adverse examples, source revisions, hand proofs and the scope of Lean or finite checks. At closeout state the unrestricted bound, the first failed quantifier and whether to advance or retire this route. Keep attribution and priority separate. Leave the parent runs untouched.
