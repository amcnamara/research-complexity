# Can a short restriction destroy a fixed fraction of a signed circuit?

[Geometry and Topology of Computation](../../README.md) · [Decision model](../../CONTROL.md) · [Proof register](../../OBLIGATIONS.md) · [Team and clock](../../../../harness/programs/geometric-complexity/sprints/irreversible-restrictions/sprint.json)

**Proposed run `restrictions-dec31`.** Six hours from explicit launch. Seven authors, one independent reviewer and one supervisor. This is a separate experiment in `geometric-complexity`. It has no dependency on a result, owner or clock in [Price of reuse](../price-of-reuse/SPRINT.md). Leave every other run in its existing state.

## One decision

**Can a circuit of polynomial size survive every short restriction that preserves the complete smaller problem?** Find one restriction chosen after seeing the circuit. Produce the smaller circuit, prove it correct at every price, and subtract the full cost of rebuilding it. Charge the net loss along one descending sequence. A physical gate that survives in a hundred alternative branches earns no credit from those branches.

For $m$ binary labels let $`p_m(x)=\big((x_i)_{i=1}^m,(x_ix_j)_{1\le i\lt j\le m}\big)`$ denote the singles and distinct unordered products, $`D_m=m(m+1)/2`$, $`C_m=\mathrm{conv}\{p_m(x)\}`$ and

```math
 h_m(w)=\max_{x\in\{0,1\}^m} w\cdot p_m(x).
```

Let $`G(m)`$ be the least number of **physical binary maxima** in one finite acyclic circuit computing $`h_m`$ for all real $w$. Allow unrestricted real affine maps, signs, depth, fan-out, raw input bypasses and complete redesign. Count a maximum once however often it is read. A bounded absolute error on the entire real space gives the same minimum. Divide the output at $`tw`$ by $t$ and take $`t\to\infty`$. Each bias disappears, leaving an exact homogeneous circuit with at most the original count. Work on that circuit.

### What counts as success

1. **Primary target.** Rule out every polynomial bound on $`G(m)`$. Attack a fixed fractional loss after restricting at most $`c\log_2 m`$ labels. Uniformly at all sufficiently large sizes this would give $`G(n)\ge 2^{\Omega(n/\log n)}`$. The weaker degree-by-degree test below already suffices for the primary target.
2. **Quantitative target.** Prove $`G(n)=\Omega(n^3/\log_2^2(2n))`$ or stronger. Press for cubic if the same argument permits it.
3. **Minimum advance.** Prove $`G(n)=\omega(D_n\log D_n)`$ for all sufficiently large $n$ under the full model. A fully verified $`O(D_n\log D_n)`$ construction for the exact target would instead refute this conjecture. Give either outcome immediate review priority.

The [reviewed baseline](../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) is $`\Omega(D_n\log D_n)`$. **Report Open** if the rate has not moved. Improvements to constants, isolated hard lengths at polynomial rates, extra rank, finite checks, restricted circuit lower bounds and conditional reductions earn no success designation. A scalable counterexample may retire an argument. Record exactly which quantifier it defeats.

