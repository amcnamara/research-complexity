# Exact counts of ordered disagreements

**Yes, for two successors and for every fixed finite list.** There is one deterministic algorithm with polynomial bit cost in unary $n$ per fixed sentence. It counts ordered disagreements on the labelled carrier $`[n]`$ in binary. This is a candidate under symmetry, pending independent review.

Let $`\theta`$ have equality, two reusable names, fixed integer counting thresholds, ordinary unary and binary relations, and $`k\ge1`$ independent directed successors of linear orders on the entire nonempty carrier. The orders themselves are invisible. Write $B$ for one assignment of the ordinary predicates and the shared successors $`S_2,\ldots,S_k`$. Write $`a_B`$ for the number of choices of the first successor that make $`\theta`$ true on $B$. There are $`N=n!`$ choices. The result computes

```math
 D_\theta(n)=\sum_B 2a_B(N-a_B).
```

It uses the actual size $n$. Each ordinary table is assigned once, including both directions and all diagonal entries. The factor of two accounts for the order of the true and false evaluations. At size one the answer is zero, as it is at size zero if an empty carrier is allowed.

## From the query to an exact model count

Write $`T,V`$ for distinct predicate names for two possible first successors. Use $`s=k+1`$ successor symbols in the single counting sentence

```math
 \Phi=\theta(T,S_2,\ldots,S_k)\ \mathbin{\oplus}\ \theta(V,S_2,\ldots,S_k),
```

where $`\oplus`$ is Boolean exclusive or. Leave all ordinary names identical in the two copies. Each model of $`\Phi`$ is exactly one requested tuple $`(B,T,V)`$, and conversely. There is no constraint on the relative position of $`T,V`$. They can agree on many edges, one can be the reverse of the other, and either may coincide with a shared successor. If they coincide with each other the answer bits agree automatically. No exchange marker, choice of a path between orders or separate ordering of the labels enters the count.

The [table-counting proof](tables.md) works for any such sentence $`\Phi`$. In particular the first new case $`k=2`$ uses **three** successor tables. More generally, a fixed number of copies with specified true and false outcomes computes $`\sum_B a_B^p(N-a_B)^q`$ for fixed positive integers $`p,q`$. Each copy has its own first successor and all share $B$. Choices of the same polarity may repeat.

## What changes from existence

The [previous inspection test](https://github.com/amcnamara/research-complexity/blob/f7b1b6485bbd5bfedf20cf6ef1acb0859369c97c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-many/exact.md) counts configurations whose positivity witnesses a disagreement at that size. For the new task even a single assignment of the ordinary facts may admit many witness selections and colourings. Conversely several actual tables may complete one configuration. Adjacent exchanges suffice to witness a change, but give a different count from all pairs. The [adverse tests](evidence.md) put numbers on these discrepancies.

We instead use three steps.

1. **Count actual facts.** On introducing a vertex, specify its ordinary unary and diagonal facts and a truth bit for each quantified subformula. Expose the facts of each unordered pair once. Capped counters track the witnesses themselves by testing each potential witness once. Checking the truth bits at the end leaves one consistent assignment.
2. **Cancel cycles separately on each table.** Apply the idea of [Jeż, Michaliszyn and Witkowski, Section 4](https://arxiv.org/pdf/2610.19943v1#page=10) to the actual successors before demanding that they span. Record the endpoints of marked arcs. The [sign of sorting these endpoints](signs.md) together with a factor of minus one per marked arc implements the cycle cancellation simultaneously for all symbols.
3. **Compress partial sums.** Expose all pairs on a prefix and then join one new vertex to that prefix one pair at a time. Among the old vertices, those already paired with the new vertex and those still to be paired form two interchangeable groups. The [recurrence](tables.md#recurrence-in-label-order) keeps coefficients for one sorted word of vertex records per pair of histograms. Reordering two odd records reverses the sign. After the terminal checks all records are even, so ordinary multinomials recover the full labelled count.

All counters and the record alphabet are fixed once the sentence is given. There are polynomially many histogram pairs per stage. The signed integers take $`O_\theta((n+1)^2)`$ bits. The proof charges preprocessing and exact arithmetic and also permits symmetric rational weights. It uses neither a global satisfiability decision nor a bound on the first disagreement.

## Pair mass does not determine support

Counting the bases $B$ admitting **some** disagreement would give $`\sum_B [0\lt a_B\lt N]`$. Even the entire sequence of ordered-pair counts does not determine that sequence of support sizes.

Take two sentences with the same signature of $`T,U`$ and three unary predicates. Both are false unless the domain has exactly three vertices and every unary predicate is empty or universal. These are two-name counting tests. The three constant bits give eight patterns.

* The first sentence allows all eight patterns and tests $`T=U`$ by universal pointwise comparison. Each eligible base has one true traversal.
* The second allows five patterns, those with first bit zero together with $`(1,0,0)`$. It tests equality of the first vertices of $`T,U`$. This uses a common vertex with neither a $T$ predecessor nor a $U$ predecessor, tested in two separate scopes. Each eligible base has two true traversals.

At size three the fixed $U$ can be any of six traversals. The counts are

| Test | Bases with disagreement | Ordered disagreements | Ordered adjacent disagreements |
|---|---:|---:|---:|
| Same traversal | $`8\cdot6=48`$ | $`48\cdot2\cdot1\cdot5=480`$ | $192$ |
| Same first vertex | $`5\cdot6=30`$ | $`30\cdot2\cdot2\cdot4=480`$ | $120$ |

At all other sizes both sentences give zero. Even if one projects away $U$ as well, the support sizes at three are eight and five. The [direct replay](scope_test.py) also verifies the adjacent counts. This example separates the outputs. It does not exclude a different algorithm for projected counting.

[Evidence and prior work](evidence.md) give the exact test queries, replay commands, verification limits and comparison with two-successor model counting.
