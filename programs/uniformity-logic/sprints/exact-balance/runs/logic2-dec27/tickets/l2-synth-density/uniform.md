# Uniform consequences and the price of the index

Assume [the density hypothesis](density.md) with $`k=\lfloor1/\alpha\rfloor`$. Two consequences below concern all NE machines under the indicated conditions. Neither assumes an order on the candidate vectors. No label bound from a one-way communication cut enters this prediction.

## A sufficient unary test

Use a fixed deterministic ordering of the list through $m$, repeating the last vector to reach length $k$ if necessary. Regard each vector as its set $`V_i(m)`$ of positive strings, $`0\le i\lt k`$. Write $`Y_m=\{x:|x|\le m,\ U(x)=1\}`$. Define one tally language $D$ by

```math
1^{km+i+1}\in D \quad\Longleftrightarrow\quad V_i(m)\subseteq Y_m .
```

Reject the empty input and nonunary inputs. This language is in NE. Compute the list and sequentially require an accepting computation for each marked string. At most $`2^{m+1}-1`$ such checks are needed, with time $`2^{O(m+1)}`$ on each branch including bookkeeping. The choices on one branch can witness all of them exactly when the inclusion holds. A purported table with no positives passes this check automatically.

* The union of the passing vectors is exactly $`Y_m`$. Thus each NE language reduces to $D$ using an E-time computation and $k$ parallel, **length-dependent** queries of length $O(m+1)$ at input length $m$. First increase the bound by the fixed linear factor for its reduction to $U$. The final Boolean test is an OR over the replies for vectors marking its image. These are positive queries, even if the advice selecting the exact vector would be hard to compute.
* Equivalently return a passing vector with the most ones. A proper subset cannot tie the true vector, which is present. See [certify and identify](Tables.lean). If only the index is required, order the vectors by decreasing number of ones. Asking whether any of the first $j$ vectors passes is again a tally NE predicate after including $j$ in the unary length. Binary search takes at most $`\lceil\log_2 k\rceil`$ adaptive queries to this second predicate.

**One query for an individual bit.** The receiving supervisor suggested encoding the mask instead of asking the $k$ questions separately. On a particular coordinate $x$ let $a$ be the integer whose bit $i$ is set precisely for $`x\in V_i(m)`$. Define a tally language containing $`1^{2^k m+a+1}`$, $`0\le a\lt 2^k`$, if some set bit indexes a passing vector. This is in NE by guessing an index and certifying its positives. Recomputing the list, preparing the mask and writing the query all fit in $`2^{O(m+1)}`$. The unary length is $`O_k(m+1)`$. A yes answer proves membership, and the true vector ensures the converse. Thus a single tally NE query suffices, now with the query depending on the input. This gives an upper bound. The argument imposes no selection procedure on an arbitrary decider and proves no lower bound on query count.

Under the hypothesis the following are equivalent as **existence statements**.

1. $B$ has a deterministic polynomial unary decider.
2. A deterministic algorithm returns a correct index for the fixed list through each $m$ in time $`2^{O(m+1)}`$.
3. $`D\in\mathrm E`$.
4. Every tally NE language belongs to E.
5. $`\mathrm{DTIME}(2^{O(2^n)})=\mathrm{NTIME}(2^{O(2^n)})`$ on binary inputs of length $n$.

Indeed, item 1 decides $U$ in E by building $`1^{S(j(x))}`$ where $`\mathrm{bin}(j(x))=1x`$. Hence $`\mathrm E=\mathrm{NE}`$, implying item 4 and allowing full enumeration for item 2. Item 4 gives item 3 and the passing-vector test gives item 2. From item 2, count a unary input of positive length $N$, use $`m=\lfloor\log_2 N\rfloor`$, and generate the list **and** the selector. Even enumerating $j$ up to $N$ suffices to check clock positions. The selected vector supplies the bit since $`j\le S(j)`$. Reject misses and zero. All operations, including time $`2^{O(m+1)}`$ for generating and using advice, are polynomial in $N+1$. This conversion establishes no polynomial bound for answering the $D$ queries by deterministic branch enumeration. The equivalences express what follows if a fast algorithm exists, without requiring an arbitrary fast algorithm to use any of these operations.

