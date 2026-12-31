# The cost of simultaneous linear queries

[Geometry and Topology of Computation](../../README.md) · [Program objective](../../CONTROL.md) · [Proof register](../../OBLIGATIONS.md) · [Proposed transfer](TRANSFER.md) · [Team and clock](../../../../harness/programs/geometric-complexity/sprints/simultaneous-linear-queries/sprint.json)

**Proposed run `queries-dec31`.** Six hours from explicit launch. Seven authors, one independent reviewer and one supervisor. Work from published evidence in a separate run. Leave other teams, review assignments and clocks undisturbed.

## One decision

**If we store a cubic number of linear measurements of a square matrix, must some query still read a quadratic number of them to recover every output exactly?**

For integer $`u\ge 2`$, let $`K=u^4`$ and $`\mathcal A=\{0,\ldots,K-1\}^u`$. Choose up to $`L=u^3`$ arbitrary real $`u\times u`$ matrices $`D_i`$ once. The stored values for an arbitrary real matrix $W$ are $`\langle D_i,W\rangle=\sum_{j,l}(D_i)_{jl}W_{jl}`$. Given $`a\in\mathcal A`$, select a set $`S_a`$ and recover **all** of $`W^\top a`$ by real linear combinations of those values, for every $W$.

The set and coefficients may depend arbitrarily on $a$ and the fixed dictionary. They must be independent of $W$ and its readings. Charge only the number of distinct readings in the common set. Allow arbitrary cancellation, dense matrices, exact real coefficients of unbounded precision, unlimited reuse and free choice of the set. No free access to entries of $W$.

In equivalent form, put $`E_a=\{az^\top:z\in\mathbb R^u\}`$ and ask whether

```math
 T(u)=\min_{(D_i)_{i=1}^{L}}\ \max_{a\in\mathcal A}\space
 \min_{S:\ E_a\subseteq\mathrm{span}\{D_i:i\in S\}} |S|
       =\Omega(u^2). \qquad (1)
```

A failed query has cost infinity. Padding by zeros is free. Test $z$ on the standard basis to see the equivalence. The list is fixed across $z$. It may differ completely between two queries.

### What earns a result

The coordinate dictionary gives $`T(u)\le u^2`$. **Aim for the matching lower bound** for all sufficiently large $u$. Here are the proposed consequences for $G$, the minimum number of physical signed-circuit maxima, and $V$, the minimum total inequality count of two cancelling lifts, for the correlation hull on $n$ labels. Each consequence needs the [separate transfer](TRANSFER.md).

| Unrestricted query lower bound | Predicted lower bound for each of $G(n)$ and $V(n)$ |
|---|---|
| $`\Omega(u^2)`$ | $`\Omega(n^3/\log n)`$ |
| $`\Omega(u^2/\log u)`$ | $`\Omega(n^3/\log^2 n)`$ |
| $`\Omega(u^{3/2})`$ | $`\Omega(n^{5/2}/\log n)`$ |

The last row is the minimum planned positive milestone. A general construction with $`T(u)=o(u^2)`$, even on an explicit unbounded sequence, refutes (1). Demand the complete dictionary, selection and decoding identities before accepting it. A fast query scheme alone gives no upper bound on $G$ or $V$.

If neither direction settles (1), report it **Open**. State any lesser unrestricted result and its actual consequence separately. Close constant improvements, finite cases and restricted models once their role in a live proof is settled. No success credit for them. The [reviewed baseline](../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) in geometry is $`\Omega(D\log D)`$, $`D=n(n+1)/2`$. Even the top row remains polynomial and cannot settle P versus NP by itself.

## Three tests for the first two hours

**1. Make the simultaneous requirement visible.** Stack all query maps as row blocks $`a^\top\otimes I_u`$, using row-major order for $W$. Factor this matrix as $BC$ over the reals with $L$ rows of $C$. For each query block, charge the union of the supports of its $u$ rows of $B$. The largest union, minimized over factorizations, is exactly $`T(u)`$. With the coordinate dictionary a single output costs at most $u$ readings. For any family of at most $`u^2`$ queries one can store all $u$ answers per query in advance. A proposed hard subfamily must defeat both controls.

