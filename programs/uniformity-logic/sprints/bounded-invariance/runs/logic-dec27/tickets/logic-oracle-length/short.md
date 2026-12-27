# Shorter witnesses and a near-linear unary lower bound

All the properties in [the main result](length.md#statement) can hold **simultaneously at one oracle** with the following additions.

* $L$ and its complement have unambiguous oracle tests in time $`O((h+1)^2\log_2(h+2))`$, hence in polynomial time.
* A unary language $V$ and its complement have unambiguous oracle tests in time $`O((k+1)\log_2(k+2))`$ at unary length $k$, yet $`V\notin\mathrm E^A`$.

Here the machines are multitape, with the same charged membership interface as before. The oracle is still recursive. Use the following choice of lengths **from the start** of that construction.

## Change just the raw field length

Let $`\gamma(h)`$ be a nondecreasing positive integer function tending to infinity, bounded by $h+1$, with its unary value obtainable from $`1^h`$ in $`O((h+1)^2)`$ steps. For example take $`\lceil\log_2(h+2)\rceil`$, the bit length of $h+1$. Replace the length of $`y_h`$ by
```math
s(h)=(h+1)^2\gamma(h).
```
The raw lengths $`s(h)+2h+3`$ still increase strictly, and are polynomial in $h$. They fit the common cap on every sufficiently large block even for the linear exponent. As before choose a fresh block satisfying the missing-vector inequality, and now impose $`\gamma(n)\ge4D+3`$. This only rules out a finite prefix. For either type of task,
```math
H(R)+B+R+\lceil\log_2(n+1)\rceil
\lt (4D+3)(n+1)^2\le s(n).
```
Indeed $`H(R)+B\lt S\le2(n+1)^2`$, $`R\le4D(n+1)^2`$ and $`\lceil\log_2(n+1)\rceil\le n`$. This pays for **all** trials including variable-length advice. It replaces the second inequality in (3) of the main proof. Every selected flag and word still has more candidate addresses than the total number of probes. The [storage scheme](summaries.md), the decision trials and the output trials are otherwise unchanged.

With unary copies of $h+1$ and $`\gamma(h)`$ on separate tapes, three nested scans suffice for generating the last field. Traverse and rewind the inner tape for each pair of outer positions, guessing and appending one bit per forward position. All rewinds together cost $`O(s(h))`$. Preparing the fields, writing the header and word, submitting the question and halting are included in this order. Guess one bit per position with no duplicate nondeterministic choices. The unique positive payload certifies either polarity by a final deterministic test. This proves the binary bound $`O(s(h))`$, also for the unary projection $U$ at length $h$.

## The unary bit test

At $`k=h^2+j`$ with $`h=\lfloor\sqrt k\rfloor`$ and $`0\le j\le 2h`$ define $V$ as follows.

* For $j=0$ return the flag $b_h$.
* For $`1\le j\le h`$ return one exactly when $b_h=1$ and the $j$-th bit of $x_h$, counted from the left, is one.
* For $`j\gt h`$ return zero.

This includes $k=0$. The unary input can be consumed in groups of consecutive odd sizes $1,3,5,\ldots$. Keep the current group size in unary, growing it by two and rewinding on every completed group. Count the completed groups and the incomplete final remainder in unary. Full traversals and resets cost a constant times the sum consumed, with at most one additional group of length $2h+1$. Thus $h,j$ cost $`O(k+1)`$ steps. Use the unique positive raw word to verify the required answer, with either polarity. The time is
```math
O(k+1+s(h))=O((k+1)\gamma(\lfloor\sqrt{k}\rfloor)).
```

If $`V\in\mathrm E^A`$, the $h+1$ calls at lengths $`h^2,\ldots,h^2+h`$ would return the complete answer at $h$ in time $`2^{O((h+1)^2)}`$. This includes writing the unary calls and the answer with all leading zeros. It contradicts the output stages. The gap to deterministic linear-exponent time can therefore already occur on the indicated short unary nondeterministic computations.

## Two controls at every oracle

First, any unary nondeterministic $`O(k+1)`$ time test can be decided in deterministic linear-exponent time by enumerating all branch choices, including ordinary oracle access in each simulation. Likewise any binary nondeterministic $`O((h+1)^2)`$ time test permits first-word output in deterministic quadratic-exponent time. Enumerate all $`2^h`$ words in order and all branches, stopping on the first success. Neither conclusion needs unambiguity. Thus the unbounded multiplier in each test cannot simply be replaced by a constant.

Second, for **any** binary $`\mathrm{NE}^A`$ language with at most one accepted word per length, the corresponding unary bit language belongs to $`\mathrm{NE}^A`$. Guess an accepted $h$-bit word and verify the indicated bit or presence. The at-most-one condition makes the bits consistent. Consequently a collapse of every unary $`\mathrm{NE}^A`$ decision to $`\mathrm E^A`$ would supply the quadratic-exponent output algorithm in this case. Our simultaneous unary separation is necessary for the particular type of binary example used here.
