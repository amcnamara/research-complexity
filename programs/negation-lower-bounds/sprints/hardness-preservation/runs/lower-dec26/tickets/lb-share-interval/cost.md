# Physical cost after compressing the tree

For these particular observations, if an increasing table exists at a length, one exists with $`O(n^2)`$ binary positive gates and no NOT gates. This applies to the whole conditional construction, the unconditional prefix and the two **active** intervals of [equation (24)](band.md). It applies even if a proposed witness originally uses arbitrarily complex functions of the tree. We allow nonuniform choice of the circuit separately at every length.

Use [the compression criterion](layers.md#1-three-integer-observations). Keep the sizes $`x_{h,i,l}`$ of all cells with $`h+i+l\le V=100w`$ from the table, whether or not their moments are constrained. Replacing each by the same-sized tree initial segment preserves every size and the order. All larger active totals can be set to rejection. The existence implication uses the Kruskal–Katona minimum shadow theorem. The explicit initial segments in the constructions require no minimum theorem.

## Testing one cell from above

Use one bit for each zero, in the same tree order as in the compression. For each nonempty initial segment hardwire its last member as the bit string $b$ of length $r$, of weight $h$. An arbitrary tree word $Y$ contains some member of that segment if and only if
```math
|Y|\ge h,\qquad Y\ge_{\mathrm{lex}} b
\qquad\text{with }1\text{ preceding }0\text{ in the initial segment}. \qquad (28)
```
The comparison means greater or equal as a binary number, with the first bit most significant. Containment implies the comparison by monotonicity. In reverse take the first $h$ ones of $Y$. If they omit the first differing position at which $Y$ has a one and $b$ a zero, the common prefix already had $h$ ones and the chosen word equals $b$. Otherwise the comparison is preserved too. Equality and $`h=0`$ give the same conclusion.

Conjoin (28) with the two graph counts being at least $i$ and $l$ respectively. Take the OR over the cells and the active weight threshold $`V+1`$. At totals through $V$ each term implies rejection by increasingness, and the term of the actual cell covers every rejecting word. The same single circuit therefore realizes all prescribed ranks and all pins in scope.

## Gate ledger

* Precompute all thresholds through $`V+1`$ on the tree, each of the two graph classes, and the active set. The threshold on a prefix is the OR of the old threshold and the last bit AND the old threshold one lower. This costs $`O(nw)`$ gates in total.
* For a binary comparison start the empty suffix at true. At a one of $b$ prepend the corresponding input with AND, at a zero use OR. For every interval of tree positions of length a power of two precompute the OR by joining two halves, costing $`O(r\log r)`$ gates altogether. A nonempty zero run in $b$ uses at most two of these outputs, taking the largest power of two fitting in the run at its two ends. Overlap preserves OR. There are at most $`h+1`$ zero runs, so a comparison costs $`O(h+1)`$ further gates including its threshold tests.
* There are $`O(w^3)`$ triples. Adding their costs, the final OR and all preprocessing gives $`O(w^4+n\log n)=O(n^2)`$. Count each physical binary gate once. Constants, wires and fan-out are free. Hardwired positions and choice of terms are part of the circuit description. No draw of a random rule or free evaluation of a tree branch occurs.

Dualize by exchanging AND with OR and the constants to obtain the acceptance circuit on the original one bits. This implements the complement of rejection on the complemented input with the same gate count and no negation. The ignored suffix uses no gates.

The conclusion concerns matching the measured counts. Value agreement with K3 on each labeled input, the counts for any named tree pin and a lower bound on redesigned K3 circuits are all outside this implication.
