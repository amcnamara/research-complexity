# A fixed schedule of linear length suffices

Use the [triple model](pools.md). With $`L=n^2`$ tests, one can achieve

```math
q\le\frac{3n-4\log_2 n+O(1)}{\log_2(8/7)}.
```

The leading coefficient lies between $15.5726$ and $15.5727$, as checked by [constants.py](constants.py). This is a sufficiency bound for arbitrary fixed Boolean functions and unbounded computation. The random choices below establish existence of a deterministic table. There is no randomness in the decoder or assumption on how an endpoint is selected.

## A matching of possible sets

Partition the $N=2^n$ names into $M=\lceil N/s\rceil$ classes of size at most $s$. A hidden triple becomes a set of one, two or three classes, with multiplicity ignored. Each question assigns a bit independently and uniformly to each class and uses that value on all its names. The rows of the table are independent.

For a fixed reply string $y$, a class set is possible if every reply occurs somewhere in that set on its own row. This is necessary even with repeated questions. For any $t$ pairwise disjoint nonempty class sets of size at most three, the chance that all $t$ are possible at this particular $y$ is at most $`(7/8)^{qt}`$. Each set and row has probability at least $1/8$ of being constant opposite to the required reply. Disjointness and the independent rows give the product. The total number of candidate sets is at most $M^3$, by writing each as a sorted triple with a repeated final entry if necessary. Thus the expected number of such unordered matchings over all strings is at most

```math
\frac{M^{3t}}{t!}\,2^q(7/8)^{qt}.
```

If this is below one, fix a table with no such matching. For every $y$, take a maximal collection of pairwise disjoint possible sets. Break ties in some fixed order. Its union has at most $3(t-1)$ classes and intersects every possible set by maximality. Thus the list of all names in that union hits the original triple. The condition on verification is $`3s(t-1)\le L`$. This uses arbitrary offline computation on the table and reply string. It makes no claim of a small circuit for finding such a collection.

## The stated length

For $n\ge5$ take $`s=\lfloor n/3\rfloor`$ and $t=n+1$. The verification condition holds. Writing $`\beta=\log_2(8/7)`$, choose

```math
q=\left\lfloor\frac{3t\log_2 M-\log_2(t!)}{t\beta-1}\right\rfloor+1.
```

The denominator is positive and the expectation is strictly below one. Since $`\log_2 M=n-\log_2 n+O(1)`$ and $`\log_2(t!)=t\log_2 t+O(t)`$ by summing logarithms and comparing with the integral, this gives the claimed bound. For $n\le4$ the allowed tests suffice alone whenever there is a triple.

## What changes with very few tests

At least three tests are necessary for $N\ge5$, regardless of the number of calls. This is the binary case with three secrets of the majority observation of Chung, Graham and Leighton, [p. 23](https://fanchung.ucsd.edu/ron/papers/01_06_guessing_long.pdf#page=23). The [five-name majority example](pools.md#controls-for-witness-consistency) gives the deduction even for interleaved tests. Three tests also suffice with linearly many fixed calls, without the preceding coefficient. For each pair of disjoint triples, a random unbiased question is constant on each with opposite values with probability $1/32$. There are fewer than $N^6$ pairs. Hence any integer $`q\gt 6n/\log_2(32/31)`$ suffices to ensure existence of a table separating every such pair. On every genuine transcript the possible triples then intersect pairwise, so one possible triple itself is a hitting list of length three. Asking for a single candidate with no further attempts would fail.

This last construction uses the standard separation criterion for [*Guessing Secrets*](https://fanchung.ucsd.edu/ron/papers/01_06_guessing_long.pdf#page=3). The [earlier gate comparison](https://github.com/amcnamara/research-complexity/blob/424c4b7d9ae7bacd2ad66410c5ddf25f6c81867b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-prefixes/unrestricted.md) already uses separation and list decoding for a polynomial-cost implementation with eleven tests. The matching bound here exploits many allowed tests and prices only the number of Boolean reports. In particular neither the arbitrary table nor processing all possible class sets has been implemented as a polynomial-cost operation.
