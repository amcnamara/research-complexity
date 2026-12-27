# Can two short intervals deliver the three strip names?

**Candidate result for [reuse](../../../../../OBLIGATIONS.md).** In choice A of the [strip construction](https://github.com/amcnamara/research-complexity/blob/f2bc521f70609f0db70109a71dcee2fe66ff4b81/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-beat-planes/proof.md), even an arbitrary joint encoding into $`O(h)`$ bits cannot supply all three original exclusion indices on a positive average fraction of triple intersections with two intervals of length $`o(h)`$. The second read may depend on the first. The average is over a uniform independent word, the public randomness conditional on A and a uniform triple intersection in the resulting geometry.

Three such intervals suffice by storing the fields separately. This settles an access question about **those indices**. The original reader only needs to answer the request. A different choice of exclusions, a representation of the union or a direct report could avoid index recovery. The optimal two-interval rate between the [one-interval bound](one_interval.md) and the three-interval example remains open.

## Experiment

Take growing primes $D$, $`h=D^3`$, base points $`v=(x,y)\in\mathbb F_D^2`$ and heights $`z\in\mathbb F_D`$. Each of the $h$ rows receives an independent uniform letter from $`[h]`$. Translate the base uniformly and take
```math
w_1=y-x,\qquad w_2=-2(y-2x),\qquad w_3=y-3x,\qquad
M=\lfloor 0.05822D/2\rfloor .
```
Each label $`(j,r)`$ with $`-M\le r\le M`$ denotes the strip $`w_j=r`$ at all heights. There are $`m=3(2M+1)`$ labels. Write $`k(v)`$ for the number incident at $v$ and $`G=\{v:k(v)=3\}`$. The coordinates sum to zero and any two determine the base point. Hence each label occurs in at most $D$ triples, each pair of distinct labels in at most one, and
```math
|G|=\sum_{r=-M}^M(2M+1-|r|)=3M^2+3M+1=\Theta(D^2).
```

Set $`s=5/6`$, $`J=\log_2(1/s)`$ and $`\ell=\lceil D^2J+3\log_2 h\rceil`$. For each strip the public tape gives $`2^\ell`$ independent candidates, independently across strips. Each candidate excludes each letter independently with probability $`1-s`$. Its name is its index. Use the first candidate excluding none of the strip's letters, defaulting to zero on failure.

Before demand, encode the word using the tape into at most $`Ch`$ bits for fixed $C$. Pad to a fixed address space, including any length information. At a query $`v\in G`$, retrieve the three chosen names with only the tape, the query, a fixed arbitrary table independent of the word, and at most two reads of contiguous intervals each of length at most $`u=o(h)`$. The observer gets no addressed letters. Computation is free. Couple all queries to the same array and fix the random tapes, including any independent retrieval coins for each possible query. This preserves each marginal success probability.

## Counting the names revealed by any collection of reads

Let $`C_v`$ be the letters permitted by all incident names. Call the experiment good when all searches succeed and $`|C_v|\le s^{k(v)}h+4D^2`$ everywhere. For every fixed word each search fails with probability at most $`\exp(-h^3)`$. Conditional on search success the first successful candidate has its original law conditioned on avoiding the required letters. At most $`3D^2`$ letters per point have forced entries and the other indicators of permission remain independent with mean $`s^{k(v)}`$. Hoeffding's bound and a union bound give failure probability at most $`m\exp(-h^3)+D^2\exp(-2D)`$ in total.

Now fix the tape, **without conditioning the word on goodness**. Any particular tuple of $m$ names has joint probability with goodness bounded by
```math
\prod_v (s^{k(v)}+4/D)^D
 \le 2^{-JmD^2+O(D^2)}
 = 2^{-m\ell+O(D^2+D\log h)} .
```
Indeed, an oversized alphabet rules out the tuple on goodness. Otherwise the tuple fixes the permitted alphabet at each point and all $D$ heights there must comply. Use $`\sum_v D k(v)=mD^2`$ and $`s^{k(v)}\ge s^3`$. This count allows repeated letters and correlations among the chosen names.

Partition storage into cells of width $`\max(1,u)`$ bits for an integral read bound. Take windows of two consecutive cells, padding the last one. Each read is inside one window. Their total length counts overlaps and is $`O(h)`$, with maximum $`o(h)`$. Record one success bit and two window identities per triple query, duplicating a window or using a dummy for missing reads. This trace costs $`O(D^2\log h)`$ bits. Given the tape and the indicated windows we can replay a successful query, computing its exact second address from the first reply.

For a subset $S$ of windows used in the trace, let $`b(S)`$ be their total length and $`R(S)`$ the number of distinct strip labels in successful triples with both windows in $S$. Except on an event of probability $`o(1)`$, goodness holds and **simultaneously** for every such subset
```math
R(S)\ell\le b(S)+E,\qquad E=\lceil D^{5/2}\rceil . \qquad (1)
```
For a fixed trace and subset there are at most $`2^{b(S)+(m-R(S))\ell}`$ possible tuples, by replaying the covered successes and supplying the missing names. Multiply by the fixed-tuple bound on goodness. For violations of (1) this costs at most $`2^{-E+O(D^2+D\log h)}`$ per trace and subset. Only $`2|G|`$ window occurrences are named, so the union over traces and subsets costs a factor $`2^{O(D^2\log h)}`$. The bound holds uniformly in the tape for good violations. Average and add the unconditional failure probability.

## Two windows cannot serve many triples

Fix a trace satisfying (1). For each label form a graph on the used windows with an edge for each successful triple containing that label, joining its two read windows. Loops are allowed. Select windows independently with fixed probability $`0<\epsilon<1`$. By (1) the expected number of labels revealed is $`O(\epsilon D)+o(D)`$. A label with $`K=\lceil\epsilon^{-2}\rceil`$ vertex-disjoint edges is revealed with probability at least $`1-(1-\epsilon^2)^K>1/2`$. Dropping all triples touching any such label loses at most $`O(\epsilon D^2)+o(D^2)`$ successes by the degree bound.

For each remaining label list the endpoints of a maximal matching. This gives at most $`2K`$ windows meeting all its edges. Each remaining successful triple has three distinct labels and at most two read windows. Two labels must list the same read window. Let $`n_i`$ count labels listing window $i$, so $`\sum_i n_i\le2Km`$. For fixed $`\delta>0`$ call windows with $`n_i>\delta D`$ heavy and write $H$ for their set. The number of triples with no heavy read is at most
```math
\sum_{i\notin H}\binom{n_i}{2}\le K m\delta D ,
```
since each pair of labels identifies at most one triple.

There are only $`O(K/\delta)`$ heavy windows, hence $`b(H)=o(h)`$. Every other remaining triple needs at most one window outside $H$. **Batch those windows before charging the error in (1).** For fixed $`0<\lambda<1`$ pack them greedily into batches of length at most $`\lambda h`$. Eventually each window has length below $`\lambda h/2`$, so there are $`O(1/\lambda)`$ batches. Include one empty batch if necessary. Assign a triple to the batch of its outside window, or the first batch if both reads are heavy. For each batch $B$ all assigned labels occur among
```math
R(H\cup B)\le \frac{b(H)+\lambda h+E}{\ell}
 \le \lambda D/J+o(D).
```
Pair uniqueness bounds the assigned triples by the square of this quantity. Summed over batches this is $`O(\lambda D^2)+o(D^2)`$. Thus the limiting upper fraction of successes is $`O(\epsilon+K\delta+\lambda)`$. Send $`\lambda,\delta`$ to zero at fixed $`\epsilon`$, then $`\epsilon`$ to zero. The exceptional traces contribute a vanishing fraction in expectation.

## Decision and checks

For the original mixture $`p=0.05822`$, $`t=0.40017`$ and $`c=3p^2/4`$. Counting every vertical in choice B and the union of strips in A gives limiting designated coverage $`1-t(1-3p+3p^2-c)=0.666671784130087`$. Requiring all three names at triple points reduces the average certified coverage to at most $`1-t(1-3p+3p^2)=0.665654481440116<2/3`$, even granting all other designated successes. This calculation does not bound accidental correct answers. Direct the next test toward answering the joint demand under two reads, leaving the supplier representation free.

[Finite checks](strip_reads.py) verify both exact fractions, the incidence counts for radii zero through 31, and the matching, pair and batching steps for 7,560 small traces including loops. The asymptotic proof is by hand. Independent verification and priority are open. The argument concerns the local reuse model only and gives no class separation.
