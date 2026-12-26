# The required positives and the excluded tests cannot be separated cheaply

This proves the lower bound in the [explicit counterexample](explicit.md). Use its parameters and fix the selector at $`(0,1)`$. Consider two distributions on the remaining bits.

* Under $+$, choose one vertex independently and uniformly in each class and take the complete clique on these vertices. Independently take a uniform set of $d$ distinct marker positions with one independent uniform value at each. Set all other bits to zero.
* Under $-$, use $`Y_p`$ for a uniformly random polynomial of degree less than $d$.

A circuit subject to the sandwich must be one on the first support and zero on the second. We prove that every positive circuit doing this has more than $`q^{r/20}`$ gates. No other input values will be used in this proof.

## Records and closure

Use the records, weights and hit events of the [moment lemma](moment.md). Only records of size at most $r$ are retained. On $+$, a hit means all vertices and marker labels in the record were selected. On $-$, it means distinct colors and agreement with all specified marker values. On either test, a record hitting implies every subset hits. The probability under $+$ of a hit on a record with $a$ vertices and $b$ marker labels is at most

```math
 k^{-a} \left(\frac{d}{Nq}\right)^b.
```

Indeed a uniform $d$-set includes any prescribed $b$ positions with probability at most $`(d/N)^b`$. Under $-$, even a single record has hit probability at least $`q^{-b}/2`$, as in the moment lemma with empty core.

Represent a gate by a family of records, evaluated by the OR of their hit events. Keep only inclusion-minimal records. Close a family by adding a record $C$ whenever it has no subset already present and the current family hits with probability at least $`1-\epsilon`$ conditional on $C$ hitting under $-$, where $`\epsilon=q^{-12r}`$. Delete strict supersets after each addition. Continue until no such addition is possible. This increases the represented event on both tests, adding at most $`\epsilon`$ negative probability per step. The upward hull of the family in record inclusion grows strictly. There are at most $`q^{3r}`$ records for large $q$, by counting lists from at most $`q^2+q`$ atoms. Thus a closure at one gate gains at most $`q^{-9r}`$ negative probability.

## Why closed families are small, also above a fixed intersection

For any closed family, any record $C$ and any $a,b$ with $`a+b\le r`$, the number of minimal members containing $C$ with precisely $a$ more vertices and $b$ more marker labels is at most

```math
 s^a t^b,\qquad s=q^{1/8},\quad t=q^{9/8}. \qquad (2)
```

Prove this simultaneously over all $C$ by induction on $`a+b`$. At zero there is at most one. If a larger count violates (2), choose uniformly from those members and delete $C$. For any nonempty additional record $E$ the probability that the remainder contains $E$ is at most $`1/w(E)`$. Indeed incompatible or too large requests are impossible. Otherwise the numerator is bounded by the induction hypothesis above $`C\cup E`$, and the denominator exceeds (2). All remainders are disjoint from the core points by legality and none is empty. The moment lemma implies the original family hits with conditional probability at least $`1-\epsilon`$ given a core hit. Closure forces a member contained in $C$, contradicting minimality of any counted extension. This proves (2).

## Passing through a gate

An edge leaf starts with its two endpoints as a record, and a marker leaf with its one label. These are exact on both distributions before closure. Use the empty family for zero and the family containing the empty record for one. At OR take the union. At AND take pairwise unions of records from the two child families, dropping illegal unions and those of size above $r$. Minimize and close at each node.

On $-$, an AND union that hits implies both constituents hit. Extra color collisions between the two parts can only lose hits. On $+$, if both records hit then their union is legal and hits. Hence the only possible local loss on $+$ is from the size cutoff at AND. The only possible gain on $-$ is from closure.

For a pair of minimal child records $T,U$ with a legal union write $`a,b`$ for the counts in $T$ and $`c,e`$ for the counts in $`U\setminus T`$. There are at most $`s^a t^b`$ choices of $T$. Specify $`U\cap T`$ by a subset of $T$ in at most $`2^r`$ ways. Apply (2) to the second child above that subset to get at most $`s^c t^e`$ choices of $U$. This uses the **new** marker count even when many labels are shared. By the positive hit estimate the probability cost for this quadruple is at most

```math
 2^r(s/k)^{a+c}\left(\frac{td}{Nq}\right)^{b+e}.
```

Both ratios are at most $`q^{-1/6}`$ eventually, since $`k=\lfloor q^{1/3}\rfloor`$, $`d=O(q^{2/1000})`$ and $`N=q-k^2`$. Sum over the at most $`(r+1)^4`$ quadruples of total above $r$. The local loss on $+$ is at most $`(r+1)^4 2^r q^{-r/6}\le q^{-r/8}`$ for sufficiently large $q$.

## Counting each shared gate once

Suppose the circuit has at most $`q^{r/20}`$ gates. Merge repeated leaves to get at most $`2q^{r/20}`$ total nodes for sufficiently large $q$. Outside the union of the local loss events on $+$, induction in topological order shows every truly accepting node has a hitting family. Thus the output family hits with probability at least $`1-2q^{r/20-r/8}\gt0`$. It is nonempty.

Outside the union of the local gain events on $-$, the reverse implication holds at every node. The output family therefore hits with probability at most $`2q^{r/20-9r}\lt q^{-r}/2`$. Even one record contradicts this by the negative hit estimate. This proves the separator lower bound, with no depth charge or multiplicative factor for fan-out.

The closure and count follow the strategy of the [restricted Hall check](https://github.com/amcnamara/research-complexity/blob/1f7b76a7351b3f6d2237da83da9786727c558f1d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-hall/review.md#closure-and-the-gate-count). That check concerns permutation complements. Here we work directly with clique and marker records. The two different costs in (2) and the conditional hit estimate under common polynomial evaluations are needed because the additional inputs can reveal the excluded graph to a circuit.
