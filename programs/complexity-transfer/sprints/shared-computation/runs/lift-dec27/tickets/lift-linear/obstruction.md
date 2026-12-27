# The earlier pair cannot have a polynomial side at linear order

**MERGE · reuse · adverse test.** Use exactly the [formulas of lift-projections](https://github.com/amcnamara/research-complexity/blob/348a2a18a9138e7a22776c01117b1f71422e6c81/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-projections/proof.md), including their fixed odd block length, all helpers, indispensable triple clauses and four uses per variable. Fix any $`\delta\gt0`$. For sufficiently large $N$, **every** nonempty binary row family $A$ on these $N$ variables projecting onto all patterns through $`\lfloor\delta N\rfloor`$ satisfies

```math
D(F,A)\ge 2^{\Omega_\delta(N)}
```

for the large fixed internal alphabet used by the cited Walsh proof. The external alphabet at the formula is still two. The bound also holds for arbitrary orderings of sign chains and choices of deficit replacements there. Even if the internal alphabet is taken merely to be some witness to the existential Walsh theorem, we obtain $`2^{\Omega_\delta(N/\log N)}`$. Both exclude polynomial size. Uniform multiplicity, linearity of the row set and any constraint on its permutation are unnecessary here.

The premises and the distinction between the two alphabet bounds are below. This blocks **all graph redesigns on that family**, including attempts to share states across its parity vectors. The earlier exponential ratio is compatible with this lower bound because the exponent here may depend on $`\delta`$. A different source remains a separate question.

## Localizing a lower bound

Alice gets a binary row $`x\in A`$. Bob gets all two-cell tables $b$, and any clause false on $`z_i=b_i[x_i]`$ is a legal output. A graph has a full root and binary rectangle covers. Count every physical node once including sinks, under arbitrary enlargement, overlap and reuse. There are no coins or error.

Suppose a restriction fixes all decoded coordinates outside $U$ by tables constant across both addresses. A public row map specifies the addresses on $U$ from a source row. If $`\pi_U A`$ is full, choose a completion to $A$ for each such specification. This map needs no column information. Bob's map supplies all tables, independently of the completion. If every legal output on this image decodes by a fixed label map to a source answer, take the two local inverse images at each node and relabel the sinks. This preserves every cover and costs zero additional nodes. The argument allows the constant tables outside $U$ to depend on Bob's input. Only the positions on which an address can matter count against $`|U|`$.

We exhibit such a restriction. The main issue is finding a hard problem with a small enough set $U$.

## Large fixed alphabet on a small part

Use a connected simple graph of bounded degree on $n$ vertices with expansion bounded below by a positive constant. The task at each coordinate is Index with $q$ addresses per edge. The output need only be a vertex with wrong incident parity for a given odd-total charge. Use the following external formal results from McGuire's repository at `1c9f5388130f439e65dc1f7cbf900ff4863ad0df`.

* On a connected graph with at least four vertices whose cuts with both shores at least one third of the graph have more than $3j$ edges, [`tseitin_pc_connected`](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinPC.lean#L69-L77) with [`ShoreGap`](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinSigns.lean#L22-L27) excludes a rational polynomial calculus derivation of one of degree at most $j$.
* At $`q_0=2\cdot32768\cdot2^{32768}=2^{32784}`$, the [all-degrees theorem](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/AllDegrees.lean#L20-L26) in the [rectangle model](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/RectangleLower.lean#L8-L18) gives just such a derivation at degree $`256\lceil\log_2(2D)\rceil`$ for a graph of size $D$. For $`q\ge q_0`$ use the first $`q_0`$ addresses and pad the tables. Thus a minimum middle cut of size $b$ implies $`\log_2 D\gt \lfloor(b-1)/3\rfloor/256-2`$.

At linear order use [the small expander consequence](walks.md#two-consequences). There is an expander on a positive fraction of $n$ vertices inside any fixed positive vertex budget fraction. On it $`b=\Omega(n)`$. The constants can be small and depend on the budget.

### Quantitative version for smaller budgets

Mark $t$ vertices. The [walk calculation](walks.md) supplies a connected subgraph $`W_0`$ on at most $`B_0 t`$ vertices, with more than $7t/8$ marks, where $`B_0=O(\log(2n/t))`$. A cut with at least $t/8$ marks on each side has at least $ct$ edges. To use the ordinary unweighted cut theorem, append to **each retained mark** a private path of $`R=16B_0`$ new edges and vertices. Give each added vertex charge zero. Keep any odd-total charge on $`W_0`$.

Each side of a middle cut in this enlarged graph contains at least $7Rt/24$ vertices. If fewer than $t/16$ edges cross and one side contains fewer than $t/8$ marks, that side has at most

```math
B_0t+R(t/8+t/16)=Rt/4
```

vertices. Indeed every path contributing vertices on that side despite its mark being outside must cross the cut. This contradicts $`1/4\lt7/24`$. The enlarged graph therefore has middle cut at least $`\min(c,1/16)t`$ and is connected. Its size lower bound is $`2^{\Omega(t)}`$ as $t$ grows.

A graph on $`W_0`$ suffices to search the enlarged graph with an $`O(q^2R)`$ factor in nodes. Ignore the new inputs until a defective vertex is returned. With no attached path, return that vertex. Otherwise read its first new edge. If zero, the vertex is still defective. If one, walk forward until finding a transition from one to zero, using a virtual zero after the last edge. That path vertex is defective. Each edge costs a binary split tree by its address followed by a split on its selected cell. Retain the previous one by its address and cell value. At the next split one can use a single tree **per previous address**, costing $`O(q^2)`$ per step. At fixed alphabet this incurs a logarithmic loss of $`O(1+\log R)`$. The construction shares all continuations after the first one, indexed by position and the retained address of that one. Each original sink is refined once. No history needs to certify that **every** earlier path edge was one.

Consequently the $q$-address problem on $`W_0`$ has log size at least $`\Omega(t)-O(1+\log\log(2n/t))`$. The additional paths serve only to apply the external theorem. They consume no positions in the row promise.

## Applying this to the actual formula and every terminal

The [specified Walsh graph](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/WalshCircuit.lean#L19-L49) has $`n=4^k`$ vertices and $8n$ arcs. Each nonloop arc is one undirected incidence edge. It has at most 16 incidences per vertex. Its [medium cut and connectivity](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/WalshCircuit.lean#L78-L100) with the gap used in [the degree proof](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/WalshCircuit.lean#L130-L146) give a linear middle boundary. Dropping loops and taking one representative per parallel class loses at most a factor 16 there. Apply [the peeling step](walks.md#two-consequences) and then the preceding results on the remaining simple expander. Its size is comparable to $n$.

The witness chosen in [the proof of `dag_exponential`](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/WalshCircuit.lean#L138-L147) comes from [`rectangle_lower` and `lifting_reciprocal`](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/Lifting.lean#L34-L69) at parameter 1536. That construction takes a positive multiple of $`2^{64\cdot1536}`$, which exceeds $`q_0`$. Alternatively choose the maximum of any admissible witness and $`q_0`$ when defining the source. Increasing the alphabet preserves a full-product lower bound by restriction.

For an unspecified witness, $`q\ge2`$ follows since at one address Bob could split by a defective vertex using at most $2n-1$ nodes. At fixed linear budget the small ordinary expander still forces $`2^{\Omega(n/\log n)}`$ even for $q=2$ by the [host bound checked in this sprint](https://github.com/amcnamara/research-complexity/blob/aae35afa28b41d85a1b1a5bfc94f0d519e9c0819/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-host/review.md). This alternative uses its additional expander minor premise. It ensures that the obstruction to polynomial size does not depend on the choice of existential witness.

**Local maps.** Put the hard input on the chosen subgraph $`W_0`$ or the small ordinary expander. Extend its odd charge by zeros. The difference from the original charge has even total. Pair the vertices of this difference and sum paths joining each pair in the connected original graph, modulo two. This gives a fixed mask on original edges with exactly that boundary. On active edges toggle the entire table by the mask. Use constant data on all inactive edges equal to their mask bits, and a fixed address there. Unused loops can be zero. Then every defect is on the selected subgraph and is exactly a defect for its chosen charge.

Apply the [published one-sided selector and data gates](https://github.com/amcnamara/research-complexity/blob/348a2a18a9138e7a22776c01117b1f71422e6c81/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-projections/source.md) with the same fixed section. Alice supplies selector bits by binary addresses with tables $(0,1)$. She supplies the corresponding selector conjunction gates in the same way. Bob supplies every data cell and every data gate by equal entries. A data gate reads the table locations **specified in that event**, so its value is independent of the actual selector string. Padding uses constant ones. Every gate constraint holds. Only the final binary constraint of a matching wrong tuple can fail, and it names the correct defective vertex.

Only selectors on active edges and selector gates at vertices touching them need varying addresses. Each active edge charges constantly many such positions because $q$ and the degree bound are fixed. Now repeat around the fixed equality blocks and apply the [signed filling](https://github.com/amcnamara/research-complexity/blob/348a2a18a9138e7a22776c01117b1f71422e6c81/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-projections/transfer.md). Here is the incidence check needed for localization.

1. Each starting bit has bounded occurrence. Equality blocks have fixed length. In the switch stage each occurrence contributes to one main and one test. Switches, guards, jump bits, pads and non-main split bits all have fixed values. Only a bounded number of main split bits per occurrence can inherit a varying bit.
2. Each nonconstant representative now occurs boundedly often. Its two sign chains therefore have bounded length. Chains for high-incidence switches take constants, and all link enforcers take constants.
3. Each bounded-incidence copy enters boundedly many deficit replacements, since there are at most six such replacements across the descendants of each old triple. Every new coordinate is constant or a signed copy of an earlier one.

Thus all coordinates inheriting varying selector values fit in a set $U$ of size at most a fixed constant times the chosen subgraph's vertex count. Each uses the old address and possibly a complemented table. All other positions can use two equal entries, even for a value depending on Bob. Every final violation pulls back to an original violation, and equality, gate, padding and helper violations are impossible on this image. This is a restriction for the lower bound only. The competitor still has to handle every assignment to all helpers on the full promised product.

The original formula has $`N=\Theta(n)`$. Choosing the vertex fraction sufficiently small gives $`|U|\le\lfloor\delta N\rfloor`$. For a variable projection order $`K\le N`$, put $`t=\lfloor c_1 K/\log(2N/K)\rfloor`$ with a sufficiently small positive constant $`c_1`$. When $t$ tends to infinity, $`O(t\log(2n/t))`$ fits the budget after the same fixed overhead, since $`c_1\log(1/c_1)`$ tends to zero. At $`q\ge q_0`$ this yields

```math
\log_2 D(F,A) \ge
\Omega\!\left(\frac{K}{\log(2N/K)}\right)
-O\!\left(1+\log\log(2N/K)\right).
```

In particular $`K/(\log N)^2\to\infty`$ already excludes polynomial size. Neither this nor the linear-order conclusion uses a lower bound on the cost of revealing a parity vector.

**Status.** Hand deduction from the external degree and rectangle statements. The two-address fallback additionally uses the linked host result. The earlier review did not cover this localization. Priority and independent review remain open.
