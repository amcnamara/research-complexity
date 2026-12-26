# Simultaneous repair from the traces of isolated witnesses

Here is a positive result for a class of projections, allowing arbitrary changed outputs. In particular it allows a quadratic number of incident pins. The criterion counts the different subsets used by certificates on the edges to be pinned. It need not bound the number of such edges, the number of other blocks that borrow them, or the number of pins set to one.

## Setup

Use the original $`n=\binom v2`$ coordinates, $`k=\lceil v/2\rceil`$, and any positive projection computing the exact OR of $`\Theta(v)`$ disjoint monotone functions $`f_b`$ on their full cube. They reject zero. Assume each needs $`2^{cv}`$ monotone gates for fixed $`c\gt0`$. Charge every binary AND and OR once in an arbitrary DAG, with constants and fan-out free. We may first set all labels outside any linear sized set of owners to zero. Use only the graph that remains.

Each viable $k$-set contains no constant zero. Its term is its set of **physical** variable edges. One can discard any term containing another retained term, since this containment persists under every pinning. Work with a retained family generating the same physical DNF. Assign every term an owner $b$ such that the labels of $b$ on the term already make $`f_b`$ true. Such an owner exists by turning on exactly the labels in the term and using the original identity. This rule applies also to mixed terms with several possible owners.

For each $b$ specify $`H_b`$ of size $`o(v)`$ and mark a set $`P_b`$ of its physical edges. Include at least

* every occurrence avoiding $`H_b`$ and
* every occurrence of a label of $b$ in a retained term assigned to a different owner.

One may mark additional edges. Unmarked occurrences retain their original labels. A retained term assigned to $b$ now has unmarked reads only from $b$.

For each minterm $M$ of $`f_b`$ choose a retained isolated witness $`C_M`$ on that input with every other block off. Its labels are exactly $M$ by minimality, and its assigned owner is $b$. Its **trace** is the set of physical edges $`C_M\cap P_b`$. Here we write $`C_M`$ for the term. Let $`N_b`$ count the distinct traces.

**Theorem.** If $`\log_2 N_b=o(v)`$ uniformly over the retained owners, one can fix all marked positions in the same graph so its output is the exact OR of independent functions $`g_b`$ with

```math
M_{\rm mon}(g_b)\ \ge\ M_{\rm mon}(f_b)/N_b-n-2 .
\qquad (1)
```

Thus all of them need $`2^{cv-o(v)}`$ gates and every remaining read meets the designated set of its output. All constants originally in the projection are untouched. More generally it suffices that the right hand side be exponentially large. If $`\sum_b\log_2 N_b=o(v^2)`$, discard the exceptional owners whose logarithms exceed the square root of the sum. This loses $`o(v)`$ owners. The earlier markings and isolated witnesses of the others still work, since terms with occurrences of discarded owners disappear.

## Why simultaneous choices work

For one trace $S$ give value one to the edges of $S$ and zero to every other edge of $`P_b`$. Define the following two monotone functions of the remaining labels of $b$.

* $`L_{b,S}`$ accepts by the surviving terms assigned to $b$ that never requested a foreign edge.
* $`U_{b,S}`$ accepts by all terms assigned to $b$ surviving its **own** marked pins, dropping every foreign demand.

A term still has to pass every unmarked read of $b$. These functions do not depend on the pins chosen by anyone else. For each $S$, choose **any** monotone function $`D_S`$ between these two bounds. Use $`X`$ for a set of active original labels of $b$, and restrict $X$ to the unmarked alphabet when evaluating $`D_S`$. Write $`\lambda(S)`$ for the distinct original labels of the physical edges in $S$. Then

```math
f_b(X)=\bigvee_S [(\lambda(S)\subseteq X)\land D_S(X)] .
\qquad (2)
```

Indeed a minterm in $X$ supplies its own trace, and its isolated witness passes the lower function. Conversely, a winning upper term with a true guard has all its original **owner** labels present. The way the term was assigned makes that sufficient, even if none of its foreign labels is high. This argument allows a single label to have pinned copies of opposite values as well as unmarked copies.

For each trace separately choose a cheapest monotone circuit anywhere in its interval. By (2) the OR of the guarded circuits costs at most $`N_b(\max_S M_{\rm mon}(D_S)+n+2)`$. Consequently some trace enforces (1) for **every** monotone function in its interval. This minimum over the interval precedes the maximum over traces. Maximizing just the cost of the lower endpoint would give no such guarantee.

Choose one enforcing trace for every owner at once. In the actual pinned graph group the remaining terms by their assigned owner. Their disjunction for $b$ depends only on unmarked labels of $b$, since every foreign read has become a constant. All the isolated lower terms remain available. The other owners' new ones can enable any subset of the additional terms, but never more than the upper function. Thus this is one of the hard functions already priced in (1). It rejects zero since otherwise it is constant. The guards in (2) appear only in the cost proof. There is no new circuitry on native inputs.

By the monotone truth-table bound each hard output has $`\Omega(v)`$ essential labels, and a linear number have $`O(v)`$ labels by the total coordinate count. The resulting groups can also be decomposed by the [minimal-support criterion](https://github.com/amcnamara/research-complexity/blob/6cf1a8d4f8dce8df617f1d23606f57fcee6e16f0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-joint/literal.md). Some component in each group must have exponential monotone cost, since there are at most $n$ components in total and one can OR their circuits.

## Two extensions and a necessary condition for a counterexample

**Counting.** The [isolated-witness bound](https://github.com/amcnamara/research-complexity/blob/4843c98aff0e557a4c2ce10afea5cb360da6ee4e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-density/obstruction.md) already supplies sets $`H_b`$ with subquadratic total size and subquadratic sum of worst exceptional occurrences. The product of the numbers of possible outside traces is therefore at most $`\sum_{i\le o(v^2)}\binom ni=2^{o(v^2)}`$, by identifying a tuple with its union on disjoint physical edges. Discard the $`o(v)`$ owners with oversized sets. It suffices to control just the extra trace information on incident foreign reads. For example a fixed large mandatory list with only $`o(v)`$ omissions per witness on $`O(v)`$ bank wires per owner has subexponentially many traces, even if every other owner borrows every wire.

**Enlarging a trace.** In place of exact traces one may use arbitrary patterns $`S\subseteq P_b`$ such that every minterm $M$ has an isolated witness $C$ with
```math
C\cap P_b\subseteq S,\qquad \lambda(S)\subseteq M .
```
The same proof uses the number of patterns. In particular one can enable all marked copies of a required label together. No small bound on the physical multiplicity is needed.

**Consequence.** For a counterexample preventing every repair one must defeat this criterion on every retained linear subfamily, even after dropping physically redundant terms and choosing the ownership of mixed terms favorably. For any fixed such choices, if linearly many owners admitted fewer than $`2^{cv/2}`$ patterns, we could keep those owners, zero the rest, and apply (1). Thus almost every owner would need exponentially many patterns. In particular if each physical edge is read in terms of only its own assigned owner, the outside trace estimate suffices.

**Earlier control.** In the [two-bank example](https://github.com/amcnamara/research-complexity/blob/6cf1a8d4f8dce8df617f1d23606f57fcee6e16f0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-joint/construction.md) mark the second bank and the dispersed matching. Every isolated witness reads the whole second bank and at most one dispersed pair. So $`N_b\le 1+|E|`$. This explains why those dense mixed contacts allow a common repair even though a subquadratic repair fails there. The argument makes no claim that every family has few traces.
