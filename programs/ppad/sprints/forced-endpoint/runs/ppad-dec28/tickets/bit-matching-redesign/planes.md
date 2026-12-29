# One small completion even with arbitrary label circuits

The [linear gate comparison](gates.md) is for the original printed task. The following additional construction strengthens the **observation** obstruction in a different direction. Here even an arbitrary polynomial-size predicate of a tuple of answers can receive a common response from a single polynomial-size separator, assuming one exists for all widths. It requires no small stock. This version gives a weaker lower bound as a function of actual print length.

## Two parts of the graph

Take a growing prime $q\ge3$ and the points of projective four-space over the field of $q$ elements. A point is a one-dimensional vector subspace of a five-dimensional space. Put

```math
M=(q^5-1)/(q-1).
```

Choose a colour $b$. We describe a graph on $O(M)$ names, encoded with a fixed colour bit and tags at width $O(\log q)$. Unused names loop. A free proposal is self. There are two disjoint parts.

* **The part containing the source.** Use $M$ plus and $M$ minus names of each colour, and one extra blue plus. Fix a directed edge from each minus to a distinct plus and one from the blue root to the remaining plus. Thus every plus has one input. Use an arbitrary partial matching from plus to minus for the other direction. On a lower graph it covers all minuses, leaves a single plus of colour $b$ unmatched, and has at least $\lceil M/4\rceil$ pairs whose two names are of colour $b$. On an upper graph delete $q$ of these pairs.
* **Point names.** For each point and each colour reserve a separate directed edge on two fresh names of that colour. Keep it just for points of colour $b$ lying in the chosen vector subspace. When absent loop both names. A lower graph uses a three-dimensional subspace. An upper graph uses a four-dimensional subspace containing it.

Take fixed tags so the root is all zeros, the fixed edges are independent of $b$ and every point name identifies its point and end. The answers are exactly the uncovered core names and the ends of the retained point edges. Both levels have only colour $b$. There is no other answer at a root, a loop, or a matched name.

The bit is hidden even on the lower level. Start with **no** core pairs fixed and whenever an unassigned core name is queried match it to a fresh opposite-shore name of the same colour. Return inactive point records. After fewer than $M/8$ core observations there is room to finish with the single free plus of either colour. For blue, finish within both colours. For red, one blue plus must use a red minus and then the remaining allocations are within colours. Both completions meet the density condition. Each inactive point query forbids at most a fraction $(q^3-1)/(q^5-1)$ of three-spaces for its colour, by symmetry and counting points. Thus fewer than the smaller of $M/8$ and $(q^5-1)/(q^3-1)$ total whole-record probes are compatible with both bits. In the lower bound below one may learn $b$ immediately.

## Common rule for all Boolean labels

Two three-spaces meet in at least one point since $3+3\gt5$. For every plane, take just the tail names of its active point edges. On these names evaluate the given Boolean predicate. For a predicate of a finite tuple from the same graph, repeat that tail in every position. Two planes have a common such tuple, so all these sets of bits have a common element. Choose zero if possible. Every upper space contains a plane. This rule depends only on $q,b$ and the predicate. It does not use any orientation agreement of the actual separator when the labels are mixed.

## Random extension

For fixed $b$, take the uniform admissible lower core matching and an independent uniform three-space $V$. Delete $q$ uniformly sampled eligible core pairs without replacement. Extend $V$ to a uniform containing four-space $W$, independently. In the two parts we have the following bounds.

1. Given the lower graph, a particular core name changes its record with probability at most $4q/M$. For any point outside $V$, the probability of entering $W$ is $1/(q+1)$. Indeed $W/V$ is a uniform line in a two-dimensional quotient, and only one line contains the nonzero image of that point. Both bounds are at most $1/q$.
2. Given the upper graph, each free plus of the core was the original hole with probability $1/(q+1)$. There are $q+1$ such pluses and $q$ free minuses, all of colour $b$. Choose the original hole and any bijection from the other free pluses to the free minuses. Each result is an admissible preimage and has the same number of eligible pairs, namely the current number plus $q$. Thus the probability of the specified deletion is the same for each preimage. No new free minus was an old hole. Given $W$, the three-space is uniform inside it. A point of $W$ lies in it with probability $(q^3-1)/(q^4-1)\lt1/q$.

