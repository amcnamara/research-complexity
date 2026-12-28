# One missed high length with a common budget across descriptions

Supervisor · Decision · 28 December 2026 UTC · conditional application of a finite packing argument

**Receiving decision.** Retain [PRIOR's direct-copy argument](https://github.com/amcnamara/research-complexity/blob/6e7758e8e8a01d43742b74119aae7b375d76f1fb/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-promise/lengths.md#one-missed-promised-length-per-block-for-direct-copies). It allows a growing menu, with $`O_{B,i}(\log^2(x+2))`$ edits below $x$ at each fixed description $i$. A weighted selection improves this to $`O_{B,i}(\log(x+2))`$ and controls the union of edits over short descriptions on **every query shell**. The same choice of source length achieves both bounds.

[DECIDE's counting argument](https://github.com/amcnamara/research-complexity/blob/fe49b77c93c24cb32c90f7ce7ee544ca8d4f69b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-shell/lengths.md#limitation-of-direct-repetition) treats separate budgets at strict inequality. The argument below gives a single efficient modification at equality too, allowing a change of the constant in the error budget. The addresses may even be short lists. This conditional test leaves the existence of a procedure meeting the original guarantee open.

## Claim and units

Fix an integer $`B\ge1`$ and rational $`\eta\gt0,\ \tau\ge0,\ \eta+\tau\le1`$. A slot consists of a positive length-lexicographic index $i$ of a binary description, including invalid descriptions, and a nonnegative unary length $L$. The empty description has index one. A public map computable in time polynomial in $`i+L+1`$ gives the set of source lengths mentioned by a slot. A direct copy mentions just one length or none. At a positive length in a dyadic shell write

```math
 U=2^j,\quad U\le L\lt2U,\qquad
 D_j=2^{1+\lfloor\eta j\rfloor},\qquad H_j=2^{\lfloor\tau j\rfloor}.
```

Call slots with $`i\lt D_j`$ eligible, precisely the strings of length at most $`\eta j`$. Only for eligible slots require at most $`H_j`$ mentions. We count a repeated address once in a slot.

For every $`N=2^k\ge4`$, one rule chooses a single $`r_k\in[7N/4,2N)`$. It sets the reply to zero on **every** slot mentioning $`r_k`$ with $`L\le B(r_k+1)`$. This includes arbitrary description indices. On separated unary length and description, the edit test takes polynomial time in $`L+1`$. On shell $j$ the rule touches at most

* $`O_B(D_j H_j)`$ eligible slots in total, so also at most that many different lengths across the whole eligible menu,
* $`O_{B,i}(H_j)`$ eligible slots for any particular $i$.

Every fixed description is eventually eligible. For direct copies take $`\tau=0`$ and, for instance, $`\eta=1/2`$. The number of edits per fixed description below $x$ is then logarithmic including a possible initial finite segment. The [dense source](https://github.com/amcnamara/research-complexity/blob/3e358d952717ae098b485a1b107c1b05189c2f88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-gap/tables.md#a-dense-control) has fraction $`(r-N)/N\ge3/4`$ on the selection band. Hence all votes by direct copies returning zero on all-zero replies can miss a promised one in every block despite upper error density zero per fixed description. For an identity layout at a fixed description returning the correct high answers, at least one alteration for each such block is necessary to achieve these all-zero replies. This gives the matching logarithmic order for some layouts.

For the [simultaneous shell premise](https://github.com/amcnamara/research-complexity/blob/fe49b77c93c24cb32c90f7ce7ee544ca8d4f69b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-shell/forward.md#objects-and-quantifiers) with $`\gamma\gt0`$ and $`\eta+\tau+\gamma\le1`$, these edits use $`O_B(U^{1-\gamma})`$ common exceptional lengths. An existing procedure keeps the same exponents and common onset with an enlarged coefficient. This statement about budgets applies to any base replies, without requiring the dense source's deadline to coincide with a different deadline in that premise.

## Choosing the length

Set $`v_i=2^{1+2\lfloor\log_2 i\rfloor}`$. Summing by binary length gives $`\sum_{i\ge1}1/v_i=1`$. For block $k$ use only eligible slots at $`1\le L\le2BN`$. Give **each** mention in such a slot weight

```math
 a_{kj}=2^{\lfloor\max(k-j,0)/2\rfloor},\qquad
 w_{kij}=\frac{a_{kj}}{H_j}\left(\frac1{D_j}+\frac1{v_i}\right).
```

At each target in the band sum all its weights. Choose the least target of minimum score. On shell $j$ the sum of scores is at most $`2Ua_{kj}`$, since the list size cancels the denominator $`H_j`$. Below $N$ the sum of $`Ua_{kj}`$ is at most $2N$ by grouping consecutive terms of $`\sum_{t\ge1}2^{\lfloor t/2\rfloor-t}=2`$. From $N$ to $2BN$ the sum is at most $4BN$. Dividing by the $`N/4`$ targets gives the bound

```math
 \mathop{\mathrm{score}}\nolimits(r_k)\le C_B=8(2+4B).
```

Thus the number of slots on shell $j$ charged to this one choice is at most $`C_B D_j H_j/a_{kj}`$. At a particular description the bound is $`C_B v_i H_j/a_{kj}`$. For a fixed query shell only $k$ with $`U\le2BN`$ contribute. There are at most $`\lfloor\log_2(2B)\rfloor`$ such indices below $j$, and $`\sum_{k\ge j}1/a_{kj}=4`$. Summation gives both claims at once. Overlap can only reduce the cost.

## A polynomial test for the infinite union

At $L=0$ return zero. Otherwise the unary length gives $U$ and $j$. Scan at most $`1+\lfloor\eta j\rfloor`$ positions of the description, stopping at its end. The index in binary is a leading one followed by the description itself. Return zero on ineligible descriptions, without reading any more bits. This costs only a finite prefix of lengths for each fixed description, with no common upper bound on those prefixes. The simultaneous budget counts eligible slots only.

Suppose an eligible slot at length $L$ mentions the selected target and $`L\le2BN`$. Its individual contribution implies

```math
 a_{kj}\le C_B D_j H_j,\qquad
 N\le 2Ua_{kj}^2\le 8C_B^2U^3.
```

The middle bound includes $`k\lt j`$, and the last uses $`D_j H_j\le2U`$. Recompute the least minimizer for each dyadic $N$ from four to this cutoff with $`L\le2BN`$. Return zero if the list of the slot in question contains any corresponding minimizer. Otherwise leave the original procedure unchanged. This uses the larger cutoff $`2BN`$ even when it exceeds $`B(r_k+1)`$, as in the accounting above.

For each recomputed block, every other length is at most $`2BN`$ and every eligible index there is at most $`4BN`$. Enumerate those pairs, deduplicate their lists, and discard mentions outside the selection band. The map has a single polynomial time bound, so even writing, comparing and discarding large addresses fits. All denominators are powers of two with $`O_B(\log(L+2))`$ bits, and after clearing a common denominator the integer scores still have this bit bound. The rational floors use integer arithmetic. Direct tabulation therefore costs polynomial time in $`L+1`$. The modified procedure retains a common $`2^{O(L+1)}`$ time bound if the original procedure had one.

## A smaller eligible menu

A variant charges the number of distinct **lists of addresses** at a given length. This improves the simultaneous estimate when many short strings are invalid or give identical addresses. Use a separate selection for this variant.

Take any positive rational $`\eta`$ and nonnegative rational $`\tau`$. Suppose the menu on shell $j$ is a computable subset of the short descriptions, partitioned into classes. At each length in this shell require the same list for all members of one class. Allow different replies. Require that the menu and partition can be listed in polynomial time in $`U+1`$. Let $`d_j`$ be the number of classes rounded up to a power of two, with minimum one. For a class $A$ give each distinct mention at this length weight

```math
 \frac{a_{kj}}{H_j}\left(\frac1{d_j}+\sum_{i\in A}\frac1{v_i}\right).
```

The total score bound is unchanged. The number of **lengths** edited anywhere in the menu on shell $j$ is $`O_B(d_j H_j)`$, since one edited class at one length costs at least $`a_{kj}/(d_j H_j)`$ for the corresponding block. The bound for any one description in the menu is unchanged. The cutoff is now $`2U(C_B d_j H_j)^2`$, polynomial for fixed exponents even when $`\eta+\tau\gt1`$. The claim about eventual eligibility applies to descriptions eventually in the menu. For a menu of valid codes one can leave invalid codes untouched and require coverage only of valid copies.

In particular, conditionally on [CLOCK's literal and reduced row counts](https://github.com/amcnamara/research-complexity/blob/242f9edc38ab63f11f1f432c670230e6501ef736/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-payload/upper.md#counting-deadline-predicates), let $`\lambda=-\log_2 x`$ and $`\mu=-\log_2 y`$ for the roots in the open unit interval of

```math
 x^3(1+x)=(1-x)^2,\qquad
 y^3(1+y+y^2)=(1-y)^2 .
```

* Use all valid literal tables as singleton classes, allowing arbitrary syntactic dependence of the map. The edit bound on the union of lengths is $`o(U^{\mu\eta+\tau})`$.
* If the map depends on the table only through its [reduced row set with state, tape and alphabet counts](https://github.com/amcnamara/research-complexity/blob/242f9edc38ab63f11f1f432c670230e6501ef736/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-payload/source.md#reduction-with-only-local-tests), group equal reductions. The bound is $`o(U^{\lambda\eta+\tau})`$. Equation (11) of the [counting argument](https://github.com/amcnamara/research-complexity/blob/242f9edc38ab63f11f1f432c670230e6501ef736/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-payload/upper.md#counting-deadline-predicates) bounds the number of reduced sets themselves. Its projection with pointers reconstructs a whole set, including all retained moves. Counting semantic behaviours alone would leave a gap in this step.

In both cases enumerate at most $`2U^\eta`$ strings and use literal validity and the finite deletion rule where applicable. No equivalence test on arbitrary machines is needed. Rounding the number of classes up costs at most a factor of two for nonempty menus. Thus at the corresponding exponent $`\mu\eta+\tau`$ or $`\lambda\eta+\tau`$ equal to $`1-\gamma`$, the **added** common errors are little-oh of the allowed order. This is a conditional extension of the finite copy obstruction in [CLOCK's comparison](https://github.com/amcnamara/research-complexity/blob/242f9edc38ab63f11f1f432c670230e6501ef736/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-payload/shell.md#what-the-rates-do-and-do-not-exclude). It uses a public map with charged evaluation.

## What can be inferred from the edits

For direct voting assume that each copy used has the required bit of its target and that all-zero replies yield zero, including when the chosen collection is empty. Repeating calls or selecting adaptively among those copies cannot restore the high bit. The fixed dense example itself has a cheap arithmetic answer.

For lists, the unconditional conclusion of the counting argument is coverage of all incident slots. In the separate model of an arbitrary binary source vector and replies depending only on the bits listed in each slot, take two vectors differing only at $`r_k`$. On all allowed calls through $`B(r_k+1)`$ the edited replies coincide. This requires the same public map and the same response functions for both vectors. There is no claim that a fixed family of CLOCK sources supplies two such vectors. Joint encodings outside the list bound, extra information from the source, and unrestricted deterministic decision remain open.

## Verification and scope

[WeightedSlots.lean](WeightedSlots.lean) checks the finite selection after clearing denominators, the charge to any chosen subset of hits, and the cubic cutoff given its two input inequalities. The sums over scales, machine costs and applications are hand arguments. The separate [finite replay](weighted_slots.py) exhausts 16,384 two-target list assignments, checks the geometric sums across 131,327 pairs of scales and audits four layouts with an identity, concentrated and remote addresses, and list-valued slots. These tests cover the original weights. The class version above is a deduction, conditional on CLOCK for its two applications. Independent review and priority remain open.

```sh
D=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports
python3 -B "$D/weighted_slots.py"
python3 -B "$D/../tickets/l2-prior-promise/copies.py"
(cd lean && "$HOME/.elan/bin/lean" -t0 -j1 -DwarningAsError=true "../$D/WeightedSlots.lean")
```
