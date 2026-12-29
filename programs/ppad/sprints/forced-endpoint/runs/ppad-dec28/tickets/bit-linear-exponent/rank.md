# Joint affine predicates with a linear selector budget

Fix a core, a retained catalog tuple from [the printer](printer.md) and one term chosen even after seeing the entire list. Suppose a designated set of hits satisfies the affine predicates, and an early accepting region with the specified budgets can contain no designated hit. Then at most $`3/(16M)`$ of the conditional list are designated hits. The exclusion of early acceptance will be applied only to certified errors remaining after the name estimates.

Use the [parent partition](../bit-fixed-arity-names/partition.md) at `62cb4d100fced7d15f63f8a51d2d73ed7563e3a0` with the following changes. For a nonzero mask on one record's three low name words the probability of vanishing on the linear part of its index map is at most

```math
\pi=(2\tau+48)/z .
```

One nonzero slot must vanish on its independent block of index coordinates. At levels up to one the parent's polynomial root estimate costs at most $`\lceil\ell/g\rceil/z`$. Above these levels, even conditioned on any allowed triple of catalogs, the mask check and probability $`16/r`$ per entry give $`48/z`$. These estimates multiply on at most $G$ distinct prescribed records.

## Partition and charges

Work at fixed selectors, with actual free truth bits and indices as coordinates of the uniform inner cube. As in the parent keep a larger domain where the hidden records' low name words are arbitrary. Keep the index maps on revealed records, the fixed truth bits, the leading zeros and the equations on the path. All choices apart from checking actual losses use only the term, catalog tuple, path and revealed selectors in fixed orders.

At depth below $L$ discard a region missing the affine predicate conjunction. If it lies entirely inside the conjunction, use the assumed exclusion of early accepting hits. Otherwise select a point there violating a predicate and propose that predicate. Take $W$ to be the span on hidden name bits of the linear parts of all retained and proposed forms. Retain all arguments of previously split predicates. Write $W[I]$ for its space supported inside a set $I$ of hidden records. The dimension of $W$ is at most $B$.

1. If some $`1\le |I|\le K`$ has $`\dim W[I]\gt R|I|`$, reveal the first such set in full. Forget the proposal and restart at that depth. This is a heavy reveal.
2. Otherwise, if some nonzero vector of $W$ vanishes on the hidden linear maps and uses fewer than $K$ records, reveal its **whole** support. Call this a sparse loss. Count all records exposed by sparse losses so far. Declare an exception if that tally reaches or crosses $K$, and otherwise restart as above.
3. If there is a loss but no sparse one, declare a dense exception.
4. With no loss use the parent's split. The substituted and unrestricted maps to the joint tuple have identical annihilators of their linear images. Hence their images agree, including after the hidden affine translation which belongs to the unrestricted image. With truth and exposed coordinates held as at the failing point, its tuple is attainable on the actual cube. This uses the retained arguments for all earlier equations. Exclude the failing argument tuple and split by the first differing argument. The at most $w$ disjoint children keep the earlier agreements and this disagreement, using at most $w$ new equations. They have total mass at most $`1-2^{-w}`$ times that of the actual inner region since the excluded fibre has relative codimension at most $w$.

Each restart leaves the actual inner region unchanged. Let $s$ be the retained dimension on hidden names just before proposing a predicate. A split increases it by at most $w$. For a heavy set of $i$ records, the new dimension is at most $`s+w-(Ri+1)`$ by projection. Thus the decrease is at least

```math
Ri+1-w=(R-w+1)i+(w-1)(i-1)\ge (R-w+1)i .
```

A sparse exposure cannot increase dimension. The sum of all heavy sizes is at most $`\lfloor wL/(R-w+1)\rfloor=Z`$. Sparse sizes total less than $2K$ even at the stopping loss. A dense check can charge $K$ fresh records since the prior sparse tally is less than $K$. There are at most $`C=Z+2K`$ records in any such account, and at most $B$ equations. [Ledger.lean](Ledger.lean) proves the amortized dimension bound and total given these transition inequalities and the terminal allowance. In particular the proof uses just one extra dimension per heavy **event** beyond $Ri$.

## Adaptive counting

At a sparse loss all possible supports of size below $K$ are in a union of at most $KB$ records. Take a basis from those sparse vectors for their span. Specify the entire chosen support by its ranks in that ordered union. Each set of size $j$ specified this way supports at most $`2^{Rj}`$ vectors by the absence of a heavy set. For a prescribed support the cost of a loss with that exact support is at most $`(2^R\pi)^j`$.

For precision, write down at most $L$ child numbers and at most $C+1$ other events, giving each event a depth, kind and any sparse support ranks. Heavy sets are determined by the preceding data. Include a final dense loss if present. An upper bound on transcript count is

```math
(L+1)w^L(C+2)\big(3(L+1)(1+KB)^K\big)^{C+1}.
```

Simulate using selectors specified so far, ignoring any silent tests on hidden records. Enforce no heavy set on a loss and require new distinct indices at each exposure. For any concrete history with $j$ prescribed selector values the interpolation weight is $`2^{-ej}`$. Sum over extensions of histories. Heavy sets cost at most one, sparse sets cost the power above since vanishing is required on **each** used record, and in a terminal dense loss take a union over at most $`2^B`$ vectors, testing the first $K$ used records of each. All joint weights use at most $C$ distinct records. This calculation avoids conditioning on success of earlier hidden tests.

Consequently the fraction of selectors with any exceptional path is at most the transcript count times

```math
(2^R\pi)^K+2^B\pi^K .
```

This is $`o(1/M)`$. Indeed $`2^R\pi\le m^{-1/(3\tau)}`$ eventually, the count outside $`w^L`$ is polylogarithmic at fixed parameters, $`w^L 2^B=O_w(m^{a2^w(\log_2 w+w)})`$ and $`K/(3\tau)\gt a(1+2^w(\log_2 w+w))+1`$.

For each remaining selector seed, at depth $L$ the total uniform inner mass is at most $`(1-2^{-w})^L\le1/(16M)`$. There are at most $`w^L`$ affine regions, which adds at most $`w^L\beta_*\le1/(16M)`$ under the printed law. Counting the exceptional selectors as another $`1/(16M)`$ proves the assertion. No analysis of the term is run by the printer.
