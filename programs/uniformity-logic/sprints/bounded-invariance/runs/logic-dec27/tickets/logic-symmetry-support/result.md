# Counting tables that admit a disagreement

**Yes.** There is one fixed ordinary two-variable sentence over equality, a binary relation $E$ and a genuine spanning directed successor $T$ for which counting the labelled tables $E$ admitting a disagreement is $`\#\mathrm P_1`$-complete under one polynomial-time unary query and polynomial-time arithmetic. The sentence only tests where $T$ **starts**. Its support is zero exactly at size one. Counting all ordered disagreeing pairs of traversals is polynomial in unary size.

Candidate under [symmetry](../../../../../../OBLIGATIONS.md). Independent review and priority are open. This changes the counting problem. It gives no lower bound for deciding invariance.

## The counted objects

At size $`n\ge1`$ take all $`2^{n^2}`$ binary tables on $`[n]`$, loops included. For the same fixed $E$ let $`a_E`$ be the number of the $`n!`$ directed path orders making $`\theta`$ true. The two outputs are

```math
 S_\theta(n)=\sum_E [0\lt a_E\lt n!],\qquad
 D_\theta(n)=2\sum_E a_E(n!-a_E).
```

Only $T$ varies in one comparison. There is no visible order, fixed path, colour predicate, weight, counting quantifier or constant in the sentence. The labels distinguish tables in the sum. The sentence itself cannot read them. This specializes the input of [the pair result](https://github.com/amcnamara/research-complexity/blob/88062acbc222962832b00c4aa91fa92ba4283fd3/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-pairs/result.md) and also of [the visible-order result](https://github.com/amcnamara/research-complexity/blob/f831dc68d16e8a1dbdd23e09aadc05941498dc89/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-visible/result.md) by ignoring the visible predicates. Their output is $`D_\theta`$. The [earlier equal-mass example](https://github.com/amcnamara/research-complexity/blob/88062acbc222962832b00c4aa91fa92ba4283fd3/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-pairs/result.md#pair-mass-does-not-determine-support) concerned recovering support from one statistic. Hardness here follows from a separate reduction.

## Where the count is stored

Put $`M(n)=(2^n-2)2^{n(n-1)}`$, the number of tables with at least one looped point and at least one unlooped point. All other tables give constant false. For mixed tables the sentence uses the sole point satisfying $`\neg\exists y\,T(y,x)`$.

* At an unlooped start the answer is false.
* At a looped start the answer is true if a structural check or a check at that point fails.

Every start is attainable. A mixed table with any defect therefore contributes **one** to $`S_\theta`$, even if many starts expose it. The alternative answer is available on the same table. The complement **inside** the mixed universe counts precisely the tables passing all checks everywhere. This is how an outer universal test over points enters the count while leaving just two variable names inside the sentence.

The [transfer proof](projection.md) gives a general identity. Supply a two-variable source $`\varphi`$ with two orders and their own successors. At even size $`n=2m`$, use the looped and unlooped sides for two copies of $m$ points. Two diagonal blocks give the orders, one cross block matches the copies, and the other records Boolean values forced by the checks. If $`A_\varphi(m)`$ counts satisfying second orders for a fixed first order, then in the pure source case

```math
 M(2m)-S_\theta(2m)=(2m)!\,A_\varphi(m).
```

At odd sizes the difference is zero. The factorial is exact because the first order and the matching recover every label. Even coincident orders, coincident assigned variables, unused bits and malformed matchings are accounted for. A version with $h$ input unary predicates also counts their assignments on the right for $`m\ge h`$.

The [clock proof](clock.md) fixes one universal unary interpreter, puts every successful branch on an exact blank time $t$, then uses the [SYNTH history count](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/trace.md). For each $`f\in\#\mathrm P_1`$ and positive unary input $r$ the reduction computes a time $t$ and asks for $`n=4K(t+1)(2t+1)`$, where $K$ is fixed by the sentence. At that size $`A_\varphi(n/2)=f(r)`$. A second construction in the clock proof puts the transition codes directly in the reverse block and uses $`n=4(t+1)(2t+1)`$ above a fixed threshold. Either construction yields

```math
 f(r)=\frac{M(n)-S_\theta(n)}{n!}.
```

The unary query length is polynomial in $r$ per source function. All arithmetic uses $`O(n^2)`$ bits. Neither the source function nor $r$ changes the target description. This is a one-query reduction with postprocessing. Indeed the range of this support omits one.

## Three different complexity statements

**Membership.** For any fixed sentence reading the path only via its first point, a counting machine guesses the $`n^2`$ bits of $E$ once. Deterministically try each of the $n$ starts, filling the rest of the path in label order. Accept once if both answers occur. Fixed formula evaluation takes polynomial time by tabulating subformula values at assignments. Thus $`S_\theta\in\#\mathrm P_1`$ for the constructed sentence. Guessing two ordered lists as well, with unique fixed-width label codes and rejection of invalid lists, would count $`D_\theta`$. For unrestricted uses of $T$, guessing just $E$ and asking an NP oracle for two contrary traversals gives a general upper bound with that oracle. No general oracle removal is assumed.

**Zero testing.** For every sentence, $`S_\theta=0`$ exactly when $`D_\theta=0`$ at that size, by nonnegativity. [The earlier two-successor count](https://github.com/amcnamara/research-complexity/blob/88062acbc222962832b00c4aa91fa92ba4283fd3/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-pairs/tables.md) applied to $`\theta(E,T)\mathbin{\oplus}\theta(E,V)`$ gives a uniform polynomial-time test per fixed sentence. Summing the running times over smaller positive sizes is polynomial as well. For our sentence $`S_\theta(1)=0`$. At every larger size choose exactly one loop and no other edges. Each of the $n$ choices fails matching at its looped start and gives false at an unlooped start. Hence $`S_\theta(n)\ge n`$ there. At query sizes the source count vanishes exactly when $`S_\theta(n)=M(n)`$.

**Ordered pairs.** Here is also a direct argument for every sentence using just the first point. Replace its first-point test in two copies by unary predicates $`U,V`$. Count ordinary two-variable models of the exclusive or with each predicate a singleton. There is one model per ordered choice of the two starts and the shared table giving different answers. Multiply by $`((n-1)!)^2`$ for the independent tails. The singleton predicates are external to the original sentence. Their sizes can be checked in a histogram.

For completeness, this last model count is polynomial by the following elementary inclusion-exclusion. Normalize quantifiers to existential using negation. At each point specify all unary and diagonal facts and the bits of the quantified occurrences as in [the column proof](projection.md#testing-a-quantified-occurrence-with-two-names). Require the outer Boolean bit at every point. For each false existential bit forbid every witness. For each true bit apply inclusion-exclusion to the event of having **no** witness. This means choosing a subset of true bits per point, forbidding every witness for them and multiplying by minus one per chosen bit. For a closed occurrence repeat its bit and its check at every point. The surviving bits are uniquely correct by induction, including in this case.

A point type now includes these choices. Test diagonal witnesses directly. For any unordered pair of distinct points the number of allowed orientations of the two $E$ bits depends only on their types. Test all prohibitions at both endpoints, using the specified bits for inner quantified occurrences. The different pairs are independent. For each histogram whose singleton totals are correct, multiply its sign, its multinomial number of assignments to labels, and these pair counts to the powers given by the type populations. Use $`\binom{c}{2}`$ for a type of population $c$ paired with itself. Sum over histograms. There are finitely many types fixed by the description, polynomially many histograms and $`O_\theta(n^2)`$ bits in all intermediate sums since even the unsigned expansion counts only tables with a fixed number of decoration bits per point. This argument is effective in the description and requires no clock for a general inspector.

## Scope and next check

See [finite and Lean checks](checks.md) and [source comparisons and replay](evidence.md). The proof isolates the effect of counting a shared input once even with a single varying rank. It does not imply that $`\#\mathrm P_1`$ differs from tally polynomial time, or change the full [decision target](../../../../../../STATE.md). A distinct review should try to pass all start checks with two different reverse blocks encoding the same source assignment, or to produce two physical orders for a repeated-symbol history. A distinct follow-up is to establish membership for sentences reading arbitrary edges of $T$. For example, $`\forall x\forall y\,(T(x,y)\to E(x,y))`$ admits disagreement on a fixed table precisely when the off-diagonal graph has a directed Hamiltonian path and misses some off-diagonal arc. Any missing arc can start a false traversal. Trying just one traversal for each start lacks the needed guarantee for this test. This example alone makes no claim about the tally count.
