# A common distribution for every transition table in a fixed order

Let $G$ be a bipartite graph on $`n=2l`$ vertices with $`O(n)`$ edges. Start with bounded maximum degree and require a matching of size $`\Omega(n)`$ crossing every cut into two halves. Optionally add a star from one left vertex to the right shore. Use $`x\in\{0,1\}^n`$ and put

```math
p(x)_e=x_u x_v\quad(e=uv),\qquad I(x)=[p(x)=0].
```

Suppose all $`2^n`$ assignments give genuine inputs of the required verifier with the following properties.

1. In the physical word each $`x_u`$ occurs once in a distinct position. All other positions are constant across these assignments.
2. On these words the required answer is $`I(x)`$ or its fixed complement.

Choose one sequence of physical probes before drawing coins. Allow arbitrarily correlated choices of transition tables, including the initial state and output map, with maximum width $w$. All preprocessing, random or deterministic, is independent of the candidate. If each candidate is answered correctly with probability at least $`2/3`$, then for some $`k_0=\Omega(n)`$ the number $D$ of distinct positions read more than once satisfies

```math
32^{k}\le w^3 27^{k},\qquad k=\max(0,k_0-D).
\qquad (1)
```

In particular, with no repeats the width is exponential. Allowing any fixed polynomial width requires linearly many distinct repeated positions. The bound does not assume independent coins at different steps or limit the multiplicity of a repeated position.

## Graphs and the cut

For elementary existence use 32 independent uniform bijections of the left shore to the right. A fixed pair of sets each of size at least $`l/4`$ has no joining edge with probability at most $`(1-1/4)^{32l/4}\le\exp(-2l)`$ by sampling without replacement. A union bound over $`4^l`$ pairs succeeds. In a balanced cut one side contains at least half the left shore and the opposite side at least half the right shore. Removing a matched pair each time gives at least $`l/4`$ edges before one of these two sets can have size less than $`l/4`$. Delete parallel copies if desired. For polynomial-time printed wiring one can equally use [the sixteen moves between two copies of the square torus](https://github.com/amcnamara/research-complexity/blob/ec5fe6f210eba371b7b05dde9d4431155740303f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-recoded-rim/cuts.md#wiring-before-the-sequence), with the spectral input and cut estimate cited there. Only the original bounded degree and a linear matching are needed here.

Append ignored visits to unused names and cut the schedule just after half the vertex names have had a first visit. Use this partition to choose a matching in the original graph. Remove any pair incident with the optional star centre. Greedily retain a pair and discard from the remaining matching all pairs having an endpoint adjacent in the original graph to either endpoint of the retained pair. Each retention costs at most $`1+2\Delta`$ pairs for original degree bound $`\Delta`$. The result is an **induced matching** of size $`k_0=\Omega(n)`$ even after adding the star. No edge joins two distinct pairs. Delete pairs using any repeated physical position, losing at most $D$ pairs, and keep $k$ pairs. If $`k=0`$ the inequality is automatic.

Write $`a_i,b_i`$ for the early and late endpoints of pair $i$. The input distribution is chosen **after** the schedule but **before** the coins. Take a uniform data word $`u\in\{0,1\}^k`$ and independent uniform query $`j\in\{1,\dots,k\}`$. Set

```math
x_{a_i}=u_i,\qquad x_{b_i}=[i=j],\qquad
x_v=0\text{ at all other vertices}.
```

By inducedness the only possible product one occurs on the queried pair, and $`1-I(x)=u_j`$. The star hub is zero when present. The truth requirement covers this **entire** distribution. A single pair of splices would leave it unproved.

Once the coins are fixed, the state at the cut is a message $`q(u)`$ independent of $j$. Every varying name used after the cut belongs to the query. The suffix thus gives a prediction $`g(q,j)`$ for the data bit, with the final answer complemented when necessary. Input-dependent preparation carried through the cut is part of the state. Any input-independent tables can even be revealed to both sides for the lower bound. Per-candidate correctness gives expected success at least $`2/3`$ under the uniform distribution. Some fixed choice of all the coins has average success at least this large. The same distribution applies to every choice precisely because the order stays fixed.

## Finite counting proof

For that choice of coins and each possible state $q$ put $`y_q=(g(q,1),\ldots,g(q,k))`$. Let $`s(u)`$ be the number of matches between $u$ and $`y_{q(u)}`$. Its average is at least $`2k/3`$. Each fixed prediction vector has total weight $`3^k`$ when every match contributes a factor two and every mismatch one. Consequently

```math
\sum_u 2^{s(u)}\le \sum_q\sum_u 2^{|\{i:u_i=(y_q)_i\}|}\le w3^k .
```

For the reverse estimate, take all ordered triples of words, repetitions allowed. Their total score $t$ per triple has mean at least $`r=2k`$. For nonnegative integers $t,r$,

```math
2^r(t+1)\le 2^t+2^r r .
```

For $`t\lt r`$ drop the first term on the right. Otherwise use $`1+(t-r)\le2^{t-r}`$. Sum over triples and cancel the term with $r$. This gives

```math
32^k=2^{3k}2^{2k}\le\left(\sum_u2^{s(u)}\right)^3\le w^3 27^k,
```

as claimed. The constant in the log width bound is $`\log_2(32/27)/3=1-H_2(1/3)`$, where $`H_2`$ denotes binary entropy.

[The Lean proof](Index.lean) derives the mass identity, integer inequality, triple estimate, state bound for an average-correct table and its per-word version with a uniform finite seed. For any distribution of transitions the same averaging argument works since the success count takes finitely many values. The cut, graph and interpretation of the states are hand arguments.

This is the classical one-way Index argument. See [Roughgarden, Theorem 2.4](https://theory.stanford.edu/~tim/w15/l/w15.pdf#page=33) for the communication bound and [Nayak, Theorem 2.3](https://arxiv.org/pdf/quant-ph/9904093#page=2) for the random access encoding rate in a different encoding model. The proof here includes shared random choices directly. The application still has to produce the physical words and verify their truthful observations.