**2. Break the elementary counting argument.** For a fixed set $S$, the vectors $a$ for which $`E_a`$ lies in its span form a linear subspace of dimension at most $`|S|/u`$. Independent such vectors contribute independent $u$-dimensional spaces. A $d$-space contains at most $`K^d`$ grid vectors by projection to pivot coordinates. Therefore sets of size at most $s$ can cover at most

```math
 \sum_{j=0}^{s}\binom Lj K^{\lfloor j/u\rfloor}
```

grid vectors. Already at $`s=3u`$ this upper estimate exceeds $`K^u`$ for large $u$. A viable counting proof must exploit dependencies between many sets built from **one** dictionary. Charging each set independently stops here.

**3. Make dense sharing pay.** For large $u$, some single $a$ needs more than $`h=\lfloor u/2\rfloor`$ vectors to express it using the $j$-th columns of the dictionary, simultaneously for every $j$. Indeed, pad shorter lists to length $h$. By the pivot argument, the fraction of queries covered by such a list for at least one $j$ is at most $`uL^h K^{h-u}\lt1`$. If each stored matrix has at most $q$ nonzero columns, recovering all outputs thus requires $`\Omega(u^2/q)`$ distinct readings. In the full problem every stored matrix can touch every column. Use the equations that cancel unwanted entries across all outputs on the same list. Summing individual costs can count one dense reading many times.

The [earlier sign experiment](../irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/subspaces.md) admits a block table using $`O(u^2/\log u)`$ readings. Here even one full block of $g$ labels, enumerating all $`K^g`$ patterns separately for each output, would use $`uK^g`$ stored values. Try encodings that share entries between outputs or represent several queries by one direction. Failure of one table gives no lower bound.

## Opening assignments

Register `slq-transfer` first. Link `slq-check` to that ticket with `--verifies slq-transfer` and follow the statement-only protocol below. The other authors can attack (1) independently of the transfer verdict.

| Seat | Dashboard question | First decision |
|---|---|---|
| 1 · SPAN | Can one collection of matrices contain every required query space in a small selected span? | `slq-span` · For many queries, compare the span of their shared indices with the spaces lost on removing those indices. Seek a bound on simultaneous coverage that beats Test 2 even when the chosen matrices are dependent. |
| 2 · RIGIDITY | Does the query matrix force a large union of row supports in some output block? | `slq-rigidity` · Use Test 1. Seek a rank obstruction surviving arbitrary real factorizations of inner dimension $`u^3`$. If reducing to a smaller query family, defeat the precomputed-answer control. |
| 3 · TENSOR | Can dense readings serve many outputs without paying for the required cancellations? | `slq-tensor` · Analyze $`az^\top=\sum_{i\in S_a}\langle v_i(a),z\rangle D_i`$ for every $z$. Force a large list through the simultaneous zero equations or exhibit a dense family escaping the proposed charge. Test after invertible output mixing. |
| 4 · DIMENSION | Can low-degree equations detect all queries answered by short lists? | `slq-dimension` · Try to annihilate all such vectors by one nonzero polynomial of individual degrees below $K$. This would exclude coverage of the grid. Control degree across the common dictionary. A separate factor per list runs into Test 2. |
| 5 · INFORMATION | Can shared readings for many queries be charged without assuming finite precision? | `slq-information` · Sample common stored values and bound how many independent output spaces remain recoverable after conditioning. Track dimensions or prove a loss-controlled finite reduction. Test the full space allowance and arbitrarily ill-conditioned bases. |
| 6 · CONSTRUCT | Can a single cubic dictionary answer every query with subquadratic access? | `slq-construct` · Try multiscale encoding of digits across columns and recombination with signed real coefficients. Verify storage, the largest union and exact decoding for every matrix. Attack the strongest lower-bound step with the same construction. |
| 7 · TRANSFER | What lower bounds for circuits and pairs of lifts follow from the large integer alphabet? | `slq-transfer` · Reconstruct both reductions independently. Audit the step count, all-price requirement, free equalities and coefficient choices. If a step fails, find the strongest valid replacement and recompute the table. |
| 8 · CHECK | Do the two stated inequalities hold for every sufficiently large length under the full models? | `slq-check` · Give separate verdicts on the two implications. Reserve the next available review for the strongest complete result on (1). |