For the last equivalence encode an $n$-bit string $x$ by unary length $u$ with $`\mathrm{bin}(u)=1x`$. Then $`2^n\le u\lt 2^{n+1}`$. Converting in either direction and simulating the corresponding machine pays $`2^{O(u)}=2^{O(2^n)}`$ time with the same choice of determinism. Handle unary length zero separately. These are [Allender's time scales, Section 2](https://people.cs.rutgers.edu/~allender/papers/mst.upsep.pdf#page=6). A looser exponent $`2^{2^{O(n)}}`$ would not justify the conversion.

**Scope.** Without density, the reverse implication from item 4 to item 1 lacks the short list. In particular the [earlier shared-oracle construction](https://github.com/amcnamara/research-complexity/blob/940a4ae48b9f2b70e08aaec0d2c4206ed6fa45a9/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-intervals/intervals.md) has a tally collapse and a binary separation, so cannot also admit the relativized short-list hypothesis. Conversely [the oracle test](oracle.md) puts the list and a hard tally language together at two choices. No separation for ordinary machines follows.

## A uniform result without any selector

Under the same density hypothesis, **FewE equals E**. Here FewE means NE machines with at most $`2^{O(m+1)}`$ accepting paths on each input of length $m$, as in [Allender, definition preceding Theorem 12](https://people.cs.rutgers.edu/~allender/papers/mst.upsep.pdf#page=24). This includes unambiguous exponential time. The observation concerns ambiguity of a witnessing machine, distinct from the number of positive inputs.

Fix such a machine. Use a common bound $`M=2^{C(m+1)}`$ on the number of accepting paths and on the number of bits encoding a path. Encode each path uniquely by its choices, checking legality and requiring canonical padding after halting. Allow a larger constant $C$ to accommodate this. Consider a predicate on $x$ and indices $`1\le j\le M`$, $`1\le b\le M`$. It asks whether there are $j$ distinct accepting paths in increasing lexicographic order with bit $b$ of the first path equal to one. This is [the parallel census idea of Glaßer and Hemaspaandra, proof of Theorem 2.6](https://arxiv.org/pdf/cs/0007025#page=3). The indices have $O(m+1)$ bits. The predicate belongs to NE because even examining $M$ paths of length $M$ costs only $`2^{O(m+1)}`$ time. Use a fixed framing with $x$ explicit.

The list for $U$ through a fixed linear bound covers **all** the reduced bit queries at once. For each candidate vector and each $j$ take the word of $M$ indicated bits. Check whether this is a legal accepting path of the original machine. Accept if any such check passes. On a yes input choose the actual number of accepting paths for $j$. The increasing list is then unique, so one candidate supplies the first path exactly. False tables and smaller counts cannot create a spurious verified acceptance. The $kM$ checks, $`kM^2`$ bit accesses, scans, reductions and list generation together cost $`2^{O(m+1)}`$ deterministically. This proves the claim. In fact the same reasoning supplies a sound E-time partial test for an arbitrary fixed NE machine, guaranteed to accept whenever its positive path count lies in $[1,M]$.

This is a genuine necessary consequence for every uniform batch procedure satisfying (1). Applying it to all of NE would require additional information. The path count can be doubly exponential, so neither the proposed count nor the enumeration argument then has the stated budget. In particular the clock premise gives no small-ambiguity guarantee.

## Why short-prefix agreement does not choose a vector

At a bound $m$ two tables can agree everywhere below length $m$ and disagree at one word of length $m$. Even if the smaller table passes the positive test, the larger could also pass. Consistency over a longer but fixed sequence of bounds can preserve both extensions. [Finite checks](samples.py) test this and the failure of cycling independently changing lists.

Here is a stronger control in the ordinary deterministic model. There exists a **recursive** tally language outside E with two candidate tables through every length produced uniformly in E time. This control concerns the list property alone. It makes no assertion of NE membership.

Enumerate deterministic program and positive exponent pairs $`(P_i,d_i)`$ from $i=1$ so that the first $i$ pairs are computable in polynomial time in $i$ and each pair occurs. For example enumerate binary descriptions by length with the exponent in unary and use a fixed default for invalid codes. Set $`n_1=2`$ and $`n_{i+1}=2^{(d_i+1)(n_i+1)}`$. At unary length $`n_i`$ complement the bit of $`P_i(1^{n_i})`$ clocked at $`2^{d_i(n_i+1)}`$, treating missing bits as zero. Elsewhere use zero. Every E decider would disagree at its own stage.

Through $m$, compute the schedule with arithmetic capped at $m+1$. For every stage except the latest one reached, its clock is bounded by $m$ and its input and description fit in polynomial size in $m+1$. Carry out these simulations. Use both choices for the latest stage, filling the rest by zeros. The full vectors cost $`2^{O(m+1)}`$ to print. At each $`m=n_i`$ the two agree with every earlier truth. They can persist together all the way to $`n_{i+1}-1`$ before one is discarded. A uniform E-time way to choose correctly would decide the diagonal language. For the stronger test involving **all** nondeterministic machines see [the charged oracle](oracle.md).
