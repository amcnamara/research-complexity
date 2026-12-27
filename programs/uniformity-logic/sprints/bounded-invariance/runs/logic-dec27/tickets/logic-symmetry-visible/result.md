# Ordered disagreements with one fixed visible order

**Yes for one varying successor and for any fixed finite list of further successors.** The count on $`[n]`$ is computable in binary by one deterministic algorithm, in polynomial bit time on unary $n$ per fixed sentence. This is a candidate under symmetry, pending independent review.

The visible relations are the natural strict order and its own immediate directed successor $J$. In addition let $`\theta`$ have equality, two reusable variable names, integer counting thresholds fixed in the description, ordinary unary and binary predicates, and $`k\ge1`$ independent directed successors of linear orders on the same nonempty carrier. We call the latter successors foreign. There is no comparison for any foreign traversal.

A base $B$ consists of one labelled ordinary table and a choice of $`S_2,\ldots,S_k`$. Let $`a_B`$ be the number of first foreign traversals making the sentence true on $B$. The output counts ordered tuples $`(B,T,V)`$ in which replacing just the first foreign traversal $T$ by $V$ changes the answer. Thus it is

```math
 D_\theta(n)=2\sum_B a_B(n!-a_B).
```

A single point gives zero, as does an empty carrier if allowed. The count is at exactly the given size. There is no input order to guess in the output and no multiplicity for exchanging adjacent ranks.

## Joint count before aggregation

Use two different first-successor names $`T,V`$ in one sentence

```math
 \Phi=\theta(\prec,J,T,S_2,\ldots,S_k)\mathbin{\oplus}\theta(\prec,J,V,S_2,\ldots,S_k),
```

where $`\oplus`$ is Boolean exclusive or and all ordinary names are shared. The two evaluations have the same $`\prec,J`$. Each intended model with the natural visible order is exactly one requested tuple. Already $`k=1`$ requires two foreign tables in this formula. Even coincident or reversed edges are tested using the same facts on the underlying pair.