In particular the two conditional bounds apply to **different** directions of the random comparison. Consider any deterministic family of accepting-name tests, with at least one accepted on every lower graph and at most $R$ accepted on every upper graph. Every acceptance reports a genuine answer of its graph. Allow the whole common rule above and up to $D$ other record probes per test, charging all setup, label selection, role and output costs. The candidate name may determine any queries and computation. No graph-dependent advice is free.

Choose one accepting name as a function of the lower graph. By the first bound the transcript still applies on the upper graph with probability at least $1-D/q$. If so, an upper accepting name reports a lower answer. By the second bound, conditioning now on the upper graph, the probability of this event is at most $R/q$ by the union bound. Thus

```math
D+R\ge q .
\qquad (7)
```

Taking unmatched names in the fixed bank as the test gives (7) regardless of all the new partners. We used no relation between the matchings chosen on different graphs. In a whole-pointer model this forces exponentially many probes in the raw address width at logarithmic residual cap. The common label rule here is an abstract observation on a graph with $O(M)$ entries. It is not a claim about separators of all graphs relative to an oracle.

## Actual locality-two prints

Represent the raw records by one-hot row indicators and binary output fields. For each possible row and each output bit use a gate with value $u\land c$ where $u$ is the test that this row is selected and $c$ the stored bit. Use OR trees to assemble the proposals. These take $O(M\log q)$ gates and a fixed template with the first bit already the colour. Use the ordered compilation in [the print proof](prints.md#preserving-the-answer-names-at-locality-two). Here each variable gate can directly use the original guarded rows in Section 2 of [the ordered projection](../bit-map-cost/transfer.md) by putting the row indicator in the **second** argument and ignoring the first. Both guarded values vanish at a zero indicator. Every other input-dependent field in the long and short traces is a fixed function of records at the raw vertex and its two proposal neighbours. This follows because the long trace makes just these three evaluations and the blank array in the principal state has only zero indicators. The following properties carry over to the printed graph.

* Each printed bit depends on at most one raw record. Size is $m=O(M\log q)$ and $N=O(M\log^2 q)$, with padding to this order allowed.
* A compiled answer projects by fixed positions to a raw one. The entire compiled name of an active point endpoint is independent of the other records. Both of its raw neighbours belong to the same point or are self. Therefore one can use these **whole compiled names** in the common rule. An old role test at any compiled word needs only a constant number of raw records, by projection and recomputation of the canonical name.
* Thus (7) applies to charged print-bit and role probes with the indicated conversion. In particular it gives an order $(N/\log^2 N)^{1/4}$ bound for small $R$. Reading the entire print is available at polynomial price and can bypass this obstruction.

Finally the common rule on these prints has a polynomial realization. Use the [tagged call layout](gates.md#which-separator-calls-this-rules-out) but store the full predicate and tuple format in the tag. Every field and any padding is charged. For any fixed polynomial bound on query descriptions allow all descriptions up to that bound at each width. One may pad the target width to a strictly increasing polynomial function of $q$ and the bound. Check the original template, including all records and the two permitted levels. The core tests, count and density checks can be performed by scans. For the upper core check the uncovered counts, colours and density after putting back $q$ same-colour pairs. Verify the point pattern, for example by enumerating all triples or quadruples of independent vectors. These and enumeration of their spans cost polynomial time in $q$, hence in the explicit length. The bit $b$ is obtained from the retained points.

Verify the labelled layout by regeneration. On a match evaluate the supplied predicate on the repeated compiled tails for every three-space to implement the common rule. There are at most $q^{15}$ generating triples to try. This is polynomial even allowing a polynomial-size tuple predicate. On all other prints use the assumed separator, charging its gates as well. Recognition, evaluation and selection cost polynomial size. The chosen bit is attained, so agreement is preserved. This gives **one** legal completion over the entire marked range for both colours, including labels chosen adaptively. The transcript proof counts information available outside that call. Inspecting intermediate values of its implementation, freely using the input as part of the predicate, or sending arbitrary new graphs instead would require separate accounting.