A superpolynomial lower bound for $G$ would imply [P differs from NP](../../CONTROL.md#the-exact-implication) subject to the external forward compilation in [Kolman, Koreček and Tiwary, Corollary 1.5, parts 1 and 4](https://arxiv.org/pdf/2612.21167v1#page=5). Check the integral family, the decision-to-value argument, the polynomial clock and the compiler independently before drawing a class conclusion. A cubic lower bound is still polynomial.

## The test at a hard length

Fix a positive increasing function $f$. If $`G\notin\Omega(f)`$, then $`G(m)/f(m)`$ attains arbitrarily small strict record lows over lengths $`1,\ldots,m`$, since $`G(j)\gt 0`$ for every $`j\ge1`$. Take such a length $m$ and a minimum circuit of size $`M=G(m)`$. **Every** reduction that removes $`1\le k\lt m`$ labels and returns an exact circuit of size $`M'`$ for $`h_{m-k}`$ satisfies

```math
 \frac{M'}M\ \ge\ \frac{G(m-k)}{G(m)}
    \ \gt\ \frac{f(m-k)}{f(m)}. \qquad (1)
```

Consequently one explicit reduction with net loss $`\Delta=M-M'`$ satisfying

```math
 \frac{\Delta}{M}\ \ge\ 1-\frac{f(m-k)}{f(m)} \qquad (2)
```

at every sufficiently large putative record proves $`G=\Omega(f)`$. The restriction may depend on the adversary’s circuit. Exhibit the smaller graph or prove its construction exists. Simply positing a cheaper optimum at $`m-k`$ assumes the gap.

| Desired result | Sufficient loss on one legal child |
|---|---|
| Superpolynomial | For **each** fixed integer $`A\ge 4`$, rule out large records for $`f(m)=m^A`$ by removing at least $`AkM/m`$ net gates with $`k\le c\log_2 m`$. The argument must work for unbounded $A$. |
| Exponential in $`n/\log n`$ | Remove at least $`\delta M`$ for fixed $`\delta\gt 0`$ with $`k\le c\log_2 m`$ at every large minimum, with no polynomial promise. Iterate down to $`n/2`$ for $`\Omega(n/\log n)`$ steps. |
| Cubic | Remove at least $`3kM/m`$ at putative records for $`f(m)=m^3`$. |
| Near cubic or first diverging gain | Use (2) with $`f(m)=m^3/\log_2^2(2m)`$ or, for example, $`f(m)=m^2\log_2(2m)\log_2\log_2(4m)`$. |

For the degree test, a polynomial upper bound of degree $d$ would yield record lows tending to zero for any $`A\gt d`$. The inequality $`1-(1-k/m)^A\le Ak/m`$ explains the test. **A proof uniform in the requested exponent can settle the size question without a fixed fractional loss.** Work on that escape from polynomial size first. A proof for one larger numerical constant alone is insufficient.

If a reduction uses several successive restrictions, count the total labels removed and compare the final cost directly in (2). A new graph need only solve the child problem. Never subtract losses on incomparable children. If the proof requires minimality again, replace the child by its minimum for the induction and discard all claims about its old internal labels.

## How to count permanent losses

### Expose a smaller problem and eliminate strict comparisons

Write $`h_F`$ for the support function of a face $F$. Choose a price $q$ exposing $F$ in $`C_m`$ and give a linear map $P$ with $`P(F)=C_{m-k}`$. For every child price $u$,

```math
 \lim_{t\downarrow0}\frac{h_m(q+tP^\top u)-h_m(q)}t
   = h_F(P^\top u) = h_{m-k}(u). \qquad (3)
```

At a strict maximum keep the derivative of its winning slot. At a tie take the maximum of the two derivatives. Apply this rule once per physical gate and share the result across all consumers. Thus each strict maximum at **one** $q$ can be removed simultaneously. A tie stays charged until a valid further simplification. A different graph for each $u$ fails (3).

Start with three families. Drop constants from the displayed scores and replace squared bits by the bits themselves.

* Fix a label to zero or one. Also try identifying two labels or making them complementary, by maximizing $`-(x_i-x_j)^2`$ or $`-(x_i+x_j-1)^2`$. Project to retained labels and **all** their pair products.
* Spend one bit $z$ on $`z=x_i x_j`$ using the negative penalty $`-(x_ix_j-2x_iz-2x_jz+3z)`$. Before projection the face also records higher products. Test whether the extra readings force strict comparisons when the child keeps only its ordinary coordinates.
* For large $m$, use $`k=\lceil2\log_2(m+1)\rceil`$ bits to encode a nonnegative binary integer $U$. Maximize $`-(U-\sum_i a_i x_i)^2`$ over retained bits $x$ and register bits, with independent integer $`0\le a_i\le m`$. Every retained word has a completion since $`(m-k)m\lt 2^k`$. Choose weights **after** inspecting the comparison forms. The original circuit must still handle every price.

Here is a concrete test for a cheap survivor. Normalize a homogeneous circuit to gaps $`g=Bw+A[g]_+`$ with $A$ strictly lower triangular and $`[z]_+=\max(0,z)`$ applied coordinatewise. Let $E$ be the linear span of the normal cone of $F$. Take $q$ generic in the relative interior of that cone, avoiding the zero sets of every formal resolved gap that is nonzero as a linear form on $E$. There are finitely many. For a binary resolution $s$ respecting strict signs, let

```math
 L_s=(I-A\mathrm{diag}(s))^{-1}B,\qquad
 I_q=\{i:g_i(q)\ne0\}.
```

Since $`g(q)=L_s q`$, the nonzero rows of $`L_s|_E`$ have **exactly** the indices $`I_q`$ for every such resolution. At a record all these restrictions would have to satisfy

```math
 |I_q| \lt M\left(1-\frac{f(m-k)}{f(m)}\right). \qquad (4)
```

The open step is to contradict (4) on one admissible cone of the **same** graph, or exploit its simultaneous sparsity to simplify many ties. With a fixed set of $k$ zero bits, dimension alone supplies only $`D_m-D_{m-k}`$ rows. Indeed $B$ is injective since on its kernel the output is linear but $`C_m`$ is full dimensional. A rank count alone misses the needed gain. An arbitrary dense formal resolution whose signs cannot occur at the chosen price earns nothing.

### Simplify the shared derivative

When few gaps are strict, feed the surviving graph the actual map $`P^\top`$. Substitute strict choices, combine signed paths, and try simultaneous removal of zero, proportional or redundant gaps. A collection of individually legal fixes needs a proof of joint legality. Compare the complete resulting scalar with (3), including directions with ties. A different exact graph is allowed. Subtract every replacement maximum. Give an identity or an explicit construction for the child and state where arbitrary real coefficients, skips and fan-out are used.

Test a proposed argument against the [strict-source control](../cost-of-cancellation/runs/cancellation-dec30/tickets/shared-sources/bypass.md) and [pruning example](../cost-of-cancellation/runs/cancellation-dec30/tickets/shared-sources/pruned.md). Treat these as author evidence pending the scoped check below. A cheap wrapper can change which gates appear influential. Defeating a claim about all supplied graphs leaves minimal circuits to test. The [reviewed cut bound](../cost-of-cancellation/runs/cancellation-dec30/tickets/check-cut-sum/review.md) permits wide circuits. The [reviewed tie bound](../cost-of-cancellation/runs/cancellation-dec30/tickets/check-winner-count/review.md) prices surviving work. Neither alone guarantees a deletion.

### Transfer to the unrestricted pair

For arbitrary real lifts of $Q$ and $`R=C_m+Q`$, expose both at the same $q$. Then $`P(F_R)=C_{m-k}+P(F_Q)`$. Impose the face equations on the original lifts. A row tight throughout the resulting lifted face becomes a free equation. Count each eliminated inequality once. Include the cost of replacements and allow arbitrary unbounded fibers. Test (1)–(2) separately for $`V(m)=\min_Q(\mathrm{xc}(Q)+\mathrm{xc}(C_m+Q))`$ with $Q$ any nonempty polytope. This is the same deletion question for the two-lift target.

The [reviewed triangular representation](../cost-of-cancellation/runs/cancellation-dec30/tickets/check-triangular/review.md) gives $`V(m)\le4(G(m)+1)`$. A lower bound for $V$ transfers to $G$. Keep the converse open. Give the two verdicts separately and keep the parallel team's allocation experiments outside this brief.

## Opening assignments

Register `ir-redesign` first, then link `ir-check` to it with `--verifies ir-redesign`. The other six authors can proceed independently. Give each author the question, model, required rate and a distinct first decision. Keep the historical check isolated.

| Seat | Dashboard question | First decision |
|---|---|---|
| 1 · ELIMINATE | Can one exposed smaller copy force enough strict gates to contradict the record bound? | `ir-eliminate` · Own (4). Test whether varying normals inside a single cone forces a large union that is actually realized at one price. Confront disjoint regions of linearity. |
| 2 · RESTRICT | Which short encodings expose the full smaller hull while forcing many comparisons to become strict? | `ir-restrict` · Compare the product and weighted register with ordinary bit fixing. Exhibit a family of normal spaces that no common triangular system for the full target can keep sparse. |
| 3 · SIMPLIFY | When strict gates are scarce, can a large set of tied gates be removed together? | `ir-simplify` · Own the sparse case of (4). Use cancellation after projection and give one simultaneous substitution valid on the entire child price space. Price any new comparisons. |
| 4 · RECURSE | Can a sequence of small restrictions defeat every proposed polynomial degree? | `ir-recurse` · Optimize a short descending path when the first step loses little. Seek a structural condition on the residual graph that forces the next loss. Bound the total after all repairs. Re-deriving (1) earns no credit. |
| 5 · LIFT | Can a common face permanently remove enough inequalities from two arbitrary lifts? | `ir-lift` · Prove or defeat the analogue of (4) for rows forced tight throughout both restricted formulations. Test arbitrary projections, alternative preimages and replacement of both lifts. |
| 6 · ADVERSARY | Can a circuit retain almost all its cost after every allowed short restriction? | `ir-adversary` · Test the stability construction below against nonlinear completions. Supply a scalable family defeating the strongest claimed universal implication, or identify the precise identity of the correlation gradients that prevents it. |
| 7 · REDESIGN | Does a change of representation defeat the proposed deletion count even after simultaneous pruning? | `ir-redesign` · Reproduce the historical control. Then try to make the count small on every permitted exposing cone, charging the wrapper against the starting size. State exactly which counterexample would survive minimization. |
| 8 · CHECK | Which of the two stated properties can hold simultaneously in a single equivalent circuit? | `ir-check` · Independent historical review. Give separate verdicts for the path and individual-fix claims. Then prioritize the strongest complete new deletion theorem. |

**Prior comparison.** [Golovnev, Hirsch, Knop and Kulikov, Theorem 2](https://eccc.weizmann.ac.il/report/2016/119/download#page=8) use stable Boolean functions against gate elimination with bounded substitutions. Test which stability mechanism survives here when the restricted objects are labels of an optimizing word, the actual inputs are arbitrary real prices, and a logarithmic number of labels can encode a function of all the others. Name the failed hypothesis before importing either a lower bound or a barrier. Check attribution of any surviving mechanism. No standalone survey.

**Supervisor.** Compare the net fraction removed with the right side of (2). Keep graph, prices, completions and rate under the same quantifiers. Challenge each proposal with the most damaging legal change of representation. Identify the first unproved step. Keep an exact construction eligible even if it overturns the lower-bound conjecture.

## Statement for CHECK

Before [freeze](../../../../harness/README.md#independent-review) give CHECK only its dashboard question and these quoted paragraphs. Withhold other assignments, sources, expected results and tests.

> Let $`n\ge1`$. A finite acyclic graph on real prices indexed by $n$ singles and all unordered pairs has arbitrary homogeneous linear operations, shared wires, $G$ physical binary maxima and one scalar output. A center has at least one single coordinate zero. A single slot fix replaces one maximum by one specified input at all consumers. Fix any finite collection of finite lists of centers.

> Does each such graph admit one globally equivalent homogeneous graph with at most $`5G+2n-1`$ binary maxima and a distinct designated counterpart for each old maximum, satisfying both properties below? Corresponding slots are ordered. The graph may depend on the finite collection.

> (i) At every center, on every incident full-dimensional open cell with fixed comparison signs, tracing the new output backwards along chosen maximum slots and nonzero linear inputs reaches no maximum strict at the center. This is required for every consistent choice at persistent ties on the cell.

> (ii) For every listed set of centers and every individual old slot fix that prevents agreement with the original scalar on any open neighborhood of that set, the same slot fix at the designated counterpart also prevents such neighborhood agreement. Test the two properties and the simultaneous quantifiers separately.

After freeze provide only revision `a0d3f5667e1b1a1412a0c2d9ce2bded343afdce0` and the registered [historical file](../cost-of-cancellation/runs/cancellation-dec30/tickets/shared-sources/bypass.md) via `--source`. This review covers just those assertions. For a new decisive claim use a new linked review after handback, with fresh statement, test, exposure record and immutable pin. Require separate verdicts on legality of the child, simultaneous savings, rate and any application to arbitrary lifts.

## Six-hour clock

| Elapsed | Decision |
|---|---|
| Launch to hour 2 | Protect distinct tests. Each author identifies a specific attempted inequality, its strongest legal failure case and the operation that could make the loss grow. Test constants only while debugging a live implication. |
| Hour 2 | Require an explicit candidate deletion rule or child construction with a route past counting. Stop routine variants. Use the next hour to challenge the strongest rule under full redesign and complete protected tests. |
| Hour 3 | Retain at most two routes. Each needs a costed child, a target rate and a named missing implication that could change the asymptotics. If neither survives, admit no speculative replacements. Verify the obstruction and prepare handback. |
| Hours 3–5 | Try to break the surviving proofs on their own hypotheses. Publish the strongest complete parent by hour 4½ where possible. Freeze and pin the decisive independent review before admissions close. |
| Hour 5 | End new tickets, claims and reassignments. Existing owners finish their arguments. Preserve review scope and source pins. |
| Hour 6 | Report the best verified rate, unresolved candidate, strongest failed implication and precise reopening test. Separate correctness, formal coverage and attribution. No automatic extension, restart or changes to other runs. |

Use the [run workflow](../../../../harness/README.md) and [supervisor standards](../../../../harness/skills/supervisor/STANDARDS.md). Apply Lean and small exact tests to vulnerable steps in live arguments. Report each verified handback once, grouping nearby completions. Keep rosters private. This draft creates no run.
