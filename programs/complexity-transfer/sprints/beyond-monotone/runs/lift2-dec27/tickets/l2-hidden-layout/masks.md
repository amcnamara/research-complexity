# Hiding internal slopes as well as address labels

The sign of an address and the slope of its covering table play different roles. An address swap adds to the right sides while leaving slopes unchanged. Here even the slope support may be entirely unknown **inside** each part of a partition. The external slope choice can come from a list, with no index supplied.

Use any one fixed partition $`\mathcal P`$ of the host vertices into parts of order at most $`C'\ell`$ for fixed $C'$. Prescribe one bit $`\lambda_e`$ for each edge between distinct parts. Call this pair a template. For the next calculation the input $x$ can be the raw word or the [preprocessed word](affine.md). For each part $S$ form both possible values of

```math
\sum_{e\in\partial S}\lambda_e a_e
```

over addresses on $`E^+(S)`$ satisfying the local affine hulls at its vertices. Use one predicate for each of the two prescribed values. The possible set can be empty. Require zero among the sums of these sets across the parts, using the two-wire recurrence of [the parity checks](affine.md#optional-long-parity-checks). Global affine solutions pass by cancellation. Within a part each predicate is increasing and has the same ordinary cubic bound used in [the regions calculation](messages.md#cost-before-and-after-selecting-the-rank), since we have added just one equation.

## Exact rejection criterion

Rejection occurs exactly when a part is already infeasible, or a witness of $x$ exists with these crossing slopes. If some part is infeasible this gives the usual regional witness. Otherwise each possible set is nonempty. If any set contains both bits, zero is possible globally. Thus rejection means every set is a singleton and their bits sum to one.

On a nonempty affine solution space, a linear form forced to one value is a sum of the defining equations with that right side. Indeed, its linear part vanishes on the common kernel and hence belongs to the row space. Evaluate the combination at a solution to fix the right side. Apply this to each forced boundary form. Combine separately at each vertex. In each part all internal edge coefficients cancel, so they agree at the two ends. Each crossing edge gets coefficient $`\lambda_e`$ at both ends by prescription. The right sides have total one, giving a witness with precisely the specified crossing slopes. Conversely summing such a witness on a part forces its boundary value, and summing over all parts proves rejection.

This calculation does not assume that the witness is unique, that the masks are supplied as input, or that a compatible address in one part extends to any other. A single template can account for exponentially many internal slope choices. For instance use disjoint bounded cycles as parts where both zero and all-one internal slopes preserve the same local lists, fixing the crossing slopes of an odd witness elsewhere.

## One rank for every template

Take a predetermined list of at most $`P^5`$ templates with possibly different partitions. Require all their tests and [the regional decision](messages.md) on the same $x=A(y)$, so the two kinds of local functions use the same weight rank. There are at most $`2v P^5`$ additional local predicates. Decrease the fixed width coefficient if needed to retain the estimate $`P^{1/40}`$ on the numbers of cleared subsets. The clipped local work is $`O(P^{6+1/40}(1+\ell)^4)`$ binary gates.

For each local predicate concatenate the unary shifted vector with the raw outside bits once and sort by [odd-even merging](https://github.com/amcnamara/research-complexity/blob/17a9fb58ded087884bb27097a467809a4fcc1828/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/bands.md#share-the-output-between-all-ranks). The list has length $P+b$, so all thresholds for that predicate together cost $`O(P(1+\ell)^2)`$ binary gates. All ranks read their corresponding thresholds off this single list. This avoids a quadratic outside count per predicate.

Combining the sets of possible parities across parts costs $O(v)$ per template per rank. Thus the entire additional price is $`O(P^7(1+\ell)^2)=o(P^8)`$, including the ANDs of all required tests. The rank count remains $`1+\lfloor P/b\rfloor`$ and one balanced selector suffices. This yields the same sharp price as in [the regional consequence](messages.md#consequence) against the enlarged rejected set, keeping the three [lower premises](price.md#at-the-literal-cap). All raw witnesses survive the initial hull operation and subsequent deletions, so the enlarged rejection includes every original negative admitting one prescribed template.

The [obstruction](limit.md) quantifies the first missing implication even with all these additions. A search that selects a template from the list after inspecting the input cannot cover more words than this complete conjunction. A circuit that **computes new crossing patterns** from the word has no such list restriction.