The [transfer decision](transfer.md) adopts the previous-point test in [SYNTH's ordered scan](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/counts.md) and combines it with the [earlier signed counting method](https://github.com/amcnamara/research-complexity/blob/88062acbc222962832b00c4aa91fa92ba4283fd3/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-pairs/tables.md). SYNTH's product for isomorphic common inputs requires equal true counts across bases. The [two-base example](controls.md#two-bases-and-the-single-count-product) gives $504$ ordered pairs, while using the average single count gives $540$. We therefore count $`\Phi`$ directly. [Kuang et al., Corollary 4.3](https://arxiv.org/pdf/2508.11515v1#page=18) and [Tóth et al., Corollary 4](https://arxiv.org/pdf/2608.10877v1#page=36) cover one foreign successor per counted structure. The extra visible offsets of the second result do not give two independent foreign choices.

## Count actual tables

It suffices to count any such sentence $`\Phi`$ with $s$ foreign successors, here $`s=k+1`$. The following construction gives that stronger result.

1. **Use unique truth values.** Reduce quantification by Boolean operations to lower thresholds $`\exists^{\ge h}`$ with $`h\ge1`$. A quantified occurrence leaves at most one free name. Store a unary truth bit for each occurrence, taking the remaining name as a dummy for closed occurrences. Replace each quantified part of a matrix by the corresponding bit at its own free argument, respecting rebinding. This gives quantifier-free pair tests. For every occurrence count the satisfying assignments of the bound name at each fixed vertex, capping at the threshold. Initialize with the diagonal. Each time an unordered pair is exposed, use its complete facts in both directions and update the two vertices. Only at completion require the bit to equal the test that the cap has been reached, and check the top Boolean result. Induction on occurrences gives a unique consistent expansion of every table, constant in each dummy argument. No selection of witnesses is counted.
2. **Allow local foreign arcs.** For each foreign symbol forbid loops, bound indegree and outdegree by one and at completion require exactly one vertex with no predecessor. This gives one path, possibly a singleton, and disjoint directed cycles. Indeed, the source path cannot revisit a point. Its complement supplies all its own predecessors, exhausting outgoing capacity. Mark any subset of the arcs, with a separate choice per symbol and direction, and at completion require equal marked indegree and outdegree at each vertex for each symbol. Thus each marking picks whole cycles independently and no path arcs.
3. **Use a sign computable on partial tables.** For each marked arc concatenate two tokens, tail then head, identifying the vertex, symbol and direction. Sort by numeric label, symbol and then direction, with outgoing first. Multiply the sign of this sorting permutation by minus one per marked arc. At balance this equals minus one per marked cycle. To see it, arrange the two-token blocks by tail and symbol. Changing all heads to the tails would give the sorted word. The actual incoming tokens are permuted by the marked permutations, one per symbol. A cycle of length $l$ contributes $`(-1)^{l-1}`$ from that permutation and $`(-1)^l`$ from its arcs. Hence the sum over markings kills any table with a cycle and gives one on genuine paths. This adapts [simultaneous cycle cancellation](https://arxiv.org/pdf/2610.19943v1#page=10) to actual ordinary completions. The visible order and $J$ receive no marks.
4. **Sum over visible orders internally.** Lookup by sorting partial records can fail for a fixed comparison. A vertex with an earlier point in the order cannot just trade labels with the minimum. Instead sum over all old visible orders, recording the maximum with one flag. Append a greatest vertex, using that flag to expose exactly its visible predecessor edge. The [prefix recurrence](prefix.md) proves that two groups of old records remain interchangeable with a sign. It specifies which coefficient to use at every pair, how to sum over the old flag when the maximum changes, and why the flag contributes no choices at the end.
5. **Normalize once.** All balanced terminal records have even token counts, so their labelled multiplicity is the ordinary multinomial. Ranking the visible order transports the entire ordinary table and all foreign successors simultaneously. Exactly $`n!`$ labelled visible orders give equal total counts. Divide the final all-orders answer by $`n!`$. The flag, truth bits and markings leave no extra factor. This argument relies on summing over the ordinary interpretations. It is not an algorithm for an externally prescribed binary table.

## Bit cost and scope

With $u$ unary and $b$ binary ordinary predicates, $q$ threshold occurrences of bounds $`h_i`$ and $s$ foreign successors, a bound for the record alphabet size $r$ is

```math
 r\le 2^{1+u+b+q}3^{2s}\prod_{i=1}^q(h_i+1).
```

The extra bit identifies the maximum. The three states for a foreign direction are absent, unmarked and marked. A pair diagram has at most $`2^{2b}3^{2s}`$ choices. The visible data are forced. All alphabets and rules are effectively produced once from the sentence.

Two histograms and one separate vertex give at most $`r(n+1)^{2r}`$ stored coefficients at any of $`O((n+1)^2)`$ stages. Each pair update enumerates at most $`r^2`$ predecessor record pairs times the diagram bound. Each maximum change sums at most $n$ signed lookups. Constructing and sorting explicit words and computing the sign are polynomial in $n$ per description. Even scanning the preceding table for each lookup yields a bit bound $`O_\theta((n+1)^{4r+c})`$ for an absolute overhead exponent $c$, including the arithmetic below.

Each partial coefficient is bounded in magnitude by the number of partial histories, at most $`n!\,C_\theta^{n^2+n}`$ with an effective constant $`C_\theta\ge2`$. This counts orders, pair facts, marks and vertex choices. Products by multinomials, running sums and the final exact division therefore require only $`O_\theta((n+1)^2)`$ bits. Signed addition, multiplication, factorials and integer division all have polynomial bit cost. Preprocessing contributes only a sentence-dependent constant. No common polynomial degree across descriptions is asserted.

The same reasoning permits symmetric rational weights, one true and one false weight per predicate. Apply each atom factor once at exposure, including false and diagonal facts. A shared fact receives one weight even when read by both copies. Use no weight for bookkeeping. Scale by a common positive denominator per predicate and remove its power for the number of ground atoms at the end. For weight lengths at most $L$ the bit bound becomes $`O_\theta((n+1)^2(1+L))`$. The [comparison note](transfer.md#strictness-and-fixed-offsets) explains optional fixed visible offsets. Global cardinality tests on predicate sizes can use one more counter up to $`n^2`$ per tested predicate without changing the per-description polynomial conclusion.

[Finite and formal checks](controls.md) include a case where omitting the flag sign gives an incorrect **integer** even after division by the number of orders. The next review should try to break the signed relabelling of histories and the change of maximum with repeated records. Positivity decides exact disagreement and iteration gives inclusive inspection in this fragment. This gives no global decision over unbounded sizes, count of bases admitting some disagreement, or algorithm for general ordered programs.
