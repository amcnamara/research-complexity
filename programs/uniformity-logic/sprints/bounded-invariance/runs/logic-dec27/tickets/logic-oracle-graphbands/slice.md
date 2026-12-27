# Two questions to one sentence suffice

Fix $`d\ge1`$. For the [ordinary graph problem](graphbands.md) there is a particular effectively constructible sentence $`\Theta_d`$ such that the following are equivalent.

1. A single deterministic inspector works in polynomial time per sentence.
2. Every fixed sentence has some polynomial-time unary decision algorithm, without any selection procedure.
3. The unary decision problem for $`\Theta_d`$ is in $`\mathrm P`$.
4. The ordinary indexed first-word assertion $`P_d`$ holds.

The [prescribed-size minority comparison](https://github.com/amcnamara/research-complexity/blob/87f1db8bf0b914aab37c79a0bba67e709e592126/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-prescribed/classes.md#one-sentence-suffices) used one universal language to obtain a slice criterion for a [different counting threshold](https://github.com/amcnamara/research-complexity/blob/87f1db8bf0b914aab37c79a0bba67e709e592126/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-prescribed/tail.md). Here two nonadaptive queries to one fixed sentence suffice. This also gives a direct test of the uniformity in the main proof.

The first condition implies the second, which implies the third. The [two reductions](graphbands.md) identify the first and fourth. To go from the third to the first we only need distances to a cut.

## A cut inside or just after the interval

For a query $`(\theta,1^N)`$ with $N$ positive put

```math
 h=h(N),\quad a=2^{h-1},\quad m=h^d,\quad
 b=\lceil a/m\rceil,\quad r=N+\lfloor N/m\rfloor .
```

As $`a\le N\lt 2a\le 2bm`$, the interval has at least $b$ and at most $2b$ points. Put

```math
 t=\lfloor(N-a)/b\rfloor,\qquad q=a+(t+1)b.
```

Thus $`0\le t\lt m`$ and $`N\lt q\le N+b\le r+1`$. The left part $[N,q)$ is nonempty. The right part $[q,r]$ may be empty. Both questions can be prepared before reading any replies.

## Compile just once

Use the [same length allocation and graph verifier](graphbands.md#a-single-relation-handles-the-sentence-and-both-lengths) with $`k=2^{e+2}(2h+1)`$, where $e$ encodes the sentence $\theta$. Define one fixed indexed relation on length $k$ with indices below $2m$ used. Decode $e,h$ from $k$, and $t$ from the index by dividing by two. Thus $q$ can be recovered without $N$. A word encodes the unsigned distance $u$ padded to $k$ bits. Accept it when the corresponding $v$ in the table belongs to $`[a,4a)\cap S_\theta`$. Use the bounds in the third column. The last column is used only by the caller.

| Index | Size $v$ | Allowed distance | Threshold $y$ |
|---|---|---|---|
| $2t$ | $q-1-u$ | $`0\le u\lt b`$ | $q-1-N$ |
| $2t+1$ | $q+u$ | $`0\le u\lt 2b`$ | $r-q$ if $`q\le r`$ |

Reject invalid inputs and unused indices. There is space since $`2b\le 2^h`$ and $`2m\le k^d`$. The same polynomial table verification gives a fixed nondeterministic $`2^{O(k+1)}`$ clock. The finite implementation can take an explicit generous clock from the bounded loops for syntax parsing, arithmetic, table guessing and evaluation on $`v\lt 2^{h+1}`$ vertices. No inspector or first-word algorithm is used in this relation.

Apply the [prefix version](graphbands.md#read-the-last-positive-start) of the exact timer construction once to this specific relation. Call the resulting sentence $`\Theta_d`$ and its image $G$. It depends on the fixed conventions and $d$ alone. For an index $i$ and a threshold $y$ from the table, query that sentence at the unary start

```math
 G\big((k^d+i)2^{8k}+2^k-1-y\big).
```

By [strict separation](graphbands.md#no-spill-from-a-later-section) and prefix closure the answer is positive precisely when some allowed distance at that index is at most $y$. These are exactly the tests for the two pieces of the original interval. Skip the second when $q=r+1$. Take the disjunction. The chosen graph may depend on the successful size, but that graph must witness the count over all its singleton points.

Reject $N=0$ directly. For positive $N$, fixed compilation, parsing, arithmetic, writing up to two full unary queries, running the single polynomial-time slice algorithm on them and returning the answer take $`2^{O(k+1)}`$ time in total. This is polynomial in $N$ for each fixed $\theta$. Even the choice between one and two queries uses only input arithmetic. No exponents or algorithms must be extracted from the description of an arbitrary sentence.

The reduction gives an upper bound on the number of calls. Whether one call alone suffices with comparably uniform preparation is a separate question. It would require a further argument since the two distance tests use different indices.