**Earlier work to test.** [Natarajan Ramamoorthy and Rashtchian, Theorem 2](https://arxiv.org/pdf/1910.11921v1#page=7) treats binary rank-one rigidity in a systematic setting. [Clifford, Grønlund and Larsen, Theorem 3](https://arxiv.org/pdf/1504.01836v1#page=8) charges finite-bit cells for finite-field matrix-vector queries. The [query-with-sketch framework](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CCC.2026.41) studies systematic storage with redundancy. For any transfer account for arbitrary real linear encoding, cubic storage, query alphabet and the joint output. Cite the exact input and the first failed hypothesis. No separate survey assignment.

## Statement for CHECK

Before [freeze](../../../../harness/README.md#independent-review), give CHECK only its dashboard question and the following paragraphs. Withhold the basis files, source, proposed proof and other results.

> For integer $`u\ge 128`$, choose $`u^3`$ real $`u\times u`$ matrices once. For each $`a\in\{0,\ldots,u^4-1\}^u`$ take the fewest of those matrices whose real span contains $`az^\top`$ for every $`z\in\mathbb R^u`$. A failed query costs infinity. Let $`T(u)`$ be the minimum, over dictionaries, of the largest such cost.

> Let $`C_n`$ be the convex hull of the single bits and distinct unordered pair products of all binary words on $n$ labels. Let $`G(n)`$ be the minimum number of physical binary maxima in a finite acyclic graph with arbitrary signed real affine maps, skips and sharing computing its scalar support on every real price. Also test bounded absolute error uniform over that entire space.

> Let $`V(n)`$ be the minimum total number of inequalities in two real polyhedral lifts of $Q$ and $`C_n+Q`$, over all nonempty polytopes $Q$ in the same space. Allow arbitrary affine projections, free equations and unbounded fibers. The pair is fixed for all prices.

> With $`u=\lfloor n/5\rfloor`$, $`r=\lceil5\log_2 u\rceil`$ and $`b=\lfloor n/(2r)\rfloor`$, do $`G(n)\ge bT(u)`$ and $`V(n)\ge bT(u)`$ each hold for every $n$ with $`u\ge128`$? Assess each separately.

After freeze supply the full pre-launch revision on `origin/main` and the registered [transfer note](TRANSFER.md) as the single `--source` file. Record prior exposure. A verdict covers the two transfer statements only. Give a new claim its own linked ticket, independent test, exposure declaration and immutable parent pin after handback.

## Six-hour clock

| Elapsed | Supervisor decision |
|---|---|
| Launch to hour 2 | Protect the distinct tests. Require a proposed exponent, the one step that would force it, and the strongest legal counterexample. For the construction require a path below quadratic cost. |
| Hour 2 | Drop work confined to constants, finite controls or added assumptions without a specific route to remove them. Direct surviving tests at arbitrary dense real measurements. |
| Hour 3 | Keep at most two approaches with a credible route to the stated milestones or a refutation. If none survive, spend the balance checking the strongest failure and prepare handback. |
| Hours 3–5 | Try to break each surviving argument at the same storage budget. Publish a complete parent by hour 4½ where possible. Freeze and pin the final independent review before hour five. |
| Hour 5 | End admissions, new claims and reassignments. Preserve existing owners and review pins. |
| Hour 6 | Close with separate verdicts for (1), the two transfers and consequences actually earned. Distinguish reviewed and author results, external premises, verification scope and remaining gap. No automatic continuation. |

Follow the [workflow](../../../../harness/README.md) and [supervisor standards](../../../../harness/skills/supervisor/STANDARDS.md). Report each verified main handback once, grouping nearby returns. Use Lean for decisive lemmas and exact small examples to challenge them. Keep rosters local. This plan creates no run.
