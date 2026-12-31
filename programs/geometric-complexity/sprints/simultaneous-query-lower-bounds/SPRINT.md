# Simultaneous Query Lower Bounds

[Geometry and Topology of Computation](../../README.md) · [Proof register](../../OBLIGATIONS.md) · [Proposed transfer](TRANSFER.md) · [Team and clock](../../../../harness/programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/sprint.json)

**Proposed run `query-lower-dec31`.** Six hours from explicit launch. Seven fresh authors, one independent reviewer and one supervisor. Use a separate roster, clock and review queue. Keep the earlier query investigation and all other runs in their existing states.

## Close the gap in the cost of simultaneous readings

Choose at most $`L=u^3`$ arbitrary real matrices $`D_i`$ of shape $`u\times u`$, for integer $`u\ge2`$. Store the scalar products $`\langle D_i,W\rangle`$ for arbitrary real $W$ of that shape. After seeing $`a\in\{0,\ldots,u^4-1\}^u`$, select a **single set** of indices and recover all of $`W^\top a`$ linearly for every $W$. Selection and coefficients may depend on the design and request alone. Count distinct indices in the set. Allow dense matrices, unrestricted real constants, cancellation, reuse and free computation of addresses. No other access to $W$.

```math
 T(u)=\min_{(D_i)}\max_a\min\{
 |S|:\{az^\top:z\in\mathbb R^u\}\subseteq\mathrm{span}\{D_i:i\in S\}\}.
```

**Aim for $`T(u)=\Omega(u^2/\log u)`$ at all sufficiently large sizes.** A decisive lower milestone is $`\Omega(u^{3/2})`$. A construction with $`o(u^2/\log u)`$ on an unbounded sequence refutes the matching target. It must serve the full alphabet with one dictionary per size. Changes of the linear coefficient, physical bounds that assume local reading, and success on random inputs do not meet these targets.

The [hour-four audit](../simultaneous-linear-queries/runs/queries-dec31/reports/2026-12-31-205917-hour-04.md) records an unrestricted upper bound at the matching scale and a linear lower bound. The [independently checked geometric implications](../simultaneous-linear-queries/runs/queries-dec31/tickets/slq-check/review.md) give, for $`u=\lfloor n/5\rfloor\ge128`$ and $`b=\lfloor n/(2\lceil5\log_2 u\rceil)\rfloor`$,

```math
 G(n)\ge bT(u),\qquad V(n)\ge bT(u).
```

Here $G$ charges shared physical binary maxima with signed affine operations and bounded absolute error over all real prices. $V$ charges the total inequalities in two cancelling lifts. The matching and milestone bounds would give respectively $`\Omega(n^3/\log^2 n)`$ and $`\Omega(n^{5/2}/\log n)`$ in **both** models. A query construction gives no corresponding circuit upper bound. Neither target alone settles P versus NP.

## A fresh attack on the common list

On the uniform sign cube in $m$ variables take arbitrary functions $`v_i:\{-1,1\}^m\to\mathbb R^j`$. Let $A$ have their flattened value tables as columns and $R$ have the same columns with singleton Fourier coefficients removed. Set $`s=\sum_i\Pr[v_i(x)\ne0]`$. Attack the following claim, first for full recovery in the balanced case, then for general dimensions if useful.

```math
 \Delta=\mathrm{rank}(A)-\mathrm{rank}(R)\le O(s\log_2(2L)).
```

The [proposed reduction](TRANSFER.md) needs just $`m=j=u`$, $`L\le u^3`$ and $`\Delta=u^2`$ for the lower direction. Even a proof of $`s=\Omega(u^{3/2})`$ here would suffice for the milestone. Counting individual nonzero coefficients ignores cancellations elsewhere in the table. Keep all output coordinates together. A vector function costs one whenever any of its entries is used.

## Opening assignments

Register `ql-transfer` first and link `ql-check` with `--verifies ql-transfer`. Give each author a distinct attack. Require every proposed lemma to survive the explicit block example and arbitrary changes of basis on its measurement space.

