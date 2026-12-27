# An upper bound using a decomposition private to one player

The [same-graph restriction](failure.md) puts both inputs in $K$. The following upper bound narrows that product further. A protocol can use a different tree on every private input, even though it pays once for each public state. The argument also applies to [partial assignments](partial.md) on subcubic graphs. Its width is the classical [carving width of Seymour and Thomas, 1994, section 1](https://web.math.princeton.edu/~pds/papers/ratcatcher/paper.pdf#page=2), now taken on a **private** graph.

## Which inputs are inexpensive?

Let $G$ be connected, simple and subcubic. Let $n$ count vertices and $m$ edges. At a word $`x\in K`$ put all its wildcard edges in $A$, retaining all vertices. In the partial-assignment variant take exactly the unspecified edges, those with both ends omitted. All other edges have privately known binary labels. Add their bits to both endpoint charges modulo two, leaving residual charges $r$. Some connected component $C$ of $A$ has odd residual charge since the sum over the whole graph is odd.

For a component define $q(C)$ to be the number of fixed edges **touching** it, including fixed edges internal to its vertex set. Define $w(C)$ as the least possible maximum number of edges of $A[C]$ leaving any descendant leaf set in a rooted binary tree with leaves the vertices of $C$. A singleton has width zero. This equals carving width by inserting or suppressing a root on an edge of the unrooted tree.

For integer $`0\le b\le m`$ put

```math
M_b=\sum_{j=0}^b\binom mj 2^j.
```

If Alice has **some** odd component with $`\min(q(C),w(C))\le b`$, then on all such rows against arbitrary legal columns a deterministic binary rectangle DAG needs at most

```math
O\big((n+1)^5 M_b^4\big)
\qquad (15\mathrm{a})
```

physical vertices including sinks. The same holds with the players interchanged. In particular this is subexponential for $`b=o(n)`$. We give a deliberately loose count to include communication, decoding and all initialization nodes.

If $`q(C)\le b`$, Alice discloses one vertex and the indicated set of fixed edges with their bits in at most $`n M_b`$ cases. Removing these edges from $G$ recovers $C$ as the component containing the vertex. Bob now has all Alice letters touching $C$. In the ternary game he can return any failure there, or else a vertex defect by summing on $C$. On $`K\times K`$ that latter case is impossible. For partial assignments all vertices of this odd component are omitted by Alice. A covered singleton isolated in $A$ has residual zero. Bob can report a common omission if present. Otherwise all edges touching $C$ have known Bob labels and the summed equations force a discrepancy on a fixed edge. In either game Bob names one answer from $`O(n+m)`$ options.

## Merging across different trees

Otherwise fix privately a canonical odd component of width at most $b$ and a tree realizing that bound. The root starts with odd mismatch. Make a public state for each size $t$ from one to $n$ and each set $L$ of at most $b$ edges with labelled bits $z$. Its rectangle is as follows.

On Alice's side her tree has a descendant leaf set $S$ of size $t$ whose boundary inside $C$ is **exactly** $L$ and for which
```math
\bigoplus_{v\in S} r_v\ \ne\ \bigoplus_{e\in L} z_e .
\qquad (16)
```
On Bob's side the letters on $L$ are precisely those bits. In the partial case he specifies those bits.

Alice initially names just the size of $C$ and uses empty $L$. From a state with several possible witnesses, use any canonical one depending on the row and state. The previously visited sets need not be retained.

At a split into $S_1,S_2$ Alice names the edges $B$ of $C$ running between the two children. There are at most $b$ since they belong to the boundary of each child. Bob returns a failed edge in $B$ if he has a wildcard there. In the partial case, if he omits an endpoint there it is a common omission. Otherwise he supplies the bits on $B$. Alice can now compute both child mismatches. Their XOR is the old mismatch because the old boundary splits between the children and every edge of $B$ appears twice. Name the size and labelled boundary of an odd child and enter its state. The child size strictly decreases.

At a singleton Alice names the vertex and her at most three incident letters. For ternary search Bob inspects that star. A failed cell suffices and otherwise (16) is the defect. For partial assignments Bob either omits the vertex too or specifies the correct star. His values on the unknown edges are the state's bits, so at least one of the disclosed fixed edges must differ.

Every public state is a rectangle even when states receive visits from unrelated private trees. At a state a one-party choice restricts that rectangle on just one side. Its cases can use an ordinary binary tree with fewer than twice the number of outcomes as nodes, omitting empty cases. A terminal transmission always fixes the answer. A new state can enlarge the case rectangle since **every** arriving row and column meets its two separate tests. There are at most $`nM_b`$ states, at most $M_b$ choices for $B$, at most $`2^b+2m`$ replies and at most $`nM_b`$ new states to name. Here $`2^b\le M_b`$. The singleton and root transmissions and the first disclosure all fit (15a). Nothing is charged by counting paths in the trees of recursive calls.

## Necessary hard product

Test privately on each side whether the cheap case applies, asking Alice first, then Bob if needed. Reuse the remaining solver on the product in which **every** odd component of **each** player has both parameters above $b$. Therefore a lower bound $`2^{\eta n}`$ on the whole game, for fixed $`\eta>0`$, implies an exponential lower bound on this last product for $`b=\lfloor\delta n\rfloor`$ with sufficiently small fixed $`\delta>0`$. Indeed $`\log_2 M_b=O(b\log_2(2m/b))`$ for positive $b$, by the usual binomial sum estimate. The two cheap parts together then cost less than $`2^{\eta n/2}`$ at large orders. Apply this also after (14) to any claimed exponential full ternary family.

There are concrete implications on $K$. Each nontrivial wildcard component has minimum degree two, so in an odd component let $a$ and $l$ count degrees three and two. No isolated vertex has odd residual. There are at most $l$ fixed edges touching the component, since each needs a spare incidence. Also $`w(C)\le a/2+4`$. Indeed remove $`a/2+1`$ edges outside a spanning tree. A tree of maximum degree three has carving width at most three. Root the graph tree at a leaf, combining each nonroot vertex singleton with its at most two child subtrees, grouping the children first. Each cut uses at most three tree edges. Reinserting the deleted edges adds at most their count. Thus every residual odd component in the necessary hard product has **linearly many vertices of each type**. Each side can have only constantly many such components.

Moreover each such component contains a linear-order edge expander, with constants depending only on $`\delta`$. For completeness write $`s=|C|`$ and suppose $`w(C)>\delta n`$ with $`0<\delta<1`$. Recursively split induced parts of size $`u>\delta n/6`$ along cuts with each side at least $`u/3`$ and with at most $`\delta u/12`$ crossing edges when possible. If all leaves reach the size threshold, finish to singletons arbitrarily. Along one chain the total number of cut edges before reaching that threshold is at most $`(\delta/12)(s+(2/3)s+\cdots)=\delta s/4`$. Inside the last part any new boundary costs at most $`3\delta n/6`$ more. This would give a carving of width at most $`3\delta n/4`$. Thus a part of size $`u>\delta n/6`$ has no such balanced sparse cut. While its remainder exceeds $`2u/3`$, remove any smaller shore with fewer than $`\delta/12`$ crossing edges per vertex in the remainder. If removed mass first reaches $`u/3`$, it is at most $`2u/3`$ since the last shore is at most half the previous remainder. The union cut then contradicts the absence of a balanced sparse cut. The process must stop with more than $`2u/3`$ vertices and expansion at least $`\delta/12`$.

These are **necessary conditions**, with no lower bound from the existence of large components alone. In particular a large private expander with very few spare incidences can still be easy by the first disclosure. The [earlier path argument](https://github.com/amcnamara/research-complexity/blob/75ba91ea830b3f5c949cc4d1e80ead170776a9dd/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-products/cubic.md) used a maximum-degree-two residual for the one-bit product. Here the state stores an entire small cut in a privately chosen tree and applies to ternary failures or partial star conflicts.