| Seat | Dashboard question | First decision |
|---|---|---|
| 1 · FOURIER | How many independent linear functions can survive cancellation of every other Fourier level? | `ql-fourier` · Bound the dimension of the common kernel of all other levels after removing dependent columns. Test arbitrarily small coefficients and exact dependencies. |
| 2 · RESTRICT | Can restriction to random subcubes force new independent payments? | `ql-restrict` · Couple opposite restrictions so that mixed higher degrees cannot become free singleton degrees. Charge the union of active columns before projecting outputs. |
| 3 · VECTOR | Can a single sparse vector column supply independent savings across many outputs? | `ql-vector` · Try an induction on the output space using quotients chosen after the list. Exhibit the obstruction when one active column projects nontrivially into every quotient. |
| 4 · CODE | Do the relations among overlapping request sets force a large common list? | `ql-code` · Interpret each request as an exact linear recovery set in one real code. Attack many simultaneous dependencies across sets. Test the claim against the [sampling ceiling](../simultaneous-linear-queries/runs/queries-dec31/reports/2026-12-31-sample.md). |
| 5 · BUILD | Can sparse functions and dense real mixing beat the known scale? | `ql-build` · Construct a large intersection at small mean cost. If successful, verify every step of the [rectangular amplification](../simultaneous-linear-queries/runs/queries-dec31/tickets/slq-union/average.md) or supply the full-grid construction directly. |
| 6 · ESCAPE | Which apparent dimension gains survive arbitrary redesign? | `ql-escape` · Seek counterexamples using coupled vector columns, unbounded coefficients and cancellations across every level. Test the most promising proposed charge on the [checked dictionary](../simultaneous-linear-queries/runs/queries-dec31/tickets/slq-check-address/review.md). |
| 7 · TRANSFER | Does sparse recovery pay for every surviving linear direction? | `ql-transfer` · Own [the proposed reduction](TRANSFER.md). Separately test whether a weaker inequality on general rectangular spaces already implies the milestone on the full grid. |
| 8 · CHECK | Are the two representations, grid implication and scale example correct? | `ql-check` · Return scoped verdicts on the opening statement. Reserve the next eligible review for an unrestricted result. |

## Statement for CHECK

Before the independent [freeze](../../../../harness/README.md#independent-review) send only the dashboard question and the following statement.

> Take $`L\ge1`$ arbitrary vector functions from uniform signs in $m$ variables to $`\mathbb R^j`$. Flatten them into the columns of $A$. Form $R$ by deleting the singleton Fourier component from each function and keeping all others. Let $`\Delta=\mathrm{rank}(A)-\mathrm{rank}(R)`$ and $s$ be the expected number of nonzero vectors at a sign word.
>
> Is $`\Delta`$ exactly the dimension of the linear functions $`x\mapsto W^\top x`$ in the span? Does this yield $L$ fixed scalar linear measurements on a matrix space of dimension $`\Delta`$, exactly recovering all outputs at every sign request at mean common list cost at most $s$? Does every such scheme on a space of dimension $d$ and mean cost $t$ yield functions with $`\Delta\ge d`$ and $`s\le t`$? Lists and linear decoders may depend only on the request and scheme.
>
> On all real square matrices of order $`u\ge2`$, let $`T(u)`$ be optimum worst common list cost with at most $`u^3`$ measurements and requests in $`\{0,\ldots,u^4-1\}^u`$. Do there exist functions at $`m=j=u`$ and $`L\le u^3`$ with $`\Delta=u^2`$ and $`s\le2T(u)`$? Separately, do such dimensions admit exactly $`u\lceil u/\lfloor\log_2 u\rfloor\rceil`$ nonzero vectors at every sign request?

After exposure and test freeze send the full pre-launch revision on main and [TRANSFER.md](TRANSFER.md) as the sole `--source`. Pin before evaluation. The earlier amplification, the conjectured lower bound and any new result are separate review scopes.

## Six hours from launch

By hour one require a proposed quantitative inequality or a design on growing instances. At hour two eliminate tests defeated by the block or sampling controls. Protect promising proofs through review. At hour three select at most two routes with a path to an unrestricted target. By hour 4½ seek an immutable result for independent attack. End admissions, claims and reassignments at hour five. At hour six give **Matching**, **Milestone**, **Faster construction** or **Open**, with explicit quantifiers, first remaining obstruction, independent coverage and attribution. No automatic continuation.

Use the [workflow](../../../../harness/README.md) and [supervisor standards](../../../../harness/skills/supervisor/STANDARDS.md). Prefer Lean for the decisive lemma and exact rational tests for small failures. Report each verified main handback once. Keep private rosters local. This brief starts no run.
